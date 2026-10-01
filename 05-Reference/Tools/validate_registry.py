#!/usr/bin/env python3
"""Validate BPF Mechanism Records.

This validator intentionally remains structural and non-substantive.

It enforces hard format requirements, emits warnings for incomplete structural
metadata, and routes judgment-dependent issues to human review. It does not
adjudicate factual accuracy, threshold quality, stop-path validity, dependency
correctness, legal truth, or defamation risk.
"""

from pathlib import Path
import re
import sys
import yaml

ROOT = Path(__file__).resolve().parents[2]
REG = ROOT / '04-Registry'

# Migration safety:
# Set to True after the registry has been migrated to the revised Registration
# Form with Evidence Basis blocks in Sections 1-9. While False, missing blocks
# are warnings/review items rather than hard errors, so existing records do not
# all fail before retrofit.
STRICT_EVIDENCE_BASIS = False

# Source-link rule (bundle step 5.6): every "Source(s):" line must carry at least
# one full https:// link, or say UNKNOWN. While False, missing links are warnings
# so existing records do not fail before they are retrofitted with links. Set to
# True once every record has links; missing or dead links then block filing.
STRICT_SOURCE_LINKS = False

# Run with --check-links to also open every source link and confirm it resolves.
# Dead links (404/410, unknown host, refused) follow STRICT_SOURCE_LINKS. Sites that
# block automated checks (401/403/405/429, 5xx, timeouts) go to human REVIEW.
CHECK_LINKS = '--check-links' in sys.argv

required = [
    'mechanism_id', 'mechanism_name', 'authority_acronym', 'status', 'filed_by',
    'produced_by', 'production_continuity', 'domain', 'authority_classification',
    'country', 'region', 'subregion', 'primary_postal_code', 'primary_address',
    'primary_url', 'tax_id', 'registered_date', 'snapshot_date',
    'last_reviewed_date', 'record_version', 'authorization_date',
    'expiration_date', 'renewal_interval_years', 'funding_types',
    'funding_concentration_max_pct', 'affected_party_categories',
    'affected_population_estimate', 'non_consenting_population_estimate',
    'entity_size', 'geographic_specificity', 'geographic_reach',
    'aggregate_threshold_count', 'aggregate_threshold_window_days',
    'aggregate_threshold_contestability', 'response_window_days',
    'harm_categories_declared', 'algorithmic_decision_systems_used',
    'dependency_count_type1', 'dependency_count_type2', 'dependency_count_type3',
    'capture_risk_identified', 'disclosure_completeness_assertion',
    'update_obligation_committed', 'discoverability_acknowledged',
    'burden_of_proof_acknowledged', 'anti_weaponization_acknowledged',
]

EVIDENCE_SECTIONS = range(1, 10)

errors = []
warnings = []
reviews = []
human_review = []
seen_ids = {}
seen_identity = {}

