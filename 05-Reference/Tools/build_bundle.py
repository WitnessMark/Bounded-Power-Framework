#!/usr/bin/env python3
"""
build_bundle.py — assemble 00-Reading/06-AI-Registration-Bundle.md from canonical sources.

WHY: the bundle is a derived copy. Hand-assembly let the embedded form/rules drift from
canonical (the "body-double") and let standing Part 1 edits silently vanish on the next
re-paste. This script removes both failure modes: Parts 2-5 are re-injected from canonical
every run, and Part 1 is edited in ONE place (the shell), never in the rendered bundle.

LEANNESS: Parts 4 and 5 embed only the text the drafting AI needs — rule clauses,
interpretive definitions, and numeric bounds — extracted from the canonical files at build
time. The Human Understanding prose and rationale essays are dropped. There is NO separate
"rules-only" copy: the extract is a pure function of the hashed canonical file, recomputed
every build, and a verification pass fails the build if any rule clause is not byte-identical
to canonical. Part 3 drops only the form's human-onboarding framing; all 13 sections, prompts,
evidence-basis blocks, and rule footers are preserved verbatim.

WHAT IS AUTOMATED: the four embedded copies (Parts 2-5), the leanness extraction, the rebuild
date, a source-hash provenance block (hashes of the FULL canonical files), and a verification
pass that fails loudly.
WHAT IS NOT: the wording of Part 1 — that is human judgment. Edit the shell, then rebuild.

USAGE:  python3 build_bundle.py            # finds the repo by itself
   or:  python3 build_bundle.py REPO_ROOT # only if you moved the script somewhere else
Exit code 0 = built and verified. Non-zero = nothing written; see the FAIL lines.
"""
import sys, os, re, hashlib, datetime

if len(sys.argv) > 1:
    REPO = os.path.abspath(sys.argv[1])
else:
    REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

SHELL  = "05-Reference/Tools/bundle-part1-shell.md"
OUTPUT = "00-Reading/06-AI-Registration-Bundle.md"

# ----------------------------------------------------------------------------------
# Leanness extractors. Each is a pure function of the canonical text. They never reword
# binding text; they only drop whole prose/commentary blocks the drafting AI does not need.
# ----------------------------------------------------------------------------------

def _split_l2(text):
    """Split into (heading_text|None, [lines]) blocks at level-2 (## ) headings.
    First block (front matter before any ##) carries heading None."""
    blocks, head, cur = [], None, []
    for ln in text.split("\n"):
        if ln.startswith("## "):
            blocks.append((head, cur)); head = ln[3:].strip(); cur = [ln]
        else:
            cur.append(ln)
    blocks.append((head, cur))
    return blocks

def _rule_blocks(block_lines):
    """Within a section, return each ### subsection as [lines], dropping any prose/Human
    Understanding text that appears before the first ### (section-level commentary)."""
    out, cur = [], None
    for ln in block_lines:
        if ln.startswith("### "):
            if cur is not None: out.append(cur)
            cur = [ln]
        elif cur is not None:
            cur.append(ln)
    if cur is not None: out.append(cur)
    cleaned = []
    for b in out:
        while b and (b[-1].strip() == "" or b[-1].strip() == "---"):
            b.pop()
        cleaned.append(b)
    return cleaned

def transform_scbp04(text):
    """Keep: title, Rule Interpretation, Structural Closure Principle, Interpretive
    Definitions, and every '### R## …' heading + clause (verbatim). Drop: Preamble,
    Purpose, all Human Understanding prose, and section narrative."""
    KEEP_WHOLE = {"Rule Interpretation", "Structural Closure Principle", "Interpretive Definitions"}
    DROP = {"Preamble", "Purpose"}
    out = []
    for head, block in _split_l2(text):
        if head is None:
            out.extend(block); continue
        if head in KEEP_WHOLE:
            out.extend(["", *block]); continue
        if head in DROP:
            continue
        rbs = _rule_blocks(block)
        if rbs:
            out.append(""); out.append(block[0])  # "## section heading" for grouping
            for rb in rbs:
                out.append(""); out.extend(rb)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"

def transform_scbp09(text):
    """Keep the numeric bounds and acceptance requirements. Drop rationale prose:
    the 'Purpose' section and any 'Why …' / 'Rationale' subsection."""
    def level(ln):
        for n in (4, 3, 2, 1):
            if ln.startswith("#" * n + " "): return n
        return None
    out, skip_at = [], None
    for ln in text.split("\n"):
        lvl = level(ln)
        if skip_at is not None:
            if lvl is not None and lvl <= skip_at:
                skip_at = None  # heading ends the skipped block; re-evaluate it below
            else:
                continue
        if lvl is not None:
            t = ln[lvl + 1:].strip().lower()
            if t == "purpose" or t.startswith("why") or t == "rationale":
                skip_at = lvl; continue
        out.append(ln)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"

