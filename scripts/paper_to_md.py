#!/usr/bin/env python3
"""Convert downloaded papers to Markdown: papers/<NN-group>/<slug>/paper.md + figures/ (group folders: fetch_papers.SECTION_DIRS).

Download first with scripts/fetch_papers.py. Run from the repo root (deps: pyproject.toml + uv.lock):
  uv run scripts/paper_to_md.py P1.1 P7.4        # by paper ID
  uv run scripts/paper_to_md.py resnet           # by slug
  uv run scripts/paper_to_md.py --all            # every paper already downloaded
  options: --force (re-convert; wipes figures/), --engine auto|html|pdf

Engines (`auto` = html for arXiv papers and paper.html sources, pdf otherwise or as fallback):
  html  arXiv LaTeXML HTML (arxiv.org/html/<id>, fallback ar5iv.labs.arxiv.org). Math kept as
        LaTeX ($...$, $$...$$ with equation numbers), figures downloaded to figures/.
  pdf   pymupdf4llm layout on paper.pdf. `<!-- page N -->` marker per page. Figures are page crops
        of picture boxes grouped by their caption → figures/fig-NN.png, table-NN.png (caption-less
        but large → p<NNN>-<k>.png; small caption-less pictures are dropped). Math symbols are often
        lost; glyph-sized pictures become a marker pointing at the page → check it with
        `uv run scripts/paper_pdf.py render <slug> <page>`.
  html  figures are named the same way from their LaTeXML caption (fig-NN.svg, fig-NN-2.svg …).
The reference list is cut (in-text citations [n] stay). paper.md starts with a generated header
(ID, source, engine, warnings) and a table of contents with line numbers. The PDF stays the
authority for numbers and formulas.
"""

import argparse
import base64
import copy
import hashlib
import json
import re
import shutil
import sys
import tarfile
from pathlib import Path
from collections.abc import Callable
from html import escape
from urllib.parse import urljoin, urlparse

import pymupdf
import pymupdf4llm
from bs4 import BeautifulSoup, NavigableString, Tag
from markdownify import MarkdownConverter

from fetch_papers import ROOT, build_targets, http_get, paper_folder, write_atomic

FIGURE_DPI = 150
GLYPH_PT = 40  # pdf engine: pictures smaller than this (both sides) are glyphs, not figures
LONE_FIGURE_PT = (150, 100)  # keep caption-less pictures only if at least this wide/tall
MAX_CAPTION_GAP_PT = 250  # farthest a figure part may sit from its caption
GAP_TOLERANCE_PT = 4
CAPTION_RE = re.compile(r"(fig(?:ure)?|table)\.?\s*(\d+)", re.I)
CAPTION_STRICT_RE = re.compile(r"(fig(?:ure)?|table)\.?\s*(\d+)\s*[.:]", re.I)
EMBEDDED_CAPTION_RE = re.compile(r"(?:^|<br>|\n)\s*((?:fig(?:ure)?|table)\.?\s*\d+\s*[.:])", re.I)
REFERENCES_RE = re.compile(r"^(#{1,6}\s*|\*\*)[\W_\d]*(references|bibliography)[\W_]*$", re.I)
MAX_LINE_CHARS = 600  # line-range readers truncate very long lines; wrap prose below this
SENTENCE_END_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z(“\"\[_*])")
ARXIV_HTML = ("https://arxiv.org/html/{}", "https://ar5iv.labs.arxiv.org/html/{}")
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"}
ERRATA_FILE = Path(__file__).with_name("paper_errata.json")
REFERENCES_END = "<!-- end bibliography -->"


class _Converter(MarkdownConverter):
    def convert_a(self, el, text, *args, **kwargs):
        # In-page anchors (citations, cross-refs) don't exist in the .md; keep only external links.
        if not el.get("href", "").startswith("http"):
            return text
        return super().convert_a(el, text, *args, **kwargs)

    def convert_img(self, el, text, *args, **kwargs):
        return f"![{el.get('alt', '')}]({el.get('src', '')})"

    def convert_td(self, el, text, *args, **kwargs):
        return super().convert_td(el, re.sub(r"(?<!\\)\|", r"\\|", text), *args, **kwargs)

    def convert_th(self, el, text, *args, **kwargs):
        return super().convert_th(el, re.sub(r"(?<!\\)\|", r"\\|", text), *args, **kwargs)

    def convert_code(self, el, text, *args, **kwargs):
        if el.find_parent(["td", "th"]) is not None and "|" in el.get_text():
            return "<code>" + escape(el.get_text(), quote=False).replace("|", "&#124;") + "</code>"
        return super().convert_code(el, text, *args, **kwargs)


def _attached(tag: Tag, root: Tag) -> bool:
    return any(p is root for p in tag.parents)


