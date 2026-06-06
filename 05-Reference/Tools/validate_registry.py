#!/usr/bin/env python3
from pathlib import Path
import yaml, re, sys
ROOT = Path(__file__).resolve().parents[2]; REG = ROOT/'04-Registry'
required = ['mechanism_id', 'mechanism_name', 'authority_acronym', 'status', 'filed_by', 'produced_by', 'production_continuity', 'domain', 'authority_classification', 'country', 'region', 'subregion', 'primary_postal_code', 'primary_address', 'primary_url', 'tax_id', 'registered_date', 'snapshot_date', 'last_reviewed_date', 'record_version', 'authorization_date', 'expiration_date', 'renewal_interval_years', 'funding_types', 'funding_concentration_max_pct', 'affected_party_categories', 'affected_population_estimate', 'non_consenting_population_estimate', 'entity_size', 'geographic_specificity', 'geographic_reach', 'aggregate_threshold_count', 'aggregate_threshold_window_days', 'aggregate_threshold_contestability', 'response_window_days', 'harm_categories_declared', 'algorithmic_decision_systems_used', 'dependency_count_type1', 'dependency_count_type2', 'dependency_count_type3', 'capture_risk_identified', 'disclosure_completeness_assertion', 'update_obligation_committed', 'discoverability_acknowledged', 'burden_of_proof_acknowledged', 'anti_weaponization_acknowledged']
errors=[]; warnings=[]; reviews=[]
seen_ids={}; seen_identity={}

# --- Legal-discipline screen vocabularies ---------------------------------
# These power an ADVISORY screen: every match is a REVIEW flag routed to a human,
# never a pass/fail on substance. This is deliberate. SCBP-09 §I limits the registry
# to validating structure, not narrative; a flag is consistent with that, an
# automated truth/attribution judgment is not. The lint surfaces candidates; a
# person decides. The only hard failure here is a missing PUBLIC SOURCES banner.
#
# EVENT terms are criminal-conduct words that are NOT ordinary function vocabulary.
# "fraud", "corruption", "scandal", and "money laundering"/AML are intentionally
# EXCLUDED: in finance and justice records they appear constantly as function terms
# (fraud-scoring, AML monitoring, anti-corruption unit) and would drown the signal.
# They remain a human-review concern, just not an auto-flag.
EVENT  = re.compile(r'\b(briber|bribe[ds]?|embezzl|racketeer|kickback|extort|misappropriat)', re.I)
# STATUS marks legal posture (adjudicated OR alleged). Its presence in a section
# means the matter is at least labelled; absence beside an EVENT term is the risk.
STATUS = re.compile(r'\b(alleg|adjudicat|pending|admitted|admission|denied|convict|guilty|consent (order|decree)|deferred prosecution|settle|sentenced|indict|charged?|civil money penalt|not adjudicated|never adjudicated)', re.I)
# A person indicator immediately preceding a Capitalized First+Last name.
PERSON   = re.compile(r'\b(former |Mr\.? |Ms\.? |Mrs\.? |Dr\.? |Speaker |Governor |Chair(?:man|woman|person)? |President |CEO |Justice |Judge |Senator |Representative |Commissioner |Sheriff |Mayor |executive |Director )([A-Z][a-z]+ [A-Z][a-z]+)')
CRIMINAL = re.compile(r'\b(convict|indict|pleaded|pled|guilty|briber|bribe|embezzl|racketeer|kickback|sentenc|extort)', re.I)
# Private (non-government) subject signals, matched on the mechanism_name only.
CORP_NAME = re.compile(r'\b(Inc\.?|LLC|L\.L\.C\.|Corp\.?|Corporation|Company|Bancorp|Holdings|LLP|National Association|N\.A\.)\b')
# Heightened-care domains (a disclosure question, distinct from defamation).
# Matched on the mechanism_name only and on precise subject terms — NOT on stray
# body text, where "custody"/"juvenile" are pervasive justice function-vocabulary
# (police custody, custodial detention, juvenile-court referral) and produce noise.
CARE = re.compile(r'(child protective|children and family|child welfare|child custody|family court|foster care|juvenile court|juvenile division|juvenile detention|juvenile justice|dependency court|\bDCFS\b|\bCPS\b)', re.I)

def split_sections(text):
    # Split the body into the preamble + each "SECTION n" block, so EVENT/STATUS
    # co-occurrence is judged within a section rather than across the whole file.
    return re.split(r'\n#+\s*SECTION\s+\d+', text)