# --- Legal-discipline screen vocabularies ---------------------------------
# These power an ADVISORY screen: every match is a REVIEW flag routed to a human,
# never a pass/fail on substance. This is deliberate. SCBP-09 §I limits the
# registry to validating structure, not narrative; a flag is consistent with
# that, an automated truth/attribution judgment is not. The lint surfaces
# candidates; a person decides. The only hard failure here is a missing PUBLIC
# SOURCES banner.
#
# EVENT terms are criminal-conduct words that are NOT ordinary function
# vocabulary. "fraud", "corruption", "scandal", and "money laundering"/AML are
# intentionally EXCLUDED: in finance and justice records they appear constantly
# as function terms (fraud-scoring, AML monitoring, anti-corruption unit) and
# would drown the signal. They remain a human-review concern, just not an
# auto-flag.
EVENT = re.compile(
    r'\b(briber|bribe[ds]?|embezzl|racketeer|kickback|extort|misappropriat)',
    re.I,
)
# STATUS marks legal posture (adjudicated OR alleged). Its presence in a section
# means the matter is at least labelled; absence beside an EVENT term is the risk.
STATUS = re.compile(
    r'\b(alleg|adjudicat|pending|admitted|admission|denied|convict|guilty|'
    r'consent (order|decree)|deferred prosecution|settle|sentenced|indict|'
    r'charged?|civil money penalt|not adjudicated|never adjudicated)',
    re.I,
)
# A person indicator immediately preceding a Capitalized First+Last name.
PERSON = re.compile(
    r'\b(former |Mr\.? |Ms\.? |Mrs\.? |Dr\.? |Speaker |Governor |'
    r'Chair(?:man|woman|person)? |President |CEO |Justice |Judge |Senator |'
    r'Representative |Commissioner |Sheriff |Mayor |executive |Director )'
    r'([A-Z][a-z]+ [A-Z][a-z]+)'
)
CRIMINAL = re.compile(
    r'\b(convict|indict|pleaded|pled|guilty|briber|bribe|embezzl|racketeer|'
    r'kickback|sentenc|extort)',
    re.I,
)
# Private (non-government) subject signals, matched on the mechanism_name only.
CORP_NAME = re.compile(
    r'\b(Inc\.?|LLC|L\.L\.C\.|Corp\.?|Corporation|Company|Bancorp|Holdings|'
    r'LLP|National Association|N\.A\.)\b'
)
# Heightened-care domains, matched on the mechanism_name only and on precise
# subject terms — NOT on stray body text, where "custody"/"juvenile" are
# pervasive justice function-vocabulary and produce noise.
CARE = re.compile(
    r'(child protective|children and family|child welfare|child custody|'
    r'family court|foster care|juvenile court|juvenile division|'
    r'juvenile detention|juvenile justice|dependency court|\bDCFS\b|\bCPS\b)',
    re.I,
)

# --- Evidence Basis screen vocabularies ------------------------------------
CLAIM_TYPES = ('Fact', 'Structural Assessment', 'Analytical Judgment', 'Estimate')
BASIS_TYPES = ('Observed', 'Reported', 'Inferred')
CHECKED_BOX = r'\[\s*[xX✓✔]\s*\]'

DISPUTE_SIGNAL = re.compile(
    r'\b(dispute[ds]?|contested|controvers(?:y|ial)|lawsuit|litigation|'
    r'alleg|pending|settle|consent order|appeal|denied|contradict|conflict|'
    r'uncertain|unknown|not adjudicated|never adjudicated)\b',
    re.I,
)
THRESHOLD_SIGNAL = re.compile(r'\b(threshold|not applicable|R82|harm)\b', re.I)
STOP_SIGNAL = re.compile(r'\b(STOP PATH|stop path|independence justification)\b', re.I)
DEPENDENCY_SIGNAL = re.compile(r'\b(Type 1|Type 2|Type 3|dependency|dependencies|capture risk|R72)\b', re.I)
REVERSIBILITY_SIGNAL = re.compile(r'\b(reversib|dismantl|entrench|replacement|wind-down|shutdown)\b', re.I)


URL_RE = re.compile(r'https?://[^\s)\]>"`\'|,;]+')
# A quote-anchored link: URL, a dash, then the exact words from that page in "double quotes".
PAIR_RE = re.compile(r'(https?://[^\s)\]>"`\'|,;]+)\s*[—–-]+\s*"([^"]{8,})"')
SOURCE_LINE = re.compile(r'Source\(s\):(.*?)(?=\n\s*\n|\n\s*(?:Claim Type|Basis Type|Evidence Notes|Alternative Interpretation|```)|\Z)', re.S)
_page_cache = {}


def _strict(path_name, msg):
    (errors if STRICT_SOURCE_LINKS else warnings).append((path_name, msg))


def check_source_links(path, text):
    """Every Source(s) entry needs an https link plus a short exact quote, or an explicit UNKNOWN."""
    missing, unquoted, total = 0, 0, 0
    for m in SOURCE_LINE.finditer(text):
        body = m.group(1).strip()
        if not body:
            continue  # blank template line
        total += 1
        if 'UNKNOWN' in body and not URL_RE.search(body):
            continue
        if not URL_RE.search(body):
            missing += 1
        elif not PAIR_RE.search(body):
            unquoted += 1
    if missing:
        _strict(path.name, f'{missing} of {total} Source(s) entries have no link (bundle step 5.6)')
    if unquoted:
        _strict(path.name, f'{unquoted} of {total} Source(s) entries have a link but no quote (bundle step 5.6)')


