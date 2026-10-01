---
mechanism_id: SCBP-REG-0025
mechanism_name: "Cuyahoga County Board of Elections"
authority_acronym: "CCBOE"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - government
authority_classification: direct
country: US
region: OH
subregion: Cuyahoga County
primary_postal_code: 44114
primary_address: "1803 Superior Avenue, Cleveland, OH 44114"
primary_url: "https://boe.cuyahogacounty.gov"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: UNKNOWN
expiration_date: UNKNOWN
renewal_interval_years: 4
funding_types:
  - local_government_mandatory
funding_concentration_max_pct: 100
affected_party_categories:
  - general_public
  - residents_of_geographic_area
affected_population_estimate: 1000000
non_consenting_population_estimate: 900000
entity_size: large
geographic_specificity: single_county
geographic_reach: "Cuyahoga County, Ohio, United States"
aggregate_threshold_count: 25
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - communicative_suppression
  - informational_sovereignty
algorithmic_decision_systems_used: unknown_or_partial
dependency_count_type1: 2
dependency_count_type2: 4
dependency_count_type3: 3
capture_risk_identified: true
disclosure_completeness_assertion: false
update_obligation_committed: false
discoverability_acknowledged: false
burden_of_proof_acknowledged: false
anti_weaponization_acknowledged: false
---

> ⚠️ **AI-GENERATED · UNVERIFIED · MAY CONTAIN FABRICATED FACTS.** This record was produced by an AI from public sources and has **not** been checked by any human. It may contain invented or inaccurate statements — including fabricated case citations, dates, statutes, names, or events — presented in a confident, authoritative tone. **Do not rely on anything in this record as fact.** It is an unverified structural draft pending human verification, not a finding, an assessment, or an allegation.
>
> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party from publicly available information and has **not** been confirmed by the authority it describes. Declarations attributed to the authority below (thresholds, stop paths, commitments) are reconstructions by the record's author, not statements the authority has made. `produced_by: ai`.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

# Mechanism Record — Cuyahoga County Board of Elections (CCBOE)

*Bounded Power Framework · Registration Form v1.0 · filed_by: third_party · produced_by: ai*

---

## SECTION 1 — What is this authority?

> *ANNOTATION (scoping):* Scoped as a **single bounded mechanism** — one county election-administration agency operating under one statutory framework (Ohio Revised Code Title 35), one appointed board, one director, and one chief supervising official (the Ohio Secretary of State). It is not a composite or whole-government entity, so this record runs in one pass without a scoping question. The agency does carry out several somewhat-distinct instruments (voter-registration roll maintenance, ballot adjudication, candidate/petition qualification, polling-place administration); these share one statutory base, one decision-making body, one harm profile, and one set of stop paths, so they are recorded as facets within §1.2 and §3.2 rather than decomposed into separate records. A reviewer who wants per-instrument granularity could instead decompose this into sibling records (each `SCBP-REG-NNNN`), anchoring this number to the core direct mechanism.

> *ANNOTATION (identifier):* The filing input "0029 · CCBOE-OH" was read as a custodian-supplied sequence number and descriptive suffix from a filing plan (step 7.5), so `SCBP-REG-0025` and suffix `CCBOE-OH` appear in the `mechanism_id`, the filename, and below. If the filer is **not** the registry custodian, revert the `mechanism_id` and filename to the literal placeholder `NNNN`. Idempotency was not verifiable from inside this session: if a record about this authority already exists in `04-Registry/`, treat this as a re-evaluation (step 9), not a new filing.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      Cuyahoga County Board of Elections (CCBOE).

1.2 — Functional description:
      The authority administers public elections within a single Ohio
      county. In plain functional terms it can:
      - Accept, reject, update, and cancel individual voter
        registrations, and conduct list maintenance that removes
        electors from the active rolls.
      - Determine the validity of cast ballots in specific instances:
        it accepts or rejects absentee (mail) ballots and adjudicates
        provisional ballots, deciding whether an individual ballot is
        counted.
      - Qualify or disqualify candidates and ballot questions for the
        county's ballots by accepting or rejecting nominating
        petitions and ruling on protests (R.C. 3501.39, 3513.05,
        Chapter 3515).
      - Establish precincts and polling locations, appoint and remove
        precinct election officials, and conduct early in-person and
        Election-Day voting.
      - Canvass returns and certify official results for offices and
        questions within the county; conduct recounts and
        post-election audits as required.
      The authority does not levy fines, detain persons, or apply
      physical force. Its binding actions are administrative
      determinations affecting electoral participation. Suspected
      criminal conduct is referred to prosecuting authorities; the
      authority does not itself prosecute.

1.3 — Authority classification:
      [X] Direct — it issues binding administrative determinations
          (registration status, ballot acceptance/rejection, candidate
          and petition qualification, certification of results).
      [ ] Indirect
      [ ] Both
      ANNOTATION: The authority's certified results and published voter
      data are read and operationalized by others (see §3.5), an
      indirect-output dimension, but that is the product of its direct
      function rather than a separate advisory/scoring role. Classified
      direct; downstream propagation recorded in §3.5 and §9.5.

