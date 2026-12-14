#!/usr/bin/env python3
"""Download every paper listed in research-guide-loop/papers.md.

Stdlib only. Run from anywhere:
  python3 scripts/fetch_papers.py                 # download all (skips files already on disk)
  python3 scripts/fetch_papers.py --dry-run       # list what would be downloaded
  python3 scripts/fetch_papers.py --only P1.1,P1.2  # explicit IDs (also fetches `blocked` ones)
  python3 scripts/fetch_papers.py --arxiv-src     # also fetch arXiv LaTeX source (e-print)
  python3 scripts/fetch_papers.py --force         # re-download even if present

Layout (one folder per unique paper, grouped by the papers.md section; slug comes from plan.md, DEC-003, DEC-024):
  papers/<NN-group>/<slug>/paper.pdf        (or paper.html for non-PDF sources, e.g. The Bitter Lesson)
  papers/<NN-group>/<slug>/source.tar.gz    (only with --arxiv-src, arXiv papers only)
  papers/manifest.json                      (status, size, sha256 for every entry; rewritten each run)
Then convert with scripts/paper_to_md.py → papers/<NN-group>/<slug>/paper.md + figures/.
<NN-group> is SECTION_DIRS below, e.g. 01-cnn-deeplearning; results/<NN-group>/<slug>/ uses the same group.

Separate project (e.g. CV_PROJECT=paper-vlm, DEC-034): the backlog is the project's own <PROJECT>/plan.md (rows `| V1.1 | [Title](url) | `slug` | status | note |`, V<section>.<index>),
and papers/ and results/ live under <PROJECT>/ with the project's own group folders (PROJECT_SECTION_DIRS). All scripts honour the variable.

Entries whose plan.md status is `blocked` are skipped unless named in --only.
Exit code 1 if any download failed.
"""

import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = os.environ.get("CV_PROJECT", "")  # "" = main backlog; else a separate project folder next to scripts/ (DEC-034)
if PROJECT:
    BASE = ROOT / PROJECT
    PAPERS_MD = None  # the project plan.md carries title and URL itself
    PLAN_MD = BASE / "plan.md"
    OUT = BASE / "papers"
    RESULTS = BASE / "results"
else:
    PAPERS_MD = ROOT / "research-guide-loop" / "papers.md"
    PLAN_MD = ROOT / "research-guide-loop" / "plan.md"
    OUT = ROOT / "papers"
    RESULTS = ROOT / "results"
# papers.md section number -> group folder (prefixed with the two-digit number, e.g. 01-cnn-deeplearning)
SECTION_DIRS = {
    1: "cnn-deeplearning",
    2: "object-detection-segmentation",
    3: "attention-transformer-nlp",
    4: "optimization-transformer-blocks",
    5: "vit-self-supervised-vision",
    6: "generative-ai",
    7: "scaling-foundation-llm",
    8: "llm-training-alignment-adaptation",
    9: "vision-language-multimodal",
    10: "retrieval-augmented-agents",
    11: "ai-systems-efficient-training",
    12: "scientific-ai",
    13: "deepseek-llm-code",
    14: "deepseek-vision-multimodal",
    15: "deepseek-moe-efficient-llm",
    16: "deepseek-infra-training-systems",
    17: "deepseek-frontier-architecture",
    18: "efficient-sequence-modeling",
    19: "llm-open-weight-ecosystem",
    20: "multimodal-foundation-models",
}
# Separate projects (DEC-034): own sections (plan.md IDs V<section>.<index>), same <NN-group> layout under <PROJECT>/papers and <PROJECT>/results
PROJECT_SECTION_DIRS = {
    "paper-vlm": {1: "foundations-patch-features", 2: "continued-pretraining-domain-shift", 3: "relational-anchors-controls"},
}
if PROJECT:
    if PROJECT not in PROJECT_SECTION_DIRS:
        sys.exit(f"unknown CV_PROJECT {PROJECT!r}: add its sections to PROJECT_SECTION_DIRS")
    SECTION_DIRS = PROJECT_SECTION_DIRS[PROJECT]
UA = "Mozilla/5.0 (compatible; research-guide-loop/1.0)"
ARXIV_DELAY = 3.0  # arXiv asks bulk clients to wait ~3 s between requests
RETRIES = 3
TIMEOUT = 120

