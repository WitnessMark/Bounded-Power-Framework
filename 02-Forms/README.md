# Forms

*v1 · 2026-11-05 · Published for independent review · Not adopted · For use with the Core Requirements ([SCBP-04](../01-Framework/SCBP-04-Core-Requirements.md))*

**Something happened to you?** Start with the [web form](https://witnessmark.org/witness-report/), the plain [Witness Statement Guide](../00-Reading/1-Something-Happened/Witness-Report-Guide.md) or the [AI Witness Interview Bundle](../00-Reading/1-Something-Happened/AI-Witness-Interview-Bundle.md). **Recording an institution?** Start with the [Citizen Inquiry Guide](../00-Reading/2-Examine-an-Institution/Inquiry-Guide.md). You don't need anything else on this page.

These are the tools for describing an institution and its powers, and comparing each power with the Core Requirements.

## Files

| File | What it is | Version |
|---|---|---|
| [`01-Registration.md`](01-Registration.md) | Registration form. Records the institution, then each of its powers, and compares each power with the Core Requirements, and says what was checked before publishing | v1.9 |
| [`02-Witness-Statement.md`](02-Witness-Statement.md) | Witness statement: one page, in the witness's own words. Covers every kind of report; the receiver sorts it | v1 |
| [`03-Authority-Response.md`](03-Authority-Response.md) | Authority response form. An institution's answer, filed beside a record, never replacing it | v1 |
| [`VOCAB.yml`](VOCAB.yml) | Shared word lists used by the forms, the bundle, and the checker | v1.1 |
| [`validate_record.py`](validate_record.py) | Checker for records, statements, reports, and responses | v1.5 |
| [`AI-Registration-Bundle.md`](../00-Reading/2-Examine-an-Institution/AI-Registration-Bundle.md) (in `00-Reading/`) | AI registration bundle: one file to give an AI assistant. Built from `bundle-core.md`, the registration form, the vocabulary, and the Core Requirements | v1.9 |
| [`Right-of-Reply-Guide.md`](../00-Reading/2-Examine-an-Institution/Right-of-Reply-Guide.md) (in `00-Reading/`) | Recommended step before publishing a record about a private organization: send it the record and the Authority Response Form, and wait up to 30 days | v1 |
| [`AI-Record-Review-Bundle.md`](../00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md) (in `00-Reading/`) | AI record review bundle: one file that turns a second AI assistant into a reviewer whose only job is to find what is wrong with a record, including limits on the power that the record leaves out. Run it in the assistant that did not draft the record: Claude or ChatGPT. Built by `build_bundle.py` from `review-core.md`, with the Core Requirements included | v1.2 |
| [`AI-Witness-Interview-Bundle.md`](../00-Reading/1-Something-Happened/AI-Witness-Interview-Bundle.md) (in `00-Reading/`) | AI witness interview bundle: one file that turns an AI chat into a short interviewer and produces a witness statement | v2 |
| [`bundle-core.md`](bundle-core.md), [`review-core.md`](review-core.md), [`build_bundle.py`](build_bundle.py) | The two bundles' own text, and the script that assembles both bundles | — |
| [`tests/`](tests/) | Fictional test files for the checker, and `run_tests.py`, which confirms that each `TEST-GOOD-` file passes and each `TEST-BAD-` file fails | — |
| [`Validator-Coverage-Matrix.md`](Validator-Coverage-Matrix.md) | Which checks the checker makes, and which only a person can make | — |

Every form, the bundle, and every record state their versions and dates, so it is always clear which rules applied when a record was made.

## The rules every record follows

- **Three answers, never a guess.** For each factual field, provide a sourced value, `UNKNOWN`, or `NONE EXISTS`. Use `UNKNOWN` when the available evidence does not establish the answer, including when information cannot be found or verified. Use `NONE EXISTS` only when evidence establishes that the thing is absent. An unsuccessful search is not proof of absence.
- **Every number has a source tag** in the same sentence, or in its table row.
- **Roles, not names.** Public sources and your own observation only. A witness may also keep a private copy of their own report with names; any copy shared follows this rule.
- **Power first.** Record the institution, then each power separately.
- **No silent replacement.** A record changes only by a new version from its original preparer, quoting what changed. An institution answers with an authority response filed beside the record.

## Using them

v1 has no place to submit records or reports. If you make a record, it is yours, and publishing it is your choice and your responsibility (see [TERMS](../TERMS.md)). The [worked examples](../03-Examples/) show complete records.

To check a file, from the repository root (needs Python 3 and PyYAML: `pip install pyyaml`):

```
python3 02-Forms/validate_record.py path/to/your-record.md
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

Today the independent review is run by hand: the person opens a new conversation in the other assistant, attaches the [AI Record Review Bundle](../00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md) and the record, and brings the report back. A later version could do this automatically, for people willing to supply API keys:

- **A script,** for example `02-Forms/review_record.py RECORD.md`, would send the review bundle and the record to the AI service that did not draft it, with web search turned on so it can open the cited sources. It would save the report beside the record (`RECORD-review-1.md`). It would also add an `ai_reviews` line for the review (`kind: separate`, the service and model name, the date, the number of findings, and `open` equal to the number of findings until they are resolved).
- **Keys** would come from environment variables (one per service). They would never be written into a file, a record or a report.
- **A GitHub Action** could run the same script on a pull request that adds or changes a record, using the keys stored as repository secrets, and post the report to the pull request. It would only report. It would never change the record's status.
- **What stays the same:** the report still has to be resolved finding by finding (bundle Step 11), and a person still checks the sources before the status can say `source_checked`. Automation replaces the copying between chats, not the judgment.

Open questions before building it:
- which services offer reliable web access through their API;
- the cost per record (long records and many sources make long reviews);
- how to keep each review independent, with no shared context and a fresh request per review;
- whether a review run by the script should be marked differently from one a person ran by hand.
