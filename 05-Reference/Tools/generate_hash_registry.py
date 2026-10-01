#!/usr/bin/env python3
"""
generate_hash_registry.py — (re)mint 05-Reference/05-Maintainer-Resources/00-SCBP-Hash-Registry.txt.

WHAT IT DOES
  Computes a SHA-256 over the raw bytes of each canonical artifact (the same hash
  `sha256sum <path>` produces) and writes them into the hash registry with today's
  date. This is the R56 "freeze" step: run it LAST, after every rename/edit is done,
  right before you download the staging copy.

TWO MODES
  python3 generate_hash_registry.py            # generate / re-mint the registry
  python3 generate_hash_registry.py --verify   # recompute and compare to the file;
                                                # reports OK / CHANGED / MISSING per artifact

NOTES
  - Missing files are reported loudly and SKIPPED, never silently dropped. If you
    rename Reasoning-BPF or haven't added the CSV yet, you'll see it in the SKIPPED
    list — update ARTIFACTS below or add the file, then re-run.
  - Hash is over the file's raw bytes. For stable hashes keep files UTF-8 (no BOM),
    LF line endings, no trailing spaces, single trailing newline.
  - The registry does not hash itself. As of this version it DOES hash every
    04-Registry/SCBP-REG-*.md record (auto-discovered), so a silent edit to any
    record is detectable. It does NOT hash the generated index/summary/README,
    which are rebuilt on every change and would churn the hashes constantly.
    Consequence: adding or editing any record means re-minting this file, so it
    now changes far more often than when only the canonical core was covered.
"""
import sys, hashlib, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT  = ROOT / "05-Reference" / "05-Maintainer-Resources" / "00-SCBP-Hash-Registry.txt"

# --- The canonical set. Edit these lists if filenames change. ----------------
# Paths are relative to the repo root.
CANONICAL = [
    "01-Framework/SCBP-01-Orientation.md",
    "01-Framework/SCBP-02-Foundational-Theory.md",
    "01-Framework/SCBP-03-Operations-Manual.md",
    "01-Framework/SCBP-04-Structural-Constitution.md",   # constitutional — binding
    "01-Framework/SCBP-05-Testing-Protocol.md",
    "01-Framework/SCBP-06-Enforcement-System.md",
    "01-Framework/SCBP-07-Integration-and-Adversarial-Testing.md",
    "01-Framework/SCBP-08-Civic-Trigger-Protocol.md",
    "01-Framework/SCBP-09-Registry-Acceptance-Standards.md",
    "02-Forms/01-Registration.md",
    "02-Forms/02-Witness-Report.md",
    "04-Registry/SCBP-REG-0001-BPF.md",
    "05-Reference/02-Registry-Governance/01-Registry-Charter.md",
]
# Provenance / origin documents — what BPF was built from.
PROVENANCE = [
    "00-Reading/01-BPF-Reasoning.md",                    # renamed from 01-Reasoning-BPF.md
    "05-Reference/06-Supporting-Data/Major-US-Political-Events-1900-2026.csv",  # supporting dataset — kept under integrity coverage
]

# Registry Mechanism Records — auto-discovered so new filings are covered without
# editing this file. REG-0001 stays under CANONICAL above, so it is excluded here
# to avoid a duplicate entry.
_canon_set = set(CANONICAL + PROVENANCE)
REGISTRY_RECORDS = sorted(
    str(p.relative_to(ROOT))
    for p in (ROOT / "04-Registry").glob("SCBP-REG-*.md")
    if str(p.relative_to(ROOT)) not in _canon_set
)

BEGIN = "----- BEGIN HASHES (sha256  bytes  path) -----"
END   = "----- END HASHES -----"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest(), path.stat().st_size

def collect():
    """Return (hashed, missing). hashed entries are (rel, digest, size, group)."""
    hashed, missing = [], []
    groups = (("canonical", CANONICAL + PROVENANCE), ("registry", REGISTRY_RECORDS))
    for group, rels in groups:
        for rel in rels:
            p = ROOT / rel
            if p.exists():
                digest, size = sha256(p)
                hashed.append((rel, digest, size, group))
            else:
                missing.append(rel)
    return hashed, missing

