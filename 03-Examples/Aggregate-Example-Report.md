# Aggregate example report

*Fictional records only. Not findings about actual institutions.*

Snapshot: 2026-12-23; counting rules v1 (2026-12-23). Dates are the examples' stated document dates, not actual registry receipt dates.

| Measure | Count |
|---|---:|
| Institution records (latest per ID) | 34 |
| Institution record versions | 35 |
| Distinct current powers | 91 |
| Powers with a current assessment | 89 |
| Separate Power Evaluations | 1 |
| Separate evaluation versions | 1 |
| Evaluations referring to earlier or unavailable card versions | 0 |
| Legacy combined per-power assessments | 88 |

## Findings by Core Requirements edition

One count per power per edition and question. Mixed means current evaluations disagree. Missing and not evaluated are not failures. No finding is inferred from a report or response.

### v1 (2026-11-05)

| Question | conforming | not conforming | not demonstrated | not applicable | mixed | missing | not evaluated |
|---|---:|---:|---:|---:|---:|---:|---:|
| authorization | 7 | 76 | 3 | 2 | 0 | 0 | 3 |
| maximum term | 13 | 73 | 0 | 2 | 0 | 0 | 3 |
| harm thresholds | 7 | 79 | 0 | 2 | 0 | 0 | 3 |
| stop paths | 7 | 64 | 15 | 2 | 0 | 0 | 3 |
| ending plan | 12 | 61 | 13 | 2 | 0 | 0 | 3 |
| remedy | 8 | 61 | 17 | 2 | 0 | 0 | 3 |
| data limits | 7 | 29 | 42 | 10 | 0 | 0 | 3 |
| visibility | 53 | 20 | 13 | 2 | 0 | 0 | 3 |
| floors | 6 | 60 | 19 | 3 | 0 | 0 | 3 |
| evasion | 28 | 23 | 29 | 8 | 0 | 0 | 3 |

### v1.2.3 (2026-12-20)

| Question | conforming | not conforming | not demonstrated | not applicable | mixed | missing | not evaluated |
|---|---:|---:|---:|---:|---:|---:|---:|
| authorization | 0 | 0 | 1 | 0 | 0 | 0 | 90 |
| maximum term | 0 | 0 | 1 | 0 | 0 | 0 | 90 |
| harm thresholds | 0 | 1 | 0 | 0 | 0 | 0 | 90 |
| stop paths | 0 | 0 | 1 | 0 | 0 | 0 | 90 |
| ending plan | 0 | 0 | 1 | 0 | 0 | 0 | 90 |
| remedy | 0 | 0 | 1 | 0 | 0 | 0 | 90 |
| data limits | 0 | 0 | 1 | 0 | 0 | 0 | 90 |
| visibility | 0 | 1 | 0 | 0 | 0 | 0 | 90 |
| floors | 0 | 0 | 1 | 0 | 0 | 0 | 90 |
| evasion | 0 | 0 | 1 | 0 | 0 | 0 | 90 |

## Report and response counts

- Witness reports: 8 (linked to a current power: 4; unlinked or historical: 4).
- Reports filed in the last 90 days: 8; reported event dates in that window: 5; unknown event date: 0.
- Authority responses: 3.
- Stop trigger records: 2.
- No verified delivery records are available in the canonical examples; no silence or response time is inferred.
- Verified incidents, distinct people, eligible petition participants, activity rates and independent pattern determinations are not established.

Reproduce with `python3 02-Forms/aggregate_records.py --as-of 2026-12-23`. Add `--json` for the full counts and input manifest.

## Fictional reports linked to current powers

| Power | Reports | Filed in window | Event in window |
|---|---:|---:|---:|
| SCBP-REG-EXAMPLE-CITY-WATER-UTILITY P2 | 1 | 1 | 0 |
| SCBP-REG-EXAMPLE-PROPERTY-INSURER P2 | 2 | 2 | 2 |
| SCBP-REG-EXAMPLE-TOWN-LIBRARY P3 | 1 | 1 | 1 |

Absence of a linked report is not evidence that no concern exists. JSON includes finding coverage grouped by sector, function and power category. Older combined examples have no function classification, recorded as UNK.
