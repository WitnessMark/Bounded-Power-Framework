---
mechanism_id: SCBP-REG-0041
mechanism_name: "Ohio General Assembly"
authority_acronym: "OHGA"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - government
authority_classification: both
country: US
region: OH
subregion: not_applicable
primary_postal_code: 43215
primary_address: "Ohio Statehouse, 1 Capitol Square, Columbus, OH 43215"
primary_url: "https://www.legislature.ohio.gov/"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: 1803-03-01
expiration_date: 2027-01-04
renewal_interval_years: 2
funding_types:
  - state_government_mandatory
funding_concentration_max_pct: 100
affected_party_categories:
  - general_public
  - residents_of_geographic_area
  - regulated_industry
  - non_consenting_third_parties
affected_population_estimate: 11799448
non_consenting_population_estimate: 11799448
entity_size: massive
geographic_specificity: single_state
geographic_reach: "The State of Ohio (all 88 counties)"
aggregate_threshold_count: 25
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - ecological_damage
  - generational_binding
  - communicative_suppression
  - bodily_harm_indirect
  - chronic_asymmetry
algorithmic_decision_systems_used: false
dependency_count_type1: 1
dependency_count_type2: 4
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
> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party from publicly available information. It has not been confirmed by the authority it describes. Every threshold, stop path, dependency, and justification below is a structural reconstruction by the producer (`produced_by: ai`), not a commitment made by the Ohio General Assembly.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

---

# Mechanism Record — Ohio General Assembly

*Bounded Power Framework — Structural Disclosure Form (v1.0) · filed as `SCBP-REG-0041-OHGA`*

---

## SECTION 1 — What is this authority?

ANNOTATION: Scoping decision. This record is scoped to the **Ohio General Assembly**, the legislative branch of the State of Ohio — not to the State of Ohio as a whole, and not to the executive (the Office of the Governor and the cabinet agencies it directs, recorded separately at `SCBP-REG-0040-OHGOV`) or the judiciary (the Supreme Court of Ohio and the state courts). The General Assembly is a single bounded legislative mechanism with one functional core: enacting binding statute, adopting the biennial budget, and conducting legislative oversight. The coercive instruments that Ohioans physically experience — arrest and patrol, incarceration, license revocation, tax collection, regulatory penalty — are operated by executive agencies acting under statutes and appropriations the Assembly enacts. Those agencies are recorded here as Type 2 dependencies (§6.2) and each warrants its own Mechanism Record. Per the bundle's hand-off rule, agency-level coercive specifics are not pulled up into this legislative record; §3.2 resolves the Assembly's *direct* ceiling and points to those records for the *operationalized* force. This scoping mirrors the treatment applied to comparable legislative bodies already in the registry (Shaker Heights City Council `0003`, Cleveland City Council `0016`, Cuyahoga County Council `0028`); the General Assembly is their state-level peer.

ANNOTATION: Authority classification (§1.3). Classified as **both**. The Assembly issues binding directives directly (statutes, the biennial appropriations act, tax law, legislative subpoenas, override of a gubernatorial veto by three-fifths of each house, impeachment by the House and trial by the Senate, advice and consent on certain appointments, proposing amendments to the Ohio Constitution, and internal member discipline and expulsion). It also exercises indirect authority under R58: its enactments materially shape, condition, and authorize the coercive decisions of the executive agencies and the courts that operationalize them.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      The Ohio General Assembly. A bicameral state legislature: the Ohio
      Senate (33 members, four-year staggered terms) and the Ohio House of
      Representatives (99 members, two-year terms) — 132 members total.

1.2 — Functional description:
      The General Assembly is the elected legislative body of the State of
      Ohio. Acting only as a body and by recorded vote, it can:
      - Enact, amend, and repeal statutes (codified as the Ohio Revised Code)
        binding on residents, businesses, employees, property owners, and
        visitors throughout the State — including criminal law, tax law,
        public-safety, health, environmental, licensing, education, and
        regulatory law.
      - Set criminal penalties up to and including FELONY severity. ANNOTATION:
        this is the principal escalation over a municipal legislature — unlike a
        city council (which under Ohio law may define offenses only up to
        first-degree-misdemeanor severity), the General Assembly defines the
        State's felonies and their penalty ranges. It sets these ceilings; it
        does not itself charge, prosecute, sentence, or incarcerate — that is
        executive/judicial action (see §3.2 and §6.2).
      - Adopt the biennial state operating budget (the main appropriations
        act). The FY2026–2027 operating budget (Am. Sub. H.B. 96 of the 136th
        General Assembly, signed June 30, 2025) is on the order of ~$200
        billion all-funds across the biennium, of which the General Revenue
        Fund portion is roughly $90.5 billion. ANNOTATION: the Assembly adopts;
        the Governor may line-item veto appropriations (a record 67 line-item
        vetoes were issued on H.B. 96). Specific figures are cited as a recent
        snapshot, not a permanent value.
      - Levy and structure state taxes by statute (e.g., the H.B. 96 phase-in of
        a flat 2.75% personal income tax). ASSUMPTION: specific current rates
        are set by statute and may change; they are not restated here as fixed.
      - Authorize state debt and bonding within constitutional limits (larger
        general-obligation debt typically requires a voter-approved
        constitutional bond authorization).
      - Conduct legislative oversight and may compel testimony and documents
        (legislative subpoena); review administrative rules through the Joint
        Committee on Agency Rule Review (JCARR).
      - Override a gubernatorial veto by a three-fifths vote of the members
        elected to each house (Ohio Constitution Article II, §16).
      - Propose amendments to the Ohio Constitution for submission to the voters
        (three-fifths of the members elected to each house).
      - Impeach (the House) and try (the Senate; conviction requires two-thirds
        of Senators) state officers; the Senate also exercises advice-and-
        consent over certain gubernatorial appointments.
      - Discipline, and by a two-thirds vote expel, its own members.

