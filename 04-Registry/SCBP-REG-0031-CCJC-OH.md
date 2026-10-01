---
mechanism_id: SCBP-REG-0031
mechanism_name: "Cuyahoga County Court of Common Pleas, Juvenile Division"
authority_acronym: "CCJC"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - government
  - criminal_justice
authority_classification: direct
country: US
region: OH
subregion: Cuyahoga County
primary_postal_code: 44106
primary_address: "Juvenile Justice Center, 9300 Quincy Avenue, Cleveland, OH 44106"
primary_url: "https://juvenile.cuyahogacounty.gov/"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: UNKNOWN
expiration_date: UNKNOWN
renewal_interval_years: 6
funding_types:
  - local_government_mandatory
  - state_government_mandatory
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - children
  - criminal_justice_involved
  - vulnerable_populations
  - residents_of_geographic_area
  - non_consenting_third_parties
affected_population_estimate: 30000
non_consenting_population_estimate: 30000
entity_size: large
geographic_specificity: single_county
geographic_reach: "Cuyahoga County, Ohio — jurisdiction over juveniles and family matters as defined by Ohio Revised Code Chapters 2151, 2152, and 2153"
aggregate_threshold_count: 8
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - bodily_harm
  - agency_impairment
  - generational_binding
  - informational_sovereignty
algorithmic_decision_systems_used: unknown_or_partial
dependency_count_type1: 3
dependency_count_type2: 7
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
> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party from publicly available information and has **not** been confirmed by the authority it describes. `produced_by: ai`. Every §4 threshold, stop path, and justification below is a third-party reconstruction, not a commitment made by the authority. If the Cuyahoga County Court of Common Pleas, Juvenile Division files corrections about itself, this record is updated in place per the authority-after-citizen rule.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

---

## SECTION 1 — What is this authority?

**ANNOTATION (scoping decision):** This record is scoped to the **Cuyahoga County Juvenile Division as a single combined direct mechanism**, because the custodian filing plan assigned one number and one descriptive suffix (`0035` / `CCJC-OH`). The Division in fact wields several genuinely separable coercive instruments, each with its own coercive ceiling, harm profile, and stop paths: **(a)** delinquency/unruly adjudication with secure detention, residential placement, and commitment to the Ohio Department of Youth Services; **(b)** abuse/neglect/dependency adjudication with child removal and termination of parental rights; and **(c)** parentage, custody, and child-support enforcement (including contempt). The legitimate alternative scoping is a per-instrument decomposition (one Mechanism Record each for a, b, c). If the custodian prefers decomposition, anchor this number (`0035`) to instrument (a) as the core direct mechanism and leave siblings as the literal `NNNN` placeholder for assignment at filing. This record proceeds on the combined-division reading.

