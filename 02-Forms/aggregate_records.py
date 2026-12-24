#!/usr/bin/env python3
"""Read-only, fictional-only aggregation of canonical worked examples."""
import argparse
from collections import Counter, defaultdict
from datetime import date, timedelta
import hashlib
import json
from pathlib import Path
import re
import yaml
from validate_record import split_front_matter, split_trailing_block, record_kind, FULL_COPY_RE

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RULES = "v1 (2026-12-23)"
FINDINGS = ("authorization", "maximum_term", "harm_thresholds", "stop_paths", "ending_plan",
            "remedy", "data_limits", "visibility", "floors", "evasion")
VALUES = ("conforming", "not_conforming", "not_demonstrated", "not_applicable")

def day(value):
    try:
        return date.fromisoformat(str(value))
    except (ValueError, TypeError):
        return None

def latest(rows, id_field, version_field, date_field, as_of):
    """Snapshot by document date; immutable version chains, never count revisions."""
    seen = set()
    by_id = {}
    for row in rows:
        known = day(row.get(date_field))
        if known is None:
            raise ValueError(f"missing or invalid snapshot date for {id_field}")
        if known > as_of:
            continue
        rid, v = row[id_field], row.get(version_field, 1)
        if type(v) is not int or v < 1 or (rid, v) in seen:
            raise ValueError(f"duplicate or invalid version of {rid}")
        seen.add((rid,v))
        if rid not in by_id or by_id[rid].get(version_field, 1) < v:
            by_id[rid] = row
    # An absent predecessor makes a historical snapshot unreliable.
    for rid, row in by_id.items():
        if any((rid,v) not in seen for v in range(1,row.get(version_field,1)+1)):
            raise ValueError(f"incomplete version chain for {rid}")
    return by_id, len(seen)

def load_examples():
    entries, manifest = [], []
    for p in sorted((ROOT/"03-Examples").rglob("SCBP-*.md")):
        if not re.match(r"SCBP-(REG|WR|RSP|ST)-", p.name):
            continue
        data = p.read_bytes()
        text = data.decode("utf-8")
        fm, _ = split_front_matter(re.sub(r"^(>.*\n|\s*\n)+", "", text))
        if fm is None:
            fm, _ = split_trailing_block(text)
        row = yaml.safe_load(fm) if fm else None
        if not isinstance(row,dict) or row.get("example") is not True or FULL_COPY_RE.search(text) or p.name.endswith("-PRIVATE.md"):
            raise ValueError(f"refusing non-example or private input: {p.name}")
        entries.append(row)
        manifest.append({"file": p.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(data).hexdigest()})
    return entries, manifest

def correspondence_clock(sent, responses, as_of):
    """Synthetic delivery metadata only; exact versions, recorded deadlines.
    No assumed delivery, and a response is not a disposition."""
    output = Counter()
    for s in sent:
        delivery, due = day(s.get("delivered_date")), day(s.get("response_due"))
        if not s.get("verified_delivery") or not delivery or not due or due < delivery:
            output["delivery_or_window_not_established"] += 1
            continue
        if delivery > as_of:
            continue
        dates = [day(r["filed_date"]) for r in responses
                 if r.get("response_to") == s["response_to"] and r.get("authorized_by_institution") in ("yes", True)]
        answers = [d for d in dates if d and delivery <= d <= as_of]
        if answers:
            output["answered_in_time" if min(answers) <= due else "answered_late"] += 1
        else:
            output["waiting" if as_of <= due else "no_documented_response"] += 1
    return dict(sorted(output.items()))

def edition_key(row):
    identity = row.get("core_requirements") or {}
    # A label can be reused across the development and public baselines.
    # Preserve the date even when the version alone looks identical.
    return f"{identity.get('version', 'UNKNOWN')} ({identity.get('date', 'UNKNOWN')})"


