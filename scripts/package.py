"""Zip skills into dist/ ready to upload to Claude.
Usage: python scripts/package.py            (all skills)
       python scripts/package.py let-me-cook (one skill)"""
import sys, zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SKIP = {"CHANGELOG.md", "README.md", ".DS_Store"}
dist = BASE / "dist"; dist.mkdir(exist_ok=True)
names = sys.argv[1:] or [p.name for p in sorted((BASE / "skills").iterdir()) if p.is_dir()]
for name in names:
    src = BASE / "skills" / name
    out = dist / f"{name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            if f.is_file() and f.name not in SKIP:
                z.write(f, Path(name) / f.relative_to(src))
    print(f"packed {out.relative_to(BASE)}")