1.3 — Authority classification:
      [x] Both
          Direct: binding statutes, the biennial appropriations act, tax law,
          legislative subpoenas, veto override (three-fifths), proposed
          constitutional amendments, impeachment/trial, advice and consent,
          and internal member discipline/expulsion.
          Indirect (R58): the Assembly's enactments condition, authorize, and
          materially shape the coercive decisions executed by the Governor and
          the executive agencies (State Highway Patrol/Department of Public
          Safety, Department of Rehabilitation and Correction, Bureau of Motor
          Vehicles, Department of Taxation, licensing and regulatory boards)
          and applied by the courts. The force is exercised downstream; the
          authorizing instrument is the Assembly's.

1.4 — Domain:
      [x] Government

1.5 — Statutory or constitutional basis:
      - Ohio Constitution, Article II, §1, which vests "the legislative power
        of the state" in the General Assembly, while reserving to the people
        the powers of initiative and referendum.
      - The Ohio Constitution of 1851 (as amended), which establishes the
        bicameral structure, terms, term limits, and legislative procedure.
      - Ohio's admission to the Union in 1803; the first General Assembly
        convened March 1, 1803. ANNOTATION: the institution predates the
        current (1851) organic document; the 1803 date is recorded as the
        institutional origin.
      - The Ohio Revised Code, the body of enacted general law the Assembly
        produces and maintains.
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): Ohio Constitution Art. II (legislative power); the bicameral structure (Ohio Senate 33, four-year staggered; Ohio House 99, two-year; 132 total); its powers - enact/amend/repeal statute (ORC), set criminal penalties up to felony, adopt the biennial budget, conduct oversight, issue subpoenas, override a veto (3/5), impeach (House)/try (Senate), advice-and-consent, propose constitutional amendments, member discipline/expulsion. Link: https://codes.ohio.gov/ohio-constitution/section-2.1 — "The legislative power of the state shall be vested in a general assembly consisting of a senate and house of representatives"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and the "both" classification verified against Art. II; direct = binding statute/budget/tax/subpoena/override, indirect = enactments that authorize and shape the coercion of executive agencies and courts (R58; those agencies are Type 2 dependencies). The felony-defining power is the principal escalation over a municipal council. (Sources are the Ohio Constitution (esp. Art. II) and the legislative framework; agency-level coercion is handed off to those records; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify the Assembly indirect-only (it does not itself enforce); the record keeps "both" because its statutes are themselves binding state law.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories:
      [x] General public (no opt-in required to be affected)
      [x] Residents of defined geographic area (specify): all residents within
          the State of Ohio (all 88 counties).
      [x] Regulated industry participants: businesses, employers, licensees,
          professionals, and institutions operating in Ohio and subject to its
          statutes and regulatory regimes.
      [x] Non-consenting third parties (describe): non-resident workers,
          commuters, and visitors who become subject to Ohio statute and Ohio
          taxation while present in or earning income in the State, without
          having voted for or opted into the Assembly's authority.

2.2 — Approximate number of people directly affected:
      11,799,448 Ohio residents (2020 U.S. Census).
      ANNOTATION: the operative affected population is larger than the resident
      count — non-resident workers, businesses, and visitors are subject to
      Ohio statute while present in or doing business in the State. A precise
      combined figure is UNKNOWN from public sources at hand; the resident
      figure is used as a stable lower bound.

2.3 — Of the affected population, what number/proportion are non-consenting:
      Approximately 11,799,448 — effectively the entire resident population.
      Residents are bound by the Assembly's statutes by virtue of being within
      Ohio, not by individual opt-in. Voting in legislative elections is
      participation in selecting the body; it is not consent to any particular
      enactment, and non-voters, minors, disenfranchised, and incarcerated
      residents are bound regardless. Exit (relocating out of the State)
      carries very substantial financial, employment, social, and geographic
      cost and is not a meaningful opt-out in the framework's sense.
      ANNOTATION: this figure governs the §10.7 aggregate-threshold band
      (SCBP-09 §II). At ~11.8 million non-consenting persons the authority
      falls in the 1,000,000–100,000,000 band.

2.4 — Vulnerable population specifics:
      [x] Children (under age of majority): bound by statute (juvenile law,
          compulsory schooling, age-restricted conduct) though not electors.
      [x] Persons in coercive economic relationships: the State is itself a
          large employer and the source of statewide labor, benefit, and
          licensing law; affected populations include public employees, benefit
          recipients, and regulated workers.
      [x] Other (describe): incarcerated persons, who are subject to the
          criminal statutes the Assembly writes and confined in the system it
          funds, and who face the steepest exit and participation barriers.
      ANNOTATION: protective measures are matters of executive administration
      and state/federal law, not Assembly operation; specifics are handed off
      to the relevant agency records and are UNKNOWN at the legislative scope.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): All residents, businesses, employees, property owners, and visitors statewide bound by the Ohio Revised Code; the record's affected/non-consenting estimates. Link: https://codes.ohio.gov/ohio-constitution/section-2.1 — "The legislative power of the state shall be vested in a general assembly consisting of a senate and house of representatives"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is everyone within the State bound by state statute; all are non-consenting (state law applies without opt-in). The figure anchors the §10.7 threshold range. (Sources are the Ohio Constitution (esp. Art. II) and the legislative framework; agency-level coercion is handed off to those records; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could scope to those reached by a specific statute; the record uses the statewide population.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      [x] Single state (specify): the State of Ohio, all 88 counties.
          Legislative and Senate districts subdivide that reach for
          representation but not for the scope of enacted law, which applies
          statewide.

