---
mechanism_id: SCBP-REG-0004
mechanism_name: "Shaker Heights Department of Building & Housing"
authority_acronym: UNKNOWN
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - government
  - housing
authority_classification: direct
country: US
region: OH
subregion: Cuyahoga County
primary_postal_code: 44120
primary_address: "3400 Lee Road, Shaker Heights, OH 44120"
primary_url: "https://www.shakerheightsoh.gov/162/Building-Housing"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: UNKNOWN
expiration_date: 2030-05-25
renewal_interval_years: 4
funding_types:
  - local_government_mandatory
  - self_funded_fee_for_service
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - residents_of_geographic_area
  - general_public
  - regulated_industry
  - non_consenting_third_parties
  - vulnerable_populations
affected_population_estimate: 30000
non_consenting_population_estimate: 29000
entity_size: small
geographic_specificity: single_municipality
geographic_reach: "City of Shaker Heights, Cuyahoga County, Ohio — approximately 6.3 square miles and roughly 14,200 housing units."
aggregate_threshold_count: 8
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - informational_sovereignty
  - bodily_harm_indirect
algorithmic_decision_systems_used: false
dependency_count_type1: 1
dependency_count_type2: 5
dependency_count_type3: 2
capture_risk_identified: true
disclosure_completeness_assertion: false
update_obligation_committed: false
discoverability_acknowledged: false
burden_of_proof_acknowledged: false
anti_weaponization_acknowledged: false
---

> ⚠️ **AI-GENERATED · UNVERIFIED · MAY CONTAIN FABRICATED FACTS.** This record was produced by an AI from public sources and has **not** been checked by any human. It may contain invented or inaccurate statements — including fabricated case citations, dates, statutes, names, or events — presented in a confident, authoritative tone. **Do not rely on anything in this record as fact.** It is an unverified structural draft pending human verification, not a finding, an assessment, or an allegation.
>
> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by an AI from publicly available information. It has **not** been reviewed, confirmed, or filed by the Shaker Heights Department of Building & Housing. Every harm threshold, stop path, dependency, and commitment below is a third-party reconstruction (`produced_by: ai`), not a declaration the authority has made about itself. If the authority files corrections, this record is updated in place per the authority-after-citizen rule.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

# Mechanism Record — Shaker Heights Department of Building & Housing

---

## SECTION 1 — What is this authority?

