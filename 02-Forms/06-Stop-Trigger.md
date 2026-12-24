# Stop Trigger Record

*Form v1 · 2026-12-23 · Proposed for independent review · Not an intake channel or a grant of power.*

A stop trigger records a particular condition reported or detected in the operation of a power, the independent check and what followed. It sits beside the registration card and any evaluations, rather than inside either. A witness statement can be evidence for a trigger; it is not proof that the condition occurred. One statement can bear on several powers without becoming several reports.

## Who completes it

The receiver or independent checking body records the facts, not the witness (2.C.2, 3.C.3). Anyone positioned to observe a condition may give a signal in ordinary words. No form, account, prior registration, identification, evidence upload or Power Evaluation is a condition of giving a signal. The operation does not wait for this record.

For an adopting authority, the published stop conditions and tested paths are set before operation (3.A.5, 3.A.7). An observed crossing stops the operation at once (3.C.2). A signal reporting a defined condition immediately pauses the operation; a credible pathway not covered by a condition follows the confirmation, checking and substitution steps in 3.C.3. The stop record documents those steps. A repeated statement on facts already independently checked and found unfounded does not pause again unless it adds new facts. Record it anyway.

For a non-adopting authority, this is a diagnostic record of a reported condition and any response that can be evidenced. It has no operative effect under BPF. An outside observer cannot declare an actual pause or stop just by filling in this form.

## Record

Use the exact card ID and power ID if known. Record the card version, and the specific authorization, threshold or other source establishing the applicable condition, if known. Do not invent a threshold or treat the absence of a record as evidence of a breach. If the card or power is unknown, write UNKNOWN; a receiver can link it later without delaying the signal. Refer to a shareable witness report only if the link is safe; private evidence stays in restricted custody. No public text identifies the reporter.

The following is an event record, not the advance authorization schedule. Its fields do not create or extend any time limit. Record the actual dates/times, including the time zone, and the source where known. Use UNKNOWN, or NOT APPLICABLE when that step does not apply.

```yaml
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
recorded_date: YYYY-MM-DD
check_result: UNKNOWN
# occurred | not_occurred | pending | UNKNOWN | NOT APPLICABLE
operation_status: UNKNOWN
# running | paused | stopped | minimum_function | UNKNOWN | NOT APPLICABLE
disposition: UNKNOWN
# unresolved | pause_ended | stopped | protective_minimum | UNKNOWN | NOT APPLICABLE
```

### A. Condition and operation

- Institution, exact holder and operation involved:
- Published stop condition, threshold or applicable 3.C.3 pathway; edition and source:
- Facts reported or detected; when; source of each fact:
- Affected operation and related dependencies; distinguish allegation, detection and independent evidence:
- Safe report/evidence references, if any (no identities or private hashes):

### B. Route and times

| Step | Published limit or due time | Actual time and source |
|---|---|---|
| Detection or receipt | | |
| Confirmation of uncovered pathway, if applicable | | |
| Initiation of pause or automatic stop | | |
| Checking body's factual decision | | |
| Transfer to designated substitute, if required | | |
| Substitute's decision, if required | | |
| Verified cessation, including dependent effects | | |

Identify the independent checking body, substitute, and stop-path holder by body or role, with sources. Record the overall limit and maximum time to verified cessation from the authorization (3.A.7, 3.C.3). Record any missed limit and what actually followed; do not infer operation status from an expired clock. Where confirmation cannot occur in time to prevent harm, the operation pauses before that point. Apply 3.C.5 to the minimum essential function if stopping would itself cross a Floor.

### C. Independent check and disposition

- Did the trigger fact occur? State the independent body's finding, evidence, date and limits. If no independent check is established, say so.
- What paused or stopped? What continued and under which provision? Verify cessation, including dependent systems, under 3.C.8.
- If confirmed, what independent review of rollback and authorization followed? A stopped power resumes only through re-entry. A false alarm does not confer authority.
- If a diagnostic record, what response or actual change is evidenced? No response by itself proves nothing.
- Final disposition, outstanding steps and applicable deadlines:
- Sources (safe public references only):

An additional version of this record preserves the earlier version and states what changed and why. Record actual facts separately from allegations, proposed actions and outcomes. An independent receiver maintains the privacy-safe public record required by 7.5. A report count, aggregate alert or correspondence window never replaces 3.C.2 or 3.C.3. No real trigger records are accepted by this project yet.
