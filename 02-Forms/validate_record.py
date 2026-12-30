#!/usr/bin/env python3
"""
BPF record checker v1.0.3 (2026-12-30), for recognized public forms and archived development records.

Checks registration records, witness statements, witness reports made with
the earlier Witness Report form v1, and authority responses. Reads VOCAB.yml from its own folder.

Usage (from the repository root):
    python3 02-Forms/validate_record.py FILE [FILE ...]
    python3 02-Forms/validate_record.py 03-Examples/SCBP-*.md 04-Registry/SCBP-*.md
    python3 02-Forms/validate_record.py --vocab path/to/VOCAB.yml FILE
    python3 02-Forms/tests/run_tests.py      (tests the checker itself)

What it checks:
  - front matter parses, required fields present, versions and dates stated
  - every vocabulary value comes from VOCAB.yml
  - registration: every listed power has a body section; finding values valid;
    observed records contain no Part E commitments; record_url is NONE or a
    web address
  - registration checks (form v1.6, "Checks before publishing"): the
    'checks' field says only what was done. ai_reviewed needs at least one
    separate AI review (kind: separate, the default) by a tool other than
    the drafting tool, with no finding left open in any review (form v1.9;
    before it, two were asked for);
    self and agent reviews are recorded but never count;
    source_checked needs a person_check date and no source still marked
    unverified. The Status line in At a glance must be the wording for that
    status, and any date in it must be one of the checks' dates. An
    ai_assisted record with no 'checks' field, or a banner saying the record
    may contain fabricated facts, gets a warning
  - registration wording (form v1.7): a sentence or table row about
    money, a court case, a settlement, a penalty, a conviction or an
    allegation must cite at least one source of kind quote with the
    source's exact words; "documented", "established" or "adjudicated"
    used as a claim needs a source tag in the same sentence; and loaded or
    verdict words (concealment, cover-up, corrupt, shielding...) outside a
    quotation are flagged. A risky claim with no quote is an error for form
    v1.7 and later and a warning for older records; the other two are
    always warnings, for a person to read
  - right of reply (recommended, form v1.7): checks.right_of_reply has the
    right shape; a source_checked record about an organization that is not
    a government, with none recorded, is warned
  - revised registrations: supersedes names the same record_id and the
    version just before, and the change-history heading names that version
  - authority responses: response_to names a registration record_id and a
    version; the response_id carries that record's suffix
  - witness statements (Witness Statement form v1): dates, location,
    identity choice and status; a statement carries no report type or
    stop-signal basis (a warning if it does), and its numbers are the
    witness's own, so none is flagged as unsourced
  - witness reports (Witness Report form v1): report type, dates, location, stop-signal basis, and
    identity choice; verification_hash is NONE or a 64-character SHA-256 code
    (never the secret phrase); record_id is NONE or shaped like a
    registration ID, and power_id is UNKNOWN or P1, P2... (UNKNOWN when
    record_id is NONE). The optional sections and the resolution are never
    required. A witness report may keep its fields at the end, in a ```yaml
    block under "## Technical details", so a person reads the report first;
    the older layout, with the fields on top, is still accepted. A witness's
    private copy (its first line is "**Private copy.**"; the older wordings
    "**Full copy. Private.**" and "**Full copy: private.**" are also read)
    keeps names on purpose: the name and
    officeholder warnings give way to one warning to keep it private, and its
    file name should end in -PRIVATE
  - links between files checked together: when a witness report and the
    registration it names are both on the command line, the named power
    must exist in that record; a report listed in a registration's B11 must
    name that record and power
  - every source tag [S#] used in the text exists in the Sources table, and
    every source row has a link (or 'first_hand') and a location
  - NUMBERS WITHOUT SOURCES: any line stating a figure (count, %, money,
    duration, year) with no [S#] tag is flagged. This is how invented values
    are caught.
  - COURT CASES WITHOUT SOURCES: a case cited by name ("A v. B") with no
    [S#] tag is an error in a registration and a warning in a report, since
    a case cited from memory may not exist or may not say what is claimed.
  - conduct tied to an office held by one person (the Sheriff, the Mayor)
    near words such as accused or misconduct is flagged for human review:
    such an office identifies its holder
  - placeholder text left unfilled
  - B6 Floor checklist: each of the twelve Floor rows of form v1 is present
    as its own table row (a WARN, so older records still pass)

What it cannot check:
  - whether a source actually says what the record claims (a person must)
  - whether a value marked UNKNOWN could have been found
  - whether an earlier version or the answered record exists, or whether
    every change was disclosed
  - links to a record or report that is not among the files given
  - whether people are named (it warns about titles followed by a
    capitalized word, and flags capitalized name-like pairs near accusation
    words, for human review only)

Exit code 0 = no errors (warnings may remain); 1 = errors found.
"""
import re
import sys
import os
import datetime

try:
    import yaml
except ImportError:
    print("This checker needs PyYAML:  pip install pyyaml")
    sys.exit(2)

CHECKER_VERSION = "v1.0.3"
# Each public form edition and the Core Requirements edition it must name.
PUBLIC_EDITIONS = {
    ("v1", "2026-12-23"): ("v1", "2026-12-23"),
    ("v1.0.1", "2026-12-26"): ("v1.0.1", "2026-12-26"),
    ("v1.0.2", "2026-12-26"): ("v1.0.2", "2026-12-26"),
    ("v1.0.3", "2026-12-30"): ("v1.0.3", "2026-12-30"),
}
# Forms with the B4a, B6a and B9a schedules and a structured Part E.
SCHEDULED_FORMS = {("v1.0.2", "2026-12-26"), ("v1.0.3", "2026-12-30")}
# Exact known development identities; extend only from an archived form/core.
# These are accepted for compatibility, not as substitutes for the current form.
HISTORICAL_EDITIONS = {
    "registration": {
        ("v1", "2026-11-05"): ("v1", "2026-11-05"),
        ("v1.6", "2026-12-13"): ("v1", "2026-11-05"),
        ("v1.7", "2026-12-13"): ("v1", "2026-11-05"),
    },
    "authority-response": {("v1", "2026-11-05"): ("v1", "2026-11-05")},
    "witness-report": {("v1", "2026-11-05"): ("v1", "2026-11-05")},
    "witness-statement": {("v1", "2026-12-12"): ("v1", "2026-11-05")},
    "registration_card": {
        ("v1.15", "2026-12-22"): ("v1.2.3", "2026-12-20"),
        ("v1.16", "2026-12-22"): ("v1.2.3", "2026-12-20"),
    },
    "power_evaluation": {
        ("v1.15", "2026-12-22"): ("v1.2.3", "2026-12-20"),
        ("v1.16", "2026-12-22"): ("v1.2.3", "2026-12-20"),
    },
}
HERE = os.path.dirname(os.path.abspath(__file__))

SPECIAL = {"UNKNOWN", "NONE EXISTS", "NONE"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")
SRC_TAG = re.compile(r"\[S(\d+)\]|\[EX\]")
S_ONLY = re.compile(r"\[S(\d+)\]")
RULE_REF = re.compile(r"\b\d\.[A-E]\.\d+\b|\b\d\.\d+\b|\bPart [IVX]+\b|\b2\.[A-D]\b|\bR\d{2}\b")
NUMBER_RE = re.compile(
    r"(\$\s?\d[\d,.]*|\d[\d,.]*\s?%|\b\d{1,3}(,\d{3})+\b|\b\d+(\.\d+)?\s?(million|billion|thousand|percent|years?|months?|days?|hours?|people|persons|consumers|residents|employees|staff|cases|files|records)\b|\b(19|20)\d{2}\b|\b\d{2,}\b)",
    re.I)
PLACEHOLDER_RE = re.compile(r"\[(Institution name|Institution|short name|S#|Incident date)\]|\{SUFFIX\}|YYYY-MM-DD")


class UniqueLoader(yaml.SafeLoader):
    """Reject ambiguous mappings, including merged duplicate keys."""
    def construct_mapping(self, node, deep=False):
        self.flatten_mapping(node)
        seen = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=deep)
            try:
                if key in seen:
                    raise yaml.constructor.ConstructorError(
                        None, None, "duplicate YAML key", key_node.start_mark)
                seen.add(key)
            except TypeError:
                raise yaml.constructor.ConstructorError(
                    None, None, "unhashable YAML key", key_node.start_mark)
        return super().construct_mapping(node, deep=deep)


def load_record_yaml(text):
    return yaml.load(text, Loader=UniqueLoader)


def load_vocab(path):
    with open(path) as f:
        return yaml.safe_load(f)


TECH_BLOCK = re.compile(r"^#{1,3}\s*Technical details[^\n]*\n[\s\S]*?^```ya?ml[ \t]*\n([\s\S]*?)^```[ \t]*\n*\Z", re.M)


def split_trailing_block(text):
    """A witness report may keep its fields at the end, under '## Technical details',
    in a ```yaml block, so a person reads the report first."""
    m = TECH_BLOCK.search(text)
    if not m:
        return None, text
    body = re.sub(r"\n---[ \t]*\n\s*$", "\n", text[: m.start()])
    return m.group(1), body


def split_front_matter(text):
    if not text.startswith("---"):
        return None, text
    parts = text.split("\n---", 2)
    if len(parts) < 2:
        return None, text
    fm = parts[0][3:]
    body = parts[1] if len(parts) == 2 else parts[1] + "\n---" + parts[2]
    # body begins after the closing '---' line
    body = body.split("\n", 1)[1] if "\n" in body else ""
    return fm, body


class Report:
    def __init__(self, path):
        self.path = path
        self.errors = []
        self.warnings = []
        self.reviews = []

    def err(self, m): self.errors.append(m)
    def warn(self, m): self.warnings.append(m)
    def review(self, m): self.reviews.append(m)

    def show(self):
        print(f"\n== {os.path.basename(self.path)} ==")
        for m in self.errors: print("  ERROR   ", m)
        for m in self.warnings: print("  WARN    ", m)
        for m in self.reviews: print("  REVIEW  ", m)
        if not (self.errors or self.warnings or self.reviews):
            print("  OK")


def version_identity(item):
    """Version and date identify an edition; missing metadata stays unknown."""
    return (str(item.get("version", "")), str(item.get("date", ""))) if isinstance(item, dict) else ("", "")


def current_form(fm):
    return version_identity(fm.get("form")) in PUBLIC_EDITIONS


def check_versions(fm, r, form_name):
    form = fm.get("form")
    names = form_name if isinstance(form_name, tuple) else (form_name,)
    if not isinstance(form, dict) or form.get("name") not in names or not form.get("version") or not form.get("date"):
        r.err(f"'form' must be {{name: {' or '.join(names)}, version, date}}")
    cr = fm.get("core_requirements")
    if not isinstance(cr, dict) or not cr.get("version") or not cr.get("date"):
        r.err("'core_requirements' must state {version, date}")
    identity = version_identity(form)
    expected_core = PUBLIC_EDITIONS.get(identity)
    if identity in SCHEDULED_FORMS | {("v1.0.1", "2026-12-26")} and record_kind(fm) not in ("registration", "registration_card", "power_evaluation"):
        expected_core = None
    if expected_core is None:
        expected_core = HISTORICAL_EDITIONS.get(record_kind(fm), {}).get(identity)
    if expected_core is None:
        r.err("unrecognized form edition (version and date); establish an archived edition before using historical compatibility")
    elif version_identity(cr) != expected_core:
        core_v, core_d = expected_core
        label = "public" if current_form(fm) else "historical"
        r.err(f"{label} {form['version']} form must name Core Requirements {core_v} dated {core_d}; "
              "historical evaluations retain their original stamps")
    b = fm.get("bundle")
    if b not in ("NONE", None) and not (isinstance(b, dict) and b.get("version") and b.get("date")):
        r.err("'bundle' must be NONE or {version, date}")
    if not fm.get("vocab_version"):
        r.err("'vocab_version' missing")
    elif current_form(fm) and fm.get("vocab_version") != "v1":
        r.err(f"public {form['version']} form requires vocabulary v1")


def check_date(val, name, r, allow=("UNKNOWN", "NONE", "ongoing")):
    if isinstance(val, (datetime.date, datetime.datetime)):
        return
    if val in allow:
        return
    if not _as_date(val):
        r.err(f"'{name}' must be YYYY-MM-DD or one of {list(allow)} (got {val!r})")


def in_vocab(val, key, vocab, r, field=None, extra=()):
    allowed = list(vocab.get(key, [])) + list(extra)
    # "unknown" is accepted in any case where the vocabulary has an unknown value
    if isinstance(val, str) and val.lower() == "unknown" and any(
            isinstance(a, str) and a.lower() == "unknown" for a in allowed):
        return
    if val not in allowed:
        r.err(f"'{field or key}' value {val!r} not in VOCAB.yml {key}: {allowed}")


