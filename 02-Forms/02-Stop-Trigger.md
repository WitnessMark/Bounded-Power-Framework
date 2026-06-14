# Stop Trigger / Violation Report Form

This is the form for filing a **Stop Trigger** — a structured public report that a specific
authority did, failed to do, or threatened to do something that violates SCBP-04 or exceeds
the authority's own declared bounds. The artifact produced is a **Violation Report**.

This form operationalizes **SCBP-08 (Civic Trigger Protocol)** the same way the Registration
form operationalizes SCBP-04. It is built to be filed by ordinary affected people — plain to
fill in, but with the same evidentiary discipline that protects everyone, including you. It is
designed to hold a *complete* record of an incident, so everything relevant lives in one place.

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
authority does not need to have registered itself. Good-faith filing is protected under
**R33**; if you experience retaliation for filing, that retaliation can itself be the subject
of a new Stop Trigger.

### Choosing your disclosure level (please read before you file)

You may file three ways. There is no wrong choice — but each has consequences worth knowing:

- **Identified** (legal name + contact): most credible to reviewers, and the only mode that
  keeps real legal options open later. Trade-off: it exposes you to possible retaliation.
- **Pseudonymous** (a stable handle, no legal name): **the recommended balance for most
  people.** You can be contacted for follow-up and your reports can be linked over time, with
  no legal name exposed.
- **Anonymous** (nothing identifying): maximum protection from retaliation. Trade-offs: it
  carries less weight with reviewers, can't be followed up, gives you no standing if it ever
  becomes a legal claim, and is the mode most easily abused by bad actors (the registry
  publishes structural "signals" to help reviewers judge — see SCBP-08 §V).

**Verification token (optional — keeps anonymity *and* future options).** If you file
anonymously or pseudonymously but want to be able to *prove later* that a report was yours —
for example, to step forward and join a legal action — use a commit-and-reveal token:

1. Make up a long secret phrase only you know (e.g., a random sentence).
2. Run it through any free "SHA-256 generator" (search that term), copy the resulting code.
3. Put **only that code** in the report's `verification_hash` field. Keep the secret phrase private.
4. Later, revealing the secret phrase — which anyone can re-hash and confirm matches —
   proves you were the original filer, without ever publishing your identity now.

(If you file by email instead of GitHub, the maintainer can issue you a token the same way.)

---

## Two rules that protect you and everyone named

These keep a Violation Report a protected public record rather than an accusation that exposes
*you* to liability:

1. **Public sources only.** Report what can be supported by public information (news, court
   filings, government records, your own first-hand observation). No private, leaked, or
   speculative material. Every report carries a **PUBLIC SOURCES ONLY** banner.
2. **No personal names** (rule 5.5). Refer to people by **role or title** — "the Director,"
   "the arresting officer," "the caseworker" — never by personal name, anywhere. The subject
   is the *institution*, not a person. This protects the people involved *and* protects you.

Keep **adjudicated/admitted fact** (a conviction, a signed settlement, a final order — state
as fact, with the source) separate from **allegation or your own experience** (state as an
allegation or "what I observed," never as established fact). The presumption of innocence is
not optional.

---

## How to file

Open a pull request adding your completed report to
[04-Registry/Violations/](../04-Registry/Violations/), using:

```
SCBP-VR-{IDENTIFIER}-{YYYY-MM-DD}.md
```

`{IDENTIFIER}` is a short tag for the authority (e.g., `CCCC-OH`); `{YYYY-MM-DD}` is the
incident date. Add `-A`, `-B`… for multiple same-day filings. No GitHub? Email it to the
maintainer (TERMS.md) to be transcribed.

---

## Violation Report template

Copy everything in the box into your new file and fill it in. Partial is fine — only the
frontmatter is strictly required. Leave anything you don't know as `UNKNOWN`. The optional
documentation fields exist so you *can* capture the whole incident in one place; skip any that
don't apply.