```
ANNOTATION: Scoping. This record is scoped to a single bounded coercive
mechanism — the City of Shaker Heights Department of Building & Housing —
not to the City of Shaker Heights as a whole. The City contains other
distinct coercive mechanisms (Police Department, Municipal Court, Finance/
income-tax enforcement, the Fire Department) with their own ceilings, harm
profiles, and stop paths; each would warrant its own Mechanism Record. The
Department was named directly by the filer as a bounded mechanism, so this
record does not treat it as a coordinating layer and does not hand off to
per-department sub-records.

1.1 — Mechanism name (the public identifier, not the legal name):
     Shaker Heights Department of Building & Housing ("the Department").
     Headed by a Director of Building & Housing; located at 3400 Lee Road,
     Shaker Heights, OH 44120.

1.2 — Functional description:
     The Department conditions, inspects, and enforces the construction and
     physical-maintenance condition of buildings and lots within the City.
     In plain functional terms it can:
       - Require and issue building permits before construction, alteration,
         or demolition; inspect that work; and stop work performed without a
         permit (Building Code, Ch. 1303; §1303.08).
       - Require an interior/exterior Point of Sale (POS) inspection of any
         residential property before transfer; issue a Certificate of
         Inspection or Certificate of Compliance valid 24 months; and
         condition transfer on either correction of cited violations or
         deposit of escrow equal to 150% of the estimated repair cost, held
         by the City (Housing Code Ch. 1415; City statements).
       - Require an annual Housing Rental License / Certificate of Occupancy
         for rental property and inspect those units (Housing Code Ch. 1413,
         1421; §1411.01 restricts leasing for occupancy).
       - Inspect owner-occupied, rental, commercial, and complaint-driven
         properties against minimum-maintenance and exterior/landscaping
         standards (Ch. 1411, 1412).
       - Issue notices of violation, orders to correct, and placards;
         declare emergency conditions; and recover expenses and costs
         (Ch. 1409: §§1409.03–1409.07).
       - Refer noncompliance for prosecution as a misdemeanor of the first
         degree, with each day of violation a separate offense (§1409.99;
         see §3.2).
       - Enforce the City's prohibition on short-term (under-30-day) rentals
         through the rental-licensing function (Ord. 25-76; Housing Code
         §§1413.06, 1413.10).
       - Administer the City's Land Bank program for city-owned vacant lots.

     What it does NOT do: it does not adjudicate the prosecutions it refers
     (the Municipal Court does), does not decide appeals of its own orders
     (the Board of Appeals does), and does not set the underlying building
     standards (the State of Ohio does — see §6.8).

1.3 — Authority classification:
     [x] Direct
     [ ] Indirect — describe the form of indirect influence:
     [ ] Both
     ANNOTATION: Classified direct. The Department issues binding directives
     (permits, licenses, violation orders, placards, escrow conditions,
     prosecution referrals). Its POS Certificate and escrow status are read
     and relied on by lenders, title companies, and buyers, which is an
     output-read-by-others channel disclosed in §3.5 — but that channel is a
     consequence of a direct regulatory clearance the Department itself
     requires, not a discretionary score others choose to act on, so the
     substantive classification is direct rather than "both."

1.4 — Domain (select primary; mark others if applicable):
     [x] Government   (primary)
     [ ] Economic
     [ ] Technology
     [ ] Infrastructure
     [ ] Data / Information
     [ ] Education
     [ ] Healthcare
     [ ] Cultural / Religious
     [ ] Voluntary association
     [x] Other (describe): Housing / property-maintenance regulation

1.5 — Statutory or constitutional basis:
     - City Charter of Shaker Heights and Administrative Code (establishes
       the Department and the office of Director of Building & Housing).
     - Codified Ordinances Part Thirteen (Building Code, incl. Ch. 1301,
       1303) and Part Fourteen (Housing Code, incl. Ch. 1403, 1407, 1409,
       1411, 1412, 1413, 1415, 1417, 1419, 1421).
     - State of Ohio: residential and commercial building certification by
       the Ohio Board of Building Standards; Ohio Building Code / Residential
       Code of Ohio (state-promulgated standards the Department enforces).
     - Ohio R.C. Ch. 1901 (jurisdiction of the Shaker Heights Municipal
       Court, which hears the Department's enforcement cases).
     - Ohio R.C. Ch. 2506 (administrative appeal of final municipal
       decisions to the Court of Common Pleas — see §5).
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): Shaker Heights Codified Ordinances Part Thirteen (Building Code) and Part Fourteen (Housing Code), incl. Ch. 1303, 1409, 1413, 1415; City Charter/Administrative Code (Director of Building & Housing); Ohio Board of Building Standards / Ohio Building & Residential Codes. Link: https://codelibrary.amlegal.com/codes/shakerhts/latest/shakerhts_oh/0-0-0-25141 — "a written notice stating the violation therein"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description (permits, inspections, POS certificates, rental licensing, violation orders/placards, prosecution referral, Land Bank) and the "direct" classification verified against the cited ordinances and the city's Building & Housing pages. The POS-certificate channel read by lenders/title flows from a clearance the Department itself requires, not a discretionary score, so the classification is direct, not "both." (Sources are the cited charter/ordinance/ORC provisions and public records, with city structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify "both" given the POS-certificate channel read by lenders; the record keeps "direct" because that channel flows from a clearance the Department itself requires.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [x] General public (no opt-in required to be affected)
     [x] Residents of defined geographic area (specify): owners and
         occupants of property within the City of Shaker Heights
     [ ] Customers / voluntary service users
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [x] Regulated industry participants (landlords, licensed contractors,
         developers, real-estate sellers/agents)
     [ ] Criminal justice involved individuals
     [ ] Children / minors
     [x] Vulnerable populations (specify): elderly and lower-income owner-
         occupants for whom repair-or-escrow obligations may be financially
         significant (~18% of residents are 65+; ~8.5% below the poverty line)
     [ ] Future generations (long-duration environmental or financial impact)
     [x] Non-consenting third parties (describe): prospective buyers,
         non-resident property owners, and occupants who did not choose the
         City's code regime but are subject to it by virtue of property
         location

2.2 — Approximate number of people directly affected:
     ASSUMPTION: ~30,000. City resident population is 29,439 (2020 census;
     ~28,500 in 2024 estimates), living in roughly 14,200 housing units.
     The directly-affected set is approximately all residents plus non-
     resident owners/landlords and the annually changing pool of buyers and
     sellers transacting in the City.

2.3 — Of the affected population, what number/proportion are non-consenting:
     ASSUMPTION: ~29,000 — effectively the entire affected population.
     Owning, occupying, renting, buying, or selling property in Shaker
     Heights subjects a person to the building and housing code without an
     opt-in. Per the §2.3 voluntary-but-stuck test, residence and property
     ownership are not meaningfully voluntary with respect to the code: a
     resident cannot remain in their home and decline the POS regime, the
     rental-license regime, or the maintenance code. The non-consenting
     figure therefore governs the §10.7 threshold range (1,000–100,000 band).

2.4 — Vulnerable population specifics:
     [x] Children (under age of majority) — present as occupants but not as
         a category the Department acts upon distinctly; protective measure:
         emergency-condition and placarding provisions (§1409.05, §1409.06)
         exist to address unsafe occupancy.
     [ ] Patients during medical care
     [ ] Detained or confined persons
     [ ] Persons in coercive economic relationships
     [x] Persons unable to advocate for themselves due to disability,
         incapacity, or circumstance — elderly/low-income owner-occupants
         facing repair-or-150%-escrow obligations. Public sources note a Fair
         Housing Assistance Program and home-repair loan/grant resources;
         whether these reach this population at the point of a POS or
         maintenance order is UNKNOWN from public sources.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): 2020 U.S. Census (29,439 residents; ~14,200 housing units); City demographic data (~18% age 65+, ~8.5% below poverty); Housing Code Ch. 1411/1413/1415 (owners, occupants, landlords, buyers/sellers subject to the code). Link: https://ohioauditor.gov/AuditSearch/Reports/2025/City_of_Shaker_Heights_2024_Cuyahoga_FINAL.pdf — "a population of 29,439, (2020 Census)"
Claim Type:
[ ] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: ~30,000 affected approximates residents plus non-resident owners/landlords and the annual buyer/seller pool; ~29,000 non-consenting reflects that owning, occupying, or transacting property in the city subjects a person to the code without opt-in. Vulnerable-population figures from city demographics. §II 1,000-100,000 band. (Sources are the cited charter/ordinance/ORC provisions and public records, with city structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A narrower count (only current owner-occupants) would still fall in the same §II band.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
     [x] Single municipality (specify): City of Shaker Heights, Cuyahoga
         County, Ohio (~6.3 sq mi; ZIP 44120, 44122, 44118).
     [ ] Multi-municipality
     [ ] Single county/parish
     [ ] Multi-county
     [ ] Single state/province
     [ ] Multi-state/multi-province
     [ ] Single nation
     [ ] Multi-national
     [ ] Global

3.2 — Coercive ceiling:
     The strongest actions available to the Department and their limits:
       - Permit / certificate denial and stop-work orders on unpermitted
         construction (Ch. 1303).
       - Conditioning a residential property transfer on POS compliance:
         correction of cited violations OR deposit of escrow equal to 150%
         of the estimated repair cost, held by the City until repairs are
         verified (Ch. 1415; City statements).
       - Issuance of violation notices, correction orders, and placards
         declaring a structure unfit for occupancy (§1409.06).
       - Cost recovery for City-performed corrective work (§1409.07).
       - Referral for prosecution: a Housing Code violation is a misdemeanor
         of the first degree unless otherwise specified, penalized per
         Administrative Code §101.99, with each day of violation a separate
         offense (§1409.99). The Ohio statutory maximum for a first-degree
         misdemeanor is a fine of up to $1,000 and a jail term of up to 180
         days per offense (R.C. 2929.24 / 2929.28).
     ANNOTATION: The Department itself does not impose the criminal penalty;
     it refers, and the Shaker Heights Municipal Court adjudicates and
     sentences. The daily-separate-offense structure means accrued exposure
     for a sustained violation can substantially exceed a single $1,000
     maximum; the actual fines imposed are a judicial determination not
     within the Department's ceiling.

3.3 — Resource ceiling:
     Maximum operating budget: UNKNOWN (not separately determinable from
       public sources; funded by the City general fund plus permit, license,
       POS, and escrow-administration fees).
     Maximum staff (FTE): UNKNOWN (a Building & Housing staff directory
       exists; headcount not stated in sources reviewed).
     Maximum data systems and data volume: principal system is the
       CitizenServe online platform used for permits, licenses, POS, and
       escrow; property/violation records also tracked. Volume UNKNOWN.

3.4 — Explicit exclusions — what this authority may NOT do:
     ANNOTATION: A third party cannot bind the Department to exclusions it
     has not adopted. The items below are reconstructed outer bounds implied
     by the cited code and by the separation of functions; they are
     candidates, not the Department's declarations.
     [x] Geographic exclusions: may not inspect or enforce outside the City
         limits of Shaker Heights.
     [x] Action exclusions: may not adjudicate or sentence the prosecutions
         it refers (Municipal Court); may not decide appeals of its own
         orders (Board of Appeals); may not set building standards (State of
         Ohio). May not detain persons.
     [x] Data exclusions: candidate — inspection records are subject to the
         Ohio Public Records Act; the reconstructed bound is that individual
         records should not be retained or indexed beyond the purpose of the
         collection (see §4.6).
     [x] Procedural exclusions: candidate — should not enter inspection or
         enforcement contractor relationships compensated as a share of
         penalties, escrow, or citation revenue (R66 anti-proxy concern; no
         such arrangement is documented in public sources).
     [ ] Temporal exclusions: none reconstructed.
     [x] Other exclusions: right of entry for inspection is bounded by
         §1409.02 and constitutional limits; emergency entry is bounded by
         §1409.05.

3.5 — Indirect influence boundaries:
     Although classified direct (§1.3), the Department produces outputs that
     others read and act upon:
       - POS Certificate of Inspection / Certificate of Compliance and escrow
         status — used by buyers, sellers, real-estate agents, title
         companies, and lenders to decide whether and on what terms a
         residential transfer closes.
       - Recorded violation status / cost-recovery liens — used by the
         Cuyahoga County Recorder/Fiscal Officer and by title examiners.
       - Rental-license status — used by tenants and prospective tenants and,
         per Council direction, potentially by short-term-rental platforms.

3.6 — Anti-proxy declaration:
     Candidate (third-party reconstruction): the Department should not
     achieve, through complaint-driven targeting, "troubled-property"
     prioritization, or escrow-cost structuring, an effect it could not
     impose directly — e.g., using selective inspection intensity to produce
     outcomes that function as a penalty not authorized by ordinance
     (R66, R74). No such proxy use is documented in public sources; this is
     a structural placeholder, not a finding.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): Building/Housing Code Ch. 1303, 1409, 1415 (stop-work, placarding, escrow, cost recovery); §1409.99 (first-degree misdemeanor, each day a separate offense); Ohio R.C. 2929.24/2929.28 (misdemeanor max $1,000 / 180 days); City statements (150% POS escrow); CitizenServe platform. Link: https://codelibrary.amlegal.com/codes/shakerhts/latest/shakerhts_oh/0-0-0-25198 — "be deemed guilty of a misdemeanor of the first degree"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Coercive ceiling verified against the cited ordinances and Ohio penalty statutes: the Department conditions transfers (correction or 150% escrow), issues orders/placards, and refers for prosecution, but does not itself adjudicate or sentence (the Municipal Court does). Budget/FTE/data-volume UNKNOWN from public sources. (Sources are the cited charter/ordinance/ORC provisions and public records, with city structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could read the daily-separate-offense exposure as a heavier ceiling than a single $1,000 max; the record notes accrued exposure is a judicial determination outside the Department's ceiling.
```