def _figure_caption(el: Tag) -> tuple[str, int] | None:
    """Caption number of the innermost enclosing <figure> whose own <figcaption> says 'Figure/Table N'
    (sub-figure panels usually have no numbered caption, so their image takes the parent's number)."""
    for fig in (p for p in el.parents if p.name == "figure"):
        if (cap := fig.find("figcaption", recursive=False)) and (c := _caption(cap.get_text(" ", strip=True))):
            return c
    return None


def _unwrap_pictures(root: Tag, soup: BeautifulSoup) -> None:
    for pic in root.select(".ltx_picture"):
        if not _attached(pic, root):
            continue
        if images := pic.find_all(["img", "object"]):
            span = soup.new_tag("span")
            for image in images:
                span.append(image.extract())
            pic.replace_with(span)


def _listings(root: Tag, placeholder: Callable[[str], str]) -> None:
    for listing in root.select("div.ltx_listing"):
        link = listing.select_one('.ltx_listing_data a[href^="data:text/plain;base64,"]')
        if link:
            code = base64.b64decode(link["href"].split(",", 1)[1]).decode("utf-8", "replace")
        else:
            code = "\n".join(line.get_text().replace("\xa0", " ") for line in listing.select(".ltx_listingline"))
        listing.replace_with(placeholder(f"\n\n```\n{code.rstrip()}\n```\n\n"))


def _tex(m: Tag, in_cell: bool) -> str:
    tex = m.get("alttext") or m.get_text()
    tex = re.sub(r"\\mbox\{\\boldmath\$([^$]*)\$\}", r"\\boldsymbol{\1}", tex)
    if in_cell:
        tex = tex.replace("\\|", "\\Vert ").replace("|", "\\vert ")
    return tex


def _lift_footnotes(root: Tag, soup: BeautifulSoup) -> None:
    last: dict[int, Tag] = {}
    for note in root.select("span.ltx_note"):
        if not _attached(note, root) or note.find_parent(class_="ltx_note"):
            continue
        content = note.select_one(".ltx_note_content")
        if content is None:
            note.decompose()
            continue
        mark_tag = note.find("sup", class_="ltx_note_mark", recursive=False)
        mark = mark_tag.get_text(strip=True) if mark_tag else "*"
        block = next(
            (p for p in note.parents if p is not root and (
                (p.name == "div" and "ltx_para" in p.get("class", []))
                or p.name in ("figure", "table", "h1", "h2", "h3", "h4", "h5", "h6")
            )),
            None,
        )
        for tag in content.select("sup.ltx_note_mark, .ltx_tag_note"):
            tag.decompose()
        for child in list(content.children):
            if not isinstance(child, NavigableString):
                break
            text = str(child).lstrip()
            if text:
                child.replace_with(text)
                break
            child.extract()
        p = soup.new_tag("p")
        p.append(f"[^{mark}]: ")
        for child in list(content.children):
            p.append(child.extract())
        note.replace_with(f"[^{mark}]")
        if block is None:
            root.append(p)
        else:
            last.get(id(block), block).insert_after(p)
            last[id(block)] = p


def _ambiguous_refs(root: Tag) -> list[str]:
    refs: dict[str, tuple[set[str], int]] = {}
    for ref in root.select('a.ltx_ref[href^="#"]'):
        target_id = ref["href"][1:]
        if target_id in refs:
            labels, count = refs[target_id]
            refs[target_id] = labels, count + 1
            continue
        target = root.find(id=target_id)
        if target is None or target.name != "figure":
            continue
        labels = set()
        for caption in target.find_all("figcaption"):
            if c := _caption(caption.get_text(" ", strip=True)):
                kind, number = c
                labels.add(f"{'Figure' if kind == 'fig' else 'Table'} {number}")
        if len(labels) >= 2:
            refs[target_id] = labels, 1
    return [
        f"{count} tham chiếu trỏ tới khối {target_id} gộp {', '.join(sorted(labels))}: "
        "số hình/bảng trong câu có thể sai — đối chiếu paper.pdf."
        for target_id, (labels, count) in refs.items()
    ]


def _flatten_nested_tables(root: Tag, soup: BeautifulSoup) -> None:
    while outer := next((t for t in root.find_all("table") if t.find("table")), None):
        replacement = soup.new_tag("div")
        for row in outer.find_all("tr"):
            if row.find_parent("table") is not outer:
                continue
            for cell in row.find_all(["td", "th"], recursive=False):
                div = soup.new_tag("div")
                for child in list(cell.children):
                    div.append(child.extract())
                replacement.append(div)
        outer.replace_with(replacement)


def _span(cell: Tag, attr: str) -> int:
    value = str(cell.get(attr, "1"))
    return max(1, int(value)) if value.isdigit() else 1


