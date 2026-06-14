# Stop Trigger / Violation Report Form

This is the form for filing a **Stop Trigger** — a structured public report that a specific
authority did, failed to do, or threatened to do something that violates SCBP-04 or exceeds
the authority's own declared bounds. The artifact produced is a **Violation Report**.

This form operationalizes **SCBP-08 (Civic Trigger Protocol)** the same way the Registration
form operationalizes SCBP-04. It is built to be filed by ordinary affected people — plain to
fill in, but with the same evidentiary discipline that protects everyone, including you.

---

## What this does

Filing a Stop Trigger does not by itself halt any authority. It does three things:

- Creates a durable public record that a specific concern was raised about a specific authority on a specific date (correctable; corrections preserved).
- Starts a documented **30-day response window** — the authority responds publicly, or the non-response itself becomes a finding.
- Cross-links to the authority's Mechanism Record if one exists, or stands alone if it doesn't.

The visibility is the mechanism. This is the public counterpart to an authority's private
"suggestion box": a record it cannot quietly discard.

---

## Who can file

Anyone affected. You don't need to be a lawyer, an expert, or a formal party, and the
authority does not need to have registered itself. You may file **identified**,
**pseudonymous** (a stable handle, no legal name), or **anonymous** (no identifying info) —
your choice (SCBP-08 §II).

Good-faith filing is protected under **R33**. Against an authority that has adopted the
framework, that protection is binding; against one that hasn't, the framework offers
*visibility, not shelter* — so weigh your disclosure level accordingly. If you experience
retaliation for filing, that retaliation can itself be the subject of a new Stop Trigger.

---

## Two rules that protect you and everyone named

These are not red tape — they are what keeps a Violation Report a protected public record
rather than an accusation that exposes *you* to liability:

1. **Public sources only.** Report what can be supported by public information (news, court
   filings, government records, your own first-hand observation). Don't include private,
   leaked, or speculative material. Every report carries a **PUBLIC SOURCES ONLY** banner.
2. **No personal names** (rule 5.5). Refer to people by **role or title** — "the Director,"
   "the arresting officer," "the caseworker" — never by personal name, anywhere in the
   report. The subject is the *institution*, not a person. This protects the people involved
   *and* protects you: naming an individual is what turns a structural report into a
   potential defamation claim. A missing name is a feature, not a gap.

Hold the line between **what is adjudicated or admitted** (a conviction, a signed settlement,
a final order — state as fact, with the source) and **what is alleged or your experience**
(state as an allegation or as "what I observed," never as established fact). The presumption
of innocence is not optional.

---

## How to file

Open a pull request adding your completed report to
[04-Registry/Violations/](../04-Registry/Violations/), using:

```
SCBP-VR-{IDENTIFIER}-{YYYY-MM-DD}.md
```

`{IDENTIFIER}` is a short tag for the authority (e.g., `CCCC-OH`); `{YYYY-MM-DD}` is the
incident date. Add `-A`, `-B`… if several are filed for the same authority on the same day.
If you can't use GitHub, email it to the maintainer (see TERMS.md) and it will be transcribed.

---

## Violation Report template

Copy everything in the box into your new file and fill it in. Partial is fine — only the
frontmatter (vr_id, dates, identifier) is strictly required. Leave anything you don't know as
`UNKNOWN`.