def sources_table(body, r=None):
    """Return dict S# -> row cells from Part C table."""
    rows = {}
    for line in body.splitlines():
        m = re.match(r"\|\s*S(\d+)\s*\|(.*)\|\s*$", line)
        if m:
            cells = [c.strip() for c in m.group(2).split("|")]
            if m.group(1) in rows and r is not None:
                r.err(f"duplicate source ID S{m.group(1)}")
            rows[m.group(1)] = cells
    return rows


# Abbreviations that end in a period but do not end a sentence, so that
# "the D.C. Circuit ... [S4]" is read as one sentence with its tag.
ABBREV = re.compile(r"\b(?:[A-Z]\.){2,}|\b(?:Mr|Mrs|Ms|Dr|Hon|St|No|Nos|Inc|Corp|Co|Ltd|Jr|Sr|vs|v|cf|al|Art|Sec|Stat|Cir|Ct|App|Supp|Fed|Reg)\.")


def sentences(s):
    """Split text into sentences, without splitting after a known abbreviation."""
    masked = ABBREV.sub(lambda m: m.group(0).replace(".", "\0"), s)
    return [p.replace("\0", ".") for p in re.split(r"(?<=[.!?])\s+", masked)]


def segments(line, skip_cols):
    """Split a line into table cells (minus skipped columns) or sentences."""
    s = line.strip()
    if s.startswith("|"):
        if SRC_TAG.search(s):      # a table row's Source column covers the whole row
            return []
        cells = [c for c in s.strip("|").split("|")]
        return [c for k, c in enumerate(cells) if k not in skip_cols]
    return sentences(s)


ISO_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
FIRST_HAND_ROW = re.compile(r"my own observation|my_observation", re.I)
# witness-report sections written from the witness's own experience
# Witness report sections that hold the witness's own account and answers. Matched by
# name, so both report layouts work: the older one ("2. What happened", "7. About you") and
# form v1 (single numbers, the witness's account first). A witness statement is first-hand throughout.
WITNESS_FIRST_HAND = re.compile(
    r"What happened(?! next)|About you|own words|Effect on people|People affected|Earlier warnings|"
    r"What seems wrong|Protective duty|What this shows|Potential harm|Timeline|^#{1,3}\s*\d+\.\s*The witness\s*$|"
    r"How it affected|Who was affected|reported before|What feels wrong|should have done|happen to others|get worse",
    re.I)


def unsourced_numbers(body, r, as_error=True, offset=0, witness=False, statement=False):
    if statement:
        return      # a witness statement is the witness's own account throughout
    in_code = False
    skip_section = False
    first_hand = False
    in_inventory = False
    skip_cols = set()
    count = 0
    for i, line in enumerate(body.splitlines(), 1 + offset):
        s = line.strip()
        if s.startswith("|") and (("Required" in s and "Observed" in s) or ("Question" in s and "Answer" in s)):
            # template text columns (rule summaries, floor questions) are not claims
            skip_cols = {k for k, c in enumerate(s.strip("|").split("|"))
                         if c.strip().startswith(("Required", "Question", "Floor", "Requirement"))}
            continue
        if not s.startswith("|"):
            skip_cols = set()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if re.match(r"^#{1,3} ", s):
            # don't scan the sources section or honesty section
            skip_section = bool(re.search(r"PART C|Sources|PART D|Honesty|PART E|Resolution|What happened next", s, re.I))
            first_hand = witness and bool(WITNESS_FIRST_HAND.search(s))
            in_inventory = False
            continue
        if in_code or skip_section or not s:
            continue
        if re.match(r"^\|\s*S\d+\s*\|", s):
            continue
        if witness:
            # the witness's own account: first-hand sections, quotes, own-observation
            # evidence rows, and the inventory of what exists are their own source
            if re.match(r"^\*\*(What exists but isn|Kept, not attached|What I have)", s):
                in_inventory = True
                continue
            if first_hand or in_inventory or s.startswith(">") or (s.startswith("|") and FIRST_HAND_ROW.search(s)):
                continue
            if s.startswith("|") and re.search(r"https?://", s):
                continue    # an evidence row whose source is a link: the link is its source
            if re.match(r"^[-*]\s*(Which institution, and where:|\*\*Institution:\*\*|\*\*Who:\*\*)", s):
                continue    # a place (a street number, a unit) is not a quantity
            s = ISO_DATE.sub(" ", s)
        elif STATUS_LINE_RE.match(s):
            s = ISO_DATE.sub(" ", s)    # the Status line's dates are the checks' dates, compared in check_checks
        for seg in segments(s, skip_cols):
            if SRC_TAG.search(seg) or not seg.strip():
                continue
            hit = _number_in(seg)
            if hit:
                count += 1
                if count <= 40:
                    (r.err if as_error else r.warn)(f"line {i}: number without a source tag -> \"{hit}\" in: {seg.strip()[:110]}")
    if count > 40:
        (r.err if as_error else r.warn)(f"... {count - 40} more unsourced numbers")


def _number_in(s):
        cleaned = re.sub(r"https?://\S+", " ", s)                    # web addresses are not claims
        cleaned = RULE_REF.sub(" ", cleaned)
        cleaned = re.sub(r"\b(P|S)\d+\b", " ", cleaned)             # power / source ids
        cleaned = re.sub(r"SCBP-[A-Z]+-[\w-]+", " ", cleaned)       # record ids
        cleaned = re.sub(r"\b[A-Z]{2,}[-/]\d[\w/-]*", " ", cleaned)  # case and complaint numbers such as OPA-2026-0912
        cleaned = re.sub(r"\btier[:\s]*\d\b|\b\d\s*[–-]\s*\d\b", " ", cleaned, flags=re.I)
        cleaned = re.sub(r"^\s*[-*]?\s*\d+[.)]\s", " ", cleaned)    # list numbering
        cleaned = re.sub(r"^\|\s*\d+\s*\|", "|", cleaned)          # table row numbering
        cleaned = re.sub(r"\b[A-Z]\d\.?\b", " ", cleaned)           # field labels A1, B4
        m = NUMBER_RE.search(cleaned)
        return m.group(0).strip() if m else None


CASE_RE = re.compile(r"\b[A-Z][A-Za-z.&']+(?: [A-Z][A-Za-z.&']+){0,4},? v\. [A-Z][A-Za-z.&']+")


def unsourced_cases(body, r, as_error=True, offset=0):
    """A court case named without a source tag (or, in a report, a link)."""
    in_code, skip = False, False
    for i, line in enumerate(body.splitlines(), 1 + offset):
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if re.match(r"^#{1,3} ", s):
            skip = bool(re.search(r"PART C|Sources|PART D|Honesty|PART E|Resolution|What happened next", s, re.I))
            continue
        if in_code or skip or re.match(r"^\|\s*S\d+\s*\|", s):
            continue
        # keep "A v. B" in one piece: the sentence splitter would end a sentence at "v."
        for seg in segments(s.replace(" v. ", " v.@@"), set()):
            seg = seg.replace(" v.@@", " v. ")
            m = CASE_RE.search(seg)
            if m and not SRC_TAG.search(seg) and not re.search(r"https?://", seg):
                (r.err if as_error else r.warn)(
                    f"line {i}: court case cited without a source: \"{m.group(0)}\" - link the decision or a report of it, or leave it out")


ONE_PERSON_OFFICES = r"(Sheriff|Mayor|Governor|Lieutenant Governor|County Executive|City Manager|Superintendent|Police Chief|Chief of Police|Fire Chief|Attorney General|Prosecutor|District Attorney|Chief Executive|Chief Executive Officer|Executive Director)"


def office_conduct(body, r, offset=0):
    """REVIEW: conduct words beside an office that only one person holds."""
    words = r"\b(accused|alleged|misconduct|abuse[sd]?|fraud|corrupt\w*|lied|concealed|retaliat\w+|sued|indicted|convicted|charged|harass\w*|negligen\w+)\b"
    office = re.compile(r"\bthe (then-)?" + ONE_PERSON_OFFICES + r"\b(?!'s Office| Office)", re.I)
    in_sources = False
    for i, line in enumerate(body.splitlines(), 1 + offset):
        if re.match(r"^#{1,3} ", line.strip()):
            in_sources = bool(re.search(r"PART C|Sources", line, re.I))
        if in_sources:
            continue
        for seg in sentences(line):
            m = office.search(seg)
            if m and re.search(words, seg, re.I):
                r.review(f"line {i}: conduct tied to \"{m.group(0)}\", an office one person holds - attribute it to the office or the institution")
                break


def check_sources(body, r):
    rows = sources_table(body, r)
    unver = []
    used = set(S_ONLY.findall(body))
    for sid in sorted(used - set(rows), key=int):
        r.err(f"source tag [S{sid}] used but S{sid} is not in the Sources table")
    for sid, cells in rows.items():
        kind = cells[0] if cells else ""
        link = cells[2] if len(cells) > 2 else ""
        loc = cells[3] if len(cells) > 3 else ""
        quote = cells[4] if len(cells) > 4 else ""
        ver = cells[5] if len(cells) > 5 else ""
        if kind not in ("quote", "data_point", "first_hand"):
            r.err(f"S{sid}: kind must be quote | data_point | first_hand (got {kind!r})")
        if kind != "first_hand" and not re.search(r"https?://|^BPF:", link):
            r.err(f"S{sid}: needs a link (or 'BPF: <document>' for framework documents)")
        if kind != "first_hand" and not loc:
            r.warn(f"S{sid}: say where in the source (page, section, table)")
        if kind == "quote" and len(quote.split()) < 3:
            r.err(f"S{sid}: kind is quote but no quote given (a quote needs at least three words; use data_point for a single word or figure)")
        if len(cells) != 6:
            r.err(f"S{sid}: source row must have six fields after its ID")
        if ver not in ("yes", "tool_text", "unverified", ""):
            r.err(f"S{sid}: verified must be yes | tool_text | unverified")
        if ver == "unverified" and kind == "quote":
            unver.append(f"S{sid}")
    for sid in sorted(set(rows) - used, key=int):
        r.warn(f"S{sid} listed but never cited")
    if unver:
        r.review(f"{len(unver)} quote(s) seen only in summary, not checked against the original: {', '.join(unver)}")


INSTITUTION_WORDS = r"(Authority|Department|Agency|Bureau|Office|Court|Board|Commission|Council|County|City|Center|Centre|Services?|Company|Inc|LLC|Corporation|Act|Code|Street|Avenue|Park|Hall|Police|Sheriff|University|School|District|Fund|Trust|Bank|Group|Association)"


TITLES = (r"(?:Officer|Sgt\.?|Sergeant|Lt\.?|Lieutenant|Det\.?|Detective|Deputy|Judge|Mayor|Dr\.|"
          r"Mr\.?|Ms\.?|Mrs\.?|Councilmember|Councilman|Councilwoman|Commissioner|Chief|Sheriff|"
          r"Captain|Capt\.)")
TITLE_NAME = re.compile(r"\b" + TITLES + r"\s+([A-Z][a-zA-Z'’-]+)")
# capitalized words that follow a title but are roles or places, not names
ROLE_WORDS = {
    "Executive", "Officer", "Officers", "Justice", "Judge", "Judges", "Medical", "Financial",
    "Operating", "Information", "Technology", "Technical", "Administrative", "Administrator",
    "Inspector", "Clerk", "Director", "Deputy", "Assistant", "Associate", "General", "Health",
    "Public", "Fire", "Police", "Building", "Code", "Elections", "Election", "Council",
    "Board", "Governor", "Minister", "Secretary", "Counsel", "Attorney", "Constable",
    "Marshal", "Warden", "Commissioner", "Commissioners", "Mayor", "Sheriff", "Chief",
    "Captain", "Sergeant", "Lieutenant", "Detective", "Magistrate", "Registrar", "Steward",
    "Examiner", "Engineer", "Planner", "Auditor", "Treasurer", "Compliance", "Privacy",
    "Risk", "Data", "Security", "Probation", "Parole", "Patrol", "Corrections", "Custody",
    "Intake", "Housing", "Welfare", "Social", "Child", "Children", "Family", "School",
    "Academic", "Learning", "Program", "Programs", "Operations", "Investment", "Economist",
    "Executives", "Medicine", "Nursing", "Science", "Scientific", "Product", "Content",
    "Trust", "People", "Human", "Legal", "Ethics", "Diversity", "Equity", "Fiscal",
    "Of", "The", "A", "An", "And", "Or", "In", "On", "For", "At", "To", "Who",
    "May", "Must", "Can", "Is", "Are", "Has", "Was", "With", "By", "From", "As", "If",
    "Pro", "Tem", "Emeritus", "Designate", "Elect", "Gate", "Desk", "Unit", "Office",
    "Department", "Division", "Court", "Courts", "County", "City", "State", "District",
    "Town", "Village", "Township", "Region", "Regional", "National", "Federal",
    "Name", "Names", "Role", "Roles", "Title", "Example", "Fictional",
}


