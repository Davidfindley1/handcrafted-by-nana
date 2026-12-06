#!/usr/bin/env python3
"""Photo manifest + processor for Hand-Crafted by Nana.

Sources live outside the repo in /workspace/nana-site-photos (originals are not published).
Each entry: slug, source filename prefix (8 chars of the hash name), optional crop box
(left, top, right, bottom in source pixels), category, caption (also used as alt text).
Run from the repo root:  python3 scripts/photos.py
Output: assets/img/<slug>-640.webp (grid), <slug>-1600.webp (lightbox/hero), assets/img/manifest.json
All EXIF/GPS metadata is dropped by re-encoding.

EXCLUDED on purpose (not in this list):
  15011fad  phone screenshot of someone else's product (inspiration only)
  faabfa5e  children painting (kids' faces)
  480db7c2, ae8016e8, b8f2b9b3  collages with padding / low-res panels (only a shelf crop from 480db7c2 is used)
  exact md5 duplicates and near-duplicates of the pieces below
  262d358c  darker near-duplicate of d5a93e6d from Nana Laura's Ana White post

  runner-styled and runner-lit are Nana Laura's own photos from her Ana White
  community post (https://www.ana-white.com/community-projects/lighted-floating-table-runner-372de3a8).
  Do not pull Ana White plan/beauty shots from the plans/ media path.
"""
import json, os, sys
from pathlib import Path
from PIL import Image, ImageOps

SRC = Path("/workspace/nana-site-photos")
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "img"

CATS = {
    "trays-boards": "Trays and Boards",
    "tables": "Tables",
    "shelves-wall": "Shelves and Wall",
    "holiday": "Holiday",
    "refinishing": "Refinishing and Restoration",
    "garden": "Garden",
    "shop": "Made by hand",
}

P = [
 # slug, src prefix, crop, category, caption
 ("walnut-tray-ottoman", "0a8b6d5b", None, "trays-boards", "Live-edge walnut serving tray with black handles"),
 ("walnut-tray-flowers", "5dbe4a81", None, "trays-boards", "Walnut serving tray styled with fresh flowers on a butcher block table"),
 ("butcher-block-board", "3ff73230", None, "trays-boards", "Butcher block board on the kitchen counter"),
 ("end-table-candles", "20cb1c7b", None, "tables", "Live-edge end table with a black steel cube base"),
 ("end-table-chairs", "33c9d082", None, "tables", "Live-edge end table with a black steel base between two leather chairs"),
 ("c-table", "3f9adabe", None, "tables", "Walnut C-table (sofa table) with a black steel base"),
 ("coffee-table", "b1cc3478", None, "tables", "Live-edge coffee table on black hairpin legs"),
 ("console-table", "b19e0af6", None, "tables", "Live-edge console table on black hairpin legs"),
 ("floating-shelves", "480db7c2", (1380, 716, 2012, 1500), "shelves-wall", "Floating shelves with black brackets"),
 ("tree-candy-tray", "01fd6c04", None, "holiday", "Wooden Christmas tree candy tray"),
 ("lighted-centerpiece", "8f61d468", None, "holiday", "Lighted floating table runner on a dark-stained dining table"),
 ("runner-styled", "ead1968e", None, "holiday", "Lighted floating table runner, styled with flowers and trees"),
 ("runner-lit", "d5a93e6d", None, "holiday", "Lighted floating table runner with the lights on"),
 ("treat-tray", "b31adaa1", None, "holiday", "The same pine runner used as a charcuterie and treat board"),
 ("dining-set-dark", "07a1b8ec", None, "refinishing", "Dining table and chairs refinished in a deep dark stain"),
 ("table-top-stain", "49502a8f", None, "refinishing", "Oak table top taking on its dark stain"),
 ("oak-table-before", "01584647", None, "refinishing", "Oak table top before refinishing"),
 ("pedestal-base", "123dc6b7", None, "refinishing", "Pedestal table base stripped and ready for a new finish"),
 ("painted-cabinet", "85a4b6ce", None, "refinishing", "Painted cabinet build"),
 ("raised-garden-beds", "f25133d5", None, "garden", "Raised garden beds with corrugated steel sides"),
 ("shop-glue-up", "1734da0f", None, "shop", "Gluing up a board top on the workbench"),
 ("shop-butcher-block", "df2e08e7", None, "shop", "Butcher block under clamps in the shop"),
 ("shop-walnut-tray", "08d99f53", None, "shop", "Walnut serving tray taking shape in the shop"),
 ("shop-cabinet", "d94f807b", None, "shop", "Cabinet frame clamped up in the shop"),
 ("shop-side-table", "74cfd9cb", None, "shop", "Side table frame and top coming together"),
]

def find(prefix):
    m = [p for p in SRC.iterdir() if p.name.startswith(prefix)]
    assert len(m) == 1, prefix
    return m[0]

def save(im, path, long_edge, q=80):
    im = im.copy(); im.thumbnail((long_edge, long_edge), Image.LANCZOS)
    im.save(path, "WEBP", quality=q, method=6)
    while path.stat().st_size > 300 * 1024 and q > 55:  # keep each file under ~300 KB
        q -= 6
        im.save(path, "WEBP", quality=q, method=6)
    return im.size

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    man = []
    for slug, pre, crop, cat, cap in P:
        im = ImageOps.exif_transpose(Image.open(find(pre))).convert("RGB")
        if crop: im = im.crop(crop)
        big = save(im, OUT / f"{slug}-1600.webp", 1600, 80)
        th = save(im, OUT / f"{slug}-640.webp", 640, 78)
        man.append(dict(slug=slug, cat=cat, caption=cap, w=big[0], h=big[1], tw=th[0], th=th[1]))
        print(slug, big, th, (OUT / f"{slug}-1600.webp").stat().st_size // 1024, "KB")
    (OUT / "manifest.json").write_text(json.dumps({"cats": CATS, "photos": man}, indent=1))

if __name__ == "__main__":
    main()