def check(path):
    text=path.read_text(encoding='utf-8', errors='ignore')
    if not text.startswith('---'): errors.append((path.name,'missing YAML frontmatter')); return
    try: data=yaml.safe_load(text.split('---',2)[1]) or {}
    except Exception as e: errors.append((path.name,f'YAML parse error: {e}')); return
    for k in required:
        if k not in data: errors.append((path.name,f'missing YAML field: {k}'))
    # duplicate mechanism_id (the "two records both claim SCBP-REG-0001" failure)
    mid_full=str(data.get('mechanism_id',''))
    if mid_full and mid_full!='SCBP-REG-NNNN':
        if mid_full in seen_ids: errors.append((path.name,f'duplicate mechanism_id {mid_full} (also used by {seen_ids[mid_full]})'))
        else: seen_ids[mid_full]=path.name
    # possible duplicate authority (same identity filed under a different number)
    ident=(str(data.get('mechanism_name','')).strip().lower(),
           str(data.get('authority_acronym','')).strip().lower(),
           str(data.get('country','')), str(data.get('region','')), str(data.get('subregion','')))
    if ident[0] or ident[1]:
        if ident in seen_identity: warnings.append((path.name,f'possible duplicate authority — same name/acronym/location as {seen_identity[ident]}'))
        else: seen_identity[ident]=path.name
    m=re.match(r'SCBP-REG-(\d{4})-', path.name); mid=str(data.get('mechanism_id',''))
    if m and mid != f'SCBP-REG-{m.group(1)}': errors.append((path.name,f'filename ID {m.group(1)} does not match mechanism_id {mid}'))
    if data.get('filed_by')=='third_party' and data.get('status')!='PUBLIC_SOURCES': warnings.append((path.name,'third_party record should use status PUBLIC_SOURCES'))
    if data.get('filed_by')=='authority' and data.get('status')!='ACTIVE': warnings.append((path.name,'authority-filed record should use status ACTIVE'))
    # Banner is the one hard legal-discipline gate: a third_party record without it
    # is returned for correction (escalated from a warning).
    if data.get('filed_by')=='third_party' and 'PUBLIC SOURCES ONLY' not in text: errors.append((path.name,'third_party record missing PUBLIC SOURCES ONLY banner'))
    for n in range(1,14):
        if f'SECTION {n}' not in text: errors.append((path.name,f'missing SECTION {n}'))
    def rng(k,lo,hi):
        v=data.get(k)
        if isinstance(v,int) and not lo<=v<=hi: errors.append((path.name,f'{k}={v} outside {lo}-{hi}'))
    rng('renewal_interval_years',1,10); rng('response_window_days',7,90)

    # --- Legal-discipline screen (advisory REVIEW flags; never auto-pass) -----
    secs=split_sections(text)
    unqual=[i for i,s in enumerate(secs) if EVENT.search(s) and not STATUS.search(s)]
    if unqual:
        reviews.append((path.name,f'wrongdoing term with no legal-status marker in {len(unqual)} section(s) — verify the matter is correctly marked adjudicated vs alleged'))
    if any(PERSON.search(s) and CRIMINAL.search(s) for s in secs):
        reviews.append((path.name,'names an identifiable individual near wrongdoing terms — confirm naming is deliberate and adjudicated-vs-alleged status is correct'))
    funding=data.get('funding_types') or []
    if 'private_for_profit' in funding or CORP_NAME.search(str(data.get('mechanism_name',''))):
        reviews.append((path.name,'subject appears to be a private (non-government) entity — pre-publication read advised (strongest defamation standing); verify parent-vs-subsidiary attribution'))
    if CARE.search(str(data.get('mechanism_name',''))):
        reviews.append((path.name,'heightened-care domain (juvenile / child-welfare / family-court) — confirm public-source and aggregate only; confidential-records review'))

for p in sorted(REG.glob('SCBP-REG-*.md')): check(p)
print(f'Checked {len(list(REG.glob("SCBP-REG-*.md")))} records')
print(f'Errors: {len(errors)}')
for f,m in errors: print(f'ERROR {f}: {m}')
print(f'Warnings: {len(warnings)}')
for f,m in warnings: print(f'WARN {f}: {m}')
print(f'Reviews (legal-discipline screen — advisory, non-blocking): {len(reviews)}')
for f,m in reviews: print(f'REVIEW {f}: {m}')
if errors: sys.exit(1)