def transform_form(text):
    """Drop only the human-onboarding framing. Keep title, subtitle, all 13 sections,
    diagnostic prompts, evidence-basis blocks, and 'Rules addressed' footers verbatim."""
    DROP = {"What this form is", "Who fills it out",
            "Before you begin — three things to know", "How to submit",
            "What happens after submission", "Updating a record"}
    out = []
    for head, block in _split_l2(text):
        if head in DROP:
            continue
        out.extend(block)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"

def _rule_clauses(text):
    """Map {R##: clause_text} from any SCBP-04 rendering, for faithfulness checks."""
    d, cur, buf = {}, None, []
    for ln in text.split("\n"):
        m = re.match(r"^### (R\d+)\b", ln)
        if m:
            if cur: d[cur] = "\n".join(buf).strip()
            cur, buf = m.group(1), []
        elif ln.startswith(("### ", "## ", "# ")) or ln.strip() == "---":
            if cur: d[cur] = "\n".join(buf).strip(); cur, buf = None, []
        elif cur is not None:
            buf.append(ln)
    if cur: d[cur] = "\n".join(buf).strip()
    return d

# Parts 2-5: (PART header, one-line italic descriptor, canonical source path, transform|None)
PARTS = [
    ("# PART 2 — Registration Process Methodology",
     "*The step-by-step method for filling out the form. The AI should read this in full before drafting.*",
     "05-Reference/02-Registry-Governance/02-Registration-Process-Methodology.md", None),
    ("# PART 3 — The Registration Form",
     "*The form itself. The AI reproduces this structure exactly when producing the completed Mechanism Record. Human-onboarding framing is omitted here; the canonical form in 02-Forms/01-Registration.md carries it.*",
     "02-Forms/01-Registration.md", transform_form),
    ("# PART 4 — SCBP-04 Structural Constitution (rule clauses)",
     "*The binding rule clauses the form references by number, plus the interpretive definitions and interpretation rules. Extracted verbatim from the canonical SCBP-04 at build time; explanatory and Human Understanding prose is omitted. The full constitution, with all commentary, is 01-Framework/SCBP-04-Structural-Constitution.md.*",
     "01-Framework/SCBP-04-Structural-Constitution.md", transform_scbp04),
    ("# PART 5 — SCBP-09 Registry Acceptance Standards (bounds)",
     "*The numerical bounds and acceptance requirements the form's declarations must satisfy. Rationale prose omitted; full document is 01-Framework/SCBP-09-Registry-Acceptance-Standards.md.*",
     "01-Framework/SCBP-09-Registry-Acceptance-Standards.md", transform_scbp09),
]
CLOSING = "*End of bundle. The AI should now proceed with the Mechanism Record per Part 1 instructions.*"

def read(rel):
    p = os.path.join(REPO, rel)
    return open(p, encoding="utf-8").read() if os.path.isfile(p) else None

# Relative links in a canonical source are written relative to THAT source's
# location. When the text is injected into the bundle (which lives at a different
# depth), those links must be recomputed relative to the bundle's directory or
# they break (e.g. methodology's "../../02-Forms/..." becomes "../02-Forms/..."
# once it lives under 00-Reading/). This resolves each relative link to a repo-
# root path using the source dir, then re-expresses it relative to OUTPUT's dir.
# Absolute URLs, mailto, and bare anchors are left untouched. SCBP-04/09 carry no
# relative links, so the Part 4 clause faithfulness check is unaffected.
_OUTPUT_DIR = os.path.dirname(OUTPUT)
_LINK_RE = re.compile(r'(\]\()([^)]+)(\))')

def rewrite_links(text, src_rel):
    src_dir = os.path.dirname(src_rel)
    def repl(m):
        target = m.group(2).strip()
        if target.startswith(("http://", "https://", "mailto:", "#", "/")):
            return m.group(0)
        frag = ""
        if "#" in target:
            target, _, frag = target.partition("#")
            frag = "#" + frag
        if not target:
            return m.group(0)
        from_root = os.path.normpath(os.path.join(src_dir, target))
        new_rel = os.path.relpath(from_root, _OUTPUT_DIR)
        if m.group(2).strip().endswith("/") and not new_rel.endswith("/"):
            new_rel += "/"
        return m.group(1) + new_rel + frag + m.group(3)
    return _LINK_RE.sub(repl, text)

def sha12(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]

errors = []
shell = read(SHELL)
if shell is None:
    print(f"FAIL  shell not found: {SHELL}"); sys.exit(2)

bodies, emitted = {}, {}
for header, desc, path, tf in PARTS:
    body = read(path)
    if not body or not body.strip():
        errors.append(f"source missing or empty: {path}")
    body = body or ""
    bodies[path] = body                       # raw canonical (for hashing + faithfulness)
    emitted[path] = rewrite_links(tf(body) if tf else body, path)   # what actually goes in the bundle (links fixed for bundle location)

