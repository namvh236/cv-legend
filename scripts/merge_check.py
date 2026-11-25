#!/usr/bin/env python3
"""Check a merged paper document against its two sources and write the merge report (DEC-021).

    uv run scripts/merge_check.py <slug>

Reads results/<NN-group>/<slug>/_sources/<slug>-overview.md and <slug>-deep.md (O and D), the merged
results/<NN-group>/<slug>/<slug>.md, and the optional .../_sources/merge-map.json, and writes
.../<slug>-merge-report.md. Exits 1 when a source unit has no verdict, a number
appears that is in neither source, or a hedge sentence is missing from the merged file.

Inventory units: sentence (S), bullet (B), figure with caption (F), table (T), formula (E).
A unit is GIỮ when its text occurs verbatim in the merged file (bold marks, a bold lead such as
"**ReLU.**" and "mục N" numbers are ignored). Every other unit needs an entry in merge-map.json:
    {"units": {"<text prefix>": {"status": "GỘP|BỎ|GIỮ (sửa câu nối)", "note": "...", "kept": "<prefix of the kept unit>", "where": "..."}},
     "edited_labels": ["<prefix of a hedge sentence whose wording was changed on purpose>"],
     "edits": ["<structural edits to list under 'Chỗ đã sửa câu nối', e.g. renumbered references>"],
     "partial_overlaps": ["<pairs kept on purpose because they differ in detail>"],
     "notes": ["<free text for the report>"]}
Stdlib only.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_papers import ROOT, result_folder  # noqa: E402

SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-ZÀ-Ỵ\*\$])")
RE_NUM = re.compile(r"\d+(?:(?:\{,\}|[.,])\d+)*")
HEDGE = re.compile(
    r"không giải thích|không có ablation|không nêu|không kiểm chứng|không nói rõ|chỉ là giả thuyết|một cách giải thích|"
    r"nhiều khả năng|giả thuyết|phân tích ngoài nội dung|chưa có thí nghiệm|không phân biệt được|[Pp]aper không|không đưa số|"
    r"không có độ lệch|không có thí nghiệm|chỉ đến từ|không nhắc|không tách|không tái lập|nên chưa|chưa loại trừ|"
    r"[Pp]aper (?:nêu|cho biết|nhấn mạnh|mô tả|ghi)|tác giả cho rằng|theo paper|có thể|bằng chứng|chưa|yếu hơn|đủ mạnh|"
    r"không có con số|nghiêng về|mô phỏng của biên tập|chỉ là giả thuyết|đây chỉ là",
    re.I,
)
CITE = re.compile(r"\b(?:Sec|Table|Fig|footnote|Footnote)\b|\([A-ZÀ-Ỵ][^()]*?(?:và|,)[^()]*?\d{4}\)|\(\w[^()]*\d{4}\)|cộng sự")
KIND = {"S": "câu", "B": "bullet", "F": "hình", "T": "bảng", "E": "công thức"}


def norm(s: str) -> str:
    s = s.replace("*", "")
    s = re.sub(r"\b[Mm]ục \d\b", "mục #", s)
    return re.sub(r"\s+", " ", s).strip()


def parse(path: Path, tag: str) -> list[dict]:
    lines = path.read_text(encoding="utf-8").split("\n")
    units: list[dict] = []
    sec = ""
    i = 0
    sid = 0

    def mk(kind: str, text: str, ln: int, **extra: object) -> None:
        nonlocal sid
        sid += 1
        units.append({"id": f"{tag}-{sid:03d}", "kind": kind, "text": text, "line": ln, "sec": sec, **extra})

    while i < len(lines):
        line, n = lines[i], i + 1
        if not line.strip() or line.strip() == "---":
            i += 1
        elif line.startswith("#"):
            i += 1
        elif line.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            rows = [r for r in lines[i:j] if not re.match(r"^\|\s*:?-", r)]
            mk("T", "\n".join(rows), n, rows=rows)
            i = j
        elif line.startswith("!["):
            cap = lines[i + 2] if i + 2 < len(lines) and lines[i + 2].startswith("*") else ""
            mk("F", line + "\n" + cap, n, img=line, cap=cap)
            i += 3 if cap else 1
        elif line.startswith("$$"):
            mk("E", line, n)
            i += 1
        elif line.startswith("- "):
            mk("B", line, n)
            i += 1
        else:
            for s in SPLIT.split(line):
                if m := re.match(r"^\*\*[^*]+?\.\*\* ", s):
                    s = s[m.end():]
                mk("S", s, n)
            i += 1
    return units


def paragraphs(text: str) -> list[list[str]]:
    out: list[list[str]] = []
    for line in text.split("\n"):
        if not line.strip() or line.startswith(("#", "|", "![", "$$", "- ", "---")) or (line.startswith("*") and not line.startswith("**")):
            continue
        ss = []
        for s in SPLIT.split(line):
            m = re.match(r"^\*\*[^*]+?\.\*\* ", s)
            ss.append(s[m.end():] if m else s)
        out.append(ss)
    return out


def short(s: str, k: int = 70) -> str:
    s = s.replace("\n", " ⏎ ").replace("|", "¦")
    return s if len(s) <= k else s[:k] + "…"


def numbers(t: str) -> list[str]:
    t = re.sub(r"https?://\S+", " ", t)
    return [x.replace("{,}", ",") for x in RE_NUM.findall(t)]


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    slug = sys.argv[1]
    R = result_folder(slug)
    src = R / "_sources"
    paths = {"O": src / f"{slug}-overview.md", "D": src / f"{slug}-deep.md", "M": R / f"{slug}.md"}
    for p in paths.values():
        if not p.exists():
            sys.exit(f"Missing {p}")
    mp = src / "merge-map.json"
    data = json.loads(mp.read_text(encoding="utf-8")) if mp.exists() else {}
    manual = data.get("units", {})
    O, D = parse(paths["O"], "O"), parse(paths["D"], "D")
    allu = O + D
    otext, dtext, mtext = (paths[k].read_text(encoding="utf-8") for k in "ODM")
    mlines = mtext.split("\n")
    nlines = [norm(x) for x in mlines]
    loc: dict[int, str] = {}
    h2, h3 = "Đầu tài liệu", ""
    for k, line in enumerate(mlines):
        if line.startswith("### "):
            h3 = line[4:]
        elif line.startswith("## "):
            h2, h3 = line[3:], ""
        loc[k] = h2 + (" › " + h3 if h3 else "")

    def find(text: str) -> str | None:
        t = norm(text)
        for k, nl in enumerate(nlines):
            if t and t in nl:
                return loc[k]
        return None

    for U in allu:
        status = where = None
        note = ""
        if U["kind"] in ("S", "B", "E"):
            where = find(U["text"])
            status = "GIỮ" if where else None
        elif U["kind"] == "T":
            miss = [r for r in U["rows"] if not find(r)]
            if not miss:
                status, where = "GIỮ", find(U["rows"][0])
            else:
                note = f"{len(miss)} hàng không khớp: {miss[0][:50]}"
        else:
            a = find(U["img"])
            b = find(U["cap"]) if U["cap"] else "x"
            if a and b:
                status, where = "GIỮ", a
        if status is None:
            entry = next((v for pre, v in manual.items() if U["text"].startswith(pre)), None)
            if entry:
                status, where, note = entry["status"], entry.get("where", ""), entry["note"]
                if "kept" in entry:
                    tgt = [x for x in allu if x is not U and norm(x["text"]).startswith(norm(entry["kept"]))]
                    note += f" (giữ {tgt[0]['id']})" if tgt else " (KHÔNG TÌM THẤY ĐÍCH)"
            else:
                status = "CHƯA XỬ LÝ"
        U["status"], U["where"], U["note"] = status, where or "", note
        tags = []
        if re.search(r"\d", U["text"]):
            tags.append("số liệu")
        if CITE.search(U["text"]):
            tags.append("trích dẫn")
        if HEDGE.search(U["text"]):
            tags.append("rào/nhãn")
        if U["kind"] in ("F", "T", "E"):
            tags.append({"F": "hình", "T": "bảng", "E": "công thức"}[U["kind"]])
        U["tags"] = tags
    seen: dict[str, str] = {}
    for U in allu:  # identical text in both sources: the second one is merged into the first
        k = norm(U["text"])
        if U["status"] == "GIỮ" and U["kind"] in ("S", "B") and k in seen:
            U["status"], U["note"] = "GỘP", f"trùng hoàn toàn với {seen[k]}; giữ {seen[k]}"
        elif U["status"] == "GIỮ" and U["kind"] in ("S", "B"):
            seen[k] = U["id"]
    dnorm = " ".join(norm(u["text"]) for u in D)
    for U in O:
        if U["kind"] in ("S", "B") and norm(U["text"]) not in dnorm:
            U["tags"].append("chỉ có ở overview")

    # check 2: numbers
    src_nums = set(numbers(otext)) | set(numbers(dtext))
    new_nums = sorted({x for x in numbers(mtext) if x not in src_nums})
    # check 1: hedges keep their neighbours
    edited = tuple(data.get("edited_labels", []))
    src_paras = paragraphs(otext) + paragraphs(dtext)
    m_paras = paragraphs(mtext)
    hedge_rows, bad, moved = [], [], []
    for ps in src_paras:
        for k, s in enumerate(ps):
            if not HEDGE.search(s):
                continue
            prev = ps[k - 1] if k > 0 else None
            nxt = ps[k + 1] if k + 1 < len(ps) else None
            res = None
            for mp_ in m_paras:
                for j, t in enumerate(mp_):
                    if norm(t) == norm(s):
                        p2 = mp_[j - 1] if j > 0 else None
                        x2 = mp_[j + 1] if j + 1 < len(mp_) else None
                        res = (norm(p2 or "") == norm(prev or ""), norm(x2 or "") == norm(nxt or ""), p2, x2)
            hedge_rows.append(s)
            if s.startswith(edited):
                continue
            if res is None:
                gu = [u for u in allu if u["kind"] == "S" and norm(u["text"]) == norm(s) and u["status"] == "GỘP"]
                if gu:
                    moved.append((s, gu[0]["id"], gu[0]["note"]))
                    continue
            if res is None or not (res[0] and res[1]):
                bad.append((s, prev, nxt, res))
    srcsent = {norm(u["text"]) for u in allu if u["kind"] == "S"}
    newsent = [s for ps in m_paras for s in ps if norm(s) not in srcsent and s.strip() != "**Điểm chính**"]

    cnt: dict[str, int] = {}
    for u in allu:
        cnt[u["status"]] = cnt.get(u["status"], 0) + 1
    wo, wd, wm = len(otext.split()), len(dtext.split()), len(mtext.split())
    L = [f"# Báo cáo gộp: {slug}", "",
         f"Nguồn: `_sources/{slug}-overview.md` (O) và `_sources/{slug}-deep.md` (D). Kết quả: `{slug}.md`. Đơn vị kiểm kê: câu, gạch đầu dòng, bảng, hình (kèm chú thích), công thức. ID dạng O-nnn / D-nnn theo thứ tự trong file nguồn. Cột \"Nhãn\": số liệu, trích dẫn (Sec/Table/Fig/công trình ngoài), rào/nhãn nguồn, hình/bảng/công thức, chỉ có ở overview. Báo cáo sinh bởi `scripts/merge_check.py`.", "",
         "## Tổng kết", "",
         f"- Số mục kiểm kê: {len(allu)} (O: {len(O)}, D: {len(D)}).",
         f"- GIỮ (nguyên văn): {cnt.get('GIỮ', 0)}; GIỮ có sửa câu nối: {cnt.get('GIỮ (sửa câu nối)', 0)}; GỘP: {cnt.get('GỘP', 0)}; BỎ: {cnt.get('BỎ', 0)}; CHƯA XỬ LÝ: {cnt.get('CHƯA XỬ LÝ', 0)}.",
         f"- Độ dài: overview {wo} từ + deep {wd} từ = {wo + wd}; file mới {wm} từ ({100 * wm / (wo + wd):.0f}% tổng hai nguồn; mục tiêu 85–100%).",
         f"- Số trong file mới không có trong nguồn: {', '.join(new_nums) if new_nums else 'không có'}.",
         f"- Câu rào và nhãn nguồn: {len(hedge_rows)} câu; {len(bad)} câu có hàng xóm thay đổi ngoài các nhãn đã sửa có chủ đích (xem Kiểm tra 1).",
         f"- Câu trong file mới không có nguyên văn trong nguồn: {len(newsent)} (xem \"Chỗ đã sửa câu nối\").", ""]
    for note in data.get("notes", []):
        L.append(note)
        L.append("")
    L += ["## Kiểm tra 1: câu rào và nhãn nguồn", "",
          "Mỗi câu rào được so với câu đứng ngay trước và ngay sau trong nguồn. Câu có nhãn đã đổi phạm vi có chủ đích (`edited_labels`) được liệt kê ở \"Chỗ đã sửa câu nối\".", ""]
    if not bad:
        L += ["Mọi câu rào còn lại đều đứng cạnh đúng hai câu như trong nguồn.", ""]
    for s, prev, nxt, res in bad:
        L.append(f"- «{short(s, 90)}»")
        if res is None:
            L.append("  - KHÔNG TÌM THẤY trong file mới.")
        else:
            if not res[0]:
                L.append(f"  - câu trước đổi: nguồn «{short(prev or '(đầu đoạn)')}» → mới «{short(res[2] or '(đầu đoạn)')}»")
            if not res[1]:
                L.append(f"  - câu sau đổi: nguồn «{short(nxt or '(cuối đoạn)')}» → mới «{short(res[3] or '(cuối đoạn)')}»")
    if moved:
        L += ["", "Câu rào đã GỘP vào câu giữ lại (ý rào nằm ở câu giữ lại; cần đọc lại để chắc rào vẫn đứng cạnh đúng claim):", ""]
        for s, uid, note in moved:
            L.append(f"- {uid} «{short(s, 90)}» — {note}")
    L += [""]
    if data.get("partial_overlaps"):
        L += ["## Phần trùng một phần giữ cả hai", "",
              "Các cặp dưới đây nói cùng chủ đề nhưng khác mức chi tiết (overview: trực giác; deep: con số hoặc cơ chế), nên giữ cả hai, overview đứng trước.", ""]
        L += [f"- {a}" for a in data["partial_overlaps"]] + [""]
    L += ["## Kiểm tra 2: số liệu", "",
          f"Số xuất hiện trong file mới nhưng không có trong hai nguồn: {', '.join(new_nums) if new_nums else 'không có'}.", "",
          "## Chỗ đã sửa câu nối hoặc tham chiếu", ""]
    for e in data.get("edits", []):
        L.append(f"1. {e}")
    for s in newsent:
        L.append(f"1. Câu mới hoặc câu sửa: «{short(s, 200)}»")
    L += ["", "## Bảng đối chiếu từng mục", "",
          "| ID | Loại | Nguồn:dòng | Nhãn | Trạng thái | Vị trí trong file mới | Ghi chú |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for u in allu:
        srcname = ("overview" if u["id"].startswith("O") else "deep") + f":{u['line']}"
        L.append(f"| {u['id']} | {KIND[u['kind']]} | {srcname} | {', '.join(u['tags'])} | {u['status']} | {u['where']} | {u['note']} · {short(u['text'], 60)} |")
    (R / f"{slug}-merge-report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    problems = []
    if cnt.get("CHƯA XỬ LÝ"):
        problems.append(f"{cnt['CHƯA XỬ LÝ']} mục chưa có kết luận")
    if new_nums:
        problems.append(f"số lạ: {', '.join(new_nums)}")
    if any(r[3] is None for r in bad):
        problems.append("có câu rào không còn trong file mới")
    print(f"merge {slug}: {len(allu)} units {cnt}; {wm}/{wo + wd} words ({100 * wm / (wo + wd):.0f}%); report -> {(R / f'{slug}-merge-report.md').relative_to(ROOT)}")
    for p in problems:
        print("  PROBLEM:", p)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