---

## SECTION 4 — What harms can it cause?

```
ANNOTATION: In this third-party record every threshold below is an AI-
reconstructed candidate, not a commitment the Department has made. They are
stated as measurable conditions so a reviewer or the authority can adopt,
revise, or reject them.

4.1 — Bodily harm threshold:
     Threshold: —
     [x] Not applicable — justification: The Department's direct actions are
         administrative and civil (inspection, notice, order, permit/license
         conditioning, prosecution referral) and involve no direct physical
         contact with persons. An indirect bodily-harm pathway (displacement
         and financial-distress health effects) is captured at §4.7 rather
         than as a primary threshold. A contesting party may file a Challenge
         under SCBP-08.

4.2 — Agency impairment threshold:
     Threshold (candidate): If, in any rolling 12-month period, more than 5%
     of issued code-enforcement notices are found on appeal or in court to
     have omitted the notice content or the appeal-rights disclosure required
     by §1409.03 / §1409.09 — or if appeal filings that should suspend
     enforcement under §1409.09 are not in fact suspended — a stop review is
     triggered. (Agency impairment = interference with the ability to
     contest or access the correction process.)
     [ ] Not applicable

4.3 — Ecological damage threshold:
     Threshold: —
     [x] Not applicable — justification: The Department inspects and enforces
         structural and maintenance standards; it holds no authority to
         discharge pollutants or alter ecological systems. Yard/landscaping
         maintenance (Ch. 1412) governs property condition, not ecological
         output.

4.4 — Generational binding threshold:
     Threshold: —
     [x] Not applicable — justification: The Department imposes no obligation
         that binds future generations to non-revisable commitments. Escrow
         holds and cost-recovery liens attach to specific properties and are
         released on repair or payment; they are not multi-generational
         bindings.

4.5 — Communicative suppression threshold:
     Threshold: —
     [x] Not applicable — justification: Inspection reports and records are
         subject to the Ohio Public Records Act; the Department does not hold
         a monopoly on information others need to protect themselves. (A
         records-access failure would surface under §4.2 agency impairment.)

4.6 — Informational sovereignty threshold:
     Threshold (candidate): If individual code-violation or POS records tied
     to a named owner remain publicly indexed and retrievable more than 7
     years after the violation is cured or the property is brought into
     compliance, without an available correction/closure annotation, a stop
     review is triggered (R22 — no permanent, indefinite indexing of
     individuals).
     [ ] Not applicable

4.7 — Additional harm thresholds (any harm category not covered above):
     Category name: Indirect bodily harm / housing-stability harm via
       displacement and financial distress.
     Threshold (candidate): (a) If condemnation/placarding under §1409.06
       results in occupant displacement at a rate exceeding the rate observed
       in comparable inner-ring Cuyahoga County suburbs over a rolling
       12-month period; or (b) if more than a defined share of POS
       transactions in a 12-month period close via the 150%-escrow path
       rather than pre-transfer correction in a way that concentrates among
       lower-income or elderly owners — either condition triggers a review of
       whether maintenance/POS enforcement is producing housing-instability
       effects beyond its authorized purpose.
     ANNOTATION: Public data point for calibration — the City states housing
     code violations are corrected before transfer in more than 70% of POS
     cases, implying that under ~30% proceed via escrow or post-transfer
     correction. A reviewer should obtain the per-income/age breakdown to set
     condition (b) precisely; that breakdown was not in public sources.

4.8 — Threshold change-log commitment:
     [ ] Yes — committed
     [ ] Cannot commit — explain:
     ANNOTATION: Left unmarked. This is a first-person commitment only the
     authority can make; a third-party record cannot assert it on the
     Department's behalf.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect (indirect) — pathway: documented indirect bodily-harm pathway (bodily_harm_indirect, per §4.1/§4.7); safeguard: independent stop paths declared in §5 — Shaker Heights Municipal Court (and appellate review); Shaker Heights City Council; Board of Appeals, with administrative appeal to Common Pleas; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Shaker Heights Municipal Court (and appellate review); Shaker Heights City Council; Board of Appeals, with administrative appeal to Common Pleas; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Shaker Heights Municipal Court (and appellate review); Shaker Heights City Council; Board of Appeals, with administrative appeal to Common Pleas; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Shaker Heights Municipal Court (and appellate review); Shaker Heights City Council; Board of Appeals, with administrative appeal to Common Pleas; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: indefinite retention or classification of individuals with no built-in exit; safeguard: independent stop paths declared in §5 — Shaker Heights Municipal Court (and appellate review); Shaker Heights City Council; Board of Appeals, with administrative appeal to Common Pleas, plus any removal/expiration process; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 ecological not applicable and §4.4 generational binding not applicable; no irreversible ecological or generational pathway.

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint).*

---

### Evidence Basis — Section 4

```text
Source(s): Housing Code §§1409.03/1409.06/1409.09 (notice, placarding, appeal-rights, enforcement suspension on appeal); Ohio Public Records Act; City statement (>70% of POS cases corrected before transfer); city demographics (elderly/low-income owners). Link: https://codelibrary.amlegal.com/codes/shakerhts/latest/shakerhts_oh/0-0-0-25164 — "a placard warning of the existence of such vacation order"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates: agency-impairment (defective notice/appeal-rights), informational-sovereignty (indefinite indexing of cured violations, R22), and indirect housing-stability harm via condemnation displacement or escrow-path concentration among lower-income/elderly owners. The >70% pre-transfer-correction figure is the city's stated calibration point; the per-income/age breakdown was not in public sources. (Sources are the cited charter/ordinance/ORC provisions and public records, with city structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat the escrow path as ordinary code administration rather than a displacement-harm pathway; the record frames disproportionate escrow-path concentration as a candidate review trigger.
```

---

## SECTION 5 — What stops it?

```
ANNOTATION: Stop paths reconstructed from public structure. For a municipal
code-enforcement department, two of the three are genuinely independent
(judicial and legislative branches); the administrative appeal body is
appointed by the City and is independent of the Department though not of the
City. Each is described honestly.