def compute(rows, as_of, sector_map, sent=(), window_days=90):
    if window_days < 1:
        raise ValueError("window must be positive")
    cards, cv = latest([x for x in rows if "record_id" in x and "report_id" not in x
                       and "response_id" not in x and "trigger_id" not in x
                       and record_kind(x) != "power_evaluation"],
                       "record_id","record_version","prepared_date",as_of)
    evaluations, ev = latest([x for x in rows if record_kind(x)=="power_evaluation"],
                             "record_id","record_version","prepared_date",as_of)
    reports, rv = latest([x for x in rows if "report_id" in x],
                         "report_id","report_version","filed_date",as_of)
    responses, rspv = latest([x for x in rows if "response_id" in x],
                            "response_id","response_version","filed_date",as_of)
    triggers, tv = latest([x for x in rows if "trigger_id" in x],
                          "trigger_id","trigger_version","recorded_date",as_of)
    powers = {(rid,p["power_id"]):p for rid,c in cards.items() for p in c.get("powers",[])}
    # Track current independent evaluation chains vs legacy combined per-power observations.
    assessments = defaultdict(list)
    legacy_count = 0
    for rid,c in cards.items():
        if record_kind(c) != "registration_card":
            for p in c.get("powers",[]):
                legacy_count += 1
                edition = edition_key(c)
                assessments[((rid,p["power_id"]),edition)].append(p.get("findings",{}))
    historical_evals = 0
    for e in evaluations.values():
        ref = e["card_ref"]
        rid = ref["record_id"]
        p = e["powers"][0]
        key = (rid,p["power_id"])
        if rid not in cards or cards[rid]["record_version"] != ref["record_version"] or key not in powers:
            historical_evals += 1
            continue
        edition=edition_key(e)
        assessments[(key,edition)].append(p.get("findings",{}))
    editions = sorted({edition for _,edition in assessments})
    def by_edition(keys):
        findings = {}
        for edition in editions:
            buckets = {q:Counter() for q in FINDINGS}
            for key in keys:
                items=assessments.get((key,edition),[])
                for q in FINDINGS:
                    v={a.get(q,"missing") for a in items}
                    k="not_evaluated" if not items else "mixed" if len(v)>1 else next(iter(v))
                    if k not in VALUES+("not_evaluated","mixed","missing"):
                        k="missing"
                    buckets[q][k] += 1
            findings[edition] = {q:dict(sorted(c.items())) for q,c in buckets.items()}
        return findings

    findings = by_edition(powers)
    grouped = {}
    for field, key_fn in {
        "sector":lambda k: cards[k[0]].get("classification",{}).get("sector",sector_map.get(cards[k[0]].get("institution",{}).get("type"),"UNK")),
        "function":lambda k: cards[k[0]].get("classification",{}).get("function","UNK"),
        "power_category":lambda k: powers[k].get("category","UNKNOWN"),
    }.items():
        groups=defaultdict(list)
        for k in powers: groups[key_fn(k)].append(k)
        grouped[field]={name:{"powers":len(keys),"findings_by_core_edition":by_edition(keys)}
                        for name,keys in sorted(groups.items())}
    # A report may have a date of occurrence and a different date of filing.
    start=as_of-timedelta(days=window_days-1)
    linked, event_window, filing_window, event_unknown = 0,0,0,0
    report_kinds=Counter()
    power_reports={}
    for r in reports.values():
        key=(r.get("record_id"),r.get("power_id"))
        event=day(r.get("incident_date"))
        filed=day(r.get("filed_date"))
        if key in powers:
            linked+=1
            bucket=power_reports.setdefault(key,{"total":0,"filed_in_window":0,"event_in_window":0,"event_date_unknown":0})
            bucket["total"]+=1
            bucket["filed_in_window"]+=int(start<=filed<=as_of)
            bucket["event_in_window"]+=int(event is not None and start<=event<=as_of)
            bucket["event_date_unknown"]+=int(event is None)
        if event is None:
            event_unknown+=1
        elif start<=event<=as_of:
            event_window+=1
        if start<=day(r["filed_date"])<=as_of:
            filing_window+=1
        kinds=r.get("report_kinds") or [r.get("report_type") or "unclassified"]
        for k in set(kinds): report_kinds[k]+=1
    sectors=Counter()
    functions=Counter()
    for c in cards.values():
        classification=c.get("classification",{})
        sectors[classification.get("sector",sector_map.get(c.get("institution",{}).get("type"),"UNK"))]+=1
        functions[classification.get("function","UNK")]+=1
    # Death of an input is not evidence a real operation stopped. Count only explicit statuses.
    return {"rules_version":RULES,"as_of":as_of.isoformat(),"scope":"fictional worked examples only",
            "institutions":len(cards),"institution_record_versions":cv,"powers":len(powers),
            "powers_with_any_current_assessment":len({key for key,_ in assessments}),
            "split_evaluations":len(evaluations),"split_evaluation_versions":ev,
            "historical_or_unmatched_evaluations":historical_evals,
            "legacy_combined_power_assessments":legacy_count,
            "institutions_by_sector":dict(sorted(sectors.items())),
            "institutions_by_function":dict(sorted(functions.items())),
            "findings_by_core_edition":findings,
            "findings_grouped":grouped,
            "witness_reports":{"total":len(reports),"versions":rv,"linked_to_current_power":linked,
               "unlinked_or_historical":len(reports)-linked,"window_days":window_days,
               "filed_in_window":filing_window,"event_in_window":event_window,
               "event_date_unknown":event_unknown,"by_kind":dict(sorted(report_kinds.items())),
               "by_power":[{"card_id":k[0],"power_id":k[1],**v} for k,v in sorted(power_reports.items())]},
            "authority_responses":{"total":len(responses),
               "by_type":dict(sorted(Counter(x.get("response_type","UNKNOWN") for x in responses.values()).items()))},
            "correspondence_clock":correspondence_clock(sent,responses.values(),as_of),
            "stop_triggers":{"total":len(triggers),"by_check":dict(sorted(Counter(x.get("check_result","UNKNOWN") for x in triggers.values()).items())),
                "by_disposition":dict(sorted(Counter(x.get("disposition","UNKNOWN") for x in triggers.values()).items()))},
            "verified_incidents":None,"distinct_people":None,"activity_denominator":None,"determined_patterns":None}

