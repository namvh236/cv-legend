#!/usr/bin/env python3
"""Render pages of a downloaded paper to PNG, to check formulas/figures/numbers in paper.md.

Usage (from the repo root; deps: pyproject.toml + uv.lock): uv run scripts/paper_pdf.py render <slug> <page> [<page> ...]
Reads papers/<NN-group>/<slug>/paper.pdf; writes /tmp/papers/<slug>/p<NN>.png (cache, not project state).
Page numbers are 1-based, matching the `<!-- page N -->` markers in paper.md.
"""

import sys
from pathlib import Path

import pymupdf

from fetch_papers import paper_folder

CACHE = Path("/tmp/papers")


def render(slug: str, pages: list[int]) -> None:
    pdf = paper_folder(slug) / "paper.pdf"
    if not pdf.exists():
        sys.exit(f"{pdf} not found — run scripts/fetch_papers.py first")
    (CACHE / slug).mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(pdf)
    for n in pages:
        path = CACHE / slug / f"p{n:02d}.png"
        doc[n - 1].get_pixmap(dpi=110).save(path)
        print(path)


if __name__ == "__main__":
    if len(sys.argv) < 4 or sys.argv[1] != "render":
        sys.exit(__doc__)
    render(sys.argv[2], [int(a) for a in sys.argv[3:]])