STOP PATH 1 — Shaker Heights Municipal Court (and appellate review)
  Who can activate it: any person prosecuted for, or contesting, a code
    matter; the court acts on its own judicial authority.
  Trigger condition: both — a referred prosecution, or a contested
    enforcement action raising a legal or constitutional defect.
  What "stopped" means: dismissal of charges, refusal to convict, or a
    ruling that an order is unenforceable as applied; halts that enforcement
    line.
  Independence justification: the Municipal Court is the judicial branch,
    established under Ohio R.C. Ch. 1901, structurally separate from the
    City executive and from the Department; its jurisdiction also spans four
    other municipalities, further separating it from Shaker Heights' executive.
  Post-stop review process and timeline: ordinary criminal/civil docket
    procedure; appealable to the Cuyahoga County Court of Common Pleas and
    the Ohio Eighth District Court of Appeals.

STOP PATH 2 — Shaker Heights City Council
  Who can activate it: the elected City Council, by ordinance.
  Trigger condition: judgment-based — Council may amend or repeal the
    Building/Housing Code provisions, restructure or defund the Department,
    or suspend a program (e.g., the POS regime, which Council amended in 2025).
  What "stopped" means: amendment, repeal, defunding, or restructuring that
    removes or narrows the Department's authority.
  Independence justification: Council is the legislative branch, elected
    separately from the administration that contains the Department; it is
    not within the Department's reporting chain.
  Post-stop review process and timeline: ordinary legislative process
    (readings, committee, public comment); no fixed deadline.