3.2 — Coercive ceiling:
      Direct acts available to the Assembly itself:
      - Enact binding statutes, including the definition of felony offenses and
        their penalty ranges (the maximum criminal severity a state legislature
        may set; far above the municipal first-degree-misdemeanor ceiling).
      - Adopt or withhold the biennial appropriations act, determining whether
        and at what level State functions and agencies are funded.
      - Levy and structure state taxes by statute.
      - Issue legislative subpoenas compelling testimony and documents.
      - Override a gubernatorial veto (three-fifths of each house).
      - Propose constitutional amendments to the voters (three-fifths of each
        house).
      - Impeach (House) and try and remove (Senate, two-thirds) state officers;
        confirm or reject certain appointments (Senate advice and consent).
      - Censure, and by two-thirds expel, a sitting member.
      ANNOTATION (hand-off, do not fabricate): the strongest force a *person*
      experiences — arrest and patrol stops, criminal prosecution and
      incarceration, license suspension/revocation, tax liens and collection,
      regulatory penalties — is exercised by executive agencies operating under
      Assembly statutes, not by the Assembly. At this legislative scope the
      operationalized coercive ceiling resolves to UNKNOWN-at-the-legislative-
      level, with a pointer to the per-agency Mechanism Records (Department of
      Rehabilitation and Correction `0055`, Bureau of Motor Vehicles `0054`,
      Department of Job and Family Services `0053`, Ohio EPA `0052`, and the
      executive coordinating layer `0047-OHGOV`) where that ceiling is the
      proper subject. Pulling those specifics up into this record would misstate
      what the Assembly itself can do.

3.3 — Resource ceiling:
      Maximum operating budget: UNKNOWN as a single figure. The Assembly's own
        operating budget (chamber operations, the Legislative Service
        Commission, member and staff compensation) is a line within the State
        budget and is a very small fraction of the ~$200 billion biennial total
        it appropriates. ANNOTATION: distinguish the Assembly's own operating
        budget (small) from the total State funds it appropriates (the entire
        State budget) — the latter is an exercise of authority, not a resource
        the Assembly consumes.
      Maximum staff (FTE): 132 elected members (99 House + 33 Senate), plus the
        Clerks of the House and Senate, the Legislative Service Commission, and
        committee and personal staff. Member base salary is reported in roughly
        the ~$71,000 range; ASSUMPTION — exact current statutory figure and
        leadership stipends are UNKNOWN here. Precise staff FTE: UNKNOWN.
      Maximum data systems and data volume: legislative records, the codified
        Revised Code, journals, and committee records. The Assembly does not
        operate large-scale personal-data systems on individuals.

3.4 — Explicit exclusions — what this authority may NOT do:
      ANNOTATION: in a third-party record these are reconstructed structural
      limits drawn from the Ohio and U.S. Constitutions and the rules of the
      chambers, not exclusions the Assembly has declared.
      [x] Geographic exclusions: may not legislate beyond the State of Ohio.
      [x] Action exclusions: may not itself arrest, prosecute, sentence,
          incarcerate, tax-collect, or physically enforce; statutes conflicting
          with the U.S. or Ohio Constitution are subject to invalidation by the
          courts; may not exercise executive powers reserved to the Governor.
      [x] Data exclusions: does not maintain individualized resident dossiers;
          personal data appearing in legislative records is incidental.
      [x] Procedural exclusions: a bill must be considered on three different
          days in each house unless two-thirds of the members suspend the rule
          (Ohio Constitution Article II, §15(C)); a veto override requires
          three-fifths; an expulsion requires two-thirds.
      [x] Other exclusions: may not redraw its OWN state legislative districts
          at will — since the 2015 voter-approved reform (and the 2018
          congressional reform), state legislative districting is assigned to
          the Ohio Redistricting Commission, not to the Assembly acting alone.
          ANNOTATION: this is a structural difference from a municipal council,
          which typically draws its own wards. May not extend members' own
          terms beyond constitutional term limits (House: four consecutive
          two-year terms; Senate: two consecutive four-year terms).
      [ ] Temporal exclusions: not applicable in a fixed-hours sense.

3.5 — Indirect influence boundaries:
      As an indirect authority (§1.3), the Assembly's principal outputs that
      shape others' decisions are its statutes, its biennial appropriations act,
      and its tax law. For each:
      - Statutes → used by executive agencies and the courts as the legal basis
        for enforcement, charging, licensing, and penalty; they shape who is
        arrested, prosecuted, incarcerated, permitted, or denied.
      - Appropriations act → shapes which State agencies and enforcement
        capacities are funded and at what level.
      - Tax law → shapes the financial obligations of residents, workers, and
        businesses statewide.

3.6 — Anti-proxy declaration:
      ANNOTATION (reconstructed): the framework prohibits achieving a restricted
      effect through a proxy (R66, R74). The Assembly cannot itself impose
      penalties on persons; the structural concern is that an equivalent effect
      could be achieved indirectly — e.g., by appropriations riders or earmarks
      that target or advantage a specific group, or legislation written to
      benefit a private funder. The documented HB6 capture episode (§8.5) is the
      paradigm Ohio instance of legislation procured through a concealed proxy.
      No commitment against such proxies has been declared by the Assembly; this
      is identified as a structural watch-point for stakeholder review.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): Ohio Constitution Art. II (enact binding statute incl. felony criminal law and penalty ranges; adopt the biennial budget; levy/structure state taxes; issue legislative subpoenas; override a veto by 3/5; impeach and try officers; advice-and-consent; propose constitutional amendments); the limit that it does not charge, prosecute, sentence, incarcerate, or itself enforce. Link: https://codes.ohio.gov/ohio-constitution/section-2.16 — "If three-fifths of the members elected to the house of origin vote to repass the bill"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is to enact binding statute (incl. felonies and their penalty ranges), adopt the budget, structure taxes, subpoena, override a veto, impeach/try, and propose amendments - it sets these ceilings but does not enforce them (executive/judicial action). The felony-defining power exceeds a municipal council's first-degree-misdemeanor cap. (Sources are the Ohio Constitution (esp. Art. II) and the legislative framework; agency-level coercion is handed off to those records; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could rank the felony-defining and budget powers as the heaviest; the record records the full legislative ceiling.
```

---

## SECTION 4 — What harms can it cause?

ANNOTATION: in this third-party record, every threshold below is a reconstructed candidate — a measurable condition a reviewer could adopt — not a threshold the Assembly has declared or committed to. Several harms run through the indirect channel (the executive agencies that operationalize the Assembly's enactments); thresholds are framed at the legislative act, not the downstream enforcement.

```
4.1 — Bodily harm threshold:
      Candidate threshold (indirect pathway): review is warranted if, in any
      rolling 12-month period, a statute or appropriation enacted by the
      Assembly is found by a court to have authorized an unconstitutional use of
      force or detention, OR if an enacted appropriation reduces corrections
      safety, emergency-response, or public-health capacity below a stated
      service benchmark.
      ANNOTATION: tagged bodily_harm_indirect — the Assembly makes no direct
      physical contact with persons; the pathway runs through the executive
      action its statutes authorize and its appropriations fund.

