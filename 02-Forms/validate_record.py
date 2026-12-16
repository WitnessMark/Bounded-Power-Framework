#!/usr/bin/env python3
"""
BPF record checker, version v1.5 (2026-12-13).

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

CHECKER_VERSION = "v1.6"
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


def check_versions(fm, r, form_name):
    form = fm.get("form")
    names = form_name if isinstance(form_name, tuple) else (form_name,)
    if not isinstance(form, dict) or form.get("name") not in names or not form.get("version") or not form.get("date"):
        r.err(f"'form' must be {{name: {' or '.join(names)}, version, date}}")
    cr = fm.get("core_requirements")
    if not isinstance(cr, dict) or not cr.get("version") or not cr.get("date"):
        r.err("'core_requirements' must state {version, date}")
    b = fm.get("bundle")
    if b not in ("NONE", None) and not (isinstance(b, dict) and b.get("version") and b.get("date")):
        r.err("'bundle' must be NONE or {version, date}")
    if not fm.get("vocab_version"):
        r.err("'vocab_version' missing")


def check_date(val, name, r, allow=("UNKNOWN", "NONE", "ongoing")):
    if isinstance(val, (datetime.date, datetime.datetime)):
        return
    if val in allow:
        return
    if not (isinstance(val, str) and DATE_RE.match(val)):
        r.err(f"'{name}' must be YYYY-MM-DD or one of {list(allow)} (got {val!r})")


def in_vocab(val, key, vocab, r, field=None, extra=()):
    allowed = list(vocab.get(key, [])) + list(extra)
    # "unknown" is accepted in any case where the vocabulary has an unknown value
    if isinstance(val, str) and val.lower() == "unknown" and any(
            isinstance(a, str) and a.lower() == "unknown" for a in allowed):
        return
    if val not in allowed:
        r.err(f"'{field or key}' value {val!r} not in VOCAB.yml {key}: {allowed}")


def sources_table(body):
    """Return dict S# -> row cells from Part C table."""
    rows = {}
    for line in body.splitlines():
        m = re.match(r"\|\s*S(\d+)\s*\|(.*)\|\s*$", line)
        if m:
            cells = [c.strip() for c in m.group(2).split("|")]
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
    rows = sources_table(body)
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


def check_registration(fm, body, vocab, r):
    check_versions(fm, r, "registration")
    for k in ("record_type", "record_id", "record_version", "supersedes", "prepared_by",
              "prepared_date", "sources_checked_date", "institution", "adoption_status", "powers"):
        if k not in fm:
            r.err(f"missing field '{k}'")
    rt = fm.get("record_type")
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
    check_date(fm.get("sources_checked_date"), "sources_checked_date", r, allow=())
    inst = fm.get("institution") or {}
    for k in ("name", "legal_entity", "type", "country", "official_url"):
        if not inst.get(k):
            r.err(f"institution.{k} is empty (use UNKNOWN if not found)")
    if inst.get("type"):
        in_vocab(inst.get("type"), "institution_type", vocab, r, "institution.type")
    if fm.get("prepared_by") == "ai_assisted" and fm.get("ai_tool") in (None, "NONE"):
        r.warn("prepared_by is ai_assisted but ai_tool is NONE")
    powers = fm.get("powers") or []
    if not powers:
        r.err("at least one power must be listed")
    ids = []
    for p in powers:
        pid = p.get("power_id")
        ids.append(pid)
        if not re.match(r"^P\d+$", str(pid)):
            r.err(f"power_id {pid!r} must be P1, P2, ...")
        in_vocab(p.get("category"), "power_category", vocab, r, f"{pid}.category")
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
                    r.warn(f"{pid}: section {lab} missing")
            if not re.search(r"Can anything stop this power as a whole\?", sec):
                r.warn(f"{pid}: B5 statement 'Can anything stop this power as a whole?' missing")
            check_b4_consistency(pid, sec, fd, r)
            check_b6_rows(pid, sec, r)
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
    if rt == "authorization" and not re.search(r"^## PART E\b", body, re.M):
        r.err("authorization record requires PART E")
    if not re.search(r"^## PART C\b", body, re.M):
        r.err("PART C — Sources is missing")
    check_checks(fm, body, vocab, r)