```
1.1 — Mechanism name (the public identifier, not the legal name):
     Cuyahoga County Juvenile Court (the Juvenile Division of the
     Cuyahoga County Court of Common Pleas).

1.2 — Functional description:
     This mechanism adjudicates, and issues binding directives over,
     persons under 18 and their families within Cuyahoga County. It
     can: order a child into secure pretrial detention; adjudicate a
     child delinquent or unruly and impose probation, community
     control, residential placement, or commitment to the Ohio
     Department of Youth Services (ODYS) up to the child's 21st
     birthday; impose a Serious Youthful Offender blended disposition
     (a juvenile disposition plus a stayed adult sentence); and
     relinquish its own jurisdiction by transferring ("binding over")
     a child age 14 or older to the General Division for prosecution
     as an adult (R.C. 2152.10, 2152.12). In abuse, neglect, and
     dependency matters it can order emergency removal of a child from
     the home, place a child in temporary or legal custody, and grant
     permanent custody — terminating parental rights (R.C. 2151.413,
     2151.414). In parentage/support matters it can determine paternity,
     allocate custody and parenting time, order child support, and hold
     a party in contempt (which can include incarceration) for willful
     nonpayment. The Division operates the Cuyahoga County Juvenile
     Detention Center (CCJDC), a 180-bed secure facility, plus shelter
     care and home detention.

1.3 — Authority classification:
     [x] Direct
     [ ] Indirect — describe the form of indirect influence:
     [ ] Both
     The authority issues binding directives (detention, commitment,
     custody, support, contempt) enforced by the power of the state.
     ANNOTATION: downstream propagation of its adjudication records
     and placement decisions (to schools, ODYS, state record systems,
     and private placement providers) is recorded in §6.8 and §9.5
     rather than reclassifying the authority as indirect.

1.4 — Domain (select primary; mark others if applicable):
     [x] Government
     [ ] Economic
     [ ] Technology
     [ ] Infrastructure
     [ ] Data / Information
     [ ] Education
     [ ] Healthcare
     [ ] Cultural / Religious
     [ ] Voluntary association
     [x] Criminal Justice
     [ ] Standards-setting (technical / scientific / classification)
     [x] Other (describe): child protection / family law
         (abuse-neglect-dependency, custody, parentage, support).
         The framework's domain list has no dedicated child-welfare or
         family value; this facet is recorded here.

1.5 — Statutory or constitutional basis:
     - Ohio Constitution, Article IV (judicial power; courts of common
       pleas and their divisions).
     - R.C. Chapter 2151 (Juvenile Court — abuse, neglect, dependency;
       jurisdiction; custody; right to counsel under R.C. 2151.352;
       dispositions under R.C. 2151.353; permanent custody under
       R.C. 2151.413–2151.414; records sealing/expungement under
       R.C. 2151.356–2151.358; annual report under R.C. 2151.18).
     - R.C. Chapter 2152 (Delinquent Children; Juvenile Traffic
       Offenders — dispositions, ODYS commitment, transfer/bindover
       under R.C. 2152.10 and 2152.12, Serious Youthful Offender under
       R.C. 2152.11 and 2152.13).
     - R.C. Chapter 2153 (Cuyahoga-county-specific provisions
       establishing a six-judge juvenile division; the administrative
       judge serves as clerk of the court).
     - Judges are elected by the Cuyahoga County electorate to
       six-year terms (vacancies filled by gubernatorial appointment).
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): ORC Ch. 2152 (delinquency - detention, probation, residential placement, ODYS commitment to age 21, Serious Youthful Offender blended disposition, bindover of children 14+ under R.C. 2152.10/2152.12); ORC Ch. 2151 (abuse/neglect/dependency - emergency removal, temporary/legal/permanent custody and TPR under R.C. 2151.413/2151.414; parentage/support/contempt); the Division operates CCJDC (180-bed) plus shelter/home detention. Link: https://codes.ohio.gov/ohio-revised-code/section-2152.12 — "the juvenile court at a hearing shall transfer the case if either of the following applies"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The record scopes the Juvenile Division as one combined direct mechanism spanning three separable instruments (delinquency; abuse/neglect/dependency; parentage/support); functional description and the "direct" classification verified against ORC Ch. 2151/2152. The court issues binding directives (detention, commitment, removal, custody, contempt) directly. (Sources are ORC Ch. 2151/2152 and the juvenile due-process framework (In re Gault), with the Division's structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): The record's own scoping note invites per-instrument decomposition (delinquency / dependency / support); the record proceeds on the combined reading.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [x] General public (no opt-in required to be affected)
     [x] Residents of defined geographic area (specify): Cuyahoga
         County, Ohio.
     [ ] Customers / voluntary service users
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [x] Criminal justice involved individuals
     [x] Children / minors
     [x] Vulnerable populations (specify): detained and committed
         youth; children alleged abused, neglected, or dependent;
         parents at risk of losing custody; indigent litigants.
     [ ] Future generations
     [x] Non-consenting third parties (describe): parents, guardians,
         and custodians made subject to custody, support, contempt,
         and removal proceedings.

2.2 — Approximate number of people directly affected:
     ASSUMPTION: on the order of tens of thousands of individuals
     (youth plus parents/guardians) per year across delinquency,
     unruly, abuse/neglect/dependency, custody, parentage, and support
     dockets. The court's 1994 annual report recorded ~38,118 total
     filings (delinquency complaints ~12,970); juvenile filings have
     declined nationally since, and a current figure is published
     annually under R.C. 2151.18. Estimate used: ~30,000/year.
     The current exact figure is UNKNOWN from the sources reviewed.

2.3 — Of the affected population, what number/proportion are
      non-consenting:
     Effectively 100%. No one opts into the juvenile court's
     jurisdiction; youth and families are made subject to it by
     complaint, removal, or filing. Non-consenting population estimate:
     ~30,000/year (same order of magnitude as §2.2).
     ANNOTATION: the SCBP-09 §II band for this figure is "1,000 –
     100,000," which holds robustly across the plausible range
     (roughly 8,000–80,000), so the §10.7 threshold range is stable
     even though the point estimate is uncertain.

2.4 — Vulnerable population specifics:
     [x] Children (under age of majority) — protective measures:
         statutory right to counsel (R.C. 2151.352) and indigent
         defense via the Cuyahoga County Public Defender's Youth and
         Parent Defense Division; guardians ad litem; confidentiality
         of juvenile proceedings and records; sealing/expungement
         (R.C. 2151.356–2151.358).
     [x] Patients during medical care — partial: detained youth
         receive court-administered detention medical and behavioral
         health services; not a primary patient population.
     [x] Detained or confined persons — youth in the 180-bed CCJDC,
         shelter care, home detention, residential placements, and
         ODYS commitment.
     [ ] Persons in coercive economic relationships
     [x] Persons unable to advocate for themselves — minors, and
         parents with disability, incapacity, or limited means; GAL
         and appointed-counsel provisions partially mitigate.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): Persons under 18 and their families within Cuyahoga County subject to the Division's delinquency, dependency, and parentage/support jurisdiction; the record's affected/non-consenting estimates. Link: https://codes.ohio.gov/ohio-revised-code/section-2151.314 — "shall release the child unless it appears that the child's detention or shelter care is warranted or required"
Claim Type:
[ ] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is children under 18 and their families within the county's juvenile jurisdiction; children subject to detention/commitment/removal are wholly non-consenting, and as minors are an especially vulnerable population. The figure anchors the §10.7 threshold range. (Sources are ORC Ch. 2151/2152 and the juvenile due-process framework (In re Gault), with the Division's structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could scope separately to delinquency respondents, dependency families, and support obligors; the record uses the combined population.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
     [ ] Single municipality
     [ ] Multi-municipality
     [x] Single county/parish: Cuyahoga County, Ohio.
     [ ] Multi-county
     [ ] Single state/province
     [ ] Multi-state/multi-province
     [ ] Single nation
     [ ] Multi-national
     [ ] Global
     Note: interstate/intercounty transfers of cases are governed by
     Juv.R. 11, the UCCJEA (R.C. 3127), the Interstate Compact, and
     UIFSA; the Division's own jurisdiction is bounded to Cuyahoga
     County.

3.2 — Coercive ceiling:
     The strongest actions, by instrument, with statutory bounds:
     - DELINQUENCY: secure pretrial detention in CCJDC; post-
       adjudication commitment to ODYS for statutory minimum terms
       (six months for F3–F5; up to one year with extensions for
       F1–F2) up to a maximum of the child's 21st birthday (R.C. 2152);
       Serious Youthful Offender blended disposition — juvenile
       disposition plus a stayed adult sentence that may be invoked on
       violation (R.C. 2152.11, 2152.13); residential placement;
       probation/community control; restraint and use of force within
       detention.
     - TRANSFER / BINDOVER: the Division may relinquish its own
       jurisdiction and transfer a child age 14+ to the General
       Division for adult prosecution. Transfer is mandatory for
       16–17-year-olds charged with a category-one offense (aggravated
       murder, murder, or the attempts) on a finding of probable cause,
       and for certain category-two/firearm cases; discretionary for
       14+ after an amenability hearing (R.C. 2152.10, 2152.12).
       Transfer abates juvenile jurisdiction and exposes the child to
       the full adult sentencing range. This is the most consequential
       single act the Division can take.
     - ABUSE/NEGLECT/DEPENDENCY: emergency/ex parte removal of a child
       from the home; temporary or legal custody; and permanent
       custody — termination of parental rights, permanently severing
       the parent-child relationship (R.C. 2151.413, 2151.414).
     - SUPPORT/CUSTODY: parentage determinations; custody and
       parenting-time orders; child-support orders; civil contempt,
       which may include incarceration, for willful nonpayment.

3.3 — Resource ceiling:
     Maximum operating budget: UNKNOWN (specific figure not located).
       ANNOTATION: the Division is funded through the Cuyahoga County
       appropriation (the county's 2024–2025 biennial budget is
       ~$1.6B/year), which included a $2.1M increase to the juvenile
       court to hire detention officers and ~26 added detention
       officers; the court received ~$5.5M in state RECLAIM Ohio funds
       for 2022–2023 with ~$1M more budgeted for 2024–2025. The court's
       total annual operating budget is published in the county budget
       book.
     Maximum staff (FTE): 6 elected judges, ~26–27 magistrates, and
       550+ court employees (per the court's own statements).
     Maximum data systems and data volume: case-management/docketing
       system and clerk-of-court records; detention records and
       surveillance systems. Specific volumes UNKNOWN.

3.4 — Explicit exclusions — what this authority may NOT do:
     [x] Geographic exclusions: may not exercise juvenile jurisdiction
         outside Cuyahoga County; may not retain a case removed to
         another county under Juv.R. 11.
     [x] Action exclusions: may not itself impose adult criminal
         sentences (only the General Division may, after transfer); may
         not hear or determine a felony act by a person not apprehended
         before age 21 (R.C. 2152.12(J)); may not detain a child in an
         adult jail except under narrow statutory conditions.
     [x] Data exclusions: juvenile records are confidential and subject
         to statutory sealing and expungement (R.C. 2151.356–2151.358);
         may not disseminate beyond statutory limits.
     [x] Procedural exclusions: may not adjudicate without affording
         the statutory right to counsel (R.C. 2151.352) and the due
         process required by In re Gault; may not act outside its
         statutory jurisdiction.
     [ ] Temporal exclusions: not applicable (a court of standing
         jurisdiction).
     [x] Other exclusions: bound by the Ohio Rules of Juvenile
         Procedure and the superintendence of the Ohio Supreme Court.

3.5 — Indirect influence boundaries:
     Not applicable — the authority is classified direct (§1.3).
     ANNOTATION: downstream propagation of adjudication records and
     placement decisions is addressed in §6.8 and §9.5.

3.6 — Anti-proxy declaration:
     RECONSTRUCTION (third-party candidate exclusions a stakeholder
     would seek): the Division should not use secure detention as a
     proxy for unmet child mental-health or social-service needs; should
     not use support-contempt incarceration as a debtors'-prison proxy
     for inability (versus willful refusal) to pay; and should not use
     out-of-county private residential placement to expand de facto
     secure capacity beyond the declared 180-bed ceiling without the
     auditability that attaches to the detention center (see §6.1, §8).
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): ORC Ch. 2151/2152 (the Division's powers - secure detention, ODYS commitment to 21, SYO blended disposition, bindover to adult court, emergency removal, permanent custody/TPR, and contempt incarceration in support matters); juvenile due process (In re Gault); the limit that commitments/detention are executed by ODYS / the detention center. Link: https://codes.ohio.gov/ohio-revised-code/section-2152.12 — "the juvenile court at a hearing shall transfer the case if either of the following applies"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is uniquely broad - adjudicate and order secure juvenile detention, ODYS commitment to age 21, an SYO blended (juvenile plus stayed adult) disposition, bindover transferring a child to adult prosecution, emergency removal and permanent custody/TPR, and contempt incarceration - reaching both children's liberty and family integrity; bounded by ORC, juvenile due process, and appellate review. (Sources are ORC Ch. 2151/2152 and the juvenile due-process framework (In re Gault), with the Division's structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could rank bindover and TPR as the gravest (irreversible) ceilings; the record records the full span across its three instruments.
```