4.2 — Agency impairment threshold:
      Candidate threshold: review is warranted if the share of substantive bills
      enacted under suspension of the three-considerations rule (Article II
      §15(C)), measured over a rolling 12-month period, exceeds a stated
      benchmark; OR if a substantive bill or major appropriation affecting
      rights, representation, or taxation is enacted through a conference report
      released for public review less than a stated minimum window before the
      vote.
      ANNOTATION: this is the Assembly's most direct harm channel — its process
      bears on Ohioans' ability to participate, be heard, and seek correction.
      Real instances are noted in §8.5 (the H.B. 96 conference draft released
      under 24 hours before a ~1 a.m. committee vote; the HB6 episode).

4.3 — Ecological damage threshold:
      Candidate threshold (indirect pathway): review is warranted if the
      Assembly enacts an energy, utility, land-use, or environmental statute
      that authorizes an environmentally irreversible commitment, or relaxes an
      environmental standard, without an environmental review of record.
      ANNOTATION: indirect — environmental outcomes follow from statute. HB6
      (the 2019 nuclear/coal subsidy law at the center of the §8.5 case) is an
      apt example of energy legislation with material ecological stakes.

4.4 — Generational binding threshold:
      Candidate threshold: review is warranted if the Assembly enacts new
      long-duration commitments — state bonded debt, multi-decade tax credits or
      abatements, long subsidy or guarantee programs, or constitutional
      amendments it refers to the ballot — whose term or revenue pledge binds
      future assemblies and future Ohioans beyond a stated horizon without a
      sunset or scheduled re-authorization.
      ANNOTATION: a live channel; a state legislature routinely commits future
      revenue, debt, and structural obligations.

4.5 — Communicative suppression threshold:
      Candidate threshold: review is warranted if public-testimony or
      public-hearing access on substantive legislation is reduced below a stated
      baseline; OR if the citizen referendum or initiative processes (the §5
      stop paths) are impeded by enacted procedure or by funded interference;
      OR if statutory public-records requests for legislative records go
      unanswered beyond the Ohio Public Records Act's reasonable-time standard
      at a rate exceeding a stated benchmark.
      ANNOTATION: directly relevant. Part of the HB6 scheme (§8.5) was the
      funded sabotage of the citizen referendum drive to repeal the law —
      interference with a stop path is the gravest form of this harm.

4.6 — Informational sovereignty threshold:
      [x] Not applicable — justification: the Assembly does not create permanent
      or indefinite informational indexing of individuals. It maintains
      legislative records, not individualized dossiers. (Statutes it enacts may
      authorize agency data systems; those belong in the relevant agency
      records.) If a witness report contests this, a Challenge may be filed under
      SCBP-08.

4.7 — Additional harm thresholds:
      Category name: Representation asymmetry (chronic_asymmetry).
      Candidate threshold: review is warranted if state legislative or
      congressional district maps governing the Assembly's composition are
      judicially found to be unconstitutional partisan gerrymanders, OR if
      constitutionally required fair-representation standards are not met within
      the required window after census data are certified.
      ANNOTATION: this is a documented, live channel in Ohio. The Ohio Supreme
      Court repeatedly struck down the 2021–2022 state legislative and
      congressional maps as unconstitutional partisan gerrymanders. Although
      maps are now drawn by the Ohio Redistricting Commission (§6.2), the
      Assembly's membership and authority rest on the resulting districts, so
      representation asymmetry is a structural harm in the system it sits in.

4.8 — Threshold change-log commitment:
      [ ] Yes — committed
      [ ] Cannot commit
      ANNOTATION: third-party convention — no commitment is asserted on the
      Assembly's behalf. As a matter of current public practice, the Assembly
      publishes its legislation and maintains the codified Revised Code
      publicly; it has made no Bounded Power Framework threshold-change-log
      commitment.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — Citizen referendum on enacted legislation; Citizen initiative (legislating around the Assembly); Judicial review; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Citizen referendum on enacted legislation; Citizen initiative (legislating around the Assembly); Judicial review; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Citizen referendum on enacted legislation; Citizen initiative (legislating around the Assembly); Judicial review; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] No effect — basis: §4.6 not applicable; no permanent indexing of individuals.
      e) Communicative Integrity (R88):
         [x] Could affect — pathway: communicative-suppression pathway declared in §4.5; safeguard: independent stop paths declared in §5 — Citizen referendum on enacted legislation; Citizen initiative (legislating around the Assembly); Judicial review; none may rely on an emergency/necessity exception (R83).
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4 / chronic_asymmetry; safeguard: independent stop paths declared in §5 — Citizen referendum on enacted legislation; Citizen initiative (legislating around the Assembly); Judicial review; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: generational-binding pathway (§4.4); safeguard: independent stop paths declared in §5 — Citizen referendum on enacted legislation; Citizen initiative (legislating around the Assembly); Judicial review; none may rely on an emergency/necessity exception (R83).

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint).*

---

### Evidence Basis — Section 4

```text
Source(s): AI-reconstructed candidates framed at the legislative act (harm runs through the executive agencies that operationalize statutes): bills enacted under suspension of the three-considerations rule (Art. II) above a baseline; multi-year revenue pledges or ballot-referred amendments without sunset (generational binding); and - the gravest - impeding the citizen referendum/initiative stop paths by enacted procedure or funded interference. The documented HB 6 episode included funded sabotage of the citizen referendum drive to repeal the law. Link: https://codes.ohio.gov/ohio-constitution/section-2.1 — "The legislative power of the state shall be vested in a general assembly consisting of a senate and house of representatives"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates framed at the legislative act - rushed enactment (suspension of deliberation), irreversible multi-year bindings, and interference with the citizen referendum/initiative stop paths, with the documented HB 6 referendum-sabotage recorded as the gravest communicative-suppression harm (interference with a stop path). (Sources are the Ohio Constitution (esp. Art. II) and the legislative framework; agency-level coercion is handed off to those records; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat ordinary legislation as the authorized function, not harm; the record targets process failures and stop-path interference, not the legislative function itself.
```