1.4 — Domain (select primary; mark others if applicable):
     [X] Government
     [ ] Economic
     [ ] Technology
     [ ] Infrastructure
     [X] Data / Information  (secondary — maintains a large standing
         voter-records database; see §4.6, §7)
     [ ] Education
     [ ] Healthcare
     [ ] Cultural / Religious
     [ ] Voluntary association
     [ ] Criminal Justice
     [ ] Standards-setting (technical / scientific / classification)
     [ ] Other (describe):
     ANNOTATION: Primary domain recorded as government in the YAML;
     the data/information dimension is captured in the relevant
     harm and metric sections rather than as a second YAML domain.

1.5 — Statutory or constitutional basis:
      - Ohio Revised Code Title 35 (Elections), Chapter 3501,
        especially R.C. 3501.06 (a board of elections of four
        electors in each county, appointed by the Secretary of State,
        two from each of the two major political parties, four-year
        staggered terms) and R.C. 3501.11 (enumerated board duties).
      - R.C. 3501.05 — the Secretary of State as Ohio's chief
        election official, who issues binding directives and
        advisories the board must follow.
      - Federal overlays: the National Voter Registration Act (NVRA),
        the Help America Vote Act (HAVA), and the Voting Rights Act
        (VRA) constrain registration, list maintenance, accessibility,
        and non-discrimination.
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): ORC Title 35 (esp. 3501.06: a four-member county board appointed by the Secretary of State, two from each major party; 3501.11 director/deputy of opposite parties; SOS tie-break); HAVA; the Voting Rights Act; the Cuyahoga BOE's public materials. Link: https://codes.ohio.gov/ohio-revised-code/section-3501.06 — "a board of elections consisting of four qualified electors of the county, who shall be appointed by the secretary of state"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description (registration accept/reject/cancel and list maintenance, absentee/provisional ballot adjudication, candidate/ballot-question qualification, precinct/polling administration, canvass/certification, recounts/audits) and the "direct" classification verified against ORC Title 35; the binding actions are administrative, with no power to fine, detain, or use force. The bipartisan 2-2 structure and SOS appointment/tie-break are statutory. (Sources are ORC Title 35 (esp. 3501.06), the Secretary of State's directives, and the Cuyahoga BOE's public materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat the board as an indirect arm of the Secretary of State (whose representatives the members are); the record keeps "direct" because its registration/ballot rulings bind individuals.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [X] General public (no opt-in required to be affected)
     [X] Residents of defined geographic area: residents and
         electors of Cuyahoga County, Ohio.
     [ ] Customers / voluntary service users
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [ ] Criminal justice involved individuals
     [ ] Children / minors
     [ ] Vulnerable populations (specify):
     [ ] Future generations
     [X] Non-consenting third parties: every eligible county resident
         is subject to the authority's roll-maintenance and
         election-administration determinations without individually
         opting in (see §2.3).

2.2 — Approximate number of people directly affected:
      ASSUMPTION: ~1,000,000 voting-eligible residents of the county.
      The authority reported nearly 900,000 registered voters as of
      October 2025 (public reporting); the voting-eligible population
      is somewhat larger. County resident population was 1,264,817 at
      the 2020 Census. The ~1,000,000 figure approximates the
      voting-eligible population the authority acts upon.

2.3 — Of the affected population, what number/proportion are
      non-consenting:
      ASSUMPTION: ~900,000 (substantially all of the registered
      electorate, and effectively the full eligible electorate).
      Casting a ballot is voluntary, but the authority's determinations
      about registration status, list maintenance, ballot validity, and
      the conduct of elections apply to eligible residents whether or
      not they choose to vote, and an individual cannot exit the
      authority's jurisdiction while remaining a county resident who
      wishes to participate. Per the framework's test ("can they
      meaningfully leave," not "did they sign up"), the eligible
      electorate is recorded as non-consenting.

