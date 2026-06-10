#!/usr/bin/env python3
"""
registry_extractor.py — Bounded Power Framework registry cross-reference + QA tool.
RERUNNABLE. Re-reads every SCBP-REG-*.md, rebuilds the typed dependency graph
(from each record's Section 6), validates each record, prints a report, and writes
edges.json + qa_report.md. Re-run any time the registry changes.

Usage: python3 registry_extractor.py [REGISTRY_DIR] [OUTPUT_DIR]
"""
import re, glob, os, json, sys
from collections import defaultdict, Counter

_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(_ROOT, "04-Registry")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(_ROOT, "05-Reference", "Tools")

def parse_yaml(t):
    if not t.startswith("---"): return {}
    d, key = {}, None
    for ln in t.split("---", 2)[1].splitlines():
        m = re.match(r"^([a-z_]+):(.*)$", ln)
        if m: key = m.group(1); d[key] = m.group(2).strip()
        elif ln.strip().startswith("- ") and key:
            d.setdefault(key + "__list", []).append(ln.strip()[2:].strip())
    return d

recs = {}
for fp in sorted(glob.glob(os.path.join(REG, "SCBP-REG-*.md"))):
    t = open(fp, encoding="utf-8", errors="ignore").read(); fn = os.path.basename(fp)
    m = re.match(r"SCBP-REG-(\d+)-(.+)\.md", fn)
    rid, acro = (m.group(1), m.group(2)) if m else (fn, "")
    recs[rid] = dict(file=fn, id=rid, acro=acro, text=t, yaml=parse_yaml(t), bytes=len(t.encode()))
ALL = sorted(recs); N = len(recs); allids = set(recs)

# ---- alias map for cross-reference resolution ----
alias = {}
def add(a, rid):
    a = a.lower().strip()
    if len(a) >= 3: alias.setdefault(a, rid)
for rid, r in recs.items():
    nm = r["yaml"].get("mechanism_name", "").strip('"')
    if nm: add(nm, rid)
    if len(r["acro"].split("-")[0]) >= 4: add(r["acro"].split("-")[0], rid)
for rid, names in {"0029":["board of elections","cuyahoga county board of elections"],
 "0048":["ohio general assembly","general assembly"],"0047":["office of the governor","governor of ohio"],
 "0049":["supreme court of ohio","ohio supreme court"],"0034":["court of common pleas"],
 "0019":["cleveland municipal court"],"0009":["shaker heights municipal court"],
 "0033":["cuyahoga county prosecutor"],"0032":["cuyahoga county sheriff"],
 "0050":["ohio attorney general","attorney general"]}.items():
    if rid in recs:
        for nme in names: add(nme, rid)

# ---- Section 6 typed edges ----
def section(t,a,b): m=re.search(rf"SECTION {a}\b.*?(?=SECTION {b}\b|\Z)",t,re.S|re.I); return m.group(0) if m else ""
def sub(s,lo): m=re.search(rf"6\.{lo}\b.*?(?=6\.{lo+1}\b|\Z)",s,re.S); return m.group(0) if m else ""
edges=[]
for rid,r in recs.items():
    s6=section(r["text"],6,7); own={a for a,x in alias.items() if x==rid}
    for lo,tn in {1:"type1",2:"type2",3:"type3"}.items():
        blk=sub(s6,lo).lower()
        for a,tgt in alias.items():
            if tgt==rid or a in own: continue
            if re.search(r"(?<![a-z])"+re.escape(a)+r"(?![a-z])",blk): edges.append((rid,tgt,tn))
edges=sorted(set(edges))
indeg=Counter(d for _,d,_ in edges); outdeg=Counter(s for s,_,_ in edges)
es={(s,d) for s,d,_ in edges}
cyc=sorted({tuple(sorted((s,d))) for s,d in es if (d,s) in es and s!=d})
oin=[r for r in ALL if indeg[r]==0]; oout=[r for r in ALL if outdeg[r]==0]