def _expand_rowspans(root: Tag) -> None:
    for table in root.find_all("table"):
        pending: dict[int, tuple[Tag, int]] = {}
        for row in table.find_all("tr"):
            if row.find_parent("table") is not table:
                continue
            cells = row.find_all(["td", "th"], recursive=False)
            if not pending and not any(_span(cell, "rowspan") > 1 for cell in cells):
                continue
            expanded, next_pending = [], {}
            column, index = 0, 0
            while index < len(cells) or column in pending:
                if column in pending:
                    template, remaining = pending[column]
                    cell = copy.copy(template)
                    if remaining > 1:
                        next_pending[column] = template, remaining - 1
                else:
                    cell = cells[index]
                    index += 1
                    rowspan = _span(cell, "rowspan")
                    cell.attrs.pop("rowspan", None)
                    if rowspan > 1:
                        next_pending[column] = copy.copy(cell), rowspan - 1
                expanded.append(cell)
                column += _span(cell, "colspan")
            for child in list(row.children):
                child.extract()
            for cell in expanded:
                row.append(cell)
            pending = next_pending


def _remove_html_appendix_copy(root: Tag, spec: dict) -> str:
    """Keep the integrated appendix and restore citations hijacked by the standalone copy."""
    duplicate = root.find(id=spec["copy"])
    main = root.find(id=spec["bibliography"])
    appendix = root.find(id=spec["appendix"])
    if duplicate is None or main is None or appendix is None or duplicate in appendix.parents:
        raise RuntimeError("HTML appendix and bibliography no longer match errata")

    def entries(bib: Tag) -> dict[str, Tag]:
        by_title = {}
        for entry in bib.select(".ltx_bibitem"):
            blocks = entry.select(".ltx_bibblock")
            if len(blocks) < 2:
                raise RuntimeError(f"HTML citation has no title: {entry.get('id')}")
            title = " ".join(blocks[1].get_text(" ", strip=True).split()).casefold()
            if title in by_title:
                raise RuntimeError(f"Ambiguous HTML bibliography title: {title}")
            by_title[title] = entry
        return by_title

    originals = entries(main)
    copies = entries(duplicate)
    if not copies or copies.keys() - originals.keys():
        raise RuntimeError("Standalone bibliography is not a subset of the integrated bibliography")
    labels = {f"#{entry['id']}": originals[title] for title, entry in copies.items()}
    duplicate.decompose()
    repaired = 0
    for link in root.select(".ltx_cite a[href]"):
        if target := labels.get(link["href"]):
            link["href"] = f"#{target['id']}"
            link.string = target.select_one(".ltx_tag_bibitem").get_text(strip=True)[1:-1]
            repaired += 1
    return f"Đã bỏ bản phụ lục LaTeXML trùng và khôi phục {repaired} số trích dẫn theo danh mục của PDF."


def _open_crop_pdf(pdf: Path, spec: dict) -> pymupdf.Document:
    if not pdf.is_file() or hashlib.sha256(pdf.read_bytes()).hexdigest() != spec["pdf_sha256"]:
        raise RuntimeError(f"{pdf}: source PDF SHA-256 differs from verified figure crops")
    return pymupdf.open(pdf)


def _write_html_pdf_crop(doc: pymupdf.Document, target: Path, crop: dict) -> str:
    pno = crop["page"]
    rect = pymupdf.Rect(crop["rect"])
    if not 1 <= pno <= len(doc) or rect.is_empty or not doc[pno - 1].rect.contains(rect):
        raise RuntimeError(f"{doc.name}: invalid crop for {target.name} on page {pno}")
    write_atomic(target, doc[pno - 1].get_pixmap(dpi=crop["dpi"], clip=rect).tobytes("png"))
    return f"Đã giữ {target.name} theo ảnh cắt trang {pno} của PDF: {crop['why']}."


def _insert_html_pdf_crops(
    root: Tag, pdf: Path, figdir: Path, spec: dict, placeholder: Callable[[str], str]
) -> list[str]:
    crops = [(name, crop) for name, crop in spec["figures"].items() if "element_id" in crop]
    if not crops:
        return []
    notes = []
    figdir.mkdir(parents=True, exist_ok=True)
    with _open_crop_pdf(pdf, spec) as doc:
        for name, crop in crops:
            nodes = root.find_all(id=crop["element_id"])
            if len(nodes) != 1:
                raise RuntimeError(f"{pdf}: expected one HTML element for {name}")
            node = nodes[0]
            captions = [caption.extract() for caption in node.find_all("figcaption")]
            if len(captions) > 1:
                raise RuntimeError(f"{pdf}: cannot replace multiple captions with {name}")
            notes.append(_write_html_pdf_crop(doc, figdir / name, crop))
            node.clear()
            node.append(placeholder(f"\n\n![{crop['alt']}](figures/{name})\n\n"))
            for continuation, region in crop.get("continuations", {}).items():
                notes.append(_write_html_pdf_crop(doc, figdir / continuation, region))
                node.append(placeholder(f"\n\n![{region['alt']}](figures/{continuation})\n\n"))
            for caption in captions:
                node.append(caption)
    return notes