2.4 — Vulnerable population specifics:
      Does this authority act upon any of the following?
      [X] Children (under age of majority): limited — 17-year-olds may
          register and may vote in a primary if they will be 18 by the
          general election (Ohio law); the authority processes these
          registrations.
      [ ] Patients during medical care
      [ ] Detained or confined persons
      [ ] Persons in coercive economic relationships
      [X] Persons unable to advocate for themselves due to disability,
          incapacity, or circumstance: voters needing accessibility
          accommodations; protective measures include HAVA-mandated
          accessible voting equipment and curbside/assisted options.
      ANNOTATION: The authority operates an address-redaction process
      for qualifying public-safety personnel (records withheld from the
      public voter query), a protective measure relevant to §4.6.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): Cuyahoga County registered-voter rolls (~900,000) and the eligible-elector population; the record's ~1,000,000 affected / ~900,000 non-consenting estimates. Link: https://codes.ohio.gov/ohio-revised-code/section-3501.11 — "Each board of elections shall exercise by a majority vote all powers granted to the board by Title XXXV of the Revised Code"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is the county's registered and eligible voters (~900,000 registered); all are non-consenting in the framework's sense (registration and ballot decisions apply without opt-in). The figure anchors the §10.7 threshold range. (Sources are ORC Title 35 (esp. 3501.06), the Secretary of State's directives, and the Cuyahoga BOE's public materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could scope to voters actually subject to a contested ruling (rejected ballot, cancelled registration) rather than the full electorate; the record uses the electorate.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      [ ] Single municipality
      [ ] Multi-municipality
      [X] Single county/parish: Cuyahoga County, Ohio.
      [ ] Multi-county
      [ ] Single state/province
      [ ] Multi-state/multi-province
      [ ] Single nation
      [ ] Multi-national
      [ ] Global

3.2 — Coercive ceiling:
      The strongest actions the authority can take against a person,
      organization, or system, with their limits:
      - Cancel or reject a voter's registration, removing the elector
        from the active rolls, subject to NVRA and Ohio
        list-maintenance procedure and notice requirements.
      - Reject an individual absentee or provisional ballot, with the
        effect that the ballot is not counted, subject to statutory
        cure and adjudication procedures.
      - Reject a nominating petition or sustain a protest, with the
        effect that a candidate or ballot question does not appear on
        the county's ballot (R.C. 3501.39, 3513.05).
      - Certify or decline to certify county results within statutory
        canvass procedures.
      The ceiling does not extend to monetary penalties, detention,
      search, seizure, or physical force. The authority's binding
      effect is administrative exclusion from, or non-counting within,
      electoral participation in specific instances — not criminal or
      civil sanction.

3.3 — Resource ceiling:
      Maximum operating budget: UNKNOWN (county-appropriated;
      specific current figure not confirmed from public sources).
      Maximum staff (FTE): UNKNOWN for permanent staff; the authority
      additionally engages thousands of temporary bipartisan precinct
      election officials for each election.
      Maximum data systems and data volume: a standing county voter
      database covering ~900,000 registrants, integrated with Ohio's
      statewide registration system; specific volumes UNKNOWN.

3.4 — Explicit exclusions — what this authority may NOT do:
      [X] Geographic exclusions: may not act outside Cuyahoga County.
      [X] Action exclusions: may not impose fines, detain, or use
          force; may not adopt rules inconsistent with law or with the
          Secretary of State's directives/advisories (R.C. 3501.11(E));
          may not prosecute.
      [X] Data exclusions: must withhold redacted addresses of
          qualifying public-safety personnel from the public voter
          query; otherwise Ohio voter-registration data is largely a
          public record by statute.
      [X] Procedural exclusions: binding actions require the four-member
          board acting as a body; staff functions are performed under a
          bipartisan two-person structure.
      [ ] Temporal exclusions
      [ ] Other exclusions
      ANNOTATION: Reconstructed from statute and the authority's public
      materials; not an exclusion list the authority has itself filed.

3.5 — Indirect influence boundaries:
      Outputs that materially influence decisions made by others:
      - Certified county results — used by the Secretary of State and
        canvassing bodies to seat officeholders and resolve ballot
        questions.
      - Published voter-registration data and registered-voter lists —
        downloaded and used by campaigns, parties, researchers, and
        jurors-source and other administrative processes.
      - Voter status / polling-place information — relied on by
        individual voters to participate.

3.6 — Anti-proxy declaration:
      For effects the authority may not directly produce (e.g.,
      criminal sanction), it does not use proxies or behavioral
      substitutes to achieve them; suspected offenses are referred to
      separate prosecuting authorities rather than acted on internally.
      ANNOTATION: Reconstructed; not an authority-filed declaration.
