---
mechanism_id: SCBP-REG-0058
mechanism_name: "Golden Gate Bridge, Highway and Transportation District"
authority_acronym: "GGBHTD"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - government
authority_classification: direct
country: US
region: CA
subregion: "City and County of San Francisco; Marin, Sonoma, and Del Norte Counties; and large portions of Napa and Mendocino Counties"
primary_postal_code: 94129
primary_address: "Administration Building, Golden Gate Bridge Toll Plaza; Box 29000, Presidio Station, San Francisco, CA 94129-9000"
primary_url: "https://www.goldengate.org"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: 1928-12-04
expiration_date: UNKNOWN
renewal_interval_years: 5
funding_types:
  - self_funded_fee_for_service
funding_concentration_max_pct: 60
affected_party_categories:
  - general_public
  - residents_of_geographic_area
  - customers
  - non_consenting_third_parties
affected_population_estimate: 3000000
non_consenting_population_estimate: 3000000
entity_size: large
geographic_specificity: multi_county
geographic_reach: "The Golden Gate Bridge, carrying U.S. Route 101 across the Golden Gate strait between the City and County of San Francisco and Marin County; the District's territory comprises six counties: San Francisco, Marin, Sonoma, Del Norte, and large portions of Napa and Mendocino, California."
aggregate_threshold_count: 30
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - bodily_harm
  - agency_impairment
  - ecological_damage
  - generational_binding
  - informational_sovereignty
  - chronic_asymmetry
algorithmic_decision_systems_used: unknown_or_partial
dependency_count_type1: 2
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
> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party (`produced_by: ai`) from publicly available information. It has **not** been confirmed by the authority it describes. Every §4 harm threshold, stop path, exclusion, and commitment below is a third-party reconstruction from statute, board records, budget documents, and public reporting, not a declaration made by the Golden Gate Bridge, Highway and Transportation District. Reconstructed thresholds are marked as candidates. Adopted, publicly recorded facts (the District's enabling Act, the Board-adopted toll schedule, the completed suicide-deterrent system) are stated as fact with their sources named. If the authority files corrections, this record is updated in place: the banner is removed, `filed_by` flips to `authority`, and `status` flips to `ACTIVE`.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

---

# Mechanism Record — Golden Gate Bridge, Highway and Transportation District

*Bounded Power Framework — Structural Disclosure Form (v1.0 structure)*

---

## SECTION 1 — What is this authority?

> ANNOTATION (scoping): GGBHTD is a single California special-purpose district with one Board of Directors and one coherent coercive surface — the setting, collection, and enforcement of tolls for southbound passage across the Golden Gate Bridge. It runs as a single bounded mechanism; no composite decomposition applies. The District also operates two **voluntary fee-for-service** transit systems — Golden Gate Transit (regional bus) and Golden Gate Ferry — that this record treats as services rather than coercive instruments: a rider chooses the service and can decline it, so the framework's coercive analysis (§3.2, §4, §5) is scoped to the toll mechanism, with transit recorded where it bears on funding (§6.4) and reversibility (§9). One physically adjacent function is scoped **out**: enforcement of traffic and criminal law on the bridge deck is performed by the **California Highway Patrol**, not the District (recorded as a Type 2 dependency in §6.2). The District does not arrest, detain, or cite for moving violations.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      Golden Gate Bridge, Highway and Transportation District ("the District,"
      "the Bridge District," "GGBHTD"; incorporated in 1928 as the "Golden Gate
      Bridge and Highway District" and renamed in 1969 when regional transit
      responsibility was added).

1.2 — Functional description:
      The District owns, operates, maintains, and finances the Golden Gate Bridge,
      a state-highway crossing (U.S. Route 101) over the Golden Gate strait, and
      sets and collects the tolls charged to cross it. In plain functional terms it:
      - sets the toll schedule by Board ordinance and collects a toll on every
        southbound vehicle crossing (into San Francisco); northbound passage and
        pedestrian/bicycle crossing are free;
      - operates all-electronic tolling only (cash and toll booths were eliminated
        in March 2013): a crossing is charged either to a FasTrak transponder
        account or, by automated license-plate imaging, to a pre-registered
        license-plate / one-time-payment account or to a mailed invoice addressed
        to the vehicle's registered owner;
      - for unpaid tolls, escalates through a defined penalty sequence (a penalty
        added to an unpaid invoice, then an additional penalty for continued
        nonpayment), then refers the debt to a collections agency, and then causes
        the California Department of Motor Vehicles to place a registration hold on
        the vehicle, blocking registration renewal until the tolls and penalties
        are paid;
      - charges a reduced carpool rate to qualifying FasTrak Flex users and may
        impose a violation penalty when occupancy-detection sensors do not confirm
        the declared occupancy;
      - operates, as voluntary fee-for-service transit, the Golden Gate Transit bus
        system and the Golden Gate Ferry system (scoped per the §1 annotation).
      It does NOT arrest or detain, does NOT cite for moving violations (the
      California Highway Patrol does), and does NOT set tolls for the seven
      state-owned Bay Area bridges (those are the Bay Area Toll Authority's; see
      §6.2).

1.3 — Authority classification:
      [x] Direct — the District issues binding charges (tolls), imposes monetary
          penalties, refers debts to collections, and triggers DMV registration
          holds directly against vehicle owners.
      [ ] Indirect
      [ ] Both
      ANNOTATION: classified Direct rather than Both. The District is not primarily
      a scoring, ranking, or routing authority. It does, however, operationalize one
      external lever — the California DMV registration hold — and relies on an
      external regional back office and on the CHP; those operationalized external
      decisions are recorded under §6.8 (R72) rather than reclassifying the District
      as indirect.

1.4 — Domain (select primary; mark others if applicable):
      [x] Government (primary)
      [ ] Economic
      [ ] Technology
      [ ] Infrastructure
      [ ] Data / Information
      [ ] Education
      [ ] Healthcare
      [ ] Cultural / Religious
      [ ] Voluntary association
      [ ] Other (describe):
      ANNOTATION: the form also offers "Infrastructure," which fits the District's
      asset function; the YAML `domain` enum has no infrastructure value, so the YAML
      records the closest enum value, `government`.

