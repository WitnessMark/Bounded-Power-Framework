---
mechanism_id: SCBP-REG-0034
mechanism_name: "Cleveland-Cuyahoga County Port Authority"
authority_acronym: "Port of Cleveland"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - economic
  - government
authority_classification: both
country: US
region: OH
subregion: Cuyahoga County
primary_postal_code: 44113
primary_address: "1100 West 9th Street, Suite 300, Cleveland, OH 44113"
primary_url: "https://www.portofcleveland.com"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: 1968-01-04
expiration_date: UNKNOWN
renewal_interval_years: 5
funding_types:
  - local_government_mandatory
  - self_funded_fee_for_service
  - federal_government_discretionary
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - residents_of_geographic_area
  - regulated_industry
  - general_public
  - non_consenting_third_parties
affected_population_estimate: 1250000
non_consenting_population_estimate: 1250000
entity_size: medium
geographic_specificity: single_county
geographic_reach: "Cuyahoga County, Ohio for the property-tax levy, governance, and political-subdivision boundary; maritime operations at Cleveland Harbor and the lower Cuyahoga River on Lake Erie; development-finance issuance reaches projects across Cuyahoga County and, by statute, beyond"
aggregate_threshold_count: 25
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - ecological_damage
  - generational_binding
  - bodily_harm_indirect
algorithmic_decision_systems_used: false
dependency_count_type1: 4
dependency_count_type2: 6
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
> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party from publicly available information and has **not** been confirmed by the authority it describes. `filed_by: third_party`, `produced_by: ai`. Every §4 harm threshold, every stop path, and every justification below is a reconstruction from public sources, not a commitment the authority has made. The §12 honesty assertions are left unchecked because only the authority filing about itself can make them.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

---

# Mechanism Record — Cleveland-Cuyahoga County Port Authority

*Bounded Power Framework — Structural Disclosure Form (v1.0). Record SCBP-REG-0034.*

---

## SECTION 1 — What is this authority?

> ANNOTATION (scoping): This record treats the Cleveland-Cuyahoga County Port Authority as a single bounded mechanism — one board, one budget, one statutory basis (Ohio Revised Code Chapter 4582), one set of stop paths. The Authority operates two business lines: (1) **maritime operations** and (2) **development-finance operations**. A reviewer could legitimately request a two-instrument decomposition (one Mechanism Record for maritime operations, one for development finance), since the two lines have different affected populations and different harm profiles. The combined read was chosen because the coercive instruments that reach non-consenting parties (eminent domain, the property-tax levy) sit at the Authority level rather than in either line, and because the Authority reports as a single enterprise fund. If decomposed, this record (SCBP-REG-0034) would anchor to the Authority-level/maritime core and a sibling development-finance record would carry the literal `NNNN` placeholder for the custodian to assign.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      Port of Cleveland (legal name: Cleveland-Cuyahoga County Port Authority;
      a body corporate and politic and an independent political subdivision of
      the State of Ohio).

1.2 — Functional description:
      The Authority does the following:
      - Owns and manages port real property along Cleveland Harbor and the lower
        Cuyahoga River (international docks, a bulk cargo terminal, warehouses,
        and related land), and leases or concessions these facilities to terminal
        operators who handle cargo.
      - Sets, charges, and alters rents, rates, fees, and tolls for use of its
        facilities, and adopts and enforces rules governing conduct on its
        property.
      - Issues revenue bonds and notes as a conduit for economic-development
        projects (private, non-profit, and governmental borrowers), principally
        through a Common Bond Fund Program and stand-alone issuances. Since 1993
        it reports having provided over $5.4 billion in financing for close to
        200 projects. In 2025 it issued a single-month record of $255 million
        (July) and reported a record financing year.
      - Levies a voter-approved county-wide property tax (currently 0.13 mills)
        on all taxable property in Cuyahoga County, generating roughly $2.8-3.0
        million per year (reported as approximately 27% of the agency's operating
        budget).
      - Exercises the right of eminent domain to appropriate land and property
        interests necessary for an authorized purpose (ORC 4582.31(17), via the
        ORC 163.01-163.22 appropriation procedure), conditioned on funds equal to
        the appraised value being available.
      - Manages maritime infrastructure including dredging of the Cuyahoga River
        navigation channel and operation of dredged-sediment disposal.
      What it does NOT do: it has no general police power, no power to arrest, and
      no power to detain persons or restrict personal movement. Its enforcement
      reach is over property, contracts, rates, and financing — not over persons.

1.3 — Authority classification:
     [x] Direct (issues binding directives): it can appropriate property by
         eminent domain, levy a mandatory tax, set enforceable facility rules,
         and bind pledged revenue streams through bond issuance.
     [x] Indirect — describe the form of indirect influence: through its
         development-finance function it selects which projects receive
         tax-advantaged conduit financing (sales/construction tax savings,
         capital-lease structures). That selection materially shapes which
         private and non-profit developments proceed, where, and on what terms.
         The financing decision is the Authority's; the development outcome is
         executed by others.
     [x] Both
     ANNOTATION: substantive answer is "both"; YAML authority_classification: both.

1.4 — Domain (select primary; mark others if applicable):
     [x] Government
     [x] Economic   (primary — economic development is the Authority's stated
         sole mission)
     [ ] Technology
     [x] Infrastructure
     [ ] Data / Information
     [ ] Education
     [ ] Healthcare
     [ ] Cultural / Religious
     [ ] Voluntary association
     [ ] Criminal Justice
     [ ] Standards-setting (technical / scientific / classification)
     [ ] Other (describe):
     ANNOTATION: primary domain in YAML set to "economic" with "government" as
     the additional genuine span; "Infrastructure" is marked here as a functional
     descriptor.