```

*Rules addressed: R04, R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII, §VIII.*

---

### Evidence Basis — Section 3

```text
Source(s): ORC Title 35 (the board's enumerated powers - registration, ballot validity, candidate/question qualification under R.C. 3501.39/3513.05/Ch. 3515, canvass/certification, recount/audit); the limit that it does not adjudicate, fine, detain, or use force. Link: https://codes.ohio.gov/ohio-revised-code/section-3501.11 — "Each board of elections shall exercise by a majority vote all powers granted to the board by Title XXXV of the Revised Code"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is administrative-electoral: accept/reject/cancel registrations, accept/reject absentee and provisional ballots, qualify/disqualify candidates and questions, certify results, and conduct recounts/audits - each binding on the voter or candidate but bounded by statute, SOS directive, and judicial review. (Sources are ORC Title 35 (esp. 3501.06), the Secretary of State's directives, and the Cuyahoga BOE's public materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat the disenfranchisement potential (erroneous cancellation/rejection) as the operative ceiling rather than the routine administrative one; the record records both.
```

---

## SECTION 4 — What harms can it cause?

> *Filer note:* In this third-party record, every threshold below is a **reconstructed candidate** proposed by the record's author from public information — not a commitment the authority has declared. They are marked accordingly.

```
4.1 — Bodily harm threshold:
      [X] Not applicable — justification: the authority's binding
          actions are administrative (registration, ballot
          adjudication, candidate qualification, election conduct) and
          involve no physical contact, detention, or force. A
          contesting party may file a Challenge under SCBP-08.

4.2 — Agency impairment threshold:
      (Restrictions on someone's ability to participate in governance,
      access correction processes, or exercise rights)
      CANDIDATE threshold (reconstructed): review is triggered if, in
      any election, the share of provisional or absentee ballots
      rejected exceeds the statewide rejection rate for comparable
      ballots by a defined margin; or if registration cancellations
      later determined erroneous through the restoration/appeal process
      exceed a defined per-cycle rate.
      [ ] Not applicable
      ANNOTATION: This is the authority's central harm category — its
      function directly governs the exercise of the franchise. The
      benchmark figures are left as defined placeholders because the
      author cannot set the authority's threshold on its behalf.

4.3 — Ecological damage threshold:
      Reversible sub-threshold cost:
      [X] Not applicable — justification: the authority has no
          ecological function or output.
      Irreversible ecological floor (R82):
      [X] None — basis: no activity of an election-administration
          agency authorizes, causes, or accumulates toward an
          irreversible ecological threshold.

4.4 — Generational binding threshold:
      [X] Not applicable — justification: the authority does not bind
          future generations to obligations they cannot revise. Elected
          officials seated via certified results may do so, but those
          are downstream acts of other authorities, not of this one.

4.5 — Communicative suppression threshold:
      (Suppression, distortion, or monopolization of information others
      need to protect themselves or participate)
      CANDIDATE threshold (reconstructed): review is triggered if
      official voter-facing information published by the authority
      (polling locations, deadlines, ballot status) is found materially
      inaccurate at a rate, or with an effect on participation, beyond a
      defined tolerance in any election.
      [ ] Not applicable
      ANNOTATION: Reconstructed candidate; the authority controls
      official county election information, a genuine information
      dependency for voters.

4.6 — Informational sovereignty threshold:
      (Permanent or indefinite informational indexing of individuals)
      CANDIDATE threshold (reconstructed): review is triggered on any
      unauthorized disclosure of a record withheld under the
      address-redaction program, or any breach exposing protected voter
      data beyond what Ohio law makes a public record.
      [ ] Not applicable
      ANNOTATION: The authority maintains standing, indefinitely
      retained personal records on ~900,000 individuals; much is public
      record by Ohio statute, which bounds but does not eliminate this
      category.

4.7 — Additional harm thresholds:
      Category name: Electoral-result integrity.
      CANDIDATE threshold (reconstructed): review/recount is triggered
      when a post-election audit discrepancy or a contest margin falls
      within Ohio's statutory audit and automatic-recount provisions
      (Chapter 3515 and the Secretary of State's audit directives).
      ANNOTATION: Reconstructed; references existing statutory
      mechanisms rather than a new authority-declared threshold.

4.8 — Threshold change-log commitment:
      [ ] Yes — committed
      [X] Cannot commit — explain: this is a third-party record; the
          author cannot commit the authority to a change-log. Recorded
          as a gap for the authority to address if it files.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] No effect — basis: §4.1 not applicable; no direct physical-contact pathway.
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Ohio Secretary of State; The Ohio and federal courts; The bipartisan board structure (internal adversarial check); none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Ohio Secretary of State; The Ohio and federal courts; The bipartisan board structure (internal adversarial check); none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Ohio Secretary of State; The Ohio and federal courts; The bipartisan board structure (internal adversarial check); none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] Could affect — pathway: communicative-suppression pathway declared in §4.5; safeguard: independent stop paths declared in §5 — Ohio Secretary of State; The Ohio and federal courts; The bipartisan board structure (internal adversarial check); none may rely on an emergency/necessity exception (R83).
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: indefinite retention or classification of individuals with no built-in exit; safeguard: independent stop paths declared in §5 — Ohio Secretary of State; The Ohio and federal courts; The bipartisan board structure (internal adversarial check), plus any removal/expiration process; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 R82 none and no generational binding.

```

*Rules addressed: R07, R08, R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): The disenfranchisement pathways - erroneous registration cancellation (with the restoration/appeal process), wrongful absentee/provisional rejection, and materially wrong voter information (polling locations, deadlines, ballot status); HAVA's provisional-ballot safeguard. Link: https://codes.ohio.gov/ohio-revised-code/section-3501.11 — "Each board of elections shall exercise by a majority vote all powers granted to the board by Title XXXV of the Revised Code"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates centered on disenfranchisement - elevated provisional/absentee rejection rates, registration cancellations later found erroneous, and materially inaccurate voter information; the board has no bodily or ecological harm pathway. (Sources are ORC Title 35 (esp. 3501.06), the Secretary of State's directives, and the Cuyahoga BOE's public materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note individual disenfranchisement is hard to detect in aggregate certification data; the record records the rejection/cancellation rates as the measurable signal.
```