1.5 — Statutory or constitutional basis:
      Created as a special-purpose district under California's Bridge and Highway
      District Act (validated by Act 937, General Laws of California, approved
      April 10, 1929; the Act is now codified in the California Streets and Highways
      Code). Incorporated December 4, 1928. Regional transit authority was added in
      1969. Toll-data privacy is separately governed by California Streets and
      Highways Code §31490 (see §4.6). The bridge carries U.S. Route 101, a
      state-and-federal-aid highway, bringing Caltrans and the Federal Highway
      Administration into the authority's regulatory environment (see §6.2).
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): The Golden Gate Bridge, Highway and Transportation District (a California special district created by the Golden Gate Bridge and Highway District Act, 1928; renamed 1969 when regional transit was added; ~19-member Board representing San Francisco and five North Bay counties); it owns/operates/maintains/finances the Golden Gate Bridge (US-101), sets the toll by Board ordinance, collects southbound only (northbound and pedestrian/bicycle free), runs all-electronic tolling (since March 2013; FasTrak, pay-by-plate, or invoice to the registered owner), and operates Golden Gate Transit (bus) and Golden Gate Ferry. Link: https://en.wikipedia.org/wiki/Golden_Gate_Bridge%2C_Highway_and_Transportation_District — "The District was incorporated on December 4, 1928, as the Golden Gate Bridge and Highway District"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and the "direct" classification verified against the District's framework; toll amounts (toll year July 2025-June 2026: ~$9.75 FasTrak / $10.00 pay-by-plate), the escalation sequence, and the transit operations verified against public sources. (Sources are the District's enabling act and toll/transit framework and the BATA/DMV toll-enforcement process, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could split the bridge-toll and transit-operator functions into separate records; the record keeps the District-level scope.
```

---

## SECTION 2 — Who can this authority act upon?

> ANNOTATION: The toll applies to the southbound road-crossing population. Most of that population is treated here as **non-consenting in the framework's sense** (§2.3): the Golden Gate Bridge is the only direct road link on U.S. 101 between San Francisco and the North Bay (Marin/Sonoma), and the alternative — a long detour around the Bay over other tolled crossings — imposes a substantial exit cost. Transit riders (bus/ferry) are voluntary fee-for-service customers and are recorded separately.

```
2.1 — Affected party categories (select all that apply):
     [x] General public (no opt-in required to be affected) — any vehicle owner
         whose vehicle crosses southbound is charged.
     [x] Residents of defined geographic area — North Bay residents who must cross
         for work, services, or travel.
     [ ] Customers / voluntary service users — applies to the bus/ferry services,
         which are scoped as voluntary (§1 annotation), not to the toll.
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [ ] Criminal justice involved individuals
     [ ] Children / minors
     [ ] Vulnerable populations (specify):
     [x] Future generations — multi-decade, debt-financed capital obligations and a
         standing toll-escalation program bind future road users (see §4.4).
     [x] Non-consenting third parties — vehicle owners (including out-of-state and
         rental-vehicle owners) billed by license-plate imaging without an account,
         and registered owners exposed to penalties, collections, and DMV holds for
         crossings they may not have personally made.

2.2 — Approximate number of people directly affected:
      ASSUMPTION: order-of-magnitude. The bridge carries on the order of 40 million
      vehicle crossings per year; distinct annual road users are far fewer (heavy
      repeat commuting). Estimated distinct annual road-using population on the order
      of 3,000,000. (Golden Gate Transit and Ferry carry roughly 11 million
      passenger trips annually, recorded separately as voluntary customers.)

2.3 — Of the affected population, what number/proportion are non-consenting:
      ASSUMPTION: substantially all of the road-crossing population, estimated on the
      order of 3,000,000 distinct people per year. Rationale per the §2 annotation:
      the crossing is the sole direct road route between San Francisco and the North
      Bay, so for the road-using population the toll is effectively unavoidable
      (voluntary-but-stuck). ANNOTATION: pedestrians and cyclists cross free, and
      transit is an alternative, so the non-consent is structural rather than
      absolute; the estimate governs the §10.7 SCBP-09 §II band.

