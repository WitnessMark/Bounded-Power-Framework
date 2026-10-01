---
mechanism_id: SCBP-REG-0028
mechanism_name: "Cuyahoga County Sheriff's Office"
authority_acronym: "CCSO"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - criminal_justice
  - government
authority_classification: direct
country: US
region: OH
subregion: Cuyahoga County
primary_postal_code: 44113
primary_address: "Cuyahoga County Justice Center, 1215 West 3rd Street, Cleveland, OH 44113"
primary_url: "https://cuyahogacounty.gov/sheriff"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: 2011-01-01
expiration_date: 2027-07-18
renewal_interval_years: 4
funding_types:
  - local_government_mandatory
funding_concentration_max_pct: 100
affected_party_categories:
  - general_public
  - residents_of_geographic_area
  - criminal_justice_involved
  - vulnerable_populations
  - children
  - non_consenting_third_parties
affected_population_estimate: 1240000
non_consenting_population_estimate: 40000
entity_size: large
geographic_specificity: single_county
geographic_reach: "Cuyahoga County, Ohio; the county jail also holds detainees from the City of Cleveland and other contracting jurisdictions"
aggregate_threshold_count: 8
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - bodily_harm
  - agency_impairment
  - generational_binding
  - communicative_suppression
  - informational_sovereignty
algorithmic_decision_systems_used: unknown_or_partial
dependency_count_type1: 2
dependency_count_type2: 6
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
> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by an AI from publicly available information and has **not** been confirmed by the authority it describes. Every harm threshold, stop path, dependency, and justification below is a third-party reconstruction, not a declaration or commitment by the Cuyahoga County Sheriff's Office. Where a value could not be determined from public sources it is marked `UNKNOWN`; where it is estimated it is marked `ASSUMPTION`; where a reviewer should be aware of a judgment call it is marked `ANNOTATION`.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

---

# Mechanism Record — Cuyahoga County Sheriff's Office (CCSO)

## SECTION 1 — What is this authority?

> ANNOTATION (scoping): The named target, "Cuyahoga County Sheriff," is a single bounded agency rather than a composite or whole-government entity, so this record was produced in one pass without a separate scoping question. The office nonetheless wields several distinguishable coercive instruments — custodial detention (the county jail), courtroom security, civil process service (including foreclosure and tax "sheriff's sales" and eviction set-outs), warrant execution, prisoner and inmate-medical transport, electronic home monitoring, and limited direct law-enforcement/patrol. This record is scoped to the **whole office as one mechanism**, with **custodial detention treated as the core direct coercive instrument** because it carries the office's documented harm profile. The legitimate alternative scoping is a per-instrument decomposition (one record each for corrections, civil process, court security, and patrol); if a custodian later elects that path, the corrections record should anchor the custodian-supplied number SCBP-REG-0028 and the sibling instruments should each carry the literal `NNNN` placeholder for assignment at filing.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      Cuyahoga County Sheriff's Office (CCSO).

1.2 — Functional description:
      What can this mechanism compel, restrict, allocate, require, or impose?
      Describe in plain language what it actually does.

      The authority takes adults into physical custody and confines them in
      the two Cuyahoga County jail facilities at the downtown Justice Center
      complex (commonly "Jail I," 1215 West 3rd Street, and "Jail II," 1300
      Ontario Street). It holds people pre-trial (until release, posting of
      bond, or court disposition), holds people serving short jail terms
      (Ohio misdemeanor jail terms run up to 180 days), and holds people on
      felony charges pending transfer to state custody. Per the sheriff's
      department, the county has assumed City of Cleveland jail operations,
      so the facilities also house Cleveland detainees (Ideastream / WKYC
      budget reporting, 2025–2026).

      Beyond custody, the authority: executes arrest warrants and takes
      named persons into custody; serves civil process (legal papers);
      conducts foreclosure and tax-lien "sheriff's sales" of real property
      and disburses proceeds; carries out evictions / writs of restitution
      ordered by the courts (removal of occupants and their possessions
      from a dwelling); seizes personal property under writs of execution;
      provides courtroom and Justice Center security; transports prisoners
      between facilities and courts and conducts inmate medical transports;
      operates electronic home monitoring (described as having shifted from
      passive to active monitoring); and provides limited direct law
      enforcement, while most policing in the county is performed by the
      municipal police departments of Cleveland and the suburbs.

1.3 — Authority classification:
     [x] Direct
     [ ] Indirect — describe the form of indirect influence:
     [ ] Both
     ANNOTATION: Classified Direct because the authority's defining acts —
     confinement, arrest, forced removal, forced sale — are binding
     physical directives experienced directly by the affected person.
     A large share of those acts, however, executes decisions made by
     others (a court's detention or bail order, an eviction judgment, a
     decree of foreclosure). That operationalization of external decisions
     is recorded under §6.8 (R72) rather than reclassifying the office as
     indirect.

1.4 — Domain (select primary; mark others if applicable):
     [ ] Government
     [ ] Economic
     [ ] Technology
     [ ] Infrastructure
     [ ] Data / Information
     [ ] Education
     [ ] Healthcare
     [ ] Cultural / Religious
     [ ] Voluntary association
     [x] Criminal Justice          (primary)
     [ ] Standards-setting (technical / scientific / classification)
     [x] Other (describe): Government — county constitutional/charter office
         performing mandatory statutory functions