---

## SECTION 5 — What stops it?

```
STOP PATH 1 — Ohio Secretary of State
  Who can activate it: the Ohio Secretary of State (a state officer,
    not part of the county board).
  Trigger condition: both — the Secretary may issue binding directives,
    may break a deadlocked (2-2) board vote whose decision is final
    (R.C. 3501.11), and may summarily remove or suspend any board
    member, the director, deputy director, or any employee
    (R.C. 3501.16).
  What "stopped" means: a specific board action can be directed,
    overridden, or halted; personnel can be suspended or removed; the
    board's discretion is constrained by directive.
  Independence justification: the Secretary of State is a separately
    elected state official outside the county board's reporting line
    and is its appointing and supervising authority.
  Post-stop review process and timeline: directives and removals are
    public acts reviewable in the Ohio courts; timelines are
    case-specific.

STOP PATH 2 — The Ohio and federal courts
  Who can activate it: any party with standing (a voter, candidate,
    party, or the public) via mandamus or injunction in the Ohio
    courts, election contests under R.C. Chapter 3515, or federal suit
    under the VRA/NVRA/HAVA and the U.S. Constitution.
  Trigger condition: judgment-based, on a filed claim.
  What "stopped" means: a court may compel or prohibit a specific
    action, invalidate a determination, or order a remedy up to setting
    aside a contested result.
  Independence justification: the judiciary is a separate branch,
    structurally independent of both the county board and the
    Secretary of State.
  Post-stop review process and timeline: ordinary appellate review;
    election matters are frequently expedited.

STOP PATH 3 — The bipartisan board structure (internal adversarial check)
  Who can activate it: either party's two board members.
  Trigger condition: a binding action requires the four-member board;
    a 2-2 split blocks unilateral action pending referral to the
    Secretary of State.
  What "stopped" means: a proposed action does not take effect within
    the board.
  Independence justification: partial — the two parties are independent
    of each other, so this checks unilateral partisan action, but it is
    internal to the authority and is not a substitute for the externally
    independent paths above. Recorded honestly as a partial check.
  Post-stop review process and timeline: deadlocks are referred to the
    Secretary of State (Stop Path 1).

5.4 — Penalty for activating stop:
      [X] Confirmed — no penalty applies: statutory directives,
          removals, court actions, and board votes carry no penalty for
          good-faith use.

5.5 — Stop-path independence verification:
      [X] Yes — Stop Paths 1 and 2 operate without the authority's
          cooperation: the Secretary of State may direct or remove
          regardless of the board's assent, and a court may order relief
          regardless of the board's position. Stop Path 3 is internal
          and is not relied on for independence.

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged
      ANNOTATION: Not checked — third-party record; the author cannot
      acknowledge on the authority's behalf.
```

*Rules addressed: R13, R15, R23, R24, R32 (Independent Stop Authority), R33.*

---

### Evidence Basis — Section 5