2.4 — Vulnerable population specifics:
      [ ] Children (under age of majority)
      [ ] Patients during medical care
      [ ] Detained or confined persons
      [ ] Persons in coercive economic relationships
      [ ] Persons unable to advocate for themselves
      ANNOTATION: no categorical vulnerable population is the *target* of the toll.
      A distributional concern — flat per-crossing charges falling hardest on
      lower-income commuters who must cross for work — is recorded as a §4.7
      chronic-asymmetry threshold rather than here.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): Every southbound vehicle's registered owner (toll and penalty liability) and the transit riders the District serves; the record's affected/non-consenting estimates. Link: https://en.wikipedia.org/wiki/Golden_Gate_Bridge%2C_Highway_and_Transportation_District — "The District's primary revenue source is tolling on the southbound lanes of the Golden Gate Bridge."
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is southbound registered owners (toll/penalty liability) and transit riders; bridge users are effectively non-consenting since US-101 is the crossing. The figure anchors the §10.7 threshold range. (Sources are the District's enabling act and toll/transit framework and the BATA/DMV toll-enforcement process, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could distinguish toll-payers from transit riders; the record uses the combined reach.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      [ ] Single municipality
      [ ] Multi-municipality
      [ ] Single county/parish
      [x] Multi-county — the District's territory comprises six counties: the City
          and County of San Francisco; Marin; Sonoma; Del Norte; and large portions
          of Napa and Mendocino, California.
      [ ] Single state/province
      [ ] Multi-state
      [ ] Single nation
      [ ] Multi-national
      [ ] Global
      ANNOTATION: the *coercive instrument* (the toll) is exercised at a single
      structure — the Golden Gate Bridge — but the District is a six-county district
      and the affected population is multi-county, so the YAML records
      `geographic_specificity: multi_county`.

3.2 — Coercive ceiling:
      The strongest actions the District can take against a person are monetary and
      administrative; it has no power over the body or liberty. Specifically (toll
      year July 1, 2025–June 30, 2026, per the Board-adopted five-year plan of
      March 22, 2024):
      - charge a southbound toll of $9.75 (FasTrak), $10.00 (registered license-plate
        / pay-as-you-go), or $10.75 (mailed invoice); carpool (FasTrak Flex, 3+
        occupants) $7.75. The adopted plan escalates the toll roughly $0.50 per year,
        reaching about $11.25 (FasTrak) by July 2028;
      - add a penalty to an unpaid invoice (reported at $25 after 21 days) and an
        additional penalty for continued nonpayment (reported at $70), and impose a
        carpool-violation penalty (reported at $25) when occupancy is not confirmed;
      - refer an unpaid balance to a collections agency, which may report the debt;
      - cause the California DMV to place a registration hold on the vehicle,
        blocking registration renewal until tolls and penalties are paid.
      It may NOT detain, arrest, immobilize, tow, suspend a driver's license, or
      cite for moving violations.
      ANNOTATION: penalty figures are from public reporting, not from a District
      ordinance reviewed here; exact current penalty amounts should be confirmed
      against the Board's current Master Ordinance. Some third-party rate sites still
      list pre-July-2024 figures ($8.75 FasTrak); the Board-adopted plan figures
      above are used as authoritative.

3.3 — Resource ceiling:
      Maximum operating budget: ASSUMPTION — the District's combined annual operating
      and capital budget is on the order of $250 million (a 2013–14 budget reported
      roughly $168.3 million in revenue, ~60% from tolls; the District has since
      described a $220 million five-year shortfall). Exact FY2025–26 adopted total
      not confirmed in sources reviewed.
      Maximum staff (FTE): approximately 850. ANNOTATION: ~854 reported in a public
      reference source; exact current FTE from the latest adopted budget not
      confirmed.
      Maximum data systems and data volume: the all-electronic tolling/imaging system
      and the regional FasTrak account back office (see §6, §7); volume scales with
      ~40 million annual crossings. Specific figures UNKNOWN.

3.4 — Explicit exclusions — what this authority may NOT do:
      [x] Geographic exclusions: may not toll, or exercise District authority, beyond
          the Golden Gate Bridge crossing and the District's statutory functions;
          may not set tolls for the state-owned Bay Area bridges.
      [x] Action exclusions: may not detain, arrest, immobilize, tow, suspend a
          driver's license, or cite moving violations; enforcement is monetary and
          administrative only.
      [x] Data exclusions: may not sell or otherwise disclose toll-customer
          personally identifiable information except as permitted by California
          Streets and Highways Code §31490 (see §4.6); law-enforcement access to
          such PII generally requires a search warrant with notice to the person.
      [x] Procedural exclusions: ANNOTATION — no procedural revenue-share enforcement
          arrangement was located; whether any toll-collection or collections
          contract is outcome-tied is UNKNOWN (see §6.1).
      [ ] Temporal exclusions:
      [x] Other exclusions: northbound passage and pedestrian/bicycle crossing are
          not tolled.
      ANNOTATION: these exclusions are reconstructed from statute and the District's
      function; they are not the District's own declared §3.4 commitments.

3.5 — Indirect influence boundaries:
      The District is classified Direct (§1.3). Its outputs are charges and
      enforcement records rather than scores, rankings, or recommendations consumed
      by other decision-makers. The one channel by which the District's output shapes
      a decision made by another body is the unpaid-toll record that the California
      DMV uses to withhold vehicle registration; that operationalization is recorded
      under §6.8 (R72), not as a §1.3 indirect classification.

3.6 — Anti-proxy declaration:
      Reconstructed: the District's restricted-effect surface is narrow (it cannot
      reach the body or liberty), so proxy-substitution risk is low. The nearest
      concern is using the registered-owner record and the DMV registration hold to
      compel payment from an owner who was not the driver; this is disclosed in §6.8
      rather than denied. No proxy declaration is made on the District's behalf.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): The District's toll/transit authority (set and collect the toll by ordinance; image license plates and bill registered owners; escalate unpaid tolls through penalties - roughly $25, then $70 - to a California DMV registration hold and collections; operate regional transit); the bounds of the Board's ordinance process, California law, the BATA/DMV-coordinated penalty framework (incl. a first-time waiver), and the courts. Link: https://en.wikipedia.org/wiki/Golden_Gate_Bridge%2C_Highway_and_Transportation_District — "The District's primary revenue source is tolling on the southbound lanes of the Golden Gate Bridge."
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is a direct toll/financial-coercion and transit power - tolling, plate imaging, escalating penalties to a DMV registration hold, and transit operation - bounded by the ordinance process, California law, the BATA/DMV penalty framework, and the courts. (Sources are the District's enabling act and toll/transit framework and the BATA/DMV toll-enforcement process, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the penalty/registration-hold mechanics are administered jointly with BATA and the DMV; the record records the District as the toll-setting authority whose charges drive the consequence.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION: Every threshold below is a third-party reconstruction (`produced_by: ai`), stated as a candidate measurable condition. The District has not declared these thresholds. Several anchor to externally verifiable benchmarks (the installed life-safety systems, the toll schedule, §31490) so they can be tested or contested. §4.1 concerns a sensitive subject and is written to reference only the documented, publicly reported safety infrastructure and outcome statistics.

```
4.1 — Bodily harm threshold:
      Threshold (candidate, measurable): a stop review is warranted upon (a) removal,
      or extended out-of-service, of an installed life-safety system on the bridge —
      the moveable median barrier (installed 2015) or the suicide-deterrent system
      (completed early 2024) — without an equivalent measure in place; or (b) a
      structural or seismic deficiency finding affecting the crossing; or (c) a
      vehicle-collision injury rate on the crossing exceeding a comparable
      state-highway benchmark over a rolling 12-month period. Rationale: the
      District's principal bodily-harm exposure is the physical safety of the
      structure and of crossing. The District's largest single recent life-safety
      investment was the roughly $224 million suicide-deterrent system; public
      reporting shows confirmed deaths at the bridge fell from a roughly 20-year
      average near 30 per year to single digits after its completion. The threshold
      is framed around the continuity and integrity of these installed measures.
      [ ] Not applicable

4.2 — Agency impairment threshold:
      Threshold (candidate, measurable): a stop review is warranted if penalties,
      collections referrals, or DMV registration holds are imposed without documented
      prior notice to the registered owner and an accessible, no-penalty path to
      contest the charge; or if the advertised first-time penalty waiver is not
      honored on request for an eligible account. Rationale: the enforcement chain
      reaches a person's ability to register a vehicle; due-process accessibility is
      the relevant agency-impairment surface.
      [ ] Not applicable

4.3 — Ecological damage threshold:
      Threshold (candidate, measurable): a stop review is warranted upon any
      reportable discharge to the Golden Gate strait or San Francisco Bay attributable
      to bridge maintenance, painting/coating operations, or stormwater runoff that
      exceeds the conditions of the applicable water-quality or coastal permit.
      Rationale: the structure spans a sensitive marine strait; coating and
      maintenance operations and deck runoff are the plausible ecological pathways.
      ANNOTATION: reconstructed; specific permit terms and any discharge history were
      not located in sources reviewed.
      [ ] Not applicable

4.4 — Generational binding threshold:
      Threshold (candidate, measurable): a stop review is warranted if long-term debt
      service rises above a benchmark share of annual operating revenue, or if the
      standing multi-year toll-escalation plan is extended without an expiration,
      binding future road users to obligations they cannot revise. Rationale: the
      debt-financed seismic-retrofit and suicide-deterrent capital programs and the
      Board-adopted five-year toll-escalation plan commit future road users over a
      multi-decade horizon.
      [ ] Not applicable

4.5 — Communicative suppression threshold:
      [x] Not applicable — justification: the District does not suppress, distort, or
      monopolize information others need to protect themselves or participate; it
      publishes board agendas, budgets, audited financials, and toll schedules.
      Information-access concerns are addressed as auditability items in §8. A
      contesting party may file a Challenge under SCBP-08.

4.6 — Informational sovereignty threshold:
      Threshold (candidate, measurable): a stop review is warranted if license-plate
      images and "travel pattern data" (plate/tag number plus crossing location, date,
      and time) are retained beyond the period necessary for the billing, enforcement,
      or accounting purpose for which they were collected, or are retained
      indefinitely without a stated retention limit (R18, R22), or are disclosed
      outside the limits of California Streets and Highways Code §31490 (which bars
      sale of customer PII and generally requires a search warrant, with notice to the
      person within five days, before law-enforcement access). ANNOTATION: no
      GGBHTD-specific public retention schedule for plate images was located; the
      regional FasTrak privacy policy and §31490 are the located governing references.
      [ ] Not applicable

4.7 — Additional harm thresholds (any harm category not covered above):
      Category name: Chronic distributional asymmetry (flat-charge affordability).
      Threshold (candidate, measurable): a stop review is warranted if the toll
      schedule continues to escalate on the adopted multi-year plan while no
      income-based discount or affordability mechanism exists, AND the count of
      accounts referred to collections or to DMV registration holds rises
      year-over-year for two consecutive years. Rationale: the toll is a flat
      per-crossing charge regardless of income, enforced ultimately through a
      registration hold; the burden concentrates on lower-income North Bay commuters
      who must cross for work and cannot meaningfully avoid it. Recorded in YAML as
      `chronic_asymmetry`.

4.8 — Threshold change-log commitment (per R08):
      [ ] Yes — committed
      [x] Cannot commit — explain: this is a third-party record; a change-log
          commitment is a first-person commitment only the authority can make, and no
          public GGBHTD harm-threshold change-log commitment was located. Marked per
          the third-party convention. (The District does publish its toll-schedule
          changes through the Board ordinance process.)

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — California courts (judicial); The California Legislature / state charter authority; External land, highway, and waterway authorities with jurisdiction over; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — California courts (judicial); The California Legislature / state charter authority; External land, highway, and waterway authorities with jurisdiction over; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — California courts (judicial); The California Legislature / state charter authority; External land, highway, and waterway authorities with jurisdiction over; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — California courts (judicial); The California Legislature / state charter authority; External land, highway, and waterway authorities with jurisdiction over; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4 / chronic_asymmetry; safeguard: independent stop paths declared in §5 — California courts (judicial); The California Legislature / state charter authority; External land, highway, and waterway authorities with jurisdiction over; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: generational-binding pathway (§4.4); safeguard: independent stop paths declared in §5 — California courts (judicial); The California Legislature / state charter authority; External land, highway, and waterway authorities with jurisdiction over; none may rely on an emergency/necessity exception (R83).

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint).*

---

### Evidence Basis — Section 4

```text
Source(s): AI-reconstructed candidates: escalating toll penalties and the DMV registration hold operating against registered owners (incl. out-of-state owners, or where invoices reach an old address) - a financial-coercion pathway; license-plate imaging and registered-owner data (the informational dimension of all-electronic tolling); transit-service decisions. The toll funds capital projects including seismic retrofit and a suicide-deterrent net. Link: https://en.wikipedia.org/wiki/Golden_Gate_Bridge%2C_Highway_and_Transportation_District — "The District's primary revenue source is tolling on the southbound lanes of the Golden Gate Bridge."
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates - penalty escalation and DMV registration holds as a financial-coercion pathway, the informational dimension of plate imaging, and transit-service effects. (Sources are the District's enabling act and toll/transit framework and the BATA/DMV toll-enforcement process, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the registration-hold consequence is administered with BATA and the DMV; the record records the District's toll-setting as the upstream driver.
```

---

## SECTION 5 — What stops it?

> ANNOTATION: Stop paths below are reconstructed by a third party from the District's statutory basis, governance, and operating environment. Independence is assessed against that structure. Relative to a typical municipal department, the strongest external lever is that the District exists only by state statute and operates a state-and-federal highway across federally administered park land.

```
STOP PATH 1 — California courts (judicial)
  Who can activate it: any party with standing — a vehicle owner, a member county, or
    a public-interest litigant — in the California courts.
  Trigger condition: both — an unlawful toll, penalty, collections practice, or DMV
    hold (threshold-based), and injunctive relief against a District practice
    (judgment-based).
  What "stopped" means: a specific toll, penalty, enforcement practice, or program
    element is enjoined, vacated, or reversed; refunds or hold releases may be ordered.
  Independence justification: the judiciary is structurally independent of the District
    and its Board.
  Post-stop review process and timeline: ordinary civil and appellate timelines.

STOP PATH 2 — The California Legislature / state charter authority
  Who can activate it: the California Legislature, which created the District by
    statute and can amend or repeal the enabling Act, restructure the District, or
    constrain its toll and enforcement authority.
  Trigger condition: judgment-based (legislative).
  What "stopped" means: the District's authority is narrowed, transferred, or
    terminated by statute; toll or enforcement powers are altered or removed.
  Independence justification: the Legislature is wholly outside the District's control;
    the District is its creature.
  Post-stop review process and timeline: the legislative process; no fixed timeline.

STOP PATH 3 — External land, highway, and waterway authorities with jurisdiction over
  the bridge's setting
  Who can activate it: the federal and state bodies whose jurisdiction the crossing
    sits within — the National Park Service (the bridge approaches sit within the
    Presidio / Golden Gate National Recreation Area), Caltrans and the Federal Highway
    Administration (the bridge carries U.S. 101), and Bay/coastal regulators for
    in-water and shoreline work.
  Trigger condition: both — permit or highway-standard noncompliance (threshold-based)
    and conditioning or halting of physical changes/operations (judgment-based).
  What "stopped" means: a physical change, operation, or program element is conditioned,
    delayed, or halted; permits or approvals are withheld.
  Independence justification: these are separate federal and state authorities, not
    controlled by the District.
  Post-stop review process and timeline: the relevant agency's permitting/enforcement
    process. ANNOTATION: the precise jurisdictional lines among NPS, Caltrans/FHWA, and
    Bay/coastal regulators were not all confirmed in sources reviewed; the path is
    counted on the structural fact that the crossing is a state-and-federal highway on
    federally administered park land.

  ANNOTATION (additional checks): the six member counties' appointing authorities
  (which seat the 19-member Board and can replace directors) and the bond market provide
  further external checks; the District's own internal account-dispute and
  penalty-waiver process is recorded but NOT counted toward the three required
  independent paths because it is internal to the authority.

5.4 — Penalty for activating stop:
      [x] Confirmed — no penalty applies (reconstructed): California and federal law
          provide rights to contest charges and to petition courts, regulators, and the
          Legislature without penalty for good-faith use; the District advertises a
          first-time penalty waiver and a formal toll-violation appeal. ANNOTATION:
          confirmation rests on statutory/constitutional rights and the District's
          published appeal process, not on a District declaration.
      [ ] Exception claimed

5.5 — Stop-path independence verification:
      [x] Yes — explain how: the courts, the Legislature, and the external
          land/highway/waterway authorities can each act without the District's
          cooperation and survive the District's refusal to act.
      [ ] No

5.6 — Civic trigger acknowledgment (per SCBP-08):
      [ ] Acknowledged
      ANNOTATION: left unchecked per the third-party convention — this is a
      first-person acknowledgment only the authority can make.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): The Board's public ordinance process; California law and the legislative/regulatory framework for districts; the toll-violation appeal and first-time-waiver process; the courts; the BATA/DMV coordination rules. Link: https://en.wikipedia.org/wiki/Golden_Gate_Bridge%2C_Highway_and_Transportation_District — "The District was incorporated on December 4, 1928, as the Golden Gate Bridge and Highway District"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the Board's public ordinance process, California law, the toll-violation appeal/waiver process, the courts, and the BATA/DMV coordination rules. (Sources are the District's enabling act and toll/transit framework and the BATA/DMV toll-enforcement process, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the waiver/appeal process is the practical front-line check for an erroneously billed owner; the record records it.
```

---

## SECTION 6 — What does it depend on?

> ANNOTATION: Dependencies below are reconstructed from public sources and limited to what is known and stop-path- or auditability-relevant.

```
6.1 — Type 1 dependencies (operational extensions acting under this authority):
      1. Regional toll back office / Bay Area FasTrak customer service operations —
         processes crossings, maintains accounts, issues invoices and violation
         notices, and takes payment on the District's behalf (operated regionally in
         coordination with the Bay Area Toll Authority; see §6.2).
         Compensation structure: [ ] Flat fee per action [ ] Hourly/project
         [ ] Retainer [ ] Revenue share [ ] Outcome-tied [ ] Uncompensated
         [x] Other — interagency/contractual; specific terms UNKNOWN.
      2. Collections agency — pursues unpaid toll balances referred by the District.
         Compensation structure: [ ] Flat fee [ ] Hourly [ ] Retainer
         [ ] Revenue share [ ] Outcome-tied [ ] Uncompensated [x] Other — UNKNOWN.
      ANNOTATION: whether either arrangement is structured as revenue-share or
      outcome-tied (an SCBP-09 §IX-A / R03 / R66 capture signal) was not determinable
      from public sources and is flagged UNKNOWN rather than asserted.

6.2 — Type 2 dependencies (independent authorities with a structural relationship):
      1. California Department of Motor Vehicles — places registration holds for unpaid
         tolls (upstream of the District's enforcement endpoint; the District depends on
         the DMV to make the hold effective).
      2. California Highway Patrol — provides law enforcement on the bridge; the District
         depends on it for deck enforcement it cannot perform itself.
      3. Bay Area Toll Authority / Metropolitan Transportation Commission — operates the
         regional FasTrak system the District's tolling interoperates with, and has
         provided transit-assistance funding (e.g., SB 125 one-time assistance);
         a structural funding and interoperability relationship.
      4. Caltrans / Federal Highway Administration — the bridge carries U.S. 101; highway
         standards and federal-aid conditions apply.
      5. National Park Service / Golden Gate National Recreation Area — the bridge
         approaches sit within federally administered park land.

6.3 — Type 3 dependencies (infrastructure whose failure would compromise stop paths or
      auditability):
      1. The all-electronic tolling and license-plate imaging system plus its data
         back office — if this system fails, or a vendor withholds data export, the
         District cannot substantiate individual charges and penalties or demonstrate
         §31490/retention compliance, compromising the §4.2/§4.6 contest and audit paths.
      2. The financial, accounting, and public-reporting systems underpinning the
         budget and audited financial statements — if compromised, independent
         evaluation of the District's scope and finances (R67/R81) is impaired.

6.4 — Capture risk identification:
      [ ] No
      [x] Yes — identify and describe the structural risk: tolls are the District's
          largest single revenue source and effectively its only own-source funding
          (the District receives no dedicated state or local tax revenue), and roughly
          one-third of toll revenue cross-subsidizes the Golden Gate Transit and Ferry
          operations. This creates a structural alignment between toll and enforcement
          revenue and the continuity of the District's transit services and of the
          organization itself: the body that sets and enforces the toll is financially
          reliant on it. `funding_concentration_max_pct` is recorded as 60 (ASSUMPTION:
          ~60% toll share reported in an earlier budget; the District describes tolls as
          the majority source; exact current share not confirmed). A single source above
          33% meets the §6.4 capture trigger.

6.5 — Reversibility-affecting dependencies:
      The cross-subsidy of transit by tolls (§6.4), the long-term capital debt, and the
      physical permanence of the bridge itself all make winding down the District's
      authority harder than a simple program termination (see §9.3).

6.6 — Coordination disclosures:
      The District coordinates with the Bay Area Toll Authority on regional FasTrak
      interoperability and a shared customer service center (§6.1, §6.2). This is
      operational interoperability, not a merged authority; the District retains its own
      toll-setting power for the Golden Gate Bridge.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: left unchecked per the third-party convention; this is a first-person
      assertion only the authority can make.

6.8 — External authority operationalization (R72):
      - External authority: California DMV. Decision: whether to renew a vehicle's
        registration. Operationalization: the District's unpaid-toll record causes the
        DMV to place a registration hold, so the affected owner experiences a DMV
        consequence driven by the District's toll debt. Can the affected party
        distinguish the decisions? Partly — the hold is a DMV action, but its cause is
        the District's toll/penalty record; the two are entangled at the point the
        owner cannot renew.
      - External authority: California Highway Patrol. Decision: traffic/criminal
        enforcement on the bridge deck. Operationalization: the District relies on CHP
        for deck enforcement; an affected party experiences CHP authority, not the
        District's.
      - External authority: regional FasTrak back office (with BATA). Decision:
        account processing, billing, and notice issuance. Operationalization: invoices
        and violation notices reach the owner through this shared back office.
      ANNOTATION: per SCBP-09 §IX-B, each entry should carry the four required elements;
      where a precise contractual mechanism is not public it is flagged UNKNOWN.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): Its enabling act and the Board; toll and transit revenue (and the bond market) for the bridge and transit; the California DMV (registered-owner data and registration holds); BATA/FasTrak systems; Caltrans (US-101 is a state highway); the five-county/San Francisco constituency. Link: https://en.wikipedia.org/wiki/Golden_Gate_Bridge%2C_Highway_and_Transportation_District — "the Golden Gate Bridge, the Golden Gate Ferry system and the Golden Gate Transit system"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: the enabling act and Board, toll/transit revenue and bonds, the DMV's data and registration-hold mechanism, the BATA/FasTrak systems, Caltrans, and the constituent jurisdictions. (Sources are the District's enabling act and toll/transit framework and the BATA/DMV toll-enforcement process, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the District depends on the DMV to make its penalties enforceable; the record records that dependency.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      Reconstructed from public operation; for each: aggregate / individual /
      methodology publication status (Y/N).
      - Automated license-plate reads (the plate captured at crossing that determines
        who is billed/penalized). Aggregate: N. Individual: N. Methodology: N.
      - Carpool occupancy-detection sensor reads (determine carpool eligibility and
        violation). Aggregate: N. Individual: N. Methodology: N.
      - Crossing counts / traffic volume. Aggregate: Y. Individual: N. Methodology: Y.
      - Toll revenue and transit ridership/farebox. Aggregate: Y. Individual: N.
        Methodology: Y (through budgets and audited financials).
      ANNOTATION: the two enforcement-determining inputs (plate reads, occupancy
      sensing) carry Aggregate-N + Methodology-N, an SCBP-09 §IX-C / R67 auditability
      flag for stakeholder attention; the financial/volume metrics are well published.