1.5 — Statutory or constitutional basis:
      - Ohio Revised Code Chapter 4582 (Port Authorities), including the joint
        city-county sub-chapter (ORC 4582.21-4582.59); powers enumerated at
        ORC 4582.31.
      - Ohio Constitution Article VIII, Sections 13 and 16 (economic-development
        financing authority referenced in port-authority bond trust agreements).
      - Created January 4, 1968 by agreement of the City of Cleveland and Cuyahoga
        County under the state enabling law (the state first authorized voter-
        approved port-authority tax levies in the 1950s).
      - Eminent-domain procedure: ORC 163.01-163.22.
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): ORC Ch. 4582 (port authority; a body corporate and politic / independent political subdivision); the Cleveland-Cuyahoga County Port Authority (joint city-county, formed 1968; 9-member board - 6 city, 3 county appointees); its powers - port real property and leasing, rates/fees/tolls, revenue-bond conduit financing (Common Bond Fund; since 1993 >$5.4B for ~200 projects), a voter-approved 0.13-mill county levy (~$2.8-3.0M/yr), eminent domain (ORC 4582.31(17) via ORC 163), and maritime infrastructure/dredging. Link: https://codes.ohio.gov/ohio-revised-code/section-4582.02 — "may create a port authority"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and the "both" classification verified against ORC Ch. 4582 and the Port's disclosures; direct = property/rates/levy/eminent domain/dredging, indirect = the economic-development financing conduit (R58). The 1968 joint-board structure, the >$5.4B / ~200-project financing record, and the 0.13-mill levy verified against public sources. (Sources are ORC Ch. 4582, the Port's public financial/levy disclosures, and the environmental-permit framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight the development-finance conduit (its dominant modern activity) as the defining function; the record records both the maritime and finance roles.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [x] General public (no opt-in required to be affected) — county-wide
         taxpayers; residents near maritime/dredging operations.
     [x] Residents of defined geographic area (specify): Cuyahoga County, Ohio.
     [x] Customers / voluntary service users — cargo shippers/terminal operators
         using port facilities; developers/borrowers using bond financing.
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [x] Regulated industry participants — borrowers and developers entering the
         Authority's conduit-financing and capital-lease structures.
     [ ] Criminal justice involved individuals
     [ ] Children / minors
     [ ] Vulnerable populations (specify):
     [ ] Future generations (long-duration environmental or financial impact)
         — see §4.4; long-dated bond/TIF obligations and lakefront/sediment
         disposition do reach future periods, recorded under §4.4 rather than
         checked here.
     [x] Non-consenting third parties (describe): all Cuyahoga County taxable-
         property owners pay the 0.13-mill levy without an individual opt-out;
         owners of property subject to an appropriation under ORC 163; residents
         exposed to externalities of dredging, sediment disposal, and harbor
         operations.

2.2 — Approximate number of people directly affected:
      Approximately 1,250,000 (Cuyahoga County population).
      ASSUMPTION: county population used as the directly-affected count because
      the levy and the political-subdivision boundary are county-wide. The
      voluntary sub-population (developers/borrowers and cargo customers) is far
      smaller — on the order of a few hundred active borrowers historically and a
      small number of terminal operators — and is recorded separately because,
      per SCBP-09 §II, the §10.7 threshold range is set by the non-consenting
      figure in §2.3, not by this broader count.

2.3 — Of the affected population, what number/proportion are non-consenting:
      Approximately 1,250,000 — effectively the entire county population for the
      mandatory levy and for exposure to appropriation and harbor/dredging
      externalities. Property owners and renters cannot opt out of the county-wide
      tax; owners in an appropriation's path cannot decline the proceeding (they
      may contest valuation and necessity in court).
      ANNOTATION: an alternative, narrower non-consenting count is the number of
      taxable parcels / property owners (on the order of several hundred thousand),
      which would fall in the SCBP-09 §II "100,000-1,000,000" band. The declared
      §10.7 value (25 in 90 days) is valid in BOTH that band (max 50) and the
      "1,000,000-100,000,000" band (min 25), so the threshold is in-bounds under
      either reading.

2.4 — Vulnerable population specifics:
      [ ] Children (under age of majority)
      [ ] Patients during medical care
      [ ] Detained or confined persons
      [ ] Persons in coercive economic relationships (e.g., employees where the
          authority is the employer)
      [ ] Persons unable to advocate for themselves due to disability,
          incapacity, or circumstance
      None of the listed vulnerable-population categories is a defined operating
      population of this authority. Property owners facing appropriation are not
      a listed category but are addressed under §4.2 (agency impairment).
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): All taxable property in Cuyahoga County (the county-wide levy); port tenants and users; parties to eminent-domain appropriations; financing beneficiaries; the record's affected/non-consenting estimates. Link: https://case.edu/ech/articles/c/cleveland-cuyahoga-county-port-authority — "the city and county agreed to create a joint port authority"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The county-wide 0.13-mill levy makes all county property owners affected; port tenants/users and parties to appropriations are also reached, with eminent-domain targets the most acutely affected (non-consensual). The figure anchors the §10.7 threshold range. (Sources are ORC Ch. 4582, the Port's public financial/levy disclosures, and the environmental-permit framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could scope to direct port users and appropriation targets rather than all county property owners; the record uses the levy-payer population as the broad anchor.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      Geographic specificity (select one):
      [ ] Single municipality (specify):
      [ ] Multi-municipality (specify each):
      [x] Single county/parish: Cuyahoga County, Ohio (taxing power, governance,
          political-subdivision boundary; maritime facilities at Cleveland Harbor
          and the lower Cuyahoga River).
      [ ] Multi-county (specify each):
      [ ] Single state/province:
      [ ] Multi-state/multi-province (specify):
      [ ] Single nation (specify):
      [ ] Multi-national (specify):
      [ ] Global, with acknowledgment of jurisdictional limits
      ANNOTATION: the levy and political-subdivision boundary are county-bounded.
      Development-finance issuance is reported as reaching projects "across
      Cuyahoga County and beyond"; under ORC 4582 a port authority may finance
      eligible projects outside its home county. This record declares the
      coercive/taxing boundary as the geographic specificity (single_county) and
      flags the broader financing reach here rather than overstating the boundary.