```text
Source(s): The Ohio Secretary of State (directives, tie-break, removal of members/employees); the courts (election challenges, R.C. Ch. 3515 recounts, ballot-access litigation); the bipartisan 2-2 board structure itself; HAVA/VRA. Link: https://codes.ohio.gov/ohio-revised-code/section-3501.06 — "a board of elections consisting of four qualified electors of the county, who shall be appointed by the secretary of state"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the Secretary of State (the members are the SOS's representatives, and the SOS breaks 2-2 deadlocks and can remove members), the courts, the deliberately bipartisan board structure, and federal voting law - checks both internal (bipartisan deadlock) and external (SOS, courts). (Sources are ORC Title 35 (esp. 3501.06), the Secretary of State's directives, and the Cuyahoga BOE's public materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the SOS tie-break makes the board ultimately answerable to a partisan statewide officer; the record records both the bipartisan and the SOS-supervisory checks.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under this
      authority):
      1. Precinct election officials / poll workers — conduct voting
         at polling places under the board's authority, appointed in
         bipartisan pairs. Compensation: [X] Flat fee per action
         (per-election stipend). Capture note: bipartisan pairing is
         itself an integrity control.
      2. Certified voting-system / tabulation vendor — equipment and
         software whose output the board operationalizes as the count.
         Compensation: [X] Other — procurement contract (terms and
         specific vendor UNKNOWN from public sources at this snapshot).
      ANNOTATION: Specific vendor not confirmed here; left UNKNOWN
      rather than guessed.

6.2 — Type 2 dependencies (independent authorities with a structural
      relationship):
      1. Ohio Secretary of State — upstream; sets binding directives,
         certifies voting systems, appoints/removes (see §5).
      2. County appropriating authority (county government) — upstream
         for funding; appropriates the board's operating budget.
      3. Ohio and federal courts — downstream; adjudicate challenges
         and contests.
      4. The two county major-party organizations — upstream; recommend
         board appointees to the Secretary of State.

6.3 — Type 3 dependencies (infrastructure whose failure would
      compromise stop paths or auditability):
      1. Statewide voter-registration database — if unavailable,
         registration determinations and cross-checks are impaired.
      2. Voting-system tabulation and its audit logs — if logs cannot
         be exported, the post-election audit and recount paths
         (auditability and a result-integrity stop) are compromised.
      3. Paper ballot / voter-verifiable paper record — the physical
         artifact that makes recounts and audits possible; its loss
         would defeat the result-integrity stop path.

6.4 — Capture risk identification:
      [ ] No
      [X] Yes — identify and describe the structural risk:
          (a) Funding concentration: the county appropriating authority
          provides effectively all operating support (>33%). The
          structural risk is mitigated but not eliminated by the
          statutory funding obligation and by Secretary-of-State
          oversight. (b) Infrastructure concentration: a single
          certified voting-system vendor provides tabulation
          infrastructure that cannot be replaced within 90 days.

6.5 — Reversibility-affecting dependencies:
      The voting-system vendor relationship and the statewide-database
      integration would both make rapid restructuring harder; both bear
      on §9.

6.6 — Coordination disclosures:
      The authority coordinates with the Secretary of State and with
      Ohio's other 87 county boards under uniform statewide directives.
      This is statutory coordination under a single chief election
      official, not an undisclosed shared-authority arrangement.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: Not asserted — third-party record; dependency list is
      a public-sources reconstruction and is not exhaustive.

6.8 — External authority operationalization (R72):
      The board operationalizes (a) the certified voting system's
      tabulation output and (b) Secretary-of-State directives and
      voting-system certifications as binding inputs to its own
      authority surface. An affected party generally experiences "the
      board's" determination without distinguishing the external
      source.
```

*Rules addressed: R03, R12, R39, R50, R55, R59, R61, R64, R72.*

---

### Evidence Basis — Section 6

```text
Source(s): The Secretary of State (directives, certification, statewide systems); the statewide voter-registration database; County Council/Executive (county funding); poll workers and vendors (election infrastructure). Link: https://codes.ohio.gov/ohio-revised-code/section-3501.06 — "a board of elections consisting of four qualified electors of the county, who shall be appointed by the secretary of state"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: the SOS's directives and statewide systems, county appropriation, the statewide registration database, and the poll-worker/vendor infrastructure that executes each election. (Sources are ORC Title 35 (esp. 3501.06), the Secretary of State's directives, and the Cuyahoga BOE's public materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat the SOS relationship as supervisory rather than a dependency; the record records both the directive and the systems dependency.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      Materially influential metrics include: registration counts and
      status; ballots cast by mode (in-person, early, absentee,
      provisional); absentee/provisional acceptance and rejection
      counts; canvass and certified results; post-election audit
      results; recount results. Publication status (typical):
      - Aggregate publication: [Y] results, canvass, and audit summaries
        are published.
      - Individual publication: [Y/N mixed] who voted (history) is a
        public record; how a person voted is secret.
      - Methodology publication: [Y] procedures follow published Ohio
        directives and statute.

7.2 — Indirect signals:
      Prioritization of resources (e.g., polling-place and early-voting
      capacity) responds to historical turnout patterns by area; this
      shapes voter experience without appearing as a formal metric.
      ANNOTATION: Reconstructed inference; specifics not confirmed.

7.3 — Algorithmic decision systems:
      [X] Yes — list-maintenance matching (against motor-vehicle,
          change-of-address, and death records, and Ohio's
          supplemental-process logic) is computational and largely
          administered at the state level; absentee/provisional
          signature and eligibility review is performed by bipartisan
          staff rather than automated rejection. Specific systems,
          vendors, and auditability provisions are not fully documented
          in public sources.
      [ ] No
      ANNOTATION: YAML set to unknown_or_partial accordingly.

7.4 — Outcome-versus-declaration check:
      [ ] Committed — describe process:
      [X] Cannot commit — third-party record; the author cannot bind
          the authority. Ohio's required post-election audits function
          as an existing outcome-versus-declaration check.
```

*Rules addressed: R58, R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance).*

---

### Evidence Basis — Section 7

