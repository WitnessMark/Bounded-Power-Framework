"""Read framework files from this repository as they are now.

site-config.json says where the framework is published: the repository address
and the branch that source links open. Every script uses them from here.
"""
import json
import subprocess
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
CONFIG = json.loads((HERE / "site-config.json").read_text(encoding="utf-8"))
REPOSITORY = CONFIG["repository"].rstrip("/")
BASE = f"{REPOSITORY}/blob/{CONFIG['branch']}/"


def source_url(path):
    return BASE + quote(path, safe="/")


class Checkout:
    def __init__(self, root):
        self.root = Path(root)
        listed = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], check=True, capture_output=True).stdout
        self.files = [f for f in listed.decode("utf-8").split("\0") if f and (self.root / f).is_file()]

    def read(self, path):
        """The file as it is now in the checkout."""
        return (self.root / path).read_bytes().decode("utf-8")