ARXIV_RE = re.compile(r"^https?://arxiv\.org/(?:pdf|abs)/([0-9]{4}\.[0-9]{4,5})(?:v\d+)?$")


PLAN_ROW = re.compile(r"^\| ([PV]\d+\.\d+) \| \[(.+?)\]\((\S+?)\) \| `([^`]+)` \| (\w+) \|")


def parse_papers_md() -> list[dict]:
    """Return [{id, title, url}] in papers.md order (project mode: in plan.md order)."""
    if PROJECT:
        return [{"id": m[1], "title": m[2], "url": m[3]} for line in PLAN_MD.read_text(encoding="utf-8").splitlines() if (m := PLAN_ROW.match(line))]
    entries, section, pending = [], None, None
    for line in PAPERS_MD.read_text(encoding="utf-8").splitlines():
        if m := re.match(r"^## (\d+)\. ", line):
            section = int(m[1])
        elif m := re.match(r"^\s*(\d+)\. \*\*(.+?)\*\*", line):
            pending = {"id": f"P{section}.{m[1]}", "title": m[2]}
        elif (m := re.match(r"^\s+(https?://\S+)", line)) and pending:
            entries.append({**pending, "url": m[1]})
            pending = None
    return entries


def parse_plan() -> dict[str, tuple[str, str, str]]:
    """Return {id: (url, slug, status)} from the plan.md paper tracker."""
    return {m[1]: (m[3], m[4], m[5]) for line in PLAN_MD.read_text(encoding="utf-8").splitlines() if (m := PLAN_ROW.match(line))}


def section_dir(section: int) -> str:
    return f"{section:02d}-{SECTION_DIRS[section]}"


def group_of(slug: str) -> str:
    """Group folder of a slug: the section of its first paper ID in plan.md (P7.5 = P18.2 → section 7)."""
    for pid, (_, s, _) in parse_plan().items():
        if s == slug:
            return section_dir(int(pid[1:].split(".")[0]))
    sys.exit(f"slug {slug} not in plan.md")


def paper_folder(slug: str) -> Path:
    return OUT / group_of(slug) / slug


def result_folder(slug: str) -> Path:
    """results/<NN-group>/<slug>; a slug that is not in plan.md (throwaway self-test) may live directly in results/<slug>."""
    if not (RESULTS / slug).is_dir():
        return RESULTS / group_of(slug) / slug
    return RESULTS / slug


def build_targets() -> list[dict]:
    """Merge papers.md (titles/URLs) with plan.md (slugs); one target per unique slug."""
    entries, plan = parse_papers_md(), parse_plan()
    targets: dict[str, dict] = {}
    for e in entries:
        if e["id"] not in plan:
            sys.exit(f"{e['id']} missing from plan.md tracker")
        plan_url, slug, status = plan[e["id"]]
        if plan_url != e["url"]:
            sys.exit(f"{e['id']}: URL in plan.md ({plan_url}) != papers.md ({e['url']})")
        if slug in targets:
            if targets[slug]["url"] != e["url"]:
                sys.exit(f"slug {slug} shared by different URLs")
            targets[slug]["ids"].append(e["id"])
            targets[slug]["blocked"] &= status == "blocked"
            continue
        m = ARXIV_RE.match(e["url"])
        targets[slug] = {
            "ids": [e["id"]], "slug": slug, "title": e["title"], "url": e["url"],
            "arxiv_id": m[1] if m else None, "blocked": status == "blocked",
        }
    return list(targets.values())


_last_arxiv = 0.0


def http_get(url: str) -> tuple[bytes, str]:
    """GET with retries; returns (body, content-type). Throttles arXiv hosts."""
    global _last_arxiv
    is_arxiv = "arxiv.org" in url
    err = None
    for attempt in range(1, RETRIES + 1):
        if is_arxiv:
            wait = ARXIV_DELAY - (time.monotonic() - _last_arxiv)
            if wait > 0:
                time.sleep(wait)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                body = resp.read()
                ctype = resp.headers.get("Content-Type", "")
            return body, ctype
        except urllib.error.HTTPError as e:
            if 400 <= e.code < 500 and e.code != 429:  # permanent: retrying won't help
                raise RuntimeError(f"{url}: HTTP {e.code}") from e
            err = e
            time.sleep(5 * attempt)
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            err = e
            time.sleep(5 * attempt)
        finally:
            if is_arxiv:
                _last_arxiv = time.monotonic()
    raise RuntimeError(f"{url}: {err}")


