# Registration Card

*Form v1.0.3 · 2026-12-30 · Published for independent review · Not adopted · For use with proposed Core Requirements v1.0.3 · Vocabulary: VOCAB.yml v1*

A registration card identifies an institution and the powers it holds. It does not measure those powers or state whether they conform. Each [Power Evaluation](05-Power-Evaluation.md) is a separate record, attached to one power on the card. A card may be made, accepted into the registry and kept on its own, without an evaluation or witness statement. It may later have one evaluation or many; their absence is not a finding. Registration identifies; it does not assess.

This is an observed record, not evidence that the institution has adopted the framework. Use the [combined form](01-Registration.md) for an adopting authority's own authorization until the split authorization procedure is reviewed.

## Three rules that apply to every answer

1. **Three possible answers, never a guess.** Every factual field is one of:
   - a **value with its source**, written as `value [S3]`;
   - **UNKNOWN**: the available evidence does not establish the answer. This includes information that could not be found, could not be accessed, or could not be verified;
   - **NONE EXISTS**: evidence establishes that it is absent, such as no expiration date or no external stop. A failed search is not enough.

   **Never invent a value.** "NONE EXISTS" is often the most important finding in a record.
2. **Every number needs a source.** Any figure — a count, a percentage, a dollar amount, a date, a duration — carries a source tag like `[S3]` **in the same sentence**. In a table, the row's Source column covers the whole row. An untagged number is flagged by the checker.
3. **Roles, not names.** Refer to people by role or title ("the Director", "the arresting officer"). Use public sources and your own first-hand observation only. An office that only one person holds (the Sheriff, the Mayor, the County Executive) identifies that person, so conduct is attributed to the office or the institution ("the Sheriff's Office", "the county"), not to the officeholder. A court decision cited in a record carries a source tag like any other fact.

## Start with the institution, then list its powers

You probably know the institution: "the county jail," "the police department," "the credit bureau." That's where you start.

Then ask what it can actually do to people. Each **yes** below is a separate **power**, and each gets a stable ID on the card. A separate Power Evaluation can be prepared for any of them.

- Can it charge you money: fines, fees, or prices you can't avoid? → `fines_fees_or_charges`
- Can it arrest, detain, or confine you? → `arrest_detention_or_confinement`
- Can it use physical force on you? → `use_of_force`
- Can it inspect, search, watch, or track you? → `inspection_search_or_surveillance`
- Does it collect or keep information about you? → `data_collection_or_records`
- Does it score, rank, rate, or classify you in ways others rely on? → `scoring_ranking_or_classification`
- Does it decide whether you get a benefit, service, or allocation? → `benefits_eligibility_or_allocation`
- Does it decide whether you may do something (license, permit, access)? → `licensing_permits_or_access`
- Does it set rules, standards, or prices others must follow? → `rules_standards_or_prices`
- Can it take, restrict, or decide the use of property or land? → `property_land_or_seizure`
- Can it remove a child or person, or decide custody or placement? → `removal_custody_or_placement`
- Does it control people's work, or discipline them? → `employment_or_discipline`
- Does it control what information people can see, or how it's shown? → `information_control_or_visibility`
- Anything else it can make you do, or stop you doing? → `other`

**Indirect power counts.** A credit score that lenders build into their decisions is a power of the credit bureau. So is a ranking that steers what millions of people see, even if nobody is ordered to do anything. Describe the function on the card; evaluate its authority basis in B3 of a Power Evaluation.

## Classification and delivery

Use the [classification key](../00-Reading/2-Examine-an-Institution/Classification-Key.md) to describe the institution's sector and main function. Copy the sector from its actual institution type, use UNK for unknowns and OTH only when known but no code fits. Derive the call number from the sector, function and card serial; the AI uses NNNN for a new unregistered institution. Reuse a confirmed existing card's number on later drafts. The registry alone assigns a real serial on intake and updates every link together. Retain former call numbers on a revision. Classification is not a finding.

A witness interview can prepare a card before handing over a linked statement, using the safe institutional identity and verified public or first-hand structural facts only. It does not reproduce the witness's allegation as a power or finding. If no power can be established, keep `powers: []` and A6 UNKNOWN. If the institution cannot safely be identified, return only the statement.

Look for an existing card before creating a new one. Compare the exact holder, legal entity and place; look for earlier names and records too. If the registry cannot be searched or the match is uncertain, say so and leave the number unassigned. A card requested on its own is delivered as a standalone Markdown file. Deliver the card and selected evaluations or shareable statement in one [record packet](Record-Packets.md), keeping the full individual records within it. An existing card is included unchanged; never assign a new serial or overwrite it.

## Saving the card

