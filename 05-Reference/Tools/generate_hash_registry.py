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
  - The registry does not hash itself, and does not hash the 04-Registry records
    (except REG-0001-BPF, the framework's own record), per the file's own note.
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
    "02-Forms/02-Stop-Trigger.md",
    "04-Registry/SCBP-REG-0001-BPF.md",
    "05-Reference/02-Registry-Governance/01-Registry-Charter.md",
]
# Provenance / origin documents — what BPF was built from.
PROVENANCE = [
    "00-Reading/01-BPF-Reasoning.md",                    # renamed from 01-Reasoning-BPF.md
    "05-Reference/06-Supporting-Data/Major-US-Political-Events-1900-2026.csv",  # supporting dataset — kept under integrity coverage
]

BEGIN = "----- BEGIN HASHES (sha256  bytes  path) -----"
END   = "----- END HASHES -----"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest(), path.stat().st_size

def collect():
    hashed, missing = [], []
    for rel in CANONICAL + PROVENANCE:
        p = ROOT / rel
        if p.exists():
            digest, size = sha256(p)
            hashed.append((rel, digest, size))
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
    for rel, digest, size in hashed:
        tag = "  (constitutional — binding)" if "SCBP-04" in rel else ""
        w(f"{rel}{tag}")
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
    w("Updates to any hashed artifact produce a new entry here. Prior entries")
    w("are preserved as historical record. Silent replacement of an entry")
    w("without preservation of the prior entry is itself a finding under R56")
    w("(Canonical Integrity Requirement).")
    w("")
    w("------------------------------------------------")
    w("")
    w("# Machine-readable block (used by --verify). Do not hand-edit.")
    w(BEGIN)
    for rel, digest, size in hashed:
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
