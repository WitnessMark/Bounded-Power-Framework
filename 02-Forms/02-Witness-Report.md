# Witness Report Form

*Form v2 · 2026-12-12 · Published for independent review · Not adopted · For use with Core Requirements v1 · Vocabulary: VOCAB.yml v1*

## What this is

A **witness report** is a dated, written account of something an institution did, failed to do, or threatened to do. It needs no proof, no special wording, no lawyer, and no one's permission (2.C.2). It does not need a registration record of the institution, and it does not need the author's name.

> **v2 has no place to file this.** Saving the form creates a dated file on the author's device, nothing more. Nobody receives it, publishes it, or answers it unless the author sends it to someone. Most people start with the [web form](https://witnessmark.org/witness-report/), the plain [Witness Report Guide](../00-Reading/1-Something-Happened/Witness-Report-Guide.md) or the [AI witness interview](../00-Reading/1-Something-Happened/AI-Witness-Interview-Bundle.md). This page is the technical form.

**If anyone is in immediate danger, emergency services come first.** A report is a record, not a rescue.

## Two parts

A report has two parts, with different owners.

- **My account** belongs to the witness. It says what happened, when and where, who did it, what it did, who else saw it, what the witness has, whether it was raised before, and what the witness wants to happen. It is written the way the witness would say it. It asks the witness to sort nothing into categories.
- **Notes for a reader** are put together from the account by whoever prepares the report: the AI interviewer, the web form, or the witness writing by hand. They sort the account into the categories that a lawyer, an oversight body, or the framework uses: a timeline with exact dates, each claim and its source, what the account asks for, and what it may bear on. They add no facts. They are a reading of the account, not a finding, and where the two differ, the account governs.

The split follows the Core Requirements. A person reporting harm need not "articulate their harm in prescribed terms" (2.C.2), and for a stop signal the checking body, not the person, records the facts (3.C.3). The sorting is the reader's work. A witness who wants to can read the notes, correct them, or delete them.

Anything not known is written as **UNKNOWN**. A report with honest gaps is more useful than one with none.

## Choosing how identified to be

- **Identified** (name plus contact): carries the most weight, and keeps legal options open. It can expose the author to retaliation.
- **Pseudonymous** (a stable made-up name, no legal name): suits most people. It allows follow-up, and reports can be linked over time.
- **Anonymous**: the most protection. It carries less weight and allows no follow-up.