3.2 — Coercive ceiling:
      The strongest actions this authority can take, with limits:
      - Eminent domain: may appropriate land, rights-of-way, easements,
        franchises, and other property necessary for an authorized purpose
        (ORC 4582.31(17)), only via the ORC 163 court procedure and only if funds
        equal to the appraised value are available. May NOT take or disturb
        property/facilities of another political subdivision, public utility,
        cable operator, or common carrier that are necessary to that entity's
        operation without restoration/relocation/duplication provision.
      - Property tax levy: a voter-approved county-wide property tax, currently
        0.13 mills, on a 5-year renewable term. The founding authorization caps
        the rate at 0.55 mills without a further vote; a higher rate (0.67 mills
        was placed on the ballot in 2012 and 2013) requires voter approval and
        has not passed.
      - Revenue bonds/notes: may issue conduit revenue bonds and notes; most are
        no-commitment debt payable solely from pledged third-party sources and not
        recorded on the Authority's books. Net Authority indebtedness may never
        exceed 2% of the total assessed value of property within the territory
        (ORC 4582.31). Exceptions where the Authority is itself obligated include
        the Common Bond Fund reserve system and the Cleveland Bulk Terminal
        facility financings.
      - Rates/rules: may set and alter rents, rates, fees, and tolls for its
        facilities and adopt enforceable rules governing conduct on its property
        (violation of a posted rule is the ceiling of that enforcement; no arrest
        or detention power).
      The Authority cannot fine, arrest, detain, or restrict the movement of
      persons.

3.3 — Resource ceiling:
      Maximum operating budget: ASSUMPTION: on the order of $10-11 million per
      year, inferred from the reported levy ($2.8-3.0M) being approximately 27%
      of the agency budget. The exact appropriations figure is UNKNOWN from the
      public sources reviewed.
      Maximum staff (FTE): UNKNOWN. The Authority is a small-staff agency;
      a precise FTE count was not established from public sources.
      Maximum data systems and data volume: financial, bond-administration, and
      property/lease records. The Authority is not a large holder of personal
      data on individuals. Statutory debt ceiling: net indebtedness capped at 2%
      of total assessed property value in the territory (ORC 4582.31).

3.4 — Explicit exclusions — what this authority may NOT do:
      [x] Geographic exclusions: the levy and political-subdivision powers do not
          extend beyond Cuyahoga County.
      [x] Action exclusions: no police power; no arrest, detention, or restriction
          of personal movement; no taking of another subdivision's/utility's
          essential property without restoration provision (ORC 4582.31); no
          appropriation without funds equal to appraised value available.
      [x] Data exclusions: ANNOTATION (reconstructed): no public-source basis was
          found for a declared limit on data collection/retention/sharing. Stated
          as a gap, not as a commitment.
      [x] Procedural exclusions: ANNOTATION (reconstructed): the framework would
          look here for a pre-commitment against compensation structures tied to
          financing volume (R66 anti-proxy). No such public exclusion was found;
          recorded as a §6.4 capture-risk item rather than as an exclusion.
      [ ] Temporal exclusions:
      [ ] Other exclusions:

3.5 — Indirect influence boundaries:
      The Authority's development-finance outputs are decisions that materially
      shape decisions made by others:
      - Output: approval/denial and structuring of conduit bond financing and
        capital-lease arrangements. Who uses it: developers, non-profits, and
        governmental borrowers; the projects that receive financing proceed on
        more favorable terms (sales- and construction-tax savings, gap closing).
        What decision it shapes: whether and how a given real-estate or
        infrastructure project is built, and where capital is directed.
      - Output: the Community Investment Fund (reported as reinvesting 10% of
        development-finance revenues into neighborhood and workforce programs).
        Who uses it: recipient neighborhood/workforce programs. What it shapes:
        which community programs receive funding.

3.6 — Anti-proxy declaration:
      ANNOTATION (reconstructed): no public-source declaration was found in which
      the Authority commits not to use proxies or substitutes to achieve effects
      outside its scope. The framework-relevant proxy concern for this authority
      is compensation or fee structures that scale with financing volume; this is
      recorded as a capture risk in §6.4. Stated as a gap, not as a commitment.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): ORC Ch. 4582 (own/lease port property; set rates/fees/tolls/rules; issue conduit revenue bonds (borrowers repay; limited-obligation); levy a voter-approved property tax; appropriate property by eminent domain under 4582.31(17) via ORC 163, conditioned on appraised-value funds; dredge and manage sediment). Link: https://codes.ohio.gov/ohio-revised-code/section-4582.02 — "may create a port authority"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is twofold: the governmental powers (a voter-approved property tax and eminent domain via the ORC 163 procedure) and the economic-development financing power (limited-obligation conduit bonds the borrowers repay). It does not adjudicate; its bond program does not pledge the Port's general credit. (Sources are ORC Ch. 4582, the Port's public financial/levy disclosures, and the environmental-permit framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could distinguish the eminent-domain/taxing ceiling from the (lower-coercion) conduit-finance ceiling; the record records both.
```

---

## SECTION 4 — What harms can it cause?

> Reconstructed thresholds below are **candidates** proposed from public sources, not values the authority has declared (`produced_by: ai`).

```
4.1 — Bodily harm threshold:
      Threshold (measurable condition that triggers review):
      [x] Not applicable (direct) — justification: the Authority holds no police,
          arrest, or detention power and has no direct physical-contact authority
          over persons. Direct bodily harm is outside its action set.
      Indirect pathway (recorded as bodily_harm_indirect): the Authority owns and
      leases active industrial maritime sites and manages dredging and
      dredged-sediment disposal. Candidate measurable threshold: a rolling 12-month
      rate of OSHA-recordable injuries, or of contaminant exceedances in the
      Authority's water/sediment monitoring at disposal sites, exceeding the
      relevant peer/permit benchmark, triggers a stop review. ANNOTATION:
      facility-level safety data sits primarily with terminal-operator lessees;
      attribution to the Authority is partial (see §6.1).

