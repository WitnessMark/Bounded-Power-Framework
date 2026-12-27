# Stop Trigger Record

*Form v1.0.2 · 2026-12-26 · Proposed for independent review · Not an intake channel or a grant of power.*

A stop trigger records a particular condition reported or detected in the operation of a power, the independent check and what followed. It sits beside the registration card and any evaluations, rather than inside either. A witness statement can be evidence for a trigger; it is not proof that the condition occurred. One statement can bear on several powers without becoming several reports.

## Who completes it

The receiver or independent checking body records the facts, not the witness (2.C.2, 3.C.3). Anyone positioned to observe a condition may give a signal in ordinary words. No form, account, prior registration, identification, evidence upload or Power Evaluation is a condition of giving a signal. The operation does not wait for this record.

For an adopting authority, the published stop conditions and tested paths are set before operation (3.A.5, 3.A.7). An observed crossing stops the operation at once (3.C.2). A signal reporting a defined condition immediately pauses the operation; a credible pathway not covered by a condition follows the confirmation, checking and substitution steps in 3.C.3. The stop record documents those steps. A repeated statement on facts already independently checked and found unfounded does not pause again unless it adds new facts. Record it anyway.

For a non-adopting authority, this is a diagnostic record of a reported condition and any response that can be evidenced. It has no operative effect under BPF. An outside observer cannot declare an actual pause or stop just by filling in this form.

## Record

Use the exact card ID and power ID if known. Record the card version, and the specific authorization, threshold or other source establishing the applicable condition, if known. Do not invent a threshold or treat the absence of a record as evidence of a breach. If the card or power is unknown, write UNKNOWN; a receiver can link it later without delaying the signal. Refer to a shareable witness report only if the link is safe; private evidence stays in restricted custody. No public text identifies the reporter.

The following is an event record, not the advance authorization schedule. Distinguish a detected crossing (immediate stop benchmark), report of a defined condition (immediate pause, then check), uncovered credible serious-harm pathway (independent confirmation and clocks), and repeated previously disproved facts without new facts (record but no repeat pause). Record missed clocks, adoption evidence, severity/exposure, the applicable required consequence at this event version, and actual observed operation separately. A confirmed defined condition requires a stop; a false alarm does not restart an independently stopped operation. A stop required but operation still running is a critical evidentiary distinction, not an invalid record. Diagnostic records state the benchmark hypothetically and any observed action under existing law; they never claim a BPF operative effect. Recurring related incidents link to B9a without attributing cause from repetition alone. Its fields do not create or extend any time limit. Record the actual dates/times, including the time zone, and the source where known. Use UNKNOWN, or NOT APPLICABLE when that step does not apply.

```yaml
trigger_form: {version: v1.0.2, date: 2026-12-26}
trigger_id: SCBP-ST-NNNN-SUFFIX
# Draft identifier; an intake process assigns a unique event ID.
trigger_version: 1
supersedes: NONE
record_id: NONE
card_version: UNKNOWN
power_id: UNKNOWN
mode: diagnostic
# diagnostic | operative (only a documented adopting authority's actual route)
basis: UNKNOWN
# defined_condition | credible_pathway | UNKNOWN
signal_kind: UNKNOWN
# detected_crossing | reported_defined_condition | uncovered_pathway | repeat_without_new_facts | UNKNOWN
benchmark_consequence: UNKNOWN
# pause | stop | await_pathway_confirmation | pause_ended | no_repeat_pause | UNKNOWN | NOT APPLICABLE
# Required result under the Core, hypothetical when diagnostic, never evidence of actual operation_status.
recorded_date: YYYY-MM-DD
check_result: UNKNOWN
# occurred | not_occurred | pending | UNKNOWN | NOT APPLICABLE
operation_status: UNKNOWN
# running | paused | stopped | minimum_function | UNKNOWN | NOT APPLICABLE
disposition: UNKNOWN
# unresolved | pause_ended | stopped | protective_minimum | UNKNOWN | NOT APPLICABLE
```

### A. Condition and operation

- Institution and operation: UNKNOWN
- Applicable condition and source: UNKNOWN
- Facts and sources: UNKNOWN
- Severity, exposure and recurrence: UNKNOWN
- Signal history and new facts: UNKNOWN
- Required consequence and basis: UNKNOWN
- Dependencies: UNKNOWN
- Safe evidence references: UNKNOWN

### B. Route and times

| Step | Published limit or due time | Actual time and source |
|---|---|---|
| Detection or receipt | UNKNOWN | UNKNOWN |
| Confirmation of uncovered pathway, if applicable | UNKNOWN | UNKNOWN |
| Initiation of pause or automatic stop | UNKNOWN | UNKNOWN |
| Checking body's factual decision | UNKNOWN | UNKNOWN |
| Transfer to designated substitute, if required | UNKNOWN | UNKNOWN |
| Substitute's decision, if required | UNKNOWN | UNKNOWN |
| Verified cessation, including dependent effects | UNKNOWN | UNKNOWN |

- Independent bodies and limits: UNKNOWN

Identify the independent checking body, substitute, and stop-path holder by body or role, with sources. Record the overall limit and maximum time to verified cessation from the authorization (3.A.7, 3.C.3). Record any missed limit and what actually followed; do not infer operation status from an expired clock. Where confirmation cannot occur in time to prevent harm, the operation pauses before that point. Apply 3.C.5 only to the separately lawful minimum protective function necessary to prevent a Floor violation for a person or living system. If an independent path, oversight or succession fails, use the existing lawful independent route (3.C.8). Record the actual route and control, available evidence or its absence, missed limits, effects and unresolved risk, not just the named body.

### C. Independent check and disposition

- Independent finding: UNKNOWN (state body, evidence, date and limits; if no independent check established, say so).
- Actual cessation: UNKNOWN (the operation and dependent effects independently verified as paused, ceased, or continuing; or not established, with source and time. Record independently observed control and actual delivery of any essential minimum separately. Identify obstruction, refusal, primary/substitute failure, actual lawful protective route or NONE EXISTS if established, outstanding risk and missed limits; 3.C.8).
- Rollback or re-entry: UNKNOWN (if confirmed, independent review of rollback and authorization; no restart except re-entry).
- Diagnostic response: UNKNOWN (what response or actual change is evidenced; no response alone proves nothing).
- Final disposition: UNKNOWN (required consequence versus observed state, outstanding steps and deadlines, independent review or remedy route; do not infer safe transfer, actual cessation or a factual violation from the absence of verification).
- Sources: UNKNOWN (safe public references only).

An additional version of this record preserves the earlier version and states what changed and why. Record actual facts separately from allegations, proposed actions and outcomes. An independent receiver maintains the privacy-safe public record required by 7.5. A report count, aggregate alert or correspondence window never replaces 3.C.2 or 3.C.3. No real trigger records are accepted by this project yet.
