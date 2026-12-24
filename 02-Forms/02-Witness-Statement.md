# Witness Statement Form

*Form v1 · 2026-12-23 · Published for independent review · Not adopted · For use with Core Requirements v1 · Vocabulary: VOCAB.yml v1*

## What this is

A **witness statement** is a dated, written account, in the witness's own words, of something an institution did, failed to do, or threatened to do. It needs no proof, no special wording, no lawyer, and no one's permission (2.C.2). It does not need a registration record of the institution, and it does not need the author's name. An AI interview can prepare or reuse a card and link the safe shareable statement to it in one [record packet](Record-Packets.md); the witness never has to do this and may decline linkage.

> **This is not filed anywhere yet.** Saving the form creates a dated file on the author's device, nothing more. Nobody receives it, publishes it, or answers it unless the author sends it to someone. Most people use the [web form](https://witnessmark.org/witness-report/), the plain [Witness Statement Guide](../00-Reading/1-Something-Happened/Witness-Report-Guide.md) or the [AI witness interview](../00-Reading/1-Something-Happened/AI-Witness-Interview-Bundle.md). This page is the technical form.

**If anyone is in immediate danger, emergency services come first.** A statement is a record, not a rescue.

## What a statement is not

A statement does one job: it records what happened, as the witness tells it. The other jobs around it belong to other people, at other times, and none of them is asked of the witness (SCBP-08):

- **Receiving** it: checking for danger, deciding whether it amounts to a stop signal, placing records on hold. Under the Core Requirements this is the checking body's work; a stop signal needs no prescribed form, and the checking body records its facts (3.C.3).
- **Assessing** it: sorting each statement into fact, observation or allegation, and reading it against the Floors or a registration record.
- **Counting** it: grouping statements about the same power or place over time (7.5, 7.7).

So the statement has no report type, no stop-signal box, no proof table, and no review section. What the witness wants to happen is recorded in their own words; a receiver or an assessor reads it from there.

*The statement belongs to its author.* Whether to share it, and with whom, is the author's decision.

## Three rules

1. **What the witness saw or heard, what others told them, and public records.** What others told the witness is welcome, and says so: "the other drivers told me". Leaked or private material, and guesses, are left out.
2. **Roles, not names, in any copy that is shared.** "The arresting officer", "the caseworker". An office that only one person holds (the Sheriff, the Mayor) identifies that person, so in a shared copy conduct is attributed to the office or the institution ("the Sheriff's Office"). The author's own copy can keep names.
3. **Nothing is invented.** What is not known is written as **UNKNOWN**. A statement with honest gaps is more useful than one with none.

## Two copies

- **A private copy, for the author.** Names, places and contact details as the witness gave them; names are never asked for. Each person is named by role first, with any name after it in square brackets: "the manager at the front desk [name]". The first line is the "Private copy" line below, and the file name ends in `-PRIVATE.md`.

  `> **Private copy.** Names, places and contact details are kept as I gave them. Don't share this copy. Share the copy made for sharing.`

- **A copy to share.** The same statement without the bracketed names, and without anything else that points to a private person: the author's own name and contact (unless the author signs with their name), private addresses and phone numbers, a child's school, a made-up name that gives away a place. In the witness's own words, each one is replaced with its role in square brackets, such as `[the manager]`, and a line under the quote says so. The place is given only as precisely as is safe for the author: an address that could identify them is given as the town or region, or `withheld`. The file name has no `-PRIVATE`.

A lawyer, a legal aid service or an oversight body may need the private copy; that is the author's call. The private copy is never pasted into a new AI chat to strip it: that gives another company everything in it.

## Signing

- **With a name** (and, if wanted, a contact): carries the most weight. It can expose the author to retaliation.
- **With a made-up name**, used every time: allows follow-up, and statements can be linked over time. It suits most people.
- **With no name**: the most protection. It carries less weight and allows no follow-up.

The Core Requirements forbid any penalty for reporting (3.C.6), but no institution has adopted them, so against any institution today a statement brings visibility, not shelter. Legal protections come from the law where the author lives.

## How to save it

Save the copy to share as `SCBP-WR-{SUFFIX}-{YYYY-MM-DD}.md`, and the private copy as `SCBP-WR-{SUFFIX}-{YYYY-MM-DD}-PRIVATE.md`. SUFFIX is a short uppercase tag for the institution, such as `CITYPD`. The date is the incident date, or the date of writing if the incident date is UNKNOWN. Add `-A`, `-B` for more than one statement on the same day. The prefix `SCBP-WR` is shared with witness reports made with the earlier form, so both are numbered alike. The checker (`validate_record.py`) can test the file; it is optional.

