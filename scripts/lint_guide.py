#!/usr/bin/env python3
"""Lint the publish file of one paper against the Paper Analysis Publishing Standard.

    uv run scripts/lint_guide.py <slug> [--round N]

Reads results/<NN-group>/<slug>/<slug>.research.md and the merged document <slug>.md (DEC-021);
while a paper still has the old pair <slug>-overview.md + <slug>-deep.md, lints that pair instead.
Writes results/<NN-group>/<slug>/lint-report.md and exits 1 when any `error` rule fails.
Rule IDs (L-01 ... L-29) are defined in research-guide-loop/prompt.md section 7.
Stdlib only.
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

from fetch_papers import RESULTS, result_folder

# H2 titles (number prefix stripped, lower case). Must match prompt.md section 4.
TEMPLATES: dict[str, list[str]] = {
    "overview": [
        "bài toán và động lực",
        "kiến thức nền",
        "phương pháp đề xuất",
        "kiến trúc và huấn luyện",
        "thí nghiệm và kết quả",
        "thảo luận và kết luận",
    ],
    "deep": [
        "bối cảnh nghiên cứu và đóng góp",
        "phân tích kiến trúc",
        "các kỹ thuật cốt lõi",
        "cấu hình huấn luyện",
        "kết quả và ablation",
        "phân tích phản biện",
        "ý nghĩa nghiên cứu",
    ],
    "doc": [
        "bài toán và bối cảnh",
        "kiến thức nền",
        "kiến trúc",
        "các kỹ thuật cốt lõi",
        "cấu hình huấn luyện",
        "kết quả",
        "phân tích phản biện",
        "thảo luận và ý nghĩa nghiên cứu",
    ],
}
OPTIONAL_H2 = {"overview": ["thuật ngữ"], "deep": [], "doc": ["thuật ngữ"]}
WORD_BUDGET = {"overview": (1300, 1800), "deep": (2400, 3200), "doc": (3800, 5200)}
SENT_LONG = {"overview": 30, "deep": 35, "doc": 35}  # L-11
SENT_AVG = {"overview": 22, "deep": 24, "doc": 24}  # L-12
ANALOGY_LIMIT = {"overview": 2, "deep": 0, "doc": 2}
ABLATION_LIMIT_OVERVIEW = 2  # L-21
REPEAT_THRESHOLD = 0.30  # Jaccard similarity of word trigrams, L-16
CROSS_THRESHOLD = 0.40  # share of a Deep Dive paragraph's trigrams found in one Overview paragraph, L-23
MIN_DEEP_FIGURES = 2  # L-19
REPORT_NOTES_MARKER = "## Lý do chấp nhận warn"

RE_SOURCE_TAG = re.compile(r"\[(Suy luận|Ngoài paper|Paper:[^\]]*)[^\]]*\]")
RE_NUM_FOOTNOTE = re.compile(r"\[\d+\]")
FORBIDDEN_PHRASES = [
    r"đã đối chiếu", r"chưa đối chiếu", r"chỉ đọc abstract", r"người viết", r"tự đặt",
    r"cách mình hiểu", r"mình thấy", r"trung gian", r"xem dưới", r"xem trên",
    r"nói thẳng", r"nói đơn giản", r"hãy tưởng tượng", r"nếu chỉ nhớ",
    r"\bP\d+\.\d+\b", r"\bQ-\d+\b",
    # prompt.md section 5 "Không bao giờ viết"
    r"(?:^|[.!?]\s)so sánh[.:]", r"điểm quan trọng:",
]
RE_PRONOUN = re.compile(r"\b(mình|chúng ta|bạn)\b", re.IGNORECASE)
RE_COINED = re.compile(r"khuôn dò|núm vặn|nhân dữ liệu|nhích \d+ ô", re.IGNORECASE)
RE_MD_LINK_TO_MD = re.compile(r"\]\([^)]*\.md(?:[)#])")
RE_BARE_URL = re.compile(r"(?<!\]\()https?://\S+")
RE_ANALOGY = re.compile(r"\b(giống như|như thể|tương tự như)\b", re.IGNORECASE)
RE_NUMBER = re.compile(r"\d+(?:(?:\{,\}|[.,])\d+)*")
RE_HEADER_SENTENCE = re.compile(r"cho người đã có nền|bản này phân tích", re.IGNORECASE)
RE_REFERENCES_HEADING = re.compile(r"tài liệu tham khảo|references", re.IGNORECASE)
RE_CODE_FORMULA = re.compile(r"sum_|\^|<-|alpha|beta|eps\b|epsilon", re.IGNORECASE)
METRIC_UNIT = r"(?:\s?%|\s(?:BLEU|F1|điểm|PPL|perplexity|mAP|AP|FID|accuracy)\b)"  # units of a difference between two results
RE_ABLATION = [
    re.compile(rf"(giảm|tệ hơn|tệ đi|kém hơn|sai thêm)[^.;]{{0,50}}?\d+(?:[.,]\d+)?{METRIC_UNIT}", re.IGNORECASE),
    re.compile(rf"\d+(?:[.,]\d+)?{METRIC_UNIT}[^.;]{{0,15}}(tệ hơn|kém hơn)", re.IGNORECASE),
    re.compile(r"(nhanh hơn|chậm hơn)[^.;]{0,30}?\d+(?:[.,]\d+)?\s?lần", re.IGNORECASE),
]
RE_NO_MECHANISM = re.compile(r"không (?:giải thích|nêu)(?: được)?(?: rõ)? cơ chế", re.IGNORECASE)
RE_EXPLANATION = re.compile(r"một cách giải thích|nhiều khả năng|giả thuyết|\bdo\b|\bvì\b|\bnên\b", re.IGNORECASE)
RE_ORDINAL_LATE = re.compile(r"thứ (ba|tư|năm|sáu|bảy)\b", re.IGNORECASE)
RE_WORK_NAME = re.compile(r"^[\"“']?(.+?)(?:\s+et al\b|\s+\[|\s+\(|:|,|;|\s+và\s|[\"”])")
RE_FIGURE_NUMBER = re.compile(rf"\d+(?:[.,]\d+)?(?:{METRIC_UNIT}|\s?lần)")
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")


def finding(rule: str, level: str, line: int, msg: str, snippet: str = "") -> dict:
    return {"rule": rule, "level": level, "line": line, "msg": msg, "snippet": snippet.strip()[:140]}


# --------------------------------------------------------------------------- parsing

def strip_math(text: str) -> str:
    """Replace $$...$$ and $...$ by a single placeholder word so prose rules ignore LaTeX."""
    text = re.sub(r"\$\$.+?\$\$", " X ", text, flags=re.S)
    return re.sub(r"(?<!\\)\$[^$\n]+?\$", "X", text)


def plain(text: str) -> str:
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = strip_math(text)
    text = text.replace("**", "").replace("*", "").replace("`", "")
    return re.sub(r"\s+", " ", text).strip()


def plain_keep_code(text: str) -> str:
    """Like plain() but keeps backticks so inline code spans can be removed afterwards."""
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = strip_math(text)
    return re.sub(r"\s+", " ", text.replace("**", "").replace("*", "")).strip()


def scan_fences(lines: list[str]) -> tuple[set[int], list[tuple[int, str]]]:
    """Line numbers inside code blocks or display math (incl. fences), and code block bodies."""
    masked: set[int] = set()
    codes: list[tuple[int, str]] = []
    in_code = in_math = False
    start = 0
    buf: list[str] = []
    for i, raw in enumerate(lines, 1):
        s = raw.strip()
        if not in_math and s.startswith("```"):
            masked.add(i)
            if in_code:
                codes.append((start, "\n".join(buf)))
                buf = []
            else:
                start = i
            in_code = not in_code
            continue
        if in_code:
            masked.add(i)
            buf.append(raw)
            continue
        if s.startswith("$$"):
            masked.add(i)
            if s.count("$$") < 2:
                in_math = not in_math
            continue
        if in_math:
            masked.add(i)
    return masked, codes


def parse_blocks(lines: list[str]) -> list[dict]:
    """Blocks: h1/h2/h3, para, bullet, row (table row), caption, image. Code and display math skipped."""
    masked, _ = scan_fences(lines)
    blocks: list[dict] = []
    section = ""  # '' = front matter (before first H2)
    buf: list[str] = []
    buf_line = 0
    buf_kind = "para"

    def flush() -> None:
        nonlocal buf
        if buf:
            blocks.append({"kind": buf_kind, "line": buf_line, "text": " ".join(buf), "section": section})
            buf = []

    for i, raw in enumerate(lines, 1):
        s = raw.rstrip()
        if i in masked:
            flush()
            continue
        if not s.strip():
            flush()
            continue
        if m := re.match(r"^(#{1,3})\s+(.*)$", s):
            flush()
            level = len(m.group(1))
            title = m.group(2).strip()
            if level == 2:
                section = re.sub(r"^\d+\.\s*", "", title).lower()
            blocks.append({"kind": f"h{level}", "line": i, "text": title, "section": section})
            continue
        if s.startswith("|"):
            flush()
            blocks.append({"kind": "row", "line": i, "text": s, "section": section})
            continue
        if s.lstrip().startswith("!["):
            flush()
            blocks.append({"kind": "image", "line": i, "text": s.strip(), "section": section})
            continue
        if re.fullmatch(r"\*[^*].*\*", s.strip()):
            flush()
            blocks.append({"kind": "caption", "line": i, "text": s.strip(), "section": section})
            continue
        body = re.sub(r"^\s*>\s?", "", s)
        if m := re.match(r"^\s*(?:[-*+]|\d+\.)\s+(.*)$", body):
            flush()
            buf, buf_line, buf_kind = [m.group(1)], i, "bullet"
            continue
        if not buf:
            buf_line, buf_kind = i, "para"
        buf.append(body.strip())
    flush()
    return blocks


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.?!])\s+(?=[A-ZÀ-ỸĐ\"“(\[])", text)
    return [p for p in parts if p.strip()]


def sentence_blocks(blocks: list[dict]) -> list[dict]:
    return [b for b in blocks if b["kind"] in ("para", "bullet") and b["section"] != ""]


# --------------------------------------------------------------------------- numbers

def canon_number(tok: str) -> str:
    if re.fullmatch(r"[1-9]\d{0,2}(?:\.\d{3})+", tok):
        return str(int(tok.replace(".", "")))
    tok = tok.replace("{,}", ".").replace(",", ".")
    try:
        return format(Decimal(tok).normalize(), "f")
    except InvalidOperation:
        return tok


def numbers_in(text: str) -> list[str]:
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = re.sub(r"(\d)([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: f"{m.group(1)} {m.group(2).translate(SUP)}", text)
    return [canon_number(t) for t in RE_NUMBER.findall(text)]


def numbers_by_line(lines: list[str]) -> list[tuple[int, str, str]]:
    out: list[tuple[int, str, str]] = []
    for i, raw in enumerate(lines, 1):
        s = re.sub(r"^#{1,6}\s+\d+\.\s*", "", raw)
        s = re.sub(r"^\s*\d+\.\s+", "", s)
        raw_tokens = RE_NUMBER.findall(re.sub(r"https?://\S+|!\[[^\]]*\]\([^)]*\)", " ", s))
        for tok, c in zip(raw_tokens, numbers_in(s)):
            out.append((i, tok, c))
    return out


# --------------------------------------------------------------------------- research register

def parse_register(research_lines: list[str]) -> tuple[list[dict], bool]:
    """Table under a heading containing 'claim ngoài paper': | ID | Claim | Trạng thái | Nguồn | Từ khoá chặn |"""
    claims: list[dict] = []
    in_section = False
    found = False
    for raw in research_lines:
        if raw.startswith("#"):
            in_section = "đăng ký claim ngoài paper" in raw.lower()
            found = found or in_section
            continue
        if in_section and raw.startswith("|") and not re.match(r"^\|\s*-", raw) and not raw.lstrip("| ").startswith("ID"):
            cells = [c.strip() for c in raw.strip().strip("|").split("|")]
            if len(cells) >= 5:
                claims.append({
                    "id": cells[0],
                    "claim": cells[1],
                    "status": cells[2].lower(),
                    "terms": [t.strip().lower() for t in cells[4].split(";") if t.strip()],
                })
    return claims, found


def work_names(claims: list[dict]) -> list[str]:
    """Short names of the works the register talks about: the text before the first '(' ':' ',' 'et al' of each verified claim."""
    names: list[str] = []
    for c in claims:
        if not c["status"].startswith("verified"):
            continue
        m = RE_WORK_NAME.match(c["claim"])
        name = m.group(1).strip() if m else ""
        if name and name[0].isupper() and len(name.split()) <= 4 and len(name) <= 40 and name not in names:
            names.append(name)
    return names


# --------------------------------------------------------------------------- lint

def trigrams(text: str) -> set[tuple[str, str, str]]:
    w = re.findall(r"\w+", text.lower())
    return set(zip(w, w[1:], w[2:]))


def lint_publish(kind: str, path: Path, research_lines: list[str]) -> tuple[list[dict], dict]:
    lines = path.read_text(encoding="utf-8").splitlines()
    text = "\n".join(lines)
    blocks = parse_blocks(lines)
    masked, codes = scan_fences(lines)
    f: list[dict] = []

    def per_line(rule: str, level: str, regex: re.Pattern | str, msg: str, flags: int = re.IGNORECASE) -> None:
        rx = re.compile(regex, flags) if isinstance(regex, str) else regex
        for i, raw in enumerate(lines, 1):
            if i in masked:
                continue
            for m in rx.finditer(raw):
                f.append(finding(rule, level, i, f"{msg}: «{m.group(0)}»", raw))

    # L-01 / L-02
    per_line("L-01", "error", RE_SOURCE_TAG, "nhãn nguồn inline", 0)
    per_line("L-02", "error", RE_NUM_FOOTNOTE, "chú thích số", 0)
    for b in blocks:
        if b["kind"].startswith("h") and "chú thích nguồn" in b["text"].lower():
            f.append(finding("L-02", "error", b["line"], "mục chú thích nguồn", b["text"]))
    # L-03
    for ph in FORBIDDEN_PHRASES:
        per_line("L-03", "error", ph, "cụm từ cấm")
    # L-04 (outside quotes)
    for b in blocks:
        if b["kind"] in ("para", "bullet", "h1", "h2", "h3", "caption"):
            t = re.sub(r"\"[^\"]*\"|“[^”]*”", "", plain(b["text"]))
            for m in RE_PRONOUN.finditer(t):
                f.append(finding("L-04", "error", b["line"], f"đại từ hội thoại: «{m.group(0)}»", b["text"]))
    # L-05
    per_line("L-05", "error", RE_COINED, "thuật ngữ tự chế")
    # L-06 nested parentheses, per block
    for b in [x for x in blocks if x["kind"] in ("para", "bullet", "caption")]:
        depth = 0
        for ch in re.sub(r"`[^`]*`", "", plain_keep_code(b["text"])):
            if ch == "(":
                depth += 1
                if depth >= 2:
                    f.append(finding("L-06", "error", b["line"], "ngoặc lồng", b["text"]))
                    break
            elif ch == ")":
                depth = max(0, depth - 1)
    # L-07 number preservation
    research_nums = set(numbers_in("\n".join(research_lines)))
    for i, tok, c in numbers_by_line(lines):
        if c not in research_nums:
            f.append(finding("L-07", "error", i, f"số không có trong research file: «{tok}»", lines[i - 1]))
    # L-08 unverified claims
    claims, found = parse_register(research_lines)
    works = work_names(claims)
    if not found:
        f.append(finding("L-08", "error", 0, "research file không có bảng 'Đăng ký claim ngoài paper'"))
    lower = text.lower()
    for c in claims:
        if c["status"].startswith("verified"):
            continue
        for term in c["terms"]:
            if term in lower:
                ln = next((i for i, raw in enumerate(lines, 1) if term in raw.lower()), 0)
                f.append(finding("L-08", "error", ln, f"claim {c['id']} ({c['status']}) xuất hiện: «{term}»", lines[ln - 1] if ln else ""))
    # L-09 template
    h2 = [b["section"] for b in blocks if b["kind"] == "h2"]
    core = [h for h in h2 if h not in OPTIONAL_H2[kind]]
    if core != TEMPLATES[kind]:
        f.append(finding("L-09", "error", 0, "danh sách H2 không khớp template", " | ".join(h2)))
    if sum(1 for b in blocks if b["kind"] == "h1") != 1:
        f.append(finding("L-09", "error", 0, "cần đúng một H1"))
    for b in blocks:
        if b["kind"].startswith("h") and RE_REFERENCES_HEADING.search(b["text"]):
            f.append(finding("L-09", "error", b["line"], "không có mục Tài liệu tham khảo", b["text"]))
    # L-10 / L-26
    per_line("L-10", "error", RE_MD_LINK_TO_MD, "link tới file .md", 0)
    per_line("L-26", "error", RE_BARE_URL, "URL thô (dùng link text)", 0)
    # L-18 header sentence
    for b in blocks:
        if b["section"] == "" and b["kind"] in ("para", "bullet") and RE_HEADER_SENTENCE.search(b["text"]):
            f.append(finding("L-18", "error", b["line"], "khối đầu trang có câu giới thiệu đối tượng", b["text"]))
    # L-19 figures in Deep Dive
    n_images = sum(1 for b in blocks if b["kind"] == "image")
    if kind in ("deep", "doc") and n_images < MIN_DEEP_FIGURES:
        f.append(finding("L-19", "error", 0, f"Deep Dive có {n_images} hình, cần ít nhất {MIN_DEEP_FIGURES}"))
    # L-20 formulas in code blocks
    for ln, body in codes:
        m = RE_CODE_FORMULA.search(body)
        if m:
            f.append(finding("L-20", "error", ln, f"công thức trong code block (dùng $$…$$): «{m.group(0)}»", body.split("\n")[0]))
    # L-21 ablation numbers in Overview
    if kind == "overview":
        hits: list[tuple[int, str]] = []
        for b in sentence_blocks(blocks):
            for s in split_sentences(plain(b["text"])):
                n_hit = sum(len(rx.findall(s)) for rx in RE_ABLATION)
                hits += [(b["line"], s)] * n_hit
        if len(hits) > ABLATION_LIMIT_OVERVIEW:
            for ln, s in dict.fromkeys(hits):
                f.append(finding("L-21", "error", ln, f"số ablation trong Overview ({len(hits)} > {ABLATION_LIMIT_OVERVIEW})", s))
    # L-29 / L-21 (doc): each section and each core technique opens with a plain-language paragraph (prompt.md section 3);
    # the opening paragraphs carry at most ABLATION_LIMIT_OVERVIEW ablation numbers in total
    if kind == "doc":
        need_open = set(TEMPLATES["doc"][:6])
        opening: list[dict] = []
        for i, b in enumerate(blocks):
            if b["kind"] not in ("h2", "h3") or b["section"] not in need_open:
                continue
            if b["kind"] == "h3" and b["section"] != "các kỹ thuật cốt lõi":
                continue
            nxt = blocks[i + 1] if i + 1 < len(blocks) else None
            if b["kind"] == "h2" and b["section"] == "các kỹ thuật cốt lõi" and nxt and nxt["kind"] == "h3":
                continue
            if nxt is None or nxt["kind"] != "para":
                f.append(finding("L-29", "warn", b["line"], "mục hoặc kỹ thuật không mở bằng đoạn văn nền", b["text"]))
            else:
                opening.append(nxt)
        hits = []
        for b in opening:
            for s in split_sentences(plain(b["text"])):
                hits += [(b["line"], s)] * sum(len(rx.findall(s)) for rx in RE_ABLATION)
        if len(hits) > ABLATION_LIMIT_OVERVIEW:
            for ln, s in dict.fromkeys(hits):
                f.append(finding("L-21", "warn", ln, f"số ablation trong các đoạn mở đầu ({len(hits)} > {ABLATION_LIMIT_OVERVIEW})", s))

    # sentence-level
    sents: list[tuple[int, str]] = []
    para_sents: list[list[tuple[int, str]]] = []
    for b in sentence_blocks(blocks):
        ss = [(b["line"], s) for s in split_sentences(plain(b["text"]))]
        sents += ss
        para_sents.append(ss)
    lens = [len(s.split()) for _, s in sents]
    for (ln, s), n in zip(sents, lens):
        if n > SENT_LONG[kind]:
            f.append(finding("L-11", "warn", ln, f"câu dài ({n} token)", s))
        prose = re.sub(r"(?<=\w)\(", "", s)  # f(x), max(0, x): calls are not prose parentheses
        if prose.count("(") > 1 or s.count(";") > 1:
            f.append(finding("L-13", "warn", ln, "nhiều ngoặc hoặc dấu ;", s))
    avg = sum(lens) / len(lens) if lens else 0.0
    if avg > SENT_AVG[kind]:
        f.append(finding("L-12", "warn", 0, f"trung bình {avg:.1f} token/câu (> {SENT_AVG[kind]})"))
    analogies = [(ln, s) for ln, s in sents if RE_ANALOGY.search(s)]
    if len(analogies) > ANALOGY_LIMIT[kind]:
        for ln, s in analogies:
            f.append(finding("L-14", "warn", ln, f"câu ví von ({len(analogies)} > {ANALOGY_LIMIT[kind]})", s))

    def word_count(b: dict) -> int:
        t = b["text"]
        if b["kind"] == "row":
            if re.match(r"^\|\s*:?-", t):
                return 0
            t = t.replace("|", " ")
        return len(plain(t).split())

    words = sum(word_count(b) for b in blocks if b["kind"] in ("para", "bullet", "row", "caption", "h2", "h3"))
    lo, hi = WORD_BUDGET[kind]
    if not lo <= words <= hi:
        f.append(finding("L-15", "warn", 0, f"{words} từ, ngân sách {lo}-{hi}"))
    # L-16 repetition across sections
    paras = [
        (b, trigrams(plain(b["text"])))
        for b in blocks if b["kind"] in ("para", "bullet") and b["section"] != "" and len(b["text"].split()) >= 20
    ]
    for ai in range(len(paras)):
        for bi in range(ai + 1, len(paras)):
            (a, sa), (b, sb) = paras[ai], paras[bi]
            if a["section"] == b["section"] or not sa or not sb:
                continue
            sim = len(sa & sb) / len(sa | sb)
            if sim >= REPEAT_THRESHOLD:
                f.append(finding("L-16", "warn", b["line"], f"giống đoạn dòng {a['line']} ({sim:.2f} >= {REPEAT_THRESHOLD})", b["text"]))
    # L-17 bullet length
    for b in blocks:
        if b["kind"] == "bullet" and b["section"] != "":
            n = len(plain(b["text"]).split())
            if n > 35:
                f.append(finding("L-17", "warn", b["line"], f"bullet {n} từ (> 35)", b["text"]))
    # L-27 table cell length
    for b in blocks:
        if b["kind"] == "row" and not re.match(r"^\|\s*:?-", b["text"]):
            for cell in b["text"].strip().strip("|").split("|"):
                n = len(plain(cell).split())
                if n > 20:
                    f.append(finding("L-27", "warn", b["line"], f"ô bảng {n} từ (> 20)", cell))
    if kind in ("deep", "doc"):
        # L-22 "không giải thích cơ chế" must be followed by an explanation
        for ss in para_sents:
            for k, (ln, s) in enumerate(ss):
                if RE_NO_MECHANISM.search(s):
                    nxt = ss[k + 1][1] if k + 1 < len(ss) else ""
                    if not RE_EXPLANATION.search(nxt):
                        f.append(finding("L-22", "warn", ln, "nêu paper không giải thích cơ chế mà câu sau không giải thích", s))
        # L-24 enumerations "Thứ nhất ... Thứ ba"
        for b in blocks:
            if b["kind"] in ("para", "bullet") and re.search(r"thứ nhất", b["text"], re.I) and RE_ORDINAL_LATE.search(b["text"]):
                f.append(finding("L-24", "warn", b["line"], "danh sách 'Thứ nhất … Thứ ba' trong đoạn văn", b["text"]))
        # L-25 more than one figure number per external work (counted over the sentences that name it)
        for ss in para_sents:
            for w in works:
                pat = re.compile(rf"\b{re.escape(w)}\b")
                mine = [(ln, s) for ln, s in ss if pat.search(s)]
                n = sum(len(RE_FIGURE_NUMBER.findall(s)) for _, s in mine)
                if mine and n > 1:
                    f.append(finding("L-25", "warn", mine[0][0], f"nhắc {w} kèm {n} con số", " ".join(s for _, s in mine)))
        for b in blocks:
            if b["kind"] == "row" and b["section"] != "":
                t = plain(b["text"])
                named = [w for w in works if re.search(rf"\b{re.escape(w)}\b", t)]
                n = len(RE_FIGURE_NUMBER.findall(t))
                if named and n > 1:
                    f.append(finding("L-25", "warn", b["line"], f"nhắc {', '.join(named)} kèm {n} con số", b["text"]))
    stats = {"words": words, "sentences": len(sents), "avg_tokens": avg, "h2": h2, "blocks": blocks, "images": n_images}
    return f, stats


def cross_overlap(over: dict, deep: dict) -> tuple[list[dict], float]:
    """L-23: Deep Dive paragraphs that repeat an Overview paragraph; plus the global trigram share."""
    def paras(stats: dict) -> list[tuple[dict, set]]:
        return [(b, trigrams(plain(b["text"]))) for b in stats["blocks"]
                if b["kind"] in ("para", "bullet") and b["section"] != "" and len(b["text"].split()) >= 20]

    o_paras, d_paras = paras(over), paras(deep)
    o_all: set = set().union(*[t for _, t in o_paras]) if o_paras else set()
    d_all: set = set().union(*[t for _, t in d_paras]) if d_paras else set()
    ratio = len(d_all & o_all) / len(d_all) if d_all else 0.0
    out: list[dict] = []
    for db, dt in d_paras:
        if not dt:
            continue
        best = max(((len(dt & ot) / len(dt), ob) for ob, ot in o_paras), default=(0.0, None), key=lambda x: x[0])
        if best[0] > CROSS_THRESHOLD:
            out.append(finding("L-23", "warn", db["line"], f"trùng {best[0]:.0%} với đoạn dòng {best[1]['line']} của Overview", db["text"]))
    return out, ratio


def lint_research(path: Path) -> list[dict]:
    """L-28: every inline [Ngoài paper] tag in the research file carries a status."""
    f: list[dict] = []
    for i, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        for m in re.finditer(r"\[Ngoài paper(?!\s*\|\s*(?:verified|unverified))[^\]]*\]", raw):
            f.append(finding("L-28", "warn", i, "[Ngoài paper] không có trạng thái verified/unverified", raw))
    return f


# --------------------------------------------------------------------------- report

def lint_slug(slug: str, round_no: int = 1) -> tuple[str, int]:
    d = result_folder(slug)
    research = d / f"{slug}.research.md"
    if not research.exists():
        sys.exit(f"Missing {research}")
    research_lines = research.read_text(encoding="utf-8").splitlines()
    results: dict[str, tuple[list[dict], dict]] = {}
    merged = d / f"{slug}.md"
    if merged.exists():
        results["doc"] = lint_publish("doc", merged, research_lines)
        names = {"doc": f"{slug}.md"}
        header = [f"- Ngưỡng L-16: Jaccard trigram từ >= {REPEAT_THRESHOLD}", f"- Số hình: {results['doc'][1]['images']}"]
    else:
        for kind in ("overview", "deep"):
            p = d / f"{slug}-{kind}.md"
            if not p.exists():
                sys.exit(f"Missing {merged} (or the pair {p})")
            results[kind] = lint_publish(kind, p, research_lines)
        cross, ratio = cross_overlap(results["overview"][1], results["deep"][1])
        results["deep"][0].extend(cross)
        names = {k: f"{slug}-{k}.md" for k in results}
        header = [f"- Ngưỡng L-16: Jaccard trigram từ >= {REPEAT_THRESHOLD}; ngưỡng L-23: {CROSS_THRESHOLD:.0%} trigram của đoạn Deep Dive có trong một đoạn Overview",
                  f"- Tỉ lệ trigram của Deep Dive xuất hiện trong Overview (L-23, toàn bài): {ratio:.1%}",
                  f"- Số hình: Overview {results['overview'][1]['images']}, Deep Dive {results['deep'][1]['images']}"]
    research_findings = lint_research(research)

    out = [f"# Lint report: {slug}", "", f"- Ngày: {date.today().isoformat()}", f"- Vòng: {round_no}/3", *header,
           "", "| File | error | warn | từ | câu | token/câu |", "| --- | --- | --- | --- | --- | --- |"]
    total_err = 0
    for kind, (fs, st) in results.items():
        e = sum(1 for x in fs if x["level"] == "error")
        w = len(fs) - e
        total_err += e
        out.append(f"| {names[kind]} | {e} | {w} | {st['words']} | {st['sentences']} | {st['avg_tokens']:.1f} |")
    out.append(f"| {slug}.research.md | 0 | {len(research_findings)} | | | |")
    for kind, (fs, st) in results.items():
        out += ["", f"## {names[kind]}", ""]
        if not fs:
            out.append("Không có finding.")
            continue
        out += ["| Mức | Luật | Dòng | Nội dung | Câu |", "| --- | --- | --- | --- | --- |"]
        for x in sorted(fs, key=lambda x: (x["level"] != "error", x["rule"], x["line"])):
            sn = x["snippet"].replace("|", "\\|")
            out.append(f"| {x['level']} | {x['rule']} | {x['line']} | {x['msg'].replace('|', '/')} | {sn} |")
    if research_findings:
        out += ["", f"## {slug}.research.md", "", "| Mức | Luật | Dòng | Nội dung |", "| --- | --- | --- | --- |"]
        out += [f"| {x['level']} | {x['rule']} | {x['line']} | {x['msg']} |" for x in research_findings]
    report_path = d / "lint-report.md"
    notes = f"\n\n{REPORT_NOTES_MARKER}\n\n(chưa có)\n"
    if report_path.exists():
        old = report_path.read_text(encoding="utf-8")
        if REPORT_NOTES_MARKER in old:
            notes = "\n\n" + old[old.index(REPORT_NOTES_MARKER):]
    return "\n".join(out) + notes, total_err


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--round", type=int, default=1, dest="round_no")
    args = ap.parse_args()
    text, errors = lint_slug(args.slug, args.round_no)
    d = result_folder(args.slug)
    (d / "lint-report.md").write_text(text, encoding="utf-8")
    print(f"lint {args.slug}: {errors} error(s); report -> {(d / 'lint-report.md').relative_to(RESULTS.parent)}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