**Optional verification phrase** (stored as `verification_hash`). A pseudonymous or anonymous author who may later want to show they wrote the report makes up a long secret phrase of at least five random words, with nothing personal in it: not a name, a birthday or an address. A SHA-256 generator turns it into a code. Only the code goes in `verification_hash`. The phrase is kept private, typed exactly, with no space or Enter at the end, and the tool used is noted. If the phrase is revealed later, anyone can check it against the code. This links a person to the report; it does not prove who first wrote it. The [web form](https://witnessmark.org/witness-report/) calculates the code itself.

Under the Core Requirements, no penalty may attach to reporting or to a stop signal (3.C.6), and retaliation is itself a violation. That protection binds only institutions that have adopted the Core Requirements, and as of v2 none has. Against any other institution, a report brings visibility, not shelter. Legal protections come from the law where the author lives, not from this framework.

## Three rules

1. **What the witness saw or heard, what others told them, and public records.** What others told the witness is welcome, and is marked as such: "told to me by another driver". Leaked or private material, and guesses, are left out.
2. **Roles, not names, in any copy that is shared.** "The arresting officer", "the caseworker". An office that only one person holds (the Sheriff, the Mayor, the County Executive) identifies that person, so in a shared copy conduct is attributed to the office or the institution ("the Sheriff's Office", "the county"). The author's own copy can keep names (see "Two copies").
3. **What is proven stays apart from what was seen or believed.** An adjudicated fact (a conviction, a settlement, a final order) is stated with its source. Everything else is the witness's observation, what someone told them, or an allegation. The notes for a reader keep this sorting; the account does not need to.

## Two copies

A report is first a record for its author. It can be kept in two copies.

- **A private copy, for the author.** Names, the exact place, unit numbers, phone numbers and web addresses, as the witness gave them. Names are optional: a witness may leave out any name or place. In the parts written for the witness, each person is named by role first, with any name after it in square brackets: "the manager at the front desk [name]". The first line of the report is the "Private copy" line below. The file name ends in `-PRIVATE.md`.

  `> **Private copy.** Names, places and contact details are kept as I gave them. Don't share this copy. Share the copy made for sharing.`

- **A copy to share.** The same report without the bracketed names, and without anything else that points to a private person: the author's own name and contact (unless the author chose to be identified), private addresses and phone numbers, a child's school, a made-up name that gives away a place. In the witness's own words ("What happened"), each one is replaced with its role in square brackets, such as `[the manager]`, and a line under the quote says so. The place is given only as precisely as is safe for the author: an exact address that could identify the author is given as the town or region, or `withheld`. The "Private copy" line is left out. The file name has no `-PRIVATE`.

A lawyer, a legal aid service or an oversight body may need the full details; that is the author's call. The private copy is never pasted into a new AI chat to strip it: that gives another company everything in it.

## How to save it

Save the copy to share as `SCBP-WR-{SUFFIX}-{YYYY-MM-DD}.md`, and the private copy as `SCBP-WR-{SUFFIX}-{YYYY-MM-DD}-PRIVATE.md`. SUFFIX is a short uppercase tag for the institution, with an optional place tag, such as `CITYPD-XX`. The date is the incident date, or the date of writing if the incident date is UNKNOWN. Add `-A`, `-B` for more than one report on the same day. The checker (`validate_record.py`) can test the file; it is optional.

---

## Report template

**How it is laid out.** The account comes first, then the notes for a reader, then the technical fields under "Technical details", in a fixed format a computer reads. Field names there stay as written; the comment line under each field explains it and lists the allowed answers.

**How the account is written.** In the witness's own way of saying things, in the first person, with other people named by role. Dates and times as the witness gave them. Each heading's italic prompt is replaced with the answer, or with UNKNOWN. "Anything else" can be left out.

**How the notes are written.** Plainly, from the account alone. Exact dates (YYYY-MM-DD) go in the timeline. "What it may bear on" and "Possible wider or lasting harm" can be left out. "Later review" is filled in later by whoever reviews the report, and stays blank.

````
> **What I saw and heard, and what public records show.** Written in good faith. It is an account, not a verdict.

# Witness Report - [Institution] - [Incident date]

## My account

### What happened

*In your own words. It is kept exactly as you give it.*

> "…"

### When and where

*The day and time as you remember them, and the place, as exactly as you want to give it.*

### Who did it

*The organization or office, by the name people know it by. Its people by role: "the manager", "the officer".*

### What it did

*To you, and to anyone else: money, health, housing, work, safety, fear. Who else was affected, and roughly how many, if you know.*

### Who else saw or heard it

*By role, such as "a neighbour in the same building". Or NONE.*

### What I have

*Letters, emails, photos, receipts, case or complaint numbers, and where each is kept. Nothing is attached.*

### Did I raise it before

*With them or with anyone else: how, when, and what came of it.*

### What I want to happen

*In your own words. For example: the repair made, the charge taken off, the decision explained, nobody else treated this way.*

### Anything else (optional)

*Anything else you want on the record, in your own words: what seems wrong about it, what they should have done, whether it happens to others, whether it could spread or last.*

### About me

- **Name or made-up name:**
- **Contact:**
- **How I am connected to them:**

As far as I know, this account is true. I made it in good faith.

---

## Notes for a reader

*Put together from the account above, for anyone the author chooses to show it to. They sort the account into the categories that such readers, and the framework, use. They add no facts. They are a reading of the account, not a finding; where the two differ, the account governs.*

### Timeline

*What happened, in order, with dates (YYYY-MM-DD) and times where known. How each thing was done or said: in person, by letter, by phone, by email, online, by a notice. For a call: the number, the date and time, and any reference number. For a website: its address and the date it was seen.*

### Claims, and where they come from

*Each key claim, where it comes from, and what kind of claim it is. Types: `adjudicated_or_admitted_fact` (a court judgment, a final order, an admission); `settled_without_admission` (a settlement where they admitted nothing); `institution_statement` (their own published rule, policy, notice or announcement: what they say they do, not proof that they did it); `my_observation` (the witness saw or heard it); `allegation_or_estimate` (everything else, including what someone told the witness).*

| Claim | Source | Type |
|---|---|---|
| | | |

### What the account asks for

*How a reader would read "What I want to happen". The witness does not choose this. It sets `report_type` in the technical details: `incident` (on the record) unless the account plainly asks for something to stop, says the institution is outside its limits, asks for a change, or joins a request by affected people for review.*

- **Read as:** on the record / a stop / a challenge / a change / a review
- **The words it comes from:**
- **For a stop:** whether the account names a published limit that was crossed (`defined_condition`: which one?) or describes a real risk of serious harm that no published limit covers (`credible_pathway`). Whether the harm is happening now, and whether anyone is in immediate danger.
- **Joining an existing petition:** its ID, or NONE.

### What it may bear on (optional)

*For a reader to assess; not a finding. What the account says is wrong, from this list; the Floors it touches; and, if the witness named a registration record, its ID, the power, and the part the account bears on: a requirement row (B4), a stop path (B5, by number), or a Floor row (B6).*

- [ ] acting outside its scope or limits, or deciding for itself what its limits are
- [ ] operating after its term ended, or without authorization
- [ ] a stop path is blocked or harder to use
- [ ] someone was penalized for raising a concern, reporting, or giving a stop signal
- [ ] acted on wrong, outdated, or unverified information about a person
- [ ] personal information was exposed, or kept or used beyond its limits
- [ ] no way to get the harm corrected or compensated
- [ ] a threshold depends on the institution's own findings
- [ ] information was suppressed, distorted, or hidden
- [ ] unequal treatment
- [ ] a Floor is at stake (which one?)
- [ ] other

### Possible wider or lasting harm (optional)

*Only where the account warns of harm that could spread, build up, last, or not be undone, including harm to land, water, air or living things: what could be affected, for how long, and what the witness saw that suggests it. In the witness's terms. A warning, not a finding or a score.*

### How this report was made

- **Made with:** the AI interview / the web form / by hand
- **Identity:** identified / pseudonymous / anonymous. **Verification phrase:** yes / no
- What the witness saw or heard, what others told them (marked as such), and public records. Nothing leaked or private.
- In any copy to share, people are named by role, and the place is given only as precisely as the author chose.

### Later review

*Filled in later by whoever reviews the report. Left blank.*

- Response from them, and its date:
- For a stop signal, the result of the independent check (did the trigger fact occur? yes / no / not checked), and its date:
- Effect on the power (paused, stopped, narrowed, changed in another way, or not changed), its date and source:
- Outcome:
- Linked reports:

---

## Technical details

*For computers. Left as written.*

```yaml
report_id: SCBP-WR-{SUFFIX}-{YYYY-MM-DD}
# Name of this report: SCBP-WR-, a short tag for the institution in CAPITALS, then the date it happened.
report_type: incident
# How a reader would read the account, from the notes: incident | stop_signal | challenge | change_request | review_petition
form: {name: witness-report, version: v2, date: 2026-12-12}
# The form version used. Leave as written.
core_requirements: {version: v1, date: 2026-11-05}
# The Core Requirements version this report refers to. Leave as written.
bundle: NONE
# Made with the AI interview? NONE if not. If so, the interview file's version and date: {version: x.y.z, date: YYYY-MM-DD}
vocab_version: v1
# The VOCAB.yml version whose values this report uses. Leave as written.
record_id: NONE
# A registration record for this institution, if the witness knows of one: its ID (SCBP-REG-...), or NONE.
power_id: UNKNOWN
# Which power in that record? P1, P2..., or UNKNOWN.
institution_name: ""
# Which institution? The name people know it by.
incident_date: YYYY-MM-DD
# When did it happen, or start? A date, or UNKNOWN.
incident_end_date: NONE
# Has it ended? NONE (no end date) | YYYY-MM-DD (the date it ended) | ongoing
filed_date: YYYY-MM-DD
# The date the report was written.
location:
  description: ""
  # Where did it happen? For example "intake area, [COUNTY] jail, [CITY], [STATE]".
  latitude: UNKNOWN
  # Map coordinates only if taken from a map app: decimal degrees | UNKNOWN | WITHHELD
  longitude: UNKNOWN
  precision: locality
  # How exact is the place? exact | approximate | locality (town or city) | region | withheld
stop_signal_basis: NONE
# Stop signals only: defined_condition | credible_pathway. NONE for every other report.
identity_disclosure: pseudonymous
# How identified is the author? identified | pseudonymous | anonymous
verification_hash: NONE
# Optional. The SHA-256 code of a secret phrase, never the phrase itself. Or NONE.
status: ongoing
# Is it still going on? ongoing | resolved | unknown (UNKNOWN is also accepted)
```
````

---

## Stop signals, challenges and petitions

A witness report is one thing: an account of what happened. It is not also a stop signal, a challenge, or a petition, and the witness is not asked to choose among them.

Under the Core Requirements those are acts, not kinds of account. A stop signal needs no prescribed form, and the checking body records its facts (3.C.3). A review petition is a request by many affected people, counted against a published threshold (3.E.5). Both have an effect only on an institution that has adopted the Core Requirements, through that institution's own routes, and as of v2 none has. Asking every witness to pick among them put a future process into every interview.

So the account says only what the witness wants to happen, in their own words. The notes record how a reader would read it, and set `report_type` from that:

| `report_type` | The account… | Core rule |
|---|---|---|
| `incident` | wants something on the record (the usual reading) | 2.C.2 |
| `stop_signal` | wants a harm paused, because a published limit was crossed or there is a real risk of serious harm | 3.C.3 |
| `challenge` | says the institution is acting outside its limits: beyond its scope, after expiry, retaliating, or blocking a stop path | Parts III–V |
| `change_request` | wants a limit, safeguard, or procedure changed, even before anyone is harmed | 2.C.2 |
| `review_petition` | joins or starts a request by affected people to review, narrow, or end a power early | 3.E.5 |

The reading never changes the account, and a report is never rejected for being read one way or another. For an institution that has not adopted the Core Requirements, every reading is a dated record and nothing more. Where an institution has adopted them, a person can give a stop signal through its route by any means, and a witness report can be handed over as the facts.

## What happens to the report

**In v2:**

- **Kept by its author.** Nothing is filed or published. If it is shared, corrections are made by a new version; the original is never replaced.
- **No one is expected to respond.** No institution has adopted the Core Requirements, so none owes a response to a report.
- **No registration needed.** `record_id: NONE` is the usual answer. That no registration exists is itself worth knowing.
- **Other routes stay open.** Complaints, appeals, records requests and legal help are set out in [What You Can Do](../00-Reading/1-Something-Happened/What-You-Can-Do.md). Many have deadlines, which come before anything else.

**If a place to send reports exists in future** (one is being considered; no host has been chosen and nothing is live):

- Reports an author chooses to send could be grouped with others about the same power or place, and counted toward review (3.E.5, 7.7). The notes for a reader are what make that grouping possible without asking more of the witness.
- An institution that has adopted the Core Requirements would be expected to answer publicly within its published response window, and a missing answer would itself be recorded.

**Stop signals to an adopting institution**, sent through its own stop-signal route, follow 3.C.3: a pause, then an independent check of one question, "did the trigger fact occur?" A signal that only repeats facts already checked and found unfounded is recorded and counted, but does not pause the power again.

## Reports made with form v1

A report made with form v1 stays valid; it states its form version. Its sections map onto v2 as follows: 1 → What happened; 2 → Claims, and where they come from, and What I have; 3 → Who did it, and What it may bear on; 4 → About me; 5 and 6 → What it did, and Who else saw or heard it; 7 → Did I raise it before; 8 to 10 → Anything else, and What it may bear on; 11 → Possible wider or lasting harm; 12 → Timeline; 13 → What the account asks for, and What it may bear on; 14 → the closing line of the account, and How this report was made; 15 → Later review.
