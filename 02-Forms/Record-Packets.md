# Record packets

*Packet format v1 · 2026-12-23 · Proposed · Not an official filing.*

A person receives one Markdown document when the AI drafts an institution card and one or more evaluations, stop trigger records or statements. Each component remains a complete record, with its own ID, source list, version, status and checks. One packet is not a collective finding or a new record type. The registry can extract components without changing them. A registration card requested alone is delivered as an ordinary standalone card file, not a packet. Standalone historical and witness records still work.

## Exact format

Begin at the first line with `# BPF record packet v1`. Then put each complete record, **without a surrounding code fence**, between a line `<!-- BPF RECORD: FILENAME.md -->` and a line `<!-- END BPF RECORD -->`. Give the card first, then the evaluations, stop trigger records or witness statements. Use the ordinary canonical filename for each component. Blank lines between components are fine. Do not put other content outside the markers. A component cannot contain packet markers or another packet. Quote witness speech with the usual `>` so it cannot be mistaken for a marker.

- One exact registration card per packet. Include an existing card unchanged if evaluating a power on that version. Every evaluation must point to that card's exact version; every statement in the packet must name that card and, when known, its power. A standalone unlinked statement or Stop Trigger Record is allowed when no safe identity can be established. A linked Stop Trigger Record names the card and any known card version and power; it is the receiver’s record, not an additional witness form. Only privacy-safe trigger records belong in shareable packets.
- A new unregistered institution starts with NNNN as its card serial. Drafts using an existing accepted card retain its actual number. Do not assume two matching NNNN suffixes identify the same institution; reconcile them at intake. The card may be accepted independently of any attachment; no private packet or statement is required.
- The card contains only independently sourced or first-hand, non-private structural information. It does not turn a witness's allegation into a finding. If a power cannot be established leave it out; the card can have an empty list of powers and A6 UNKNOWN. A statement can link to the card with `power_id: UNKNOWN`.
- A private witness copy must never be included in a shareable packet. If a linked card exists, give the witness one **private** packet: use the first line `# BPF private record packet v1`, include the card and exactly one statement whose component and packet filenames end in `-PRIVATE.md` and whose statement starts with the form's Private copy warning. The private packet stays with the witness. Never send it for review or publication. Offer a separate redacted card-and-statement packet only with the witness's agreement. Do not put identifying details in the card, even if they are in the private statement.
- Keep a packet's records separately reviewable. The review AI can receive one packet and return a separate report for each card/evaluation, clearly named by exact ID and version, in one review document. Do not apply those reviews to the witness's account or another component. Review only with sources, not the witness's private copy.
- A revised packet is a new delivery document; only changed components get new record versions. Preserve the earlier packet and the earlier component versions. Do not silently rewrite another author's card.

## Structure (markers only)

```
# BPF record packet v1

<!-- BPF RECORD: SCBP-REG-NNNN-TOWING-CITY.md -->
[complete registration card, including its own YAML]
<!-- END BPF RECORD -->

<!-- BPF RECORD: SCBP-REG-NNNN-TOWING-CITY-P1-E1.md -->
[complete Power Evaluation, including its own YAML]
<!-- END BPF RECORD -->
```

The [checker](validate_record.py) reads each component directly in memory and checks links within the packet. It checks format, not truth or authority. It does not unpack files, upload records, accept a filing, or change IDs. The person only needs to save one file, e.g. `SCBP-REG-NNNN-TOWING-CITY-packet.md`.