STOP PATH 3 — Board of Appeals, with administrative appeal to Common Pleas
  Who can activate it: any owner, agent, or operator subject to a Director's
    order or notice (§1409.09).
  Trigger condition: judgment-based — a written appeal filed within 30 days
    of the order/notice (10 days for emergency orders under §1409.05).
  What "stopped" means: per §1409.09, except in emergencies, filing a timely
    appeal SUSPENDS enforcement of the contested notice until the Board acts.
    The Board may sustain, modify, or overturn the order.
  Independence justification: the Board of Appeals is a body distinct from
    the Department that hears appeals from housing/code/nuisance notices.
    Its independence is partial — its members are appointed within the City —
    so a Board decision can be carried further by administrative appeal to
    the Cuyahoga County Court of Common Pleas under Ohio R.C. Ch. 2506, which
    is fully independent.
  Post-stop review process and timeline: Board hearing at a time/place it
    fixes; failure to file within the statutory window waives the appeal;
    R.C. 2506 appeal follows the Board's final decision.

5.4 — Penalty for activating stop:
     [x] Confirmed — no penalty applies: §1409.09 establishes appeal as a
         right and suspends enforcement on a timely filing; Ohio law provides
         the R.C. 2506 appeal as of right. No fee penalty for appealing is
         documented (filing/court fees are ordinary process costs, not
         penalties for activation).
     [ ] Exception claimed

5.5 — Stop-path independence verification:
     [x] Yes — explain how: Stop Paths 1 and 2 (court and Council) operate on
         their own authority and require no cooperation from the Department;
         a litigant can pursue a defense or an R.C. 2506 appeal regardless of
         the Department's position. Stop Path 3's enforcement-suspension on
         appeal is self-executing under the ordinance.
     [ ] No

5.6 — Civic trigger acknowledgment:
     [ ] Acknowledged
     ANNOTATION: Left unmarked — a first-person acknowledgment only the
     authority can give. Independently, any affected party may file an
     SCBP-08 civic trigger regardless of acknowledgment.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): Shaker Heights Board of Appeals (appeals of Department orders); Shaker Heights Municipal Court (Ohio R.C. Ch. 1901; adjudicates referred prosecutions); Ohio R.C. Ch. 2506 (administrative appeal to the Court of Common Pleas); Ohio Board of Building Standards (sets the standards). Link: https://codelibrary.amlegal.com/codes/shakerhts/latest/shakerhts_oh/0-0-0-25180 — "shall have the right to appeal from any order of, or written notice issued by the Director of Building and Housing"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths verified against the cited statutes and the separation of functions: the Board of Appeals hears order appeals, the Municipal Court adjudicates referred cases, and R.C. 2506 provides judicial review in Common Pleas, all independent of the Department. (Sources are the cited charter/ordinance/ORC provisions and public records, with city structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight the Board of Appeals (a city body) as less independent than the courts; the record records the R.C. 2506 Common Pleas route as the structurally independent backstop.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under this authority):
     1) Shaker Heights Fire Department — during POS inspection of apartment
        buildings, inspects common areas and fire-code conditions; its
        findings are operationalized within the POS process the Department
        administers.
        Compensation structure:
        [ ] Flat fee per action
        [ ] Hourly / project-based
        [ ] Retainer
        [ ] Revenue share
        [ ] Outcome-tied
        [ ] Uncompensated / volunteer
        [x] Other — describe: intra-municipal; no inter-departmental charge
            documented.
     ANNOTATION: Residential inspections are performed by City-employed
     inspectors, not outside contractors, per City sources — so no private
     enforcement contractor is recorded as a Type 1 extension.

6.2 — Type 2 dependencies (independent authorities with a structural relationship):
     1) Shaker Heights City Council — upstream; authorizes the Department and
        its code by ordinance.
     2) Shaker Heights Municipal Court — both directions; downstream (depends
        on the Department's referrals to have cases) and upstream (the
        Department depends on the court for enforcement effect).
     3) Board of Appeals — downstream relationship; reviews the Director's
        orders.
     4) Ohio Board of Building Standards — upstream; certifies the
        Department's residential and commercial building authority and
        promulgates the standards it applies.
     5) Cuyahoga County (Fiscal Officer / Recorder; Sheriff for court-ordered
        sales) — upstream/lateral; property ownership records, lien
        recording, and sheriff's-sale transfers that trigger POS obligations.