# ---- QA validation ----
BANDS=[(0,1000,3,10),(1000,100000,5,25),(100000,1000000,10,50),(1000000,10**8,25,250),(10**8,10**12,100,1000)]
iss=defaultdict(list); fl=lambda s,r,m: iss[s].append((r,m))
sid={}
for rid,r in recs.items():
    y=r["yaml"]; t=r["text"]; low=t.lower()
    if r["bytes"]<2000: fl("ERROR",rid,f"near-empty ({r['bytes']}b) — possible ghost")
    yid=y.get("mechanism_id","")
    if yid and not yid.endswith(rid): fl("ERROR",rid,f"filename id {rid} != yaml {yid}")
    if yid in sid: fl("ERROR",rid,f"duplicate id with {sid[yid]}")
    sid[yid]=rid
    st=y.get("status",""); fb=y.get("filed_by",""); cls=y.get("authority_classification","")
    if fb=="third_party" and st!="PUBLIC_SOURCES": fl("WARN",rid,f"third_party but status {st}")
    if fb=="authority" and st!="ACTIVE": fl("WARN",rid,f"authority but status {st}")
    if st=="PUBLIC_SOURCES" and "public sources only" not in low: fl("WARN",rid,"no PUBLIC SOURCES banner")
    sp=len(re.findall(r"stop path\s+\d",t,re.I))
    if sp<3: fl("ERROR",rid,f"{sp} stop paths (<3 floor)")
    if cls in ("indirect","both") and not re.search(r"3\.5\b.{0,80}(indirect|influence)",t,re.S):
        if re.search(r"3\.5\b.{0,40}not applicable",t,re.S|re.I): fl("WARN",rid,"indirect/both but §3.5 = N/A (floor)")
    def gi(k): v=y.get(k,""); return int(v) if re.fullmatch(r"\d+",v or "") else None
    rw=gi("response_window_days");  ri=gi("renewal_interval_years")
    if rw is not None and not 7<=rw<=90: fl("WARN",rid,f"response_window {rw} ∉ 7-90")
    if ri is not None and not 1<=ri<=10: fl("WARN",rid,f"renewal {ri} ∉ 1-10")
    pop=gi("non_consenting_population_estimate"); cnt=gi("aggregate_threshold_count"); win=gi("aggregate_threshold_window_days")
    if y.get("non_consenting_population_estimate")=="UNKNOWN":
        fl("INFO",rid,f"non_consenting pop UNKNOWN — blocks §10.7 band check ({cls})")
    if pop is not None and cnt is not None and win==90:
        for lo,hi,mn,mx in BANDS:
            if lo<=pop<hi:
                if not mn<=cnt<=mx: fl("WARN",rid,f"trigger {cnt}/90d ∉ band[{mn}-{mx}] for pop {pop}")
                break
    for ref in set(re.findall(r"(?:SCBP-)?REG-0*(\d{1,4})",t)):
        rr=ref.zfill(4)
        if rr!=rid and rr not in allids: fl("INFO",rid,f"cites REG-{rr} (no file)")

# ---- report ----
def block():
    L=[]
    L.append(f"# Registry QA + cross-reference report  ({N} records, {len(edges)} typed edges)\n")
    L.append("## Top chokepoints (in-degree = records that depend on this node)")
    for rid,c in indeg.most_common(8):
        L.append(f"- {c:>2}  `{recs[rid]['file']}`  {recs[rid]['yaml'].get('mechanism_name','').strip(chr(34))}")
    L.append(f"\n## Mutual-dependency cycles ({len(cyc)})")
    for a,b in cyc: L.append(f"- {recs[a]['acro']} ↔ {recs[b]['acro']}")
    L.append(f"\n## Issues — {len(iss['ERROR'])} errors / {len(iss['WARN'])} warnings / {len(iss['INFO'])} info")
    for sev in ("ERROR","WARN","INFO"):
        for rid,m in iss[sev]: L.append(f"- [{sev}] {recs[rid]['acro']}: {m}")
    return "\n".join(L)
rep=block(); print(rep)
os.makedirs(OUT,exist_ok=True)
json.dump([{"src":s,"dst":d,"type":ty} for s,d,ty in edges],open(os.path.join(OUT,"edges.json"),"w"),indent=1)
open(os.path.join(OUT,"qa_report.md"),"w").write(rep)
print(f"\n[wrote edges.json ({len(edges)} edges) and qa_report.md to {OUT}]")