Use the registration ID and filename convention `SCBP-REG-NNNN-{SUFFIX}.md`; NNNN is a draft placeholder. Give the powers stable local IDs P1, P2 and so on. Never renumber them or reuse an ID for a different function. An evaluation pins this card's ID and version. If the card changes, issue a new version of the card without changing any evaluation. Readers can see which version an evaluation used. Keep earlier versions rather than silently replacing them. An older combined record is not itself a split card. Keep it unchanged and use a new draft ID for a split reassessment, documenting the earlier record it draws on; do not reuse the same ID and version for a different format.

A witness statement can refer to the card ID and power ID without referring to an evaluation, and can still be made without either. A response to the card names this card and exact version; a response to an evaluation names the evaluation and its exact version. No filing, publication, operative stop or adoption follows from making a card.

## Checks before publishing

Each file says what was checked, and nothing more. The front matter field `checks` records it, and the **Status** line in *At a glance* says it in words. Use exactly one of these three, filling in the dates:

| `checks.status` | What must be true | Status line |
|---|---|---|
| `draft` | Nothing beyond the drafting. Every new record starts here. | Draft, not for publication. Its sources have not yet been checked against what it says. |
| `ai_reviewed` | At least one independent review made with the [AI Record Review Bundle](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md), in a new conversation the person opened (`kind: separate`), by the other of Claude and ChatGPT (not the one that drafted the record), able to open web pages, and every finding resolved (`open: 0`). A self-review or a reviewer the drafting assistant started does not count. | Draft, not for publication. An independent AI assistant reviewed it for errors on [date], and every finding was resolved. A person has not yet checked its sources. |
| `source_checked` | A person opened every source and checked every specific fact (each date, amount, count, quotation and case) against it. No source in Part C is still `unverified`. | A person checked every specific fact against its cited source on [date]. Corrections are welcome[: contact or address]. |

For `source_checked`, add "An independent AI assistant also reviewed it for errors." after the first sentence if that was done. A finding counts as resolved when the claim was corrected from its source, changed to UNKNOWN, reworded, removed, or kept with the source's own words quoted to show it is right.

**Right of reply (recommended).** For a record about a private company, nonprofit or other organization that is not a government, send the organization the finished card or evaluation and the Authority Response Form before you publish, and give it at most 30 days to reply. Record it in `checks.right_of_reply`. If no reply came, add a line under the Status line: "Sent to the institution for reply on [date]; no response was received by [date]." The [Right of Reply Guide](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/Right-of-Reply-Guide.md) explains who sends it, where, and what to keep. This step is recommended, not required; whether it should be required is being put to legal counsel.

A card may be independently accepted without any attached record, once intake is operating and its identity and sources have been checked. See the [planned registry intake procedure](../04-Registry/README.md). Don't publish a record that is still a draft. A banner that warns readers the record may contain invented facts does not make it safe to publish; checking the facts does.

## Template

Copy the block into a new file. Keep sources and check status separate from each evaluation. Do not put findings or stop-path decisions on the card.