def title_names(body, r, offset=0, witness=False):
    """WARN for a title or rank followed by a capitalized word that is not a role word."""
    skip = False
    in_code = False
    found = []
    for i, line in enumerate(body.splitlines(), 1 + offset):
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if re.match(r"^#{1,3} ", s):
            # sources may need a name to find a document
            skip = bool(re.search(r"PART C|Sources", s, re.I))
            continue
        if skip or in_code or re.match(r"^\|\s*S\d+\s*\|", s):
            continue
        if witness and re.match(r"^[-*]?\s*(Name or stable handle|\*\*Name or handle:\*\*|\*\*Name:\*\*)", s):
            continue        # an identified witness gives their own name here
        for m in TITLE_NAME.finditer(line):
            word = m.group(1)
            if word in ROLE_WORDS or re.fullmatch(INSTITUTION_WORDS + r"s?", word):
                continue
            found.append((i, m.group(0)))
    for i, text in found[:10]:
        r.warn(f"line {i}: possible personal name after a title: \"{text}\" — use the role, not the name")
    if len(found) > 10:
        r.warn(f"... {len(found) - 10} more possible names after a title")


def name_heuristic(body, r, offset=0):
    words = r"\b(arrested|convicted|charged|accused|fired|sued|indicted|misconduct|abuse|fraud)\b"
    in_sources = False
    for i, line in enumerate(body.splitlines(), 1 + offset):
        if re.match(r"^#{1,3} ", line.strip()):
            in_sources = bool(re.search(r"PART C|Sources", line, re.I))
        if in_sources:
            continue
        if re.search(words, line, re.I) and re.search(r"\b[A-Z][a-z]+ [A-Z][a-z]+\b", line):
            cand = re.findall(r"\b([A-Z][a-z]+ [A-Z][a-z]+)\b", line)
            cand = [c for c in cand if not re.match(r"(The|This|Part|Power|Core|United|Supreme|Consumer|Federal|District|County|City|State|New|North|South|East|West)\b", c)
                    and not re.search(INSTITUTION_WORDS + r"$", c)]
            if cand:
                r.review(f"line {i}: possible personal name near accusation words: {cand[:3]} — roles, not names")


def private_identifiers(body, r, offset=0):
    """Contact and identity numbers never belong in a copy meant to be shared (6.5)."""
    for i, line in enumerate(body.splitlines(), 1 + offset):
        if re.search(r"(?<![\d-])(?!000|666|9\d\d)\d{3}-(?!00)\d{2}-(?!0000)\d{4}(?![\d-])", line):
            r.err(f"line {i}: a number shaped like a Social Security number — remove it before sharing")
        if re.search(r"[\w.+-]+@[\w-]+\.[\w.-]*[A-Za-z]|(?<![\d-])(?:\(\d{3}\) ?|\d{3}[-. ])\d{3}[-. ]\d{4}(?![\d-])", line):
            r.review(f"line {i}: email address or telephone number — keep it only if it is an institution's published contact")


ROW_KEYS = {"authorization": "authorization", "maximum term": "maximum_term", "harm thresholds": "harm_thresholds",
            "stop paths": "stop_paths", "ending plan": "ending_plan", "remedy": "remedy", "data limits": "data_limits",
            "visibility": "visibility", "floors": "floors", "evasion": "evasion"}


def norm_finding(t):
    t = t.strip().lower().replace("_", " ").replace("*", "")
    if t.startswith("not conforming"): return "not_conforming"
    if "not demonstrated" in t: return "not_demonstrated"
    if t.startswith("not applicable"): return "not_applicable"
    if t.startswith("conforming"): return "conforming"
    return None


def check_b4_consistency(pid, sec, fd, r):
    for line in sec.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        key = ROW_KEYS.get(cells[0].lower().replace("*", "").strip())
        if not key:
            continue
        f = norm_finding(cells[-1])
        if f is None:
            if cells[-1]:
                r.err(f"{pid} B4 '{cells[0]}': finding '{cells[-1]}' is not conforming / not conforming / compliance not demonstrated / not applicable")
            else:
                r.warn(f"{pid} B4 '{cells[0]}': finding is empty")
        elif fd.get(key) and fd.get(key) != f:
            r.err(f"{pid}: front-matter finding {key}={fd.get(key)} contradicts B4 table ({f})")
        obs = cells[2] if len(cells) >= 4 else ""
        if obs == "":
            r.warn(f"{pid} B4 '{cells[0]}': Observed is empty (use value [S#], UNKNOWN, or NONE EXISTS)")


# Floor rows every B6 table must have, each starting its own row (form v1 onward).
# Form v1.2 adds Entrapment, Future generations and Communicative integrity;
# they are not required here, so records made with earlier forms still pass.
B6_ROWS = ("Ecological", "Economic", "Agency", "Force", "Confinement",
           "Emergency medical care", "Due process", "Expression",
           "Equal treatment", "Identification", "Search and seizure", "Movement")


def check_b6_rows(pid, sec, r):
    """WARN when a B6 Floor row is missing or merged into another row."""
    m = re.search(r"\*\*B6\.(.*?)(?=\*\*B7\.|\Z)", sec, re.S)
    if not m:
        return
    rows = [ln for ln in m.group(1).split("\n") if ln.lstrip().startswith("|")]
    if not rows:
        return
    firsts = [ln.strip().lstrip("|").split("|")[0].strip().lower() for ln in rows]
    missing = [lab for lab in B6_ROWS if not any(f.startswith(lab.lower()) for f in firsts)]
    if missing:
        r.warn(f"{pid}: B6 Floor rows missing or merged: {', '.join(missing)} "
               "(give each Floor its own row, even if the answer is not_applicable)")


FLOOR_LABELS = B6_ROWS + ("Cognitive integrity", "Entrapment", "Future generations", "Communicative integrity")
AUTH_FIELDS = (
    "Description and minor-power claim", "Scope and resource limits",
    "Harms and thresholds", "Slow accumulation and combined harms",
    "Stop paths and cessation tests", "Oversight formation and substitutes",
    "People's path and pattern review", "Drift review and correction windows",
    "Ending plan and feasibility", "Essential function readiness",
    "Severity, ecological and recurrence evidence", "Remedy and financial assurance",
    "Long obligations and retention", "Term and decision",
)


def table_rows(section, label, next_label):
    match = re.search(r"\*\*" + label + r"\..*?(?=\*\*" + next_label + r"\.|\Z)", section, re.S)
    return [[c.strip() for c in ln.strip()[1:-1].split("|")]
            for ln in (match.group(0) if match else "").splitlines()
            if ln.strip().startswith("|") and ln.strip().endswith("|")]


def row_label(label):
    return re.sub(r"\s*\(\d+(?:\.[A-E])?(?:\.\d+)?(?:[–-]\d+)?\)\s*$", "", label.replace("*", "").strip()).lower()


def is_unknown(cell):
    """True when a cell says only UNKNOWN or NONE EXISTS, even with a source tag beside it."""
    return re.sub(r"\[(?:S\d+|EX)\]", "", cell).strip(" .;,").upper() in ("UNKNOWN", "NONE EXISTS")


# Only the form's own wording counts: a clause that opens "the Floor is not met".
# A bare yes or no is not read, because the B6 questions do not all point the same way.
FLOOR_NOT_MET = re.compile(r"(?:^|[.;:,(]\s*|\s[-—–]\s*)(?:so |therefore )?(?:the |this )?floor is not met\b", re.I)


def check_required_tables(pid, sec, fd, r):
    b4 = [row for row in table_rows(sec, "B4", "B5") if row and row_label(row[0]) in ROW_KEYS]
    if sorted(row_label(row[0]) for row in b4) != sorted(ROW_KEYS):
        r.err(f"{pid}: power evaluation or current registration must include each of the ten B4 rows exactly once")
    for cells in b4:
        if len(cells) != 4 or not all(cells):
            r.err(f"{pid}: B4 {cells[0]} needs all four columns")
        elif not re.fullmatch(r"(?:conforming|not[ _]conforming|(?:compliance[ _])?not[ _]demonstrated|not[ _]applicable)(?:\s*[-—:;].*)?", cells[-1].replace("*","").strip(), re.I):
            r.err(f"{pid}: B4 {cells[0]} has an invalid finding")
    b6 = table_rows(sec, "B6", "B7")
    for label in FLOOR_LABELS:
        rows = [row for row in b6 if row and row_label(row[0]) == label.lower()]
        if len(rows) != 1:
            r.err(f"{pid}: evaluation or current registration must include exactly one B6 row for {label}")
            continue
        cells = rows[0]
        if len(cells) != 4 or not cells[1] or not cells[2]:
            r.err(f"{pid}: B6 {label} needs a question and answer in four columns")
            continue
        ans = cells[2].strip()
        if not re.match(r"^(?:yes|no|unknown|none exists|not[ _]applicable)(?=\W|$)", ans, re.I):
            r.err(f"{pid}: B6 {label} needs yes, no, UNKNOWN, NONE EXISTS or not_applicable")
        elif re.match(r"^(?:yes|no)(?=\W|$)", ans, re.I) and not (S_ONLY.search(cells[3]) or S_ONLY.search(ans) or "[EX]" in cells[3] or "[EX]" in ans):
            r.err(f"{pid}: B6 {label} yes/no needs a source reference")
        elif re.match(r"^not[ _]applicable$", ans, re.I):
            r.err(f"{pid}: B6 {label} not_applicable needs a reason")
        if re.match(r"^unknown(?=\W|$)", ans, re.I):
            if fd.get("floors") in ("conforming", "not_applicable"):
                r.err(f"{pid}: B6 {label} is UNKNOWN, so the Floors finding cannot be {fd.get('floors')}")
        elif FLOOR_NOT_MET.search(ans) and fd.get("floors") != "not_conforming":
            r.err(f"{pid}: B6 {label} says the Floor is not met, so the Floors finding must be not_conforming")


HARM_CATEGORIES = ("bodily", "psychological", "economic", "ecological", "informational",
                   "communicative", "agency", "generational", "non_participant")
ECO_TESTS = ("Affected system and condition", "Own contribution", "Combined contributions",
             "Reversible damage and repair", "Safe handling and disposal", "Animal welfare", "Animal testing", "Irreversible boundary", "Authorization and limits",
             "Warning and stop paths", "Changed conditions and exceptions")
ECO_FINDINGS = ("conforming", "not_conforming", "not_demonstrated", "not_applicable")


def schedule_rows(sec, label, next_label, header, pid, r):
    match = re.search(r"\*\*" + label + r"\..*?(?=\*\*" + next_label + r"\.|\Z)", sec, re.S)
    if not match:
        r.err(f"{pid}: required schedule {label} missing")
        return []
    rows = table_rows(sec, label, next_label)
    if not rows or rows[0] != header:
        r.err(f"{pid}: schedule {label} needs its exact column headings")
        return []
    if len(rows) < 3 or len(rows[1]) != len(header) or not all(re.fullmatch(r":?-+:?", c) for c in rows[1]):
        r.err(f"{pid}: schedule {label} needs a separator and at least one evidence row")
        return []
    valid = []
    for row in rows[2:]:
        if len(row) != len(header) or not all(row):
            r.err(f"{pid}: schedule {label} row needs all {len(header)} cells; use UNKNOWN")
        else:
            valid.append(row)
    return valid


def supplied_source(cells):
    return any(S_ONLY.search(c) or "[EX]" in c for c in cells)