4.2 — Agency impairment threshold:
      Threshold: candidate — any eminent-domain appropriation that displaces an
      occupied residence or operating business, or any pattern of more than a de
      minimis number of appropriations in a rolling 12-month period, triggers a
      stop review of necessity and of the funds-equal-to-appraised-value
      condition. The court process under ORC 163 is the affected party's existing
      contest channel; this threshold is the framework overlay on top of it.
      [ ] Not applicable — justification:

4.3 — Ecological damage threshold:
      Reversible sub-threshold cost (measurable condition that triggers stop
      review): candidate — a permit exceedance, an unauthorized sediment or
      dredge-spoil release, or a water-quality monitoring result above the
      applicable Ohio EPA / U.S. EPA limit at a disposal or harbor site, triggers
      a stop review of the implicated operation.
      [ ] Not applicable — justification:

      Irreversible ecological floor (R82):
      [x] None — basis: the Authority's authorized activities (channel dredging,
          managed sediment disposal, dock operation) operate within a federal/
          state environmental permitting regime and are not, on the public record
          reviewed, a pathway toward a defined irreversible threshold (species
          extinction, climate tipping point, aquifer/living-soil loss, persistent-
          toxin accumulation). ANNOTATION: legacy Cuyahoga River / Lake Erie
          sediment contamination predates and exceeds this authority; the
          Authority's dredging role interacts with, but is not the controlling
          authority over, that legacy condition.
      [ ] One or more identified — list each, with the stop or reversibility path:

4.4 — Generational binding threshold:
      Threshold: candidate — issuance of any obligation that the Authority is
      itself committed to repay (Common Bond Fund reserve exposure; Cleveland Bulk
      Terminal financings) with a maturity beyond a defined horizon, or
      participation in a tax-increment-financing district that pledges incremental
      revenue for multiple decades, triggers a stop review against the
      necessity-decay standard (R62). Most conduit issuances are no-commitment
      debt that does not bind the Authority or the public's general revenue;
      those are excluded from this threshold.
      [ ] Not applicable — justification:

4.5 — Communicative suppression threshold:
      Threshold:
      [x] Not applicable — justification: the Authority does not suppress,
          distort, or monopolize information that others need to protect
          themselves or participate. It is a subject of public-records law, not a
          gatekeeper of public information.

4.6 — Informational sovereignty threshold:
      Threshold:
      [x] Not applicable — justification: the Authority does not maintain a
          permanent or indefinite informational index of individuals. Its records
          are financial, property, and bond-administration records, not
          person-level indexing.

4.7 — Additional harm thresholds (any harm category not covered above):
      Category name: Fiscal-displacement / opportunity-cost harm to non-consenting
      taxpayers.
      Threshold: candidate — if the levy ceases to be matched by the leveraged
      state/federal grant ratio the Authority publicly relies on (reported at
      approximately 3:1), or if levy proceeds are redirected away from the
      maritime/environmental infrastructure purposes for which renewal was sought,
      a stop review is triggered. This makes the public justification for the
      mandatory levy testable.