---

## SECTION 5 — What stops it?

ANNOTATION: the stop paths below are reconstructed from the Ohio Constitution, state election law, and the rules of the chambers. They are independent of the Assembly in the framework's sense; for a representative legislative body these paths are comparatively strong. They are not commitments declared by the Assembly. NOTE: Ohio does not provide for recall of state legislators, so the primary independent paths are referendum, initiative, and judicial review.

```
STOP PATH 1 — Citizen referendum on enacted legislation
  Who can activate it: the registered voters of Ohio, by referendum petition
    against an enacted law, under Ohio Constitution Article II, §1c.
  Trigger condition: a qualifying referendum petition signed by electors equal
    to at least 6% of the total vote cast for governor at the last gubernatorial
    election, with the required geographic distribution, filed within 90 days
    after the law is filed with the Secretary of State.
  What "stopped" means: the law is suspended pending a statewide vote and is
    nullified if rejected by the voters.
  Independence justification: voters, the Secretary of State, and the 88 county
    boards of elections operate outside the Assembly; a qualifying petition
    suspends the act without the Assembly's consent.
  Post-stop review process and timeline: the law goes to the next general-
    election ballot; rejection repeals it.
  ANNOTATION (limit): appropriations bills and laws carrying an emergency clause
    (passed by two-thirds) are exempt from referendum. This is a real structural
    limit on the path and a watch-point — the emergency clause can be used to
    foreclose referendum.

STOP PATH 2 — Citizen initiative (legislating around the Assembly)
  Who can activate it: the registered voters of Ohio, who may enact a statute
    (initiated statute) or amend the Constitution (initiated amendment) directly,
    under Ohio Constitution Article II, §1a–1b.
  Trigger condition: an initiated statute requires signatures from electors
    equal to 3% of the last gubernatorial vote (with a second 3% if the
    Assembly declines to act); a constitutional amendment requires 10%.
  What "stopped" means: the people enact or repeal law directly, overriding or
    bypassing the Assembly's choices; a constitutional amendment can also
    restructure the Assembly's own authority.
  Independence justification: the process bypasses the Assembly entirely and is
    administered by the Secretary of State and county boards.
  Post-stop review process and timeline: the measure goes to the ballot;
    approval enacts it. ANNOTATION: demonstrated in practice — in November 2023
    Ohio voters used the constitutional-amendment route (Issue 1) and the
    initiated-statute route (Issue 2) to enact policy the Assembly had not.

STOP PATH 3 — Judicial review
  Who can activate it: any party with standing, in the Ohio courts (up to the
    Supreme Court of Ohio) or the federal courts.
  Trigger condition: a suit alleging that a statute violates the Ohio or U.S.
    Constitution, or was enacted without required procedure.
  What "stopped" means: the statute is enjoined or declared invalid and ceases
    to have legal effect.
  Independence justification: the judiciary is a separate branch, structurally
    independent of the Assembly and the executive.
  Post-stop review process and timeline: ordinary litigation timeline, with
    preliminary injunctive relief available for urgent cases.

5.4 — Penalty for activating stop:
      [x] Confirmed — no penalty applies
      ANNOTATION (reconstructed): referendum, initiative, and litigation are
      protected civic and legal processes; no lawful penalty attaches to
      good-faith use. This is a structural reading, not an Assembly assurance —
      and the §8.5 case shows the path can be the target of unlawful private
      interference even where no lawful penalty exists.

5.5 — Stop-path independence verification:
      [x] Yes — explain how: all three primary paths operate without the
      Assembly's cooperation. Referendum and initiative are voter-driven and
      administered by the Secretary of State and county boards; judicial review
      is exercised by an independent branch. Additional independent paths
      reinforce these: regular elections (the entire House every two years, the
      Senate on staggered four-year terms); the gubernatorial veto (a separately
      elected executive; the Assembly overrides only by three-fifths);
      constitutional term limits (forced rotation of membership); and federal
      supremacy (the U.S. Constitution and Congress displace conflicting state
      law).

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged
      ANNOTATION: third-party convention — the Assembly has not acknowledged the
      SCBP-08 civic-trigger process; this box is left unchecked.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): The Governor's veto; the Ohio Supreme Court (constitutional review); the electorate (citizen initiative, referendum, and recall; elections); the Ohio Constitution; the federal Constitution and courts (supremacy). Link: https://codes.ohio.gov/ohio-constitution/section-2.1 — "The legislative power of the state shall be vested in a general assembly consisting of a senate and house of representatives"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the gubernatorial veto, the Ohio Supreme Court, the electorate (the citizen initiative/referendum being the direct check - and its sabotage in HB 6 the §4.5 concern), and the constitutional/federal order. (Sources are the Ohio Constitution (esp. Art. II) and the legislative framework; agency-level coercion is handed off to those records; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight the citizen referendum/initiative as the most direct popular check; the record records its protection as critical.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under this authority):
      1. The Legislative Service Commission (LSC), the Clerks of the House and
         Senate, and committee and personal legislative staff. They draft,
         analyze, record, codify, and publish the Assembly's legislative
         process; their outputs are operationalized as the Assembly's own.
         Compensation structure: [x] Flat fee per action — ANNOTATION: more
         precisely, salaried State employees (flat salary), not action-tied or
         revenue-share. No revenue-share or outcome-tied compensation is
         identified, which would otherwise be an R03/R66 capture signal.

6.2 — Type 2 dependencies (independent authorities with a structural
      relationship):
      1. The Governor and the executive agencies (Department of Public Safety/
         State Highway Patrol, Department of Rehabilitation and Correction,
         Bureau of Motor Vehicles, Department of Taxation, and the regulatory
         boards). Relationship: separation of powers. Downstream — they
         operationalize and enforce the Assembly's statutes and depend on its
         appropriations. Upstream — the Governor proposes the executive budget
         and may veto or line-item-veto legislation. Recorded as
         `SCBP-REG-0040-OHGOV` and per-agency records.
      2. The judiciary (the Supreme Court of Ohio and the state and federal
         courts). Relationship: independent adjudication of statutory validity
         and enforcement. Both upstream (validity rulings bind the Assembly) and
         downstream (the courts apply enacted statutes).
      3. The federal government (the U.S. Constitution and Congress).
         Relationship: upstream — the outer limit of the Assembly's authority;
         federal law preempts conflicting state statute.
      4. The Ohio Redistricting Commission. Relationship: a constitutionally
         created body that now holds the state-legislative districting function
         formerly exercised by the Assembly; it determines the districts on
         which the Assembly's membership rests. Each of these is a candidate for
         (or already has) its own Mechanism Record.

6.3 — Type 3 dependencies (infrastructure whose failure would compromise stop
      paths or auditability):
      1. The Secretary of State and the 88 county boards of elections. If they
         could not function, elections, referendum, and initiative — the primary
         stop paths in §5 — could not be activated.
      2. The public legislative-record and codified-Revised-Code publication
         system (maintained largely by the LSC). If legislative records, votes,
         and the codified statutes were not published or accessible, independent
         auditability of what the Assembly has enacted would be compromised.

6.4 — Capture risk identification:
      [x] Yes — identify and describe the structural risk:
      Two distinct risks. (a) Self-appropriation: the Assembly enacts the budget
      that funds itself (≈100% State General Revenue Fund); the appropriating and
      appropriated roles are held by the same body. (b) Lobbying and concealed-
      money capture of leadership: a state legislature is a high-value capture
      target, and Ohio has the paradigm documented case — the HB6 scheme, in
      which a concealed flow of corporate money was used to install leadership
      and procure legislation (see §8.5). Ohio's lobbying and campaign-finance
      disclosure and the Joint Legislative Ethics Committee are the standing
      countermeasures; the HB6 case shows they did not prevent the capture and
      it was exposed by federal investigation.

6.5 — Reversibility-affecting dependencies:
      Long-duration commitments enacted by the Assembly (state bonded debt,
      multi-decade tax credits/abatements, long subsidy programs, and referred
      constitutional amendments — see §4.4) extend obligations beyond a single
      term and reduce the practical reversibility of the commitments made.

6.6 — Coordination disclosures:
      No coordination is identified that would merge the Assembly with another
      authority into a single shared system under R55/R59. Its relationships with
      the executive and judiciary are constitutional separation, not coordination
      that defeats containment.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: third-party convention — the producer cannot assert
      completeness on the Assembly's behalf. The dependencies above are those
      identifiable from public sources.

6.8 — External authority operationalization (R72):
      None identified at the legislative scope. The Assembly does not
      operationalize an external decision-maker's outputs as its own; its
      enactments are its own acts. (Where executive agencies operationalize
      external vendors or determinations, that belongs in the relevant agency
      record, not here.)
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): The electorate (the mandate); the executive agencies (Type 2) that operationalize statute; the courts (adjudication); the Ohio Constitution; state revenue. Link: https://codes.ohio.gov/ohio-constitution/section-2.1 — "The legislative power of the state shall be vested in a general assembly consisting of a senate and house of representatives"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: the electoral mandate, the executive agencies and courts that operationalize and adjudicate its enactments, the constitutional order, and state revenue. (Sources are the Ohio Constitution (esp. Art. II) and the legislative framework; agency-level coercion is handed off to those records; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the Assembly depends on the executive to enforce what it enacts; the record records that Type 2 dependency.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      Observable legislative inputs and outputs include: recorded roll-call
      votes on bills and resolutions; bill sponsorship; committee assignments
      and committee action; the chamber journals; the biennial appropriations
      act and its line items; district population data used in apportionment;
      lobbying and campaign-finance filings; and public-testimony records.
      Publication status (reconstructed from public practice):
      - Aggregate publication: Y (bills, votes, and the codified Revised Code
        are published via the LSC and the Assembly's site).
      - Individual publication: Y (recorded roll-call votes are attributable to
        members).
      - Methodology publication: partial — the formal legislative process is
        documented; the internal basis for prioritization, calendar control, and
        conference-committee deals is not fully published (see §7.2).

7.2 — Indirect signals:
      Leadership control — the Speaker of the House and the President of the
      Senate over committee referral, the calendar, and whether a bill reaches a
      floor vote — materially influences which legislation advances. Conference
      committees that harmonize the chambers' versions often deliberate behind
      closed doors (the FY2026–2027 budget conference report was released to the
      public less than a day before the vote). Lobbying activity and caucus
      dynamics influence outcomes without appearing in any formal metric.

7.3 — Algorithmic decision systems:
      [x] No.
      ANNOTATION: districting (now performed by the Ohio Redistricting
      Commission) uses mapping software, but the decisions are made by people,
      not by an automated decision system. The Assembly operates no algorithmic
      decision system.

7.4 — Outcome-versus-declaration check:
      [ ] Committed
      ANNOTATION: third-party convention — no R79/R80 outcome-versus-declaration
      process is asserted on the Assembly's behalf.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): Enacted statutes and the budget; recorded votes; committee records; fiscal analyses; the legislative record (Ohio Open Meetings/Sunshine laws). Link: https://codes.ohio.gov/ohio-revised-code/section-121.22 — "All meetings of any public body are declared to be public meetings open to the public at all times."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping outputs are enacted statutes, the budget, recorded votes, committee records, and fiscal analyses - the legislative record is public under Ohio's open-government laws. (Sources are the Ohio Constitution (esp. Art. II) and the legislative framework; agency-level coercion is handed off to those records; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note lawmaking process (e.g., suspension of deliberation) is itself a measurable signal; the record records it in §4.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      External and statutory rather than internal-automatic. Open-meetings and
      public-records law expose the Assembly's actions; the press and the
      electorate monitor scope. No independent automatic drift-monitoring
      mechanism specific to the Assembly is identified.

8.2 — Capture risk monitoring:
      The Joint Legislative Ethics Committee and Ohio's lobbying and campaign-
      finance disclosure regime; the Auditor of State; and federal law
      enforcement (which jurisdiction proved decisive in §8.5). No standing
      structural capture-monitoring mechanism prevented the HB6 capture.

8.3 — Audit interfaces:
      - Published proactively: bills, recorded roll-call votes, the codified
        Revised Code, the journals, committee schedules; floor and committee
        proceedings are broadcast (the Ohio Channel) and archived.
      - Available on request: records under the Ohio Public Records Act.
      - Restricted: caucus deliberations and recognized legal exemptions (e.g.,
        attorney-client privilege); specifics UNKNOWN.

8.4 — Adversarial exposure (R81):
      An external party can substantially evaluate the Assembly's scope, its
      enactments, its votes, and its budget from public sources — as this record
      demonstrates. Gaps: conference-committee deliberations, the internal basis
      for leadership agenda-setting (§7.2), and concealed-money influence (which
      in the HB6 case surfaced only through a federal investigation, not through
      standing disclosure).

8.5 — Known structural failure modes:
      - HB6 / Householder racketeering (adjudicated). Former Speaker of the Ohio
        House Larry Householder was convicted by a federal jury on March 9, 2023
        of racketeering conspiracy and sentenced on June 29, 2023 to 20 years in
        federal prison. Trial evidence established that roughly $60 million from
        FirstEnergy was routed through a concealed-money entity (Generation Now)
        to elect allied members, install Householder as Speaker, enact House
        Bill 6 (a roughly $1.3 billion nuclear and coal subsidy), and then fund
        a campaign to defeat the citizen referendum to repeal it. The lobbyist
        and former Ohio Republican Party chair Matt Borges was also convicted
        and sentenced to five years. ANNOTATION (legal precision): this conduct
        and these convictions are attributed to the individuals, not to the
        Assembly as an institution. The structural relevance is threefold and
        unusually complete — it is a documented instance of the capture channel
        (§6.4), the agency-impairment channel (§4.2, legislation procured and
        rushed), and the communicative-suppression channel (§4.5/§5, the funded
        sabotage of the referendum stop path) operating together.
      - Passage under suspension / compressed process. The three-considerations
        rule (Article II §15(C)) can be suspended by two-thirds; major bills are
        at times enacted rapidly. The FY2026–2027 budget (H.B. 96) conference
        report was released under 24 hours before a committee vote held around
        1 a.m. This is the §4.2 agency-impairment channel in operation.
      - Redistricting non-compliance (adjudicated). The Supreme Court of Ohio
        repeatedly held the 2021–2022 state legislative and congressional maps
        to be unconstitutional partisan gerrymanders. This is the §4.7
        representation-asymmetry channel; districting now sits with the Ohio
        Redistricting Commission (§6.2).
      - Self-appropriation. The Assembly adopts the budget that funds itself
        (§6.4).

8.6 — Trade-secret / confidentiality declarations:
      No trade-secret claim applies to a public legislative body. Restrictions
      are limited to recognized legal exemptions (e.g., privilege) and caucus
      deliberation. The R67 auditability floor is substantially met for a
      legislative body: scope, effect, enactments, dependencies, and stop paths
      are publicly evaluable.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): The Governor; the Ohio Supreme Court; the electorate (and the citizen initiative/referendum); the press; the Ohio Auditor. Link: https://codes.ohio.gov/ohio-constitution/section-2.16 — "If three-fifths of the members elected to the house of origin vote to repass the bill"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from the Governor, the Ohio Supreme Court, the electorate and direct-democracy mechanisms, the press, and state audit - inter-branch and direct-democracy checks. (Sources are the Ohio Constitution (esp. Art. II) and the legislative framework; agency-level coercion is handed off to those records; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note direct democracy (initiative/referendum) is the citizens' distinctive check on the legislature; the record records it.
```

