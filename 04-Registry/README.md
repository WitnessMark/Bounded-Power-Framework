# Registry

In v1 this folder holds one historical development record (dated 2026-11-05; not a new evaluation): **BPF's own record**, [SCBP-REG-0001-BPF](SCBP-REG-0001-BPF.md).

## BPF's own record

The self-record uses the earlier combined registration form. It retains its original form and Core edition. It lists the project's powers one by one: publishing the Core Requirements, examples and background material; amending the Core Requirements; the checker and the two AI bundles; a witness-report intake that does not operate; designating the official version (the hash registry); and interpreting the Core Requirements. For each power it says what exists and what does not.

It is a **self-assessment, not a self-certification.** The project classified its own powers, and the Core Requirements say no authority may settle its own scope by itself. The record ends with a list of what an independent reviewer should check.

## The public register (planned)

The framework is designed to hold records of real institutions as a public register, and to report across them. A later version is intended to keep registration records as a public record, under published operating rules, and to publish aggregate reports drawn from them: which powers have no independent stop, which have no expiry, which reach a Floor, how findings change from one version of a record to the next, and how many witness reports concern each power and place.

The split design adds a permanent institution card and separately versioned Power Evaluations. A card can be accepted and stored on its own. It does not require an evaluation, witness report or claim of harm. The person may receive a single [record packet](../02-Forms/Record-Packets.md), including a shareable linked witness statement. The packet is checked and its component records retain separate identities and versions. See the [classification key](../00-Reading/2-Examine-an-Institution/Classification-Key.md). A new institutional identity retains NNNN; drafts that use an accepted card reuse its permanent number. Only registry intake may assign a permanent serial after identity and duplicate checks. Linked draft references in a submitted packet must be reconciled together. No intake is operating yet. The card does not carry findings. Each evaluation pins an exact card version; a response pins the exact record it answers. The forms also carry: stable record and report identifiers; an optional link from each witness statement or report to the record and power it concerns (`record_id`, `power_id`, filled in by whoever links them, never required of the witness), and from each power to the reports about it (B11); versions that never replace what they supersede; and authority responses filed beside the records they answer.

See [Aggregate reports](Aggregate-Reports.md) for the counting units, coverage, privacy and reproducibility requirements and a runnable fictional example. The [Stop Trigger Record](../02-Forms/06-Stop-Trigger.md) attaches event-specific check and disposition information to a power, without adding any requirement on the witness.

## Card acceptance and reuse (planned)

This procedure describes the proposed registry, not an open submission channel. It applies to cards alone as well as cards delivered with other records.

1. **Find the holder.** Compare the institution's name and earlier names, legal entity or founding instrument, jurisdiction and locality, official URL and the part of the institution that actually holds the powers. Search accepted cards and historical combined records. The same parent entity may have more than one genuinely distinct holder. A matching name, code or NNNN suffix is not proof of identity.
2. **Check the card.** Establish the holder's identity from public sources. Check every specific fact and power against its cited source; use UNKNOWN where evidence does not establish a fact. Require `checks.status: source_checked` before acceptance. Resolve material disputes about identity before numbering. The card is separate from evaluations, alleged conduct and witness identity. No attached report or evaluation is required for acceptance.
3. **Reuse or allocate.** If the holder already has a card, return its existing record ID and version. Refer a proposed correction to the card's preparer; do not create a second card. Reconcile historical combined records without replacing or restamping them. Otherwise, the registry's designated intake process assigns an unused serial, retaining all earlier allocated or retired numbers. Check the current authoritative registry and allocation history, not a local copy or guessed next number. Run allocation through one serialized acceptance transaction; if the registry changed, recheck before committing. Do not reuse a reserved or retired serial. The checker detects different registration IDs sharing a serial in the files it is given, but cannot establish real-world identity or reserve a number.
4. **Store the card.** Keep the accepted standalone card under its canonical filename in the registry, with its version and source-check status. Record the allocation, identity match and date in the registry's allocation history. Retain versions and aliases; never silently change earlier IDs. The number attaches to the holder, not to the person who made the card, the classification, or an incident.
5. **Reconcile links.** Return the accepted card and ID to the preparer. For records submitted and authorized separately for acceptance, rewrite draft card IDs, filenames, exact card references and dependent evaluation IDs consistently before validation and acceptance; do not change their factual content or review status. Check distinct evaluation and report IDs. If matching an existing card changes the meaning of a power ID or card version, resolve that with the author before linking. No automatic publication follows for an evaluation, witness statement or response. Private and unsubmitted records stay with their authors; never require a witness statement to register a card.

Future evaluations can be made against an accepted card without rewriting it; future witness reports may refer to the card without an evaluation. All existing safeguards for reports and responses still apply. The intake procedure, allocation history and publication decisions must be in place before real cards are accepted.

How witness reports would be received, and what of them would be published, is for the register's operating rules to set. The Core Requirements already set the standard such a record would follow: it never identifies the people who give reports (7.5).

*v1 does not operate a register.* Nothing is collected, no host has been chosen, and no date is set. A register is intended to open only after the rules and forms have been reviewed, and only once its operating rules are published: how records are checked, how disputes are handled, and how authority responses are published.

## Why there are no records of real institutions yet

v1 is published for independent review. Nothing in it has been adopted by anyone. Until the rules and forms have been reviewed, the project does not publish records about real institutions, and it does not accept them. There is no place in v1 to submit a record or a witness report.

## Where to see the framework applied

The [worked examples](../03-Examples/) show complete records for more than thirty kinds of institution: police, jails, courts, utilities, schools, data brokers, platforms, cooperatives, and more. They are fictional. Some include an institution's answer to a record, and one shows a record updated to a second version.

## Keeping your own records

You can record a real institution yourself, beginning with the [registration card](../02-Forms/04-Registration-Card.md) alone or with a [Power Evaluation](../02-Forms/05-Power-Evaluation.md), or the [AI bundle](../00-Reading/2-Examine-an-Institution/AI-Registration-Bundle.md). Have the other of [Claude](https://claude.ai) and [ChatGPT](https://chatgpt.com) look for errors in it with the [AI Record Review Bundle](../00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md), check its sources yourself, and run the [checker](../02-Forms/validate_record.py) on the card alone or the card and evaluation files together.

- **The record is yours.** It is not sent to, filed with, or reviewed by this project.
- **Publishing it is your choice and your responsibility.** See [TERMS](../TERMS.md), section 5.
- **Follow the forms' rules:** public sources and your own observation only; people by role, not name; facts kept separate from allegations; UNKNOWN or NONE EXISTS instead of a guess.
- **No silent replacement.** Change a record only by issuing a new version that quotes what changed. If the institution answers with an authority response, publish it beside your record.
- **Numbering.** Keep `NNNN` for an unregistered holder (for example `SCBP-REG-NNNN-SUFFIX`). Reuse an established card's number on linked drafts. At present only BPF's own record carries a number; real-card intake has not opened.
