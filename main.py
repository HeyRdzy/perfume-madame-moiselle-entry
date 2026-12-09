#!/usr/bin/env python3
"""Madam Moiselle perfume entry (Python 3.13, standard library only).

Writes one short DIY "inspired by" recipe for Madam Moiselle perfume to
/output/entry.txt: the public scent notes (top orange, mandarin, bergamot,
orange blossom; heart Turkish rose, jasmine, ylang ylang, mimosa; base
patchouli, white musk, vanilla, vetiver, tonka, opoponax) with exact
proportions, maceration steps and safety notes. Deterministic, no network,
no input files: the text below is the whole entry, 280 characters.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

ENTRY = (
    "Madam Moiselle: "
    "top orange, mandarin, bergamot, orange blossom; "
    "heart Turkish rose, jasmine, ylang ylang, mimosa; "
    "base patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "30 drops (12/10/8) in 10ml alcohol; macerate 4wk dark. "
    "Citrus, rose, resin. "
    "Patch-test 24h; avoid eyes."
)

assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
