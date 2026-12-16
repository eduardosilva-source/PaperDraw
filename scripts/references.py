#!/usr/bin/env python3
"""references: fetch the reference figures that cannot be distributed here, from arXiv, and cut them out of their pages.

    references.py
"""
import pathlib
import urllib.request

import pymupdf

POOL = pathlib.Path(__file__).resolve().parents[1] / "kinds" / "first-figure" / "pool"
FIGURES = {"skillgen-f1.png": ("2605.10999v1", 3, (106.25, 69.5, 505.75, 223.5)),          # paper, page, place on the page in points
           "personagym-f1.png": ("2602.12394v2", 5, (59.25, 66.0, 536.0, 229.25))}

for name, (paper, page, place) in FIGURES.items():
    if not (POOL / name).exists():
        request = urllib.request.Request(f"https://arxiv.org/pdf/{paper}", headers={"User-Agent": "Mozilla/5.0"})
        with pymupdf.open(stream=urllib.request.urlopen(request, timeout=120).read(), filetype="pdf") as d:
            d[page - 1].get_pixmap(matrix=pymupdf.Matrix(4, 4), clip=pymupdf.Rect(place)).save(POOL / name)
    print(POOL / name)