def html_to_md(
    html: str, base_url: str, figdir: Path, archive_images: dict[str, bytes] | None = None,
    *, pdf: Path | None = None, slug: str = "",
) -> tuple[str, list[str]]:
    """LaTeXML/plain HTML → Markdown. Math → placeholders → LaTeX, so markdownify can't escape it."""
    soup = BeautifulSoup(html, "html.parser")
    root = soup.find("article", class_="ltx_document") or soup.body or soup
    warnings: list[str] = []
    pieces: list[str] = []

    def placeholder(md: str) -> str:
        pieces.append(md)
        return f"MDPIECE{len(pieces) - 1}X"

    errata = _read_errata() if slug else {}
    if spec := errata.get("html_duplicate_appendix", {}).get(slug):
        warnings.append(_remove_html_appendix_copy(root, spec))
    if pdf is not None and (spec := errata.get("html_pdf_figure_crops", {}).get(slug)):
        warnings.extend(_insert_html_pdf_crops(root, pdf, figdir, spec, placeholder))

    if errors := len(root.select(".ltx_ERROR")):
        warnings.append(f"LaTeXML báo {errors} lỗi chuyển đổi (macro không hỗ trợ) — đối chiếu đoạn đó với paper.pdf.")
    for tag in root.find_all(["script", "style", "nav", "button", "header", "footer"]):
        tag.decompose()
    _unwrap_pictures(root, soup)
    for tag in root.select(".ltx_tag"):  # "1Introduction" → "1 Introduction", "Figure 1:" spacing
        tag.append(" ")

    for bibliography in root.select(".ltx_bibliography"):
        bibliography.insert_after(placeholder(f"\n\n{REFERENCES_END}\n\n"))

    _listings(root, placeholder)

    for table in root.select("table.ltx_equation, table.ltx_equationgroup, table.ltx_eqn_table"):
        if not _attached(table, root):  # inner table of an already-replaced group
            continue
        in_cell = table.find_parent(["td", "th"]) is not None
        lines = []
        for tr in table.find_all("tr"):
            maths = [_tex(m, in_cell) for m in tr.find_all("math")]
            if maths:
                tag = tr.find(class_="ltx_eqn_eqno")
                number = tag.get_text(strip=True) if tag else ""
                formula = " ".join(maths)
                formula = f"${' '.join(formula.split())}$" if in_cell else f"$${formula}$$"
                lines.append(formula + (f" {number}" if number else ""))
            elif text := tr.get_text(" ", strip=True):
                lines.append(text)
        p = soup.new_tag("p")
        p.string = placeholder(("<br>" if in_cell else "\n\n").join(lines))
        table.replace_with(p)
    for m in root.find_all("math"):
        in_cell = m.find_parent(["td", "th"]) is not None
        tex = _tex(m, in_cell)
        if m.get("display") == "block" and not in_cell:
            m.replace_with(placeholder(f"\n\n$${tex}$$\n\n"))
        else:  # one line, so inline math can't break a Markdown table row
            m.replace_with(placeholder(f"${' '.join(tex.split())}$"))

    _lift_footnotes(root, soup)
    warnings.extend(_ambiguous_refs(root))
    _flatten_nested_tables(root, soup)
    _expand_rowspans(root)

    figdir.mkdir(parents=True, exist_ok=True)
    used_names: set[str] = set()
    for n, el in enumerate(root.find_all(["img", "object"]), 1):
        src = el.get("src") or el.get("data")
        if not src or src.startswith("data:") or (el.name == "object" and "image" not in el.get("type", "image")):
            continue
        size = [int(v) for v in (el.get("width"), el.get("height")) if v and v.isdigit()]
        if size and max(size) < GLYPH_PT:  # icons / inline glyph images
            continue
        url = urljoin(base_url, src)
        ext = Path(urlparse(url).path).suffix.lower()
        stem = f"img-{n:02d}"
        if c := _figure_caption(el):
            stem = f"{c[0]}-{c[1]:02d}"
        name, k = f"{stem}{ext if ext in IMAGE_EXTS else '.png'}", 1
        while name in used_names:  # sub-figures: fig-03-2.svg, fig-03-3.svg …
            k += 1
            name = f"{stem}-{k}{ext if ext in IMAGE_EXTS else '.png'}"
        used_names.add(name)
        try:
            body, _ = http_get(url)
        except RuntimeError as e:
            body = archive_images.get(url) if archive_images is not None else None
            if body is None:
                warnings.append(f"Không tải được hình {url}: {e}")
            else:
                warnings.append(f"Đã dùng ảnh từ source.tar.gz đã đối chiếu PDF: {url}.")
        target = url
        if body is not None:
            write_atomic(figdir / name, body)
            target = f"figures/{name}"
        img = soup.new_tag("img", src=target, alt=el.get("alt", "") or el.get("id", ""))
        el.replace_with(img)

    md = _Converter(heading_style="ATX", bullets="-").convert_soup(root)
    md = re.sub(r"MDPIECE(\d+)X", lambda m: pieces[int(m[1])], md)
    return md, warnings