6.3 — Type 3 dependencies (infrastructure whose failure would compromise
      stop paths or auditability):
     1) CitizenServe online platform (vendor) — if the platform failed or
        the vendor restricted data export, the Department's records of
        notices, POS status, escrow accounts, license status, and appeal
        timelines could be inaccessible, compromising the auditability of
        scope, harm thresholds, and the §1409.09 suspension mechanism.
     2) Cuyahoga County property-records / recording infrastructure — failure
        would impair lien recording and release and the traceability of
        propagated POS/violation status (bears on §9.5 downstream
        reversibility).

6.4 — Capture risk identification:
     [ ] No
     [x] Yes — identify and describe the structural risk:
        (a) Single-vendor data control: CitizenServe is the principal system
            of record for permits, licensing, POS, and escrow and is unlikely
            to be replaceable within 90 days without disruption (R03/R12).
        (b) Fee-revenue / required-activity alignment: the Department both
            requires activities (permits, POS, rental licenses, escrow
            administration) and collects fees for them. The share of the
            Department's budget drawn from these fees versus the general fund
            is UNKNOWN from public sources; the alignment is disclosed here
            so a reviewer can obtain the figure (Step 7 enforcement-revenue
            disclosure; R50). funding_concentration_max_pct = UNKNOWN.

6.5 — Reversibility-affecting dependencies:
     - Open escrow accounts (City-held funds at 150% of repair estimates)
       must be reconciled and disbursed/returned before wind-down completes.
     - CitizenServe data must be exported and preserved for records and
       audit continuity.
     - Recorded liens and POS/violation statuses at the County must be
       released or annotated.

6.6 — Coordination disclosures:
     The Department coordinates with the Fire Department (POS), the Law
     Director's office (enforcement/prosecution), and Council (policy). This
     is ordinary intra-municipal coordination; no shared cross-jurisdiction
     authority system is indicated that would consolidate under R55/R59.

6.7 — Disclosure completeness assertion:
     [ ] Asserted
     ANNOTATION: Not asserted — third-party record. Dependencies listed are
     those determinable from public sources; the set is not represented as
     complete.

6.8 — External authority operationalization (R72):
     1) State of Ohio building standards (Ohio Building Code / Residential
        Code of Ohio; Ohio Board of Building Standards):
        - Decides: the technical standards a structure must meet.
        - Operationalized: the Department applies and enforces these as its
          own permit and inspection requirements.
        - Can the affected party distinguish? Partially — code citations
          reference state standards, but the enforcing face is the Department.
     2) Licensed-contractor repair estimates (escrow):
        - Decides: the estimated cost of repairs, which sets the 150% escrow
          amount.
        - Operationalized: the Department holds escrow at 150% of that
          external estimate as a transfer condition.
        - Can the affected party distinguish? Partially — the owner obtains
          the estimate, but the resulting escrow obligation is experienced as
          the City's requirement.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): Ohio Board of Building Standards / Ohio Building & Residential Codes (the standards the Department enforces, R72); City general fund plus permit/license/POS/escrow fees; CitizenServe platform; Shaker Heights Municipal Court (adjudication dependency). Link: https://codes.ohio.gov/ohio-revised-code/section-3781.10 — "The board of building standards shall formulate and adopt rules governing the erection, construction, repair, alteration, and maintenance of all buildings"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: the Department operationalizes state-set building standards (R72 external operationalization), depends on city funding plus fee revenue, on the CitizenServe records platform (Type 3), and on the Municipal Court for adjudication (Type 2). (Sources are the cited charter/ordinance/ORC provisions and public records, with city structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat fee-funded enforcement as a capture surface (revenue tied to permits/escrow); the record notes the funding mix without asserting a capture finding.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
     - POS correction-before-transfer rate (publicly cited at >70%): aggregate
       publication Y; individual N; methodology N (partial).
     - Permit / inspection volumes: aggregate likely (council/budget docs)
       UNKNOWN extent; individual N; methodology N.
     - Violation-notice counts and dispositions: aggregate UNKNOWN; individual
       available via public records on request; methodology N.
     - Rental-license counts and exemptions: aggregate UNKNOWN; individual N;
       methodology partial (process published).
     - Escrow accounts and amounts (150% of estimate): aggregate UNKNOWN;
       individual N; methodology Y (the 150% rule and process are published).
     ANNOTATION (R67): metrics showing Aggregate-N + Methodology-N are
     auditability-floor concerns a reviewer should press on.

7.2 — Indirect signals:
     The Department describes "strategic initiatives aimed at targeting
     troubled properties." Such prioritization materially influences which
     properties receive enforcement attention and is a §7.2 disclosure even
     though it is not a published metric. Complaint-driven inspection
     (including for short-term-rental enforcement) is another prioritization
     channel. The criteria defining "troubled" are not public.

7.3 — Algorithmic decision systems:
     [ ] Yes
     [x] No
     ANNOTATION: CitizenServe functions as permitting/licensing workflow
     software, not a documented algorithmic or risk-scoring decision system.
     If automated prioritization or scoring were in use, it would require
     §7.3 declaration; none is documented in public sources.

7.4 — Outcome-versus-declaration check:
     [ ] Committed — describe process:
     [ ] Cannot commit — explain:
     ANNOTATION: Left unmarked — a forward commitment only the authority can
     make. The §7.2 "troubled-property" targeting is the place an R79/R80
     outcome-vs-declaration check would most need to operate (do enforcement
     outcomes track only declared criteria?).
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): Building/Housing Code (permit, license, POS, and violation records); CitizenServe platform; Ohio Public Records Act; City statement (>70% POS pre-transfer correction). Link: https://ohioauditor.gov/AuditSearch/Reports/2025/City_of_Shaker_Heights_2024_Cuyahoga_FINAL.pdf — "the Building and Housing Department conducted 565 new point of sale inspections"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The decision-shaping records are permits, licenses, POS certificates, and violation/placard records held in CitizenServe and subject to the Ohio Public Records Act; no proprietary scoring layer. The aggregate POS-correction rate is publicly stated; per-record data is property-level. (Sources are the cited charter/ordinance/ORC provisions and public records, with city structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note that property-level violation records, while public, can persist and affect owners; that retention concern is captured at §4.6.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
     Reconstructed: no public, automatic drift-monitoring mechanism specific
     to the Department is documented. External checks on expansion are the
     Council (ordinance control), the Board of Appeals (per-order), and the
     courts (per-case). None publishes a recurring scope-drift metric. This
     is a candidate gap a reviewer should confirm.

