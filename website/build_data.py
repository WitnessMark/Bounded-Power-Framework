"""Generate a fictional-only catalog from the framework's worked examples.
Usage: python3 build_data.py /path/to/Bounded-Power-Framework output-file
The catalog uses stable local aliases solely for navigation. It preserves actual
record IDs, versions, findings, card references, and evidence as published.
"""
import json, re, sys
from pathlib import Path
import yaml
from source_repo import BASE, COMMIT, HERE, REPOSITORY, Checkout, source_url as source

ALIASES=json.loads((HERE/'catalog-display-aliases.json').read_text())
CHECKOUT=Checkout(sys.argv[1])
DEST=Path(sys.argv[2])
read=CHECKOUT.read
def norm(t):
    return re.sub(r'\*\*|(?<!\*)\*(?!\*)','',str(t or '')).strip()
def text(v,default='UNKNOWN'):
    return str(v) if v is not None and v!='' else default
def rows(body):
    for line in body.splitlines():
        if not line.strip().startswith('|'):continue
        cells=[c.strip() for c in re.split(r'(?<!\\)\|',line.strip().strip('|'))]
        if all(re.fullmatch(r'[: -]+',c or '-') for c in cells):continue
        yield cells
def section(body,head):
    m=re.search(head,body,re.M|re.I)
    if not m:return ''
    v=body[m.end():]
    n=re.search(r'^#{1,3} ',v,re.M)
    return (v[:n.start()] if n else v).strip()
def bfield(body,n):
    m=re.search(r'^\*\*B'+str(n)+r'\.[^\n]*?\*\*[ \t]*(.*?)(?=^\*\*B\d+\.|^#{1,3} |\Z)',body,re.M|re.S)
    return m[1].strip() if m else ''
def parse(path):
    body=read(path)
    m=re.match(r'^---\s*\n(.*?)\n---\s*\n',body,re.S)
    if m:
        fm=yaml.safe_load(m[1]); body=body[m.end():]
    else:
        m=re.search(r'^## Technical details[^\n]*\n[\s\S]*?^\x60\x60\x60ya?ml[^\n]*\n(.*?)\n\x60\x60\x60\s*\Z',body,re.M|re.S)
        if not m:raise ValueError(f'No record metadata: {path}')
        fm=yaml.safe_load(m[1]);body=body[:m.start()]
    if not isinstance(fm,dict) or fm.get('example') is not True or 'WORKED EXAMPLE' not in body:
        raise ValueError(f'Non-fictional record refused: {path}')
    if path.endswith('-PRIVATE.md') or re.search(r'FULL COPY|PRIVATE FULL COPY',body,re.I):
        raise ValueError(f'Restricted example refused: {path}')
    return fm,body,path
def latest(items,field,version):
    out={}
    for item in items:
        fm=item[0];rid=fm[field];v=fm.get(version,1)
        if rid in out and out[rid][0].get(version,1)==v:raise ValueError(f'Duplicate {rid} version {v}')
        if rid not in out or v>out[rid][0].get(version,1):out[rid]=item
    return out
def kind(fm):
    return fm.get('form',{}).get('name')
vocab=yaml.safe_load(read('02-Forms/VOCAB.yml'))
entries=[parse(p) for p in sorted(CHECKOUT.files) if re.match(r'^03-Examples/(?:[^/]+/)*SCBP-(REG|WR|RSP|ST)-[^/]+\.md$',p)]
registrations=[item for item in entries if 'record_id' in item[0] and 'powers' in item[0] and 'report_id' not in item[0] and 'trigger_id' not in item[0] and 'response_id' not in item[0]]
combined_or_card=[item for item in registrations if kind(item[0])!='power_evaluation']
cards=[]
for rid,(fm,body,path) in sorted(latest(combined_or_card,'record_id','record_version').items()):
    inst=dict(fm['institution'])
    alias=ALIASES[rid]
    cls=fm.get('classification') or {}
    sec=cls.get('sector',vocab['sector_from_institution_type'].get(inst['type'],'UNK'))
    fun=cls.get('function',alias['browse_function'])
    if sec not in vocab['card_sector'] or fun not in vocab['card_function']:raise ValueError(f'Invalid browse classification {rid}')
    inst.update(sector=sec,function=fun)
    cards.append(dict(card_id=alias['alias'],record_id=rid,card_version=fm.get('record_version',1),kind='example',
        classification_status='Recorded classification' if cls else 'Illustrative browse classification; original combined record has no call number',
        call_number=cls.get('call_number',f'{sec}-{fun}-BPF-NNNN'),
        institution=inst,powers=[{k:p[k] for k in ('power_id','short_name','category')} for p in fm['powers']],
        updated=text(fm.get('prepared_date')),source=source(path),legacy=kind(fm)!='registration_card'))
