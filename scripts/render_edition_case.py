#!/usr/bin/env python3
"""Rebuild an edition comparison from a wordless source and its recorded crop."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def file_within(root, relative):
    p = Path(relative)
    if p.is_absolute() or ".." in p.parts or not relative:
        raise ValueError(f"Expected a repository-relative path, got {relative!r}")
    path = (root / p).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f"Path leaves the repository: {relative!r}")
    return path

def load_case(root, manifest, case_id):
    if not re.fullmatch(r"[0-9]{2}", case_id) or case_id == "00":
        raise ValueError("Use a two-digit case number, such as 01.")
    cfg = json.loads(file_within(root, manifest).read_text(encoding="utf-8"))
    matches = [x for x in cfg["items"] if x["id"] == case_id]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one entry for {case_id}.")
    case = matches[0]
    crop = case["crop"]
    if len(crop) != 4 or not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in crop):
        raise ValueError("Crop must have four numeric entries: x, y, w, h.")
    x, y, w, h = crop
    if not (0 <= x < 1 and 0 <= y < 1 and w > 0 and h > 0 and x+w <= 1 and y+h <= 1):
        raise ValueError("Crop is outside the source image.")
    source = file_within(root, cfg["asset_dir"] + "/" + case_id + "-source.jpg")
    if sha256(source.read_bytes()).hexdigest() != case["sha256"]["source"]:
        raise ValueError(f"Source checksum mismatch: {source.name}")
    return source, case

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("id", help="Two-digit sample ID, e.g. 01")
    p.add_argument("--manifest", default="examples/edition-5.json")
    p.add_argument("--out", required=True, type=Path, help="Output directory (use a new directory for each run)")
    p.add_argument("--serif", required=True)
    p.add_argument("--sans", required=True)
    p.add_argument("--serif-index", type=int, default=0)
    p.add_argument("--sans-index", type=int, default=0)
    a = p.parse_args()
    try:
        source, c = load_case(ROOT, a.manifest, a.id)
        if any((a.out / f"{a.id}-{k}.jpg").exists() for k in ("overview", "detail", "pair")):
            raise ValueError("Output already exists. Use a fresh output directory.")
        args = [sys.executable, str(ROOT / "scripts/compose_collection.py"), str(source), str(a.out),
                "--number", str(int(a.id)), "--title", c["title"], "--caption", c["caption"],
                "--crop", *(str(x) for x in c["crop"]), "--serif", a.serif,
                "--sans", a.sans, "--serif-index", str(a.serif_index), "--sans-index", str(a.sans_index)]
        subprocess.run(args, check=True)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        p.exit(1, f"{p.prog}: {exc}\n")

if __name__ == "__main__":
    main()