8.2 — Capture risk monitoring:
     Reconstructed: no public mechanism specifically monitors the fee-revenue
     alignment (§6.4(b)) or single-vendor data dependency (§6.4(a)). City
     budget review by Council is the closest existing check.

8.3 — Audit interfaces:
     - Published proactively: code text (American Legal Publishing), POS and
       rental-license process pages and FAQs, periodic City news on policy
       changes, public Council proceedings.
     - Available on request: individual inspection/violation records via the
       Ohio Public Records Act.
     - Restricted: internal prioritization criteria for "troubled
       properties"; per-property data aggregated by income/age (not
       published). Grounds not stated.

8.4 — Adversarial exposure (R81):
     Can an external party with no insider access evaluate scope, effect,
     harm thresholds, dependencies, reversibility, and stop capability?
     Partially. Scope, stop capability, and coercive ceiling are well
     evidenced in public code. Effect distribution (who bears escrow/
     displacement burdens), drift, and capture exposure are not publicly
     measurable without records requests. Gaps: outcome data by population;
     fee-vs-general-fund budget share; "troubled-property" criteria.

8.5 — Known structural failure modes:
     Reconstructed from comparable code-enforcement authorities:
       - Enforcement-revenue alignment (fees tied to required activity).
       - Disparate effect of repair-or-escrow burdens on low-income/elderly
         owners (housing-stability risk; §4.7).
       - Single-vendor records dependency (auditability risk; §6.3/§6.4).
       - Notice/appeal-rights process failures (§4.2).

8.6 — Trade-secret / confidentiality declarations:
     None claimed in public sources. The CitizenServe platform's internals
     are vendor IP, but the Department's records within it are public-records
     subject; no trade-secret barrier to the R67 floor is documented.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): Shaker Heights Board of Appeals; Ohio R.C. Ch. 2506 (judicial review); Ohio Public Records Act (inspection records); Ohio Auditor of State audit of the City; City Council oversight of the Department's budget. Link: https://codes.ohio.gov/ohio-revised-code/section-2506.01 — "may be reviewed by the court of common pleas of the county in which the principal office of the political subdivision is located"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from the appeal/judicial-review routes, public-records access to inspection records, the mandatory state audit, and Council budget oversight, all external to the Department. (Sources are the cited charter/ordinance/ORC provisions and public records, with city structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note that routine code enforcement receives less external scrutiny than its volume warrants; the record distinguishes available from exercised oversight.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
     Candidate: 180 days from a termination/transfer order to complete
     cessation. Justification: building-code enforcement is mandatory under
     Ohio law and must be transferred to the County or State rather than
     simply stopped; open escrow accounts and recorded liens must be
     reconciled; records must be exported and preserved. Local-only
     functions (POS, local maintenance code) could lapse faster, but the
     binding path is the building-code transfer.

9.2 — Dismantling process:
     - Week 1: freeze new permit/POS/license intake; notice to the public,
       title industry, and the County; inventory open escrow accounts,
       liens, and pending appeals.
     - Months 1–3: complete in-flight inspections; reconcile and disburse or
       return escrow funds; transfer mandatory building-code administration
       to Cuyahoga County or the State; export CitizenServe records.
     - Months 3–6: release or annotate recorded liens/POS statuses; archive
       records per Ohio retention schedules; reassign staff; close the
       CitizenServe instance.

9.3 — Entrenchment factors:
     - Ohio law requires building-code enforcement somewhere — the function
       cannot be eliminated, only ceded (R61: not a candidate for outright
       removal, but for transfer).
     - City-held escrow funds and recorded liens create reconciliation
       obligations.
     - Fee revenue currently funds part of operations (share UNKNOWN);
       removing it requires a budget adjustment.
     - Downstream POS/violation statuses are embedded in title records.

9.4 — Data disposition:
     - Personal data (owner/occupant contact, inspection findings): archived
       per Ohio public-records retention; minimized where retention purpose
       has lapsed.
     - Institutional records (permits, licenses, orders): transferred to the
       successor authority and archived.
     - Derived outputs (POS certificates, escrow/lien statuses): released or
       annotated as closed (R60, R63, R65).
     - Audit logs: preserved through and after transfer.

9.5 — Downstream effect reversibility:
     POS certificates, escrow holds, recorded cost-recovery liens, and
     violation statuses propagate to the County Recorder, title companies,
     and lenders. On termination, the reversal mechanism is: release of liens
     at the County, issuance of closure annotations on POS/violation records,
     and notice to title/lender consumers that statuses are superseded
     (R63, R65). No automated propagation-purge mechanism is documented;
     reversal is presently manual.

9.6 — Replacement feasibility:
     Feasible. Mandatory building-code enforcement can be assumed by Cuyahoga
     County or the State of Ohio; local POS and maintenance functions can be
     discontinued without destabilizing services beyond the Department's
     scope. Principal barriers are escrow reconciliation and lien release,
     both addressed in §9.2 (R51, R61).

