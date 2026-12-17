#!/usr/bin/env python3
"""Verify full source files, cards and crop bounds against the public manifest."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlparse
from PIL import Image
from render_edition_case import file_within

ROOT = Path(__file__).resolve().parents[1]

def verify(root, manifest, expected):
    cfg = json.loads(file_within(root, manifest).read_text(encoding="utf-8"))
    items = cfg["items"]
    want = [f"{n:02d}" for n in range(1, expected + 1)]
    if [e["id"] for e in items] != want or len({e["title"] for e in items}) != expected:
        raise ValueError("Entries must be consecutive, uniquely titled, and complete.")
    roles = {"overview": (1200, 1600), "detail": (1200, 1600), "pair": (1344, 912)}
    seen = set()
    for case in items:
        case_id = case["id"]
        x, y, w, h = case["crop"]
        if not (0 <= x < 1 and 0 <= y < 1 and w > 0 and h > 0 and x+w <= 1 and y+h <= 1):
            raise ValueError(f"Invalid crop bounds for {case_id}.")
        if not case.get("caption", "").strip():
            raise ValueError(f"Missing actual visible detail for {case_id}.")
        u = urlparse(case["source_url"])
        if u.scheme != "https" or not u.hostname or u.username or u.password:
            raise ValueError(f"Invalid public geographical reference for {case_id}.")
        src_w, src_h = case["source_px"]
        if src_w*4 != src_h*3 or min(round((x+w)*src_w)-round(x*src_w), round((y+h)*src_h)-round(y*src_h)) < 120:
            raise ValueError(f"Non-3:4 source or too small a detail for {case_id}.")
        for role, dims in {"source": (src_w,src_h), **roles}.items():
            file = file_within(root, cfg["asset_dir"] + f"/{case_id}-{role}.jpg")
            digest = hashlib.sha256(file.read_bytes()).hexdigest()
            if digest != case["sha256"][role]:
                raise ValueError(f"Checksum mismatch: {file.name}")
            if role == "source":
                if digest in seen:
                    raise ValueError("Two different examples share one source.")
                seen.add(digest)
            with Image.open(file) as img:
                if img.size != dims or img.format != "JPEG":
                    raise ValueError(f"Wrong dimensions or type: {file.name}")
                if img.getexif().get(34853):
                    raise ValueError(f"GPS metadata in publishable file: {file.name}")
                img.load()
    print(f"{len(items)} cases, {len(items)*4} JPEG files checked")
    print("Visual review is separate: glyph legibility, local cues, captions and crop provenance.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest",default="examples/edition-5.json")
    p.add_argument("--expected",type=int,default=10)
    args=p.parse_args()
    if not 1 <= args.expected <= 99:
        p.error("Expected sample count must be 1–99.")
    try:
        verify(ROOT,args.manifest,args.expected)
    except (ValueError, OSError, KeyError, TypeError) as e:
        p.exit(1,f"{p.prog}: {e}\n")

if __name__ == "__main__":
    main()