```
---
vr_id: SCBP-VR-{IDENTIFIER}-{YYYY-MM-DD}
mechanism_id: SCBP-REG-#### | NONE
authority_name: [The authority being reported]
trigger_class: tripwire | challenge        # see Section 2
incident_date: YYYY-MM-DD
filed_date: YYYY-MM-DD
identity_disclosure: identified | pseudonymous | anonymous
---

> **PUBLIC SOURCES ONLY.** This report is based on public information and/or the filer's
> own observation. It names no private individuals; people are referred to by role or title.
> It is a good-faith structural report, not a verdict or a finding of illegality.

# Violation Report — [Authority Name] — [Incident Date]

## SECTION 1 — The authority
- Authority name:
- Location / jurisdiction:
- Mechanism Record reference: [SCBP-REG-####, or NONE]

## SECTION 2 — Trigger class
Mark one (see SCBP-08 §I):
[ ] Tripwire — a defined harm threshold in the authority's Mechanism Record §4 was crossed
[ ] Challenge — other constitutional non-compliance (acted outside scope, obstructed a stop
    path, expired authorization, gamed/incomplete declarations, R33 retaliation)
(Aggregate triggers are not filed by hand — the registry initiates them automatically when
enough reports accumulate. See "Aggregate triggers" below.)

## SECTION 3 — What was observed
Plain language: what did the authority do, fail to do, or threaten to do? Give dates.
Describe people by role/title only.

## SECTION 4 — Which bound or protection is at stake
4a. Which bound was breached (mark all that apply):
[ ] A declared harm threshold was exceeded
[ ] The authority acted outside its authorized scope
[ ] A stop path was obstructed or made harder to use
[ ] The authority expanded without reauthorization
[ ] Someone was penalized for raising a concern (R33 retaliation)
[ ] Authorization has expired and operation continues
[ ] No defined stop path can halt this
[ ] A specific SCBP-04 rule was violated (which: R##)
[ ] Other:

4b. Which real-world protection or stop path *should* apply here? (your good-faith view —
    informational, not a legal conclusion). Pick from the categories in
    `05-Reference/03-Analytical-Standards/Stop-Path-Protections-Reference.md`, e.g.:
[ ] Due process / fair procedure        [ ] Public-records / transparency right
[ ] Anti-discrimination protection      [ ] Oversight body / Inspector General / ombudsman
[ ] Child protection                    [ ] Environmental protection / citizen-suit right
[ ] Whistleblower / anti-retaliation    [ ] Electoral / petition / recall
[ ] Other / not sure:

4c. What could be done about it — see the plain-language guide
    `What-You-Can-Do.md` for what each option means and how to start.
    (Informational only; this form is not legal advice.)

## SECTION 5 — Evidence basis
For each key claim, note where it comes from:
- Source(s): [public link/citation, or "first-hand observation"]
- Claim type: [ ] Fact (adjudicated/admitted)  [ ] My observation  [ ] Allegation/estimate
- Notes:

## SECTION 6 — Who is affected
Which people, groups, children, or environments are affected, and roughly how many.

## SECTION 7 — Filing context (optional, auto-noted by the registry)
Timestamp, your disclosure level, and channel are recorded as structural signals
(SCBP-08 §V) to help reviewers judge credibility. Nothing for you to fill in here.

## SECTION 8 — Response clock & cross-linking
The 30-day response window starts on the filed date. If a Mechanism Record exists, this
report links to it within 7 days. Non-response after 30 days is logged as a finding.

## SECTION 9 — Honesty & public-source assertions
[ ] I assert this is filed in good faith.
[ ] I assert it rests on public sources and/or my own observation — nothing private,
    leaked, or speculative.
[ ] I assert no private individual is named; people are referred to by role/title only.
[ ] I have kept adjudicated fact separate from allegation.

## SECTION 10 — Good-faith / anti-weaponization
[ ] I am not filing this to harass, and I understand bad-faith filing is itself a misuse
    of the trigger (SCBP-08 §IX).
[ ] I understand good-faith filing is protected under R33.

## SECTION 11 — Submitter (optional)
- Name (optional — anonymous filing is fine):
- Contact (optional, for updates):
- Relationship to the authority (optional):

---

*Filed under the Bounded Power Framework — PUBLIC SOURCES ONLY*
*Good-faith filing is protected under R33 of the Structural Constitution*
```

---

## What happens after filing

- **Immediately:** public on merge; permanent in registry history; cannot be deleted.
- **Within 7 days:** if a Mechanism Record exists, this report is cross-linked from it.
- **Within 30 days:** the authority is presumed notified by the public record. A documented
  response — acknowledgment, explanation, evidence of compliance, internal review — is the
  expected good-faith response. Non-response is logged as a finding.
- **After review:** stakeholders from the affected-party categories may convene a review
  (SCBP-08 §VI); findings are recorded alongside the report.

## Aggregate triggers

If independent reports against the same authority within any 90-day period reach that
authority's declared aggregate threshold (Mechanism Record §10.7, bounded by SCBP-09 §II),
the registry automatically initiates an Aggregate-class review. With no Mechanism Record there
is no declared threshold — affected stakeholders may convene a review at any count, and the
absence of a threshold is itself a finding under R69 (burden of proof on the authority).

## Filing against an authority with no Mechanism Record

You can still file. Use `mechanism_id: NONE` and include whatever identifying detail you have.
The report cites SCBP-04 rules directly. The absence of a Mechanism Record is itself a
structural finding: the authority operates without disclosed scope, thresholds, or stop paths.

---

*Stop Trigger / Violation Report Form — operationalizes SCBP-08*
*All submissions become durable public records*
*Good-faith filing is protected under Rule R33 of the Structural Constitution*