---

## SECTION 4 — What harms can it cause?

*Filer note: in this third-party record, every threshold below is a reconstructed candidate, not a commitment by the authority. Authorized juvenile-justice functions predictably involve some restriction of liberty; the thresholds target* excess *harm — preventable injury, due-process failure, or effects beyond statutory authority — not the ordinary cost of authorized operation.*

```
4.1 — Bodily harm threshold:
     Threshold (candidate): rate of restraint-related injuries, in-
     custody assaults resulting in injury, or use-of-force incidents in
     CCJDC and contracted placements exceeding the applicable peer
     benchmark over a rolling 90-day period; or any in-custody death or
     serious self-harm event. ANNOTATION: the facility's history
     includes documented overcrowding (1994 average daily population
     144.7 against rated capacity 86; renewed overcrowding reported in
     2007), and detention-center violence figures have been reported by
     the staff union and local media for 2020–2021; those specific
     counts come from partisan/secondary sources and are flagged for
     custodian verification.
     [ ] Not applicable

4.2 — Agency impairment threshold:
     Threshold (candidate): appellate reversal or remand rate for
     procedural error (e.g., adjudication or disposition without
     counsel, or transfer without a proper amenability determination)
     exceeding a peer benchmark over a rolling period; or any pattern
     of adjudication without the statutorily required counsel
     (R.C. 2151.352). The authority restricts liberty, parental rights,
     and the ability to participate; failures here impair agency
     directly.
     [ ] Not applicable

4.3 — Ecological damage threshold:
     Reversible sub-threshold cost:
     [x] Not applicable — justification: the authority adjudicates
         persons and families; it does not authorize, cause, or
         accumulate ecological effects. A contesting party may file a
         Challenge under SCBP-08.
     Irreversible ecological floor (R82):
     [x] None — basis: the authority's functions create no pathway
         toward an irreversible ecological threshold.
     [ ] One or more identified

4.4 — Generational binding threshold:
     Threshold (candidate): grants of permanent custody / terminations
     of parental rights (R.C. 2151.414) that are later reversed on
     appeal, or that are entered without the statutory reasonable-
     efforts finding, exceeding a peer benchmark. Permanent custody
     permanently severs the parent-child relationship and, once
     adoption finalizes, is by design largely irreversible — it binds a
     child's familial future to a determination the child cannot revise
     (see §9.5, R63/R78).
     [ ] Not applicable

4.5 — Communicative suppression threshold:
     [x] Not applicable — justification: the confidentiality of
         juvenile proceedings protects minors rather than suppressing
         information third parties need to protect themselves. The
         related concern — whether the authority withholds information
         needed to evaluate its own conduct — is an auditability
         question recorded in §8, not a communicative-suppression harm.
         A contesting party may file a Challenge under SCBP-08.

4.6 — Informational sovereignty threshold:
     Threshold (candidate): juvenile records retained or disseminated
     beyond statutory limits, or eligible records not sealed/expunged
     within statutory timeframes (R.C. 2151.356–2151.358), such that an
     adjudication continues to index an individual after the point at
     which the law permits its removal.
     [ ] Not applicable

4.7 — Additional harm thresholds:
     Category name: Liberty deprivation beyond statutory authority.
     Threshold (candidate): any detention or commitment continued past
     a statutory limit (e.g., a person held past age 21 for an act
     within §2152.12(J)), or pretrial secure detention extended beyond
     the limits set by the Ohio Rules of Juvenile Procedure.

4.8 — Threshold change-log commitment:
     [ ] Yes — committed
     [ ] Cannot commit — explain:
     ANNOTATION: this is an authority commitment; a third party cannot
     make it on the court's behalf. R.C. 2151.18 already requires an
     annual public report of cases and dispositions, which is the
     nearest existing analog.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — Appellate review; Habeas corpus and federal civil-rights injunction; Ohio Supreme Court superintendence and judicial discipline; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Appellate review; Habeas corpus and federal civil-rights injunction; Ohio Supreme Court superintendence and judicial discipline; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Appellate review; Habeas corpus and federal civil-rights injunction; Ohio Supreme Court superintendence and judicial discipline; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Appellate review; Habeas corpus and federal civil-rights injunction; Ohio Supreme Court superintendence and judicial discipline; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4; safeguard: independent stop paths declared in §5 — Appellate review; Habeas corpus and federal civil-rights injunction; Ohio Supreme Court superintendence and judicial discipline; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: generational-binding pathway (§4.4); safeguard: independent stop paths declared in §5 — Appellate review; Habeas corpus and federal civil-rights injunction; Ohio Supreme Court superintendence and judicial discipline; none may rely on an emergency/necessity exception (R83).

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption Rule), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): Secure detention of children (developmental-harm concern; room-confinement limits under OAC 5139-37 at the CCJDC it operates, where 611 incidents of violence were recorded Jan 2020-June 2021 amid staffing shortages); bindover (an irreversible shift to adult prosecution; R63/R78); permanent custody/TPR (irreversible family severance); contempt incarceration; documented racial-disparity concerns. Link: https://en.wikipedia.org/wiki/Cuyahoga_County_Juvenile_Detention_Center — "there were 611 reported instances of violence at the Cuyahoga County Juvenile Detention Center"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates targeting excess - detention of children (calibrated to the documented CCJDC violence/room-confinement record), bindover to adult court and permanent custody/TPR as irreversible bindings, and contempt incarceration - with racial disparity in detention/bindover/TPR and reversal rates as candidate triggers. The CCJDC conditions record is the calibration basis for the detention-harm pathway. (Sources are ORC Ch. 2151/2152 and the juvenile due-process framework (In re Gault), with the Division's structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat bindover and TPR as categorically distinct irreversible harms from routine detention; the record records all three.
```