7.2 — Indirect signals:
      Reconstructed: none material beyond the declared inputs were located. Enforcement
      escalation appears rule-driven (fixed penalty steps), not discretionary.

7.3 — Algorithmic decision systems:
      [x] Yes — automated license-plate recognition (ALPR) determines billing and
          violation status for non-account crossings, and occupancy-detection sensing
          determines carpool eligibility. Vendor identity, error rates, human-review
          provisions, and audit interfaces were not documented in sources reviewed;
          recorded in YAML as `unknown_or_partial`. An ALPR misread can bill the wrong
          owner, making the §4.2 contest path and §8 audit interfaces load-bearing.
      [ ] No

7.4 — Outcome-versus-declaration check:
      [ ] Committed — describe process:
      [x] Cannot commit — explain: a first-person commitment only the authority can
          make; left per the third-party convention.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): The toll schedule and traffic/transit ridership data; toll-evasion and penalty data; the capital program. Link: https://en.wikipedia.org/wiki/Golden_Gate_Bridge%2C_Highway_and_Transportation_District — "The District's primary revenue source is tolling on the southbound lanes of the Golden Gate Bridge."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are the toll schedule, traffic/ridership data, toll-evasion and penalty data, and the capital program - District finances and Board actions are public. (Sources are the District's enabling act and toll/transit framework and the BATA/DMV toll-enforcement process, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note toll/transit cross-subsidy decisions are a key signal; the record records the public financial data.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      Reconstructed: external rather than internal. The District's budget and audited
      financial statements, its Board meetings (public agendas and records), and the
      county-appointed Board composition expose scope and finances to ongoing
      observation. No framework-style automated drift trigger specific to toll or
      enforcement scope was located.

