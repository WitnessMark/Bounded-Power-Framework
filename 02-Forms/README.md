# Forms

*Split observed forms v1.0.2 · 2026-12-26 · Published for independent review · Not adopted · For use with the Core Requirements ([SCBP-04](../01-Framework/SCBP-04-Core-Requirements.md))*

**Something happened to you?** Start with the [web form](https://witnessmark.org/witness-report/), the plain [Witness Statement Guide](../00-Reading/1-Something-Happened/Witness-Report-Guide.md) or the [AI Witness Interview Bundle](../00-Reading/1-Something-Happened/AI-Witness-Interview-Bundle.md). **Recording an institution?** Start with the [Citizen Inquiry Guide](../00-Reading/2-Examine-an-Institution/Inquiry-Guide.md). You don't need anything else on this page.

Start with a [registration card](04-Registration-Card.md), which describes the institution and lists its powers without findings. The card can stand alone. To assess a power, make a [Power Evaluation](05-Power-Evaluation.md) for that power. Each evaluation has its own evidence, findings, version and checks. Different evaluations can sit beside the same power. A witness statement may link to a card and power without an evaluation. The AI interview drafts or reuses that card when the institution safely can be identified. Deliver the card and selected evaluations or redacted statement as one [record packet](Record-Packets.md). See the [classification key](../00-Reading/2-Examine-an-Institution/Classification-Key.md); keep NNNN until registry intake for a new institution, and reuse the exact existing card on later records. An authority response names the exact card or evaluation version it answers.

The split forms are proposed for outside observations. The combined form remains available for authorizations by adopting authorities and for existing review workflows. Historical records retain their original form and Core Requirements version and date. Do not restamp them merely because the release changed. See the [release baseline](../05-Reference/03-Maintainer-Resources/V1-Release-Baseline.md).

## Files

| File | What it is | Version |
|---|---|---|
| [`04-Registration-Card.md`](04-Registration-Card.md) | Describes the institution and identifies powers. No findings. | v1.0.2 |
| [`05-Power-Evaluation.md`](05-Power-Evaluation.md) | Evaluates one power against Core v1.0.2, pinned to a card version. | v1.0.2 |
| [`01-Registration.md`](01-Registration.md) | Combined reference form, retained for older records and authorization procedure. | v1.0.2 |
| [`02-Witness-Statement.md`](02-Witness-Statement.md) | Witness statement: one page, in the witness's own words. Covers every kind of report; the receiver sorts it | v1 |
| [`06-Stop-Trigger.md`](06-Stop-Trigger.md) | Receiver records the condition, check, clocks and disposition; not itself an operative stop | v1.0.2 |
| [`03-Authority-Response.md`](03-Authority-Response.md) | Authority response form. An institution's answer, filed beside a record, never replacing it | v1 |
| [`VOCAB.yml`](VOCAB.yml) | Shared word lists used by the forms, the bundle, and the checker | v1 |
| [`validate_record.py`](validate_record.py) | Checker for records, statements, reports, responses, trigger records and packets | v1.0.2 |
| [`AI-Registration-Bundle.md`](../00-Reading/2-Examine-an-Institution/AI-Registration-Bundle.md) (in `00-Reading/`) | AI registration bundle: one file to give an AI assistant. Produces a card alone or a card and individual evaluations; includes the split forms, combined reference, vocabulary and Core Requirements | v1.0.2 |
| [`Right-of-Reply-Guide.md`](../00-Reading/2-Examine-an-Institution/Right-of-Reply-Guide.md) (in `00-Reading/`) | Recommended step before publishing a record about a private organization: send it the record and the Authority Response Form, and wait up to 30 days | v1 |
| [`AI-Record-Review-Bundle.md`](../00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md) (in `00-Reading/`) | AI record review bundle: one file that turns a second AI assistant into a reviewer whose only job is to find what is wrong with a record, including limits on the power that the record leaves out. Run it in the assistant that did not draft the record: Claude or ChatGPT. Built by `build_bundle.py` from `review-core.md`, with the Core Requirements included | v1.0.2 |
| [`AI-Witness-Interview-Bundle.md`](../00-Reading/1-Something-Happened/AI-Witness-Interview-Bundle.md) (in `00-Reading/`) | AI witness interview bundle: one file that turns an AI chat into a short interviewer and produces a witness statement | v1.0.2 |
| [`bundle-core.md`](bundle-core.md), [`review-core.md`](review-core.md), [`build_bundle.py`](build_bundle.py) | The bundles' own text (including witness-core.md), and the script that assembles all three bundles | — |
| [`tests/`](tests/) | Fictional test files for the checker, and `run_tests.py`, which confirms that each `TEST-GOOD-` file passes and each `TEST-BAD-` file fails | — |
| [`Validator-Coverage-Matrix.md`](Validator-Coverage-Matrix.md) | Which checks the checker makes, and which only a person can make | — |

Every form, the bundle, and every record state their versions and dates, so it is always clear which rules applied when a record was made.

## The rules every record follows

- **Three answers, never a guess.** For each factual field, provide a sourced value, `UNKNOWN`, or `NONE EXISTS`. Use `UNKNOWN` when the available evidence does not establish the answer, including when information cannot be found or verified. Use `NONE EXISTS` only when evidence establishes that the thing is absent. An unsuccessful search is not proof of absence.
- **Every number has a source tag** in the same sentence, or in its table row.
- **Roles, not names.** Public sources and your own observation only. A witness may also keep a private copy of their own report with names; any copy shared follows this rule.
- **Power first.** Identify powers on the card; one separate evaluation per chosen power. Each evaluation pins the exact card version; its findings apply only to that power.
- **No silent replacement.** A record changes only by a new version from its original preparer, quoting what changed. An institution answers with an authority response filed beside the record.

## Using them

The [Stop Trigger Record](06-Stop-Trigger.md) is a separate receiver/checking-body record linked to a power if known. It does not add a filing step for the witness. The [aggregate report design](../04-Registry/Aggregate-Reports.md) and example counter describe counts across the registry; they do not operate intake or stops.

v1 has no place to submit records or reports. If you make a record, it is yours, and publishing it is your choice and your responsibility (see [TERMS](../TERMS.md)). The [worked examples](../03-Examples/) show complete records.

To check a file, from the repository root (needs Python 3 and PyYAML: `pip install pyyaml`):

```
python3 02-Forms/validate_record.py path/to/complete-packet.md
# Or check just the card, or separate records:
python3 02-Forms/validate_record.py path/to/card.md
python3 02-Forms/validate_record.py path/to/card.md path/to/evaluation.md
# For an older combined record, pass its single file.
```

To test the checker itself:

```
python3 02-Forms/tests/run_tests.py
```

The checker confirms that each number has a source tag. It cannot confirm that the source says what the record claims. An independent review with the [AI Record Review Bundle](../00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md), by the other of Claude and ChatGPT, catches many errors; a person must still check the sources. The record's `checks` field and Status line say which of these was done, and the checker makes sure they claim no more than that.

To rebuild the AI bundle after changing the form, the vocabulary, the bundle text, or the Core Requirements:

```
python3 02-Forms/build_bundle.py
```

This writes [`00-Reading/2-Examine-an-Institution/AI-Registration-Bundle.md`](../00-Reading/2-Examine-an-Institution/AI-Registration-Bundle.md). To confirm the bundle is up to date without writing anything, add `--check`.

## Planned: automatic cross-company review

*Not built yet. Recorded here so the design is not lost.*

Today the independent review is run by hand: the person opens a new conversation in the other assistant, attaches the [AI Record Review Bundle](../00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md) and the record, and brings the report back. A later version could do this automatically, for people willing to supply API keys (the design must review each file separately, with the referenced card as context):

- **A script,** for example `02-Forms/review_record.py RECORD.md`, would send the review bundle and the record to the AI service that did not draft it, with web search turned on so it can open the cited sources. It would save the report beside the record (`RECORD-review-1.md`). It would also add an `ai_reviews` line for the review (`kind: separate`, the service and model name, the date, the number of findings, and `open` equal to the number of findings until they are resolved).
- **Keys** would come from environment variables (one per service). They would never be written into a file, a record or a report.
- **A GitHub Action** could run the same script on a pull request that adds or changes a record, using the keys stored as repository secrets, and post the report to the pull request. It would only report. It would never change the record's status.
- **What stays the same:** the report still has to be resolved finding by finding (bundle Step 11), and a person still checks the sources before the status can say `source_checked`. Automation replaces the copying between chats, not the judgment.

Open questions before building it:
- which services offer reliable web access through their API;
- the cost per record (long records and many sources make long reviews);
- how to keep each review independent, with no shared context and a fresh request per review;
- whether a review run by the script should be marked differently from one a person ran by hand.

Development v1.0.2 adds strict record parsing and targeted structural checks, structured authorization and stop-trigger fields, and a distinction between a draft authorization and a documented decision. See the [coverage matrix](Validator-Coverage-Matrix.md). No checker result confers adoption, filing, operation, or authorization. Historical records retain their edition identities.

## Proposed v1.0.2 evidence schedules

Combined registrations and evaluations require B4a (every harm category and combined pathway), B6a (eight distinct ecological duties for each receiving system/pathway, preserving failure despite unknowns), and B9a (distinct events, independent evidence, correction, recurrence and actual response). UNKNOWN with an evidentiary gap is valid for a draft. No checker pass establishes harm, authority, low-harm status or correction. See the [Ecological Evidence Guide](../05-Reference/01-Analytical-Standards/Ecological-Evidence-Guide.md) and [Recurring Harm and Combined Effects Evidence Guide](../05-Reference/01-Analytical-Standards/Recurring-Harm-Evidence-Guide.md). Trigger events can be reviewed separately using the AI Record Review Bundle; no form is needed to signal.