1.5 — Statutory or constitutional basis:
      - Ohio Revised Code, sheriff powers and duties (ORC Chapter 311).
      - Ohio Revised Code, county jails and prisoners (ORC Chapter 341).
        ASSUMPTION: precise section cites not individually verified against
        current code; chapter-level basis is well established.
      - Ohio Revised Code, executions against property and judicial sales,
        i.e., sheriff's sales (ORC Chapter 2329). ASSUMPTION as above.
      - Ohio Revised Code, forcible entry and detainer / evictions
        (ORC Chapter 1923) — the court issues the writ; the sheriff (or
        bailiff) effects the set-out. ASSUMPTION as above.
      - Ohio sex-offender registration and notification, administered by
        county sheriffs (ORC Chapter 2950). ASSUMPTION as above.
      - Ohio Administrative Code minimum standards for jails, enforced by
        the Ohio Department of Rehabilitation and Correction (ODRC).
        ASSUMPTION: specific OAC citation not verified.
      - Charter of Cuyahoga County (effective January 1, 2011), under
        which the sheriff is appointed by the County Executive and
        confirmed by County Council. Cuyahoga is the only one of Ohio's
        88 counties whose sheriff is appointed rather than elected
        (WKYC, 2023). A charter amendment provides a four-year term
        staggered from the County Executive's term and removal only for
        cause by at least eight County Council votes after a public
        hearing (Cuyahoga County Council materials).
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): Cuyahoga County Charter (the Sheriff is appointed by the Executive, Council-confirmed since 2019); ORC sheriff duties (jail operations, courthouse security, prisoner transport, civil process, sheriff's sales); the two County Jail facilities at the Justice Center (Jail I 1215 W 3rd, Jail II 1300 Ontario); the assumption of City of Cleveland jail operations. Link: https://codes.ohio.gov/ohio-revised-code/section-341.01 — "The sheriff shall have charge of the county jail and all persons confined therein."
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description (custody/confinement, arrest-warrant execution, civil process, foreclosure/tax-lien sheriff's sales, eviction/writs of restitution, property seizure, court/Justice-Center security, prisoner transport, electronic home monitoring) and the "direct" classification verified against the charter, ORC, and public reporting; the facilities now also house Cleveland detainees (per the 2018 consolidation, see REG-0017). (Sources are the cited charter/ORC provisions, the documented jail-conditions record (Ohio AG, U.S. Marshals, wrongful-death settlements), and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could fold civil-process and law-enforcement functions into separate records; the record keeps the Sheriff's custody and enforcement functions together.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [x] General public (no opt-in required to be affected) — anyone within
         the county may be subject to warrant execution, arrest, or service
         of civil process.
     [x] Residents of defined geographic area (specify): Cuyahoga County,
         Ohio.
     [ ] Customers / voluntary service users
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [x] Patients / healthcare recipients — detainees receiving in-custody
         medical and mental-health care.
     [ ] Regulated industry participants
     [x] Criminal justice involved individuals — pre-trial detainees,
         sentenced misdemeanants, persons held pending transfer.
     [x] Children / minors — ANNOTATION: routine juvenile detention is
         operated by the County's Juvenile Court, not the Sheriff; this box
         is marked because the U.S. Marshals review (2018) reported juveniles
         held in proximity to adults at the time, and because juveniles bound
         over to adult court may be held in the Sheriff's facilities.
     [x] Vulnerable populations (specify): persons with serious mental
         illness and persons with substance use disorders, who are heavily
         represented among the documented in-custody deaths (see §4.1).
     [ ] Future generations (long-duration environmental or financial impact)
         — addressed instead under §4.4 (financing of the replacement
         facility).
     [x] Non-consenting third parties (describe): every person detained,
         arrested, evicted, or whose property is sold is acted upon without
         opting in; so are family members displaced by an eviction set-out.

2.2 — Approximate number of people directly affected:
      Latent affected population: approximately 1.24 million Cuyahoga County
      residents (2020 Census: 1,264,817), each of whom may be subjected to
      the authority's coercive reach without opting in.
      People actually acted upon per year (custody, arrest, civil
      enforcement): ASSUMPTION ~40,000 (jail bookings plus eviction
      set-outs, foreclosure/tax sales, and warrant arrests). The exact
      current annual figures are UNKNOWN from the sources reviewed.

2.3 — Of the affected population, what number/proportion are
      non-consenting:
      Effectively all individuals directly acted upon are non-consenting:
      no one consents to detention, arrest, forced removal from a home, or
      forced sale of property. ASSUMPTION ~40,000 per year are subjected to
      direct coercive action (the figure used to set the §10.7 band). The
      broader latent non-consenting population is the full county
      population (~1.24 million), since subjection does not require any
      opt-in. ANNOTATION: the §10.7 threshold band below is anchored to the
      ~40,000 directly-acted-upon figure (the most structurally exposed
      non-consenting population, with no exit); if a reviewer instead
      anchors to the latent ~1.24 million, the band shifts up one tier
      (see §10.7).

2.4 — Vulnerable population specifics:
      [x] Children (under age of majority) — see ANNOTATION at §2.1.
      [x] Patients during medical care — in-custody medical and
          mental-health care (see §6.1, Type 1: correctional health
          services).
      [x] Detained or confined persons — the core affected class.
      [ ] Persons in coercive economic relationships (e.g., employees
          where the authority is the employer)
      [x] Persons unable to advocate for themselves due to disability,
          incapacity, or circumstance — persons in mental-health crisis,
          intoxication or withdrawal, or otherwise incapacitated at intake.
      Protective measures (reconstructed): intake medical/mental-health
      screening, suicide watch, and segregation protocols. ANNOTATION: the
      U.S. Marshals Service facility review (November 2018) found these
      measures inadequate at the time — screening was reassigned from
      nurses to corrections officers, and several deaths involved
      unrecognized suicide risk or untreated medical/mental-health
      conditions (see §4.1). The current adequacy of these measures is
      UNKNOWN from public sources.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): 2020 U.S. Census (~1,240,000 county residents potentially subject to the Sheriff's process/security); the record's non-consenting estimate (~40,000) of persons taken into custody/detained. Link: https://www.census.gov/quickfacts/fact/table/cuyahogacountyohio/POP010220 — "Population, Census, April 1, 2020 1,264,817"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The broad affected set is the ~1.24M county population subject to the Sheriff's process and security functions; the ~40,000 non-consenting figure approximates the persons taken into custody/detained (the most acute coercion). Confined persons are wholly non-consenting. The figure anchors the §10.7 threshold range. (Sources are the cited charter/ORC provisions, the documented jail-conditions record (Ohio AG, U.S. Marshals, wrongful-death settlements), and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could use the annual jail-booking count to refine the ~40,000; the record uses it as the custodial-population anchor.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      [ ] Single municipality (specify):
      [ ] Multi-municipality (specify each):
      [x] Single county/parish: Cuyahoga County, Ohio.
      [ ] Multi-county (specify each):
      [ ] Single state/province:
      [ ] Multi-state/multi-province (specify):
      [ ] Single nation (specify):
      [ ] Multi-national (specify):
      [ ] Global, with acknowledgment of jurisdictional limits
      ANNOTATION: jurisdiction is the county, but the jail holds detainees
      originating from the City of Cleveland and other contracting
      jurisdictions, and (historically) federal detainees held for the
      U.S. Marshals Service (see §6.2).

3.2 — Coercive ceiling:
      The strongest actions and their limits:
      - Physical detention / deprivation of liberty of adults in county
        custody. Duration is bounded by court orders and statute: pre-trial
        detention runs until release, bond, or disposition; sentenced jail
        terms for Ohio misdemeanors run up to 180 days; felony holds run
        until transfer to state custody.
      - Use of physical force within the jail, including mechanical
        restraint and deployment of a special response team, up to the
        limits of constitutional use-of-force standards.
      - Arrest and seizure of the person under judicial warrant.
      - Forced removal of occupants from a dwelling (eviction set-out)
        under a court writ of restitution.
      - Seizure and forced public sale of real property (sheriff's sale)
        and seizure of personal property under writ of execution.
      The authority CANNOT adjudicate guilt, impose criminal sentences, or
      set bail (those are judicial acts); it executes the courts' orders.
      ANNOTATION: stated to the specificity required by SCBP-09 §VIII; all
      values are externally derived legal bounds, not a ceiling the office
      has itself declared.

3.3 — Resource ceiling:
      Maximum operating budget: The 2026 appropriation was the subject of
      negotiation between roughly $200 million (County Executive's offer)
      and $213–217 million (sheriff's department request); the office has
      for several years spent above the County Executive's recommended
      figure, with a gap reported near $57 million in 2023 (Ideastream,
      Dec. 2025; WKYC, Apr. 2026).
      Maximum staff (FTE): UNKNOWN in total. Public reporting references
      roughly 185 law-enforcement deputies (174 of 185 at the top pay step)
      plus a larger corrections-officer workforce; the county's 2024–2025
      budget added 40 corrections officers (Ideastream, 2023; WKYC, 2026).
      Maximum data systems and data volume: UNKNOWN — includes a jail
      management/records system, an electronic-monitoring system, warrant
      and civil-process records, and sex-offender registry records.

3.4 — Explicit exclusions — what this authority may NOT do:
      ANNOTATION: in a third-party record these are reconstructed
      structural/legal bounds, not commitments the office has made.
      [x] Geographic exclusions: may not exercise its coercive functions
          outside Cuyahoga County except as authorized for inter-county
          transport or by inter-governmental agreement.
      [x] Action exclusions (what enforcement actions are off-limits):
          may not adjudicate guilt, impose a criminal sentence, set or deny
          bail, or detain a person beyond the period authorized by a court
          or statute.
      [x] Data exclusions: bound by Ohio law on records retention and
          release (specific limits UNKNOWN).
      [x] Procedural exclusions: ANNOTATION — no public commitment was
          found barring revenue-tied detainee-housing arrangements; the
          historical "regionalization" arrangement to house other
          jurisdictions' detainees for payment is recorded as a capture
          risk under §6.4 rather than as an exclusion.
      [ ] Temporal exclusions:
      [x] Other exclusions: as an appointed office under the county charter,
          the sheriff serves a fixed term and is removable for cause
          (see §1.5, §10).

3.5 — Indirect influence boundaries:
      The office is classified Direct, so this section is largely not
      applicable. One output with indirect downstream influence: as an Ohio
      county sheriff, the office administers sex-offender registration and
      notification (ORC Ch. 2950), producing public registry records that
      shape third-party decisions (housing, employment, community
      notification). See §4.6.

3.6 — Anti-proxy declaration:
      Reconstructed: the authority may not use civil-process, "hold," or
      booking mechanisms to accomplish a detention a court has not
      authorized, nor use inter-governmental housing arrangements to expand
      the detained population beyond the facility's safe capacity. ANNOTATION:
      this is a reconstructed bound; the historical regionalization-for-
      revenue dynamic (§6.4) is the proxy risk this declaration would target.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): ORC sheriff/jail authority; misdemeanor jail terms up to 180 days (ORC 2929.24); the custody, civil-process, sheriff's-sale, eviction, and seizure powers; the two Justice Center jail facilities. Link: https://codes.ohio.gov/ohio-revised-code/section-2929.24 — "not more than one hundred eighty days"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Coercive ceiling = physical custody/confinement (pre-trial, short-term, felony-pending), execution of arrest warrants, court-ordered evictions and property seizures, and foreclosure/tax-lien sheriff's sales; it does not adjudicate or sentence (the courts do). The Sheriff holds among the most direct coercive ceilings in the registry (physical detention). (Sources are the cited charter/ORC provisions, the documented jail-conditions record (Ohio AG, U.S. Marshals, wrongful-death settlements), and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could separate the custodial ceiling from the civil-enforcement (eviction/sale) ceiling; the record records both as binding directives.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION: every threshold below is a third-party **candidate** reconstruction (`produced_by: ai`), not a threshold the authority has declared or committed to. They are framed as measurable conditions so a reviewer or the authority can adopt, revise, or contest them.

```
4.1 — Bodily harm threshold:
      Documented basis: At least eight people died in the Cuyahoga County
      jail in the second half of 2018 (Ohio Attorney General's office); by
      December 2020, reporting counted thirteen deaths in the county jails
      since June 2018 (cleveland.com via Corrections1). Deaths included
      suicides and accidental overdoses. A U.S. Marshals Service facility
      review (November 2018), requested by the then-County Executive,
      found conditions it described as "inhumane" and
      unconstitutional, including severe overcrowding, withholding of food
      as punishment, excessive force, and prolonged lockdowns; the U.S.
      Marshal stated the system appeared "broken." The county has paid
      multiple wrongful-death settlements (e.g., $950,000 to the estate of
      a detainee who died after a 2018 suicide attempt; ~$1.35 million
      across the first four settlements by December 2020, with many suits
      then pending) (Ideastream; News 5; WKYC; Corrections1).
      Candidate threshold (measurable): in-custody death rate exceeding the
      national peer benchmark for jails of comparable average daily
      population (per 100,000 ADP, rolling 12 months); OR any in-custody
      death where a medical examiner or external review attributes a
      contributing cause to denied/delayed medical or mental-health care;
      OR use-of-force incidents resulting in injury exceeding a declared
      rate per 1,000 detainees per quarter. ANNOTATION: peer-benchmark
      values left to be set against current Bureau of Justice Statistics
      mortality data; not computed here.
      [ ] Not applicable — justification:

4.2 — Agency impairment threshold:
      Documented basis: the Marshals review described "red zone" lockdowns
      confining people for 23–27 hours at a time, in one unit for twelve
      consecutive days, restricting access to phones, hygiene, and contact
      (CNN; WOSU; Cleveland Scene). Such lockdowns impair access to
      counsel, courts, and grievance processes.
      Candidate threshold (measurable): any housing unit held in lockdown
      restricting telephone, legal-call, or grievance access for more than
      a declared number of hours in a rolling period; OR a grievance
      backlog or response time exceeding a declared limit.
      [ ] Not applicable — justification:

4.3 — Ecological damage threshold:
      Reversible sub-threshold cost (measurable condition that
      triggers stop review):
      [x] Not applicable — justification: the authority's functions
          (detention, process service, transport) are not materially
          ecological. The replacement-facility construction is a separate
          land-use undertaking governed by ordinary environmental review;
          its principal long-horizon impact is financial and is recorded
          under §4.4.

      Irreversible ecological floor (R82):
      [x] None — basis: no function of the authority authorizes, causes, or
          accumulates toward an irreversible ecological threshold (species
          extinction, climate tipping point, aquifer/soil loss, persistent
          toxin accumulation). Basis is the functional description in §1.2.
      [ ] One or more identified — list each, with the stop or
          reversibility path that prevents crossing before execution.

4.4 — Generational binding threshold:
      Documented basis: to finance the replacement "Central Services
      Campus" jail in Garfield Heights (budgeted ~$894 million, total
      project ~$930 million including site and sheriff's headquarters), the
      county extended a 0.25% sales tax for roughly 40 years (2023, 6–5
      Council vote) and approved borrowing close to $900 million
      (Ideastream; WKYC; Cleveland Scene; 2025–2026). This binds future
      county taxpayers to multi-decade debt service.
      Candidate threshold (measurable): debt service on the facility
      exceeding a declared percentage of the county's annual operating
      budget; OR any extension of the financing horizon beyond the term
      approved at authorization without a new public vote.
      [ ] Not applicable — justification:

4.5 — Communicative suppression threshold:
      Documented basis: the Marshals review reported that of the detainees
      interviewed, all feared retaliation for speaking, including fear for
      their lives (ACLU of Ohio summary of the review). Separately, the
      county settled a lawsuit by a MetroHealth nursing
      supervisor at the jail who said he was removed after testifying to
      County Council about understaffing (Wikipedia summary of Plain Dealer
      reporting; Ideastream). ANNOTATION: a settlement is not an admission
      of liability; it is recorded here as the existence of a settlement,
      not as an adjudicated finding of retaliation.
      Candidate threshold (measurable): any substantiated instance of
      adverse action against a detainee or staff member for reporting
      conditions, filing a grievance, or cooperating with an external
      review; OR a complaint-of-retaliation rate exceeding a declared limit.
      [ ] Not applicable — justification:

4.6 — Informational sovereignty threshold:
      Documented basis: the office generates and retains arrest/booking
      records and administers the county sex-offender registry (ORC Ch.
      2950), an indefinite public indexing of individuals.
      Candidate threshold (measurable): retention or public republication
      of arrest/booking records beyond a declared period absent
      conviction; OR registry-record errors corrected outside a declared
      window.
      [ ] Not applicable — justification:

4.7 — Additional harm thresholds (any harm category not covered above):
      Category name: None declared beyond the above. ANNOTATION: custodial
      neglect and use-of-force harms are captured under §4.1; whistleblower
      and detainee retaliation under §4.5.
      Threshold: —

4.8 — Threshold change-log commitment:
      [ ] Yes — committed
      [ ] Cannot commit — explain:
      ANNOTATION: left unchecked. §4.8 is a first-person commitment that
      only the authority filing about itself can make. As a third-party
      record, no commitment is asserted on the authority's behalf. No
      public framework-style threshold change log was found.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — Judicial order (civil-rights litigation / federal court); State of Ohio jail-standards enforcement (ODRC); County Council (removal for cause and appropriation); none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Judicial order (civil-rights litigation / federal court); State of Ohio jail-standards enforcement (ODRC); County Council (removal for cause and appropriation); none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Judicial order (civil-rights litigation / federal court); State of Ohio jail-standards enforcement (ODRC); County Council (removal for cause and appropriation); none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Judicial order (civil-rights litigation / federal court); State of Ohio jail-standards enforcement (ODRC); County Council (removal for cause and appropriation); none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] Could affect — pathway: communicative-suppression pathway declared in §4.5; safeguard: independent stop paths declared in §5 — Judicial order (civil-rights litigation / federal court); State of Ohio jail-standards enforcement (ODRC); County Council (removal for cause and appropriation); none may rely on an emergency/necessity exception (R83).
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4; safeguard: independent stop paths declared in §5 — Judicial order (civil-rights litigation / federal court); State of Ohio jail-standards enforcement (ODRC); County Council (removal for cause and appropriation); none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: generational-binding pathway (§4.4); safeguard: independent stop paths declared in §5 — Judicial order (civil-rights litigation / federal court); State of Ohio jail-standards enforcement (ODRC); County Council (removal for cause and appropriation); none may rely on an emergency/necessity exception (R83).

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption Rule), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): The documented jail-conditions record - the Ohio Attorney General's 2018 investigation; thirteen deaths in the county jails since June 2018 (per Dec 2020 reporting; suicides and accidental overdoses); the U.S. Marshals Service review finding "inhumane" conditions; multiple wrongful-death settlements (e.g., $950,000 to one estate); "red zone" lockdowns impairing access to counsel/courts/grievance. Link: https://www.themarshallproject.org/2026/02/02/cuyahoga-county-jail-deaths-conditions — "Medical neglect, poor monitoring and botched intake screenings have contributed to at least half the jail's 20 deaths since 2020."
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates anchored to documented findings - bodily (in-custody death rate vs a national peer benchmark; the documented 2018+ deaths and the U.S. Marshals "inhumane" finding) and agency impairment (lockdowns impairing access to counsel/courts/grievance). These are documented public matters, not hypotheticals. (Sources are the cited charter/ORC provisions, the documented jail-conditions record (Ohio AG, U.S. Marshals, wrongful-death settlements), and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the documented conditions largely predate current management and the planned new jail; the record records the historical findings as the calibration basis.
```

---

## SECTION 5 — What stops it?

```
STOP PATH 1 — Judicial order (civil-rights litigation / federal court)
  Who can activate it: any person with standing (a detainee, an estate, a
    class) by suit; the U.S. Department of Justice by a CRIPA action.
  Trigger condition: both — judgment or injunction on a showing of
    unconstitutional conditions or use of force (e.g., the §1983
    wrongful-death and conditions suits arising from the 2018–2019 deaths).
  What "stopped" means: a court may order specific practices halted,
    population caps, or supervised remediation (potentially a consent
    decree); it does not by itself dissolve the office.
  Independence justification: the judiciary is a separate branch; federal
    courts are outside county government entirely.
  Post-stop review process and timeline: governed by the court's orders and
    any monitorship; timeline case-specific.

STOP PATH 2 — State of Ohio jail-standards enforcement (ODRC)
  Who can activate it: the Ohio Department of Rehabilitation and
    Correction, through inspection against state minimum jail standards.
  Trigger condition: threshold-based — a finding of non-compliance on
    inspection.
  What "stopped" means: a facility may be found non-compliant, placed under
    a corrective plan, or (in the limit) decertified, constraining what it
    may hold.
  Independence justification: ODRC is a state agency, structurally outside
    Cuyahoga County government and the sheriff's chain of command.
  Post-stop review process and timeline: state inspection and corrective-
    action cycle; timeline UNKNOWN in specifics.

STOP PATH 3 — County Council (removal for cause and appropriation)
  Who can activate it: the eleven-member Cuyahoga County Council.
  Trigger condition: judgment-based — removal of the sheriff for cause by
    at least eight votes after a public hearing (per the charter
    amendment), and/or control of the office's appropriation.
  What "stopped" means: removal changes leadership; appropriation control
    can constrain operations. Neither halts the mandatory statutory
    functions, which must continue under some officeholder.
  Independence justification: Council is outside the sheriff's reporting
    line; the supermajority-plus-public-hearing requirement is a structural
    check. ANNOTATION: Council is nonetheless part of county government, so
    this path is less independent than Paths 1 and 2.

5.4 — Penalty for activating stop:
      [ ] Confirmed — no penalty applies
      [x] Exception claimed — describe specifically: the record reflects
          penalty attaching to good-faith activation in two documented
          ways — the Marshals review reported detainees feared retaliation
          for speaking, and the county settled a suit by a jail nursing
          supervisor who said he was removed after testifying
          about understaffing. ANNOTATION: reconstructed from public
          sources; the settlement is not an admission of liability. Under
          R15/R33 this is a structural finding bearing on stop-path
          usability.

5.5 — Stop-path independence verification:
      [x] Yes — explain how: Paths 1 (courts) and 2 (state/ODRC) can be
          activated and enforced without the sheriff's cooperation. Path 3
          (Council) can act without the sheriff but sits inside county
          government.
      [ ] No — this is a structural finding; explain remediation plan:
      ANNOTATION (structural finding): because the sheriff is appointed
      rather than elected — the only such county in Ohio — the electoral
      stop path available against sheriffs in Ohio's other 87 counties does
      not exist here. Direct democratic removal of this officeholder is not
      available to the affected population; the most independent stop paths
      are the judiciary and the state.

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged
      ANNOTATION: left unchecked — a first-person acknowledgment only the
      authority can make.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): The courts (wrongful-death and conditions litigation; habeas); the Ohio Department of Rehabilitation and Correction (state jail inspection/standards); the U.S. Marshals Service (federal-detainee standards); the Ohio Attorney General; County Council (oversight/budget) and the County Executive (appoints/can remove the Sheriff). Link: https://codes.ohio.gov/ohio-administrative-code/rule-5120:1-8-01 — "will adhere to following standards regarding the reception and release of inmates"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the courts (which produced the wrongful-death settlements), state jail inspection (ODRC), the U.S. Marshals' federal-detainee standards, the AG, and the Council/Executive governance chain; the courts and state/federal inspectors are independent of the Sheriff. (Sources are the cited charter/ORC provisions, the documented jail-conditions record (Ohio AG, U.S. Marshals, wrongful-death settlements), and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the appointment chain (the Executive appoints the Sheriff) is an internal check whose independence is limited and currently contested (the Executive-Sheriff overtime feud).
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under
      this authority):
      1. Correctional health services — in-custody medical and
         mental-health care has been provided in the jail by MetroHealth,
         the county's public hospital system (confirmed by the Brack
         matter, which involved MetroHealth nursing staff in the jail).
         Their clinical decisions are operationalized as the authority's
         duty of care to detainees (R64/R72).
         [x] Other — describe: inter-governmental/contract arrangement;
             precise terms UNKNOWN.
      2. Electronic home-monitoring vendor — provides the active-monitoring
         technology the office operates.
         [ ] Flat fee per action  [ ] Hourly / project-based  [ ] Retainer
         [ ] Revenue share  [ ] Outcome-tied  [ ] Uncompensated / volunteer
         [x] Other — describe: vendor identity and compensation UNKNOWN.
      ANNOTATION: food service, commissary, and telephone vendors, and the
      construction manager for the replacement facility (Gilbane), are
      likely additional Type 1/related dependencies but their current terms
      were not verified; they are not counted in dependency_count_type1.

6.2 — Type 2 dependencies (independent authorities with a
      structural relationship to this one):
      1. The county courts (Common Pleas; municipal and housing courts) —
         UPSTREAM: detention, bail, eviction, and foreclosure/sale orders
         originate there and the office executes them.
      2. Cuyahoga County Prosecutor — structural relationship in charging
         and (per April 2026 reporting) in disputes over the replacement-
         facility approval process.
      3. County Executive and County Council — UPSTREAM: appointment,
         confirmation, removal-for-cause, and appropriation.
      4. Ohio Department of Rehabilitation and Correction (ODRC) —
         UPSTREAM: jail standards and inspection.
      5. U.S. Marshals Service — housed federal detainees in the jail and
         (per reporting following the 2018 review) moved to withdraw them;
         also conducted the 2018 facility review.
      6. Contracting municipalities, including the City of Cleveland, whose
         detainees the county jail holds.

6.3 — Type 3 dependencies (infrastructure whose failure would
      compromise stop paths or auditability):
      1. Jail management / records data systems — if records cannot be
         produced, litigation-based stop paths (Path 1) and external audit
         are compromised.
      2. The physical jail facilities — the aging downtown towers; failure
         of habitability could force releases or transfers and constrains
         the ability to hold the population the office is ordered to hold.
      3. Incident-logging and surveillance systems — the Marshals review
         found deaths were not adequately investigated or documented; if
         incidents are not reliably logged, oversight and litigation-based
         stop paths cannot reconstruct what occurred.

6.4 — Capture risk identification:
      [ ] No
      [x] Yes — identify and describe the structural risk:
          (a) Single-funder dependency: the office is funded by the
              Cuyahoga County general fund, a single source effectively at
              or near 100% of operating support — ordinary for a government
              agency but recorded for completeness.
          (b) Revenue-linked population pressure: the "regionalization"
              plan to house other jurisdictions' detainees for payment was,
              per the Ohio Attorney General's case and the Marshals review,
              a driver of the overcrowding that preceded the 2018–2019
              deaths. A structural alignment between detained-population
              volume and revenue is a capture risk under R03/R66.
          (c) Long-horizon financial entrenchment: the ~40-year sales-tax
              extension and ~$900 million bond for the replacement facility
              create a multi-decade fiscal commitment (R61; see §4.4, §9.3).

6.5 — Reversibility-affecting dependencies:
      The replacement-facility debt and the inter-governmental detainee-
      housing arrangements; the mandatory statutory functions (custody,
      court security, civil process) cannot be discontinued, only
      reassigned (see §9).

6.6 — Coordination disclosures:
      The replacement-facility plans were approved (April 27, 2026) by a
      four-member statutory committee composed of court-system and
      sheriff's-department representatives. The county's jail operations
      function as a shared system with the City of Cleveland and other
      jurisdictions whose detainees it holds (R55, R59).

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: left unchecked — an authority-only assertion. As a
      third-party record this dependency map is necessarily incomplete; it
      reflects what public sources disclose, not what the authority knows.

6.8 — External authority operationalization (R72):
      - The courts: decide who is detained (bail/no-bail), who is evicted,
        and whose property is sold. The affected person experiences the
        sheriff's force; the underlying decision is the court's. The
        affected party often cannot distinguish the two. Treated as part of
        the authority surface for compliance purposes under R72.
      - Correctional health providers (MetroHealth): clinical
        decisions about screening, medication, and treatment are
        operationalized within the jail as the authority's duty of care.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): The County Executive (appointment) and Council (budget/confirmation); MetroHealth (jail medical/mental-health care); the courts (which commit detainees); the intergovernmental contract housing City of Cleveland detainees; the planned new jail. Link: https://cuyahogacms.blob.core.windows.net/home/docs/default-source/council/legislation/county-charter/countycharter.pdf?sfvrsn=b7e21cbd_3 — "To appoint, suspend, discipline and remove all County personnel"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: county appropriation and the appointment/confirmation chain, MetroHealth for detainee healthcare (a documented care dependency given the in-custody deaths), the courts that commit detainees, and the contractual housing of Cleveland detainees (R60, linking to REG-0017). (Sources are the cited charter/ORC provisions, the documented jail-conditions record (Ohio AG, U.S. Marshals, wrongful-death settlements), and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat MetroHealth's role as a contracted dependency whose performance bears directly on the §4 bodily-harm pathway.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      Metrics that materially influence outcomes (with reconstructed
      publication status; "Methodology" = how computed/applied):
      - Jail average daily population vs. rated capacity. Aggregate: partial
        (Y at budget/committee level); Individual: N; Methodology: partial.
      - In-custody deaths and serious incidents. Aggregate: partial;
        Individual: N; Methodology: N. ANNOTATION: the Marshals review found
        deaths were not adequately investigated or documented — an R79/R67
        gap.
      - Use-of-force incidents. Aggregate: UNKNOWN; Individual: N;
        Methodology: UNKNOWN.
      - Bookings, warrant executions, eviction set-outs, sheriff's sales.
        Aggregate: partial; Individual: N; Methodology: partial.
      - Staffing levels and overtime hours/cost. Aggregate: Y (disclosed at
        County Council budget hearings); Individual: N; Methodology: partial.

7.2 — Indirect signals:
      Overtime-driven staffing gaps shape coverage and conditions (overtime
      hours roughly doubled, ~43,000 in 2017 to ~90,000 in 2025; cost from
      ~$2.15 million to >$6.7 million — WKYC, Apr. 2026). Historical bed-
      utilization/regionalization pressure shaped population levels (§6.4).

7.3 — Algorithmic decision systems:
      [x] Yes — name the system, describe what decisions it influences,
          identify the vendor/source, and describe auditability provisions:
          electronic home monitoring (active monitoring) automates location
          and compliance tracking; vendor and auditability UNKNOWN.
      [ ] No
      ANNOTATION: pretrial risk-assessment tools, where used, are typically
      the courts' instruments rather than the sheriff's; this is why the
      YAML flag is set to unknown_or_partial.

7.4 — Outcome-versus-declaration check:
      [ ] Committed — describe process:
      [ ] Cannot commit — explain:
      ANNOTATION: left unchecked — an authority-only commitment. The
      documented failure to investigate/document deaths is a standing
      R79/R80 outcome-versus-declaration gap.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): Jail population/booking data; in-custody incident and death records (reported to ODRC, the AG, and via litigation); ODRC inspection reports; the U.S. Marshals review; overtime/staffing data (the subject of the 2026 Executive-Sheriff dispute). Link: https://codes.ohio.gov/ohio-administrative-code/rule-5120:1-8-01 — "will adhere to following standards regarding the reception and release of inmates"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are jail population/booking data, in-custody incident/death records, state inspection findings, and staffing/overtime data; some surfaced only through litigation, the AG, and the U.S. Marshals review rather than routine publication (an auditability gap). (Sources are the cited charter/ORC provisions, the documented jail-conditions record (Ohio AG, U.S. Marshals, wrongful-death settlements), and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note that key conditions data emerged via external investigation rather than self-reporting, a transparency limitation.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      External: ODRC annual jail inspections; the Cuyahoga County Agency of
      Inspector General; the County Council Public Safety & Justice Affairs
      Committee (which has held budget/overtime oversight hearings). No
      automatic, public, threshold-triggered drift monitor was identified.

8.2 — Capture risk monitoring:
      County Council budget hearings; the Ohio State Auditor, which (at the
      County Prosecutor's request, 2026) is examining whether replacement-
      facility spending before the required committee approval violated
      state law.

8.3 — Audit interfaces:
      Published proactively: budget materials and some operating statistics
      via Council hearings; ODRC inspection reports.
      Available on request: records under the Ohio Public Records Act.
      Restricted: security, medical, and ongoing-investigation records;
      specific restrictions UNKNOWN.

8.4 — Adversarial exposure (R81):
      Partial. External parties have evaluated the authority through the
      U.S. Marshals review, litigation discovery, the State Auditor, and
      journalism. Gaps remain: the Marshals review itself found internal
      records insufficient to reconstruct the circumstances of several
      deaths, which limits independent verification.

8.5 — Known structural failure modes:
      Documented or reported: overcrowding; chronic understaffing and
      overtime dependence; inadequate intake medical/mental-health
      screening; suicide and overdose risk in custody; use of force;
      prolonged lockdowns; retaliation fears; and accidental releases
      (referenced in local reporting). ANNOTATION: drawn from the 2018
      review and subsequent reporting; current status of each is UNKNOWN.

8.6 — Trade-secret / confidentiality declarations:
      Largely not applicable for a government agency. Possible vendor IP in
      monitoring and electronic medical-records systems. R67 floor: scope,
      effect, harm thresholds, dependencies, reversibility, expiration, and
      stop capability must remain externally evaluable; this record was
      assembled entirely from public sources, indicating the floor is at
      least partially met, with the documentation gaps noted in §8.4.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): The Ohio Department of Rehabilitation and Correction (jail inspections); the U.S. Marshals Service; the courts; the County Inspector General; County Council oversight; the Ohio Public Records Act. Link: https://cuyahogacms.blob.core.windows.net/home/docs/default-source/council/legislation/county-charter/countycharter.pdf?sfvrsn=b7e21cbd_3 — "The Inspector General shall serve as the County's chief ethics officer"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from state jail inspection, federal-detainee review, the courts, the County Inspector General, Council, and public-records access, all external to the Sheriff; the 2018+ findings show oversight surfacing serious problems, though after harm occurred. (Sources are the cited charter/ORC provisions, the documented jail-conditions record (Ohio AG, U.S. Marshals, wrongful-death settlements), and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note oversight intensified only after the deaths and the U.S. Marshals report; the record distinguishes reactive from preventive oversight.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      ≈ 18–36 months for a structural restructuring — for example, a county
      charter amendment reverting the sheriff to an elected office, or
      reassigning corrections to a separate county corrections department —
      measured from a ballot/Council decision through transition.
      ANNOTATION: the office's core statutory functions (custody, court
      security, civil process) cannot be eliminated, only reassigned; this
      is recorded as an entrenchment finding under §9.3 (R61), not as an
      "Indefinite" dismantling time.

9.2 — Dismantling process:
      Week 1 / Months 1–3: enacting decision (charter amendment at the
      ballot, or Council restructuring resolution); designation of a
      successor custodian for each mandatory function. Months 3–6: transfer
      of custody operations, court security, and civil-process functions;
      transfer of records and active matters; reassignment or separation of
      staff. Months 6–36: completion of facility transition (notably the
      planned move from the downtown towers to the Garfield Heights
      facility, ~2028–2029), debt and contract novation, archival of data.

9.3 — Entrenchment factors:
      - The ~$900 million replacement facility and the ~40-year sales-tax/
        bond commitment (R61; §4.4, §6.4).
      - Mandatory statutory functions that must continue under some entity.
      - Sunk physical infrastructure and long-term vendor/inter-governmental
        contracts (federal/municipal detainee housing).
      - Downstream records (booking, registry) propagated to other systems
        (§9.5).

9.4 — Data disposition:
      Personal data (booking, medical, monitoring): subject to Ohio
      retention law and, for medical, applicable health-privacy rules;
      specifics UNKNOWN. Institutional records: county retention schedules.
      Derived outputs (registry entries, records shared to state/federal
      systems): persist in those systems (§9.5). Audit logs: UNKNOWN.

9.5 — Downstream effect reversibility:
      Arrest/booking records propagate to state (BCI) and federal (FBI/NCIC)
      systems and to the sex-offender registry; these are not automatically
      reversed by any wind-down of the office. Confirmed sheriff's sales
      transfer real-property title and are effectively irreversible once
      confirmed. No mechanism was identified that reverses or invalidates
      these propagated effects on termination (R63, R65).

9.6 — Replacement feasibility:
      The functions can be reassigned to a successor county entity without
      destabilizing services beyond their scope; the structural barriers are
      the financing commitment and the continuity-of-custody requirement
      (R51, R61).

9.7 — Reversibility verification:
      Not rehearsed as a dismantling. ANNOTATION: the impending transition
      from the downtown towers to the Garfield Heights facility (~2028–2029)
      is a de facto partial test of operational transfer; treated as
      planned/in-progress, not as a verified dismantling (R43).
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): The Charter/ORC (the office persists by statute/charter; the Sheriff is appointed/removable); the planned new jail (a facility-level change); the calls to restore an elected sheriff (a governance-change debate). Link: https://www.cleveland19.com/2025/09/17/latest-pictures-new-cuyahoga-county-corrections-center/ — "The new jail, which will replace the current Cuyahoga County Justice Center downtown, will be built in Garfield Heights."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The office does not "end" in the ordinary sense; it persists by charter/ORC, with the Sheriff appointed and removable by the Executive (Council-confirmed); the operative near-term changes are the planned new jail facility and the active debate over returning to an elected sheriff. (Sources are the cited charter/ORC provisions, the documented jail-conditions record (Ohio AG, U.S. Marshals, wrongful-death settlements), and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat the new-jail transition and a possible return to an elected sheriff as the realistic structural changes rather than any dissolution of the office.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       Cuyahoga County, under its Charter: the County Executive appoints the
       sheriff and County Council confirms. Underlying functional authority
       derives from the Ohio Revised Code (see §1.5).

10.2 — Date of current authorization:
       The current sheriff, the Sheriff, was confirmed by County Council
       and sworn in on July 18, 2023. The appointed-sheriff structure dates
       to the county charter effective January 1, 2011 (YAML
       authorization_date).

10.3 — Authorization expiration date:
       ASSUMPTION 2027-07-18 — approximately four years from the current
       appointment, per the charter's four-year staggered term. ANNOTATION:
       the exact term-end date and the precise stagger relative to the
       County Executive's term were not verified; the office itself is a
       standing body with no expiration.

10.4 — Renewal interval:
       4 years. ANNOTATION: chosen per SCBP-09 §V as the most specific
       recurring re-decision that applies to a standing authority — here the
       sheriff's four-year appointment/confirmation term — rather than a
       budget or electoral cycle. Within the 1–10 year bound.

10.5 — Renewal evidence declaration:
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: left unchecked — authority-only commitments.

10.6 — Necessity-decay acknowledgment:
       [ ] Acknowledged
       ANNOTATION: left unchecked — an authority-only acknowledgment.

10.7 — Aggregate trigger threshold:
       Number of triggers: 8
       Within window of: 90 days
       ANNOTATION: the declared non-consenting population in §2.3
       (~40,000 acted upon per year) falls in the SCBP-09 §II band of
       1,000–100,000 (minimum 5, maximum 25 in 90 days). 8 in 90 days sits
       toward the accessible end of that band. If a reviewer anchors to the
       latent non-consenting population (~1.24 million), the band becomes
       1,000,000–100,000,000 (25–250 in 90 days) and this value would need
       to rise to at least 25.

10.8 — Aggregate threshold justification:
       The threshold is set toward the low (more accessible) end of the
       applicable band because the non-consenting population is highly
       structurally exposed (in custody, with no exit) and because the
       documented harm history indicates aggregate review should be readily
       reachable.
       Contestability: low (the value is well below the band ceiling).

10.9 — Response time window:
       Days from a witness report filing to required public response: 30
       (the SCBP-09 §III default; within the 7–90 day bound).

10.10 — Response window justification (required if longer than 30 days):
        Not applicable — 30 days is the default.
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

> ANNOTATION: §11 records first-person publication commitments. In this third-party record no commitment is asserted on the authority's behalf; the boxes are left unchecked and current observed practice is noted instead.

```
11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly  [ ] Annually  [ ] Other:
       Content commitments — the ledger will include:
       [ ] Operating expenditures (high-level)
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings)
       [ ] Structural dependency status (changes since last ledger)
       [ ] Other (specify):
       Observed practice: budget and overtime data are disclosed at County
       Council hearings; deaths and use-of-force are not published as a
       systematic public ledger.

11.2 — Threshold change log:
       Within ___ days of change — not declared (authority-only).

11.3 — Interpretation change log:
       Not declared (authority-only).

11.4 — Renewal process visibility:
       [ ] Committed — not declared (authority-only).

11.5 — Stop event log:
       [ ] Acknowledged — not declared (authority-only).
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

> Filer note: these are first-person assertions by the authority filing about itself. This is a third-party (`PUBLIC SOURCES ONLY`) record, so all five boxes are left unchecked and the corresponding YAML flags are `false`. A third party cannot make these commitments on the authority's behalf.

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
Submitted by (full name): Registry custodian (third-party filing).
Role / position within or relationship to the authority: Third party
  (no relationship to the authority); record produced from public sources.
Date: 2026-06-10
Contact for follow-up (email or other): UNKNOWN / to be supplied by the
  custodian at filing.
```

ANNOTATION: `produced_by: ai` — the content of this record was generated by an AI (Claude) from public sources at the direction of the registry custodian. Only "Registered by [submitter]" appears in the public record; the remaining submitter details are registry metadata.

---

### Public sources consulted (for reviewer verification)

- U.S. Marshals Service facility review of the Cuyahoga County Jail (Nov. 2018), as reported by Cleveland Scene, CNN, News 5 Cleveland, ACLU of Ohio.
- In-custody death counts and wrongful-death settlements: Ideastream, WKYC, News 5 Cleveland, WOSU, Corrections1/cleveland.com (2018–2021).
- Former jail director prosecution: conviction (Sept.–Oct. 2021) and the 8th District Court of Appeals reversal and remand for a new trial (Nov. 2022): WKYC, Ideastream, FOX 8, WOIO, Corrections1. **Final disposition of the remanded matter: UNKNOWN from the sources reviewed** (a separate 2024 appellate decision styled *State v. Mills* concerns an unrelated drug-possession matter and was not relied upon here).
- Governance structure (appointed sheriff; charter; current Sheriff; current County Executive): WKYC, Wikipedia, Cuyahoga County Council materials.
- Budget, staffing, and overtime: Ideastream (Dec. 2025), WKYC (Apr. 2026), Ideastream (2023).
- Replacement facility (Garfield Heights "Central Services Campus," ~$894M–$930M, sales-tax/bond financing, April 2026 committee approval, State Auditor inquiry): Ideastream, WKYC, Cleveland Scene, Cleveland19/WOIO, News 5 Cleveland (2023–2026).

---

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by an AI from publicly available information and has **not** been confirmed by the Cuyahoga County Sheriff's Office. It is a structural diagnostic, not an official filing by the authority. If the authority files corrections, this record is updated in place: `filed_by` flips to `authority`, `status` to `ACTIVE`, the banner is removed, and the transition is logged in the Renewal Log.

*Registered under the Bounded Power Framework — Mechanism Record SCBP-REG-0028-CCSO-OH — v1, 2026-06-10.*