def _caption(text: str, strict: bool = False) -> tuple[str, int] | None:
    """'**Fig. 2.** Architecture…' → ('fig', 2); 'TABLE 3 …' → ('table', 3).
    strict: require 'N.'/'N:' so body text like 'Fig. 29 shows…' is not taken for a caption."""
    m = (CAPTION_STRICT_RE if strict else CAPTION_RE).match(text.lstrip("*_ #"))
    return ("fig" if m[1].lower().startswith("fig") else "table", int(m[2])) if m else None


def _gap(pic: pymupdf.Rect, cap: pymupdf.Rect) -> float | None:
    """Vertical gap between a picture and a caption above/below it; None if not aligned."""
    if min(pic.x1, cap.x1) - max(pic.x0, cap.x0) <= 0:
        return None
    below, above = cap.y0 - pic.y1, pic.y0 - cap.y1
    gap = below if below >= -GAP_TOLERANCE_PT else above if above >= -GAP_TOLERANCE_PT else None
    return gap if gap is not None and gap <= MAX_CAPTION_GAP_PT else None


def _pdf_table_crop(
    page: pymupdf.Page, text: str, boxes: list[dict], figdir: Path, spec: dict
) -> tuple[int, int, str] | None:
    """Preserve a verified table region when text extraction loses its layout or glyphs."""
    rect = pymupdf.Rect(spec["rect"])
    if rect.is_empty or not page.rect.contains(rect):
        return None
    spans = [
        tuple(b["pos"])
        for b in boxes
        if b["pos"][0] < b["pos"][1] and rect.contains(pymupdf.Rect(b["bbox"]))
    ]
    if not spans or any(end != start for (_, end), (start, _) in zip(spans, spans[1:])):
        return None
    start, end = spans[0][0], spans[-1][1]
    if spec["anchor"] not in text[start:end]:
        return None
    num = spec["table"]
    name = f"table-{num:02d}.png"
    page.get_pixmap(dpi=FIGURE_DPI, clip=rect).save(figdir / name)
    return start, end, f"\n\n![Table {num}](figures/{name})\n\n"


def _read_errata() -> dict:
    if not ERRATA_FILE.exists():
        return {}
    try:
        return json.loads(ERRATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"{ERRATA_FILE}: {e}")


def _archive_images(folder: Path, slug: str) -> dict[str, bytes]:
    """Read only the verified image members of a version-pinned source archive."""
    spec = _read_errata().get("html_archive_images", {}).get(slug)
    archive = folder / "source.tar.gz"
    if spec is None or not archive.exists():
        return {}
    names = set(spec["members"])
    images: dict[str, bytes] = {}
    with archive.open("rb") as stream:
        digest = hashlib.sha256()
        while chunk := stream.read(65536):
            digest.update(chunk)
        if digest.hexdigest() != spec["archive_sha256"]:
            raise RuntimeError(f"{archive}: source archive SHA-256 differs from verified errata")
        stream.seek(0)
        with tarfile.open(fileobj=stream, mode="r|gz") as source:
            for member in source:
                if member.name not in names or not member.isfile():
                    continue
                with source.extractfile(member) as image:
                    images[urljoin(spec["base_url"], member.name)] = image.read()
                names.remove(member.name)
                if not names:
                    break
    if names:
        raise RuntimeError(f"{archive}: missing verified image members {', '.join(sorted(names))}")
    return images


def _restore_html_figures(pdf: Path, figdir: Path, slug: str, md: str) -> tuple[str, list[str]]:
    spec = _read_errata().get("html_pdf_figure_crops", {}).get(slug, {})
    crops = [(name, crop) for name, crop in spec.get("figures", {}).items() if "element_id" not in crop]
    if not crops:
        return md, []
    notes = []
    with _open_crop_pdf(pdf, spec) as doc:
        for name, crop in crops:
            ref = f"(figures/{name})"
            if md.count(ref) != 1:
                raise RuntimeError(f"{slug}: unmatched HTML figure crop for {name}")
            old = figdir / name
            new = old.with_suffix(".png")
            notes.append(_write_html_pdf_crop(doc, new, crop))
            if old != new:
                old.unlink(missing_ok=True)
            md = md.replace(ref, f"(figures/{new.name})")
    return md, notes