def _normalize(s):
    import html, unicodedata
    s = html.unescape(s)
    s = unicodedata.normalize('NFKC', s)
    for a, b in (('\u2018', "'"), ('\u2019', "'"), ('\u201c', '"'), ('\u201d', '"'),
                 ('\u2013', '-'), ('\u2014', '-'), ('\u00ad', ''), ('\u00a0', ' ')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip().lower()


UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0 Safari/537.36')
MIN_TEXT = 1500  # shorter than this = probably a blocked or script-only page


def _pdf_text(raw):
    try:
        import io
        from pypdf import PdfReader
        reader = PdfReader(io.BytesIO(raw), strict=False)
        return ' '.join((pg.extract_text() or '') for pg in reader.pages)
    except Exception:
        return None


def _page_text(raw, content_type):
    if 'pdf' in content_type or raw[:5] == b'%PDF-':
        return _pdf_text(raw)
    text = raw.decode('utf-8', errors='ignore')
    text = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', text)
    return re.sub(r'<[^>]+>', ' ', text)


def fetch_page(url):
    """Plain download. Returns (status, normalized_text); status is 'ok', 'dead', or 'unverified'."""
    if url in _page_cache:
        return _page_cache[url]
    import urllib.request, urllib.error, socket
    result = ('unverified', None)
    headers = {'User-Agent': UA, 'Accept': 'text/html,application/pdf,*/*'}
    try:
        req = urllib.request.Request(url.split('#')[0], headers=headers)
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read(300_000_000)
            body = _page_text(raw, r.headers.get('Content-Type', ''))
            result = ('ok', _normalize(body) if body is not None else None)
    except urllib.error.HTTPError as e:
        result = ('dead', None) if e.code in (404, 410) else ('unverified', None)
    except urllib.error.URLError as e:
        reason = getattr(e, 'reason', None)
        if isinstance(reason, (socket.gaierror, ConnectionRefusedError)):
            result = ('dead', None)
    except Exception:
        pass
    _page_cache[url] = result
    return result


def browser_retry(urls):
    """Re-open blocked or script-only pages in a real (headless) browser.

    Some sites refuse plain downloads or only show their text after running
    scripts. Needs `pip install playwright` and `python -m playwright install chromium`;
    if those are missing, this step is skipped and the links stay in REVIEW.
    """
    if not urls:
        return
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        print('Browser retry skipped (playwright not installed)')
        return
    import time
    fixed = 0
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(user_agent=UA, locale='en-US')
        page = ctx.new_page()
        todo = list(urls) + ['__PAUSE__'] + list(urls)  # second round after a pause
        for url in todo:
            if url == '__PAUSE__':
                time.sleep(20)
                continue
            if _page_cache.get(url, ('', None))[0] == 'ok' and (_page_cache[url][1] or '') and len(_page_cache[url][1]) >= MIN_TEXT:
                continue  # already opened
            time.sleep(3)
            clean = url.split('#')[0]
            try:
                if clean.lower().endswith('.pdf'):
                    resp = ctx.request.get(clean, timeout=90_000)
                    if resp.status in (404, 410):
                        _page_cache[url] = ('dead', None); continue
                    if resp.ok:
                        body = _pdf_text(resp.body())
                        if body:
                            _page_cache[url] = ('ok', _normalize(body)); fixed += 1
                    continue
                resp = page.goto(clean, wait_until='domcontentloaded', timeout=60_000)
                if resp is not None and resp.status in (404, 410):
                    _page_cache[url] = ('dead', None); continue
                try:
                    page.wait_for_load_state('networkidle', timeout=20_000)
                except Exception:
                    pass
                body = page.evaluate('document.body ? document.body.innerText : ""')
                if body:
                    prev = _page_cache.get(url, ('', None))[1] or ''
                    if len(body) >= len(prev):
                        _page_cache[url] = ('ok', _normalize(body))
                    if len(body) >= MIN_TEXT:
                        fixed += 1
            except Exception:
                continue
        browser.close()
    print(f'Browser retry: opened {fixed} of {len(urls)} pages that blocked the plain check')
    still = [u for u in urls if not (_page_cache.get(u, ('', None))[0] == 'ok' and len(_page_cache[u][1] or '') >= MIN_TEXT)]
    for u in still:
        print(f'  still blocked: {u}')


def link_status(url):
    return fetch_page(url)[0]


def check_link_targets(records):
    """Open every source link; confirm it resolves and that its quote appears on the page."""
    from concurrent.futures import ThreadPoolExecutor
    per_file = {}
    for p in records:
        text = p.read_text(encoding='utf-8', errors='ignore')
        urls, pairs = set(), set()
        for m in SOURCE_LINE.finditer(text):
            body = m.group(1)
            urls.update(u.rstrip('.') for u in URL_RE.findall(body))
            pairs.update((u.rstrip('.'), q) for u, q in PAIR_RE.findall(body))
        per_file[p.name] = (urls, pairs)
    all_urls = sorted(set().union(*(u for u, _ in per_file.values()))) if per_file else []
    # Fetch each website's pages one at a time with a short pause, so busy sites
    # (e.g. codes.ohio.gov) don't rate-limit the check; different sites run in parallel.
    import time
    from urllib.parse import urlparse
    by_host = {}
    for u in all_urls:
        by_host.setdefault(urlparse(u).netloc, []).append(u)

    def _host_worker(urls):
        for u in urls:
            fetch_page(u)
            time.sleep(1.5)

    with ThreadPoolExecutor(max_workers=8) as ex:
        list(ex.map(_host_worker, by_host.values()))
    retry = [u for u in all_urls
             if _page_cache[u][0] == 'unverified'
             or (_page_cache[u][0] == 'ok' and (_page_cache[u][1] is None or len(_page_cache[u][1]) < MIN_TEXT))]
    browser_retry(retry)
    for name, (urls, pairs) in per_file.items():
        for u in sorted(urls):
            status, _ = _page_cache.get(u, ('unverified', None))
            if status == 'dead':
                _strict(name, f'dead source link: {u}')
            elif status == 'unverified':
                add_review(name, 'LINK_UNVERIFIED', f'could not open link automatically — open it by hand: {u}')
        for u, q in sorted(pairs):
            status, page = _page_cache.get(u, ('unverified', None))
            if status != 'ok':
                continue  # already reported above
            if page and _normalize(q) in page:
                continue  # quote found (short pages, like one-sentence constitution sections, count too)
            if page is None or len(page) < MIN_TEXT:
                add_review(name, 'QUOTE_UNVERIFIED', f'page text not readable automatically — check the quote by hand: {u} "{q[:60]}"')
            else:
                _strict(name, f'quote not found on its source page: {u} "{q[:80]}"')
    print(f'Checked {len(all_urls)} source links')


def add_review(filename, category, message):
    """Add a non-blocking review flag and human-review summary entry."""
    reviews.append((filename, f'{category}: {message}'))
    human_review.append((filename, category, message))


def split_sections(text):
    # Split the body into the preamble + each "SECTION n" block, so EVENT/STATUS
    # co-occurrence is judged within a section rather than across the whole file.
    return re.split(r'\n#+\s*SECTION\s+\d+', text)


def get_section(text, section_num):
    """Return the full text for a numbered SECTION block, or an empty string."""
    pattern = rf'\n##\s+SECTION\s+{section_num}\b.*?(?=\n##\s+SECTION\s+{section_num + 1}\b|\Z)'
    m = re.search(pattern, text, re.I | re.S)
    return m.group(0) if m else ''


def get_evidence_block(text, section_num):
    """Return a section's Evidence Basis block, or an empty string.

    The revised form places each Evidence Basis block before the next SECTION
    heading, using a heading like "### Evidence Basis — Section 4". The regex is
    tolerant of hyphen/en dash/em dash and heading depth.
    """
    section = get_section(text, section_num)
    if not section:
        return ''
    pattern = rf'\n#+\s*Evidence Basis\s*[—–-]\s*Section\s*{section_num}\b.*?(?=\n##\s+SECTION\s+{section_num + 1}\b|\Z)'
    m = re.search(pattern, section, re.I | re.S)
    return m.group(0) if m else ''


def has_checked_option(block, options):
    """Return True if a checked checkbox appears on a line containing an option."""
    for line in block.splitlines():
        if re.search(CHECKED_BOX, line):
            if any(re.search(rf'\b{re.escape(opt)}\b', line, re.I) for opt in options):
                return True
    return False


def field_content_after(label, block):
    """Return non-heading content after a field label until the next known label.

    This is deliberately lightweight. It does not attempt semantic parsing; it
    only checks whether an answer area appears empty.
    """
    # A field label may carry a parenthetical qualifier before the colon, e.g.
    # "Alternative Interpretation (optional):". Tolerate it in both the label
    # match and the lookahead so populated fields are not read as empty.
    qual = r'(?:\s*\([^)]*\))?'
    next_label = r'(Source\(s\)|Claim Type|Basis|Evidence Notes|Alternative Interpretation)'
    pattern = rf'{re.escape(label)}{qual}\s*:\s*(.*?)(?=\n\s*{next_label}{qual}\s*:|\Z)'
    m = re.search(pattern, block, re.I | re.S)
    return (m.group(1).strip() if m else '')


def evidence_notes_present(block):
    return bool(field_content_after('Evidence Notes', block))


def alternative_interpretation_present(block):
    return bool(field_content_after('Alternative Interpretation', block))


def check_evidence_basis(path, text):
    """Validate revised-form Evidence Basis blocks.

    Presence can be made strict after migration. Internal completeness is warning
    or review only because the validator should not adjudicate reasoning quality.
    """
    for section_num in EVIDENCE_SECTIONS:
        block = get_evidence_block(text, section_num)
        if not block:
            msg = f'missing Evidence Basis block for Section {section_num}'
            if STRICT_EVIDENCE_BASIS:
                errors.append((path.name, msg))
            else:
                warnings.append((path.name, msg + ' (migration-safe warning; set STRICT_EVIDENCE_BASIS=True after retrofit)'))
                add_review(path.name, 'EVIDENCE_BASIS', msg)
            continue

        if not has_checked_option(block, CLAIM_TYPES):
            warnings.append((path.name, f'Evidence Basis Section {section_num} missing Claim Type selection'))
            add_review(path.name, 'EVIDENCE_BASIS', f'Section {section_num} needs Claim Type review')

        if not has_checked_option(block, BASIS_TYPES):
            warnings.append((path.name, f'Evidence Basis Section {section_num} missing Basis selection'))
            add_review(path.name, 'EVIDENCE_BASIS', f'Section {section_num} needs observed/reported/inferred basis review')

        if not evidence_notes_present(block):
            warnings.append((path.name, f'Evidence Basis Section {section_num} has empty Evidence Notes'))
            add_review(path.name, 'EVIDENCE_BASIS', f'Section {section_num} needs Evidence Notes review')

        section_text = get_section(text, section_num)
        if DISPUTE_SIGNAL.search(section_text) and not alternative_interpretation_present(block):
            add_review(path.name, 'ALTERNATIVE_INTERPRETATION', f'Section {section_num} may warrant an Alternative Interpretation')

    # Targeted analytical review summaries. These stay non-blocking because they
    # ask judgment questions a script cannot answer.
    s4 = get_section(text, 4)
    if s4 and THRESHOLD_SIGNAL.search(s4):
        b4 = get_evidence_block(text, 4)
        if not b4 or not evidence_notes_present(b4):
            add_review(path.name, 'THRESHOLD_JUSTIFICATION', 'threshold determination lacks documented Evidence Notes')

    s5 = get_section(text, 5)
    if s5 and STOP_SIGNAL.search(s5):
        b5 = get_evidence_block(text, 5)
        if not b5 or not evidence_notes_present(b5):
            add_review(path.name, 'STOP_PATH_JUSTIFICATION', 'stop-path qualification or independence lacks documented Evidence Notes')

    s6 = get_section(text, 6)
    if s6 and DEPENDENCY_SIGNAL.search(s6):
        b6 = get_evidence_block(text, 6)
        if not b6 or not evidence_notes_present(b6):
            add_review(path.name, 'DEPENDENCY_CLASSIFICATION', 'dependency classification lacks documented Evidence Notes')

    s9 = get_section(text, 9)
    if s9 and REVERSIBILITY_SIGNAL.search(s9):
        b9 = get_evidence_block(text, 9)
        if not b9 or not evidence_notes_present(b9):
            add_review(path.name, 'REVERSIBILITY_ANALYSIS', 'reversibility assessment lacks documented Evidence Notes')


def check(path):
    text = path.read_text(encoding='utf-8', errors='ignore')
    if not text.startswith('---'):
        errors.append((path.name, 'missing YAML frontmatter'))
        return

    try:
        data = yaml.safe_load(text.split('---', 2)[1]) or {}
    except Exception as e:
        errors.append((path.name, f'YAML parse error: {e}'))
        return

    for k in required:
        if k not in data:
            errors.append((path.name, f'missing YAML field: {k}'))

    # duplicate mechanism_id (the "two records both claim SCBP-REG-0001" failure)
    mid_full = str(data.get('mechanism_id', ''))
    if mid_full and mid_full != 'SCBP-REG-NNNN':
        if mid_full in seen_ids:
            errors.append((path.name, f'duplicate mechanism_id {mid_full} (also used by {seen_ids[mid_full]})'))
        else:
            seen_ids[mid_full] = path.name

    # possible duplicate authority (same identity filed under a different number)
    ident = (
        str(data.get('mechanism_name', '')).strip().lower(),
        str(data.get('authority_acronym', '')).strip().lower(),
        str(data.get('country', '')),
        str(data.get('region', '')),
        str(data.get('subregion', '')),
    )
    if ident[0] or ident[1]:
        if ident in seen_identity:
            warnings.append((path.name, f'possible duplicate authority — same name/acronym/location as {seen_identity[ident]}'))
        else:
            seen_identity[ident] = path.name

    m = re.match(r'SCBP-REG-(\d{4})-', path.name)
    mid = str(data.get('mechanism_id', ''))
    if m and mid != f'SCBP-REG-{m.group(1)}':
        errors.append((path.name, f'filename ID {m.group(1)} does not match mechanism_id {mid}'))

    if data.get('filed_by') == 'third_party' and data.get('status') != 'PUBLIC_SOURCES':
        warnings.append((path.name, 'third_party record should use status PUBLIC_SOURCES'))
    if data.get('filed_by') == 'authority' and data.get('status') != 'ACTIVE':
        warnings.append((path.name, 'authority-filed record should use status ACTIVE'))

    # Banner is the one hard legal-discipline gate: a third_party record without it
    # is returned for correction (escalated from a warning).
    check_source_links(path, text)

    if data.get('filed_by') == 'third_party' and 'PUBLIC SOURCES ONLY' not in text:
        errors.append((path.name, 'third_party record missing PUBLIC SOURCES ONLY banner'))

    for n in range(1, 14):
        if f'SECTION {n}' not in text:
            errors.append((path.name, f'missing SECTION {n}'))

    def rng(k, lo, hi):
        v = data.get(k)
        if isinstance(v, int) and not lo <= v <= hi:
            errors.append((path.name, f'{k}={v} outside {lo}-{hi}'))

    rng('renewal_interval_years', 1, 10)
    rng('response_window_days', 7, 90)

    # SCBP-09 §IV — Stop Path Count floor. At least three independent stop paths
    # must be declared. This counts the structural presence of numbered stop-path
    # blocks (case-insensitive); it does NOT adjudicate their independence, which
    # remains a Challenge-class question under SCBP-08. Below the floor is a hard
    # error (returned for correction).
    stop_path_count = len(re.findall(r'stop path\s+\d', text, re.I))
    if stop_path_count < 3:
        errors.append((path.name, f'{stop_path_count} stop path(s) declared; SCBP-09 §IV floor is 3'))

    # Date-format validation. The required date fields must be ISO 8601
    # (YYYY-MM-DD) when present and non-placeholder. Format only — calendar
    # validity beyond the pattern is not adjudicated here.
    DATE_FIELDS = ('registered_date', 'snapshot_date', 'last_reviewed_date',
                   'authorization_date', 'expiration_date')
    for df in DATE_FIELDS:
        dv = data.get(df)
        if dv in (None, '', 'UNKNOWN', 'not_applicable', 'none', 'None'):
            continue
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(dv)):
            errors.append((path.name, f'{df}={dv!r} is not ISO 8601 (YYYY-MM-DD)'))

    # List-type validation. These fields are machine-aggregated (index, summary)
    # and MUST be YAML lists, not a scalar count or a comma-joined string. A bare
    # value here silently corrupts every downstream rollup, so it is a hard error.
    # (A placeholder UNKNOWN/none is tolerated.)
    for lf in ('harm_categories_declared', 'domain', 'funding_types'):
        if lf not in data:
            continue
        lv = data.get(lf)
        if lv in (None, [], 'UNKNOWN', 'none', 'not_applicable'):
            continue
        if not isinstance(lv, list):
            errors.append((path.name, f'{lf} must be a YAML list, got {type(lv).__name__} ({lv!r})'))

    # Controlled-vocabulary validation. Off-vocabulary values break grouping and
    # filtering. Enforced against the de-facto registry vocabulary; a placeholder
    # UNKNOWN is tolerated. entity_size and the algorithmic-systems flag are hard
    # errors; country (ISO-3166 alpha-2) is advisory while the convention beds in.
    ENTITY_SIZES = {'micro', 'small', 'medium', 'large', 'massive'}
    ALGO_VALUES = {'true', 'false', 'unknown_or_partial'}
    es = data.get('entity_size')
    if es not in (None, 'UNKNOWN') and str(es) not in ENTITY_SIZES:
        errors.append((path.name, f'entity_size={es!r} not in {sorted(ENTITY_SIZES)}'))
    algo = data.get('algorithmic_decision_systems_used')
    if algo is not None:
        algo_norm = {True: 'true', False: 'false'}.get(algo, str(algo))
        if algo_norm != 'UNKNOWN' and algo_norm not in ALGO_VALUES:
            errors.append((path.name, f'algorithmic_decision_systems_used={algo!r} not in {sorted(ALGO_VALUES)} (use unknown_or_partial, not UNKNOWN/no)'))
    country = data.get('country')
    if country not in (None, 'UNKNOWN') and not re.fullmatch(r'[A-Z]{2}', str(country)):
        warnings.append((path.name, f'country={country!r} is not ISO-3166 alpha-2 (e.g. US, CH, GB)'))

    # --- Evidence Basis screen ---------------------------------------------
    check_evidence_basis(path, text)

    # --- Legal-discipline screen (advisory REVIEW flags; never auto-pass) ---
    secs = split_sections(text)
    unqual = [i for i, s in enumerate(secs) if EVENT.search(s) and not STATUS.search(s)]
    if unqual:
        add_review(
            path.name,
            'LEGAL_STATUS',
            f'wrongdoing term with no legal-status marker in {len(unqual)} section(s) — verify the matter is correctly marked adjudicated vs alleged',
        )
    if any(PERSON.search(s) and CRIMINAL.search(s) for s in secs):
        add_review(
            path.name,
            'NAMED_INDIVIDUAL',
            'names an identifiable individual near wrongdoing terms — confirm naming is deliberate and adjudicated-vs-alleged status is correct',
        )

    funding = data.get('funding_types') or []
    if 'private_for_profit' in funding or CORP_NAME.search(str(data.get('mechanism_name', ''))):
        add_review(
            path.name,
            'PRIVATE_ENTITY',
            'subject appears to be a private (non-government) entity — pre-publication read advised; verify parent-vs-subsidiary attribution',
        )
    if CARE.search(str(data.get('mechanism_name', ''))):
        add_review(
            path.name,
            'HEIGHTENED_CARE',
            'heightened-care domain — confirm public-source and aggregate only; confidential-records review',
        )


def print_human_review_summary():
    print()
    print('Human Review Summary')
    print('--------------------')
    if not human_review:
        print('None')
        return

    grouped = {}
    for filename, category, message in human_review:
        grouped.setdefault(filename, []).append((category, message))

    for filename in sorted(grouped):
        print(filename)
        for category, message in grouped[filename]:
            print(f'  - {category}: {message}')
        print()


def main():
    records = list(sorted(REG.glob('SCBP-REG-*.md')))
    for p in records:
        check(p)
    if CHECK_LINKS:
        check_link_targets(records)

    print(f'Checked {len(records)} records')

    print(f'Errors: {len(errors)}')
    for f, m in errors:
        print(f'ERROR {f}: {m}')

    print(f'Warnings: {len(warnings)}')
    for f, m in warnings:
        print(f'WARN {f}: {m}')

    print(f'Reviews (advisory, non-blocking): {len(reviews)}')
    for f, m in reviews:
        print(f'REVIEW {f}: {m}')

    print_human_review_summary()

    if errors:
        sys.exit(1)


if __name__ == '__main__':
    main()