8.2 — Capture risk monitoring:
      Reconstructed: the District's toll dependency and transit cross-subsidy are
      disclosed in its own budget narratives (which describe the multi-year shortfall and
      the toll's role). No dedicated capture-risk monitor (e.g., a revolving-door or
      contractor-dependency review) specific to the toll/collections vendors was located.

8.3 — Audit interfaces:
      - Published proactively: board agendas and minutes, adopted budgets, audited
        financial statements, and toll schedules.
      - Available on request: public records under the California Public Records Act.
      - Restricted: customer personally identifiable toll data, restricted by §31490.

8.4 — Adversarial exposure (R81):
      Partly. An external party can evaluate the District's scope, coercive ceiling,
      finances, and stop capability from public sources. Gaps: the ALPR/occupancy
      systems' accuracy and audit provisions (§7.3), toll-data retention specifics
      (§4.6), and the precise terms of the toll-processing and collections arrangements
      (§6.1) are not publicly documented.

8.5 — Known structural failure modes:
      Reconstructed: (a) toll-revenue dependence in a period of reduced commute traffic
      (the District has described a multi-year operating shortfall driven by traffic
      below pre-pandemic levels); (b) ALPR misidentification billing the wrong registered
      owner; (c) enforcement reaching vehicle registration (a DMV hold) for debts an
      owner may not have personally incurred.

