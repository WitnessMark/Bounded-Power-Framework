#!/usr/bin/env python3
"""Archive-only preflight. Never edits, copies, deletes, commits or publishes files."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ARCHIVE_PATHS = [
    re.compile(r"(^|/)(previous|archive|archives|__pycache__|\.git)(/|$)", re.I),
    re.compile(r"(^|/)(DEVELOPMENT-ONLY[^/]*|CHANGELOG[^/]*|CHANGES\.md|HISTORY\.md)$", re.I),
    re.compile(r"/[^/]*(Change-Statement|Sandbox-Reconciliation|Release-Baseline)[^/]*$", re.I),
    re.compile(r"^05-Reference/02-Assessments/(?!README\.md$|Standing-Positions\.md$|Circularity-Answer\.md$).+"),
    re.compile(r"^05-Reference/03-Maintainer-Resources/Core-Form-Bundle-Crosswalk\.md$"),
]
# Specific references to development, not the framework's prospective edition,
# record-versioning, independent review, or historical research requirements.
HISTORY_TEXT = [
    re.compile(r"\bv1\.\d+(?:\.\d+)?\b", re.I),
    re.compile(r"\b(?:development archive|development history|development source|development snapshot|development proposal|working development proposal|development decision[s]?|public review baseline|prior development|earlier development|release baseline|change statement|historical schema[s]?|legacy schema[s]?|prior draft[s]?)\b", re.I),
    re.compile(r"\bPR\s*#?\d+\b|/pull/\d+\b|github\.com/WitnessMark/BPF-\d{4}-\d{2}-\d{2}", re.I),
    re.compile(r"(?i)(?:[/\\]previous[/\\]|Core-v1[^\s\)\]]*Change-Statement|Sandbox-Reconciliation|V1-Release-Baseline|Ethical-Questions-for-Further-Development|(?:Development-Decisions|Implementation-Audit|Foundational-Alignment-Audit|Hostile-Control-Audit|Adversarial-Operational-Audit|Outstanding-Considerations)-\d{4}-\d{2}-\d{2})"),
]
TEXT_SUFFIXES = {".md", ".txt", ".yml", ".yaml", ".py", ".js", ".mjs", ".css",
                 ".html", ".htm", ".json", ".csv", ".tsv", ".xml", ".svg", ".toml",
                 ".ini", ".sh", ".rst", ".map", ".sql", ".ts", ".tsx", ".jsx", ".webmanifest",
                 ".gitattributes", ".gitignore", ".gitmodules"}


def inspect(root):
    rows = []
    # Do not follow symlinks or silently exclude hidden files. A checkout itself
    # is allowed for inventory, but a candidate carrying .git must fail.
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if rel == ".git" or rel.startswith(".git/"):
            if rel == ".git":
                rows.append({"path": rel, "sha256": None, "classification": "archive_only",
                             "flags": ["Git metadata must not enter the candidate"]})
            continue
        if p.is_symlink():
            rows.append({"path": rel, "sha256": None, "classification": "archive_only",
                         "flags": ["Symlink must not enter the candidate"]})
            continue
        if p.is_dir():
            if any(pattern.search(rel+"/") for pattern in ARCHIVE_PATHS):
                rows.append({"path": rel, "sha256": None, "classification": "archive_only",
                             "flags": ["Excluded directory"]})
            continue
        if not p.is_file():
            rows.append({"path": rel, "sha256": None, "classification": "archive_only",
                         "flags": ["Not a regular file"]})
            continue
        raw = p.read_bytes()
        row = {"path": rel, "sha256": hashlib.sha256(raw).hexdigest(), "classification": "review", "flags": []}
        if any(pattern.search(rel) for pattern in ARCHIVE_PATHS):
            row["classification"] = "archive_only"
            row["flags"].append("Development-only path")
        try:
            content = raw.decode("utf-8")
            if "\x00" in content:
                raise UnicodeError("binary")
        except UnicodeError:
            if p.suffix.lower() in TEXT_SUFFIXES:
                row["flags"].append("Text could not be read as UTF-8")
            else:
                row["classification"] = "binary_review" if row["classification"] == "review" else row["classification"]
        else:
            for number, line in enumerate(content.splitlines(), 1):
                for pattern in HISTORY_TEXT:
                    match = pattern.search(line)
                    if match:
                        row["flags"].append(f"line {number}: {match.group(0)}")
                        break
        if row["flags"] and row["classification"] == "review":
            row["classification"] = "rewrite_or_remove"
        rows.append(row)
    return rows


def check(rows, approved):
    errors = []
    actual = {}
    for row in rows:
        name, sha, flags = row["path"], row["sha256"], row["flags"]
        if flags or row["classification"] == "archive_only":
            errors.append(f"{name}: {'; '.join(flags)}")
        if sha is not None:
            actual[name] = sha
            if approved.get(name) != sha:
                errors.append(f"{name}: missing or changed individual review hash")
    for path in sorted(set(approved)-set(actual)):
        errors.append(f"{path}: approved file missing from candidate")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["inventory", "check"])
    parser.add_argument("root", type=Path)
    parser.add_argument("--approved", type=Path)
    args = parser.parse_args()
    root = args.root.resolve(strict=True)
    if not root.is_dir():
        parser.error("root must be a directory")
    rows = inspect(root)
    if args.mode == "inventory":
        print(json.dumps(rows, indent=2))
        return 0
    if args.approved is None:
        parser.error("check requires an external, individually reviewed approved-files.json")
    approved_path = args.approved.resolve(strict=True)
    if root == approved_path or root in approved_path.parents:
        parser.error("approval manifest must be outside the candidate")
    approved = json.loads(approved_path.read_text())
    if not isinstance(approved, dict) or any(not isinstance(k, str) or not isinstance(v, str) or
                                             not re.fullmatch(r"[a-f0-9]{64}", v) for k, v in approved.items()):
        parser.error("approval manifest must map relative paths to SHA-256 hashes")
    errors = check(rows, approved)
    if not rows or not approved:
        errors.append("empty candidate or empty review manifest")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        return 1
    print(f"Preflight passed: {len(approved)} individually reviewed file hashes match; no flagged historical references.")
    print("This does not establish semantic completeness or substantive BPF conformance.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
