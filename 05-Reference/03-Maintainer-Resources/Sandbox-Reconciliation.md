# Sandbox reconciliation

*2026-12-22 · Maintainer reference · Not a Core Requirement.*

The sandbox was used to work out how the proposed framework could be represented as a registry. This reconciliation preserves the useful distinctions and removes the need to maintain a second active implementation. The private sandbox snapshot examined was `792deef237c31fc7464e0d9801fed9dfd33bb030` (BPF-Sandbox). Keep that repository as a read-only historical archive after the consolidation is merged; do not delete it.

| Sandbox work | Where it lives now |
|---|---|
| Institution identity, type codes, stable power IDs, separate evaluations, generated forms | Registration Card, Power Evaluation, VOCAB, Record Packets and AI bundles; the current split forms supersede the sandbox schemas and generated forms. |
| Count prototype, fixtures, catalog and snapshots | [Aggregate Reports](../../04-Registry/Aggregate-Reports.md), the canonical-example counter and its tests, and the generated fictional report. Current records, not a second copy of the same examples, are the input. |
| Witness notices and linkage | SCBP-08, the Witness Statement and interview bundle. The separate Stop Trigger Record restores the receiver's record of a reported condition and actual disposition. Corrections and unknown linkage remain distinguishable. |
| Sent and response records | Authority Response and the aggregate report specification. Delivery must be established against the exact record version before starting a correspondence clock. The prototype's simulated delivery is not evidence of receipt. |
| Private design prototype | Retained separately as a private demonstration; not a live registry or a normative document. |

The earlier registration designs contained separate aggregate conditions, response windows, stop procedures and affected populations. The recovered Stop Trigger form also distinguished checking and review from actual cessation. Their useful mechanics survive, subject to the current Core Requirements. The historical 10-notices-in-90-days experiment and simulated 30-day correspondence clock do not become framework-wide requirements. A report count is neither a count of eligible people nor a finding of harm; an operative stop does not depend on reaching either count.

No historical real-institution registrations, raw witness material, notice hashes, simulated sent records, old JSON schemas or duplicated evaluation rows are imported. Original versions and the sandbox's historical fixtures remain available for provenance. Current Core Requirements are unchanged. This consolidation does not authorize public intake, publish real records or implement an adopting authority's stop mechanism. Privacy-safe real reporting and independent review of those processes remain separate work.

The bundle revisions reflect documentation and packet attachment changes. Registration Card and Power Evaluation field schemas and their v1.16 form versions are unchanged; the AI witness interview still produces a statement and, where appropriate, a card, not a Stop Trigger Record.