8.6 — Trade-secret / confidentiality declarations:
      Reconstructed: the principal confidentiality constraint is statutory customer-PII
      protection under §31490, not trade secrecy. Any vendor-IP restriction on the
      ALPR/tolling systems was not documented; if such a restriction prevents independent
      evaluation of enforcement accuracy, that would be an R67 floor concern (§7.3, §8.4).
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): The Board and its constituent counties; California oversight; the courts; BATA/MTC (regional toll coordination); the press. Link: https://en.wikipedia.org/wiki/Golden_Gate_Bridge%2C_Highway_and_Transportation_District — "the Golden Gate Bridge, the Golden Gate Ferry system and the Golden Gate Transit system"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from the Board and constituent counties, California oversight, the courts, regional toll coordination (BATA/MTC), and the press - a public-agency oversight environment. (Sources are the District's enabling act and toll/transit framework and the BATA/DMV toll-enforcement process, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note regional toll coordination (BATA/MTC) is a distinctive multi-agency layer; the record records it.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      The District's *authority* (toll-setting, enforcement, governance) could be
      reassigned or terminated by state statute; a reasonable estimate for an orderly
      statutory transfer or wind-down of the authority is 180–365 days. The bridge
      *asset* and the crossing function are permanent and would persist under whatever
      successor authority the Legislature designates. ANNOTATION: this distinguishes the
      authority (reversible by statute) from the asset (non-removable).