def render(d):
    out=["# Aggregate example report","","*Fictional records only. Not findings about actual institutions.*","",
         f"Snapshot: {d['as_of']}; counting rules {d['rules_version']}. Dates are the examples' stated document dates, not actual registry receipt dates.",
         "", "| Measure | Count |","|---|---:|"]
    for label,k in [("Institution records (latest per ID)","institutions"),("Institution record versions","institution_record_versions"),
                    ("Distinct current powers","powers"),("Powers with a current assessment","powers_with_any_current_assessment"),
                    ("Separate Power Evaluations","split_evaluations"),("Separate evaluation versions","split_evaluation_versions"),
                    ("Evaluations referring to earlier or unavailable card versions","historical_or_unmatched_evaluations"),
                    ("Legacy combined per-power assessments","legacy_combined_power_assessments")]:
        out.append(f"| {label} | {d[k]} |")
    out += ["","## Findings by Core Requirements edition","",
            "One count per power per edition and question. Mixed means current evaluations disagree. Missing and not evaluated are not failures. No finding is inferred from a report or response.",""]
    cols=VALUES+("mixed","missing","not_evaluated")
    for edition,qs in d["findings_by_core_edition"].items():
        out += [f"### {edition}","","| Question | "+" | ".join(x.replace("_"," ") for x in cols)+" |",
                "|---|"+"---:|"*len(cols)]
        for q,counts in qs.items():
            out.append("| "+q.replace("_"," ")+" | "+" | ".join(str(counts.get(c,0)) for c in cols)+" |")
        out.append("")
    wr=d["witness_reports"]
    out += ["## Report and response counts","",
            f"- Witness reports: {wr['total']} (linked to a current power: {wr['linked_to_current_power']}; unlinked or historical: {wr['unlinked_or_historical']}).",
            f"- Reports filed in the last {wr['window_days']} days: {wr['filed_in_window']}; reported event dates in that window: {wr['event_in_window']}; unknown event date: {wr['event_date_unknown']}.",
            f"- Authority responses: {d['authority_responses']['total']}.",
            f"- Stop trigger records: {d['stop_triggers']['total']}.",
            "- No verified delivery records are available in the canonical examples; no silence or response time is inferred.",
            "- Verified incidents, distinct people, eligible petition participants, activity rates and independent pattern determinations are not established.","",
            "Reproduce with `python3 02-Forms/aggregate_records.py --as-of "+d["as_of"]+"`. Add `--json` for the full counts and input manifest.",
            ""]
    out += ["## Fictional reports linked to current powers","","| Power | Reports | Filed in window | Event in window |","|---|---:|---:|---:|"]
    for row in wr["by_power"]:
        out.append(f"| {row['card_id']} {row['power_id']} | {row['total']} | {row['filed_in_window']} | {row['event_in_window']} |")
    out += ["","Absence of a linked report is not evidence that no concern exists. JSON includes finding coverage grouped by sector, function and power category. Older combined examples have no function classification, recorded as UNK.",""]
    return "\n".join(out)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--as-of",required=True,type=date.fromisoformat)
    ap.add_argument("--json",action="store_true")
    args=ap.parse_args()
    rows,manifest=load_examples()
    vocab=yaml.safe_load((HERE/"VOCAB.yml").read_text())
    d=compute(rows,args.as_of,vocab["sector_from_institution_type"])
    d["input_manifest"]=manifest
    print(json.dumps(d,indent=2,sort_keys=True) if args.json else render(d),end="\n" if args.json else "")
if __name__=="__main__":
    main()