4.8 — Threshold change-log commitment:
      [ ] Yes — committed
      [x] Cannot commit — explain: this is a third-party (`PUBLIC SOURCES ONLY`)
          record. The Authority has not made a threshold change-log commitment
          through this record; only the Authority filing about itself can commit
          under R08.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect (indirect) — pathway: documented indirect bodily-harm pathway (bodily_harm_indirect, per §4.1/§4.7); safeguard: independent stop paths declared in §5 — County electorate (levy defunding); Judicial halt of coercive acts; Creating subdivisions and state legislature (structural); none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — County electorate (levy defunding); Judicial halt of coercive acts; Creating subdivisions and state legislature (structural); none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — County electorate (levy defunding); Judicial halt of coercive acts; Creating subdivisions and state legislature (structural); none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] No effect — basis: §4.6 not applicable; no permanent indexing of individuals.
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4; safeguard: independent stop paths declared in §5 — County electorate (levy defunding); Judicial halt of coercive acts; Creating subdivisions and state legislature (structural); none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: generational-binding pathway (§4.4); safeguard: independent stop paths declared in §5 — County electorate (levy defunding); Judicial halt of coercive acts; Creating subdivisions and state legislature (structural); none may rely on an emergency/necessity exception (R83).

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption Rule), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): Eminent-domain displacement (the ORC 163 court process as the affected party's contest channel); dredging and dredged-sediment disposal with permit exceedances or unauthorized releases (Ohio EPA / U.S. EPA / U.S. Army Corps limits); pre-existing harbor-sediment contamination that predates and exceeds this authority. Link: https://codes.ohio.gov/ohio-revised-code/section-4582.02 — "may create a port authority"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates targeting excess - eminent-domain appropriations that displace residents/businesses (contested via ORC 163) and dredging/disposal permit exceedances or water-quality monitoring results above the applicable EPA limit. The conduit financing is limited-obligation, bounding the Port's own financial-risk harm. (Sources are ORC Ch. 4582, the Port's public financial/levy disclosures, and the environmental-permit framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the harbor's legacy sediment contamination predates the authority; the record records the Port's own activities (dredging, disposal, appropriation) as the in-scope pathways.
```

---

## SECTION 5 — What stops it?

> Reconstructed stop paths below are drawn from the Authority's external legal/structural environment, not from declarations by the Authority.

```
STOP PATH 1 — County electorate (levy defunding)
  Who can activate it: the registered voters of Cuyahoga County, via the
    countywide ballot administered by the Cuyahoga County Board of Elections.
  Trigger condition: threshold-based — non-renewal (majority vote against) of the
    0.13-mill operating levy at its 5-year renewal.
  What "stopped" means specifically: removal of the levy revenue (reported as
    roughly 27% of operating budget and the match for leveraged grants). This
    constrains operations and capital matching; it does not by itself dissolve the
    Authority or halt conduit financing.
  Independence justification: the electorate and the Board of Elections sit
    entirely outside the Authority's reporting structure; the Authority cannot
    override a levy result.
  Post-stop review process and timeline: at the next general election cycle the
    Authority may return a renewal or replacement levy to the ballot; in the
    interim it must operate without the proceeds.

STOP PATH 2 — Judicial halt of coercive acts
  Who can activate it: any property owner or party with standing, in the Cuyahoga
    County Court of Common Pleas (and on appeal), principally through the ORC 163
    appropriation procedure and through injunction actions.
  Trigger condition: both — a contested eminent-domain appropriation (necessity,
    funds-available, or valuation challenge) or an alleged action outside
    statutory authority.
  What "stopped" means specifically: a specific appropriation is denied or
    enjoined; a specific ultra vires action is halted. Operations continue except
    as to the enjoined act.
  Independence justification: the judiciary is structurally independent of the
    Authority and of the city/county executives that appoint its board.
  Post-stop review process and timeline: per the court's order and ordinary
    appellate timelines.

STOP PATH 3 — Creating subdivisions and state legislature (structural)
  Who can activate it: the City of Cleveland and Cuyahoga County (the subdivisions
    that created the joint authority and appoint its 9 directors), and the Ohio
    General Assembly (which can amend or repeal ORC 4582 enabling authority).
  Trigger condition: judgment-based — a decision by the creating subdivisions to
    restructure, withdraw from, or dissolve the joint authority, or state
    legislative action altering port-authority powers.
  What "stopped" means specifically: structural wind-down or curtailment of the
    Authority's powers; authorization to act lapses or narrows.
  Independence justification: the creating subdivisions and the legislature are
    distinct governmental bodies; neither is controlled by the Authority.
  Post-stop review process and timeline: per the interlocal agreement, ORC 4582,
    and the legislative process; a wind-down would follow §9.

STOP PATH 4 (additional) — Auditor of State financial oversight
  Who can activate it: the Ohio Auditor of State, through audit, special audit,
    and findings-for-recovery authority under ORC 117.
  Trigger condition: threshold/judgment-based — material findings, findings for
    recovery, or a declaration of unauditability.
  What "stopped" means specifically: compelled correction, recovery, or referral;
    a stop lever on financial misconduct rather than on operations generally.
  Independence justification: the Auditor of State is an independent statewide
    elected office; it reviewed and accepted the Authority's FY2024 audit.
  Post-stop review process and timeline: per ORC 117 procedures.

5.4 — Penalty for activating stop:
      [x] Confirmed — no penalty applies: contesting an appropriation in court,
          voting against the levy, and filing with the Auditor of State carry no
          framework-recognized penalty. ANNOTATION (reconstructed): asserted from
          the structure of these external channels, not from an Authority
          commitment.
      [ ] Exception claimed — describe specifically:

5.5 — Stop-path independence verification:
      [x] Yes — explain how: Stop Paths 1-4 are all activated by bodies external
          to the Authority (the electorate, the judiciary, the creating
          subdivisions/legislature, the Auditor of State). None requires the
          Authority's cooperation to function.
      [ ] No — this is a structural finding; explain remediation plan:
      ANNOTATION: Stop Path 1 is a defunding lever rather than a full-cessation
      lever; full dissolution runs through Stop Path 3. The independence holds,
      but the strongest single-step "halt everything" lever is Stop Path 3, which
      is the slowest.

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged
      Left unchecked: third-party record; the Authority has not acknowledged the
      civic-trigger/response commitment through this record.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): The courts (ORC 163 appropriation review and the appraised-value condition); Ohio EPA / U.S. EPA / U.S. Army Corps (dredging and disposal permits); the board; the electorate (the periodic levy renewal); the capital markets and bond ratings (for the conduit program). Link: https://case.edu/ech/articles/c/cleveland-cuyahoga-county-port-authority — "with the city appointing 6 directors and the county 3"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the courts (appropriation review), the environmental permitting agencies, the board, the voter-approved levy renewal, and the bond market/rating discipline on the conduit program - checks both governmental and market. (Sources are ORC Ch. 4582, the Port's public financial/levy disclosures, and the environmental-permit framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the levy renewal is the electorate's periodic check on the authority's existence; the record records it among the stops.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under this authority):
      1. Terminal operator(s) / stevedores operating the international docks and
         bulk terminal under lease/concession. What they do: handle cargo on the
         Authority's facilities — the maritime function the public experiences as
         "the port." Contractual relationship: facility lease/concession.
         Compensation structure: [x] Other — lease/concession (the operator pays
         the Authority for facility use; the Authority does not pay them per
         action).
      2. Cleveland-Europe Express liner-service operator. What they do: operate the
         scheduled container/break-bulk service marketed as the Authority's liner
         service. Relationship: service arrangement. Compensation: [x] Other —
         service/operating arrangement.
      3. Bond trustees / Common Bond Fund administration. What they do:
         operationalize the Authority's conduit financings (payment
         administration, reserve system). Relationship: trust agreements.
         Compensation: [x] Other — fees paid from financing structures.
      4. Dredging / sediment-disposal contractors. What they do: execute channel
         dredging and managed sediment disposal under the Authority's maritime-
         infrastructure role. Relationship: project contracts. Compensation:
         [x] Hourly / project-based.
      ANNOTATION: vendor identities for items 1-4 were not all confirmed to
         current contract by name from public sources; categories are stated where
         identity is unconfirmed, per step 6.5.