```text
Source(s): Voter-registration and turnout data; provisional/absentee acceptance and rejection rates; recount and post-election audit results; the certified canvass. Link: https://codes.ohio.gov/ohio-revised-code/section-3501.11 — "Each board of elections shall exercise by a majority vote all powers granted to the board by Title XXXV of the Revised Code"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are registration/turnout data, ballot acceptance/rejection rates, audit and recount outcomes, and the certified canvass - largely public election data. (Sources are ORC Title 35 (esp. 3501.06), the Secretary of State's directives, and the Cuyahoga BOE's public materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note individual ballot-adjudication reasons are less transparent than aggregate counts; the record treats the public election data as the signal.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      Secretary-of-State directives, statewide uniformity requirements,
      and required post-election audits constrain expansion beyond
      mandate; public monthly board meetings record actions. Operated
      externally (Secretary of State) and internally (the board);
      audits run each election cycle.

8.2 — Capture risk monitoring:
      Bipartisan board composition and bipartisan staffing of functions
      are the structural capture controls; funding and procurement run
      through public appropriation and procurement processes.
      ANNOTATION: No single dedicated capture-monitoring office is
      documented beyond these structural controls.

8.3 — Audit interfaces:
      - Published proactively: results, canvass abstracts, audit
        results, registered-voter lists, board-meeting records.
      - Available on request: public records under Ohio law.
      - Restricted: redacted addresses of qualifying public-safety
        personnel; secrecy of the individual ballot.

8.4 — Adversarial exposure (R81):
      High. An external party with no insider access can evaluate
      scope, effect, results, audit outcomes, and much of the
      dependency and stop structure from statute, directives, and
      published data. Gaps: internal budget detail, vendor contract
      terms, and algorithmic list-maintenance internals are less
      exposed.

8.5 — Known structural failure modes:
      Documented in peer authorities and this authority's own history:
      provisional-ballot and long-line problems under capacity strain
      (the county's experience in 2004 prompted later procedural and
      facility changes), and reliance on a single tabulation vendor.

8.6 — Trade-secret / confidentiality declarations:
      - Restricted category: voting-system software internals (vendor
        IP) and protected voter records.
      - Source of restriction: vendor contract / statute.
      - Auditability mitigation: paper records and post-election audits
        provide a vendor-independent check on the count.
      - R67 floor: the paper-record-plus-audit design is the principal
        mechanism by which the auditability floor is met despite vendor
        IP restrictions.
```

*Rules addressed: R38, R40, R41, R42, R44, R50, R67, R81.*

---

### Evidence Basis — Section 8

```text
Source(s): The Secretary of State (oversight, directives, audits); the courts; the bipartisan board structure; party/public observers at the count; Ohio Public Records and Open Meetings law. Link: https://codes.ohio.gov/ohio-revised-code/section-121.22 — "All meetings of any public body are declared to be public meetings open to the public at all times."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from SOS supervision and audit, the courts, the bipartisan structure, party/public observation of the count, and transparency law - a dense, adversarial-by-design oversight environment. (Sources are ORC Title 35 (esp. 3501.06), the Secretary of State's directives, and the Cuyahoga BOE's public materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note partisan contestation can both strengthen and politicize this oversight; the record records the bipartisan-observation structure.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      ANNOTATION: As a permanent statutory body, this authority does
      not "end" by self-action; its functions cannot lapse without a
      successor administrator. Reframed as transfer/restructuring:
      ASSUMPTION ~365 days — functions could be transferred to a
      successor administrator across one full election cycle without a
      gap in election administration. A true cessation without a
      successor is not lawful and is not modeled.

9.2 — Dismantling process:
      Week 1: statutory authorization to restructure enacted by the
      Ohio General Assembly. Months 1-3: successor administrator
      designated; records, contracts, and database access mapped.
      Months 3-6: voter-record custody and vendor contracts transferred;
      staff and precinct-official functions reassigned. Through one
      election cycle: parallel operation to avoid an administration gap.

9.3 — Entrenchment factors:
      Election administration is a continuous, non-interruptible public
      function — entrenchment here is by statutory necessity rather than
      by capture (R61 tension noted, not a capture finding). The
      single-vendor tabulation relationship and the statewide-database
      integration are the substantive transfer frictions.

9.4 — Data disposition:
      - Personal data: voter records transfer to the successor
        administrator / Secretary of State under records law; not
        destroyed (continuity of the franchise requires retention).
      - Institutional records: retained as public records.
      - Derived outputs: certified results are permanent public record.
      - Audit logs: retained per records-retention schedules.

9.5 — Downstream effect reversibility:
      Certified results that have seated officeholders are reversible
      only through the statutory election-contest and recount paths
      (Chapter 3515), not by administrative action after certification.

9.6 — Replacement feasibility:
      Replaceable only by statutory change at the state level; the
      function itself must continue, so "replacement" means a successor
      administrator, not dissolution. Structural barrier: state law
      vests this function in county boards.

9.7 — Reversibility verification:
      [No] — no rehearsal of a transfer is documented; §9.1 is an
      estimate, not a verified timeline (R43).
```

*Rules addressed: R27, R28, R43, R51, R60, R61, R63, R65.*

---

### Evidence Basis — Section 9