def generate():
    hashed, missing = collect()
    today = datetime.date.today().isoformat()
    lines = []
    w = lines.append
    w("BOUNDED POWER FRAMEWORK — HASH REGISTRY")
    w("================================================")
    w("")
    w(f"STATUS: Generated {today}")
    w("")
    w("------------------------------------------------")
    w("")
    w("PURPOSE")
    w("-------")
    w("This file records cryptographic fingerprints (SHA-256) of the")
    w("canonical artifacts of the Bounded Power Framework. Any modification")
    w("to a hashed file produces a different hash, making silent alteration")
    w("detectable. The hashes secure each file's integrity within this")
    w("repository. They are not enforcement primitives.")
    w("")
    w("The Structural Constitution (SCBP-04) is the only document whose")
    w("clause text carries binding authority. The operational documents,")
    w("the registry charter, and the registration form are hashed because")
    w("each is a canonical artifact referenced by the Constitution and by")
    w("the registry's operating logic. The provenance documents (the BPF")
    w("reasoning and the source dataset it was built from) are hashed to")
    w("fix the origin record.")
    w("")
    w("Every accepted registry Mechanism Record (04-Registry/SCBP-REG-*.md) is")
    w("also hashed and listed under REGISTRY RECORDS below, so a silent edit to")
    w("any published record is detectable. The generated index, summary, and")
    w("registry README are deliberately NOT hashed: they are rebuilt from the")
    w("records on every change and would otherwise churn constantly.")
    w("")
    w("------------------------------------------------")
    w("")
    w("HOW TO VERIFY")
    w("-------------")
    w("1. File encoding UTF-8, no BOM; line endings LF; no trailing spaces;")
    w("   file ends with exactly one newline.")
    w("2. From the repository root, run:  sha256sum <path-as-listed-here>")
    w("3. Compare to the hash recorded below — it must match exactly.")
    w("   Or run:  python3 05-Reference/Tools/generate_hash_registry.py --verify")
    w("If a file's hash does not match its entry, the file has been altered")
    w("from the version originally hashed.")
    w("")
    w("------------------------------------------------")
    w("")
    w("HASHES")
    w("------")
    canonical_hashed = [h for h in hashed if h[3] == "canonical"]
    registry_hashed  = [h for h in hashed if h[3] == "registry"]
    for rel, digest, size, _group in canonical_hashed:
        tag = "  (constitutional — binding)" if "SCBP-04" in rel else ""
        w(f"{rel}{tag}")
        w(f"    sha256: {digest}")
        w(f"    bytes:  {size}")
        w("")
    if registry_hashed:
        w("REGISTRY RECORDS (04-Registry/SCBP-REG-*.md — auto-discovered)")
        w("-------------------------------------------------------------")
        w("")
        for rel, digest, size, _group in registry_hashed:
            w(rel)
            w(f"    sha256: {digest}")
            w(f"    bytes:  {size}")
            w("")
    if missing:
        w("NOT FOUND AT MINT TIME (not hashed — add the file or fix the path, then re-run):")
        for rel in missing:
            w(f"    - {rel}")
        w("")
    w("------------------------------------------------")
    w("")
    w("AMENDMENT")
    w("---------")
    w("Updates to any hashed artifact produce a new mint of this file. The full")
    w("history of prior hashes is preserved in version control (git), not inside")
    w("this file: each re-mint is a separate commit, so any earlier hash for any")
    w("artifact remains recoverable from history. Replacing an entry WITHOUT that")
    w("commit trail — e.g. editing this file by hand outside version control — is")
    w("itself a finding under R56 (Canonical Integrity Requirement).")
    w("")
    w("------------------------------------------------")
    w("")
    w("# Machine-readable block (used by --verify). Do not hand-edit.")
    w(BEGIN)
    for rel, digest, size, _group in hashed:
        w(f"{digest}  {size}  {rel}")
    w(END)
    w("")
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)}  ({len(hashed)} artifacts hashed, dated {today})")
    if missing:
        print(f"SKIPPED {len(missing)} not-found file(s):")
        for rel in missing:
            print(f"  - {rel}")

def verify():
    if not OUT.exists():
        print("No hash registry to verify against. Run without --verify first."); sys.exit(2)
    text = OUT.read_text(encoding="utf-8", errors="ignore")
    if BEGIN not in text or END not in text:
        print("No machine-readable hash block found in the registry."); sys.exit(2)
    block = text.split(BEGIN, 1)[1].split(END, 1)[0].strip().splitlines()
    recorded = {}
    for line in block:
        parts = line.strip().split(None, 2)
        if len(parts) == 3:
            digest, _size, rel = parts
            recorded[rel] = digest
    ok = changed = missing = 0
    for rel, want in recorded.items():
        p = ROOT / rel
        if not p.exists():
            print(f"MISSING  {rel}"); missing += 1; continue
        got, _ = sha256(p)
        if got == want:
            print(f"OK       {rel}"); ok += 1
        else:
            print(f"CHANGED  {rel}\n           recorded {want}\n           current  {got}"); changed += 1
    print(f"\n{ok} OK, {changed} changed, {missing} missing, of {len(recorded)} recorded.")
    if changed or missing:
        sys.exit(1)

if __name__ == "__main__":
    if "--verify" in sys.argv:
        verify()
    else:
        generate()
