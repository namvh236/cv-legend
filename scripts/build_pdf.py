#!/usr/bin/env python3
"""Render the publish files of one paper to PDF (A4, Vietnamese, Noto fonts).

    uv run scripts/build_pdf.py <slug> [--only overview|deep] [--no-lint]

Input : results/<NN-group>/<slug>/<slug>.md (+ figures/); a paper still on the old pair builds <slug>-overview.md and <slug>-deep.md instead
Output: results/<NN-group>/<slug>/<slug>.pdf (or <slug>-overview.pdf, <slug>-deep.pdf)
The linter (scripts/lint_guide.py) runs first; any `error` blocks rendering.

Layout is done block by block with pymupdf.Story so that tables and figures never
split across pages (tables longer than a page are split by rows with the header
repeated) and headings never end a page.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

import io
import markdown
import pymupdf
from bs4 import BeautifulSoup, Tag

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_papers import ROOT, result_folder  # noqa: E402
from lint_guide import lint_slug  # noqa: E402

FONTS = Path(__file__).resolve().parent / "fonts"

PAGE = pymupdf.paper_rect("a4")
MARGIN_X, MARGIN_TOP, MARGIN_BOTTOM = 60.0, 64.0, 62.0
BODY = pymupdf.Rect(MARGIN_X, MARGIN_TOP, PAGE.x1 - MARGIN_X, PAGE.y1 - MARGIN_BOTTOM)
TEXT_W = BODY.width

KIND_LABEL = {"overview": "Tổng quan", "deep": "Phân tích chuyên sâu", "doc": "Phân tích"}
SMALL_SECTIONS = {"tài liệu tham khảo", "thuật ngữ"}
# (gap before, gap after) in pt
GAPS = {"h1": (0, 10), "h2": (20, 6), "h3": (12, 4), "p": (0, 7), "ul": (0, 7), "ol": (0, 7),
        "blockquote": (0, 7), "pre": (2, 8), "table": (2, 10), "figure": (4, 10), "eq": (2, 9)}
KEEP_NEXT_MIN = 100.0  # headings need this much space below, else new page

CSS = """
@font-face { font-family: body; src: url(NotoSerif-Regular.ttf); }
@font-face { font-family: body; font-weight: bold; src: url(NotoSerif-Bold.ttf); }
@font-face { font-family: body; font-style: italic; src: url(NotoSerif-Italic.ttf); }
@font-face { font-family: body; font-weight: bold; font-style: italic; src: url(NotoSerif-BoldItalic.ttf); }
@font-face { font-family: head; font-weight: bold; src: url(NotoSans-Bold.ttf); }
@font-face { font-family: mono; src: url(NotoSansMono-Regular.ttf); }
body { margin: 0; padding: 0; font-family: body; font-size: 10.5pt; line-height: 1.42; color: #222222; }
h1 { font-family: head; font-weight: bold; font-size: 19pt; line-height: 1.25; color: #1f3a5f; margin: 0; }
h2 { font-family: head; font-weight: bold; font-size: 13.5pt; line-height: 1.3; color: #1f3a5f; margin: 0; }
h3 { font-family: head; font-weight: bold; font-size: 11pt; line-height: 1.3; color: #1f3a5f; margin: 0; }
p { margin: 0; }
ul, ol { margin: 0; padding-left: 16pt; }
li { margin: 0 0 3pt 0; }
a { color: #1f3a5f; text-decoration: underline; }
blockquote { margin: 0 0 0 8pt; padding-left: 8pt; border-left: 2pt solid #9aa7b8; }
code { font-family: mono; font-size: 9pt; }
pre { font-family: mono; font-size: 8.8pt; line-height: 1.35; background-color: #f2f4f7; padding: 5pt 7pt; margin: 0; }
table { border-collapse: collapse; margin: 0; font-size: 9.2pt; line-height: 1.3; }
th { font-family: head; font-weight: bold; white-space: nowrap; background-color: #e9edf2; border: 0.6pt solid #b9c1cc; padding: 3pt 5pt; text-align: left; }
td { border: 0.6pt solid #b9c1cc; padding: 3pt 5pt; }
.fig { text-align: center; }
.eq { text-align: center; }
.cap { font-size: 9.2pt; line-height: 1.35; color: #444444; text-align: left; margin-top: 3pt; }
.small li, .small p { font-size: 9.2pt; line-height: 1.35; }
.hf { font-family: body; font-size: 8.5pt; color: #666666; }
"""


class Pager:
    """Sequential block layout over a pymupdf.DocumentWriter."""

    def __init__(self, out: Path, archive: pymupdf.Archive, header: str) -> None:
        self.writer = pymupdf.DocumentWriter(str(out))
        self.archive = archive
        self.header = header
        self.page_no = 0
        self.dev = None
        self.y = BODY.y0
        self.links: list[tuple[int, pymupdf.Rect, str]] = []
        self.headings: list[tuple[int, str, int]] = []
        self.warnings: list[str] = []

    def story(self, html: str) -> pymupdf.Story:
        return pymupdf.Story(html=html, user_css=CSS, archive=self.archive)

    def new_page(self) -> None:
        if self.dev is not None:
            self.writer.end_page()
        self.page_no += 1
        self.dev = self.writer.begin_page(PAGE)
        self.y = BODY.y0
        if self.page_no > 1:
            self._stamp(pymupdf.Rect(MARGIN_X, 30, PAGE.x1 - MARGIN_X, 52), f'<p class="hf">{self.header}</p>')
        self._stamp(pymupdf.Rect(MARGIN_X, PAGE.y1 - 44, PAGE.x1 - MARGIN_X, PAGE.y1 - 24),
                    f'<p class="hf" style="text-align:center">{self.page_no}</p>')

    def _stamp(self, rect: pymupdf.Rect, html: str) -> None:
        st = self.story(html)
        st.place(rect)
        st.draw(self.dev)

    def finish(self) -> None:
        if self.dev is not None:
            self.writer.end_page()
        self.writer.close()

    def _collect(self, st: pymupdf.Story) -> None:
        page = self.page_no

        def cb(pos) -> None:  # noqa: ANN001
            if pos.href:
                self.links.append((page, pymupdf.Rect(pos.rect), pos.href))
            elif pos.heading and pos.open_close == 1 and pos.text:
                self.headings.append((pos.heading, pos.text, page))

        st.element_positions(cb, {})

    def fits(self, html: str, kind: str) -> bool:
        """True when the block fits entirely in the space left on the current page."""
        y = self.y + (GAPS[kind][0] if self.y > BODY.y0 else 0)
        more, filled = self.story(html).place(pymupdf.Rect(BODY.x0, y, BODY.x1, BODY.y1))
        return not more and pymupdf.Rect(filled).y1 <= BODY.y1 + 0.5

    def place(self, html: str, kind: str, *, avoid_split: bool = False, keep_next: bool = False) -> None:
        before, after = GAPS[kind]
        if self.dev is None:
            self.new_page()
        if self.y > BODY.y0:
            self.y += before
        if keep_next and BODY.y1 - self.y < KEEP_NEXT_MIN and self.y > BODY.y0:
            self.new_page()
        st = self.story(html)
        first = True
        while True:
            rect = pymupdf.Rect(BODY.x0, self.y, BODY.x1, BODY.y1)
            more, filled = st.place(rect)
            filled = pymupdf.Rect(filled)
            overflow = filled.y1 > rect.y1 + 0.5  # Story never splits images and then reports no overflow
            if (more or overflow) and first and avoid_split and self.y > BODY.y0 + 1:
                test = self.story(html)
                m2, f2 = test.place(BODY)
                if not m2 and pymupdf.Rect(f2).y1 <= BODY.y1 + 0.5:  # fits on a fresh page: move there
                    self.new_page()
                    st = self.story(html)
                    continue
            if overflow:
                self.warnings.append(f"block of kind {kind} overflows the page bottom")
            if more and filled.height < 1:
                if self.y <= BODY.y0 + 1:
                    raise RuntimeError("block does not fit on an empty page")
                self.new_page()
                st = self.story(html)
                continue
            self._collect(st)
            st.draw(self.dev)
            self.y = filled.y1 + after
            if not more:
                return
            first = False
            self.new_page()
            if avoid_split:
                self.warnings.append(f"block of kind {kind} splits across pages")


MAX_FIG_H = 330.0  # tall figures (e.g. a vertical architecture diagram) are scaled down to this height


def img_width(path: Path) -> float:
    pm = pymupdf.Pixmap(str(path))
    w = TEXT_W if pm.width >= 1000 else min(TEXT_W, max(300.0, pm.width * 0.65))
    return min(w, MAX_FIG_H * pm.width / pm.height)


MATH_TEXT_COLOR = "#222222"
_math_cache: dict[tuple[str, float, float], tuple[bytes, float, float, float]] = {}


def render_math(tex: str, size: float, pady: float) -> tuple[bytes, float, float, float]:
    """LaTeX (matplotlib mathtext, STIX fonts) -> transparent PNG. Returns (png, width, height, descent) in pt.
    pady is the vertical padding; inline math keeps it small so the image stays inside the line box."""
    key = (tex, size, pady)
    if key in _math_cache:
        return _math_cache[key]
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib.figure import Figure
    from matplotlib.font_manager import FontProperties
    from matplotlib.mathtext import MathTextParser

    matplotlib.rcParams["mathtext.fontset"] = "stix"
    tex = re.sub(r"\\(mathbf|mathcal|mathrm|mathit|mathbb)\s+([A-Za-z0-9])", r"\\\1{\2}", tex)  # mathtext needs \mathbf{x}, not \mathbf x
    expr = f"${tex}$"
    w, h, d, _, _ = MathTextParser("path").parse(expr, dpi=72, prop=FontProperties(size=size))
    padx = 0.6
    wt, ht = w + 2 * padx, h + 2 * pady
    fig = Figure(figsize=(wt / 72, ht / 72), dpi=300)
    fig.patch.set_alpha(0)
    fig.text(padx / wt, (pady + d) / ht, expr, fontsize=size, color=MATH_TEXT_COLOR)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=300, transparent=True)
    res = (buf.getvalue(), wt, ht, d + pady)
    _math_cache[key] = res
    return res


def inject_math(text: str, arch: pymupdf.Archive) -> tuple[str, dict[str, str]]:
    """Replace $$..$$ and $..$ by placeholders; returns text and placeholder -> <img> HTML."""
    repl: dict[str, str] = {}

    def add(tex: str, size: float, display: bool) -> str:
        png, w, h, d = render_math(tex.strip(), size, 3.0 if display else 0.8)
        name = f"math{len(repl)}.png"
        arch.add(png, name)
        if display:
            html = f'<div class="eq"><img src="{name}" width="{w:.1f}" height="{h:.1f}"/></div>'
            key = f"@@MATHD{len(repl)}@@"
        else:
            html = f'<img src="{name}" width="{w:.1f}" height="{h:.1f}" style="vertical-align:-{d:.1f}pt"/>'
            key = f"@@MATHI{len(repl)}@@"
        repl[key] = html
        return key

    text = re.sub(r"\$\$(.+?)\$\$", lambda m: "\n\n" + add(m.group(1), 12.5, True) + "\n\n", text, flags=re.S)
    text = re.sub(r"(?<![\\$])\$([^$\n]+?)\$(?!\$)", lambda m: add(m.group(1), 11, False), text)
    return text, repl


def only_child(tag: Tag, name: str) -> Tag | None:
    kids = [c for c in tag.children if not (isinstance(c, str) and not c.strip())]
    return kids[0] if len(kids) == 1 and isinstance(kids[0], Tag) and kids[0].name == name else None


SPLIT_MIN_SPACE = 0.25  # a table that does not fit moves to the next page unless this share of the page is free
SPLIT_MIN_ROWS = 3  # data rows that must fit in the first chunk


def table_chunks(pager: Pager, table: Tag) -> list[str]:
    """Whole table if it fits where it is. Otherwise row chunks with the header repeated:
    the first chunk fills the space left on this page (when enough is left), later chunks fill fresh pages."""
    whole = str(table)
    rect0 = pymupdf.Rect(BODY.x0, pager.y + GAPS["table"][0], BODY.x1, BODY.y1)
    if not pager.story(whole).place(rect0)[0]:
        return [whole]
    fits_fresh_page = not pager.story(whole).place(BODY)[0]
    head = table.find("thead")
    rows = table.find("tbody").find_all("tr") if table.find("tbody") else table.find_all("tr")[1:]

    def build(rs: list[Tag]) -> str:
        return f"<table>{head or ''}<tbody>{''.join(str(r) for r in rs)}</tbody></table>"

    def fits(rs: list[Tag], rect: pymupdf.Rect) -> bool:
        return not pager.story(build(rs)).place(rect)[0]

    chunks: list[list[Tag]] = []
    cur: list[Tag] = []
    rect = rect0
    if fits_fresh_page and (rect0.height < SPLIT_MIN_SPACE * BODY.height or len(rows) < 2 * SPLIT_MIN_ROWS):
        return [whole]  # move the whole table to a fresh page
    for r in rows:
        if cur and not fits(cur + [r], rect):
            if not chunks and len(cur) < SPLIT_MIN_ROWS and fits_fresh_page:
                return [whole]
            chunks.append(cur)
            cur, rect = [], BODY
        cur.append(r)
    if cur:
        chunks.append(cur)
    if len(chunks) > 1 and len(chunks[-1]) == 1 and len(chunks[-2]) > SPLIT_MIN_ROWS:
        chunks[-1].insert(0, chunks[-2].pop())  # never leave a single row alone on the last page
    return [build(c) for c in chunks]


def render(md_path: Path, out: Path, kind: str, slug: str) -> Pager:
    text = md_path.read_text(encoding="utf-8")
    arch = pymupdf.Archive(str(FONTS))
    arch.add(str(md_path.parent))
    text, math_html = inject_math(text, arch)
    html = markdown.markdown(text, extensions=["tables", "fenced_code"])
    for key, img in math_html.items():
        html = html.replace(f"<p>{key}</p>", img).replace(key, img)
    soup = BeautifulSoup(html, "html.parser")
    h1 = soup.find("h1")
    title = h1.get_text(" ", strip=True) if h1 else slug
    if m := re.search(r"\(([^()]+)\)\s*$", title):
        short = m.group(1)
    else:
        short = title.split(":")[0]
    pager = Pager(out, arch, f"{short} · {KIND_LABEL[kind]}")
    section = ""
    nodes = [n for n in soup.children if isinstance(n, Tag)]
    i = 0
    while i < len(nodes):
        n = nodes[i]
        i += 1
        name = n.name
        if name == "hr":
            continue
        if name in ("h1", "h2", "h3"):
            if name == "h2":
                section = re.sub(r"^\d+\.\s*", "", n.get_text(strip=True)).lower()
            pager.place(str(n), name, keep_next=True)
        elif name == "p":
            img = only_child(n, "img")
            if img is not None:
                src = md_path.parent / img["src"]
                cap = ""
                if i < len(nodes) and nodes[i].name == "p" and only_child(nodes[i], "em") is not None:
                    cap = f'<p class="cap">{nodes[i].decode_contents()}</p>'
                    i += 1
                w = img_width(src)
                fig = f'<div class="fig"><img src="{img["src"]}" width="{w:.0f}"/></div>{cap}'
                if pager.y > BODY.y0 + 1 and not pager.fits(fig, "figure"):
                    # the figure moves to the next page: fill the gap with the paragraphs that follow it
                    page0 = pager.page_no
                    while (i < len(nodes) and nodes[i].name == "p" and only_child(nodes[i], "img") is None
                           and not nodes[i].get_text(strip=True).endswith(":") and BODY.y1 - pager.y > 60
                           and pager.page_no == page0):
                        pager.place(str(nodes[i]), "p")
                        i += 1
                pager.place(fig, "figure", avoid_split=True)
            else:
                txt = n.get_text(strip=True)
                pager.place(str(n), "p", keep_next=txt.endswith(":"))
        elif name in ("ul", "ol"):
            cls = ' class="small"' if section in SMALL_SECTIONS else ""
            pager.place(f"<div{cls}>{n}</div>", name)
        elif name == "table":
            cls = ' class="small"' if section in SMALL_SECTIONS else ""
            for chunk in table_chunks(pager, n):
                pager.place(f"<div{cls}>{chunk}</div>", "table", avoid_split=True)
        elif name == "blockquote":
            pager.place(str(n), "blockquote")
        elif name == "div" and "eq" in (n.get("class") or []):
            pager.place(str(n), "eq", avoid_split=True)
        elif name == "pre":
            pager.place(str(n), "pre", avoid_split=True)
        else:
            pager.warnings.append(f"unhandled element <{name}>")
    pager.finish()
    texts = [h.get_text(" ", strip=True) for h in soup.find_all(["h1", "h2"])]
    outline = [(lv, t, pg) for lv, t, pg in pager.headings if lv <= 2]
    if len(texts) == len(outline):
        pager.headings = [(lv, t, pg) for t, (lv, _, pg) in zip(texts, outline)]
    post_process(out, pager, title)
    return pager


def post_process(out: Path, pager: Pager, title: str) -> None:
    doc = pymupdf.open(out)
    for page_no, rect, href in pager.links:
        page = doc[page_no - 1]
        if href.startswith(("http://", "https://")):
            page.insert_link({"kind": pymupdf.LINK_URI, "from": rect, "uri": href})
        else:
            page.insert_link({"kind": pymupdf.LINK_LAUNCH, "from": rect, "file": href})
    toc: list[list] = []
    last = 0
    for level, text, page in pager.headings:
        level = min(level, last + 1) if last else 1
        toc.append([level, text, page])
        last = level
    if toc:
        doc.set_toc(toc)
    doc.set_metadata({"title": title, "creator": "cv-legend build_pdf.py"})
    tmp = out.with_suffix(".tmp.pdf")
    doc.save(str(tmp), garbage=3, deflate=True)
    doc.close()
    os.replace(tmp, out)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--only", choices=["overview", "deep"])
    ap.add_argument("--no-lint", action="store_true", help="skip the linter gate (debug only)")
    args = ap.parse_args()
    d = result_folder(args.slug)
    if not args.no_lint:
        report, errors = lint_slug(args.slug)
        (d / "lint-report.md").write_text(report, encoding="utf-8")
        if errors:
            sys.exit(f"lint: {errors} error(s), PDF not built. See {(d / 'lint-report.md').relative_to(ROOT)}")
    if (d / f"{args.slug}.md").exists():
        jobs = [("doc", d / f"{args.slug}.md", d / f"{args.slug}.pdf")]
    else:
        jobs = [(k, d / f"{args.slug}-{k}.md", d / f"{args.slug}-{k}.pdf") for k in ("overview", "deep") if not args.only or args.only == k]
    for kind, src, out in jobs:
        pager = render(src, out, kind, args.slug)
        words = len(src.read_text(encoding="utf-8").split())
        print(f"{out.relative_to(ROOT)}: {pager.page_no} pages, {words} words (raw)")
        for w in pager.warnings:
            print(f"  warning: {w}")


if __name__ == "__main__":
    main()