6.2 — Type 2 dependencies (independent authorities with a structural relationship):
      1. City of Cleveland — appoints 6 of 9 directors; co-creator. Upstream.
      2. Cuyahoga County — appoints 3 of 9 directors; co-creator; levy beneficiary
         jurisdiction. Upstream.
      3. Cuyahoga County Board of Elections / county electorate — administers the
         levy vote. Upstream (controls a funding source).
      4. U.S. Army Corps of Engineers — maintains the federal navigation channel
         that the port's maritime function depends on. Upstream.
      5. Ohio EPA / U.S. EPA — environmental permitting for dredging and disposal.
         Upstream.
      6. Ohio Auditor of State — audit acceptance and oversight under ORC 117.
         Upstream.
      Downstream: development-finance borrowers/developers depend on the
      Authority's issuance decisions (recorded under §3.5).

6.3 — Type 3 dependencies (infrastructure whose failure would compromise stop
      paths or auditability):
      1. Public financial-reporting / audit infrastructure (the Authority's
         accounting records and the Ohio Auditor of State audit process). If
         records were inaccessible or unauditable, Stop Path 4 and the §8
         auditability floor would be compromised.
      2. County election infrastructure (Board of Elections). If the levy could
         not be put to or counted at the ballot, Stop Path 1 (defunding lever)
         would be compromised.

6.4 — Capture risk identification:
      [ ] No
      [x] Yes — identify and describe the structural risk:
          - Revenue alignment with financing volume: operating health is reported
            to depend substantially on development-finance fee income, which scales
            with bond-issuance volume (the 2025 "record year" was driven by
            development financing). This creates a structural alignment between
            the Authority's operating continuity and the volume of financing it
            approves. Whether any single source exceeds the 33% operating-support
            line is UNKNOWN from public sources (funding_concentration_max_pct:
            UNKNOWN); the levy alone is reported at ~27%, and development-finance
            fees appear to be the largest single operating category.
          - Governance/personnel proximity: the board is appointed by the City of
            Cleveland and Cuyahoga County and is drawn substantially from the
            regional business/development community; the current President/CEO
            (effective October 15, 2025) came directly from the City
            of Cleveland's chief integrated-development role. This is recorded as a
            structural proximity between the Authority and the development interests
            it finances, for stakeholder attention — not as an evaluative finding.

6.5 — Reversibility-affecting dependencies:
      Outstanding Common Bond Fund reserve exposure and the Cleveland Bulk Terminal
      financings (obligations the Authority itself carries) would have to be
      satisfied or transferred before wind-down. Sunk maritime infrastructure
      (docks, terminal, disposal facility) and the USACE channel relationship would
      have to be reassigned. These extend the §9.1 timeline.

6.6 — Coordination disclosures:
      The Authority is associated with regional financing initiatives (e.g.,
      tax-increment-financing districts and a North Coast Waterfront Development
      Authority referenced in public reporting). ANNOTATION: whether any of these
      function as a single shared authority system with the Port Authority under
      R55/R59 was not established from public sources; flagged for verification.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      Left unchecked: third-party record; the Authority has not asserted dependency
      completeness through this record.

6.8 — External authority operationalization (R72):
      - External authority: bond-financing structures rely on borrower and
        trustee determinations; the affected public experiences "Port of Cleveland
        financing," while underwriting/credit decisions are made by borrowers,
        lenders, and trustees. Decision operationalized: the credit/repayment
        capacity decision. Affected party's ability to distinguish: limited — the
        Authority is the public-facing issuer of record.
      ANNOTATION: stated at the category level; specific external decision systems
      were not enumerated from public sources.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): The voter-approved levy (~27% of the operating budget) and facility revenues; the capital markets (for the bond program); the U.S. Army Corps (federal channel dredging); the board; terminal operators and tenants. Link: https://case.edu/ech/articles/c/cleveland-cuyahoga-county-port-authority — "with the city appointing 6 directors and the county 3"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: the voter-approved levy and facility revenues, the capital markets the conduit program relies on, the Army Corps for federal channel dredging, the board, and the terminal operators/tenants who run the docks. (Sources are ORC Ch. 4582, the Port's public financial/levy disclosures, and the environmental-permit framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could foreground the capital-markets dependency for the finance function and the Army Corps for the maritime function; the record records both.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      - Jobs created / retained. Source: project applications and Authority
        reporting. Role: stated mission metric; materially shapes which projects
        are approved for financing. Aggregate publication: Y (press releases /
        annual reporting). Individual publication: partial. Methodology
        publication: N (how jobs figures are computed/verified is not published).
      - Development-finance volume and fees. Source: board actions. Role: drives
        operating revenue and is itself a board-reported success metric.
        Aggregate: Y. Individual (per-deal): Y (per-project board approvals are
        public). Methodology: partial.
      - Maritime cargo tonnage and vessel calls. Source: harbor operations / USACE.
        Role: maritime performance. Aggregate: Y. Individual: N/A. Methodology: Y.
      - Community Investment Fund contributions (reported at 10% of
        development-finance revenues). Aggregate: Y. Individual: partial.
        Methodology: partial.
      ANNOTATION (R79): if observed project-selection patterns are not explained by
      the declared jobs/volume metrics, undeclared selection influence would be
      presumed; the unpublished jobs-figure methodology is the weakest link here.

7.2 — Indirect signals:
      Project selection plausibly responds to regional development priorities and
      to relationships among the board, the appointing subdivisions, and the
      development community (see §6.4). Recorded as an informal influence on
      prioritization, not a formal metric.

7.3 — Algorithmic decision systems:
      [ ] Yes
      [x] No — no public-source evidence that the Authority uses algorithmic,
          automated, or AI-based decision systems for financing or operations.
      ANNOTATION: recorded as "No" rather than "unknown_or_partial" because nothing
      in the public record indicates substantive use; if such use exists it is
      undisclosed.

