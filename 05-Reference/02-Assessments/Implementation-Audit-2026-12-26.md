# Second essential audit — implementation corrections

*2026-12-26 · Development review and corrections against the preceding public review snapshot; proposed v1.0.2, not a formal independent 6.6 check.*

The preceding snapshot was retrieved by content identity and the local source files matched 226 Git blob hashes. The original tests passed (90 checker fixtures and 8 aggregate tests); three generated AI bundles, the aggregate example, and the tested registry records reproduced. An additional adversarial mutation set found that a checker pass could coexist with incomplete combined authorization, withheld longitude, duplicate IDs or blank verification, unknown edition stamps taking permissive historical behavior, malformed B4/B6 content, blank triggers/contradictory adoption, and mismatched standalone witness institutions. The split evaluation also omitted a 3.A.10 exception already present in Core and the combined form.

## Corrections proposed in this development changeset

| Finding | Treatment | Evidence |
|---|---|---|
| EA-01 | Required current B4/B6 sections and rows; adopted status, structured Part E, explicit draft/documented authorization status | New positive and negative synthetic tests |
| EA-02 | Reject withheld numeric latitude or longitude | Both directions tested |
| EA-03 | Reject duplicate YAML keys, duplicate sources, blank verification for source_checked and empty source table | Mutated synthetic fixtures |
| EA-04 | Explicit recognized edition pairs with matching Core and calendar-date validation | Incorrect version/date rejected; older existing fixtures remain |
| EA-05 | Complete B4/B6 row structure, exact labels, permitted answer shape; yes/no sources and reason for not_applicable | Malformed row mutations |
| EA-06 | Exact known non-adopted card contradicts operative trigger; empty sections fail; structured new trigger form | Mutated synthetic fixtures |
| EA-07 | Standalone witness name mismatch triggers human review, allowing documented aliases | Mutated linked witness fixture |
| EA-08 | Align both remedy summaries with 3.A.10, distinguish minor power from serious-harm finding | Same required wording in both forms, rebuilt bundles |

The new tests also cover status-line certification claims, invalid date and malformed mappings. Registration, source-checking and authorization are distinct. The validator never verifies actual adoption, independent appointment, truth, harm, legitimate decisions, live interruption, privacy of prose or source authenticity. This is a correction of mechanically detectable structure and contradictions, not a claim that the system is deployment-ready.

Additional changes: a proposed 3.A.3 formation clause and implementation guide, current-edition 101-rule traceability map (a navigation baseline, not assurance of coverage), revised stop-path references, inclusion of previously excluded reference material in the hash-registry workflow, and an executable fictional adversarial lifecycle exercise. Existing historical records were not restamped. Future clean-v1 publication is deliberately left for a separate, approved release task after development and independent review.

The explicit historical edition allowlist covers the archived identities verified in the existing records and regression fixtures. Further genuine archived identities must be established and added explicitly; unrecognized ones do not silently pass. The trigger form introduces an edition marker for new structured triggers; older triggers remain readable, with basic integrity checks. The new authorization and trigger field schemas are intentionally not automatic truth checks.