---

## SECTION 9 — How does it end?

ANNOTATION: a constitution-created legislature is not "dismantled" the way an operational program is; it is reconstituted, reduced, or redefined through constitutional amendment, which requires voter approval. Restructuring of its authority has been demonstrated in practice (see §9.7).

```
9.1 — Estimated dismantling time:
      For a structural change to the Assembly (size, powers, term limits,
      districting role, or abolition): approximately 6–18 months, governed by
      the constitutional-amendment cycle — placement on the ballot (by a
      three-fifths legislative referral or by initiative petition), the election
      date, and the effective date. ANNOTATION: estimated, tied to election
      timing, not verified as a single rehearsed figure.

9.2 — Dismantling process:
      A constitutional amendment is proposed (by a three-fifths vote of each
      house or by citizen initiative petition at the 10% threshold), validated
      by the Secretary of State and county boards, placed on the statewide
      ballot, and, if approved by the voters, takes effect per its terms.
      Members' authority ends or changes accordingly; staff and records
      transition under the amendment's terms.

9.3 — Entrenchment factors:
      Incumbency advantage; the Assembly's partial control over whether it refers
      a structural question to the ballot; district lines that can insulate
      membership from electoral turnover. These are offset by the independent
      citizen-initiative route, which does not require the Assembly's consent.

9.4 — Data disposition:
      - Personal data: minimal; the Assembly holds legislative records, not
        individualized dossiers.
      - Institutional records: the journals, recorded votes, and the codified
        Revised Code are public records, retained under Ohio records-retention
        law.
      - Derived outputs: enacted statutes would be repealed or superseded per the
        amendment's terms; downstream reliance is addressed in §9.5.
      - Audit logs: session, committee, and voting records are public and
        retained.

9.5 — Downstream effect reversibility:
      Statutes enacted by the Assembly are operationalized by executive agencies
      and relied upon by the courts and the public. On repeal or structural
      change, enforcement under a repealed statute ceases prospectively;
      long-duration fiscal and constitutional commitments (§4.4, §6.5) are the
      least reversible downstream effects.

9.6 — Replacement feasibility:
      The legislative function can be reconstituted (e.g., altered chamber size,
      term limits, or districting rules) without destabilizing services beyond
      its scope, because enforcement and service delivery sit with the executive
      and continue under existing statutes. The structural barrier is the
      constitutional-amendment requirement, which the citizen-initiative route
      addresses.

9.7 — Reversibility verification:
      Demonstrated. Ohio voters have repeatedly restructured the Assembly's
      authority by constitutional amendment — the 2015 reform (and the 2018
      congressional reform) removed state-legislative districting from the
      Assembly's sole control and assigned it to the Ohio Redistricting
      Commission, and voter-adopted term limits (1992) demonstrably force
      rotation of the membership. These are real-world demonstrations that
      structural change to this authority is achievable, not merely theoretical.
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): The Ohio Constitution (a legislature persists; members are term-bounded - House two-year, Senate four-year - and re-authorized by election); constitutional amendment for structural change; no sunset. Link: https://codes.ohio.gov/ohio-constitution/section-2.2 — "No person shall hold the office of State Senator for a period of longer than two successive terms of four years."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: A legislature does not "end" in the ordinary sense; members are term-bounded and re-authorized by election, and structural change requires constitutional amendment. (Sources are the Ohio Constitution (esp. Art. II) and the legislative framework; agency-level coercion is handed off to those records; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat elections as the operative turnover lever and constitutional amendment as the structural one.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       The people of the State of Ohio, through the Ohio Constitution (Article
       II), under popular sovereignty. Statehood 1803; current organic document
       the Ohio Constitution of 1851, as amended.

10.2 — Date of current authorization:
       Legislative power vested by the 1851 Constitution; institution dating to
       statehood (first General Assembly convened March 1, 1803). The 136th
       General Assembly convened in January 2025 (House members elected November
       2024; the Senate on staggered four-year terms).

10.3 — Authorization expiration date:
       2027-01-04 (approximate) — the expiration of the current House electoral
       mandate, when the 137th General Assembly convenes in early January 2027.
       ANNOTATION: the *institution* is constitution-perpetual and has no
       expiration date; only the electoral mandate of the sitting membership
       expires — the House (the more frequent check) every two years, the Senate
       on staggered four-year terms. The absence of institutional expiration is
       itself a structural finding under R28 (Expiration Default) and R61
       (Anti-Entrenchment): the body persists absent affirmative voter action to
       change it.

10.4 — Renewal interval:
       2 years. ANNOTATION: the entire House and roughly half the Senate stand
       for election every two years; this is the most frequent electoral check
       and the closest analog to renewal for an elected legislature. Within
       SCBP-09 §V bounds (1–10 years), and consistent with the §V recommendation
       of 1–2 years for a high-coercion mechanism — a statewide criminal-
       lawmaking body qualifies.

10.5 — Renewal evidence declaration:
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: third-party convention — no renewal-evidence commitments are
       asserted on the Assembly's behalf. For an elected body, the practical
       analog is the electorate's judgment at the biennial election.

10.6 — Necessity-decay acknowledgment:
       [ ] Acknowledged
       ANNOTATION: third-party convention — not asserted on the Assembly's
       behalf.

10.7 — Aggregate trigger threshold:
       Number of triggers: 25
       Within window of: 90 days
       ANNOTATION (reconstructed): at a non-consenting population of ~11,799,448
       (§2.3), SCBP-09 §II sets the band at 25–250 triggers in 90 days. 25 is
       declared at the floor of the band to give the very large, weak-exit
       resident population meaningful access to aggregate review. This is the
       producer's reconstruction, not an Assembly declaration; contestability
       low.

10.8 — Aggregate threshold justification:
       The non-consenting resident population is very large and its structural
       exit option is weak (leaving the State is costly, and residents are bound
       by statute regardless of how or whether they voted). A threshold at the
       floor of the permitted band preserves practical access to aggregate
       review while remaining within bounds.

10.9 — Response time window:
       Days from a witness report filing to required public response: 30
       ANNOTATION (reconstructed): the SCBP-09 §III default of 30 days is
       adopted; within the 7–90 day bounds.

10.10 — Response window justification:
        Not required (30 days is the default, not longer).
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

ANNOTATION: third-party convention — the items below describe current public practice, reconstructed from public sources; they are not publication commitments asserted on the Assembly's behalf.

```
11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly  [ ] Annually  [x] Other: ongoing, per
       legislative session and statutory records practice.
       Content commitments (current practice, not a commitment):
       [x] Operating expenditures (high-level) — via the public State budget.
       [x] Renewal status — via the public election calendar.
       [x] Stop events — referendum, initiative, and litigation are matters of
           public record through the Secretary of State and the courts.
       [x] Structural dependency status — discernible from public records.
       [ ] Other.