7.4 — Outcome-versus-declaration check:
      [ ] Committed — describe process:
      [x] Cannot commit — explain: third-party record; the Authority has not
          committed to an outcome-versus-declaration reconciliation process through
          this record (R79/R80).
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): Financing volume and project data; levy revenue; cargo tonnage and economic-impact figures (~13M tons/year, >23,000 jobs); environmental monitoring at disposal/harbor sites; bond-rating reports. Link: https://codes.ohio.gov/ohio-revised-code/section-149.43 — "all public records responsive to the request shall be promptly prepared and made available for inspection"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are the financing/project pipeline, levy revenue, cargo tonnage and economic-impact figures, environmental monitoring data, and bond-rating reports - a mix of financial and operational metrics, largely public. (Sources are ORC Ch. 4582, the Port's public financial/levy disclosures, and the environmental-permit framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the Port emphasizes economic-impact metrics; the record records the environmental monitoring data alongside them.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      External, not internal-automatic: the annual financial audit (independent
      CPA firm, accepted by the Ohio Auditor of State), the 5-year levy-renewal
      vote, and public board meetings with published actions. ANNOTATION: no
      public-source evidence of an automatic, independently-operated drift trigger
      of the kind the framework favors; the existing mechanisms are periodic and
      judgment-based.

8.2 — Capture risk monitoring:
      The annual audit and public-records regime provide financial transparency.
      ANNOTATION: no dedicated, ongoing capture-risk monitor (revolving-door,
      fee-concentration drift) was identified in public sources; this is the
      §6.4 risk's monitoring gap.

8.3 — Audit interfaces:
      - Published proactively: audited financial statements (Statement of Net
        Position; Statement of Revenues, Expenses, and Changes in Net Position;
        cash flows; notes), board meeting actions, and bond approvals.
      - Available on request: records subject to Ohio public-records law.
      - Restricted: borrower/commercial financial detail in conduit transactions
        may be limited by commercial-confidentiality terms.

8.4 — Adversarial exposure (R81):
      An external party can evaluate scope, the coercive ceiling (statutory), the
      levy, and audited finances from public sources. Gaps for full external
      evaluation: precise operating budget and FTE, funding-concentration
      percentage, jobs-metric methodology, and current Type 1 vendor terms (all
      marked UNKNOWN / ANNOTATION above).

8.5 — Known structural failure modes:
      - Revenue dependence on financing volume (§6.4) is a recognized failure mode
        for fee-driven development-finance authorities: operating health can become
        aligned with issuance volume.
      - Conduit-issuer reputational/credit risk: a high-profile borrower default on
        no-commitment debt can affect the issuer's standing even without legal
        repayment obligation.
      - For context on oversight status: the FY2024 financial statements received
        an unmodified ("clean") independent audit opinion (Ciuni & Panichi, Inc.;
        report dated June 27, 2025), reviewed and accepted by the Ohio Auditor of
        State. ANNOTATION: the Schedule of Findings and Questioned Costs was not
        reviewed for this record; presence or absence of specific findings is not
        asserted here.

8.6 — Trade-secret / confidentiality declarations:
      - Restricted category: borrower-level commercial financial detail in conduit
        transactions.
      - Source of restriction: commercial confidentiality / vendor and borrower
        contract terms.
      - Auditability mitigation: aggregate disclosure via audited financials and
        public board approvals; per-deal approvals are public even where borrower
        internals are not.
      - R67 floor: the public record supports evaluation of scope, the coercive
        ceiling, dependencies, reversibility, expiration, and stop capability at
        the structural-floor level, with the specific UNKNOWNs noted in §8.4.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): The board; the courts; Ohio EPA / U.S. EPA / U.S. Army Corps; the Ohio Auditor (single audit); the electorate; the bond market. Link: https://codes.ohio.gov/ohio-revised-code/section-117.11 — "the auditor of state shall audit each public office at least once every two fiscal years"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from the board, the courts, the environmental agencies, state single audit, the electorate, and the bond market - a mix of environmental, financial, and electoral oversight. (Sources are ORC Ch. 4582, the Port's public financial/levy disclosures, and the environmental-permit framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the conduit-finance activity is watched chiefly by the market and auditors; the record records that alongside environmental oversight.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      Approximately 1,095 days (about 3 years). Justification: a standing political
      subdivision with outstanding multi-year obligations cannot be wound down on
      a short horizon. ASSUMPTION: the estimate spans the time to satisfy or
      transfer Authority-obligated debt (Common Bond Fund reserves; Cleveland Bulk
      Terminal), unwind or transfer facility leases, dispose of or transfer port
      real property, and reassign the federal-channel relationship. Estimated, not
      verified (§9.7).

9.2 — Dismantling process:
      Week 1: creating subdivisions / legislature authorize wind-down (Stop Path 3);
      board freezes new financing approvals and new appropriations.
      Months 1-3: inventory of outstanding obligations and leases; notice to
      trustees, lessees, and the USACE; valuation of port real property.
      Months 3-12: no-commitment conduit debt left to run to its third-party
      sources or assigned to a successor issuer; Authority-obligated debt
      defeased or transferred.
      Year 2-3: facility leases assigned or terminated; real property transferred
      to a successor public owner; levy retired at its term; records archived;
      staff reassigned or separated.

9.3 — Entrenchment factors:
      - Sunk maritime infrastructure (docks, bulk terminal, disposal facility) with
        no immediate alternative public owner.
      - The port is the only container port on the Great Lakes; regional cargo
        dependence creates pressure against cessation (R61).
      - Long-dated Authority-obligated debt and reserve commitments.
      - Tax-increment-financing districts pledging incremental revenue for decades.