cards.sort(key=lambda r:r['card_id'])
by_record={c['record_id']:c for c in cards}
assert len(cards)==len(by_record)==len(ALIASES)
requirement_keys=['authorization','maximum_term','harm_thresholds','stop_paths','ending_plan','remedy','data_limits','visibility','floors','evasion']
def evaluation(fm,body,path,p,card):
    pid=p['power_id']
    m=re.search(r'^## Power '+re.escape(pid)+r'\b[^\n]*\n(.*?)(?=^## |\Z)',body,re.M|re.S)
    if not m:raise ValueError(f'Missing {pid} section in {path}')
    block=m[1]
    b4=bfield(block,4); b5=bfield(block,5); b6=bfield(block,6)
    observations={}
    for rr in rows(b4):
        if len(rr)>=4:
            key=norm(rr[0]).lower().replace(' ','_')
            if key in requirement_keys:observations[key]=norm(rr[2])
    requirements={k:dict(observed=observations.get(k,'Not extracted; see the original record.'),finding=p.get('findings',{}).get(k,'UNKNOWN')) for k in requirement_keys}
    stop_paths=[]
    for rr in rows(b5):
        if len(rr)>=6 and re.fullmatch(r'\d+',rr[0]):
            stop_paths.append(dict(path=norm(rr[1]),reach=norm(rr[2]),held_by=norm(rr[3]),holder_independence=norm(rr[4]),source=norm(rr[5])))
    stopline=re.search(r'^Statement:.*?(?:—|–)\s*(.+)',b5,re.M)
    stoptext=norm(stopline[1]) if stopline else 'Not stated in a separate whole-power statement; see recorded paths.'
    b5text='\n'.join(ln for ln in b5.splitlines() if not ln.lstrip().startswith('|') and not ln.startswith('Statement:')).strip()
    floors=[]
    for rr in rows(b6):
        if len(rr)>=4 and norm(rr[0]).lower()!='floor':
            floors.append(dict(floor=norm(rr[0]),answer=norm(rr[2]),source=norm(rr[3])))
    sources=[]
    for rr in rows(section(body,r'^## PART C[^\n]*\n')):
        if len(rr)>=7 and re.fullmatch(r'S\d+',rr[0]):
            sources.append(dict(id=rr[0],kind=rr[1],title=norm(rr[2]),link=rr[3],where=norm(rr[4]),quote=rr[5],verified=rr[6]))
    combined=kind(fm)!='power_evaluation'
    eid=card['card_id']+'-'+pid+'-E1' if combined else fm['record_id']
    version_note=section(body,r'^## What changed from version \d+[^\n]*\n')
    return dict(evaluation_id=eid,evaluation_version=fm.get('record_version',1),card_id=card['card_id'],power_id=pid,
        source_record_id=fm['record_id'],source=source(path),legacy=combined,card_version=fm.get('card_ref',{}).get('record_version',fm.get('record_version',1)),
        power_short_name=p['short_name'],check_status=fm.get('checks',{}).get('status','historical; check status not stated'),core_requirements=fm['core_requirements'],
        prepared_date=text(fm.get('prepared_date')),prepared_by=fm.get('prepared_by','UNKNOWN'),what_it_can_do=norm(bfield(block,1)) or 'See original record.',
        who_and_where=norm(bfield(block,2)) or 'See original record.',requirements=requirements,stop_paths=stop_paths,
        stop_note=norm(b5text),whole_power_stop=stoptext,floors=floors,sources=sources,version_note=norm(version_note))