9.7 — Reversibility verification:
     No public record of a dismantling rehearsal, shutdown simulation, or
     transfer drill. Under R43 the §9.1 timeline is therefore treated as
     estimated, not verified.
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): City Charter/Administrative Code (the Department exists by ordinance, not by sunset); escrow-release and lien-release provisions (Ch. 1409/1415); Ohio Public Records retention law. Link: https://codes.ohio.gov/ohio-revised-code/section-149.351 — "All records are the property of the public office concerned"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The Department does not "end" in the ordinary sense; it persists by city ordinance and would change only through Council action or restructuring. Its property-specific holds (escrow, cost-recovery liens) release on repair or payment rather than binding indefinitely, so generational binding is N/A. (Sources are the cited charter/ordinance/ORC provisions and public records, with city structure verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat a Council decision to restructure or merge building/housing functions as the realistic "ending" lever; that is an external legislative action.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
      City of Shaker Heights — established by City Charter and Codified
      Ordinances (Council). Building authority certified by the Ohio Board of
      Building Standards.

10.2 — Date of current authorization:
      UNKNOWN. The Department and code long predate available records; the
      City stated in 2025 that the POS amendments were the first major
      changes "in more than 20 years," placing the current POS framework's
      origin at or before the early 2000s. The Department's establishment
      date is not determinable from public sources.

10.3 — Authorization expiration date:
      2030-05-25 (candidate). ANNOTATION: a municipal department carries no
      statutory sunset; this date is the framework-imposed first renewal,
      computed from this record's date plus the §10.4 interval. It is not an
      actual expiration the City has set.

10.4 — Renewal interval:
      4 years. Within SCBP-09 §V bounds (1–10). Reconstructed as moderate-
      scope: a coercive local enforcement function, established and narrow in
      domain but bearing on housing stability, warrants a mid-range interval.

10.5 — Renewal evidence declaration:
      [ ] Scope integrity evidence
      [ ] Harm compliance evidence
      [ ] Stop path integrity evidence
      [ ] Dependency and capture evidence
      [ ] Reversibility evidence
      ANNOTATION: Left unmarked — these are forward commitments by the
      authority. Listed so the authority can adopt them on filing.

10.6 — Necessity-decay acknowledgment:
      [ ] Acknowledged
      ANNOTATION: Left unmarked — first-person acknowledgment (R62).

10.7 — Aggregate trigger threshold:
      Number of triggers: 8
      Within window of: 90 days
      (Non-consenting population ~29,000 → SCBP-09 §II band 1,000–100,000 →
      permissible 5–25 in 90 days. 8 is in-range, toward the lower end.)

10.8 — Aggregate threshold justification:
      The non-consenting population is the entire ~29,000-person resident/
      owner base plus non-resident owners and transacting buyers/sellers, in
      the 1,000–100,000 band. A threshold near the floor keeps aggregate
      review reachable for a population with no meaningful exit, per the
      SCBP-09 §II bias toward reachability, while staying above a level that
      ordinary complaint volume would trip. Contestability: low (well below
      the 25 ceiling).

10.9 — Response time window:
      Days from a witness report filing to required public response: 30
      (SCBP-09 §III default).

10.10 — Response window justification (required if longer than 30 days):
      Not applicable — 30 days is the default.
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

```
ANNOTATION: These are authority commitments. In this third-party record they
are not asserted on the Department's behalf; the notes record current public-
disclosure practice so the authority can convert them to commitments on filing.

11.1 — Citizen ledger publication:
       Frequency:
       [ ] Quarterly  [ ] Annually  [ ] Other:
       Content commitments — the ledger will include:
       [ ] Operating expenditures (high-level)
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings)
       [ ] Structural dependency status (changes since last ledger)
       [ ] Other (specify):
       Current practice (not a commitment): City budget and Council
       proceedings are public; the Department publishes process pages and
       periodic policy-change news. No framework-style citizen ledger exists.

11.2 — Threshold change log:
       Within ___ days of change — left blank. Current practice: code
       changes are enacted by published ordinance with effective dates.

11.3 — Interpretation change log:
       Not committed. No public scope-reinterpretation log specific to the
       Department is documented.

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION: Left unmarked (R37).

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: Registry-side; left unmarked in a third-party record.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

```
ANNOTATION: Third-party (PUBLIC SOURCES ONLY) record. All five assertions
below are first-person commitments only the authority filing about itself can
make. All boxes are left unchecked and the five YAML flags are set to false,
per the third-party convention. They are not asserted on the Department's
behalf.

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
Role / position within or relationship to the authority: Third party; no
   relationship to the Department. Record produced by an AI from public
   sources at the custodian's direction (produced_by: ai).
Date: 2026-06-10
Contact for follow-up (email or other): UNKNOWN — held by the registry.
ANNOTATION: Only "Registered by [third party]" appears in the public record;
the public record carries no claim of authority endorsement.
```

---

> **PUBLIC SOURCES ONLY** — Produced by an AI from public information; not confirmed by the Shaker Heights Department of Building & Housing. Thresholds, stop paths, and dependencies are third-party reconstructions, not the authority's declarations. Sources include the City of Shaker Heights website (Building & Housing, Point of Sale, Property Maintenance, Rental License pages and FAQs), the Codified Ordinances of Shaker Heights (Building Code Part 13; Housing Code Part 14, incl. §§1409.03–1409.10, 1409.99; Ch. 1413, 1415), Shaker Heights Municipal Court information (Ohio R.C. Ch. 1901), and U.S. Census / public demographic data. Verify any value against the cited primary source before relying on it.

*Mechanism Record produced under the Bounded Power Framework — Registration Form v1.0. Governed by SCBP-04 (Structural Constitution) and validated against SCBP-09 (Registry Acceptance Standards).*