---

## SECTION 5 — What stops it?

*Filer note: these stop paths are a third-party reconstruction of the structurally independent mechanisms that can halt or reverse the authority's acts. Four are declared; the floor is three.*

```
STOP PATH 1 — Appellate review
  Who can activate it: any party with standing — the child, a parent
    or guardian, a guardian ad litem, the county prosecutor, or a
    children-services agency — by appeal to the Eighth District Court
    of Appeals (Cuyahoga County), and onward to the Ohio Supreme Court.
  Trigger condition: both — a final appealable order (judgment-based)
    and claims of legal or procedural error (judgment-based).
  What "stopped" means: the challenged order is stayed, reversed,
    vacated, or remanded; the disposition does not stand as entered.
  Independence justification: the Eighth District is a separately
    constituted, separately elected appellate court; the Juvenile
    Division cannot block an appeal of right or decide its own appeal.
  Post-stop review process and timeline: appeal of right; notice of
    appeal generally within 30 days (App.R. 4); briefing and decision
    on the appellate court's schedule.

STOP PATH 2 — Habeas corpus and federal civil-rights injunction
  Who can activate it: a detained youth (state habeas under R.C.
    Chapter 2725, or federal habeas) challenging unlawful detention;
    and the U.S. Department of Justice or private plaintiffs under
    CRIPA / 42 U.S.C. §1983 challenging conditions of confinement in
    CCJDC or contracted placements.
  Trigger condition: both — unlawful detention (judgment-based) or
    a threshold pattern of unconstitutional conditions (both).
  What "stopped" means: unlawful detention is ended (release) or
    specific conditions/practices are enjoined.
  Independence justification: state and federal courts and the U.S.
    DOJ are wholly outside the Juvenile Division's control.
  Post-stop review process and timeline: on the reviewing court's
    schedule; habeas is expedited by design.

STOP PATH 3 — Ohio Supreme Court superintendence and judicial discipline
  Who can activate it: the Ohio Supreme Court under its constitutional
    superintendence over all Ohio courts (Ohio Const. Art. IV, §5);
    the Office of Disciplinary Counsel / Board of Professional Conduct;
    and judicial-disqualification procedures.
  Trigger condition: both — rule violation, misconduct, or a pattern
    requiring superintending correction.
  What "stopped" means: a superintending order, mandated practice
    change, disqualification, suspension, or removal of a judge.
  Independence justification: the state's highest court sits above and
    outside the Juvenile Division.
  Post-stop review process and timeline: per the Supreme Court's and
    disciplinary bodies' procedures.

STOP PATH 4 — Electoral non-retention and statutory removal
  Who can activate it: the Cuyahoga County electorate (judges serve
    six-year elective terms), and statutory removal/address mechanisms.
  Trigger condition: judgment-based (voter decision; statutory removal
    grounds).
  What "stopped" means: a judge's authority ends at the close of the
    term or upon removal; the seat is filled by a successor.
  Independence justification: the electorate is fully independent of
    the court; this is structurally slow but cannot be captured by the
    court.
  Post-stop review process and timeline: six-year election cycle;
    removal on the applicable statutory/constitutional timeline.

5.4 — Penalty for activating stop:
      [x] Confirmed — no penalty applies
      ANNOTATION (third-party reconstruction): appeals, habeas, voting,
      and discipline complaints are constitutionally and statutorily
      protected and carry no penalty for good-faith use; R33 is
      satisfied structurally.

5.5 — Stop-path independence verification:
      [x] Yes — explain how: paths 1–4 each operate without the
          Juvenile Division's cooperation: a separate appellate court,
          state/federal courts and the DOJ, the Ohio Supreme Court, and
          the electorate. No single path depends on the others, and
          none can be blocked by the Division.
      [ ] No

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged
      ANNOTATION: this is a first-person acknowledgment by the
      authority; a third party cannot make it on the court's behalf
      (left unchecked, consistent with the §12 third-party convention).
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): Appellate review (the Ohio Eighth District Court of Appeals; the Supreme Court of Ohio); juvenile due-process guarantees (In re Gault - notice, counsel, confrontation); ODYS standards for detention; the guardian ad litem and counsel for the child; judicial-conduct discipline; the electorate (judges are elected). Link: https://codes.ohio.gov/ohio-constitution/section-4.3 — "Courts of appeals shall have such jurisdiction as may be provided by law to review and affirm, modify, or reverse judgments"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from appellate review, the constitutional juvenile due-process guarantees, ODYS detention standards, the GAL/child-counsel role, judicial-conduct discipline, and judicial elections - checks both procedural (Gault) and structural (appeal, ODYS, election). (Sources are ORC Ch. 2151/2152 and the juvenile due-process framework (In re Gault), with the Division's structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note In re Gault establishes the procedural floor that distinguishes juvenile from earlier informal practice; the record records it as a primary check.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under
      this authority):
      1. Contracted private residential / "youth care" placement
         providers — house and supervise youth the court places out of
         home; their custodial decisions are operationalized as the
         court's own disposition.
         Compensation structure:
         [x] Other — describe: per-diem / per-placement payment under
             county/court contract; partly supported by state RECLAIM
             and DYS subsidy. ANNOTATION: investigative reporting by
             The Marshall Project – Cleveland (2024–2025) documented
             that placements in such centers rose from zero to ~103 in
             under two years and that the court did not request the
             incident and quarterly reports its contracts required (the
             court attributed this to staffing). This concentration and
             oversight gap is a capture/auditability concern (see §6.4,
             §8.2, §8.5).
      2. Electronic-monitoring / home-detention vendor — supervises
         youth on home detention upon release from the Justice Center.
         Compensation structure:
         [x] Other — describe: contracted monitoring service; specific
             terms UNKNOWN.
      3. Contracted detention-center service providers (medical,
         behavioral-health, and education staffing within CCJDC).
         Compensation structure:
         [x] Other — describe: contracted/flat or per-service; specific
             terms UNKNOWN.
      ANNOTATION: the court's own Probation, Detention Services, Court
      Services, and Diagnostic Clinic are internal departments of the
      authority, not external dependencies, and are therefore not
      listed here.

6.2 — Type 2 dependencies (independent authorities with a
      structural relationship):
      1. Cuyahoga County Prosecutor — files delinquency complaints
         (upstream; the court depends on charging decisions it does not
         control).
      2. Cuyahoga County Division of Children and Family Services
         (DCFS) — files abuse/neglect/dependency actions and holds
         court-ordered custody (upstream and downstream).
      3. Ohio Department of Youth Services (ODYS) — receives committed
         youth and administers RECLAIM Ohio funding (downstream for
         commitments; upstream for funding incentives).
      4. Cuyahoga County Public Defender, Youth and Parent Defense
         Division — provides counsel to indigent youth and parents
         (structurally independent; a correction channel).
      5. Eighth District Court of Appeals — reviews final orders
         (downstream; see Stop Path 1).
      6. Cuyahoga County Council and Executive — appropriate the
         court's operating funds (upstream).
      7. Ohio Supreme Court — superintendence and rule-making over the
         court (upstream; see Stop Path 3).

6.3 — Type 3 dependencies (infrastructure whose failure would
      compromise stop paths or auditability):
      1. Case-management / docketing system and clerk-of-court records
         — if lost, the record needed to perfect an appeal (Stop Path
         1) and to audit dispositions cannot be produced.
      2. Court reporting / proceeding-recording and transcript
         production — if lost, the transcript required for appellate
         review is unavailable, compromising Stop Path 1.
      3. Detention surveillance and incident-records systems — if lost,
         independent evaluation of conditions of confinement (Stop Path
         2 / §8.4) is compromised.

6.4 — Capture risk identification:
      [ ] No
      [x] Yes — identify and describe the structural risk:
          (a) Single-funder concentration: the county appropriation
          supplies well over one third of operating support — inherent
          to a county court, but it ties the court's resourcing to a
          single political body. (b) Incentive-structure risk: RECLAIM
          Ohio provides financial incentives tied to keeping the
          incarcerated-youth count down, which can shape placement
          choices; reporting (Signal Cleveland / The Marshall Project)
          links this to the surge in private-center placements. (c)
          Contractor-oversight risk: documented absence of routine
          onsite inspection and report collection from contracted
          placement providers.
          funding_concentration_max_pct: UNKNOWN (county share is the
          majority; precise percentage not located).

6.5 — Reversibility-affecting dependencies:
      The detention facility (sunk capital, opened 2011) and contracted
      placement relationships would each have to be unwound to alter or
      contract the secure-confinement instrument; ODYS commitments and
      propagated records (§9.5) extend effects beyond the court.

6.6 — Coordination disclosures:
      The court operates within a juvenile-justice system that includes
      the Prosecutor, DCFS, ODYS, and the Public Defender. ANNOTATION:
      under R55/R59 the operational system performing the authority's
      work is evaluated together; the close prosecutor–court–agency
      workflow is a coordination surface a stakeholder may examine, but
      the appellate and Supreme Court paths remain independent of it.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: an authority assertion; not made in a third-party
      record. Dependencies above are reconstructed from public sources
      and are not represented as complete.

6.8 — External authority operationalization (R72):
      - External authority: contracted private placement providers.
        What they decide: day-to-day custody, discipline, and care of
        placed youth. How operationalized: experienced by the youth as
        the court's placement order. Can the affected party distinguish
        the court's decision from the provider's? Generally no — the
        placement is the court's order carried out by the provider.
      - External authority: court-ordered evaluators (the Diagnostic
        Clinic is internal; any contracted evaluators are external).
        What they decide: clinical findings the court relies on for
        disposition. Operationalized: findings inform binding orders.
        Distinguishable? Partially.
      ANNOTATION: under R72 the placement providers' decisions are
      treated as part of the court's authority for compliance purposes;
      the §8 oversight gap therefore falls within the court's
      auditability duty, not outside it.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): ODYS and the detention center (to execute commitments/detention); county and state funding; the placement-provider network (incl. the private centers the court uses); counsel/GAL availability; the appellate structure. Link: https://codes.ohio.gov/ohio-revised-code/section-2152.41 — "a detention facility that shall be within a convenient distance of the juvenile court"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: ODYS and the detention facilities to execute its orders, county/state funding, the placement-provider network (the court sent ~230 children to private centers 2019-2023), the availability of counsel/GALs, and the appellate structure above it. (Sources are ORC Ch. 2151/2152 and the juvenile due-process framework (In re Gault), with the Division's structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could foreground the private-placement dependency and its documented compliance issues; the record records it among the dependencies.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      - Detention screening / risk-and-needs assessment used to inform
        detain-or-release and disposition decisions (Ohio courts
        commonly use the Ohio Youth Assessment System, OYAS).
        Role: materially influences detention and placement.
        Aggregate publication: N (specifics not published) ·
        Individual publication: N · Methodology publication: N.
        ANNOTATION: an Aggregate-N + Individual-N + Methodology-N
        metric that materially influences outcomes is a presumptive
        R79 metric-completeness concern (SCBP-09 §IX-C); whether and
        how CCJC uses such an instrument is not documented in public
        sources (see algorithmic_decision_systems_used:
        unknown_or_partial).
      - Caseload and disposition counts reported annually under
        R.C. 2151.18. Aggregate: Y · Individual: N · Methodology: partial.

7.2 — Indirect signals:
      The RECLAIM Ohio funding design creates a financial signal:
      courts receive funds calibrated to reduce ODYS commitments, which
      can influence the choice between commitment, community
      supervision, and private placement. Reporting links this signal
      to the documented growth in private-center placements. This
      shapes outcomes without appearing as a formal decision metric.

7.3 — Algorithmic decision systems:
      [x] Yes — name the system, describe what decisions it influences,
          identify the vendor/source, and describe auditability
          provisions: Ohio juvenile courts commonly use the Ohio Youth
          Assessment System (OYAS) and detention-screening instruments
          to inform detention and disposition. Whether CCJC uses a
          specific instrument, and its auditability, are NOT documented
          in the public sources reviewed (recorded as
          unknown_or_partial).
      [ ] No

7.4 — Outcome-versus-declaration check:
      [ ] Committed — describe process:
      [ ] Cannot commit — explain:
      ANNOTATION: an authority commitment; not made in a third-party
      record. The R.C. 2151.18 annual report is the nearest existing
      mechanism by which declared activity can be compared to outcomes.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): Docket/disposition data; detention average daily population; bindover and TPR counts; racial-disparity data; ODYS and detention inspection findings. Link: https://codes.ohio.gov/ohio-administrative-code/chapter-5139-37 — "Behavior management of children"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are docket/disposition data, detention ADP, bindover/TPR counts, racial-disparity data, and inspection findings; juvenile records are largely confidential, limiting external visibility into individual cases. (Sources are ORC Ch. 2151/2152 and the juvenile due-process framework (In re Gault), with the Division's structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note confidentiality limits transparency into individual juvenile dispositions; the record records the aggregate measures as the available signal.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      Ohio Supreme Court superintendence over the court; the statutory
      annual report (R.C. 2151.18); periodic state performance audits
      (e.g., the Ohio Auditor's 2001 performance audit of CCJC).
      Operated by bodies outside the court; frequency varies (annual
      report yearly; audits intermittently).

8.2 — Capture risk monitoring:
      Limited and externally driven. The county budget process reviews
      funding; RECLAIM reporting flows to ODYS. The contractor-
      oversight gap documented by The Marshall Project – Cleveland (no
      routine onsite inspections; required incident/quarterly reports
      not collected) indicates capture/oversight monitoring of
      placement providers was not consistently performed.

8.3 — Audit interfaces:
      - Published proactively: annual report (R.C. 2151.18); county
        budget appropriations; appellate opinions; a public case-record
        look-up tool.
      - Available on request: public records via the court's Records
        Custodian (subject to juvenile confidentiality limits).
      - Restricted: individual juvenile case files (confidential by
        statute); records eligible for sealing/expungement.

8.4 — Adversarial exposure (R81):
      Partial. An external party can evaluate the court's jurisdiction,
      coercive ceiling, statutory basis, dispositions in the aggregate,
      and stop/appeal paths from public law and reports. Gaps: case-
      level data is confidential by statute, and placement-provider
      oversight data was, per reporting, not collected — so independent
      evaluation of conditions and outcomes in contracted placements is
      constrained.

8.5 — Known structural failure modes:
      - Detention overcrowding (1994 average daily population 144.7 vs.
        rated capacity 86; renewed overcrowding reported 2007).
      - Reported detention-center violence (2020–2021) and a labor
        dispute involving removal of collective-bargaining
        representation from a group of court employees. ANNOTATION:
        these specific claims come from the staff union (j4jcw.com) and
        local-TV reporting; the figures are contested/partisan and are
        flagged for custodian verification before being relied upon.
      - Private-placement oversight gap documented by The Marshall
        Project – Cleveland (2024–2025), including a contract ended
        after questions about a provider operator's social-media posts.

8.6 — Trade-secret / confidentiality declarations:
      - Category restricted: individual juvenile case information.
      - Source of restriction: statutory (juvenile confidentiality;
        R.C. 2151.356–2151.358 sealing/expungement) — not trade secret.
      - Auditability mitigation: aggregate reporting (R.C. 2151.18),
        public dockets/look-up within statutory limits, appellate
        record.
      - R67 floor: the structural floor (scope, effect, thresholds,
        dependencies, reversibility, expiration, stop capability) is
        largely evaluable from public law and reports; the identified
        shortfall is independent evaluation of conditions and outcomes
        in contracted placements (§8.4).
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): Appellate review; ODYS oversight of the detention center; judicial-conduct discipline; the press (the Marshall Project's juvenile-justice reporting); the electorate. Link: https://codes.ohio.gov/ohio-administrative-code/chapter-5139-37 — "Behavior management of children"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from appellate review, ODYS oversight of the operated facility, judicial-conduct discipline, investigative press, and elections; juvenile confidentiality limits routine transparency, with press reporting a significant external check. (Sources are ORC Ch. 2151/2152 and the juvenile due-process framework (In re Gault), with the Division's structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note confidentiality and elected-judge status together shape an unusual oversight mix; the record records both.
```