9.4 — Data disposition:
      - Personal data: minimal; the Authority is not a person-level data holder.
      - Institutional records: archived per Ohio public-records retention.
      - Derived outputs (financing decisions propagated to borrowers/projects):
        outstanding financings continue under their own terms (no-commitment debt
        is not unwound by the issuer's dissolution).
      - Audit logs: retained / transferred to a successor or the Auditor of State.

9.5 — Downstream effect reversibility:
      Financing decisions are propagated as executed bond/lease transactions held
      by third parties; on termination these are not reversible by the Authority —
      they run to maturity or are assigned. Property appropriations completed under
      ORC 163 are not reversed by dissolution. This is a structural limit on
      reversibility (R63/R65), recorded honestly rather than minimized.

9.6 — Replacement feasibility:
      Maritime operations and the federal-channel relationship would need a
      successor public owner to avoid destabilizing regional cargo movement beyond
      the Authority's scope (R51/R61). Development-finance issuance could in
      principle be absorbed by another Ohio port authority or development-finance
      entity. The structural barrier is the absence of a designated successor for
      the maritime assets.

9.7 — Reversibility verification:
      [x] Not rehearsed / not verified — no public-source evidence of a dismantling
          rehearsal or shutdown simulation. The §9.1 timeline is therefore treated
          as estimated, not verified (R43).
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): ORC Ch. 4582 (the authority persists by statute); the voter-approved levy renewable every five years; dissolution would require state or joint city-county action; no sunset. Link: https://codes.ohio.gov/ohio-revised-code/section-4582.02 — "may create a port authority"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The authority does not "end" in the ordinary sense; it persists by statute, with the levy renewable by voters every five years; dissolution would require state or joint city-county action. (Sources are ORC Ch. 4582, the Port's public financial/levy disclosures, and the environmental-permit framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat a failed levy renewal as the realistic existential pressure; the record records the levy as the periodic re-authorization.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       The City of Cleveland and Cuyahoga County jointly (the subdivisions that
       created the authority), under Ohio Revised Code Chapter 4582. Board of 9
       directors: 6 appointed by the City of Cleveland, 3 by Cuyahoga County.

10.2 — Date of current authorization:
       Original creation: January 4, 1968. The Authority is a standing political
       subdivision with no fixed-term authorization; the recurring affirmative
       decision is the 5-year levy renewal (see §10.4).

10.3 — Authorization expiration date:
       UNKNOWN / none for the political subdivision itself. The operating levy
       expires on its 5-year cycle and must be renewed by voters.

10.4 — Renewal interval:
       5 years.
       ANNOTATION: the Authority has no statutory expiration. Per the bundle rule,
       the renewal interval is set to the most specific recurring re-decision that
       applies — here the voter-approved levy's 5-year renewal cycle. Within the
       SCBP-09 §V 1-10 year bounds.

10.5 — Renewal evidence declaration:
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       Left unchecked: third-party record; the Authority has not made these
       renewal-evidence commitments through this record.

10.6 — Necessity-decay acknowledgment:
       [ ] Acknowledged
       Left unchecked: third-party record.

10.7 — Aggregate trigger threshold:
       Number of triggers: 25
       Within window of: 90 days
       Basis: non-consenting population (§2.3) of approximately 1,250,000 falls in
       the SCBP-09 §II "1,000,000-100,000,000" band (range 25-250 in 90 days). The
       declared value (25 in 90 days) is the floor of that band and is also within
       the narrower "100,000-1,000,000" band (max 50), so it is in-bounds under
       either reading of §2.3 (see §2.3 ANNOTATION).

10.8 — Aggregate threshold justification:
       Contestability: low. The threshold is set at the accessible floor of the
       applicable band, not near a ceiling, to keep aggregate review reachable for
       a large non-consenting population.

10.9 — Response time window:
       30 days (SCBP-09 §III default; within the 7-90 day bounds).

10.10 — Response window justification (required if longer than 30 days):
        Not applicable — 30 days is the default and is not exceeded.
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

```
11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly  [x] Annually  [ ] Other:
       ANNOTATION: marked to reflect the Authority's existing annual audited
       financial reporting, which is the closest existing analogue to a citizen
       ledger. This is an observation of current practice, not a commitment made
       by the Authority through this record.
       Content commitments — the ledger will include:
       [x] Operating expenditures (high-level)  (via audited financials)
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings)
       [x] Structural dependency status (changes since last ledger)  (partial, via
           audit notes)
       [ ] Other (specify):

11.2 — Threshold change log:
       Within ___ days of change: not committed. Third-party record; the Authority
       has made no R08 threshold change-log commitment through this record.

11.3 — Interpretation change log:
       Not committed through this record (R16).

11.4 — Renewal process visibility:
       [ ] Committed
       Left unchecked: third-party record. (The levy renewal is, separately, a
       public ballot process.)

11.5 — Stop event log:
       [ ] Acknowledged
       Left unchecked: third-party record (this is in any case a registry-side
       commitment).
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

> Third-party (`PUBLIC SOURCES ONLY`) record: all five boxes are left unchecked and
> all five YAML flags are `false`. Only the authority filing about itself can make
> these first-person commitments; a third party does not assert them on the
> authority's behalf.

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
Submitted by (full name): Third-party submitter — record produced by AI from
   public sources. [Custodian to enter filer name on filing.]
Role / position within or relationship to the authority: Third party; no
   affiliation with the Cleveland-Cuyahoga County Port Authority. Structural
   diagnostic produced from publicly available information.
Date: 2026-06-10
Contact for follow-up (email or other): [CONTACT PENDING — custodian to complete]
```

---

## Renewal Log

- v1 — 2026-06-10: Initial third-party record produced by AI from public sources
  (`PUBLIC SOURCES ONLY`). Snapshot date 2026-06-10.

---

*Registered under the Bounded Power Framework. Validation confirms structural
bounds only (SCBP-09); it is not an endorsement of substantive adequacy.
Stakeholders may file Challenge-class civic triggers under SCBP-08 contesting any
declaration above, including the reconstructed §4 thresholds, §5 stop paths, and
the §6.4 capture-risk identification.*

---

> **PUBLIC SOURCES ONLY** — Produced by a third party (AI) from publicly available
> information; not confirmed by the Cleveland-Cuyahoga County Port Authority. If
> the Authority files corrections about itself, this record is updated in place:
> the mechanism_id and filename stay, `filed_by` flips to `authority`, `status` to
> `ACTIVE`, the banner is removed, and the transition is logged above.