def pdf_to_md(pdf: Path, figdir: Path, slug: str) -> tuple[str, list[str]]:
    """pymupdf4llm layout → Markdown. Figures = page crops of the layout's picture boxes, grouped by
    their 'Fig./Table N' caption, so multi-part and vector figures come out whole and with labels.
    Pictures with no caption (author photos, logos) are dropped unless large; glyph-sized pictures
    (math typeset as images in old PDFs) become a 'see page N' marker."""
    figdir.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(pdf)
    chunks = pymupdf4llm.to_markdown(doc, page_chunks=True, header=False, footer=False, use_ocr=False)
    pages_md, dropped = [], 0
    errata = _read_errata()
    table_crops = errata.get("pdf_table_crops", {}).get(slug, {})
    figure_crops = errata.get("pdf_figure_crops", {}).get(slug, {})
    crop_notes = []
    for pno, chunk in enumerate(chunks, 1):
        page, text, boxes = doc[pno - 1], chunk["text"], chunk["page_boxes"]
        figure_overrides = figure_crops.get(str(pno), {}).copy()
        table_crop = None
        if spec := table_crops.get(str(pno)):
            table_crop = _pdf_table_crop(page, text, boxes, figdir, spec)
            if table_crop is None:
                crop_notes.append(f"Erratum không khớp: vùng Table {spec['table']} trên trang {pno}.")
            else:
                start, end, _ = table_crop
                boxes = [b for b in boxes if not (start <= b["pos"][0] < end)]
                crop_notes.append(f"Đã giữ Table {spec['table']} theo ảnh cắt trang {pno} để bảo toàn bố cục và ký hiệu.")
        captions = []  # (rect, kind, number, text position, caption text to re-insert | None)
        groups: dict[int, list[pymupdf.Rect]] = {}
        for b in boxes:
            chunk_text = text[b["pos"][0]:b["pos"][1]]
            if b["class"] in ("caption", "text"):  # layout model sometimes labels a caption as plain text
                if cap := _caption(chunk_text, strict=b["class"] == "text"):
                    captions.append((pymupdf.Rect(b["bbox"]), *cap, b["pos"][0], None))
            elif b["class"] == "picture" and (m := EMBEDDED_CAPTION_RE.search(chunk_text)):
                # caption swallowed into the picture box: its text only survives in the stripped
                # "picture text" comment, so put it back under the image
                caption_text = " ".join(chunk_text[m.start(1):].split("<!--")[0].replace("<br>", " ").split())
                captions.append((pymupdf.Rect(b["bbox"]), *_caption(m[1], strict=True), b["pos"][0], caption_text))
                groups[len(captions) - 1] = [pymupdf.Rect(b["bbox"])]
        lone, glyphs = [], []
        embedded = {(*c[0],) for c in captions if c[4]}
        for b in (b for b in boxes if b["class"] == "picture"):
            r = pymupdf.Rect(b["bbox"])
            if (*r,) in embedded:
                continue
            if max(r.width, r.height) < GLYPH_PT:
                glyphs.append((r, b["pos"][0]))
                continue
            gaps = [(g, i) for i, c in enumerate(captions) if not c[4] and (g := _gap(r, c[0])) is not None]
            if gaps:
                groups.setdefault(min(gaps)[1], []).append(r)
            elif r.width >= LONE_FIGURE_PT[0] and r.height >= LONE_FIGURE_PT[1]:
                lone.append((r, b["pos"][0]))
            else:
                dropped += 1

        inserts: list[tuple[int, str]] = []
        figure_areas = []

        def crop(rect: pymupdf.Rect, name: str, alt: str, pos: int, caption_text: str | None = None) -> None:
            if spec := figure_overrides.pop(name, None):
                verified = pymupdf.Rect(spec["rect"])
                if verified.is_empty or not page.rect.contains(verified):
                    crop_notes.append(f"Erratum không khớp: vùng {name} trên trang {pno}.")
                    return
                rect = verified
                crop_notes.append(f"Đã giữ {name} theo ảnh cắt trang {pno} để tách đúng hình.")
            path = figdir / name
            if path.exists():  # same number twice (continued figure) → keep both
                path = figdir / f"{path.stem}-p{pno:03d}.png"
            page.get_pixmap(dpi=FIGURE_DPI, clip=rect + (-2, -2, 2, 2)).save(path)
            figure_areas.append(rect)
            below = f"**{caption_text}**\n\n" if caption_text else ""
            inserts.append((pos, f"\n\n![{alt}](figures/{path.name})\n\n{below}"))

        for i, rects in groups.items():
            _, kind, num, pos, caption_text = captions[i]
            union = rects[0]
            for r in rects[1:]:
                union = union | r
            crop(union, f"{kind}-{num:02d}.png", f"{'Fig.' if kind == 'fig' else 'Table'} {num}", pos, caption_text)
        for name, spec in tuple(figure_overrides.items()):
            anchor = spec.get("anchor")
            if not anchor or text.count(anchor) != 1:
                crop_notes.append(f"Erratum không khớp: neo {name} trên trang {pno}.")
                continue
            crop(page.rect, name, f"Fig. {int(Path(name).stem.split('-')[1])}", text.index(anchor))
        for k, (r, pos) in enumerate(lone, 1):
            crop(r, f"p{pno:03d}-{k}.png", f"Hình không caption, trang {pno}", pos)
        for r, pos in glyphs:
            if not any(area.contains(r) for area in figure_areas):
                inserts.append((pos, f"⟦ký hiệu/công thức dạng ảnh — xem trang {pno}⟧"))
        changes = [(pos, pos, value) for pos, value in inserts]
        if table_crop is not None:
            changes.append(table_crop)
        for start, end, value in sorted(changes, key=lambda x: (x[0], x[1]), reverse=True):
            text = text[:start] + value + text[end:]
        pages_md.append(f"<!-- page {pno} -->\n\n{text}")

    md = "\n\n".join(pages_md)
    md = re.sub(r"<!-- Start of picture text -->.*?<!-- End of picture text -->", "", md, flags=re.S)
    md = re.sub(r"(⟦[^⟧]+⟧)(\s*\1)+", r"\1", md)  # one marker per run of fragments on a page
    warnings = [
        "Engine pdf: ký hiệu toán (×, chỉ số, dấu âm, biến) có thể bị mất. Mọi số liệu/công thức phải "
        f"đối chiếu trang render (`uv run scripts/paper_pdf.py render {slug} <trang>`).",
    ]
    warnings.extend(crop_notes)
    if dropped:
        warnings.append(f"Đã bỏ {dropped} ảnh nhỏ không có caption Fig./Table (ảnh tác giả, logo, nhãn rời).")
    if sum(len(c["text"]) for c in chunks) < 500 * len(chunks):
        warnings.append("Rất ít text trên mỗi trang — có thể là PDF scan; đọc bằng trang render.")
    return md, warnings