9.2 — Dismantling process:
      Reconstructed staged process: Week 1 — statutory action initiating transfer or
      termination; Board notice. Months 1–3 — freeze of new penalty/collections actions;
      designation of a successor toll/operations authority (e.g., the state, Caltrans, or
      a regional toll authority). Months 3–6 — transfer of tolling operations, accounts,
      and outstanding-balance records; release or transfer of pending DMV holds and
      collections referrals; reassignment of transit operations and staff; archival of
      records.

9.3 — Entrenchment factors:
      High. The bridge is critical, non-removable infrastructure and the sole direct
      road link between San Francisco and the North Bay; the District's finances bind
      future road users through long-term capital debt and a standing toll-escalation
      plan; and roughly one-third of toll revenue subsidizes transit that would need a
      replacement funding source. Under R61 (Anti-Entrenchment), the toll-to-transit
      cross-subsidy and the no-dedicated-tax funding model are structural findings: the
      authority is operationally and financially difficult to remove without
      destabilizing services beyond the toll function.

9.4 — Data disposition:
      - Personal data (account, plate, payment): should be released or transferred to the
        successor under §31490 constraints; retention limit UNKNOWN (§4.6).
      - Institutional records: archived per the District's records schedule.
      - Derived outputs (penalty records, collections referrals, DMV holds): must be
        released or transferred so no person remains subject to an enforcement effect of
        an authority that has ended (R60, R63, R65).
      - Audit logs: preserved for the successor and for external review.

9.5 — Downstream effect reversibility:
      The propagated effects are outstanding tolls/penalties, collections referrals
      (which may sit on credit records), and DMV registration holds. On termination,
      reversal requires recalling collections referrals and releasing DMV holds tied to
      the ended authority (R63, R65). No public mechanism specific to this reversal was
      located.

9.6 — Replacement feasibility:
      The toll/operations function could be reassigned to the state or a regional
      authority without destabilizing the crossing itself, but the transit cross-subsidy
      and the no-dedicated-tax funding model are structural barriers (§9.3) that a
      successor would inherit (R51, R61).