---

## SECTION 9 — How does it end?

*ANNOTATION: for a constitutional/statutory court the operative reversibility question is order-level (appeal, sealing/expungement, reunification reversing removal), not institutional dismantling. Institutional wind-down would require action by the Ohio General Assembly reassigning the Division's jurisdiction. Both are addressed below.*

```
9.1 — Estimated dismantling time:
      Order-level: individual orders are reversible within statutory
      windows — appeal generally within 30 days (App.R. 4); record
      sealing/expungement on the schedule in R.C. 2151.356–2151.358.
      Institutional: ASSUMPTION ~ not less than one legislative
      biennium (~2 years) for the General Assembly to reassign
      jurisdiction and transition cases. A precise figure is UNKNOWN.

9.2 — Dismantling process:
      Institutional wind-down would proceed by statute: reassignment of
      juvenile jurisdiction to another division or court; transfer of
      pending and supervised cases; reassignment of detention and
      placement responsibilities; retention or transfer of records per
      the records-retention schedule; reassignment of staff.

9.3 — Entrenchment factors:
      Constitutional/statutory permanence of the court; sunk capital in
      the 2011 Juvenile Justice Center and the 180-bed detention
      facility; ongoing placement contracts; and downstream records and
      ODYS commitments that persist beyond any single disposition.

9.4 — Data disposition:
      - Personal data: juvenile records sealed/expunged per
        R.C. 2151.356–2151.358; otherwise retained per schedule.
      - Institutional records: retained per records-retention rules.
      - Derived outputs: adjudication records propagated to schools,
        ODYS, and state record systems (see §9.5).
      - Audit logs: retained per records rules.

9.5 — Downstream effect reversibility:
      Most orders are reversible — appeals vacate dispositions, sealing/
      expungement removes records, and reunification reverses removal.
      The principal IRREVERSIBLE downstream effect is permanent custody
      / termination of parental rights (R.C. 2151.414): once an adoption
      finalizes, the severance of the parent-child relationship is, by
      design, not reversible. Under R63/R78 this is the authority's most
      consequential non-reversible output and warrants the strictest
      pre-execution safeguards.

9.6 — Replacement feasibility:
      Juvenile and family jurisdiction could be reassigned to another
      court or a dedicated family court without destabilizing services
      beyond scope; the barriers are statutory and constitutional, not
      operational.

9.7 — Reversibility verification:
      Order-level reversibility is exercised routinely (appeals,
      sealing, reunification). Institutional dismantling has not been
      rehearsed; the §9.1 institutional estimate is therefore estimated,
      not verified (R43).
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): Ohio law (the juvenile division of Common Pleas persists by statute; judges serve six-year elected terms; no sunset); elections; legislative change. Link: https://codes.ohio.gov/ohio-constitution/section-4.1 — "such other courts inferior to the Supreme Court as may from time to time be established by law"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The court does not "end" in the ordinary sense; it persists by statute as the Juvenile Division, with judges on six-year elected terms; structural change requires state legislative action. (Sources are ORC Ch. 2151/2152 and the juvenile due-process framework (In re Gault), with the Division's structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat judicial elections as the operative turnover lever for individual judges rather than any dissolution of the Division.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       The Ohio General Assembly (R.C. Chapters 2151, 2152, 2153) under
       Ohio Constitution Article IV; individual judges are authorized by
       election by the Cuyahoga County electorate (vacancies by
       gubernatorial appointment).

10.2 — Date of current authorization:
       UNKNOWN. ANNOTATION: the court traces to 1902 (the second-oldest
       juvenile court in the United States); the six-judge Cuyahoga
       juvenile division provision in R.C. 2153 carries a 1985 effective
       date; current judges' terms vary by election. There is no single
       "current authorization date" for a standing elected court.

10.3 — Authorization expiration date:
       None statutory. ANNOTATION: the court has no sunset; authority is
       continuous subject to the recurring re-decisions in §10.4.

10.4 — Renewal interval:
       6 years. ANNOTATION (per SCBP-09 §V and the bundle's standing-
       authority rule): with no statutory expiration, this is set to the
       most specific recurring affirmative re-decision that applies — the
       six-year elected judicial term (R.C. 2153.02; Ohio Const. Art.
       IV). A shorter alternative anchor is the county's biennial
       appropriation (2 years), which re-decides resourcing but not the
       court's statutory existence; the electoral term is used as the
       re-decision about the authority itself. Within the 1–10-year
       bound.

10.5 — Renewal evidence declaration:
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: these are authority commitments, left unchecked in a
       third-party record. Public evidence currently exists, in varying
       degrees, for each domain: scope (statutes, dockets, annual
       report); harm compliance (annual report, appellate reversals,
       audits); stop-path integrity (appellate and Supreme Court
       records); dependency/capture (county budget, RECLAIM reporting,
       press investigations); reversibility (sealing/expungement records,
       appellate outcomes). The record therefore speaks to all five
       domains without asserting a commitment on the court's behalf.

10.6 — Necessity-decay acknowledgment:
       [ ] Acknowledged
       ANNOTATION: an authority acknowledgment; not made in a third-party
       record.

10.7 — Aggregate trigger threshold:
       Number of triggers: 8
       Within window of: 90 days
       (Per SCBP-09 §II: declared non-consenting population ~30,000 falls
       in the "1,000 – 100,000" band, range 5–25 in 90 days; 8 is within
       bound.)

10.8 — Aggregate threshold justification:
       Contestability: low. 8 in 90 days sits near the accessible floor
       of the band, well below the 25 ceiling, so it is not gamed-high.
       The non-consenting population is highly vulnerable (minors,
       detained youth, parents at risk of losing children) and has no
       exit, so the framework's bias toward access supports a low,
       reachable threshold.

10.9 — Response time window:
       Days from a witness report filing to required public response: 30
       (SCBP-09 §III default).

10.10 — Response window justification:
        Not required (equals the 30-day default).
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

```
11.1 — Citizen ledger publication:
       Frequency:
       [ ] Quarterly  [x] Annually  [ ] Other:
       Content commitments — the ledger will include:
       [x] Operating expenditures (high-level) — via county budget
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings)
       [x] Structural dependency status — partially, via budget/RECLAIM
       [x] Other (specify): caseload and dispositions via the
           R.C. 2151.18 annual report.
       ANNOTATION (third-party): these reflect what is currently
       published by law and by the county, not commitments the court has
       made under this framework. No framework-form citizen ledger,
       stop-event log, or renewal-status publication currently exists.