```
---
record_type: observed
# This split format is for observations; use the combined form for an adopting authority's authorization.
record_id: SCBP-REG-NNNN-{SUFFIX}
# Stable identifier for this registration. Keep NNNN until registry acceptance; AI never allocates a number.
# SUFFIX = short tag for institution + place.
record_version: 1
# Version of this file's record. Increase by 1 for each revision.
supersedes: NONE
# NONE for version 1. Later versions: {record_id: <this same record_id>, record_version: <the version just before>}.
# Keep the old version; if published, preserve it beside the new one.
record_url: NONE
# Optional direct URL to the published registration. NONE if unpublished or no URL is available.
# This does not imply BPF received, reviewed, or accepted the record.
form: {name: registration_card, version: v1.0.3, date: 2026-12-30}
# The form version used. Leave as written.
core_requirements: {version: v1.0.3, date: 2026-12-30}
# The Core Requirements version the record is measured against.
bundle: NONE
# NONE | {version: x.y.z, date: YYYY-MM-DD} if made with the AI bundle
vocab_version: v1
# The VOCAB.yml version whose values this record uses.
prepared_by: person
# person | ai_assisted | authority
ai_tool: NONE
# NONE | name of the AI assistant used
prepared_date: YYYY-MM-DD
# The date the record was made.
sources_checked_date: YYYY-MM-DD
# The date the sources were last read.
checks:
  status: draft
  # draft | ai_reviewed | source_checked. Say only what was actually done (see "Checks before publishing").
  ai_reviews: NONE
  # NONE, or one line per AI review:
  #   - {kind: separate, tool: "name of the reviewing assistant", date: YYYY-MM-DD, findings: 0, open: 0}
  # kind: self = the drafting assistant reviewing its own record; agent = a reviewer the drafting
  # assistant started itself; separate = a new conversation the person opened in another assistant.
  # Only separate reviews count toward ai_reviewed.
  # open = findings not yet fixed, removed, or answered with the source's own words.
  person_check: NONE
  # NONE | {date: YYYY-MM-DD}: the date a person checked every specific fact against its cited source.
  right_of_reply: NONE
  # Recommended for organizations that are not governments. NONE, or
  # {sent: YYYY-MM-DD, deadline: YYYY-MM-DD, response: none | received}. See the Right of Reply Guide.
institution:
  name: ""
  # The name people know it by.
  legal_entity: ""
  # The legal entity that holds the powers, or UNKNOWN.
  related_entities: NONE
  # Parent, subsidiaries, contractors whose figures you cite, or NONE.
  type: government
  # See VOCAB.yml institution_type.
  country: ""
  # Where it operates.
  region: ""
  # State or province, or NONE.
  locality: ""
  # City or county, or NONE.
  official_url: ""
  # Its own website, or UNKNOWN / NONE EXISTS.
classification: {sector: GOV, function: UNK, call_number: GOV-UNK-BPF-NNNN, former_call_numbers: NONE}
# Descriptive call number; derive from sector, function, and serial. UNK = unknown.
adoption_status: not_adopted
# adopted | not_adopted | UNKNOWN
powers:
  - power_id: P1
    # P1, P2, P3... one entry per power you record. Never reuse an ID for a different power.
    short_name: ""
    # Plain words, e.g. "arrests", "water shutoff", "credit score".
    category: other
    # Which kind of power: see the plain questions above (e.g. fines_fees_or_charges).
---

> **Structural record.** Based on public sources and/or the preparer's own observation. People are referred to by role or title. This record describes structure, not guilt. Adjudicated or admitted facts are kept separate from allegations.

# [Institution name] — Registration Card

## At a glance

- **What it is:** one sentence.
- **Powers found:** one sourced line for each power, with its stable ID.
- **Status:** a matching status line from Checks before publishing.

## PART A — The institution

A1. **What it is, in one paragraph.** What it does to or for people, in plain words.
A2. **Legal basis.** The law, charter, contract, or ownership under which it acts. [S#]
A3. **Who controls it.** Owners, board, parent body, or elected officials, by role. [S#]
A4. **Related entities.** Parent, subsidiaries, contractors, or vendors that carry out its powers. State which entity each figure in this record belongs to.
A5. **Adoption.** Has it adopted the Core Requirements? (adopted / not_adopted / UNKNOWN) [S#]
A6. **Powers found.** List each power with its ID (P1, P2…) and one line each. Give one sourced description of each power found. If none can be established, write UNKNOWN and set powers: []. A missing evaluation is not a finding.

---

## PART C — Sources

Number every source; tag claims in the text with these numbers.

| ID | Kind (quote / data_point / first_hand) | Title or description | Link | Where in it (page, section, table) | Quote (for kind = quote) | Verified? (yes / tool_text / unverified) |
|---|---|---|---|---|---|---|
| S1 | | | | | | |

- A **quote** proves a statement. Copy the passage word for word.
- A **data_point** supports a number or table cell. Give the location; no quote is needed, except as below.
- **Claims about money, court cases or wrongdoing need a quote.** Any sentence or table row that states an amount of money, names a court case, or says that something was settled, penalized, fined, alleged, charged or decided by a court must cite at least one `quote` source with the source's exact words, so anyone can see at once whether the source says what the record says. The checker treats a missing quote as an error from form v1.7.
- **Verified:**
  - `yes`: you read the original;
  - `tool_text`: a tool returned the exact page text;
  - `unverified`: you only saw a summary.
- **Link:** for a Bounded Power Framework document, write `BPF: <document name>`.
- **Names:** a person's name may appear in a source title or link only where it is needed to find the source, never in the text of the record.

*The checker confirms that every number has a source tag. It cannot confirm that the source actually says it. Before you rely on or publish a record, check the sources yourself.*

---

## PART D — Honesty assertions

- [ ] Every number has a source tag.
- [ ] Nothing was invented. Where the evidence did not establish an answer, I wrote UNKNOWN. Where evidence showed something is absent, I wrote NONE EXISTS.
- [ ] Public sources and first-hand observation only. Nothing private, leaked, or speculative.
- [ ] People are referred to by role or title.
- [ ] Adjudicated or admitted facts are kept separate from allegations.
- [ ] I made this record in good faith, as a structural description, not an accusation.

Preparer (optional): name or stable handle, or anonymous. Relationship to the institution (optional).
```

## Corrections

Only the original preparer issues a new version: increase `record_version` by one, set `supersedes` to the prior card ID and version, and include `## What changed from version N`, quoting changed or removed passages, the new text and reasons. The card identifies powers; disagreements over an evaluation belong beside that evaluation.