9.7 — Reversibility verification:
      Not rehearsed. No public record of a simulated transfer or wind-down was located;
      the §9.1 timeline is therefore estimated, not verified (R43).
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): The District persists under its enabling act; the Board turns over by appointment from the constituent jurisdictions; the toll continues as long as bridge/transit financing requires (it has long outlasted the original construction debt); California legislative action for structural change; no sunset. Link: https://en.wikipedia.org/wiki/Golden_Gate_Bridge%2C_Highway_and_Transportation_District — "at which time it was given its current name"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The District does not "end" in the ordinary sense; the Board turns over by jurisdictional appointment and the toll continues as financing requires (long past the original construction debt), with structural change requiring California legislative action. (Sources are the District's enabling act and toll/transit framework and the BATA/DMV toll-enforcement process, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the toll's persistence beyond the original construction debt is itself a bounded-power observation; the record records it.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       Created as a special-purpose district under California's Bridge and Highway
       District Act (Act 937, General Laws of California, approved April 10, 1929; now in
       the Streets and Highways Code); incorporated December 4, 1928. Governed by a
       19-member Board of Directors representing six counties (San Francisco, Marin,
       Sonoma, Del Norte, Mendocino, Napa), appointed by the member counties' boards of
       supervisors, city councils, and the San Francisco mayor. The toll is set by Board
       ordinance.

10.2 — Date of current authorization:
       1928-12-04 (incorporation); enabling Act approved 1929-04-10. The District is a
       standing district with no fixed re-authorization date.

10.3 — Authorization expiration date:
       UNKNOWN / none. The District has no statutory expiration. ANNOTATION: under R28
       (Expiration Default) and R57 (Expiration Enforcement), the absence of an
       expiration is itself a structural finding. The nearest recurring re-decision of
       the District's core money power is the Board's periodic adoption of a multi-year
       toll program (see §10.4).

10.4 — Renewal interval:
       5 years. ANNOTATION (reconstructed): the District itself does not expire; the
       closest existing periodic re-authorization of its core power is the Board's
       multi-year toll program, adopted in roughly five-year cycles (most recently the
       five-year plan adopted March 22, 2024). This falls within the SCBP-09 §V bound of
       1–10 years and is a third-party characterization, not a District-declared renewal
       commitment.

10.5 — Renewal evidence declaration (per SCBP-03 §5.1, R47):
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: left unchecked per the third-party convention. In practice the
       audited financial statements, adopted budgets, and the public toll-program
       adoption process supply substantial scope and financial evidence.

10.6 — Necessity-decay acknowledgment (R62):
       [ ] Acknowledged
       ANNOTATION: left unchecked per the third-party convention.

10.7 — Aggregate trigger threshold:
       Number of triggers: 30
       Within window of: 90 days
       (Per SCBP-09 §II: the declared non-consenting population of ~3,000,000 falls in
       the 1,000,000–100,000,000 band, for which the bounds are minimum 25-in-90-days and
       maximum 250-in-90-days. The declared value of 30-in-90-days sits in the lower
       portion of that band.)

10.8 — Aggregate threshold justification:
       The non-consenting population governs the band (SCBP-09 §II). For a single
       crossing affecting on the order of three million non-consenting road users, a
       threshold of 30 independent triggers in 90 days filters background noise while
       keeping aggregate review reachable. The value is set near the band floor, so
       `aggregate_threshold_contestability` is `low`.

10.9 — Response time window:
       30 days (the SCBP-09 §III default; within the 7–90 day bound).

10.10 — Response window justification (required if longer than 30 days):
        Not applicable — the declared window is the 30-day default.
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

> ANNOTATION: Items below describe what the District currently publishes in practice (observable from public sources). Forward commitments are first-person and are left unchecked per the third-party convention.

```
11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly  [x] Annually  [ ] Other:
       Content commitments — the District publishes, in practice:
       [x] Operating expenditures (high-level) — adopted budgets and audited financial
           statements
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings)
       [x] Structural dependency status — partial, via budget narratives describing toll
           dependence and the transit cross-subsidy
       [x] Other: adopted toll schedules; board agendas and minutes; ridership and
           traffic reporting
       ANNOTATION: characterizes existing District publication practice, not a
       framework-style citizen-ledger commitment.

11.2 — Threshold change log:
       No District harm-threshold change log exists, because no District harm thresholds
       have been declared (see §4). Toll-schedule changes are adopted by Board ordinance
       and published. Window: not applicable.

11.3 — Interpretation change log:
       No public interpretation change log specific to District scope/threshold
       reinterpretations was located (R16 gap). Ordinance amendments are adopted by the
       Board and published.

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION: the toll-program adoption process is public and conducted by the Board;
       left unchecked as a forward commitment per the third-party convention.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: registry-side commitment; left unchecked per the third-party convention.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

> Filer note: this is a third-party (`PUBLIC SOURCES ONLY`) record. All five assertions are first-person commitments only the authority can make; per the framework's third-party convention all five boxes are left unchecked and all five YAML flags are `false`.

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
Submitted by (full name): Third-party structural analysis, produced by an AI (Claude)
  from public sources using the Bounded Power Framework AI Registration Bundle.
Role / position within or relationship to the authority: None. Not affiliated with,
  authorized by, or speaking for the Golden Gate Bridge, Highway and Transportation
  District. Independent third-party diagnostic.
Date: 2026-06-10
Contact for follow-up (email or other): Registry custodian of record. The custodian
  supplied the sequential number 0064 from the filing plan; it appears in the
  mechanism_id, the filename (SCBP-REG-0058-GGBHTD-CA.md), and any in-body reference.
```

> *Note: Only "Registered by [authority name]" appears in the public record; submitter contact details are retained by the registry for follow-up only. This record is `filed_by: third_party` and is not registered by the authority.*

---

> **PUBLIC SOURCES ONLY** — Third-party Mechanism Record produced by AI (`produced_by: ai`) from public sources. Not confirmed by the Golden Gate Bridge, Highway and Transportation District. Harm thresholds, stop paths, exclusions, and commitments are third-party reconstructions and candidates, not the authority's declarations. The District's enabling Act, the Board-adopted toll schedule, and the completed suicide-deterrent system are stated as fact with their sources named. If the authority files corrections, this record is updated in place and the banner removed.
