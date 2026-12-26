"""Read framework files from one exact commit of a local checkout.

site-config.json holds the only two values that say where the framework lives:
the repository address and the commit. Every script uses them from here.
"""
import json
import subprocess
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
CONFIG = json.loads((HERE / "site-config.json").read_text(encoding="utf-8"))
REPOSITORY = CONFIG["repository"].rstrip("/")
COMMIT = CONFIG["commit"]
BASE = f"{REPOSITORY}/blob/{COMMIT}/"


def source_url(path):
    return BASE + quote(path, safe="/")


class Checkout:
    def __init__(self, root):
        self.root = str(root)
        self.files = self._git("ls-tree", "-r", "-z", "--name-only", COMMIT).decode("utf-8").rstrip("\0").split("\0")

    def _git(self, *args):
        return subprocess.run(["git", "-C", self.root, *args], check=True, capture_output=True).stdout

    def read(self, path):
        """The file as it is at the pinned commit, whatever is checked out."""
        return self._git("show", f"{COMMIT}:{path}").decode("utf-8")