11.2 — Threshold change log:
       Not maintained in framework form. ANNOTATION: the R.C. 2151.18
       annual report is the nearest existing analog; a finding, not a
       commitment, in a third-party record.

11.3 — Interpretation change log:
       Not maintained in framework form. ANNOTATION: finding, not
       commitment.

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION: renewal of judicial authority occurs through public
       elections; not a framework-style independent renewal review.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: a registry-side commitment the authority would confirm;
       not asserted in a third-party record. Appellate outcomes are
       publicly recorded by the courts.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

*Third-party convention: all five boxes are left unchecked and all five YAML flags are `false`. §12 is a set of first-person assertions only the authority filing about itself can make.*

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

*Rules addressed: R53 (Anti-Weaponization Clause), R69 (Burden of Proof Reversal), R75 (Evidence Integrity Requirement).*

---

## SECTION 13 — Submitter

```
Submitted by (full name): Registry custodian (third-party filing)
Role / position within or relationship to the authority: Third party
  (registry maintainer); no affiliation with the authority. Record
  content produced by AI (produced_by: ai) from public sources.
Date: 2026-06-10
Contact for follow-up (email or other): [REGISTRY CONTACT PENDING]
```

*Note: only "Registered by [authority name]" appears in the public record; submitter contact details are registry metadata.*

---

> **PUBLIC SOURCES ONLY** — Produced by a third party from public information; not confirmed by the Cuyahoga County Court of Common Pleas, Juvenile Division. Reconstructed thresholds and stop paths are candidates authored by AI (`produced_by: ai`), not commitments by the authority. `mechanism_id` `SCBP-REG-0031` was set from a custodian-supplied filing-plan number; if a record about this authority already exists, use the re-evaluation protocol rather than a second record.

---

*Registered under the Bounded Power Framework — Mechanism Record SCBP-REG-0031-CCJC-OH.*