11.2 — Threshold change log:
       Not applicable as an Assembly commitment (third-party record). The
       Assembly publishes statutory changes through the codified Revised Code
       and the legislative record.

11.3 — Interpretation change log:
       Not asserted on the Assembly's behalf. Reinterpretations of scope would
       surface through enacted legislation and the public record.

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION: not asserted on the Assembly's behalf; elections and their
       administration are nonetheless public.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: registry-side commitment; not asserted on the Assembly's
       behalf in this third-party record.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

ANNOTATION: third-party convention — these are first-person assertions only the authority filing about itself can make. In this `PUBLIC SOURCES ONLY` record all five boxes are left unchecked and the corresponding YAML flags are `false`.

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
Submitted by (full name): Registry custodian filing (per filing plan
  SCBP-REG-0041-OHGA). Record content produced by AI from public sources.
Role / position within or relationship to the authority: Third party; no
  relationship to the Ohio General Assembly. Not filed by or on behalf of the
  authority.
Date: 2026-06-10
Contact for follow-up (email or other): UNKNOWN (per registry records).
```

*Public record line: Registered as a third-party / public-sources Mechanism Record. Not confirmed by the Ohio General Assembly.*

---

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party from publicly available information and has not been confirmed by the Ohio General Assembly. All thresholds, stop paths, and justifications are structural reconstructions by the producer (`produced_by: ai`), not commitments by the authority.

*Bounded Power Framework — Mechanism Record · `SCBP-REG-0041-OHGA` · v1 · snapshot 2026-06-10*