def form_at_least(fm, want):
    """True if the record's form version is at least `want`, e.g. (1, 7)."""
    f = fm.get("form")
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
    return str(val) if isinstance(val, str) and DATE_RE.match(val) else None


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
        unver = [f"S{sid}" for sid, cells in sources_table(body).items()
                 if len(cells) > 5 and cells[5] == "unverified"]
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
    if loc.get("precision") == "withheld" and (loc.get("latitude") not in ("WITHHELD", "UNKNOWN")):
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


def build_index(paths):
    """Read every file's fields once (at the top, or at the end of a witness report), so links between files given
    together can be checked: registrations by record ID (latest version wins)
    and witness reports by report ID."""
    regs, reports = {}, {}
    for path in paths:
        try:
            text = open(path, encoding="utf-8").read()
            fm_text, body = split_front_matter(re.sub(r"^(>.*\n|\s*\n)+", "", text))
            if fm_text is None:
                fm_text, body = split_trailing_block(text)
            fm = yaml.safe_load(fm_text) if fm_text else None
        except (OSError, yaml.YAMLError):
            continue
        if not isinstance(fm, dict):
            continue
        if "report_id" in fm:
            reports[str(fm["report_id"])] = (str(fm.get("record_id", "NONE")), str(fm.get("power_id", "UNKNOWN")))
        elif "record_id" in fm and "response_id" not in fm:
            rid = str(fm["record_id"])
            try:
                ver = int(fm.get("record_version", 1))
            except (TypeError, ValueError):
                ver = 1
            if rid in regs and regs[rid][0] > ver:
                continue
            powers = {str(p.get("power_id")) for p in (fm.get("powers") or []) if isinstance(p, dict)}
            regs[rid] = (ver, powers, b11_reports(body))
    return regs, reports


def check_links(fm, body, r, index):
    regs, reports = index
    if "report_id" in fm:
        rec, pw = str(fm.get("record_id", "NONE")), str(fm.get("power_id", "UNKNOWN"))
        if rec in regs and pw.upper() != "UNKNOWN" and pw not in regs[rec][1]:
            r.err(f"power_id {pw} is not a power in {rec} (it lists {', '.join(sorted(regs[rec][1]))})")
    elif "record_id" in fm and "response_id" not in fm:
        rid = str(fm["record_id"])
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
    return rv[0] == cv[0] and rv[:2] <= cv[:2]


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
    index = build_index(files)
    for path in files:
        r = Report(path)
        text = open(path, encoding="utf-8").read()
        # allow a test banner (lines starting with '>') before the front matter
        stripped = re.sub(r"^(>.*\n|\s*\n)+", "", text)
        fm_text, body = split_front_matter(stripped)
        trailing = False
        if fm_text is None:
            fm_text, body = split_trailing_block(text)
            trailing = fm_text is not None
        if fm_text is None:
            r.err("no fields found: a --- block at the top, or a ```yaml block under '## Technical details' at the end")
            r.show(); any_err = True; continue
        try:
            fm = yaml.safe_load(fm_text) or {}
        except yaml.YAMLError as e:
            r.err(f"front matter is not valid YAML: {e}")
            r.err("hint: a value that contains a colon (:), a # or brackets must be in double quotes, "
                  "for example  institution_name: \"Example: North Branch\"")
            r.show(); any_err = True; continue
        if fm.get("vocab_version") and not vocab_compatible(fm.get("vocab_version"), vocab.get("vocab_version")):
            r.warn(f"record uses vocab {fm.get('vocab_version')}, checker has {vocab.get('vocab_version')}")
        offset = 0 if trailing else stripped[: stripped.find(body)].count("\n") + (len(text) - len(stripped) and text[: len(text) - len(stripped)].count("\n"))
        if trailing and "report_id" not in fm:
            r.err("only witness reports may keep their fields at the end")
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
            title_names(body, r, offset=offset, witness=is_witness)
        for i, line in enumerate(body.splitlines(), 1 + offset):
            if PLACEHOLDER_RE.search(line) and "```" not in line:
                r.warn(f"line {i}: unfilled placeholder: {line.strip()[:80]}")
                break
        r.show()
        any_err = any_err or bool(r.errors)
    return 1 if any_err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
