"""Copy the page files into docs/ and fingerprint scripts and styles, so that a
browser never mixes an older copy with a new one.
Usage: python3 build_assets.py /path/to/generated ../docs
"""
import hashlib
import re
import shutil
import sys
from pathlib import Path
from source_repo import HERE, REPOSITORY

generated, output = Path(sys.argv[1]), Path(sys.argv[2])
src = HERE / "src"
markup = (src / "index.html").read_text(encoding="utf-8")
markup, links = re.subn(r'(?<=href=")https://github\.com/[^/"]+/[^/"]+(?=")', lambda m: REPOSITORY, markup)
if not links:
    raise ValueError("index.html has no link to the source repository")
for old in output.glob("*.*.*"):
    if re.fullmatch(r"\w+\.[a-f0-9]{16}\.(js|css)", old.name):
        old.unlink()
for file in (generated / "data.js", generated / "reading.js", generated / "bundles.js", generated / "maps.js", src / "app.js", src / "style.css"):
    data = file.read_bytes()
    target = f"{file.stem}.{hashlib.sha256(data).hexdigest()[:16]}{file.suffix}"
    (output / target).write_bytes(data)
    if markup.count(f'"{file.name}"') != 1:
        raise ValueError(f"{file.name}: expected one reference in index.html")
    markup = markup.replace(f'"{file.name}"', f'"{target}"')
shutil.copyfile(src / "avatar.png", output / "avatar.png")
(output / "index.html").write_text(markup, encoding="utf-8")
