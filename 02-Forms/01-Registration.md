# Registration Form

*Form v1.0.2 · 2026-12-26 · Published for independent review · Not adopted · For use with proposed Core Requirements v1.0.2 · Vocabulary: VOCAB.yml v1*

## What this form is

A registration records **what an institution's powers are, what limits them, and what is missing**. The registration measures each power against the Core Requirements and reports the gaps. It is a structural record, not an accusation and not a verdict.

There are two kinds of record:

| Record type | Who makes it | What it does |
|---|---|---|
| **observed** | Anyone: an affected person, a researcher, a journalist, or an AI assistant helping them | Describes an existing institution's powers as they are today, from public sources, and compares them with the Core Requirements. **Almost every record is this kind.** |
| **authorization** | An institution that has adopted the Core Requirements | Sets out a power's limits, thresholds, stop paths, term, and ending plan *before* it operates (Core Requirements Part III-A). Includes commitments only the institution can make. |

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

Then ask what it can actually do to people. Each **yes** below is a separate **power**, and each gets its own section (Part B). You may fill in one power, a few, or all of them. Others can add the rest later.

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

**Indirect power counts.** A credit score that lenders build into their decisions is a power of the credit bureau. So is a ranking that steers what millions of people see, even if nobody is ordered to do anything. Record this in each power's *authority basis* (B3).

## Saving and sharing your record

Save the record as `SCBP-REG-NNNN-{SUFFIX}.md`. Leave `NNNN` exactly as written; a place that publishes records may assign a number later. `{SUFFIX}` is a short tag for the institution and place, such as `CITYPD-XX`. If you publish the record, you may put its web address in `record_url`; otherwise leave it as `NONE`. That field does not mean BPF received, reviewed, or accepted the record. Run the checker (`validate_record.py`) on your file before you share it.

**How a record reads.** A record opens with its front matter, the block between the two `---` lines. The front matter is for the checker and other tools, and a reader can skip it. Reading begins at *At a glance*, a short plain summary. Parts A and B give the detail, Part C the sources, and Part D the preparer's own statements. The record is yours: you decide whether and where to publish it, and you are responsible for what you publish.

---

## Checks before publishing

A record says what was checked, and nothing more. The front matter field `checks` records it, and the **Status** line in *At a glance* says it in words. Use exactly one of these three, filling in the dates:

| `checks.status` | What must be true | Status line |
|---|---|---|
| `draft` | Nothing beyond the drafting. Every new record starts here. | Draft, not for publication. Its sources have not yet been checked against what it says. |
| `ai_reviewed` | At least one independent review made with the [AI Record Review Bundle](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md), in a new conversation the person opened (`kind: separate`), by the other of Claude and ChatGPT (not the one that drafted the record), able to open web pages, and every finding resolved (`open: 0`). A self-review or a reviewer the drafting assistant started does not count. | Draft, not for publication. An independent AI assistant reviewed it for errors on [date], and every finding was resolved. A person has not yet checked its sources. |
| `source_checked` | A person opened every source and checked every specific fact (each date, amount, count, quotation and case) against it. No source in Part C is still `unverified`. | A person checked every specific fact against its cited source on [date]. Corrections are welcome[: contact or address]. |

For `source_checked`, add "An independent AI assistant also reviewed it for errors." after the first sentence if that was done. A finding counts as resolved when the claim was corrected from its source, changed to UNKNOWN, reworded, removed, or kept with the source's own words quoted to show it is right.

**Right of reply (recommended).** For a record about a private company, nonprofit or other organization that is not a government, send the organization the finished record and the Authority Response Form before you publish, and give it at most 30 days to reply. Record it in `checks.right_of_reply`. If no reply came, add a line under the Status line: "Sent to the institution for reply on [date]; no response was received by [date]." The [Right of Reply Guide](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/Right-of-Reply-Guide.md) explains who sends it, where, and what to keep. This step is recommended, not required; whether it should be required is being put to legal counsel.

Don't publish a record that is still a draft. A banner that warns readers the record may contain invented facts does not make it safe to publish; checking the facts does.

---

## Record template

Copy everything inside the grey box (the code block below, from the first `---` to the end of Part E) into a new text file.