```
---
vr_id: SCBP-VR-{IDENTIFIER}-{YYYY-MM-DD}
mechanism_id: SCBP-REG-#### | SCBP-NNNN-{SUFFIX} (pending record) | NONE
pending_record_issue: #<issue number if you opened one> | NONE
authority_name: [The authority being reported]
trigger_class: tripwire | challenge        # see Section 2
incident_date: YYYY-MM-DD
filed_date: YYYY-MM-DD
identity_disclosure: identified | pseudonymous | anonymous
verification_hash: [optional SHA-256 of your secret phrase, or NONE]
status: ongoing | resolved | unknown
---

> **PUBLIC SOURCES ONLY.** Based on public information and/or the filer's own observation.
> Names no private individuals; people are referred to by role or title. A good-faith
> structural report, not a verdict or a finding of illegality.

# Violation Report — [Authority Name] — [Incident Date]

## SECTION 1 — The authority (identify it precisely — you are attesting to this)
- Full legal name:
- Common name / acronym (e.g., SHPD):
- Jurisdiction — country / region (state) / locality:
- Address or official URL:
- Mechanism Record reference: [SCBP-REG-#### if one exists; or the pending record ID
  SCBP-NNNN-{SUFFIX}, e.g. SCBP-NNNN-SHPD-OH; or NONE — see "If no record exists yet" below]

## SECTION 2 — Trigger class
Mark one (see SCBP-08 §I):
[ ] Tripwire — a defined harm threshold in the authority's Mechanism Record §4 was crossed
[ ] Challenge — other constitutional non-compliance (outside scope, obstructed stop path,
    expired authorization, gamed/incomplete declarations, R33 retaliation)
(Aggregate triggers are initiated automatically by the registry — see "Aggregate triggers".)

## SECTION 3 — What happened (the incident record)
3a. **Summary** — plain language: what did the authority do, fail to do, or threaten to do?
    (People by role/title only.)
3b. **Timeline / chronology** — events in order, with dates/times where known.
3c. **Location** — where it happened.
3d. **Witnesses** — by role or relationship only (e.g., "two other tenants"), never names.
3e. **Impact** — concrete consequences for the affected (what actually resulted).
3f. **Prior attempts to resolve** — did anyone raise this with the authority? What was the
    response, or was there none?
3g. **Desired remedy** — what would address it (optional).
3h. **Related reports / records** — other VRs, case numbers, or Mechanism Records, if any.

## SECTION 4 — Which bound or protection is at stake
4a. Which bound was breached (mark all that apply):
[ ] A declared harm threshold was exceeded
[ ] Acted outside authorized scope
[ ] A stop path was obstructed or made harder to use
[ ] Expanded without reauthorization
[ ] Someone was penalized for raising a concern (R33 retaliation)
[ ] Authorization expired and operation continues
[ ] No defined stop path can halt this
[ ] A specific SCBP-04 rule was violated (which: R##)
[ ] Other:

4b. Which real-world protection or stop path *should* apply? (your good-faith view —
    informational, not a legal conclusion). See the menu in
    `../05-Reference/03-Analytical-Standards/Stop-Path-Protections-Reference.md`:
[ ] Due process / fair procedure        [ ] Public-records / transparency right
[ ] Anti-discrimination protection      [ ] Oversight body / Inspector General / ombudsman
[ ] Child protection                    [ ] Environmental protection / citizen-suit right
[ ] Whistleblower / anti-retaliation    [ ] Electoral / petition / recall
[ ] Other / not sure:

4c. What could be done about it — plain-language guide:
    `../00-Reading/07-What-You-Can-Do.md` (what each option is and how to start).
    Informational only; this form is not legal advice.

## SECTION 5 — Evidence
5a. **Evidence basis** — for each key claim:
    - Source(s): [public link/citation, or "first-hand observation"]
    - Claim type: [ ] Fact (adjudicated/admitted) [ ] My observation [ ] Allegation/estimate
5b. **Evidence inventory** — list what exists even if not attached (e.g., "email dated …,"
    "police report #…," "two photos," "council-meeting minutes"). Note where each can be found.

## SECTION 6 — Who is affected
Which people, groups, children, or environments are affected, and roughly how many.

## SECTION 7 — Filing context (auto-noted by the registry)
Timestamp, disclosure level, and channel are recorded as structural signals (SCBP-08 §V) to
help reviewers judge credibility. Nothing to fill in here.

## SECTION 8 — Response clock & cross-linking
The 30-day response window starts on the filed date. If a Mechanism Record exists, this report
links to it within 7 days. Non-response after 30 days is logged as a finding.

## SECTION 9 — Honesty & public-source assertions
[ ] Filed in good faith.
[ ] Rests on public sources and/or my own observation — nothing private, leaked, or speculative.
[ ] No private individual is named; people referred to by role/title only.
[ ] Adjudicated fact kept separate from allegation.

## SECTION 10 — Good-faith / anti-weaponization
[ ] Not filed to harass; I understand bad-faith filing is a misuse of the trigger (SCBP-08 §IX).
[ ] I understand good-faith filing is protected under R33.

## SECTION 11 — Submitter (optional)
Disclosure level (from frontmatter): identified | pseudonymous | anonymous
- Name or stable handle (optional — anonymous is fine):
- Contact (optional, for updates):
- Relationship to the authority (optional):
- Verification token used? [ ] yes (hash in frontmatter) [ ] no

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
authority's declared aggregate threshold (Mechanism Record §10.7, bounded by SCBP-09 §II), the
registry automatically initiates an Aggregate-class review. With no Mechanism Record there is
no declared threshold — affected stakeholders may convene a review at any count, and the
absence of a threshold is itself a finding under R69 (burden of proof on the authority).

## If no record exists yet for this authority

**You can still file immediately** — use `mechanism_id: NONE`. The report cites SCBP-04 rules
directly, and the absence of a record is itself a structural finding: the authority operates
without disclosed scope, thresholds, or stop paths.

**But creating the record first makes your report much stronger — and it's encouraged.** A
Mechanism Record pins down exactly *which* authority this is — which "police force," in which
jurisdiction — attested by you, and it lets future reports aggregate against it. If you got
this far on GitHub, you can do this:

1. Follow the **Citizen Inquiry Guide** (`../00-Reading/05-Citizen-Inquiry-Guide.md`). It
   walks you through using the **AI Registration Bundle**
   (`../00-Reading/06-AI-Registration-Bundle.md`) to generate the record from public sources.
2. The record's filename is `SCBP-NNNN-{SUFFIX}.md` — e.g. `SCBP-NNNN-SHPD-OH.md`. **You do
   not assign a number — leave `NNNN` exactly as written.** The descriptive suffix (`SHPD-OH`)
   already identifies the authority, so the ID works as a handle even before a number exists.
3. Submit the record as a GitHub issue (or pull request).
4. In your Stop Trigger, set `mechanism_id: SCBP-NNNN-SHPD-OH (pending record)` and, if you
   opened an issue, fill in `pending_record_issue: #<issue number>`.
5. The maintainer assigns the real `SCBP-REG-####` when the record is filed and links your
   Stop Trigger to it (the authority-after-citizen rule).

The bundle enforces public-sources-only and the no-names rule, so a record you generate
follows the same discipline as every other record in the registry.

---

*Stop Trigger / Violation Report Form — operationalizes SCBP-08*
*All submissions become durable public records*
*Good-faith filing is protected under Rule R33 of the Structural Constitution*