def drop_references(md: str) -> str:
    """Cut References, bounded by the HTML bibliography section or the next Markdown heading."""
    lines = md.splitlines()
    start = next((i for i, line in enumerate(lines) if REFERENCES_RE.match(line)), None)
    if start is None:
        return md.replace(REFERENCES_END, "")
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i] == REFERENCES_END or lines[i].startswith("#")),
        len(lines),
    )
    note = "_[Đã bỏ danh sách References — tra số trích dẫn [n] trong bản gốc.]_"
    return "\n".join(line for line in lines[:start] + [lines[start], "", note, ""] + lines[end:] if line != REFERENCES_END)


def apply_errata(slug: str, md: str) -> tuple[str, list[str]]:
    entries = _read_errata().get(slug, [])
    warnings: list[str] = []
    applied: dict[str, tuple[list[str], int]] = {}
    for entry in entries:
        find, replace, count, page, why = (entry[k] for k in ("find", "replace", "count", "page", "why"))
        found = md.count(find)
        if found != count:
            warnings.append(f"Erratum không khớp ({found}/{count} chỗ), chưa áp dụng: {why}")
            continue
        md = md.replace(find, replace)
        pages, total = applied.get(why, ([], 0))
        if page not in pages:
            pages.append(page)
        applied[why] = pages, total + found
    warnings.extend(
        f"Đã sửa theo paper.pdf trang {', '.join(pages)}: {why} ({total} chỗ; scripts/paper_errata.json)."
        for why, (pages, total) in applied.items()
    )
    return md, warnings


def check_output(md: str, figdir: Path) -> list[str]:
    warnings: list[str] = []
    if figdir.exists():
        names = sorted(p.name for p in figdir.iterdir() if p.is_file() and f"figures/{p.name}" not in md)
        if names:
            warnings.append(
                f"{len(names)} file trong figures/ không được nhúng vào paper.md: "
                f"{', '.join(names[:5])}{' …' if len(names) > 5 else ''}."
            )
    lines = md.splitlines()
    fence, expected, bad_rows = False, None, 0
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fence = not fence
            expected = None
            continue
        if fence:
            continue
        if not line.startswith("|"):
            expected = None
            continue
        if i + 1 < len(lines) and re.match(r"^\|\s*-{3}", lines[i + 1]):
            expected = len(re.findall(r"(?<!\\)\|", lines[i + 1]))
        if expected is not None and len(re.findall(r"(?<!\\)\|", line)) != expected:
            bad_rows += 1
    if bad_rows:
        warnings.append(
            f"{bad_rows} hàng bảng có số ô khác dòng phân cách (lệch cột) — đối chiếu bảng với paper.pdf."
        )
    return warnings


