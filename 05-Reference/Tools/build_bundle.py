#!/usr/bin/env python3
"""
build_bundle.py — assemble 00-Reading/06-AI-Registration-Bundle.md from canonical sources.

WHY: the bundle is a derived copy. Hand-assembly let the embedded form/rules drift from
canonical (the "body-double") and let standing Part 1 edits silently vanish on the next
re-paste. This script removes both failure modes: Parts 2-5 are re-injected from canonical
every run, and Part 1 is edited in ONE place (the shell), never in the rendered bundle.

WHAT IS AUTOMATED: the four embedded copies (Parts 2-5), the rebuild date, a source-hash
provenance block, and a verification pass that fails loudly.
WHAT IS NOT: the wording of Part 1 — that is human judgment. Edit the shell, then rebuild.

USAGE:  python3 build_bundle.py            # finds the repo by itself (script lives in 05-Reference/Tools/)
   or:  python3 build_bundle.py REPO_ROOT # only if you moved the script somewhere else
Exit code 0 = built and verified. Non-zero = nothing written; see the FAIL lines.
"""
import sys, os, re, hashlib, datetime

# Repo root = two folders up from this script (…/05-Reference/Tools/build_bundle.py),
# unless a path is given as the first argument. This lets you run it from anywhere.
if len(sys.argv) > 1:
    REPO = os.path.abspath(sys.argv[1])
else:
    REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

SHELL  = "05-Reference/Tools/bundle-part1-shell.md"          # front matter + Part 1 (authored)
OUTPUT = "00-Reading/06-AI-Registration-Bundle.md"           # the rendered bundle

# Parts 2-5: (PART header, one-line italic descriptor, canonical source path)
PARTS = [
    ("# PART 2 — Registration Process Methodology",
     "*The step-by-step method for filling out the form. The AI should read this in full before drafting.*",
     "05-Reference/02-Registry-Governance/02-Registration-Process-Methodology.md"),
    ("# PART 3 — The Registration Form",
     "*The form itself. The AI reproduces this structure exactly when producing the completed Mechanism Record.*",
     "02-Forms/01-Registration.md"),
    ("# PART 4 — SCBP-04 Structural Constitution v1.0",
     "*The binding rules the form references by number (R01–R82). Only the clause text of each rule is binding; section headings and Human Understanding text are explanatory.*",
     "01-Framework/SCBP-04-Structural-Constitution.md"),
    ("# PART 5 — SCBP-09 Registry Acceptance Standards v1.0",
     "*The numerical bounds the form's declarations must fall within.*",
     "01-Framework/SCBP-09-Registry-Acceptance-Standards.md"),
]
CLOSING = "*End of bundle. The AI should now proceed with the Mechanism Record per Part 1 instructions.*"

def read(rel):
    p = os.path.join(REPO, rel)
    if not os.path.isfile(p):
        return None
    return open(p, encoding="utf-8").read()

def sha12(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]

errors, warnings = [], []

# ---- load sources ----
shell = read(SHELL)
if shell is None:
    print(f"FAIL  shell not found: {SHELL}"); sys.exit(2)

bodies = {}
for header, desc, path in PARTS:
    body = read(path)
    if not body or not body.strip():
        errors.append(f"source missing or empty: {path}")
    bodies[path] = body or ""

# ---- assemble ----
today = datetime.date.today().isoformat()
timestamp = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
prov_lines = [">", "> *Build provenance (source SHA-256, first 12 hex):*"]
prov_lines.append(f">   - Part 1 shell `{SHELL}` — `{sha12(shell)}`")
for header, desc, path in PARTS:
    prov_lines.append(f">   - `{path}` — `{sha12(bodies[path])}`")
provenance = "\n".join(prov_lines)

out = shell.replace("{{REBUILD_DATE}}", today).replace("{{REBUILD_TIMESTAMP}}", timestamp).replace("{{PROVENANCE}}", provenance)

for header, desc, path in PARTS:
    out += "\n---\n\n" + header + "\n\n" + desc + "\n\n---\n\n" + bodies[path].strip() + "\n"
out += "\n---\n\n" + CLOSING + "\n"

# ---- verification pass (checked against the assembled output + canonical) ----
def need(cond, msg):
    if not cond: errors.append(msg)

# Part 4 must carry the ecological floor, not stop at R81 (the historical body-double).
scbp04 = bodies[PARTS[2][2]]
need("R82" in scbp04, "Part 4 (SCBP-04) does not contain R82 — Ecological Floor missing")
need(scbp04.find("R81") < scbp04.find("R82") if "R82" in scbp04 else False,
     "Part 4 ordering looks wrong (R82 not after R81)")

# Part 3 form must carry the §4.3 second (irreversible) prong.
form = bodies[PARTS[0+1][2]]
need(("Irreversible ecological floor" in form) or ("R82" in form),
     "Part 3 (form) missing the §4.3 irreversible-ecological-floor prong")

# Part 1 standing instructions that historically vanished must be present.
need("failure of this step" in out and "downloadable" in out,
     "Part 1 download instruction missing (the edit that will not stay dead)")
need("your tool's default artifact name" in out.lower(),
     "Part 1 filename instruction missing")
need("NNNN" in out, "Part 1 placeholder rule (NNNN) missing")

# No unfilled template tokens may remain.
leftover = re.findall(r"\{\{[A-Z_]+\}\}", out)
need(not leftover, f"unfilled template tokens remain: {leftover}")

# All five PART headers present, in order.
idx = [out.find(h) for h in ["# PART 1 —"] + [p[0] for p in PARTS]]
need(all(i != -1 for i in idx) and idx == sorted(idx),
     "PART headers missing or out of order")

# ---- report / write ----
if errors:
    print("BUILD ABORTED — nothing written. Fix these and re-run:")
    for e in errors: print("  FAIL  " + e)
    sys.exit(1)

open(os.path.join(REPO, OUTPUT), "w", encoding="utf-8").write(out)
print(f"OK  wrote {OUTPUT}  ({len(out):,} bytes, rebuilt {timestamp})")
print("OK  verification passed:")
print("      - R82 ecological floor present in Part 4")
print("      - §4.3 irreversible prong present in Part 3")
print("      - download + filename + NNNN instructions present in Part 1")
print("      - no leftover tokens; 5 parts in order")
print("    source hashes:")
for line in prov_lines[2:]:
    print("      " + line[4:])