---

## Statement template

Each italic prompt is replaced with the answer, in the witness's own way of saying it, or with UNKNOWN. "Anything else" can be left out. The fields under "Technical details" keep their names; the comment under each explains it.

````
> **What I saw and heard.** Written in good faith. It is an account, not a verdict.

# Witness Statement - [Institution] - [Incident date]

## What happened

*In your own words. It is kept exactly as you give it.*

> "…"

## When and where

*The day and time as you remember them, and the place, as exactly as you want to give it.*

## Who did it

*The office or company, by the name people know it by. Its people by role: "the manager", "the officer".*

## What it did to me

*Money, health, home, work, safety, fear. Anyone else it happened to, if you know.*

## What I want to happen

*In your own words.*

## What I have

*Letters, texts, emails, photos, receipts, case numbers, and where each is kept. Nothing is attached. Or NONE.*

## Anything else (optional)

*Anything else you want on the record: who else saw or heard it, whether you raised it before and what came of it, what others told you, whether it could spread or last.*

## Signed

- **Name:** *your name, a made-up name, or "no name"*
- **Contact:** *only if you want to be reached, or NONE*
- **How I am connected to them:** *for example tenant, customer, worker, neighbour*

As far as I know, this statement is true.

---

## Technical details

*For computers. Left as written.*

```yaml
report_id: SCBP-WR-{SUFFIX}-{YYYY-MM-DD}
# Name of this statement: SCBP-WR-, a short tag for the institution in CAPITALS, then the date it happened.
form: {name: witness-statement, version: v1, date: 2026-12-23}
# The form version used. Leave as written.
core_requirements: {version: v1, date: 2026-12-23}
# The Core Requirements version in force. Leave as written.
bundle: NONE
# Made with the AI interview? NONE if not. If so, the interview file's version and date: {version: x.y.z, date: YYYY-MM-DD}
vocab_version: v1
# The VOCAB.yml version whose values this statement uses. Leave as written.
institution_name: ""
# Which office or company? The name people know it by.
incident_date: YYYY-MM-DD
# When did it happen, or start? A date, or UNKNOWN.
incident_end_date: NONE
# Has it ended? NONE (no end date) | YYYY-MM-DD (the date it ended) | ongoing
filed_date: YYYY-MM-DD
# The date the statement was written.
location:
  description: ""
  # Where did it happen? For example "the leasing office, Maple Court, [CITY]".
  latitude: UNKNOWN
  # Map coordinates only if taken from a map app: decimal degrees | UNKNOWN | WITHHELD
  longitude: UNKNOWN
  precision: locality
  # How exact is the place? exact | approximate | locality (town or city) | region | withheld
identity_disclosure: pseudonymous
# How is it signed? identified (a name) | pseudonymous (a made-up name) | anonymous (no name)
status: ongoing
# Is it still going on? ongoing | resolved | unknown
record_id: NONE
# If known, the full registration card ID (SCBP-REG-...); an AI interview may prepare or reuse it. Otherwise NONE.
# Whoever links statements to records later can fill it in; the witness never has to.
power_id: UNKNOWN
# Only with a record_id: which power in it (P1, P2...). Otherwise UNKNOWN.
```
````

---

## After it is saved

- **Kept by its author.** Nothing is filed or published. If it is shared, a correction is made by a new version; the original is not replaced.
- **Deadlines first.** If a letter or notice gave a date to answer or appeal by, that date comes before anything else.
- **Other routes stay open.** Complaints, appeals, records requests and legal help are set out in [What You Can Do](../00-Reading/1-Something-Happened/What-You-Can-Do.md). A written statement tends to help with every one of them.
- **No one is expected to respond.** No institution has adopted the Core Requirements.
- **Ready to be counted later.** The technical details are in a fixed shape, with a stable ID, so that a future public place can hold the copy to share beside the institution's registration record and count it with others, without the witness rewriting anything.

## Witness reports made with the earlier form

Witness reports made with the Witness Report form v1 (2026-11-05) stay valid; each states its form version, and the checker reads them. That form is kept, for reading them, at [previous/02-Witness-Report-v1.md](previous/02-Witness-Report-v1.md). Its report types, proof table and review section now belong to the receiving and assessing work described in SCBP-08, not to the witness's document.