def check_safeguard_schedules(pid, sec, fd, r, minor_claim=False):
    # These are structure and consistency checks for forms from v1.0.2.
    # An UNKNOWN row is a valid draft, not evidence of compliance.
    hs = schedule_rows(sec, "B4a", "B5", ["Category", "Pathway, people and evidence",
        "Severity, scale, duration, reversal, uncertainty", "Other powers, combined effect and time window",
        "Classification", "Independent evidence/decision and source"], pid, r)
    cats = {row[0] for row in hs}
    if set(HARM_CATEGORIES) - cats:
        r.err(f"{pid}: B4a must cover every harm category, even if unknown")
    for row in hs:
        if row[0] not in HARM_CATEGORIES:
            r.err(f"{pid}: B4a unknown harm category {row[0]}")
        if row[4] not in ("serious", "low", "other", "unknown", "not_applicable"):
            r.err(f"{pid}: B4a invalid harm classification {row[4]}")
        elif row[4] != "unknown" and not supplied_source(row[1:]):
            r.err(f"{pid}: B4a assessed classification needs evidence/source, not just a label")
        if row[4] == "low" and any(is_unknown(c) for c in row[1:4]+row[5:]):
            r.err(f"{pid}: B4a low harm cannot rest on an unknown pathway, severity or combined effects")
        if row[4] == "not_applicable" and row[1].upper() in ("UNKNOWN", "NONE EXISTS", "NOT_APPLICABLE"):
            r.err(f"{pid}: B4a not_applicable needs a reason")
    if minor_claim and (not hs or any(row[4] not in ("low", "not_applicable") for row in hs)):
        r.err(f"{pid}: minor-power claim requires demonstrated low harm in every applicable B4a category")

    es = schedule_rows(sec, "B6a", "B7", ["Pathway ID", "Evidence test",
        "Observed evidence or UNKNOWN / NONE EXISTS", "Finding", "Sources"], pid, r)
    groups = {}
    for row in es:
        group, test, obs, finding, source = row
        if not re.fullmatch(r"E[1-9][0-9]*", group):
            r.err(f"{pid}: invalid B6a pathway ID {group}")
        groups.setdefault(group, []).append(test)
        if finding not in ECO_FINDINGS:
            r.err(f"{pid}: B6a invalid finding {finding}")
        if finding != "not_demonstrated" and not supplied_source([obs,source]):
            r.err(f"{pid}: B6a {test} {finding} needs a source")
        if finding == "not_applicable" and obs.upper() in ("UNKNOWN", "NONE EXISTS", "NOT_APPLICABLE","NOT APPLICABLE"):
            r.err(f"{pid}: B6a not_applicable needs a reason")
        if is_unknown(obs) and "UNKNOWN" in obs.upper() and finding != "not_demonstrated":
            r.err(f"{pid}: B6a unknown evidence cannot support {finding}")
        if obs.upper() == "NONE EXISTS" and finding == "conforming":
            r.err(f"{pid}: B6a absent evidence or duty cannot be conforming without explanation")
    for group, labels in groups.items():
        if sorted(labels) != sorted(ECO_TESTS):
            r.err(f"{pid}: B6a {group} must include each of the eleven ecological tests exactly once")
    if es:
        fs = {row[3] for row in es}
        summary = ("no" if "not_conforming" in fs else
                   "unknown" if "not_demonstrated" in fs else
                   "not_applicable" if fs == {"not_applicable"} else "yes")
        eco = [row for row in table_rows(sec, "B6", "B7")
               if len(row)==4 and row_label(row[0])=="ecological"]
        if len(eco)==1 and not re.match(r"^"+summary+r"(?=\W|$)", eco[0][2], re.I):
            r.err(f"{pid}: B6 ecological summary must be {summary} from B6a individual findings")
        if summary == "no" and fd.get("floors") != "not_conforming":
            r.err(f"{pid}: known ecological nonconformance cannot be hidden by unknowns; Floors must be not_conforming")
        if summary == "unknown" and fd.get("floors") in ("conforming","not_applicable"):
            r.err(f"{pid}: unresolved ecological evidence cannot support a conforming or not_applicable Floors finding")

    rs = schedule_rows(sec, "B9a", "B10", ["Event / pattern", "Evidence status",
        "Power(s), related cause or exposure", "Correction, deadline and source",
        "Verified result, recurrence and source", "Sources"], pid, r)
    for row in rs:
        if row[1] not in ("confirmed", "reported", "disputed", "unknown"):
            r.err(f"{pid}: B9a invalid evidence status")
        if row[1] != "unknown" and not supplied_source(row):
            r.err(f"{pid}: B9a reported/confirmed/disputed event needs a source")
    for field in ("Pattern finding and required structural consequence",
                  "Actual response, cessation, correction and renewal evidence"):
        match = re.findall(r"^- "+re.escape(field)+r":[ \t]*([^\n]+)$",sec,re.M)
        if len(match)!=1 or not match[0].strip():
            r.err(f"{pid}: B9a requires {field} (UNKNOWN allowed)")