evaluations=[]
for fm,body,path in registrations:
    if kind(fm)=='registration_card':continue
    crid=fm.get('card_ref',{}).get('record_id',fm['record_id'])
    for p in fm['powers']:
        evaluations.append(evaluation(fm,body,path,p,by_record[crid]))
evaluations.sort(key=lambda e:(e['card_id'],e['power_id'],e['evaluation_version']))

notices=[]
for fm,body,path in entries:
    if 'report_id' not in fm:continue
    card=by_record.get(fm.get('record_id'))
    pid=fm.get('power_id','UNKNOWN')
    if card and pid!='UNKNOWN' and pid not in {p['power_id'] for p in card['powers']}:raise ValueError(f'Invalid linked power {path}')
    own=section(body,r'^## What happened[^\n]*\n')
    if not own:own=section(body,r'^## (?:1\. )?(?:What happened|Account|What I saw)[^\n]*\n')
    notices.append(dict(notice_id=fm['report_id'],card_id=card['card_id'] if card else None,record_id=fm.get('record_id','NONE'),
        power_id=pid,report_kinds=[fm.get('report_type','witness statement')],
        event_date=text(fm.get('incident_date')),notice_date=text(fm.get('filed_date')),institution_name=fm.get('institution_name','UNKNOWN'),
        account=own,source=source(path)))
responses=[]
for fm,body,path in entries:
    if 'response_id' not in fm:continue
    rt=fm['response_to']; card=by_record.get(rt['record_id'])
    if not card:raise ValueError(f'Unknown response target {path}')
    summary=section(body,r'^## 1\. Summary[^\n]*\n')
    # Display under power only when the response explicitly identifies it; never split or count an answer twice.
    pids=sorted(set(re.findall(r'\bP\d+\b',summary)) & {p['power_id'] for p in card['powers']})
    responses.append(dict(response_id=fm['response_id'],card_id=card['card_id'],power_ids=pids,
        record_id=rt['record_id'],record_version=rt['record_version'],response_type=fm['response_type'],responder_role=fm['responder_role'],
        filed_date=text(fm.get('filed_date')),summary=norm(summary),source=source(path)))
triggers=[]
for fm,body,path in entries:
    if 'trigger_id' not in fm:continue
    card=by_record.get(fm.get('record_id'))
    if not card:raise ValueError(f'Unknown trigger target {path}')
    triggers.append(dict(trigger_id=fm['trigger_id'],card_id=card['card_id'],power_id=fm['power_id'],card_version=fm['card_version'],
        mode=fm['mode'],recorded_date=text(fm.get('recorded_date')),check_result=fm['check_result'],operation_status=fm['operation_status'],
        disposition=fm['disposition'],condition=norm(section(body,r'^### A\. Condition and operation[^\n]*\n')),
        route=norm(section(body,r'^### B\. Route and times[^\n]*\n')),outcome=norm(section(body,r'^### C\. Independent check and disposition[^\n]*\n')),source=source(path)))
assert len(cards)==34 and sum(len(c['powers']) for c in cards)==91
assert len(evaluations)==92 and len(notices)==8 and len(responses)==3 and len(triggers)==2
assert sum(kind(fm)=='power_evaluation' for fm,_,_ in entries)==1
assert all(r['source'].startswith(BASE) for r in cards+evaluations+notices+responses+triggers)
assert len([n for n in notices if n['card_id'] and n['power_id']!='UNKNOWN'])==4
# No live intake or personal data. Exact public file references remain accessible.
data=dict(cards=cards,evaluations=evaluations,notices=notices,responses=responses,triggers=triggers,
          commit=COMMIT,repository=REPOSITORY,source='Fictional worked examples; each record keeps its own version stamps')
DEST.write_text('window.WM_DATA = '+json.dumps(data,ensure_ascii=True,separators=(',',':'),default=str)+';\n',encoding='utf-8')
print(f"{len(cards)} institutions, {sum(len(c['powers']) for c in cards)} powers, {len(evaluations)} per-power record versions, {len(notices)} reports, {len(responses)} responses, {len(triggers)} diagnostic triggers")
