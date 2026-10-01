#!/usr/bin/env python3
"""Name-lint for BPF Mechanism Records.

WHY THIS EXISTS
---------------
The AI Registration Bundle (rule 5.5) forbids naming any natural person in a
record. But that is an *instruction to the AI*, not enforcement, and the AI does
not always obey. The structural validator (validate_registry.py) only flags a
name when it sits next to a crime word, so an ordinary "Mayor Jane Smith" passes
silently. This script closes that gap.

WHAT IT DOES
------------
Scans every record for CANDIDATE personal names and lists them with line numbers.
It does NOT edit or remove anything — a human reviews each hit and replaces the
name with a role/title (per rule 5.5), or confirms it is an allowed exception.

ALLOWED EXCEPTIONS (rule 5.5) — a human keeps these:
  * An institution's proper name that contains a person's name
    (e.g. "Carl B. Stokes Water Plant", "Sherwin-Williams") — names the authority,
    not an individual.
  * Published case-law citations ("Goss v. Lopez") used as legal authority.
Everything else flagged should be reduced to a role or title, or set to UNKNOWN.

USAGE
-----
  python name_lint.py                # scans ../../04-Registry (run from Tools/)
  python name_lint.py path/to/dir    # scans an explicit folder
Exit code is 1 if any candidate name is found, 0 if clean (useful for CI / pre-commit).
"""

from pathlib import Path
import re
import sys

# --- patterns that indicate a personal name -------------------------------
HONORIFIC = re.compile(r'\b(?:Mr|Mrs|Ms|Dr|Hon|Rev|Sen|Rep|Gov|Prof)\.\s+[A-Z][a-z]+')
TITLE_NAME = re.compile(
    r'\b(?:Mayor|Governor|Senator|Representative|Judge|Justice|Chief|Director|'
    r'Sheriff|Commissioner|President|CEO|CFO|COO|Superintendent|Secretary|'
    r'Chair(?:man|woman|person)?|Speaker|Prosecutor|Attorney General|Inspector(?:-General)?|'
    r'Administrator|Treasurer|Auditor|Comptroller|Premier|Minister|Bishop|Archbishop|'
    r'Cardinal|Sergeant|Officer|Captain|Colonel|General|Ambassador)\s+'
    r'[A-Z][a-z]+\s+[A-Z][a-z]+'
)
MIDDLE_INITIAL = re.compile(r'\b[A-Z][a-z]+\s+[A-Z]\.\s+[A-Z][a-z]+')   # First M. Last
PARTY_TAG = re.compile(r'\b[A-Z][a-z]+\s+[A-Z][a-z]+\s+\((?:D|R)[,)]')   # Name (D) / (R)
ACTION_NAME = re.compile(
    r'\b(?:sworn in|took office|appointed|designated|nominated|elected|incumbent is|'
    r'led by|headed by|chaired by)\s+[A-Z][a-z]+\s+[A-Z][a-z]+'
)

PATTERNS = [HONORIFIC, TITLE_NAME, MIDDLE_INITIAL, PARTY_TAG, ACTION_NAME]

# --- known false positives (role phrases, statutes, agency divisions) ------
FALSE_POSITIVE = re.compile(
    r'Chief (?:Administrative|Executive|Financial|Operating|Information) Officer|'
    r'(?:Inspector General|Civil Rights|Civil Justice|First Step|Reform) Act|'
    r'Justice (?:Tax|Antitrust|Civil|Criminal|Environment) Division|'
    r'\bv\.\s+[A-Z]',                       # "X v. Y" case-law caption
    re.I,
)

# Capitalized words that are common/organizational nouns, not surnames. If the
# trailing two capitalized tokens of a hit include any of these, it is an
# institution/role phrase ("Officer Training Academy", "Great Lakes"), not a name.
COMMON = {
    'Training', 'Academy', 'Assembly', 'Resolution', 'Service', 'Services', 'Unit',
    'Commanding', 'Station', 'Great', 'Lakes', 'General', 'Officer', 'Department',
    'Division', 'Office', 'Authority', 'Court', 'Board', 'Bureau', 'County', 'City',
    'State', 'District', 'Region', 'Regional', 'Act', 'Reform', 'Rights', 'Justice',
    'Tax', 'Antitrust', 'Civil', 'Criminal', 'Environment', 'Health', 'Public',
    'Power', 'Water', 'Fire', 'Police', 'School', 'Schools', 'Library', 'Housing',
    'Transit', 'Port', 'Sanitary', 'National', 'Federal', 'Metropolitan', 'Center',
    'Centre', 'System', 'Systems', 'Group', 'Holdings', 'Company', 'Corporation',
    'Association', 'University', 'Hospital', 'Commission', 'Committee', 'Agency',
    'Administrative', 'Executive', 'Financial', 'Operating', 'Information', 'Chief',
    'Management', 'Development', 'Program', 'Plan', 'Fund', 'Trust', 'Council',
    'Force', 'Guard', 'Corps', 'Institute', 'Foundation', 'Network', 'Reserve',
    'Bank', 'Union', 'Welfare', 'Family', 'Children', 'Juvenile', 'Affairs',
    'Foster', 'Care', 'Common', 'Pleas', 'Foreign', 'Adult', 'Protective',
}


# Exact institution names that contain a person's name (rule 5.5 exception).
# A human confirmed each one. Add new building/company namesakes here.
ALLOWLIST = [
    'Carl B. Stokes Public Utilities Building',
    'Thomas J. Moyer Ohio Judicial Center',
    'John F. Seiberling Federal Building',
    'Robert C. Weaver Federal Building',
]


def _allowlisted(hit, line):
    return any(a in line and hit in a for a in ALLOWLIST)


def _is_org_phrase(hit):
    """True if the trailing two capitalized tokens look like common nouns, not a name."""
    toks = re.findall(r'[A-Z][a-z]+', hit)
    return any(t in COMMON for t in toks[-2:]) if len(toks) >= 2 else False


def scan(path):
    out = []
    for i, line in enumerate(path.read_text(encoding='utf-8', errors='ignore').splitlines(), 1):
        for pat in PATTERNS:
            for m in pat.finditer(line):
                hit = m.group(0)
                if FALSE_POSITIVE.search(hit):
                    continue
                if _is_org_phrase(hit) or _allowlisted(hit, line):
                    continue
                out.append((i, hit.strip()))
    # de-dup while keeping first line seen
    seen = set(); uniq = []
    for ln, h in out:
        if h not in seen:
            seen.add(h); uniq.append((ln, h))
    return uniq


def main():
    if len(sys.argv) > 1:
        reg = Path(sys.argv[1])
    else:
        reg = Path(__file__).resolve().parents[2] / '04-Registry'

    records = sorted(reg.glob('SCBP-REG-*.md'))
    if not records:
        print(f'No records found in {reg}')
        sys.exit(0)

    total = 0
    for p in records:
        hits = scan(p)
        if hits:
            total += len(hits)
            print(f'\n{p.name}')
            for ln, h in hits:
                print(f'  line {ln}: {h}')

    print(f'\n{"-"*48}')
    print(f'Scanned {len(records)} records; {total} candidate name(s) found.')
    if total:
        print('Review each: replace with a role/title (rule 5.5), or confirm it is an')
        print('institution name or published case-law citation (allowed). Names are not')
        print('removed automatically — a human decides.')
        sys.exit(1)
    print('Clean — no candidate personal names.')


if __name__ == '__main__':
    main()