# ---- assemble ----
# Reproducible builds: the embedded date/timestamp are derived from
# SOURCE_DATE_EPOCH (Unix seconds, UTC) when set, so two builds of identical
# inputs are byte-identical. When unset, the build is still deterministic — it
# falls back to a fixed epoch rather than wall-clock time. Set
# SOURCE_DATE_EPOCH=$(date +%s) to stamp a real build time.
_epoch_env = os.environ.get("SOURCE_DATE_EPOCH")
if _epoch_env and _epoch_env.strip().isdigit():
    _build_dt = datetime.datetime.fromtimestamp(int(_epoch_env), datetime.timezone.utc)
else:
    # Fixed fallback (2026-01-01T00:00:00Z) keeps rebuilds byte-stable when no
    # epoch is supplied; the provenance hashes below still pin the real inputs.
    _build_dt = datetime.datetime(2026, 1, 1, tzinfo=datetime.timezone.utc)
today = _build_dt.date().isoformat()
timestamp = _build_dt.strftime("%Y-%m-%dT%H:%M:%SZ")
prov_lines = [">", "> *Build provenance (SHA-256 of FULL canonical sources, first 12 hex):*"]
prov_lines.append(f">   - Part 1 shell `{SHELL}` — `{sha12(shell)}`")
for header, desc, path, tf in PARTS:
    prov_lines.append(f">   - `{path}` — `{sha12(bodies[path])}`")
provenance = "\n".join(prov_lines)

out = shell.replace("{{REBUILD_DATE}}", today).replace("{{REBUILD_TIMESTAMP}}", timestamp).replace("{{PROVENANCE}}", provenance)
for header, desc, path, tf in PARTS:
    out += "\n---\n\n" + header + "\n\n" + desc + "\n\n---\n\n" + emitted[path].strip() + "\n"
out += "\n---\n\n" + CLOSING + "\n"

# ---- verification ----
def need(cond, msg):
    if not cond: errors.append(msg)

scbp04_path = PARTS[2][2]
form_path   = PARTS[1][2]

# Faithfulness: every rule clause in the emitted Part 4 must be byte-identical to canonical,
# and no rule may be missing.
canon_rules = _rule_clauses(bodies[scbp04_path])
emit_rules  = _rule_clauses(emitted[scbp04_path])
need(set(canon_rules) == set(emit_rules),
     f"Part 4 rule set changed by extraction: missing {sorted(set(canon_rules)-set(emit_rules))}, extra {sorted(set(emit_rules)-set(canon_rules))}")
for rid in canon_rules:
    if rid in emit_rules:
        need(canon_rules[rid] == emit_rules[rid], f"Part 4 clause text for {rid} not byte-identical to canonical")
need("R82" in emit_rules, "Part 4 missing R82 — Ecological Floor")
# Interpretive Definitions must survive (AI needs them to classify).
need("Interpretive Definitions" in emitted[scbp04_path], "Part 4 missing Interpretive Definitions")
need("Materially Influence" in emitted[scbp04_path], "Part 4 missing the Materially Influence definition")

# Part 3: all 13 sections + the §4.3 irreversible prong must survive the framing trim.
for n in range(1, 14):
    need(f"SECTION {n} " in emitted[form_path] or f"SECTION {n} —" in emitted[form_path] or f"SECTION {n}\u00a0" in emitted[form_path] or re.search(rf"SECTION {n}\b", emitted[form_path]) is not None,
         f"Part 3 missing SECTION {n} after framing trim")
need(("Irreversible ecological floor" in emitted[form_path]) or ("R82" in emitted[form_path]),
     "Part 3 (form) missing the §4.3 irreversible-ecological-floor prong")

# Part 1 standing instructions that historically vanished must be present.
need("failure of this step" in out and "downloadable" in out,
     "Part 1 download instruction missing")
need("your tool's default artifact name" in out.lower(), "Part 1 filename instruction missing")
need("NNNN" in out, "Part 1 placeholder rule (NNNN) missing")

leftover = re.findall(r"\{\{[A-Z_]+\}\}", out)
need(not leftover, f"unfilled template tokens remain: {leftover}")

idx = [out.find(h) for h in ["# PART 1 —"] + [p[0] for p in PARTS]]
need(all(i != -1 for i in idx) and idx == sorted(idx), "PART headers missing or out of order")

if errors:
    print("BUILD ABORTED — nothing written. Fix these and re-run:")
    for e in errors: print("  FAIL  " + e)
    sys.exit(1)

open(os.path.join(REPO, OUTPUT), "w", encoding="utf-8").write(out)
print(f"OK  wrote {OUTPUT}  ({len(out):,} bytes, rebuilt {timestamp})")
print("OK  verification passed:")
print(f"      - all {len(canon_rules)} rule clauses byte-identical to canonical SCBP-04")
print("      - interpretive definitions + R82 present in Part 4")
print("      - all 13 form sections present after framing trim")
print("      - download + filename + NNNN instructions present in Part 1")
print("      - no leftover tokens; 5 parts in order")