def convert(t: dict, engine: str, force: bool) -> str:
    folder = paper_folder(t["slug"])
    out, figdir = folder / "paper.md", folder / "figures"
    pdf, html_file = folder / "paper.pdf", folder / "paper.html"
    if not pdf.exists() and not html_file.exists():
        raise RuntimeError(f"no paper.pdf/paper.html in {folder.relative_to(ROOT)} — run fetch_papers.py --only {t['ids'][0]}")
    if out.exists() and not force:
        return "skipped (paper.md exists; --force to redo)"
    if figdir.exists():
        shutil.rmtree(figdir)

    md, warnings, used = None, [], None
    if engine in ("auto", "html") and t["arxiv_id"]:
        spec = _read_errata().get("html_duplicate_appendix", {}).get(t["slug"], {})
        html_id = spec.get("arxiv_id", t["arxiv_id"])
        for pattern in ARXIV_HTML:
            url = pattern.format(html_id)
            try:
                body, _ = http_get(url)
            except RuntimeError as e:
                warnings.append(f"{url}: {e}")
                continue
            html = body.decode("utf-8", errors="replace")
            if "ltx_document" not in html:
                warnings.append(f"{url}: không phải trang LaTeXML")
                continue
            md, w = html_to_md(html, url, figdir, _archive_images(folder, t["slug"]), pdf=pdf, slug=t["slug"])
            warnings, used = w, f"html ({url})"
            break
    elif engine in ("auto", "html") and html_file.exists():
        md, warnings = html_to_md(html_file.read_text(encoding="utf-8", errors="replace"), t["url"], figdir)
        used = "html (paper.html)"
    if md is None:
        if engine == "html":
            raise RuntimeError("html engine unavailable: " + "; ".join(warnings or ["no arXiv id / paper.html"]))
        if not pdf.exists():
            raise RuntimeError("no paper.pdf for pdf engine")
        fallback = [f"Không có HTML arXiv, dùng PDF ({'; '.join(warnings)})."] if warnings else []
        md, warnings = pdf_to_md(pdf, figdir, t["slug"])
        warnings, used = fallback + warnings, f"pdf (pymupdf4llm {pymupdf4llm.__version__})"
    md = drop_references(md)
    if used.startswith("html"):
        md, notes = _restore_html_figures(pdf, figdir, t["slug"], md)
        warnings.extend(notes)
    md, notes = apply_errata(t["slug"], md)
    warnings = warnings + notes + check_output(md, figdir)

    if not any(figdir.iterdir()):
        figdir.rmdir()
    original = pdf.name if pdf.exists() else html_file.name
    write_atomic(out, assemble(t, used, original, warnings, md).encode())
    figs = len(list(figdir.iterdir())) if figdir.exists() else 0
    return f"{used}; {figs} figures; {len(warnings)} warnings"


def wrap_long_lines(lines: list[str]) -> list[str]:
    """Split prose lines longer than MAX_LINE_CHARS at sentence ends. Markdown still renders one
    paragraph, but line-based readers (agents read paper.md by line range) no longer truncate."""
    out, fence = [], False
    for line in lines:
        if line.startswith("```"):
            fence = not fence
        if fence or len(line) <= MAX_LINE_CHARS or line.lstrip().startswith(("|", "#", "!", "<", "$")):
            out.append(line)
            continue
        chunk = ""
        for sentence in SENTENCE_END_RE.split(line):
            if chunk and len(chunk) + 1 + len(sentence) > MAX_LINE_CHARS:
                out.append(chunk)
                chunk = sentence
            else:
                chunk = f"{chunk} {sentence}" if chunk else sentence
        out.append(chunk)
    return out


def assemble(t: dict, engine: str, original: str, warnings: list[str], body: str) -> str:
    body = re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"
    lines = wrap_long_lines(body.splitlines())
    headings, fence = [], False
    for i, line in enumerate(lines):
        if line.startswith("```"):
            fence = not fence
        elif not fence and (m := re.match(r"(#{1,6})\s+(.+?)\s*#*$", line)):
            headings.append((i, len(m[1]), re.sub(r"[*_`]", "", m[2]).strip()))
    header = [
        "<!-- Generated by scripts/paper_to_md.py — do not edit; re-run with --force. -->",
        f"> **{', '.join(t['ids'])}** · {t['title']}",
        f"> Nguồn: {t['url']} · Engine: {engine} · Bản gốc: `{original}`",
        *(f"> ⚠ {w}" for w in warnings),
        "",
        "**Mục lục** (số dòng trong file này)",
        "",
    ]
    offset = len(header) + len(headings) + 3  # toc rows + blank + "---" + blank
    toc = [f"{'  ' * (level - 1)}- L{offset + i + 1}: {title}" for i, level, title in headings]
    return "\n".join(header + toc + ["", "---", ""] + lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("papers", nargs="*", help="paper IDs (P1.1) or slugs")
    ap.add_argument("--all", action="store_true", help="every paper already downloaded")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--engine", choices=("auto", "html", "pdf"), default="auto")
    args = ap.parse_args()
    if bool(args.papers) == args.all:
        ap.error("give paper IDs/slugs or --all")

    targets = build_targets()
    if args.all:
        targets = [t for t in targets if paper_folder(t["slug"]).is_dir()]
    else:
        by_key = {k: t for t in targets for k in (t["slug"], *t["ids"])}
        if unknown := [k for k in args.papers if k not in by_key]:
            sys.exit(f"unknown IDs/slugs: {unknown}")
        targets = list({id(by_key[k]): by_key[k] for k in args.papers}.values())

    failed = 0
    for n, t in enumerate(targets, 1):
        tag = f"[{n}/{len(targets)}] {','.join(t['ids'])} {t['slug']}"
        try:
            print(f"{tag}: {convert(t, args.engine, args.force)}", flush=True)
        except RuntimeError as e:
            failed += 1
            print(f"{tag}: FAILED {e}", flush=True)
    print(f"done: {len(targets) - failed} ok, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