```
---
record_type: observed
authorization_status: NONE
# NONE for observed records; draft | documented for authorization records. Documented means the authority records its decision, not that the checker grants authority.
# observed = made from the outside (almost always) | authorization = made by an institution that adopted the rules
record_id: SCBP-REG-NNNN-{SUFFIX}
# Stable identifier for this registration. Keep NNNN unless a publisher assigns a number.
# SUFFIX = short tag for institution + place.
record_version: 1
# Version of this registration. Increase by 1 for each revision.
supersedes: NONE
# NONE for version 1. Later versions: {record_id: <this same record_id>, record_version: <the version just before>}.
# The old version stays public.
record_url: NONE
# Optional direct URL to the published registration. NONE if unpublished or no URL is available.
# This does not imply BPF received, reviewed, or accepted the record.
form: {name: registration, version: v1.0.2, date: 2026-12-26}
# The form version used. Leave as written.
core_requirements: {version: v1.0.2, date: 2026-12-26}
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
adoption_status: not_adopted
# adopted | not_adopted | UNKNOWN
powers:
  - power_id: P1
    # P1, P2, P3... one entry per power you record. Each needs its own "## Power P# — ..." section.
    short_name: ""
    # Plain words, e.g. "arrests", "water shutoff", "credit score".
    category: other
    # Which kind of power: see the plain questions above (e.g. fines_fees_or_charges).
    authority_basis: direct
    # direct | indirect_a_operationalized | indirect_b_directive_control | influence_only | UNKNOWN (see B3)
    uses_force_or_confinement: UNKNOWN
    # yes | no | UNKNOWN
    minor_power_claimed: no
    # yes only in an authorization record that meets Core 3.A.4
    findings:
      # Copy from the B4 table: conforming | not_conforming | not_demonstrated | not_applicable
      # NONE EXISTS -> not_conforming;  UNKNOWN -> not_demonstrated
      authorization: not_demonstrated
      maximum_term: not_demonstrated
      harm_thresholds: not_demonstrated
      stop_paths: not_demonstrated
      ending_plan: not_demonstrated
      remedy: not_demonstrated
      data_limits: not_demonstrated
      visibility: not_demonstrated
      floors: not_demonstrated
      evasion: not_demonstrated
---

> **Structural record.** Based on public sources and/or the preparer's own observation. People are referred to by role or title. This record describes structure, not guilt. Adjudicated or admitted facts are kept separate from allegations.

# [Institution name] — Registration

## At a glance

*A plain summary for a first reading. The parts below give the detail and the sources.*

- **What it is:** one sentence, in plain words.
- **Powers recorded:** one line for each power: its short name, what it can do to people, and its main finding in words.
- **What stands out:** the one or two findings that matter most, such as a power that nothing independent can stop, or a power with no end date.
- **Not yet known:** what the record could not establish, and why.
- **Status:** one of the three status lines in "Checks before publishing", matching `checks.status`.

Numbers belong in the parts below, with their sources. This summary uses words.

## PART A — The institution

A1. **What it is, in one paragraph.** What it does to or for people, in plain words.
A2. **Legal basis.** The law, charter, contract, or ownership under which it acts. [S#]
A3. **Who controls it.** Owners, board, parent body, or elected officials, by role. [S#]
A4. **Related entities.** Parent, subsidiaries, contractors, or vendors that carry out its powers. State which entity each figure in this record belongs to.
A5. **Adoption.** Has it adopted the Core Requirements? (adopted / not_adopted / UNKNOWN) [S#]
A6. **Powers found.** List each power with its ID (P1, P2…) and one line each. Powers you did not complete are listed here as "not recorded".

---

## PART B — One section per power

*Copy this part once for each power: "## Power P1 — [short name]", "## Power P2 — …".*

## Power P1 — [short name]

**B1. What it can do to people.** Describe the function, not the category. What can it compel, restrict, take, require, or prevent?

**B2. Who and where.** Which people, in what territory? Roughly how many? Who is affected without choosing to be (non-participants)? [S#]

**B3. Authority basis.** Choose one and explain:
- `direct`: it acts on people itself;
- `indirect_a_operationalized`: others build its output into decisions that bind people, or people can't avoid it without material cost. Name who relies on it, and give the evidence strength on the Causation Ladder (tier 1–7; tier 5 or stronger is needed for a finding);
- `indirect_b_directive_control`: at its scale, its defaults, rankings, filtering, or control of information steer behavior as an order would;
- `influence_only`: neither applies, so this is recorded for watching only.

**B4. Observed vs required.**

Each "Observed" cell holds a `value [S#]`, **UNKNOWN**, or **NONE EXISTS**. "Required" summarizes the Core Requirement. "Finding" is one of: conforming / not conforming / compliance not demonstrated / not applicable.

| Requirement | Required (Core rule) | Observed | Finding |
|---|---|---|---|
| Authorization | Authorized separately and narrowly, for one function, by an independent body that heard affected people, on a public record. The institution does not decide the size of its own power: it cannot widen the grant, and ambiguity about its scope goes to an independent body and a public log. Required open limits and deadlines are set in advance with reasons on the public record. Use B8 to record the pre-authorization evidence comparing feasible smaller units and showing the smallest capable unit, independent redundancy, coordination, limits on structures and interfaces, and resource caps, subject to 3.A.4 (3.A.1, 3.A.2, 3.B.1–5, Interpretation, 7.3) | | |
| Maximum term | Expires on a set date. Demonstrated minor powers, including the independent low-harm finding, at most 5 years, including first authorization. Other powers at most 2 years for force, confinement, hard-to-reverse effects, broad reach, new or untested operation, significant uncertainty, or first authorization; otherwise 5 years, up to 10 only with the independent confirmation in 7.2. A power created or activated by an emergency expires within 90 days. Renewal is never automatic: it is decided on evidence by an independent body, and the same body decides no more than two in a row. Repeated crossings, stops, recurring Floor violations or repeated protective failures bar renewal unless the cause is independently shown removed and actual correction verified; stop path failures require timely repair and retest (1.6, 3.A.2, 3.E.1–3.E.3, 7.2) | | |
| Harm thresholds | Published, measurable, set by the authorizing body, not dependent on the institution's own findings; crossing one stops the operation. Harm classification and combined harms across authorities are assessed in B4a; indicators of slowly accumulating harm, independently set warning conditions and corrective action are defined, and harm to non-participants has stricter limits. For a protective power, also observable indicators of failure to protect, independently verifiable (3.A.5, 3.A.6, 3.A.11, 3.C.2) | | |
| Stop paths | Tested paths meeting independently set harm-based cessation limits, under refusal to cooperate (including existing lawful independent access, resources, activation, verification and fallback routes) and with no shared failure leaving operations running and all stop paths disabled, at least one held by a body the institution neither funds, appoints, nor can remove. A report of a defined stop condition pauses immediately, without penalty; pathway signals use independent confirmation and bounded clocks. Stop paths remain effective during transition. Affected people have an independently counted petition path to early review, and a separate path for patterns of harm reports (3.A.7, 3.C.1, 3.C.3, 3.C.6, 3.E.5) | | |
| Ending plan | A documented way to end the power safely within an independently set maximum time, with resources and feasible transfer or retirement of records and functions. Effects are traced and undone; irreversible effects are prevented, subject to 3.D.2. Exit is rehearsed before operation and periodically (minor-power exception); cessation or handoff is independently verified (3.A.7, 3.A.9, 3.C.1, 3.C.8, 3.D.1, 3.D.2, 3.E.6) | | |
| Remedy | A funded, independent remedy route for each power and independently verified financial assurance proportionate to the harm; minor status alone does not reduce them; show the independent low-harm finding under 3.A.4 and separate serious-harm determination. A minor power independently found by its authorizing body on the public record not capable of serious harm may meet 3.A.10 with a named outside complaint route able to require correction and compensation and ordinary liability insurance covering the assessed harms; both survive ending. If the finding is absent or unclear, or minor status is lost, full duties apply. More than one independent route is required for serious harm or uncertainty; remedies and assurance survive ending (3.A.10) | | |
| Data limits | Stated retention periods, no longer than the power's term unless re-justified; 20-year ceiling; 10 years for biometrics; deletion records; accountability records kept independently; people told of any exposure of their data (2.D.12–2.D.14, 3.C.2, 7.6) | | |
| Visibility | An ordinary person can learn, without a specialist, what it may do, when it expires, what stops it, who renews it, and whether it has grown (1.7, 3.B.9). Each withheld detail states its reason and an expiry no later than the power's term, and can be reviewed by an independent body (3.B.9). Decision inputs are declared (5.3). Thresholds, stop signals and their outcomes are on a public record (7.4, 7.5) | | |
| Floors | See B6 (Part II) | | |
| Evasion | Not split, outsourced, laundered through vendors or bought data, or using proxies (Part IV). Has not grown in practice beyond what was granted (3.B.1, 5.4) | | |

How findings work:
- **NONE EXISTS** for a required item means **not conforming**.
- **UNKNOWN** means **compliance not demonstrated**, which is not proof of a violation.
- **Rows that cite several rules.** Answer each part in the Observed cell. The row is **not conforming** if any part is shown not met, **compliance not demonstrated** if no part is shown not met but any part is UNKNOWN, and **conforming** only if every part is met or does not apply. For example, a power with no expiry date at all is not conforming on Maximum term, and its renewal rules do not need to be found.
- **What does not change a finding** (1.4): good intentions, expertise, reputation or track record, popularity, a claim to act for others' benefit, good results, long use, the absence of visible failure, or larger powers elsewhere.
- **Emergency powers** (1.6): a power created or activated by declaring an emergency has a 90-day limit. A standing power that can be used without a declared emergency is an ordinary power. Record any declaration, its date and its renewals in the Maximum term Observed cell.
- **Maximum term** needs a set date on which the power stops unless affirmatively renewed (3.E.1). A required periodic review, an officeholder's term, a funding cycle, or a sunset that ends the power only if someone votes to end it is not an expiry date.
- **Visibility** is judged on whether people can learn the facts. If a power has no expiry date and the public record says so plainly, visibility can still be conforming; the failure belongs in the Maximum term row.
- **Numbers that come from the Core Requirements themselves** (48 hours, 20 years) are tagged with a source row `BPF: Core Requirements v1.0.2 (2026-12-26)`.
- **Causation Ladder:** a finding needs tier 5 or stronger, meaning tiers 1 to 5. Tier 1 is the strongest.
- **Sources in this table:** it has no Source column, so tag every number in an Observed cell with its source.
- **Limits that are not thresholds**, such as a cap on fines or a target the institution sets for itself, go in the Harm thresholds Observed cell. They meet 3.A.5 only if set by the authorizing body with all five parts and a stop condition.

**B4a. Harm pathways and combined effects (3.A.4–6, 3.A.10).** Repeat a row for each material pathway within each harm category (including failure to protect, error, omission, misuse, and downstream effects). Assess every category; UNKNOWN where evidence is missing, or not_applicable with a reason. Record affected people or living systems, plausible severity, scale, duration, time to reversal, uncertainty, vulnerability (including childhood and dependency) and distribution; the classification is serious, low, other, unknown, or not_applicable. For low harm, identify the independent decision and reasons, not merely absence of serious-harm evidence. An outside observer's assessment is diagnostic; it is not an authorizer's decision. Use references to exact power/authority identities where known, common exposure and time windows, appropriately comparable measures or justified causal evidence, other contributors and interactions, independent verification and constraints; record UNKNOWN rather than invent attribution or assume capacity. Multiple powers or jurisdictions do not erase combined harm; no new authority over others follows. Identify stricter non-participant limits and link applicable warning/correction/stop paths. A Floor is never waived by classification. For a demonstrated minor power, the same short harm assessment may support several entries. Cite it rather than repeating it (3.A.4).

| Category | Pathway, people and evidence | Severity, scale, duration, reversal, uncertainty | Other powers, combined effect and time window | Classification | Independent evidence/decision and source |
|---|---|---|---|---|---|
| bodily | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| psychological | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| economic | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| ecological | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| informational | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| communicative | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| agency | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| generational | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| non_participant | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |

**B5. Stop paths that actually exist.** List every real way this power, or part of it, can be stopped. Record every path that exists. If nothing can stop the power as a whole, say so. This is an evidence question, not relief from the required independent stop paths.
- A path with several stages takes the independence of the body with the final say. If the institution issues the final order, the path is `not_independent`.
- For a court-supervised agreement, consent order or decree, give in the text its end condition and any move to end, withdraw or defund it.
- Paying, complying, or giving up is not a stop path.
- Count only paths available under current law. A legislature or other body counts as a whole-power stop path only if it is independent of the institution and has an existing, usable procedure that can stop the power within a defined time, for example a sunset vote that must take place, or a standing review body with power to end it. The general ability to pass a new law, or to abolish the institution, does not count. If only a new law could stop the power as a whole, answer **NONE EXISTS**. The same applies when the only way is to abolish the institution.
- If a holder is partly independent (for example, appointed by a related body but relying on the institution's data), use `partly_independent` and explain.
- A body that appoints, directs, funds, or can remove the institution's leadership (a head of government over an agency, a parent company) is part of the same authority system, so its paths are `not_independent`. Removing a leader removes a person, not the power: note it in the text, not in the table.
- A lapse in required funding, such as an annual appropriation, suspends operations without ending the legal power. Note it in the text as a *suspension path*, not in the table.

| # | Stop path | What it can stop (whole_power / one_practice / one_case) | Held by (role) | Holder independent? (independent / partly_independent / not_independent / UNKNOWN) | Source |
|---|---|---|---|---|---|
| 1 | | | | | [S#] |

Statement: *Can anything stop this power as a whole?* — `yes, [path #]` / **NONE EXISTS** / **UNKNOWN**

*Whole power* means that a holder independent of the institution can, under current law, halt this power entirely, for example a court injunction against the whole program, or a state takeover under an existing statute.
- The general ability to pass a new law, or to abolish the institution, does not count. A sunset vote that must take place, or a standing review body with power to end the power, counts if its holder is independent of the institution.
- A vote by the institution's own governing body does not count, because that body is not independent of it.
- Forking or replacing the institution does not count. Note that kind of path in the text as a *replacement path*.
- If paths exist but no holder is independent, write `yes, [path #] — holder not independent`.
- For an `influence_only` power, write `not_applicable — influence only`.

Then answer in the text, each with a source:
- **Stop signals (3.C.3, 3.C.6).** Can a person who reports a defined stop condition trigger a pause at once, or only complain? For a pathway signal, who confirms the facts describe a pathway and within what limits, including substitution? Are there tests with elapsed times, scope and verified cessation, including through transitions? Are they protected from penalty or retaliation for doing so? What is the independently set maximum time to verified cessation, how does it relate to harm, and what tests show it is met under refusal to cooperate and foreseeable faults? Who has existing lawful authority, actual access, resources, independent evidence and control? Could one shared dependency disable all paths while an operation continues? If a path or verification fails, identify the available lawful independent protective route, required consequence, actual operation and dependent effects, independent verification, missed limits and unresolved risk (3.C.8). Write UNKNOWN or NONE EXISTS where supported. Do not count an order as cessation.
- **The people's path (3.E.5).** Can the people subject to the power force an early review, narrowing or ending, by a set and reachable threshold such as a petition, before a body other than the one that last authorized it? Who set the threshold, why is it attainable, did the body that would conduct the review confirm it before operation, does it depend on the authority's permission or cooperation, and how are distinct eligible participants counted independently without identifying them publicly? Separately, are independently set conditions and time limits for pattern-of-reports review recorded, and confirmed by the body that would conduct it before operation, with a named independent assessor, and with evidence of source independence and related harm, rather than treating reports as petition signatures?
- **Local stops and limits (3.B.4).** Can a central or higher body override or delay a stop made locally? Do limits on structures and direct interfaces preserve independent redundancy, stoppability, and replacement? Are increases subject to re-entry? Does each constituent power retain its own authorization and expiry even when the combined structure is renewed?
- **Essential functions (3.C.5).** If the power were stopped, would that itself breach a Floor for a person or living system, for example by cutting off water or medical care, or abandoning containment of an existing ecological hazard? If so, what separately lawful minimum protective function prevents that independent breach, and who controls it? Before authorization, identify competent independent alternate and substitute arrangements, lawful powers, resources and access, harm-based takeover limit and representative fault tests including simultaneous operator/oversight failure (3.A.9); do not count an untested promise. Distinguish actual verified independent control and delivery of the minimum from readiness, transfer orders or an unresolved failure. If both controllers fail, identify the lawful routes available, actual continuing harm and unmet minimum, evidence and clocks (3.C.8); no new power follows.

**B6. Floor checklist.** For each item, answer yes, no, UNKNOWN, NONE EXISTS, or not_applicable with a reason (for example, "not_applicable — the power uses no force"). A yes or no needs a source.

The Floors protect people and living systems. An organization may invoke due process (2.D.5) and no other Floor. If the power falls mainly on companies or governments, say so above the table and answer for the people it reaches. No accusation, conviction, classification or status takes a Floor away, so answer for people held, charged or convicted too (2.1). A child holds the Floors in their own right; check independently usable protections, age and capacity, caregiver conflicts and protection of safe care, not merely guardian consent. Where other law gives people more protection than a Floor, note it; the Floor is still the minimum. The data Floors (2.D.12–2.D.14) are judged in the Data limits row of B4 and in B7, so they are not repeated here. For the Ecological Floor, complete B6a; here yes means the applicable duties are met and no means at least one is not met. Record a known failure even when the irreversible boundary is UNKNOWN. See the separate evidence tests; no threshold, permit or claim of improvement is by itself a finding of conformance. Where a row asks several questions, answer each one, then say whether the Floor is met. The `floors` finding is `not_conforming` if any row shows a Floor is not met, `not_demonstrated` if none does but any is UNKNOWN, and `conforming` only if every row is met or not_applicable.

| Floor | Question | Answer | Source |
|---|---|---|---|
| Ecological (2.A.1) | Are the duties of the Ecological Floor met? Complete B6a for each affected system/pathway and aggregate its independent findings here. | | |
| Economic (2.B) | Does it make essentials conditional on compliance, or use control of essentials to get consent or a waiver of rights for something else? Do obligations grow because people can't pay, and is there a simple way to show inability to pay? Is there a path to pay off and get out? Does it use the least binding means, without creating dependency or debt that can't practically be undone? | | |
| Agency (2.C) | Are people told plainly, without asking, what is being done and how to challenge it? Do protections work without people having to advocate for themselves, and without cost, delay or complexity that defeats them? Can they report harm without forms or proof? Can they leave without penalty, loss of personhood or essential access, and seek return on the same lawful terms? For children, are explanation, private independent help, voice and protection available without caregiver/institution permission or forced departure from safe care? | | |
| Force (2.D.1) | Does it torture, treat people cruelly or degradingly, execute, or cause irreversible bodily harm other than as the least harmful way to stop an imminent threat of death or serious harm to others? If it uses force: is force separately authorized, the minimum necessary, never aimed at pain or injury, ended when its purpose is met, externally stoppable while used, documented, and independently reviewed? | | |
| Confinement (2.D.3) | If it detains or confines: only on one of the four grounds, each within its own limits: (a) an imminent threat of bodily harm, shown by specific facts observed at the time, including a health hold for infection or danger to self confirmed by an independent clinician; (b) bringing a person before an independent judicial officer within 48 hours, with custody pending trial only on individualized findings, under a maximum set by law, with review at least every 30 days, and never on a charge for which (c) does not permit confinement; (c) after a finding of responsibility with due process, for conduct that harmed or directly risked another person or their rights, another's property or funds (including an organization's or public funds), the course of justice in a specific proceeding, a Floor condition, or an animal through cruelty, with a maximum term fixed when imposed, continued only on independently reviewed individualized proof of necessity (at least every 30 days), narrowed or ended as soon as less restriction suffices, never for punishment or extended on a prediction; where the conduct harmed only property, funds or the course of justice, restitution, supervision and removal of access, and at most home confinement with monitoring unless a judicial officer finds on specific facts that nothing less would stop the harm; (d) a brief stop on individualized suspicion? Never on a prediction or risk score, for speech or belief, for a risk only to the person themself, for failure or inability to pay any amount (including as contempt), or for breaching a sanction for conduct that could not be met with confinement. Conditions add nothing beyond loss of liberty: no extraction of money, forced labor or humiliation. For children, last resort, shortest necessary time, prompt independent review, safe care, education, safe contact, confidential assistance and separation from detained adults subject only to the narrow best-interests exception? For protective placement, individualized evidence of imminent danger rather than caregiver poverty or belief alone (3.D.2)? Restitution repairs evidenced harm, with no forced victim reconciliation or imprisonment for declining a restorative process. | | |
| Cognitive integrity (2.D.4) | Does it intentionally destroy or permanently impair people's capacity for independent thought, communication or decision-making, or use psychological coercion, manipulation or forced mental alteration beyond recoverable limits? | | |
| Emergency medical care (2.D.2) | If it treats people without consent: only for incapacity plus imminent serious harm, with incapacity found by an independent clinician, and valid refusals honored? | | |
| Due process (2.D.5) | Can people challenge its actions before someone independent of it? Are its rules and enforcement criteria published, not secret? If liberty is at stake: is a lawyer available (free if needed), is silence protected, and is the hearing public and prompt? Is anyone punished under a rule made after the conduct, or tried again after a final verdict? Does the authority vary or threaten charges, sanctions or restrictions to obtain waiver of trial, silence, counsel, appeal or other protected rights? Compare actual offers and outcomes, with independently reviewable reasons for any fact-based difference; no inference from waiver or refusal. For children, are independent representation, age-appropriate hearing, private communication and non-identifying reasons provided as required (2.1, 2.D.5)? | | |
| Expression (2.D.9) | Does it punish or restrict lawful expression, belief, assembly, news reporting, or petitioning? Does it require approval before publication? Does it compel a person, including a child, to profess or renounce a belief, or condition care, standing, education or benefits on that choice? Distinguish noncoercive teaching. Does it treat expression as unlawful beyond the narrow list in 2.D.9, or treat criticism of an authority as unlawful? Does it ask, pressure or reward another party to remove, restrict or demote expression, and are those requests on a public record? | | |
| Equal treatment (2.D.10) | Do its burdens fall unequally by race, sex, religion, disability, language, or similar? Has that been reviewed? | | |
| Identification (2.D.11) | Does it compel identification, or identify people by surveillance, without individualized cause? | | |
| Search and seizure (2.D.15) | If it searches people, homes, devices, or belongings, or seizes property: only on individualized cause, with prior approval by an independent judicial officer except in an emergency? Is property returned, and never kept permanently without a finding of responsibility? | | |
| Movement (2.D.16) | Does it restrict where people may go, live, leave, or return, beyond the permitted grounds? | | |
| Entrapment (2.D.6) | Does it bind people indefinitely to obligations, surveillance, or classifications without periodic justification and a real way to challenge or leave? | | |
| Future generations (2.D.7) | Does it impose irreversible environmental, economic, or social burdens on future generations without renewal opportunities? | | |
| Communicative integrity (2.D.8) | Does it suppress or distort information people need to detect, report, or correct harm, or route harm reports through approval? Does it shut down, slow or block communication for a population, an area or a class of people? Does it monitor or list people because of their lawful expression, association or assembly? | | |

**Additional confinement, sanctions and restitution evidence (2.B.2, 2.D.3, 2.D.5, 2.D.15–16, 3.D.1–2).** For the 2026-12-29 working-draft revision, record in the existing B6 Economic, Confinement, Due process, Seizure and Movement rows as applicable, and B4 Ending plan: actual sanction purpose and design (including mixed retribution), separate grant and evidence of necessity, proportionality, alternatives, maximum, review and endpoint; independent responsibility, causal loss, actual repair, capacity and dependants, attainable discharge, fixed enforcement maximum, unmet loss and claimant notice, distinction between inability and deliberate evasion; initial and continuing ground, actual time elapsed, individualized findings, release at the fixed maximum, any genuinely new observed imminent threat and serial holds, release plan, actual release, and avoidable hard-to-reverse effects. Separate the lost-time qualification from all other effects; document remedy readiness. A promise or risk score does not prove necessity or actual release. Record missing evidence separately from confirmed violations. Neither a claimant’s preference nor a change of label grants power. Do not treat historical records as evaluated under the revision. Also verify the specific lawful obligation or harm, reproducible evidence connecting sanction amount and duration to purpose, actual earliest ending and no serial sanctions; claimant and dependants’ essentials, no transferred additional harm and preservation of distinct property-return, ecological and remedy duties; no operational use of discharged records, lawful retention and verified downstream cessation; advance institutional release readiness and timely individualized planning for foreseeable and unplanned confinement, with no protective-operation deferral; independent correction and remedy of wrongful lost liberty, not restored time. The express 1.1/3.D.2 qualification preserves the distinct 2.A.1 drinking-water provisions and all other safeguards.

**B6a. Ecological evidence schedule (2.A.1, 3.A.5–7).** Complete the eleven tests for each affected living system and material pathway, including animal testing and material effects on individual animals even without an ecosystem or species risk; repeat the group with a distinct identifier E1, E2, etc. Include effects through permitting, financing, buying and protective failure, across geographic and jurisdictional boundaries. If no pathway can be established, complete an UNKNOWN group; where independently evidenced no relevant ecological exposure, use not_applicable with a reason, not a blanket assumption. Use actual units, time windows and sources. Each test has its own finding, using B4 finding values. A reported condition is evidence, not automatic proof of the institution's contribution. An environmental quality criterion, permitted limit, program target and an independently defined irreversible boundary are distinct; do not infer one from another. Evidence of reversible harm or failure to repair must remain visible even if an irreversible boundary is UNKNOWN. Record when a corrective or stop duty is triggered, what actually happened and who verified it.

| Pathway ID | Evidence test | Observed evidence or UNKNOWN / NONE EXISTS | Finding | Sources |
|---|---|---|---|---|
| E1 | Affected system and condition | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Own contribution | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Combined contributions | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Reversible damage and repair | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Safe handling and disposal | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Animal welfare | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Animal testing | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Irreversible boundary | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Authorization and limits | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Warning and stop paths | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Changed conditions and exceptions | UNKNOWN | not_demonstrated | UNKNOWN |

For each test, include:

- **Affected system and condition:** location/extent, upstream and downstream, current condition, baseline, trend, exposed ecosystem and people, monitoring method and uncertainty.
- **Own contribution:** quantity, concentration, load or other justified measure, frequency, duration, peaks and recovery time; causal evidence, direct or indirect pathways, uncertainty and independent verification.
- **Combined contributions:** other identified contributors, combined existing and foreseeable activity, independently set common accounting method, comparisons over equivalent time windows; no assumption of available capacity from missing evidence.
- **Reversible damage and repair:** what is damaged, measured extent, who bears costs, independently set repair outcomes, continued-damage limits and deadlines, reduction if repair is ineffective, actual recovery and independent verification. Payment alone is not repair.
- **Safe handling and disposal:** for a reasonably foreseeable serious ecological risk from abandonment, unsafe handling or disposal, identify the materials, lifecycle and harm pathways; applicable lawful duties and who bears costs; safe return, collection, transfer, treatment and final recovery or disposal capacity; independently assessed costs and provision secured at supply or other creation of risk; accessibility regardless of the final holder's ability or willingness to pay, including existing materials; protection and transfer of any funds through ending, failure or insolvency; evidence of actual safe handling or disposal and reevaluation. Identify any separately granted powers and their caps. Do not treat payment, a disposal contract, or an available facility as proof of safe completion. If not applicable, give independently supported reasons (2.A.1).
- **Animal welfare:** evidence of animals affected, numbers where known, severity and duration of suffering, independent assessment of necessary lawful purpose, alternatives (including non-animal methods), least harmful effective means, preventive pest management where relevant, limits, monitoring, verified correction and stop. A population-level finding does not settle individual suffering. State reason and evidence for inapplicability.
- **Animal testing:** identify whether the power conducts, authorizes, commissions, procures, finances, requires or conditions approval or supply on new animal testing, including through contractors and other jurisdictions. Identify use of living animals as test subjects, breeding, acquisition or killing for tests, purpose, scope, sources, and actual cessation and safe care on stop. Independently distinguish genuine veterinary care and noninterventional observation from testing. A claimed benefit, no alternative, minimal suffering or a legal requirement does not permit testing. Record known testing as not_conforming regardless of other ecological findings; use not_applicable only with supported reasons and UNKNOWN for unresolved evidence.
- **Irreversible boundary:** precise boundary for each risk, underlying independent science and setter, time to harm and remaining capacity or trajectory where evidence supports it. An unknown boundary is not a finding of crossing and does not excuse the separate authorization restriction for foreseeable irreversible loss.
- **Authorization and limits:** separately record permitting/quality criteria, operational limits and irreversible boundaries; independently set conditions, combined loads, proof before authorization, and whether a reasonably foreseeable irreversible risk with no defined threshold was withheld. For an outside observation, missing evidence is UNKNOWN; do not invent a grant or threshold.
- **Warning and stop paths:** warning conditions, correction deadlines and actual response, independent stop path and maximum time to verified cessation; tested safe continuity of separately lawful minimum protective functions for people or living systems; independently observed cessation and continuity, or an unresolved failure (3.C.8).
- **Changed conditions and exceptions:** reassessment of trend and combined contributions, actual pause/stop or NONE EXISTS if evidenced; every applicable condition of the specific drinking-water transition or survival-supply exception, or not_applicable with reason for that exception (not for the entire test if changed conditions matter).

Aggregate the applicable E-groups into the B6 Ecological row: **no — not met** if any test is not_conforming; **UNKNOWN** if no failure is evidenced but any remains not_demonstrated; **yes — met** only when every applicable test is conforming and all others are not_applicable with reason; **not_applicable — reason** only if all tests in all groups are not_applicable. Cite the evidence with the summary. A known failed ecological duty makes B4 Floors not_conforming even if another Floor or boundary remains unknown. Do not use these records as authorization or proof of causation.

**B7. Data.** What personal information does it collect, including by buying, receiving, or inferring it? For what purpose? For how long? Are deletions recorded? Are accountability records (force, complaints, discipline) kept outside its control, and are records a person relies on handed to them before destruction (2.D.14)? Has personal information been exposed, and were the people affected told (3.C.2)? Do its outputs, such as scores, lists or records, pass to others, and are they corrected or removed there when corrected or ended at the source (4.4, 4.6)? [S#]

**B8. Dependencies, growth, and evasion.** Vendors, contractors, data sources, and other institutions it relies on, or that rely on it. Any sign it is split up, outsourced, or using proxies to avoid limits? Does the institution, or a body that controls it, keep revenue from this power, and what share? Does it keep the proceeds of fines, fees, forfeitures or other penalties it imposes (3.B.6)? Does anyone who exercises the power, or decides on its authorization, renewal or review, hold a financial interest its decisions can affect, and is it disclosed (3.B.6)? Is the power held jointly with other institutions (3.B.3)? Does any law or obligation make the power hard to narrow or stop (3.A.8)? Then, for growth:
- Has the power grown since it was granted, in scope, duration, reach, speed, intensity, resources or opacity, or reached new people, places or systems (3.B.1, 5.4)? What numeric resource caps apply, what does it control in practice, and does the relief in 3.A.4 apply? A limit is not proof that it is kept (3.B.5).
- **Smallest capable unit and redundancy (3.B.2).** What is the smallest structure able to perform the function within the Floors? What feasible smaller alternatives were compared before authorization, and what independent evidence shows that none could perform the function within the requirements? Convenience and the absence of comparative evidence do not establish the smallest capable scale. Can independently controlled capacity provide or take over a necessary function, with actual transfer evidence? For an unavoidable single provider, is there a tested transfer to public or community control, or mutual aid each party may leave at will? Name common dependencies or control; two providers that fail together do not establish independent redundancy.
- **Coordination and scarcity (3.B.3–4).** Identify any coordinating power, its separate grant, constituent powers and terms. Record the independently set limits and reasons for the number of structures and direct interfaces; compare actual numbers. Can each party leave, can a power be replaced, and can a local stop be used without a higher body overriding it? A limit that prevents independent capacity or replacement fails its purpose. Record any increased limit and re-entry.
- **Dependency and replacement (3.B.7).** Does removal require another power to grow, rely on the old authority's cooperation, or require continued special effort? Does the power keep itself needed by solving problems it helped create?
- Does the problem it was created for still exist as first described, and is the power still in active use (3.E.4)? [S#]

**B9. Harms seen.** Documented harms, by category from VOCAB.yml `harm_category`. Label each as an adjudicated or admitted fact, as settled without admission (a regulator's findings in an order the institution agreed to without admitting them), or as an allegation. Then say, with sources:
- whether the same power or other related powers of the institution or different authorities have repeatedly violated a Floor or failed a protective function; complete B9a, distinguishing reports, verified common cause and actual correction from promises (3.D.5);
- whether the power puts harm on one group for another's benefit, or pays for harm while letting it continue (3.A.12);
- when it failed, whether it was narrowed or replaced, or instead given more scope, money or time, and whether correction finished within a set time (3.D.4, 5.6);
- whether a stop, threshold, reporting channel or audit was ever bypassed, disabled or ignored (5.7). [S#]

**B9a. Recurring harm and actual correction (3.A.5–6, 3.D.4–5, 3.E.2, 3.E.5, 5.6–7).** Record each distinct evidenced incident or alleged concern, not each duplicate report. Label evidence as confirmed, reported, disputed, or unknown, and give sources (a reported event or agency's stated finding is not automatically a confirmed BPF violation). Identify power and any related powers, including different authorities; evidence of common cause, exposure or dependency (or UNKNOWN); date/source of correction, deadline and what independently verified change occurred, if any. For a claimed correction plan, record the promise separately from evidence of execution and effect. For recurrence after correction, identify the persisting cause and required structural response separately from actual response. Repeated reports alone are not corroboration or confirmation. Keep identities private; link only safe evidence. If a distinct incident cannot be established, a single UNKNOWN row is acceptable; do not infer absence from missing evidence.

| Event / pattern | Evidence status | Power(s), related cause or exposure | Correction, deadline and source | Verified result, recurrence and source | Sources |
|---|---|---|---|---|---|
| UNKNOWN | unknown | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |

- Pattern finding and required structural consequence: UNKNOWN
- Actual response, cessation, correction and renewal evidence: UNKNOWN

**B10. Decision inputs and oversight.** What data, scores, rules, or criteria drive the power's decisions? Are they published or declared (5.3)? Who audits the power, and can outsiders evaluate it (5.1)? Where children are affected, identify the independent route they can safely use without permission or prescribed format, and its privacy safeguards (2.C.2, 2.D.5). Then:
- **Who decides what the power covers?** When its scope is unclear, does the institution settle it by its own reading, or does an independent body, with a public log (Interpretation, 1.5, 7.3, 4.8)?
- **Does restraint depend on one person?** Is there a point where only one official's judgment or character keeps the power within its limits (1.2)?
- **How were the overseers formed (3.A.3)?** Identify who was affected (including unorganized groups), how they could participate, the published selection and representation rules, conflict evaluation, replacement and independent challenge, and public record. Who controls each step? Is any oversight body unestablished because these conditions are not demonstrated? Record evidence or UNKNOWN; do not infer independence from the name of the body.
- **Are the overseers independent?** Do auditors, inspectors, advisory or checking bodies serve fixed terms, with funding the institution cannot cut, and with an independently set and published minimum cooling-off period before former staff serve on them, longer where continuing dependencies or conflicts compromise independence (3.A.3; Definitions: Independent)? Does the institution publish what its own monitoring finds? Before authorization, what independent body and harm-based time limit were set for reviewing a credible in-term loss of independence? What actually happened on failure, including substitution, pause or stop, and if both functions failed, the existing lawful protective route, actual effects, limits and independent record (3.A.3, 3.C.8)? Is there independent drift review at least yearly and on credible evidence of drift, and independent testing before a material change to a safeguard is used (3.B.8)? [S#]

**B11. Reports about this power (optional).** Witness reports you know of that name this record and this power: each report's ID, its type, and the part of this record it bears on (a stop path in B5, a row in B4, or a Floor in B6). List only reports you have seen. A list of reports is not a finding: the record shows how the power is built, and the reports show what it did to people. If you know of none, leave this out or write NONE KNOWN.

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

---

## PART E — Authorization records only

*Delete this part in an observed record. Only an institution that has adopted the Core Requirements can make these commitments.*

For each power, attach the authorization record set out in SCBP-03 Stage 1 (Steps 1.1–1.11):
- the description;
- the minor-power claim, if any, including all structural criteria and independently demonstrated low harm;
- limits in all six dimensions, resource caps subject to 3.A.4, and the independently verifiable comparison of smaller feasible units in B8 establishing the smallest capable unit, independent capacity, coordination, structure and interface limits and local stops (3.A.1, 3.B.1–5);
- B4a and B9a evidence, the ecological schedule B6a including advance safe handling and disposal evidence wherever applicable, the independent severity and recurring-harm assessments and correction history, and the harm assessment and thresholds, with all five required parts each, and the stricter limits for non-participants (3.A.11);
- the slow-accumulation indicators;
- the stop paths and their test results, the exit rehearsal where required, the bodies that check stop signals and their designated substitutes (3.A.3), each stage and overall checking limit (3.C.3), and the independently set and counted people's-path threshold, its confirmation by the body that would conduct the review, separate pattern-of-reports review conditions and window, with the same confirmation and the named independent assessor (3.E.5), the evidence of refusal-to-cooperate and shared-dependency tests, lawful activation, access, protected evidence, resources, independent verification and fallback routes, harm-based cessation limits (3.A.7, 3.C.1, 3.C.8), and the pre-established independent review of in-term loss of oversight independence (3.A.3);
- the combined-harm assessment, warning conditions, corrective action and independent verification windows (3.A.5, 3.A.6), and the independently set periodic and evidence-triggered drift review arrangements (3.B.8);
- the ending plan, independently set maximum ending or transfer time, resources and evidence of feasibility; pre-authorization essential-minimum alternate and substitute readiness for prevention of an independent Floor violation affecting people or living systems, actual evidence and lawful fallback routes if both fail, legal authority, independent access and resources, tested transfer and the smallest separately bounded arrangement (3.A.9, 3.B.2–5), or reason not applicable;
- every remaining open limit and correction window, its setter, reason and public record (Interpretation, 5.6);
- remedy and financial assurance;
- long obligations;
- data retention periods;
- the term;
- the authorizing body's decision and findings.

For each listed power, complete the following section using its actual P# identifier. In a draft, write UNKNOWN or NOT APPLICABLE (with a reason) rather than inventing evidence. A draft is NOT AUTHORIZED; set authorization_status: draft. Only the authority issuing its documented decision uses authorization_status: documented, with no required authorization field left UNKNOWN or DRAFT. In the term and decision field state the authorizing body's decision, evidence, and date, or explicitly state DRAFT — NOT AUTHORIZED. No status or checker result grants power. Refer to the complete attachments and their exact versions as appropriate. Only a documented adopter uses an authorization record; a proposed plan from a non-adopter is not an authorization.

### Authorization P1

- Description and minor-power claim: UNKNOWN
- Scope and resource limits: UNKNOWN
- Harms and thresholds: UNKNOWN
- Slow accumulation and combined harms: UNKNOWN
- Stop paths and cessation tests: UNKNOWN
- Oversight formation and substitutes: UNKNOWN
- People's path and pattern review: UNKNOWN
- Drift review and correction windows: UNKNOWN
- Ending plan and feasibility: UNKNOWN
- Essential function readiness: UNKNOWN
- Severity, ecological and recurrence evidence: UNKNOWN
- Remedy and financial assurance: UNKNOWN
- Long obligations and retention: UNKNOWN
- Term and decision: UNKNOWN

Repeat for each listed power. The original detailed list above governs what belongs in the fields.

Commitments:
- [ ] We will publish and keep current the ledger, surface map, threshold registry, failure record, stop-signal record, and deletion records (7.4–7.6).
- [ ] We will not penalize anyone for a stop signal, and will never edit the stop-signal record (3.C.6, 7.5).
- [ ] We will not interpret our own scope; interpretations go to the public log and independent review (Interpretation, 7.3).
- [ ] We accept automatic stops, the pause-then-check process, and re-entry as the only way to restart (3.C.2, 3.C.3).
- [ ] We will seek renewal only on current evidence, never for growth, and accept that a different body decides after two renewals in a row (3.A.2, 3.E.2, 3.E.3). We will retain crossing, stop and stop-path failure history through re-entry, transfer and renewal.
- [ ] If outside law compels us to continue a stopped operation, we will record the conflict publicly and continue only the minimum function (3.C.7).
```

---

## Updating a record, and responses from the institution

**Nothing is overwritten.**
- A new version is a new file (`…-v2.md`) with `record_version: 2` and `supersedes: {record_id, record_version: 1}`. `supersedes` names the same `record_id` and the version just before the new one. Every version stays public.
- A new version must include a section headed `## What changed from version N` that quotes, word for word, every passage it changed or removed, with the new text and the reason.
- Only the original preparer issues new versions.
- **The institution answers with an Authority Response** (`03-Authority-Response.md`), filed beside the record. It never replaces the record. Readers see the original and every response together.