def write_atomic(path: Path, data: bytes) -> None:
    tmp = path.with_suffix(path.suffix + ".part")
    tmp.write_bytes(data)
    tmp.replace(path)


def file_info(path: Path) -> dict:
    data = path.read_bytes()
    return {"file": str(path.relative_to(ROOT)), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def existing_main(folder: Path) -> Path | None:
    for name in ("paper.pdf", "paper.html"):
        if (folder / name).exists():
            return folder / name
    return None


def fetch_main(t: dict, folder: Path, force: bool) -> tuple[str, Path]:
    if not force and (p := existing_main(folder)):
        return "skipped", p
    body, ctype = http_get(t["url"])
    if body.startswith(b"%PDF"):
        path = folder / "paper.pdf"
    elif "html" in ctype.lower():
        if t["url"].lower().endswith(".pdf"):
            raise RuntimeError(f"expected PDF, got HTML ({len(body)} bytes) — likely a block/landing page")
        path = folder / "paper.html"
    else:
        raise RuntimeError(f"unexpected content-type {ctype!r}, first bytes {body[:16]!r}")
    write_atomic(path, body)
    return "downloaded", path


def fetch_source(t: dict, folder: Path, force: bool) -> tuple[str, Path]:
    path = folder / "source.tar.gz"
    if not force and path.exists():
        return "skipped", path
    body, ctype = http_get(f"https://arxiv.org/e-print/{t['arxiv_id']}")
    if not body.startswith(b"\x1f\x8b"):
        raise RuntimeError(f"e-print is not gzip (content-type {ctype!r}); source may be PDF-only")
    write_atomic(path, body)
    return "downloaded", path


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", help="comma-separated paper IDs, e.g. P1.1,P7.5")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--arxiv-src", action="store_true", help="also download arXiv LaTeX source")
    args = ap.parse_args()

    targets = build_targets()
    if args.only:
        wanted = set(args.only.split(","))
        unknown = wanted - {i for t in targets for i in t["ids"]}
        if unknown:
            sys.exit(f"unknown IDs: {sorted(unknown)}")
        targets = [t for t in targets if wanted & set(t["ids"])]
    else:
        for t in (t for t in targets if t["blocked"]):
            print(f"skip {','.join(t['ids'])} {t['slug']}: blocked in plan.md")
        targets = [t for t in targets if not t["blocked"]]

    print(f"{len(targets)} unique papers ({sum(len(t['ids']) for t in targets)} entries) → {OUT.relative_to(ROOT)}/")
    if args.dry_run:
        for t in targets:
            print(f"  {','.join(t['ids']):<12} {t['slug']:<45} {t['url']}")
        return 0

    manifest_path = OUT / "manifest.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    failed = 0
    for n, t in enumerate(targets, 1):
        folder = paper_folder(t["slug"])
        folder.mkdir(parents=True, exist_ok=True)
        rec = {"ids": t["ids"], "title": t["title"], "url": t["url"], "arxiv_id": t["arxiv_id"]}
        tag = f"[{n}/{len(targets)}] {','.join(t['ids'])} {t['slug']}"
        try:
            status, path = fetch_main(t, folder, args.force)
            rec.update(status="ok", main=file_info(path))
            msg = f"{status} {path.name} ({rec['main']['bytes'] // 1024} KB)"
            if args.arxiv_src and t["arxiv_id"]:
                try:
                    s_status, s_path = fetch_source(t, folder, args.force)
                    rec["source"] = file_info(s_path)
                    msg += f"; source {s_status}"
                except RuntimeError as e:
                    rec["source_error"] = str(e)
                    msg += f"; source FAILED: {e}"
            elif (folder / "source.tar.gz").exists():
                rec["source"] = file_info(folder / "source.tar.gz")
            print(f"{tag}: {msg}")
        except RuntimeError as e:
            failed += 1
            rec.update(status="failed", error=str(e))
            print(f"{tag}: FAILED {e}")
        rec["checked_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        manifest[t["slug"]] = rec
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")

    print(f"done: {len(targets) - failed} ok, {failed} failed; manifest → {manifest_path.relative_to(ROOT)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
