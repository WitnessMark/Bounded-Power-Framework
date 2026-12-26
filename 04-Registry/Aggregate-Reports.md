# Aggregate reports

*Proposed registry practice · 2026-12-22 · No operating public registry.*

One record can describe a power. A collection of records can show where a pattern appears. A report across the register makes those patterns visible without treating a count as a verdict.

## What to count

| Measure | Unit and denominator |
|---|---|
| Institutions | One accepted card ID per distinct holder. The latest version visible at the snapshot date counts once. Legacy combined records remain distinct historical records until identity reconciliation. |
| Powers | One stable (card ID, power ID). Do not multiply a power by counting evaluations or versions. A card with no established powers remains a card. |
| Evaluations | Distinct evaluation IDs, with versions counted separately as history. Compare only the latest eligible version of each evaluation, pinned to the exact card version. Older-card evaluations remain historical. |
| Findings | Per distinct power, per Core Requirements edition and question. Different evaluations may disagree. Show disagreement, not demonstrated, not evaluated, not applicable and missing evidence separately. Never select the harsher finding or convert missing evidence into a violation. The denominator is visible, with coverage. |
| Witness reports | Distinct stable report IDs, not copies or revisions, with separate event and receipt/filing periods. Unlinked reports still count. Categories may overlap. A report is not an incident determined to have occurred or a distinct person. |
| Stop triggers | Distinct trigger-record IDs. Show basis, independent check result and actual disposition separately (7.5); unknown is not a stopped operation. Do not disclose witness identity. |
| Responses | Count distinct response IDs matched to the exact record version. A response does not alter a finding or establish a resolution. Record actual correspondence only where delivery is evidenced; silence does not prove wrongdoing. |
| Trends | Compare like editions, periods, scope, activity denominators and coverage. No rate if the comparable activity count is unknown. |

The registry can eventually report across sectors, powers, functions, broad jurisdictions and periods. Publish the snapshot date, coverage and selection rules, source edition, input manifest and counting-rule version. An independent reader must be able to reproduce the counts from the same eligible records. Never infer representativeness from the number of records: absence of records may reflect lack of reporting, access or coverage.

A missing maximum-term safeguard is different from a demonstrated absence of expiry; a nonconforming stop-path finding does not necessarily mean there is no independent stop at all. A future report specifically about a missing independent stop, absence of expiry or a particular Floor must use the underlying sourced answers and state the exact criterion, not relabel a broader finding.

## Patterns, not petitions or stops

The historical Stop Trigger form contemplated independent review when a threshold of reports was met. Current 3.E.5 sets the stronger rule: the independent authorizing body publishes the conditions, review method and time limit before operation, and the body that would conduct the review confirms that the conditions are attainable. A named independent assessor declares when a review is due. Conditions take account of harm, barriers to reporting, and source independence where relevant. Related operations may be assessed together where evidence establishes the relationship. A fixed universal count or window is not a binding threshold. Report volume alone does not establish harm, independent corroboration or eligible distinct petition participants.

A count of reports by filing date measures when evidence arrives; one by event date measures when the events were reported to have occurred. Late and undated reports are not discarded. Corrections count once, keep their lineage, and do not rewrite earlier snapshots. An independent pattern review may be required before a petition threshold is reached, including when no person has joined a petition. Neither route by itself pauses a power, and neither delays a stop signal. For a non-adopter a pattern report is diagnostic only.

If signal counts fall while comparable activity grows, apply 3.B.8 and 7.7 for adopting authorities. Counts without independently established exposure and comparable volume cannot demonstrate suppression. Confirmed repeated Floor violations are a distinct finding under 3.D.5.

## Correspondence and disclosure

A future sent record identifies the exact card or evaluation version, the date of verified delivery, office by role, and evidence of delivery. A published file is not delivery. The applicable response window must be recorded separately from any stop, check, correction or review deadline. A response to a different version does not answer that sent record; a reply is not necessarily correction or closure. Record waiting, answered in time, answered late and no documented response after the window, not guilt. The sandbox's 30-day response window and 10-in-90 pattern alert were demonstration settings only. The existing right-of-reply recommendation for private bodies is separate.

No real witness data, raw stories, dates or exact locations that could identify someone, stable hashes of private statements, or personal identifiers go in the aggregate output. Small cells and linkage between public datasets can identify people even without names. Before accepting real records, an independent privacy review must set disclosure and suppression rules, including repeated releases, corrections, withdrawals and safe categories. A hash establishes byte equality, not identity, truth, source independence or privacy.

## Recount the fictional worked examples

Run the read-only demonstration:

```sh
python3 02-Forms/aggregate_records.py --as-of 2026-12-23
python3 02-Forms/aggregate_records.py --as-of 2026-12-23 --json
```

It reads only the canonical fictional worked examples, selects by the date written into each example (not a real receipt or publication date), and produces reproducible Markdown or JSON. It excludes the framework's self-record and all real intake. The [example report](../03-Examples/Aggregate-Example-Report.md) is generated from the same files. Its findings describe fictional examples, not society or any real institution.

The counter implements core record, power, evaluation, report and response units, edition-specific finding coverage, and tests of report corrections and correspondence clocks. It does not classify witness statements, verify sources, make legal findings, measure real incident or petition populations, issue pattern determinations, or operate a stop. Actual acceptance timestamps, verified delivery, independent pattern criteria, privacy-safe outcome and activity metadata, and authorization for public disclosure are prerequisites for live reporting.
