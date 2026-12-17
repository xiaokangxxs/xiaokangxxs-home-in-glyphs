#!/usr/bin/env python3
"""Check the 10 source plates and every downloadable card on disk."""
from pathlib import Path
import hashlib
import json
import re
from PIL import Image

def verify(root):
    config = json.loads((root / "examples/atlas.json").read_text(encoding="utf-8"))
    items = config["items"]
    assert [entry["id"] for entry in items] == [f"{i:02d}" for i in range(1,11)]
    assert len({item["title"] for item in items}) == 10
    data = root / "assets/atlas"
    count = 0
    for item in items:
        x, y, w, h = item["crop"]
        assert 0 <= x < 1 and 0 <= y < 1 and w>0 and h>0 and x+w <= 1 and y+h <= 1
        for role, dims in {"source": tuple(item["source_px"]), "overview":(1200,1600), "detail":(1200,1600), "pair":(1344,912)}.items():
            f = data / f"{item['id']}-{role}.jpg"
            assert hashlib.sha256(f.read_bytes()).hexdigest() == item["sha256"][role], f.name
            with Image.open(f) as im:
                assert im.size == dims, f"{f.name}: {im.size}"
                assert role!="source" or im.width*4==im.height*3
                if role=="source":
                    assert round((x+w)*im.width)-round(x*im.width)>=120
                    assert round((y+h)*im.height)-round(y*im.height)>=120
                im.verify()
            count += 1
        assert re.match(r"https://[^/]+/", item["source_url"]), item["id"]
    print(f"{len(items)} cases, {count} JPEG files verified (size/dimensions/crop bounds/checksum).")
    print("Human review is still required for glyphs, props, captions and source claims.")

if __name__ == "__main__":
    verify(Path(__file__).resolve().parent.parent)