def check_authorization_sections(body, powers, r, structured):
    part = re.search(r"^## PART E\b[^\n]*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    if not part or not part.group(1).strip():
        r.err("authorization record requires nonempty PART E")
        return
    if not structured:
        return  # older public editions had no field labels
    sections = re.split(r"^### Authorization (P[1-9]\d*)\s*$", part.group(1), flags=re.M)
    ids = sections[1::2]
    if set(ids) != {p.get("power_id") for p in powers} or len(ids) != len(set(ids)):
        r.err("PART E requires exactly one Authorization P# section for every listed power")
    for pid, section in zip(ids, sections[2::2]):
        for label in AUTH_FIELDS:
            answers = re.findall(r"^- " + re.escape(label) + r":[ \t]*([^\n]+)$", section, re.M)
            if len(answers) != 1 or not answers[0].strip():
                r.err(f"{pid}: PART E needs one nonempty {label} field (UNKNOWN allowed for a draft)")


def record_kind(fm):
    form = fm.get("form")
    return form.get("name") if isinstance(form, dict) else None


def check_registration(fm, body, vocab, r):
    kind = record_kind(fm)
    card = kind == "registration_card"
    evaluation = kind == "power_evaluation"
    split = card or evaluation
    check_versions(fm, r, kind if split else "registration")
    if split:
        form = fm.get("form")
        cr = fm.get("core_requirements")
        if not current_form(fm):
            if not isinstance(form, dict) or form.get("version") not in ("v1.15", "v1.16"):
                r.err("split record form version must be public v1 dated 2026-12-23, public v1.0.1 dated 2026-12-26, or development v1.15 or v1.16")
            if version_identity(cr) != ("v1.2.3", "2026-12-20"):
                r.err("split development record uses Core Requirements v1.2.3 dated 2026-12-20")
        if fm.get("record_type") != "observed":
            r.err("split records are observed only; use the combined authorization form for Part E")
        if not isinstance(fm.get("checks"), dict):
            r.err("split record requires its own checks mapping")
        if not STATUS_LINE_RE.search(body):
            r.err("split record requires its own Status line")
        if type(fm.get("record_version")) is not int or fm["record_version"] < 1:
            r.err("split record_version must be a positive integer")
        if fm.get("record_version") == 1 and fm.get("supersedes") != "NONE":
            r.err("split version 1 must have supersedes: NONE")
        if not re.search(r"^## PART D\b", body, re.M):
            r.err("split record requires PART D — Honesty assertions")
        if card and (re.search(r"^## (?:Power P\d+|PART [BE])\b", body, re.M) or any(k in fm for k in ("card_ref", "findings", "authority_basis", "minor_power_claimed"))):
            r.err("registration card must not contain evaluation or authorization sections")
        if card and not re.search(r"^## PART A\b", body, re.M):
            r.err("registration card requires PART A — The institution")
        if card:
            for lab in range(1, 7):
                if not re.search(rf"^A{lab}\.", body, re.M):
                    r.err(f"registration card section A{lab} missing")
        if evaluation and re.search(r"^## PART A\b", body, re.M):
            r.err("power evaluation must not duplicate PART A")
    for k in ("record_type", "record_id", "record_version", "supersedes", "prepared_by",
              "prepared_date", "sources_checked_date", "institution", "adoption_status", "powers"):
        if k not in fm:
            r.err(f"missing field '{k}'")
    rt = fm.get("record_type")
    if current_form(fm) and not split:
        if type(fm.get("record_version")) is not int or fm["record_version"] < 1:
            r.err("current registration record_version must be a positive integer")
        if not isinstance(fm.get("checks"), dict):
            r.err("current registration requires checks mapping")
        if not STATUS_LINE_RE.search(body):
            r.err("current registration requires Status line")
        if not re.search(r"^## PART D\b", body, re.M):
            r.err("current registration requires PART D")
        if not re.search(r"^## PART A\b", body, re.M):
            r.err("current registration requires PART A")
    in_vocab(rt, "record_type", vocab, r)
    in_vocab(fm.get("prepared_by"), "prepared_by", vocab, r)
    in_vocab(fm.get("adoption_status"), "adoption_status", vocab, r)
    rid = str(fm.get("record_id", ""))
    is_example = fm.get("example") is True or rt == "example"
    if is_example:
        if not re.match(r"^SCBP-REG-EXAMPLE-[A-Z0-9-]+$", rid):
            r.err(f"an example record_id must look like SCBP-REG-EXAMPLE-DOMAIN (got {rid!r})")
        if "WORKED EXAMPLE" not in body:
            r.err("an example must carry the WORKED EXAMPLE banner")
    elif "[EX]" in body:
        r.err("[EX] illustrative tags are allowed only in example records (example: true)")
    if not is_example and not re.match(r"^SCBP-REG-(NNNN|\d{4})-[A-Z0-9-]+$", rid):
        r.err(f"record_id must look like SCBP-REG-NNNN-SUFFIX (got {rid!r})")
    base = os.path.splitext(os.path.basename(r.path))[0]
    ver = fm.get("record_version")
    expected = rid if (not isinstance(ver, int) or ver <= 1) else f"{rid}-v{ver}"
    if base != expected and not base.startswith("TEST"):
        r.warn(f"file name '{base}' differs from expected '{expected}'")
    check_date(fm.get("prepared_date"), "prepared_date", r, allow=())
    check_date(fm.get("sources_checked_date"), "sources_checked_date", r, allow=("UNKNOWN",) if card and form_at_least(fm, (1, 16)) else ())
    inst = fm.get("institution") or {}
    for k in ("name", "legal_entity", "type", "country", "official_url"):
        if not inst.get(k):
            r.err(f"institution.{k} is empty (use UNKNOWN if not found)")
    if inst.get("type"):
        in_vocab(inst.get("type"), "institution_type", vocab, r, "institution.type")
    if card and form_at_least(fm, (1, 16)):
        c = fm.get("classification")
        if not isinstance(c, dict) or set(c) != {"sector", "function", "call_number", "former_call_numbers"}:
            r.err("classified card requires classification with sector, function, call_number and former_call_numbers")
        else:
            sector, function = c.get("sector"), c.get("function")
            if sector not in vocab.get("card_sector", {}):
                r.err("unknown card sector code")
            if function not in vocab.get("card_function", {}):
                r.err("unknown card function code")
            if vocab.get("sector_from_institution_type", {}).get(inst.get("type")) != sector:
                r.err("card sector must match institution.type")
            serial = re.match(r"^SCBP-REG-(NNNN|[0-9]{4})-", rid)
            # Fictional worked examples never acquire a live registry number.
            expected_serial = "NNNN" if is_example and rid.startswith("SCBP-REG-EXAMPLE-") else serial.group(1) if serial else None
            if not expected_serial or c.get("call_number") != f"{sector}-{function}-BPF-{expected_serial}":
                r.err("call_number must match sector, function and card serial")
            former = c.get("former_call_numbers")
            if former != "NONE" and (not isinstance(former, list) or any(not isinstance(x, str) or not re.fullmatch(r"[A-Z]{3}-[A-Z]{3}-BPF-(?:NNNN|[0-9]{4})", x) or x == c.get("call_number") for x in former)):
                r.err("former_call_numbers must contain earlier call numbers or NONE")
    if fm.get("prepared_by") == "ai_assisted" and fm.get("ai_tool") in (None, "NONE"):
        r.warn("prepared_by is ai_assisted but ai_tool is NONE")
    powers = fm.get("powers") or []
    if split and (not isinstance(powers, list) or any(not isinstance(p, dict) for p in powers)):
        r.err("split powers must be a list of mappings")
        powers = []
    if evaluation:
        if len(powers) != 1:
            r.err("power evaluation must contain exactly one power")
        headings = re.findall(r"^## Power (P\d+)\b", body, re.M)
        if len(powers) == 1 and headings != [powers[0].get("power_id")]:
            r.err("power evaluation must have exactly one matching Power heading")
        ref = fm.get("card_ref")
        if not isinstance(ref, dict) or set(ref) != {"record_id", "record_version"} or type(ref.get("record_version")) is not int or ref["record_version"] < 1 or not re.fullmatch(r"SCBP-REG-(?:NNNN|[0-9]{4}|EXAMPLE)-[A-Z0-9-]+", str(ref.get("record_id"))):
            r.err("power evaluation requires card_ref with exact card record_id and positive record_version")
        elif len(powers) == 1 and not re.fullmatch(re.escape(ref["record_id"]) + "-" + re.escape(str(powers[0].get("power_id"))) + r"-E[1-9]\d*", rid):
            r.err("evaluation record_id must match card_ref and power ID, followed by -E1 or another positive evaluation number")
    if not powers:
        if card and form_at_least(fm, (1, 16)):
            if fm.get("powers") != [] or not re.search(r"^A6\..*\bUNKNOWN\b", body, re.M):
                r.err("a card with no established powers must use powers: [] and A6 UNKNOWN")
        else:
            r.err("at least one power must be listed")
    ids = []
    for p in powers:
        pid = p.get("power_id")
        ids.append(pid)
        if not re.match(r"^P\d+$", str(pid)):
            r.err(f"power_id {pid!r} must be P1, P2, ...")
        in_vocab(p.get("category"), "power_category", vocab, r, f"{pid}.category")
        if split and not str(p.get("short_name") or "").strip():
            r.err(f"{pid}: short_name is required")
        if card:
            if set(p) != {"power_id", "short_name", "category"}:
                r.err(f"{pid}: card contains fields other than identity (no findings on a card)")
            if not re.search(rf"\b{re.escape(str(pid))}\b", body):
                r.err(f"{pid}: card does not describe listed power")
            continue
        in_vocab(p.get("authority_basis"), "authority_basis", vocab, r, f"{pid}.authority_basis")
        if p.get("uses_force_or_confinement") not in ("yes", "no", "UNKNOWN", True, False):
            r.err(f"{pid}.uses_force_or_confinement must be yes | no | UNKNOWN")
        mp = p.get("minor_power_claimed")
        if mp in ("yes", True) and rt != "authorization":
            r.err(f"{pid}: minor_power_claimed may be yes only in an authorization record")
        if mp in ("yes", True) and p.get("uses_force_or_confinement") in ("yes", True):
            r.err(f"{pid}: a power that uses force or confinement cannot be minor (Core 3.A.4)")
        fd = p.get("findings") or {}
        for row in vocab["requirement_rows"]:
            if row not in fd:
                r.err(f"{pid}.findings.{row} missing")
            else:
                in_vocab(fd[row], "finding", vocab, r, f"{pid}.findings.{row}")
        if not re.search(rf"^## Power {pid}\b", body, re.M):
            r.err(f"no body section '## Power {pid} — ...' for listed power {pid}")
        else:
            sec = re.split(rf"^## Power {pid}\b", body, flags=re.M)[1]
            sec = re.split(r"^## (Power P\d+|PART [C-E])\b", sec, flags=re.M)[0]
            for lab in ("B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10"):
                if not re.search(rf"\*\*{lab}\.", sec):
                    (r.err if evaluation or current_form(fm) else r.warn)(f"{pid}: section {lab} missing")
            if not re.search(r"Can anything stop this power as a whole\?", sec):
                (r.err if evaluation or current_form(fm) else r.warn)(f"{pid}: B5 statement 'Can anything stop this power as a whole?' missing")
            check_b4_consistency(pid, sec, fd, r)
            check_b6_rows(pid, sec, r)
            if evaluation or current_form(fm):
                check_required_tables(pid, sec, fd, r)
            if version_identity(fm.get("form")) in SCHEDULED_FORMS:
                check_safeguard_schedules(pid, sec, fd, r, mp in ("yes", True))
    if len(ids) != len(set(ids)):
        r.err("duplicate power_id")
    try:
        ver = int(fm.get("record_version", 1))
    except (TypeError, ValueError):
        ver = 1
        r.err("record_version must be a whole number")
    url = fm.get("record_url", "NONE")
    if url not in ("NONE", None) and not (isinstance(url, str) and re.match(r"^https?://\S+$", url)):
        r.err(f"record_url must be NONE or a web address starting with http:// or https:// (got {url!r})")
    if ver > 1:
        sup = fm.get("supersedes")
        if not (isinstance(sup, dict) and sup.get("record_id") and sup.get("record_version")):
            r.err("a version above 1 must state supersedes: {record_id, record_version}")
        else:
            # internal consistency of the version chain only; the earlier file is not looked up
            if str(sup.get("record_id")) != rid:
                r.err(f"supersedes.record_id {sup.get('record_id')!r} must match this record's record_id {rid!r}")
            if sup.get("record_version") != ver - 1:
                r.err(f"supersedes.record_version must be {ver - 1}, the version just before {ver} (got {sup.get('record_version')!r})")
        heads = re.findall(r"^## What changed from version (\d+)", body, re.M)
        if not heads:
            r.err(f"a version above 1 must include '## What changed from version {ver - 1}', quoting every changed or removed passage")
        elif str(ver - 1) not in heads:
            r.err(f"the change-history heading must read '## What changed from version {ver - 1}' (found version {', '.join(heads)})")
    if rt == "observed" and re.search(r"^## PART E\b", body, re.M):
        r.err("observed record must not contain PART E (commitments only the institution can make)")
    if rt == "authorization":
        if not re.search(r"^## PART E\b", body, re.M):
            r.err("authorization record requires PART E")
        if current_form(fm):
            if fm.get("adoption_status") != "adopted":
                r.err("current authorization record requires adoption_status: adopted; non-adopters use an observed record")
            structured = version_identity(fm.get("form")) in SCHEDULED_FORMS
            check_authorization_sections(body, powers, r, structured)
            if structured:
                status = fm.get("authorization_status")
                if status not in ("draft", "documented"):
                    r.err("this form requires authorization_status: draft or documented")
                elif status == "documented":
                    if fm.get("prepared_by") != "authority":
                        r.err("documented authorization requires prepared_by: authority")
                    part = body.split("## PART E", 1)[-1]
                    for label in AUTH_FIELDS:
                        if re.search(r"^- " + re.escape(label) + r":[ \t]*(?:UNKNOWN|DRAFT)(?=\W|$)", part, re.M | re.I):
                            r.err(f"documented authorization cannot leave {label} UNKNOWN or DRAFT")
                    r.review("documented authorization metadata is not proof of legitimate adoption, decision, or operation; verify independently")
    if version_identity(fm.get("form")) in SCHEDULED_FORMS and rt != "authorization" and fm.get("authorization_status", "NONE") != "NONE":
        r.err("only authorization records carry authorization_status draft or documented")
    if not re.search(r"^## PART C\b", body, re.M):
        r.err("PART C — Sources is missing")
    check_checks(fm, body, vocab, r)


def form_at_least(fm, want):
    """True if the record's form version is at least `want`, e.g. (1, 7)."""
    f = fm.get("form")
    # Public v1 is the continuation of the final development schema. Never
    # interpret its fresh label as the old v1 or weaken a version-gated check.
    if current_form(fm):
        name = record_kind(fm)
        if name in ("registration_card", "power_evaluation"):
            return (1, 16) >= want
        if name == "registration":
            return (1, 14) >= want
    v = str(f.get("version", "")) if isinstance(f, dict) else ""
    try:
        parts = tuple(int(x) for x in v.lstrip("v").split("."))
    except ValueError:
        return False
    return parts + (0,) * (len(want) - len(parts)) >= want


QUOTED_RE = re.compile(r"\"[^\"]*\"|“[^”]*”")
RISKY_CLAIM_RE = re.compile(
    r"\$\s?\d|\b\d[\d,.]*\s?(million|billion)\b|\b(settle(d|ment|ments)?|penalt(y|ies)|convict(ed|ion|ions)?|"
    r"indict(ed|ment)?|fined|court judgments?|judgments? (against|for|entered)|consent (order|decree)|lawsuits?|sued|alleg(ed|es|ation|ations)|"
    r"guilty|plea|misconduct|fraud)\b", re.I)
LOADED_RE = re.compile(
    r"\b(conceal(ed|ment|ing)?|cover-?ups?|corrupt(ion|ed)?|compromised|captured|shield(ing|ed)|notorious|"
    r"egregious|predatory|scandal(ous)?|cronyism|rigged|least transparent|is itself a finding)\b", re.I)
STATUS_WORD_RE = re.compile(r"\b(documented|established|adjudicated)\b", re.I)
NEGATION_RE = re.compile(r"\b(not|no|none|nothing|never|without|neither|nor)\b[^.;:]{0,40}$", re.I)


def _claim_segments(body, offset):
    """Yield (line number, segment) for the record's own claims: no Sources or
    Honesty sections, no code, no quoted banner lines, no Required/Question columns."""
    in_code, skip, skip_cols = False, False, set()
    for i, line in enumerate(body.splitlines(), 1 + offset):
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if re.match(r"^#{1,3} ", s):
            skip = bool(re.search(r"PART C|Sources|PART D|Honesty|PART E|What changed", s, re.I))
            continue
        if in_code or skip or not s or s.startswith(">"):
            continue
        if s.startswith("|") and (("Required" in s and "Observed" in s) or ("Question" in s and "Answer" in s)):
            skip_cols = {k for k, c in enumerate(s.strip("|").split("|"))
                         if c.strip().startswith(("Required", "Question", "Floor", "Requirement"))}
            continue
        if not s.startswith("|"):
            skip_cols = set()
        if re.match(r"^\|[\s|:-]+\|$", s):
            continue
        if s.startswith("|"):
            cells = [c for k, c in enumerate(s.strip("|").split("|")) if k not in skip_cols]
            yield i, " | ".join(cells)
        else:
            for seg in sentences(s.replace(" v. ", " v.@@")):
                yield i, seg.replace(" v.@@", " v. ")


def check_claim_wording(body, r, strict, offset=0):
    """Quotes behind risky claims; status words with no source; loaded words."""
    rows = sources_table(body)
    say = r.err if strict else r.warn
    for i, seg in _claim_segments(body, offset):
        own = QUOTED_RE.sub(" ", seg)           # the record's own words, quotations removed
        tags = S_ONLY.findall(seg)
        m = RISKY_CLAIM_RE.search(own) or CASE_RE.search(own)
        if m and tags:
            quoted = [t for t in tags if t in rows and rows[t][0] == "quote"
                      and len(rows[t]) > 4 and len(rows[t][4].split()) >= 3]
            if not quoted:
                say(f"line {i}: a claim about money, a court case or wrongdoing (\"{m.group(0)}\") cites "
                    f"{', '.join('S' + t for t in tags)}, none of which is a quote: add the source's exact words in Part C")
        m = next((x for x in STATUS_WORD_RE.finditer(own) if not NEGATION_RE.search(own[:x.start()])), None)
        if m and not SRC_TAG.search(seg):
            r.warn(f"line {i}: \"{m.group(0)}\" with no source tag in the same sentence: cite what documents it, or reword")
        m = LOADED_RE.search(own)
        if m:
            r.warn(f"line {i}: loaded word \"{m.group(0)}\" outside a quotation: describe what the source says instead")


# The Status line in At a glance, for each checks.status (form v1.6). The first wording is
# current; later ones are accepted from records made with earlier forms (form v1.9 changed
# ai_reviewed from two reviews to one).
STATUS_WORDING = {
    "draft": ("Draft, not for publication. Its sources have not yet been checked",),
    "ai_reviewed": ("Draft, not for publication. An independent AI assistant reviewed it",
                    "Draft, not for publication. Two independent AI assistants reviewed it"),
    "source_checked": ("A person checked every specific fact against its cited source",),
}
STATUS_LINE_RE = re.compile(r"^\s*[-*]\s*\*\*Status:\*\*\s*(.*)$", re.M)
RISKY_BANNER_RE = re.compile(r"fabricated facts|not been checked by any human|not checked by any human", re.I)


def _as_date(val):
    if isinstance(val, (datetime.date, datetime.datetime)):
        return val.isoformat()[:10]
    if isinstance(val, str) and DATE_RE.fullmatch(val):
        try:
            return datetime.date.fromisoformat(val).isoformat()
        except ValueError:
            pass
    return None


def _count(val):
    return val if isinstance(val, int) and not isinstance(val, bool) and val >= 0 else None


def check_checks(fm, body, vocab, r):
    """What was checked before publishing: the 'checks' field and the Status line."""
    if RISKY_BANNER_RE.search(body):
        r.warn("a banner says the record may contain fabricated facts or was not checked: "
               "check the facts and use a Status line that says what was checked (form v1.6, Checks before publishing)")
    ch = fm.get("checks")
    if ch is None:
        if fm.get("prepared_by") == "ai_assisted":
            r.warn("no 'checks' field: an AI-assisted record is a draft until it is checked (form v1.6, Checks before publishing)")
        return
    if not isinstance(ch, dict):
        r.err("'checks' must be {status, ai_reviews, person_check}")
        return
    st = ch.get("status")
    in_vocab(st, "check_status", vocab, r, "checks.status")
    dates = set()
    reviews = ch.get("ai_reviews", "NONE")
    if reviews in ("NONE", None):
        reviews = []
    elif not isinstance(reviews, list):
        r.err("checks.ai_reviews must be NONE or a list of {tool, date, findings, open}")
        reviews = []
    tools, open_total, separate = set(), 0, 0
    drafter = str(fm.get("ai_tool") or "").strip().casefold()
    for n, rv in enumerate(reviews, 1):
        if not isinstance(rv, dict):
            r.err(f"checks.ai_reviews entry {n} must be {{kind, tool, date, findings, open}}")
            continue
        kind = rv.get("kind", "separate")
        if kind not in ("self", "agent", "separate"):
            r.err(f"checks.ai_reviews entry {n}: kind must be self | agent | separate (got {kind!r})")
        tool = str(rv.get("tool") or "").strip()
        if not tool or tool.upper() in ("NONE", "UNKNOWN"):
            r.err(f"checks.ai_reviews entry {n}: name the reviewing assistant in 'tool'")
        elif kind == "separate":
            if drafter and drafter == tool.casefold():
                r.warn(f"checks.ai_reviews entry {n}: a separate review by the same assistant that drafted the record ({tool}) does not count; use a different one")
            else:
                tools.add(tool.casefold())
                separate += 1
        d = _as_date(rv.get("date"))
        if not d:
            r.err(f"checks.ai_reviews entry {n}: date must be YYYY-MM-DD")
        else:
            dates.add(d)
        found, still_open = _count(rv.get("findings")), _count(rv.get("open"))
        if found is None or still_open is None:
            r.err(f"checks.ai_reviews entry {n}: findings and open must be whole numbers (0 or more)")
            continue
        if still_open > found:
            r.err(f"checks.ai_reviews entry {n}: open ({still_open}) cannot be more than findings ({found})")
        open_total += still_open
    pc = ch.get("person_check", "NONE")
    pc_date = None
    if pc not in ("NONE", None):
        pc_date = _as_date(pc.get("date")) if isinstance(pc, dict) else None
        if not pc_date:
            r.err("checks.person_check must be NONE or {date: YYYY-MM-DD}")
        else:
            dates.add(pc_date)
    if st == "ai_reviewed":
        if separate < 1:
            r.err("checks.status ai_reviewed needs at least one separate AI review by an assistant "
                  "other than the drafting assistant (self and agent reviews do not count)")
        if open_total:
            r.err(f"checks.status ai_reviewed needs every review finding resolved ({open_total} still open)")
    if st == "source_checked":
        if not pc_date:
            r.err("checks.status source_checked needs person_check: {date: YYYY-MM-DD}")
        if not sources_table(body):
            r.err("source_checked needs a nonempty Sources table")
        unver = [f"S{sid}" for sid, cells in sources_table(body).items()
                 if len(cells) != 6 or cells[5] not in ("yes", "tool_text")]
        if unver:
            r.err(f"checks.status source_checked, but sources are still unverified: {', '.join(sorted(unver, key=lambda x: int(x[1:])))}")
        if open_total:
            r.err(f"checks.status source_checked, but {open_total} AI review finding(s) are still open")
    elif pc_date:
        r.warn(f"checks.person_check is given but checks.status is {st}; use source_checked")
    ror = ch.get("right_of_reply", "NONE")
    if ror not in ("NONE", None):
        if not (isinstance(ror, dict) and _as_date(ror.get("sent"))
                and _as_date(ror.get("deadline")) and ror.get("response") in ("none", "received")):
            r.err("checks.right_of_reply must be NONE or {sent: YYYY-MM-DD, deadline: YYYY-MM-DD, response: none | received}")
        elif _as_date(ror["deadline"]) < _as_date(ror["sent"]):
            r.err("checks.right_of_reply deadline predates sending")
        elif (datetime.date.fromisoformat(_as_date(ror["deadline"])) - datetime.date.fromisoformat(_as_date(ror["sent"]))).days > 30:
            r.warn("checks.right_of_reply: the reply window is longer than the recommended 30 days")
    elif st == "source_checked" and (fm.get("institution") or {}).get("type") in ("private_company", "nonprofit", "other"):
        r.warn("recommended: send this organization the record and the Authority Response Form before publishing, "
               "and record it in checks.right_of_reply (Right of Reply Guide)")
    m = STATUS_LINE_RE.search(body)
    if not m:
        r.warn("At a glance has no '**Status:**' line saying what was checked")
        return
    line = m.group(1).strip()
    want = STATUS_WORDING.get(st)
    if want and not line.startswith(want):
        r.err(f"the Status line does not match checks.status {st}: it must begin \"{want[0]}\"")
    if current_form(fm) and st == "draft" and line != "Draft, not for publication. Its sources have not yet been checked against what it says.":
        r.err("public draft Status line must use the complete fixed wording without additional certification claims")
    for d in ISO_DATE.findall(line):
        if d not in dates:
            r.warn(f"the Status line gives the date {d}, which is not a date in 'checks'")


def check_response(fm, body, vocab, r):
    check_versions(fm, r, "authority-response")
    for k in ("response_id", "response_to", "response_type", "institution_name", "responder_role", "filed_date"):
        if k not in fm:
            r.err(f"missing field '{k}'")
    in_vocab(fm.get("response_type"), "response_type", vocab, r)
    rt = fm.get("response_to") or {}
    resp_id = str(fm.get("response_id", ""))
    if not (isinstance(rt, dict) and rt.get("record_id") and rt.get("record_version")):
        r.err("response_to must be {record_id, record_version}")
    else:
        target = str(rt.get("record_id"))
        m = re.match(r"^SCBP-REG-((?:NNNN|\d{4})-)?([A-Z0-9-]+)$", target)
        if not m:
            r.err(f"response_to.record_id must be a registration record_id such as SCBP-REG-NNNN-SUFFIX (got {target!r})")
        else:
            suffixes = {m.group(2), (m.group(1) or "") + m.group(2)}
            if not any(re.match(rf"^SCBP-RSP-{re.escape(x)}-\d{{4}}-\d{{2}}-\d{{2}}(-[A-Z])?$", resp_id) for x in suffixes):
                r.err(f"response_id {resp_id!r} must carry the suffix of the record it answers ({target!r}): SCBP-RSP-{m.group(2)}-YYYY-MM-DD")
        v = rt.get("record_version")
        if not (isinstance(v, int) and not isinstance(v, bool) and v >= 1):
            r.err(f"response_to.record_version must be a whole number, 1 or higher (got {v!r})")
    if not re.match(r"^SCBP-RSP-[A-Z0-9-]+-\d{4}-\d{2}-\d{2}(-[A-Z])?$", resp_id):
        r.err("response_id must look like SCBP-RSP-SUFFIX-YYYY-MM-DD")
    check_date(fm.get("filed_date"), "filed_date", r, allow=())
    if "does not replace" not in body:
        r.err("a response must carry the banner saying it does not replace the record")
    if fm.get("response_type") in ("correction", "disagreement") and not re.search(r"^\|\s*1\s*\|", body, re.M):
        r.warn("a correction or disagreement should quote the record point by point (section 2 table)")
    if fm.get("response_type") in ("change_notice", "adoption_notice") and not re.search(r"^## 3\.", body, re.M):
        r.warn("a change or adoption notice should describe the changes, with dates and sources (section 3)")


def is_statement(fm):
    """A witness statement (Witness Statement form): the witness's own account, with no report type."""
    form = fm.get("form")
    return isinstance(form, dict) and form.get("name") == "witness-statement"


def check_witness(fm, body, vocab, r):
    statement = is_statement(fm)
    check_versions(fm, r, ("witness-report", "witness-statement"))
    needed = ("report_id", "institution_name", "incident_date", "filed_date", "location",
              "identity_disclosure", "status")
    if not statement:
        needed += ("report_type", "record_id", "power_id")
    for k in needed:
        if k not in fm:
            r.err(f"missing field '{k}'")
    if statement:
        # how a statement is read (incident, stop signal, challenge...) belongs to whoever receives or assesses it
        if fm.get("report_type") not in (None, "NONE"):
            r.warn("a witness statement carries no report_type: how it is read belongs to whoever receives or assesses it")
        if fm.get("stop_signal_basis") not in (None, "NONE"):
            r.warn("a witness statement carries no stop_signal_basis: a receiver decides whether it is a stop signal")
    else:
        in_vocab(fm.get("report_type"), "report_type", vocab, r)
    in_vocab(fm.get("identity_disclosure"), "identity_disclosure", vocab, r)
    rec = str(fm.get("record_id", "NONE"))
    pw = str(fm.get("power_id", "UNKNOWN"))
    if rec != "NONE" and not re.match(r"^SCBP-REG-(NNNN|\d{4}|EXAMPLE)-[A-Z0-9-]+$", rec):
        r.err(f"record_id must be NONE or a registration ID such as SCBP-REG-NNNN-SUFFIX (got {rec!r})")
    if pw.upper() != "UNKNOWN" and not re.match(r"^P\d+$", pw):
        r.err(f"power_id must be UNKNOWN or P1, P2, ... (got {pw!r})")
    if rec == "NONE" and pw.upper() != "UNKNOWN":
        r.err("power_id names a power but record_id is NONE: give the record, or set power_id to UNKNOWN")
    in_vocab(fm.get("status"), "report_status", vocab, r, "status")
    if not re.match(r"^SCBP-WR-[A-Z0-9-]+-\d{4}-\d{2}-\d{2}(-[A-Z])?$", str(fm.get("report_id", ""))):
        r.err("report_id must look like SCBP-WR-SUFFIX-YYYY-MM-DD")
    check_date(fm.get("incident_date"), "incident_date", r, allow=("UNKNOWN",))
    check_date(fm.get("incident_end_date", "NONE"), "incident_end_date", r)
    check_date(fm.get("filed_date"), "filed_date", r, allow=())
    loc = fm.get("location") or {}
    in_vocab(loc.get("precision"), "location_precision", vocab, r, "location.precision")
    for k in ("latitude", "longitude"):
        v = loc.get(k)
        if v in ("UNKNOWN", "WITHHELD"):
            continue
        try:
            fv = float(v)
            if (k == "latitude" and not -90 <= fv <= 90) or (k == "longitude" and not -180 <= fv <= 180):
                r.err(f"location.{k} out of range")
        except (TypeError, ValueError):
            r.err(f"location.{k} must be decimal degrees, UNKNOWN, or WITHHELD")
    if loc.get("precision") == "withheld" and any(loc.get(k) not in ("WITHHELD", "UNKNOWN") for k in ("latitude", "longitude")):
        r.err("precision is withheld but coordinates are given")
    # a full copy keeps names and places on purpose; a copy to share must not
    full = bool(FULL_COPY_RE.search(body))
    base = os.path.splitext(os.path.basename(r.path))[0]
    if full:
        r.warn("private copy: it keeps names, places and contact details as given. Keep it private; "
               "share the copy made for sharing")
        if not base.endswith("-PRIVATE") and not base.startswith("TEST"):
            r.warn(f"file name '{base}' should end in -PRIVATE, since this is a full copy")
    elif base.endswith("-PRIVATE"):
        r.warn(f"file name '{base}' ends in -PRIVATE but the file has no 'Private copy.' line")
    # a town- or region-level place should not name the institution's own premises
    inst = str(fm.get("institution_name") or "").strip()
    desc = str(loc.get("description") or "")
    if not full and loc.get("precision") in ("locality", "region") and len(inst) > 3 and inst.lower() in desc.lower():
        r.warn(f"location.description names the institution although precision is {loc.get('precision')}: "
               "check that the place is no more exact than the witness chose")
    # an optional question that was skipped or not asked is UNKNOWN, not "Not applicable"
    for q in re.finditer(r"^(2[fghi])\.[^\n]*?(?:\*\*|:)\s*(?:\n\s*)?not applicable\.?\s*$", body, re.M | re.I):
        r.warn(f"{q.group(1)} says 'Not applicable': if the witness skipped it or was not asked, write UNKNOWN")
    for sec in re.finditer(r"^#{1,3}\s*(\d+\.[^\n]*\(optional\)[^\n]*)\n+\s*not applicable\.?\s*(?=\n#|\n*\Z)", body, re.M | re.I):
        r.warn(f"'{sec.group(1).strip()}' says 'Not applicable': if the witness skipped it or was not asked, write UNKNOWN")
    sb = fm.get("stop_signal_basis", "NONE")
    if not statement:
        in_vocab(sb, "stop_signal_basis", vocab, r)
    if not statement and fm.get("report_type") == "stop_signal" and sb == "NONE":
        r.err("a stop_signal report must state stop_signal_basis")
    if not statement and fm.get("report_type") != "stop_signal" and sb != "NONE":
        r.warn("stop_signal_basis is set but report_type is not stop_signal")
    # optional; a hash shows only that a later phrase matches, so the phrase itself must never appear here
    vh = fm.get("verification_hash", "NONE")
    if isinstance(vh, int) and not isinstance(vh, bool):
        vh = str(vh)        # a code made only of digits is read by YAML as a number
    if vh not in ("NONE", None) and not (isinstance(vh, str) and SHA256_RE.match(vh.strip())):
        r.err("verification_hash must be NONE or a 64-character SHA-256 code (0-9, a-f); "
              "put only the code here, never the secret phrase")


FULL_COPY_RE = re.compile(r"\*\*(?:Private copy|Full copy(?:: private|\. Private))\.\*\*")
WR_ID = re.compile(r"SCBP-WR-[A-Z0-9-]+-\d{4}-\d{2}-\d{2}(?:-[A-Z])?")


def b11_reports(body):
    """Map power ID -> set of witness report IDs listed in that power's B11."""
    out = {}
    for m in re.finditer(r"^## Power (P\d+)\b", body, re.M):
        sec = body[m.end():]
        sec = re.split(r"^## ", sec, maxsplit=1, flags=re.M)[0]
        b11 = re.search(r"\*\*B11\..*?(?=^\*\*B\d+\.|\Z)", sec, re.S | re.M)
        out[m.group(1)] = set(WR_ID.findall(b11.group(0))) if b11 else set()
    return out


def event_key(fm, text):
    """The identity of a trigger, statement or response, or None for a registration.
    A statement's private copy and its shareable copy keep one report_id, so each kind is counted separately."""
    if "trigger_id" in fm:
        return ("stop trigger", str(fm["trigger_id"]), str(fm.get("trigger_version")))
    if "report_id" in fm:
        return ("private statement" if FULL_COPY_RE.search(text) else "statement", str(fm["report_id"]))
    if "response_id" in fm:
        return ("response", str(fm["response_id"]))
    return None


def check_duplicate_event(fm, text, r, index):
    event = event_key(fm, text)
    if event in index[4]:
        r.err(f"duplicate {event[0]} ID among input files: {event[1]}")


def build_index(entries):
    """Read every file's fields once (at the top, or at the end of a witness report), so links between files given
    together can be checked: registrations by record ID (latest version wins)
    and witness reports by report ID."""
    regs, reports, cards, records, duplicate, seen = {}, {}, {}, {}, set(), set()
    for path, text in entries:
        try:
            fm_text, body = split_front_matter(re.sub(r"^(>.*\n|\s*\n)+", "", text))
            if fm_text is None:
                fm_text, body = split_trailing_block(text)
            fm = load_record_yaml(fm_text) if fm_text else None
        except (OSError, yaml.YAMLError):
            continue
        if not isinstance(fm, dict):
            continue
        event = event_key(fm, text)
        if event:
            (duplicate if event in seen else seen).add(event)
        if "trigger_id" in fm:
            continue  # event record, not a holder or evaluation
        if "report_id" in fm:
            reports[str(fm["report_id"])] = (str(fm.get("record_id", "NONE")), str(fm.get("power_id", "UNKNOWN")))
        elif "record_id" in fm and "response_id" not in fm:
            rid = str(fm["record_id"])
            try:
                ver = int(fm.get("record_version", 1))
            except (TypeError, ValueError):
                ver = 1
            key = (rid, ver)
            if key in records:
                duplicate.add(key)
            records[key] = fm
            if record_kind(fm) == "registration_card":
                cards[key] = fm
            elif record_kind(fm) == "power_evaluation":
                continue  # an evaluation is not an institution card
            if rid in regs and regs[rid][0] > ver:
                continue
            raw_powers = fm.get("powers")
            powers = {str(p.get("power_id")) for p in raw_powers if isinstance(p, dict)} if isinstance(raw_powers, list) else set()
            regs[rid] = (ver, powers, b11_reports(body))
    # A permanent serial identifies one holder, independent of its descriptive
    # suffix. Evaluations repeat the card serial; versions repeat the card ID.
    # NNNN drafts and worked examples do not reserve numbers.
    serial_owners = {}
    for rid in regs:
        match = re.match(r"^SCBP-REG-([0-9]{4})-", rid)
        if match:
            serial_owners.setdefault(match.group(1), set()).add(rid)
    conflicts = {rid for owners in serial_owners.values() if len(owners) > 1 for rid in owners}
    return regs, reports, cards, records, duplicate, conflicts


def check_links(fm, body, r, index):
    regs, reports, cards, records, duplicate, conflicts = index
    kind = record_kind(fm)
    if kind != "power_evaluation" and "response_id" not in fm and "report_id" not in fm and str(fm.get("record_id")) in conflicts:
        r.err("permanent registry serial is shared by different registration IDs among input files")
    if kind in ("registration_card", "power_evaluation"):
        ver = fm.get("record_version")
        if type(ver) is int and (str(fm.get("record_id")), ver) in duplicate:
            r.err("duplicate split record ID and version among input files")
    elif kind == "registration":
        try:
            ver = int(fm.get("record_version", 1))
        except (TypeError, ValueError):
            ver = 1
        if (str(fm.get("record_id")), ver) in duplicate:
            r.err("duplicate registration ID and version among input files")
    if kind == "power_evaluation":
        ref = fm.get("card_ref")
        if isinstance(ref, dict) and type(ref.get("record_version")) is int:
            key = (str(ref.get("record_id")), ref["record_version"])
            card = cards.get(key)
            if card is None:
                r.err("evaluation requires its exact registration card version among input files")
            else:
                if key in duplicate:
                    r.err("evaluation card reference is ambiguous (duplicate card version)")
                for field in ("institution", "adoption_status"):
                    if fm.get(field) != card.get(field):
                        r.err(f"evaluation {field} differs from referenced card version")
                powers = fm.get("powers")
                if isinstance(powers, list) and len(powers) == 1 and isinstance(powers[0], dict):
                    power = powers[0]
                    candidates = [p for p in (card.get("powers") or []) if isinstance(p, dict) and p.get("power_id") == power.get("power_id")]
                    if len(candidates) != 1:
                        r.err("evaluation power is not uniquely identified on referenced card version")
                    elif any(candidates[0].get(k) != power.get(k) for k in ("short_name", "category")):
                        r.err("evaluation power name or category differs from referenced card version")
    if "response_id" in fm:
        ref = fm.get("response_to")
        if isinstance(ref, dict) and type(ref.get("record_version")) is int:
            rid = str(ref.get("record_id"))
            if any(k[0] == rid and record_kind(v) in ("registration_card", "power_evaluation") for k, v in records.items()) and (rid, ref["record_version"]) not in records:
                r.err("response does not name an available exact split record version")
    if "report_id" in fm:
        rec, pw = str(fm.get("record_id", "NONE")), str(fm.get("power_id", "UNKNOWN"))
        if rec in regs:
            linked = records.get((rec, regs[rec][0]), {})
            institution = (linked.get("institution") or {}).get("name")
            reported = fm.get("institution_name")
            if institution and reported and str(institution).strip().casefold() != str(reported).strip().casefold():
                r.review("witness institution name differs from linked registration; confirm identity or a documented alias")
        if rec in regs and pw.upper() != "UNKNOWN" and pw not in regs[rec][1]:
            r.err(f"power_id {pw} is not a power in {rec} (it lists {', '.join(sorted(regs[rec][1]))})")
    elif "record_id" in fm and "response_id" not in fm:
        rid = str(fm["record_id"])
        if kind == "power_evaluation" and isinstance(fm.get("card_ref"), dict):
            rid = str(fm["card_ref"].get("record_id"))
        for pid, ids in b11_reports(body).items():
            for wr in sorted(ids):
                if wr in reports and reports[wr] != (rid, pid):
                    rec, pw = reports[wr]
                    r.err(f"{pid} B11 lists {wr}, but that report names {rec} {pw}, not {rid} {pid}")


def vocab_compatible(record_v, checker_v):
    """A minor vocabulary version only adds values, so a record made with an older
    minor version of the same major version still checks cleanly."""
    try:
        rv = [int(x) for x in str(record_v).lstrip("v").split(".")]
        cv = [int(x) for x in str(checker_v).lstrip("v").split(".")]
    except ValueError:
        return str(record_v) == str(checker_v)
    # Public baseline v1 contains all the development vocabulary through v1.3.
    if str(checker_v) == "v1" and str(record_v) in ("v1", "v1.1", "v1.2", "v1.3"):
        return True
    return rv[0] == cv[0] and rv[:2] <= cv[:2]


PACKET_HEADER = "# BPF record packet v1"
PRIVATE_PACKET_HEADER = "# BPF private record packet v1"
PACKET_OPEN = re.compile(r"^<!-- BPF RECORD: ([A-Za-z0-9][A-Za-z0-9_-]*\.md) -->$")
PACKET_CLOSE = "<!-- END BPF RECORD -->"


def unpack_packet(text):
    """Parse a single delivery document in memory, with explicit record boundaries."""
    if not text.startswith((PACKET_HEADER + "\n", PRIVATE_PACKET_HEADER + "\n")):
        raise ValueError("packet header must be the first line")
    entries, seen, current, buf = [], set(), None, []
    for line in text.splitlines()[1:]:
        m = PACKET_OPEN.fullmatch(line)
        if m:
            if current is not None or m.group(1) in seen:
                raise ValueError("nested or duplicate packet record")
            current, buf = m.group(1), []
        elif line == PACKET_CLOSE:
            if current is None or not buf:
                raise ValueError("packet closing marker without record")
            entries.append((current, "\n".join(buf) + "\n"))
            seen.add(current)
            current = None
        elif current is None:
            if line.strip():
                raise ValueError("unexpected text outside packet records")
        else:
            if line in (PACKET_HEADER, PRIVATE_PACKET_HEADER) or line.startswith("<!-- BPF RECORD:"):
                raise ValueError("nested or invalid packet marker")
            buf.append(line)
    if current is not None or not entries:
        raise ValueError("incomplete or empty packet")
    return entries


def packet_shape(entries, r, private=False):
    """Require one card and matching components; no private statement in a share packet."""
    parsed = []
    for name, text in entries:
        if not private and (name.endswith("-PRIVATE.md") or FULL_COPY_RE.search(text)):
            r.err("private witness copy must not be included in a shareable packet")
        fm_text, _ = split_front_matter(re.sub(r"^(>.*\n|\s*\n)+", "", text))
        if fm_text is None:
            fm_text, _ = split_trailing_block(text)
        try:
            fm = load_record_yaml(fm_text) if fm_text else None
        except yaml.YAMLError:
            fm = None
        if not isinstance(fm, dict):
            r.err(f"{name}: packet component lacks valid record fields")
            continue
        parsed.append((name, fm))
    cards = [(n, f) for n, f in parsed if record_kind(f) == "registration_card"]
    if len(cards) != 1 or not parsed or record_kind(parsed[0][1]) != "registration_card":
        r.err("packet requires exactly one registration card first")
        return
    card = cards[0][1]
    rid, ver = card.get("record_id"), card.get("record_version")
    card_name = (card.get("institution") or {}).get("name")
    seen_reports = set()
    seen_triggers = set()
    if private:
        if not r.path.endswith("-PRIVATE.md") and not os.path.basename(r.path).startswith("TEST"):
            r.err("private packet filename must end in -PRIVATE.md")
        if len(parsed) != 2 or "report_id" not in parsed[1][1] or not entries[1][0].endswith("-PRIVATE.md") or not FULL_COPY_RE.search(entries[1][1]):
            r.err("private packet requires exactly one explicitly private statement with its card")
        r.warn("PRIVATE packet: keep on your device; never use for publication or independent AI review")
    for name, fm in parsed[1:]:
        if record_kind(fm) == "power_evaluation":
            if fm.get("card_ref") != {"record_id": rid, "record_version": ver}:
                r.err(f"{name}: packet evaluation must reference its included card version")
        elif "trigger_id" in fm:
            if fm.get("trigger_id") in seen_triggers:
                r.err(f"{name}: duplicate stop trigger ID in packet")
            seen_triggers.add(fm.get("trigger_id"))
            if fm.get("record_id") != rid or fm.get("card_version") not in (ver,"UNKNOWN"):
                r.err(f"{name}: packet stop trigger must name its included card and known version")
        elif "report_id" in fm:
            if fm.get("report_id") in seen_reports:
                r.err(f"{name}: duplicate witness report ID in packet")
            seen_reports.add(fm.get("report_id"))
            if fm.get("record_id") != rid or fm.get("institution_name") != card_name:
                r.err(f"{name}: packet witness statement must name its included card and institution")
        else:
            r.err(f"{name}: unsupported record in packet")


def check_trigger(fm, body, r, index):
    """Check the event record's shape and available links, never authorize a stop."""
    fields = {"trigger_id", "trigger_version", "supersedes", "record_id", "card_version",
              "power_id", "mode", "basis", "recorded_date", "check_result", "operation_status", "disposition"}
    for missing in sorted(fields - fm.keys()):
        r.err(f"stop trigger missing {missing}")
    tid = str(fm.get("trigger_id"))
    if not re.fullmatch(r"SCBP-ST-(?:NNNN|[0-9]{4}|EXAMPLE)-[A-Z0-9-]+", tid):
        r.err("invalid stop trigger ID")
    ver = fm.get("trigger_version")
    if type(ver) is not int or ver < 1:
        r.err("trigger_version must be a positive integer")
    elif ver == 1 and fm.get("supersedes") != "NONE":
        r.err("trigger version 1 must have supersedes: NONE")
    elif ver > 1 and fm.get("supersedes") != {"trigger_id": tid, "trigger_version": ver-1}:
        r.err("trigger supersedes must name its own prior version")
    elif ver > 1 and not re.search(rf"^## What changed from version {ver-1}\s*$",body,re.M):
        r.err("trigger revision requires a What changed heading")
    check_date(fm.get("recorded_date"),"recorded_date",r,allow=())
    for field, choices in {
        "mode": ("diagnostic","operative"),
        "basis": ("defined_condition","credible_pathway","UNKNOWN"),
        "check_result": ("occurred","not_occurred","pending","UNKNOWN","NOT APPLICABLE"),
        "operation_status": ("running","paused","stopped","minimum_function","UNKNOWN","NOT APPLICABLE"),
        "disposition": ("unresolved","pause_ended","stopped","protective_minimum","UNKNOWN","NOT APPLICABLE"),
    }.items():
        if fm.get(field) not in choices:
            r.err(f"invalid stop trigger {field}")
    rid,pid,cv = fm.get("record_id"),fm.get("power_id"),fm.get("card_version")
    if rid in ("NONE","UNKNOWN"):
        if pid != "UNKNOWN" or cv != "UNKNOWN":
            r.err("unlinked trigger must use UNKNOWN power and card version")
    else:
        if not isinstance(rid,str) or not re.fullmatch(r"SCBP-REG-(?:NNNN|[0-9]{4}|EXAMPLE)-[A-Z0-9-]+",rid):
            r.err("invalid stop trigger card ID")
        if pid != "UNKNOWN" and not re.fullmatch(r"P[1-9][0-9]*",str(pid)):
            r.err("invalid stop trigger power ID")
        if cv != "UNKNOWN" and (type(cv) is not int or cv < 1):
            r.err("invalid stop trigger card version")
        regs, reports, cards, records, duplicate, conflicts = index
        if type(cv) is int and (rid,cv) in records:
            linked=records[(rid,cv)]
            if fm.get("mode") == "operative" and linked.get("adoption_status") == "not_adopted":
                r.err("operative stop trigger contradicts linked non-adopted registration")
            elif fm.get("mode") == "operative" and linked.get("adoption_status") != "adopted":
                r.review("linked registration does not establish adoption")
            if record_kind(linked) == "power_evaluation":
                r.err("stop trigger must reference the card, not an evaluation")
            elif pid != "UNKNOWN" and pid not in {p.get("power_id") for p in linked.get("powers",[]) if isinstance(p,dict)}:
                r.err("stop trigger power is not in referenced card version")
        elif rid in regs and type(cv) is int:
            r.err("stop trigger names an unavailable card version among input files")
        elif rid in regs:
            if pid != "UNKNOWN" and pid not in regs[rid][1]:
                r.err("stop trigger power is not in registration")
            # Unknown version cannot establish contradiction with a historical card.
            if fm.get("mode") == "operative":
                r.review("operative trigger with unknown card version: verify adoption at event time")
        elif rid not in regs:
            r.warn("linked card not supplied; trigger link could not be checked")
    for heading in ("A. Condition and operation","B. Route and times","C. Independent check and disposition"):
        match = re.search(r"^#{2,3} "+re.escape(heading)+r"[^\S\n]*\n(.*?)(?=^#{2,3} |\Z)", body, re.M | re.S)
        if not match:
            r.err(f"stop trigger section missing: {heading}")
        elif not match.group(1).strip():
            r.err(f"stop trigger section empty: {heading}; write actual facts or UNKNOWN/NOT APPLICABLE")
    if "trigger_form" in fm:
        if version_identity(fm["trigger_form"]) != ("v1.0.2", "2026-12-26"):
            r.err("unrecognized stop trigger form edition")
        else:
            kinds = {"detected_crossing":"defined_condition","reported_defined_condition":"defined_condition",
                     "uncovered_pathway":"credible_pathway","repeat_without_new_facts":None,"UNKNOWN":None}
            kind = fm.get("signal_kind")
            required = fm.get("benchmark_consequence")
            if kind not in kinds:
                r.err("versioned stop trigger needs valid signal_kind")
            elif kinds[kind] and fm.get("basis") != kinds[kind]:
                r.err("signal_kind contradicts basis")
            if required not in ("pause","stop","await_pathway_confirmation","pause_ended",
                                "no_repeat_pause","UNKNOWN","NOT APPLICABLE"):
                r.err("versioned stop trigger needs valid benchmark_consequence")
            if kind == "detected_crossing" and required != "stop":
                r.err("a detected defined crossing requires stop benchmark, regardless of actual response")
            if kind == "repeat_without_new_facts" and required != "no_repeat_pause":
                r.err("previously disproved repeated facts without new facts do not require another pause")
            if kind == "reported_defined_condition" and fm.get("check_result") == "occurred" and required != "stop":
                r.err("a confirmed defined condition requires stop benchmark")
            if fm.get("check_result") == "pending" and required == "pause_ended":
                r.err("a pause does not end while the check is pending")
            if kind == "uncovered_pathway" and fm.get("check_result") == "occurred" and required in ("pause_ended","no_repeat_pause"):
                r.err("a confirmed pathway to serious harm does not end the pause")
            if kind == "reported_defined_condition" and fm.get("check_result") == "not_occurred" and required == "stop":
                r.review("the check found that the condition did not occur, but a stop is required; confirm that a missed time limit or another event required it")
            if required == "stop" and fm.get("operation_status") in ("running","UNKNOWN"):
                r.review("required stop not evidenced as actual cessation; investigate independently")
            for label in ("Institution and operation", "Applicable condition and source",
                          "Severity, exposure and recurrence", "Signal history and new facts",
                          "Required consequence and basis",
                          "Facts and sources", "Dependencies", "Safe evidence references",
                          "Independent bodies and limits", "Independent finding", "Actual cessation",
                          "Rollback or re-entry", "Diagnostic response", "Final disposition", "Sources"):
                answers = re.findall(r"^- " + re.escape(label) + r":[ \t]*([^\n]+)$", body, re.M)
                if len(answers) != 1 or not answers[0].strip():
                    r.err(f"stop trigger needs one nonempty {label} field; use UNKNOWN or NOT APPLICABLE")
            steps = ("Detection or receipt", "Confirmation of uncovered pathway, if applicable",
                     "Initiation of pause or automatic stop", "Checking body's factual decision",
                     "Transfer to designated substitute, if required", "Substitute's decision, if required",
                     "Verified cessation, including dependent effects")
            lines = [[c.strip() for c in ln.strip()[1:-1].split("|")]
                     for ln in body.splitlines() if ln.strip().startswith("|") and ln.strip().endswith("|")]
            for step in steps:
                rows = [row for row in lines if row and row[0] == step]
                if len(rows) != 1 or len(rows[0]) != 3 or not all(rows[0]):
                    r.err(f"stop trigger route row {step} needs both limit and actual time or UNKNOWN/NOT APPLICABLE")
    if fm.get("mode") == "operative":
        r.review("confirm adoption, actual independent route, time limits and outcome from evidence")
    r.review("trigger metadata is not proof of a breach, a pause, authority or verified cessation; review privacy before any disclosure")


def _validate_one(path, text, vocab, index):
    r = Report(path)
    # allow a test banner (lines starting with '>') before the front matter
    stripped = re.sub(r"^(>.*\n|\s*\n)+", "", text)
    fm_text, body = split_front_matter(stripped)
    trailing = False
    if fm_text is None:
        fm_text, body = split_trailing_block(text)
        trailing = fm_text is not None
    if fm_text is None:
        r.err("no fields found: a --- block at the top, or a ```yaml block under '## Technical details' at the end")
        return r
    try:
        fm = load_record_yaml(fm_text) or {}
    except yaml.YAMLError as e:
        r.err(f"front matter is not valid YAML: {e}")
        r.err("hint: a value that contains a colon (:), a # or brackets must be in double quotes, "
              "for example  institution_name: \"Example: North Branch\"")
        return r
    if not isinstance(fm, dict):
        r.err("record fields must be a YAML mapping")
        return r
    if fm.get("vocab_version") and not vocab_compatible(fm.get("vocab_version"), vocab.get("vocab_version")):
        r.warn(f"record uses vocab {fm.get('vocab_version')}, checker has {vocab.get('vocab_version')}")
    offset = 0 if trailing else stripped[: stripped.find(body)].count("\n") + (len(text) - len(stripped) and text[: len(text) - len(stripped)].count("\n"))
    if trailing and "report_id" not in fm:
        r.err("only witness reports may keep their fields at the end")
    check_duplicate_event(fm, text, r, index)
    if "trigger_id" in fm:
        check_trigger(fm, body, r, index)
        return r
    if "response_id" in fm:
        check_response(fm, body, vocab, r)
        check_sources(body, r)
    elif "report_id" in fm:
        check_witness(fm, body, vocab, r)
    else:
        check_registration(fm, body, vocab, r)
        check_sources(body, r)
    # Registrations: an unsourced number is an error. Witness reports are
    # often first-hand, so there it is only a warning.
    check_links(fm, body, r, index)
    is_witness = "report_id" in fm
    unsourced_numbers(body, r, as_error=not is_witness, offset=offset, witness=is_witness,
                      statement=is_witness and is_statement(fm))
    unsourced_cases(body, r, as_error=not is_witness, offset=offset)
    if not is_witness and "response_id" not in fm:
        check_claim_wording(body, r, form_at_least(fm, (1, 7)), offset=offset)
    # names are expected in a witness's private full copy; the full-copy warning covers them
    if not (is_witness and bool(FULL_COPY_RE.search(body))):
        office_conduct(body, r, offset=offset)
        name_heuristic(body, r, offset=offset)
        private_identifiers(body, r, offset=offset)
        title_names(body, r, offset=offset, witness=is_witness)
    for i, line in enumerate(body.splitlines(), 1 + offset):
        if PLACEHOLDER_RE.search(line) and "```" not in line:
            r.warn(f"line {i}: unfilled placeholder: {line.strip()[:80]}")
            break
    return r


def validate_one(path, text, vocab, index):
    try:
        return _validate_one(path, text, vocab, index)
    except (TypeError, AttributeError, KeyError, ValueError, IndexError):
        r = Report(path)
        r.err("malformed record metadata or table structure; check scalar, mapping and list field types")
        return r


def main(argv):
    vocab_path = os.path.join(HERE, "VOCAB.yml")
    files = []
    it = iter(argv)
    for a in it:
        if a in ("-h", "--help"):
            print(__doc__)
            return 0
        if a == "--vocab":
            vocab_path = next(it)
        else:
            files.append(a)
    if not files:
        print(__doc__)
        return 2
    vocab = load_vocab(vocab_path)
    print(f"BPF record checker {CHECKER_VERSION} · vocabulary {vocab.get('vocab_version')}")
    any_err = False
    ordinary, packets = [], []
    for path in files:
        try:
            text = open(path, encoding="utf-8").read()
        except OSError as e:
            r = Report(path); r.err(str(e)); r.show(); any_err = True; continue
        if text.startswith((PACKET_HEADER, PRIVATE_PACKET_HEADER)):
            packets.append((path, text))
        else:
            ordinary.append((path, text))
    index = build_index(ordinary)
    for path, text in ordinary:
        r = validate_one(path, text, vocab, index)
        r.show()
        any_err = any_err or bool(r.errors)
    for path, text in packets:
        r = Report(path)
        try:
            entries = unpack_packet(text)
            packet_shape(entries, r, private=text.startswith(PRIVATE_PACKET_HEADER))
            index = build_index(entries)
            for name, component in entries:
                sub = validate_one(name, component, vocab, index)
                r.errors.extend(f"{name}: {x}" for x in sub.errors)
                r.warnings.extend(f"{name}: {x}" for x in sub.warnings)
                r.reviews.extend(f"{name}: {x}" for x in sub.reviews)
        except ValueError as e:
            r.err(str(e))
        except (TypeError, AttributeError, KeyError, IndexError):
            r.err("malformed packet metadata; check scalar, mapping and list field types")
        r.show()
        any_err = any_err or bool(r.errors)
    return 1 if any_err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