```text
Source(s): ORC Title 35 (the board persists by statute; members serve four-year terms appointed/removable by the SOS); no sunset. Link: https://codes.ohio.gov/ohio-revised-code/section-3501.06 — "a board of elections consisting of four qualified electors of the county, who shall be appointed by the secretary of state"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The board does not "end" in the ordinary sense; it persists by statute, with members on four-year SOS-appointed terms (removable by the SOS); structural change would require state legislative action. (Sources are ORC Title 35 (esp. 3501.06), the Secretary of State's directives, and the Cuyahoga BOE's public materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat member replacement/removal by the SOS as the realistic turnover lever rather than any dissolution of the board.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       The Ohio General Assembly (creates county boards of elections by
       statute, R.C. Title 35) and the Ohio Secretary of State (appoints
       the four members and supervises operations).

10.2 — Date of current authorization:
       UNKNOWN — county boards of elections are long-standing statutory
       bodies; the current four-member structure predates readily
       datable public sourcing. Most recent member appointments
       observed: Board Chair appointed effective 2023; a Democratic
       member appointed 2025 (public sources).

10.3 — Authorization expiration date:
       UNKNOWN — the body has no statutory expiration; individual
       members serve four-year staggered terms subject to reappointment.

10.4 — Renewal interval:
       4 years.
       ANNOTATION: The authority has no statutory expiration, so per the
       bundle's standing-authority rule the most specific recurring
       re-decision is used: the four-year board-member term and
       Secretary-of-State reappointment cycle (R.C. 3501.06). Within the
       SCBP-09 §V range of 1-10 years.

10.5 — Renewal evidence declaration:
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: Left unchecked — third-party record cannot commit the
       authority to renewal-evidence production. Recorded as a gap.

10.6 — Necessity-decay acknowledgment:
       [ ] Acknowledged
       ANNOTATION: Not checked — third-party record.

10.7 — Aggregate trigger threshold:
       Number of triggers: 25
       Within window of: 90 days
       ANNOTATION: Non-consenting population (§2.3) ~900,000 falls in
       the SCBP-09 §II band 100,000-1,000,000, range 10-50 in 90 days.
       25 in 90 days is set mid-range.

10.8 — Aggregate threshold justification:
       Contestability: low — set mid-band, not at the ceiling.

10.9 — Response time window:
       30 days (SCBP-09 §III default).

10.10 — Response window justification:
        Not required (not longer than 30 days).
```

*Rules addressed: R10, R28, R36, R37, R47, R57, R62, R76.*

---

## SECTION 11 — What does this authority commit to publishing?

```
11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly  [ ] Annually  [X] Other: per-election
       cycle (results, canvass, audit), plus public monthly board
       meetings.
       Content commitments — the ledger will include:
       [ ] Operating expenditures (high-level)
       [ ] Renewal status
       [X] Stop events (election contests, recounts, and audit findings
           are public)
       [ ] Structural dependency status
       [ ] Other (specify):
       ANNOTATION: Boxes reflect what public sources show the authority
       already publishes, not new commitments made on its behalf.

11.2 — Threshold change log:
       Within ___ days of change: UNKNOWN — no framework-style threshold
       change log exists; this is a third-party record.

11.3 — Interpretation change log:
       UNKNOWN — not maintained in framework terms.

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION: Not checked — third-party record.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: Not checked — third-party record; note that contests,
       recounts, and audits are already part of the public record.
```

*Rules addressed: R08, R16, R17, R37, R38, R75.*

---

## SECTION 12 — Honesty assertions

> *Filer note:* All five boxes are left unchecked and all five YAML flags are `false`. These are first-person commitments only the authority filing about itself can make; this is a third-party `PUBLIC SOURCES ONLY` record.

```
12.1 — Disclosure completeness assertion:
       [ ] Asserted

12.2 — Update obligation:
       [ ] Committed

12.3 — Discoverability acknowledgment:
       [ ] Acknowledged

12.4 — Burden of proof acknowledgment:
       [ ] Acknowledged

12.5 — Anti-weaponization acknowledgment:
       [ ] Acknowledged
```

*Rules addressed: R53, R69, R75.*

---

## SECTION 13 — Submitter

```
Submitted by (full name): UNKNOWN — third-party / public-sources record.
Role / position within or relationship to the authority: Third party
   (no relationship to the authority); record produced by AI from
   public sources.
Date: 2026-06-10
Contact for follow-up (email or other): UNKNOWN
```

---

> **PUBLIC SOURCES ONLY** — This record was produced by a third party from public information and has not been confirmed by the Cuyahoga County Board of Elections. Thresholds and commitments attributed to the authority are reconstructions, not the authority's declarations. If the authority files corrections about itself, this record is updated in place: `filed_by` flips to `authority`, `status` to `ACTIVE`, the banners are removed, and the transition is logged. `produced_by: ai`.

*End of Mechanism Record — SCBP-REG-0025-CCBOE-OH.*
