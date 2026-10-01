---
mechanism_id: SCBP-REG-0019
mechanism_name: "Cleveland Public Power"
authority_acronym: "CPP"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - government
  - economic
authority_classification: direct
country: US
region: OH
subregion: Cuyahoga County
primary_postal_code: 44114
primary_address: "1201 Lakeside Avenue, Cleveland, OH 44114 (City of Cleveland Department of Public Utilities)"
primary_url: "https://www.cpp.org"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: UNKNOWN
expiration_date: UNKNOWN
renewal_interval_years: 2
funding_types:
  - self_funded_fee_for_service
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - customers
  - residents_of_geographic_area
  - general_public
  - vulnerable_populations
affected_population_estimate: 74000
non_consenting_population_estimate: 64000
entity_size: large
geographic_specificity: single_municipality
geographic_reach: "City of Cleveland, Ohio — partial territorial footprint within the municipality; CPP serves portions of the city and does not cover the entire municipal area, overlapping a competing investor-owned utility."
aggregate_threshold_count: 10
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - ecological_damage
  - generational_binding
  - bodily_harm_indirect
  - chronic_asymmetry
algorithmic_decision_systems_used: unknown_or_partial
dependency_count_type1: 1
dependency_count_type2: 2
dependency_count_type3: 1
capture_risk_identified: true
disclosure_completeness_assertion: false
update_obligation_committed: false
discoverability_acknowledged: false
burden_of_proof_acknowledged: false
anti_weaponization_acknowledged: false
---

> ============================================================
> ⚠️ **AI-GENERATED · UNVERIFIED · MAY CONTAIN FABRICATED FACTS.** This record was produced by an AI from public sources and has **not** been checked by any human. It may contain invented or inaccurate statements — including fabricated case citations, dates, statutes, names, or events — presented in a confident, authoritative tone. **Do not rely on anything in this record as fact.** It is an unverified structural draft pending human verification, not a finding, an assessment, or an allegation.
>
> **PUBLIC SOURCES ONLY**
> This Mechanism Record was produced by a third party (an AI) from publicly
> available information. It has **not** been confirmed by Cleveland Public Power
> or the City of Cleveland. Every harm threshold, stop path, and commitment
> below is a reconstruction from public sources, not a declaration the authority
> has made. See `produced_by: ai`.
> ============================================================
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

# Mechanism Record — Cleveland Public Power (CPP)

*Bounded Power Framework — Structural Disclosure Form. Produced from public sources per `00-Reading/06-AI-Registration-Bundle.md`. Snapshot date: 2026-06-10.*

---

## SECTION 1 — What is this authority?

> ANNOTATION (scoping): Scoped as **one bounded mechanism** — the municipal electric utility itself — not as the City of Cleveland and not as the citywide executive layer. CPP is a Division of the City of Cleveland Department of Public Utilities (DPU); this record analyzes the utility's own coercive instrument (provide / bill / disconnect electric service), treating billing, disconnection, and debt collection as facets of a single coercive instrument rather than decomposing them into separate records. CPP was named directly, so no composite-scoping question was raised (bundle Part 1).

```
1.1 — Mechanism name (the public identifier, not the legal name):
     Cleveland Public Power (CPP). Founded 1906 as the municipal lighting
     plant ("Municipal Light" / "Muny Light"); rebranded Cleveland Public
     Power in 1983. Legal form: a Division of the City of Cleveland
     Department of Public Utilities.
     ANNOTATION: The City of Cleveland states "Founded in 1906"; some
     secondary sources cite 1907 (the city's mayor in the early 1900s). The discrepancy is
     not material to this record.

1.2 — Functional description:
     CPP generates a small share of, and procures the balance of, electric
     power, and distributes electricity to approximately 74,000 residential,
     commercial, and industrial customer accounts within the City of
     Cleveland. In plain functional terms it can: (a) supply or decline to
     supply electric service to a premises within its footprint; (b) bill
     customers at usage rates set by Cleveland City Council ordinance;
     (c) disconnect electric service to a premises for nonpayment following
     notice, and condition reconnection on payment or a payment arrangement;
     and (d) pursue unpaid balances through ordinary collection processes.
     It also operates and maintains the city's streetlights and serves
     municipal load. Because electricity is an essential service, the
     practical effect of (c) on a household is loss of heating/cooling,
     refrigeration of food and medication, and powered medical equipment for
     the duration of disconnection.
     ANNOTATION: Whether CPP can certify a delinquent electric balance as a
     lien against real property (as Ohio municipal waterworks may under
     ORC 743.04) could not be confirmed for electric service from public
     sources — recorded as UNKNOWN rather than asserted. Disconnection, not
     a property lien, is the coercive action documented.

1.3 — Authority classification:
     [X] Direct — issues binding directives: sets the bill a customer owes,
         and disconnects an essential service for nonpayment.
     [ ] Indirect — describe the form of indirect influence:
     [ ] Both
     ANNOTATION: CPP has a secondary indirect effect — by existing as a
     municipally owned competitor it is intended to set a benchmark price
     that disciplines the local private market. This is diffuse and is not
     the basis of classification; the record classifies CPP as direct on the
     strength of its billing-and-disconnection authority over customers.

1.4 — Domain (select primary; mark others if applicable):
     [ ] Government
     [X] Economic
     [ ] Technology
     [X] Infrastructure
     [ ] Data / Information
     [ ] Education
     [ ] Healthcare
     [ ] Cultural / Religious
     [ ] Voluntary association
     [ ] Criminal Justice
     [ ] Standards-setting (technical / scientific / classification)
     [X] Other (describe): Municipally owned electric utility (public power)
     ANNOTATION: The form offers an "Infrastructure" box, but the YAML
     `domain` enumeration has no infrastructure/energy/utility value. The
     two closest YAML values — `government` (a city-government division
     wielding public authority) and `economic` (an enterprise utility
     service) — are used in the frontmatter, with `government` listed first
     to mark the public-authority dimension this record analyzes.

1.5 — Statutory or constitutional basis:
     - Ohio Constitution, Article XVIII (Municipal Home Rule), authorizing
       municipal ownership and operation of public utilities.
     - Charter of the City of Cleveland, which establishes the Department of
       Public Utilities and its divisions.
     - Codified Ordinances of the City of Cleveland (rate and operating
       authority; rates set by City Council ordinance).
     ANNOTATION: As a municipal utility, CPP is not rate-regulated by the
     Public Utilities Commission of Ohio (PUCO); rate and structural
     authority rest with the elected Mayor and City Council. This is
     load-bearing for Sections 5, 8, and 10.
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): City of Cleveland Charter and Codified Ordinances (CPP as a Division of the Department of Public Utilities; founded 1906 as "Muny Light," rebranded 1983); Cleveland City Council rate ordinances; CPP public reporting (~74,000 customer accounts; streetlights/municipal load). Link: https://www.cpp.org/About/History — "the lighting plant began producing its own electric power for the City"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description (supply/decline service, bill at Council-set rates, disconnect for nonpayment, condition reconnection) and the "direct" classification verified against CPP's public reporting; founding 1906 noted (some sources say 1907 - immaterial). The record records as UNKNOWN whether CPP can lien for electric balances (unlike water under §743.04); disconnection is the documented coercive action. (Sources are the cited charter/ORC provisions and Cleveland Public Power's public reporting; the electric-lien question is recorded as UNKNOWN; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could fold CPP into a city-utilities record; the record keeps it separate as a distinct essential-service mechanism.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [X] General public (no opt-in required to be affected) — streetlighting
         and municipal service reach all who use city streets and facilities.
     [X] Residents of defined geographic area (specify): premises within
         CPP's service footprint inside the City of Cleveland.
     [X] Customers / voluntary service users — ~74,000 accounts.
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [ ] Criminal justice involved individuals
     [ ] Children / minors
     [X] Vulnerable populations (specify): low-income households (many
         enrolled in HEAP / Winter and Summer Crisis assistance); households
         dependent on powered medical equipment; households for whom loss of
         heating or cooling is a health risk.
     [ ] Future generations (long-duration environmental or financial impact)
         — addressed under §4.4 rather than here.
     [ ] Non-consenting third parties (describe):

2.2 — Approximate number of people directly affected:
     ~74,000 customer accounts (of which ~64,000 are residential), per CPP
     and 2024 reporting. The number of persons in affected households exceeds
     the account count.
     ANNOTATION: YAML `affected_population_estimate` carries the verifiable
     account figure (74,000); persons served is higher and not precisely
     established from public sources.

2.3 — Of the affected population, what number/proportion are non-consenting:
     ~64,000 (residential customers), declared as effectively non-consenting.
     ANNOTATION: CPP customers can in principle switch to the competing
     investor-owned utility (The Illuminating Company / FirstEnergy), which
     argues for treating them as voluntary. Against that: electricity itself
     is non-optional; provider switching carries administrative friction
     (CPP cites 1–4 weeks and an application) and is not feasible at every
     address. Under the framework's test ("can they meaningfully leave," not
     "did they sign up"), the residential base is recorded as effectively
     non-consenting. A reviewer who weights the available competitor more
     heavily would set a smaller non-consenting subset (effective lock-in
     households only); either reading keeps the population in the
     1,000–100,000 SCBP-09 §II band, so the §10.7 bounds are unaffected.

2.4 — Vulnerable population specifics:
     [X] Children (under age of majority) — present in affected households;
         no CPP-specific protective measure identified beyond general
         assistance programs.
     [ ] Patients during medical care
     [ ] Detained or confined persons
     [ ] Persons in coercive economic relationships
     [X] Persons unable to advocate for themselves due to disability,
         incapacity, or circumstance — households reliant on powered medical
         equipment.
     Protective measures in place (public sources): federally funded HEAP and
     Winter/Summer Crisis assistance accepted toward CPP balances; payment
     plans offered; and discretionary executive moratoria on disconnection
     (see §5). No public source establishes a standing medical-certificate
     protection specific to CPP.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): CPP public reporting (~74,000 customer accounts within the City of Cleveland); the record's non-consenting estimate (~64,000). Link: https://www.clevelandohio.gov/sites/clevelandohio/files/finance-docs/REVISED%20HINKLE%20ACFR%202024%2006262025%20250PM%20FINAL.pdf — "The Division of Cleveland Public Power (CPP) provided approximately 74,000 residential, business and governmental customers"
Claim Type:
[ ] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: ~74,000 customer accounts is CPP's stated footprint; ~64,000 non-consenting reflects that electricity is an essential service while, in parts of the city, customers can choose between CPP and the investor-owned utility (so the captive set is set below the total). The figure anchors the §10.7 threshold range. (Sources are the cited charter/ORC provisions and Cleveland Public Power's public reporting; the electric-lien question is recorded as UNKNOWN; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): Because parts of Cleveland can choose between CPP and the investor-owned utility, a reviewer could treat the captive (no-choice) set as smaller; the record's ~64,000 reflects that partial choice.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
     [X] Single municipality (specify): City of Cleveland, Ohio.
     ANNOTATION: CPP's footprint is partial — it serves portions of the city
     and overlaps territorially with the investor-owned utility; it does not
     serve the entire municipal area.

3.2 — Coercive ceiling:
     The strongest actions CPP can take against a person or premises:
     - Disconnect electric service to a premises for nonpayment, following
       notice, and withhold reconnection until payment or an arrangement is
       made. (Loss of an essential service is the harm-bearing maximum.)
     - Set and collect the amount billed, at usage rates fixed by Cleveland
       City Council ordinance (most recently increased for 2025 and 2026 —
       the first base-rate increase since 1983).
     - Pursue unpaid balances through ordinary collection processes.
     It may NOT: detain, arrest, or restrict the movement of any person;
     impose punitive fines as a penalty; or take any criminal-justice action.
     ANNOTATION: Property-lien certification for delinquent electric balances
     is UNKNOWN from public sources (see §1.2) and is therefore not declared
     as part of the ceiling.

3.3 — Resource ceiling:
     Maximum operating budget: ~$210 million (per CPP's Commissioner role
     description). ANNOTATION: figures vary by what is counted — rate-study
     materials cited operating costs of ~$73M (2024) rising to ~$83.9M (2026),
     a figure that appears to exclude wholesale power-purchase costs; the
     $210M figure appears to include power supply. A vendor profile listing
     "$62.9M revenue (2025)" is inconsistent with these and is not relied on.
     Maximum staff (FTE): ~302 FTE (~204 in electric operations; ~98 in
     planning/engineering, customer service, dispatch, sales, administration;
     ~80% union-represented).
     Maximum data systems and data volume: customer information / billing
     system, metering data, and SCADA grid-control systems (volume UNKNOWN).

3.4 — Explicit exclusions — what this authority may NOT do:
     [ ] Geographic exclusions: ANNOTATION — none formally declared; reach is
         bounded by the service footprint in §3.1.
     [X] Action exclusions: no detention, arrest, movement restriction, or
         punitive fining (these powers are not held by a utility division).
     [ ] Data exclusions: none identified in public sources.
     [ ] Procedural exclusions: none identified (e.g., no public
         pre-commitment against revenue-share or outcome-tied contracting).
     [ ] Temporal exclusions: none identified.
     [ ] Other exclusions:
     ANNOTATION: These are reconstructed bounds inferred from CPP's legal
     form, not exclusions CPP has itself declared. Under R35, ambiguity
     narrows authority; a reviewer should read unlisted powers as outside
     scope.

3.5 — Indirect influence boundaries:
     Not applicable to the primary (direct) classification. ANNOTATION: the
     only indirect effect identified is the benchmark-price function noted in
     §1.3, which shapes the local retail-electricity market generally rather
     than any identifiable downstream decision-maker; no scored, ranked, or
     routed output is produced.

3.6 — Anti-proxy declaration:
     No proxy mechanism identified by which CPP achieves a restricted effect
     it could not take directly. ANNOTATION: reconstructed; CPP has made no
     anti-proxy declaration.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): Cleveland City Council rate ordinances; the disconnection-after-notice and reconnection-conditioning process; the essential nature of electricity. Link: https://www.clevelandohio.gov/sites/clevelandohio/files/finance-docs/REVISED%20HINKLE%20ACFR%202024%2006262025%20250PM%20FINAL.pdf — "Primary enterprise activities owned and operated by the City include a water system, electric distribution system and two airports."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Coercive ceiling = supply/decline service, set rates (via Council), disconnect for nonpayment after notice, and condition reconnection on payment/arrangement; whether CPP can certify an electric lien against property is UNKNOWN (recorded as such rather than asserted). The practical effect of disconnection is loss of heating/cooling, refrigeration, and powered medical equipment. (Sources are the cited charter/ORC provisions and Cleveland Public Power's public reporting; the electric-lien question is recorded as UNKNOWN; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could investigate the lien question; the record declines to assert a power it could not confirm.
```

---

## SECTION 4 — What harms can it cause?

> All thresholds below are **candidate (reconstructed) thresholds**, proposed
> by a third party from public sources. They are not thresholds CPP has
> declared or committed to (`produced_by: ai`).

```
4.1 — Bodily harm threshold:
     Candidate threshold (indirect): A disconnection of residential service
     for nonpayment carried out during a declared extreme-heat or
     extreme-cold event, or to a premises with a documented powered-medical-
     equipment dependency, would cross an indirect bodily-harm pathway and
     should trigger a stop review.
     [ ] Not applicable
     ANNOTATION: CPP's direct acts involve no physical contact; the pathway
     is indirect (loss of heating/cooling and powered medical equipment).
     Recorded as `bodily_harm_indirect` in the frontmatter rather than as a
     primary §4.1 threshold.

4.2 — Agency impairment threshold:
     Candidate threshold: A measurable share of disconnections executed
     without documented advance notice within a rolling 90-day period; or a
     billing-dispute backlog in which contested balances are not resolved
     before disconnection. Loss of electricity also impairs a household's
     ability to communicate, work, refrigerate, and access services.
     [ ] Not applicable

4.3 — Ecological damage threshold:
     Reversible sub-threshold cost (candidate): the share of CPP's delivered
     energy sourced from fossil generation (notably coal via the Prairie
     State facility through CPP's joint-action power-supply arrangements),
     measured as annual CO2 and criteria-pollutant tonnage attributable to
     CPP load, exceeding a peer-municipal-utility benchmark.
     [ ] Not applicable

     Irreversible ecological floor (R82):
     [ ] None
     [X] One or more identified:
         CPP's long-term wholesale power-supply commitments include coal-fired
         generation (Prairie State) under multi-decade arrangements. Continued
         coal procurement contributes to accumulation toward irreversible
         climate thresholds. Under R82 the cost of this contribution may not be
         priced, offset, or used to justify crossing such a threshold; the stop
         / reversibility path is expiration or buy-out of the long-term supply
         commitments and substitution of non-fossil supply.
     ANNOTATION: reconstructed from public reporting (IEEFA; the OEC Action
     Fund CPP reform blueprint) on CPP's joint-action coal and hydro supply
     contracts. The characterization of those contracts as a "financial
     disaster" is the source's; this record states only the documented
     sourcing and cost facts.

4.4 — Generational binding threshold:
     Candidate threshold: entry into, or extension of, take-or-pay wholesale
     power-supply obligations and capital-appreciation bond debt whose
     repayment extends beyond a ratepayer generation, binding future Cleveland
     ratepayers to obligations they did not authorize. CPP's existing
     long-term supply contracts (e.g., Prairie State, the Combined Hydro
     project) and 2008B Capital Appreciation Bonds illustrate the pathway.
     [ ] Not applicable

4.5 — Communicative suppression threshold:
     [X] Not applicable — justification: CPP does not control public
         information channels or suppress information others need to protect
         themselves. (Transparency concerns about withheld internal reports
         are recorded under §8 as an auditability finding, not as
         communicative suppression of third parties.)

4.6 — Informational sovereignty threshold:
     [X] Not applicable — justification: CPP retains customer billing and
         usage data for billing and operations; no public source indicates
         permanent or indefinite public indexing of individuals beyond
         ordinary utility records. If a witness report contests this, the
         contesting party may file a Challenge under SCBP-08.

4.7 — Additional harm thresholds:
     Category name: Chronic service-reliability asymmetry.
     Candidate threshold: system reliability indices (e.g., SAIDI/SAIFI —
     outage duration and frequency) exceeding a peer-utility benchmark for
     two consecutive reporting periods, given that captive ratepayers bear
     degraded service without a low-friction exit. Documented resident
     complaints of outages "even during mild weather" motivate this category.
     ANNOTATION: recorded as `chronic_asymmetry` in the frontmatter.

4.8 — Threshold change-log commitment:
     [ ] Yes — committed
     [ ] Cannot commit
     ANNOTATION: Not applicable in a third-party record — CPP has made no
     R08 threshold-change-log commitment. Left unmarked.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — Cleveland City Council; Ohio courts (Cuyahoga County Court of Common Pleas / appellate); Municipal electorate (charter initiative / referendum); none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Cleveland City Council; Ohio courts (Cuyahoga County Court of Common Pleas / appellate); Municipal electorate (charter initiative / referendum); none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Cleveland City Council; Ohio courts (Cuyahoga County Court of Common Pleas / appellate); Municipal electorate (charter initiative / referendum); none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] No effect — basis: §4.6 not applicable; no permanent indexing of individuals.
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4 / chronic_asymmetry; safeguard: independent stop paths declared in §5 — Cleveland City Council; Ohio courts (Cuyahoga County Court of Common Pleas / appellate); Municipal electorate (charter initiative / referendum); none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: irreversible ecological pathway (§4.3 R82); safeguard: independent stop paths declared in §5 — Cleveland City Council; Ohio courts (Cuyahoga County Court of Common Pleas / appellate); Municipal electorate (charter initiative / referendum); none may rely on an emergency/necessity exception (R83).

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption Rule), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): The disconnection process and any winter/extreme-cold or medical-certification protections; powered-medical-equipment dependency; CPP's power-supply mix (Prairie State coal generation via joint-action arrangements; R82). Link: https://www.clevelandohio.gov/sites/clevelandohio/files/finance-docs/REVISED%20HINKLE%20ACFR%202024%2006262025%20250PM%20FINAL.pdf — "The Division of Cleveland Public Power (CPP) provided approximately 74,000 residential, business and governmental customers"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates - bodily (indirect: disconnection during an extreme-cold event or to a medical-equipment-dependent premises), agency-impairment (disconnections without process), and ecological (CPP's coal-heavy power-supply contribution, e.g., Prairie State, which under R82 may not be priced or offset to justify crossing a climate threshold). (Sources are the cited charter/ORC provisions and Cleveland Public Power's public reporting; the electric-lien question is recorded as UNKNOWN; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat disconnection as a routine collection tool; the record frames cold-weather and medical-dependency disconnection as the bodily-harm pathway.
```

---

## SECTION 5 — What stops it?

> Stop paths below are reconstructed from CPP's governance structure. The
> three declared paths are genuinely independent of CPP's own management
> (which reports to the DPU Director and the Mayor).

```
STOP PATH 1 — Cleveland City Council
  Who can activate it: Cleveland City Council (legislative body), by
    ordinance — independent of the executive chain that runs CPP.
  Trigger condition: both — Council may decline to authorize rates or
    appropriations, or may legislate contraction, restructuring, or a
    dissolution/sale review (judgment-based), and routinely re-decides rates
    on a recurring cycle (threshold-based).
  What "stopped" means: rate authority lapses or is altered; appropriations
    are withheld; or operations are directed to wind down. Council approval
    is structurally required for rate changes, so withholding it halts a core
    function.
  Independence justification: Council is the elected legislature, separate
    from the Mayor/DPU executive structure that directs CPP. It does not
    depend on CPP's cooperation to act.
  Post-stop review process and timeline: legislative process (committee
    hearings and public meetings, as used for the 2024 rate ordinance);
    timeline set by Council, not by CPP.

STOP PATH 2 — Ohio courts (Cuyahoga County Court of Common Pleas / appellate)
  Who can activate it: any party with standing (ratepayer, taxpayer, bond
    party, or the City) by filing suit; the court may issue an injunction or
    order.
  Trigger condition: judgment-based — a justiciable claim (e.g., challenge to
    rates, debt, contracting, or service practice).
  What "stopped" means: a court order halts or enjoins a specific practice or
    compels/forbids action; scope depends on the order.
  Independence justification: the judiciary is structurally independent of
    both CPP and the City executive and legislature.
  Post-stop review process and timeline: ordinary litigation timeline;
    appeal available.

STOP PATH 3 — Municipal electorate (charter initiative / referendum)
  Who can activate it: Cleveland voters, through the home-rule charter's
    initiative and referendum provisions, may compel structural change
    (including a vote on selling or retaining the utility).
  Trigger condition: judgment-based, via petition and ballot.
  What "stopped" means: a charter amendment or referendum can mandate sale,
    dissolution, restructuring, or retention.
  Independence justification: the electorate is independent of CPP, the
    administration, and Council. Precedent: Cleveland voters in 1979 voted to
    retain the then-Muny Light system rather than sell it — a demonstrated,
    not hypothetical, civic stop path.
  Post-stop review process and timeline: petition, certification, and ballot
    cycle.

5.4 — Penalty for activating stop:
     [X] Confirmed — no penalty applies (structural finding)
     ANNOTATION: third-party structural assessment — no procedural,
     financial, or reputational penalty imposed by CPP attaches to voting,
     petitioning, litigating, or addressing Council. CPP has not itself
     confirmed this; recorded as a structural finding, not a CPP commitment.

5.5 — Stop-path independence verification:
     [X] Yes — explain how: Council, the courts, and the electorate each act
         without CPP's cooperation; capture or refusal at CPP's management
         level does not disable any of the three.
     ANNOTATION: A discretionary disconnection moratorium by the Mayor / DPU
     (as imposed in Nov 2025 and extended into Jan 2026) is a real lever but
     is **not** counted among the three, because the Mayor sits atop the
     executive chain that includes CPP (a "parent" stop, not an independent
     one). Likewise, an individual customer's switch to the competing utility
     is genuine individual relief but does not stop the authority as a whole;
     it is noted, not counted.

5.6 — Civic trigger acknowledgment:
     [ ] Acknowledged
     ANNOTATION: not applicable in a third-party record — CPP has not
     acknowledged the civic-trigger or response-window commitment. Left
     unmarked.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): Cleveland City Council (rate and governance authority); the courts; the fact that municipal electric utilities in Ohio are not rate-regulated by the PUCO as investor-owned utilities are. Link: https://codelibrary.amlegal.com/codes/cleveland/latest/cleveland_oh/0-0-0-204 — "shall be vested in a Council, each member of which shall be elected from a separate ward"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from Council oversight and the courts; as a municipal utility, CPP is not subject to PUCO rate regulation, so the external regulatory stop available against investor-owned utilities does not apply, leaving Council and the courts as the available checks. (Sources are the cited charter/ORC provisions and Cleveland Public Power's public reporting; the electric-lien question is recorded as UNKNOWN; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could view the absence of PUCO oversight as a weaker external stop than for investor-owned utilities; the record records that gap.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under this authority):
     (1) American Municipal Power, Inc. (AMP) — the nonprofit joint-action
         agency through which CPP procures most of its wholesale power and
         participates in jointly financed generation (e.g., the Prairie State
         coal facility and the Combined Hydroelectric project). AMP's power
         output and its allocated wholesale costs are operationalized as
         CPP's own service and bill: the customer experiences "Cleveland
         Public Power," while the underlying supply and much of the cost are
         set through AMP (R64, R72).
         Compensation structure:
         [ ] Flat fee per action
         [ ] Hourly / project-based
         [ ] Retainer
         [ ] Revenue share
         [ ] Outcome-tied
         [ ] Uncompensated / volunteer
         [X] Other — describe: member cost-of-service / long-term take-or-pay
             obligations on jointly financed plants. ANNOTATION: this is not
             revenue-share or outcome-tied, but the long-term take-or-pay form
             is itself a capture and entrenchment signal (see §6.4, §6.5,
             §9.3); exact percentages and termination terms are UNKNOWN
             because the contracts have been treated as confidential.

6.2 — Type 2 dependencies (independent authorities with a structural
      relationship):
     (1) PJM Interconnection — the regional transmission organization /
         wholesale market operator. Relationship: upstream — CPP depends on
         PJM market access and transmission; CPP's interconnections feed from
         the regional grid.
     (2) Cleveland City Council — the body that authorizes CPP's rates and
         appropriations. Relationship: upstream — CPP depends on Council
         re-authorization to set rates and to operate at scale. (Also a stop
         path; see §5.)
     ANNOTATION: The competing investor-owned utility (The Illuminating
     Company / FirstEnergy) is a market counterpart and grid-interconnected
     peer rather than a structural dependency; noted but not counted.

6.3 — Type 3 dependencies (infrastructure whose failure would compromise
      stop paths or auditability):
     (1) CPP's customer-information / billing and metering records system.
         What fails if lost: the ability to reconstruct who was billed what,
         and which premises were disconnected and why. What is compromised:
         Stop Path 1 and Stop Path 2 both rely on accurate billing,
         disconnection, and financial records to evaluate and order
         correction; loss or non-export of these records compromises
         independent audit of CPP's coercive practice.

6.4 — Capture risk identification:
     [ ] No
     [X] Yes — identify and describe the structural risk:
     Wholesale power supply is the dominant cost driver and is concentrated
     in long-term, jointly financed commitments through AMP (Prairie State,
     Combined Hydro) that cannot be replaced within 90 days and run for
     decades. Public reporting (IEEFA; a 2018–2020 NewGen Strategies
     assessment commissioned by the City) documented power-supply costs well
     above original projections and above market alternatives. A single
     supply relationship that exceeds a one-third cost share, controls a
     critical input, and is not replaceable on a short horizon meets the
     §6.4 capture-risk test under R03 / R50.

6.5 — Reversibility-affecting dependencies:
     The AMP take-or-pay supply commitments and CPP's outstanding bond debt
     (including 2008B Capital Appreciation Bonds) are the dependencies that,
     if they could not be unwound, would make dismantling materially harder
     than a clean wind-down would suggest (see §9.3).

6.6 — Coordination disclosures:
     CPP's membership in AMP coordinates many municipal utilities into shared,
     jointly financed generation and supply arrangements. Under R55 / R59,
     functionally continuous, coordinated supply obligations across member
     municipalities can constitute a shared authority system for containment
     and reversibility purposes; CPP's individual obligations are entangled
     with that joint structure.

6.7 — Disclosure completeness assertion:
     [ ] Asserted
     ANNOTATION: not applicable in a third-party record — CPP has not
     asserted dependency-disclosure completeness. This list is the third
     party's reconstruction of known, stop-path-relevant dependencies from
     public sources and is not exhaustive.

6.8 — External authority operationalization (R72):
     - Name of external authority: American Municipal Power (AMP), and the
       PJM wholesale market.
     - What they decide: AMP allocates jointly financed generation costs and
       procures supply; PJM clears wholesale energy and capacity prices.
     - How operationalized: these external cost determinations flow into the
       rate base and the customer's CPP bill.
     - Can the affected party distinguish CPP's decision from theirs? No — the
       customer receives a "Cleveland Public Power" bill and experiences CPP's
       authority; the underlying supply-cost decisions are external. R72
       treats those operationalized external decisions as part of CPP's
       authority for compliance purposes.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): Wholesale power-supply arrangements (joint-action / take-or-pay, including Prairie State); the distribution grid and interconnections; Cleveland City Council (rate/funding); the investor-owned utility (interconnection/competition). Link: https://www.clevelandohio.gov/sites/clevelandohio/files/finance-docs/REVISED%20HINKLE%20ACFR%202024%2006262025%20250PM%20FINAL.pdf — "The Division of Cleveland Public Power (CPP) provided approximately 74,000 residential, business and governmental customers"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: wholesale power procurement (joint-action/take-or-pay contracts, e.g., Prairie State), the distribution infrastructure and interconnections, and Council rate/governance. (Sources are the cited charter/ORC provisions and Cleveland Public Power's public reporting; the electric-lien question is recorded as UNKNOWN; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat the take-or-pay supply contracts as a generational-binding concern (recorded at §4.4) as well as a dependency.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics (name; source; role; publication status A/I/M):
     - Usage rates (set by Council ordinance). Source: Cleveland Codified
       Ordinances. Role: determines the bill. Publication: Aggregate Y /
       Individual N / Methodology Y (rate schedules public).
     - Customer account count (~74,000). Source: CPP. Role: planning,
       revenue. Publication: Aggregate Y / Individual N / Methodology N.
     - Revenue, debt-service coverage, operating cost. Source: annual audited
       financial statements (DPU/CPP). Role: rate-setting and solvency.
       Publication: Aggregate Y / Individual N / Methodology partial.
     - Wholesale power-supply cost (AMP / PJM). Source: AMP contracts / PJM
       market. Role: dominant cost input to rates. Publication: Aggregate
       partial / Individual N / Methodology N (contract terms treated as
       confidential — an R67 concern; see §8.6).
     - System reliability indices (outage frequency/duration). Source: CPP
       operations. Role: maintenance prioritization. Publication: UNKNOWN
       whether published.

7.2 — Indirect signals:
     Disconnection and collections prioritization practices; the standing
     "benchmark price" policy mission (to discipline the local private
     market) influences pricing posture; deferred-maintenance and
     capital-prioritization practices influence which areas experience
     outages. Documented in public reporting; not all captured in formal
     published metrics.

7.3 — Algorithmic decision systems:
     [X] Yes / partial — ANNOTATION: billing and metering are automated;
         no public source documents AI-based or predictive decisioning for
         disconnection prioritization, and none is asserted. Recorded as
         `unknown_or_partial`.
     [ ] No

7.4 — Outcome-versus-declaration check:
     [ ] Committed
     ANNOTATION: not applicable in a third-party record — CPP has made no
     R79/R80 outcome-versus-declaration commitment.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): Metered consumption and billing records; disconnection records; power-supply cost and rate filings (Council); CPP public reporting. Link: https://codes.ohio.gov/ohio-revised-code/section-149.43 — "all public records responsive to the request shall be promptly prepared and made available for inspection"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are metered usage/billing, disconnection data, and power-supply costs reflected in Council-set rates; no proprietary scoring layer. (Sources are the cited charter/ORC provisions and Cleveland Public Power's public reporting; the electric-lien question is recorded as UNKNOWN; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note household-level disconnection data is less publicly visible than aggregate rate/supply data.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
     Cleveland City Council's utilities committee and the periodic rate-review
     process function as the principal external check; the City commissions
     outside assessments episodically (e.g., the NewGen Strategies review,
     2018–2020). ANNOTATION: this is periodic and judgment-based, not an
     automatic, independently operated drift trigger of the kind the
     framework treats as auditable.

8.2 — Capture risk monitoring:
     No standing, independent capture-monitoring mechanism is identified. The
     dominant supply-cost dependency (§6.4) went years without public
     examination until the commissioned assessment surfaced it.

8.3 — Audit interfaces:
     Published proactively: annual audited financial statements; Council
     rate ordinances and public hearing records; basic operational
     descriptions on cpp.org.
     Available on request: UNKNOWN scope.
     Restricted: long-term power-supply contract terms; the full NewGen
     assessment was provided to Council only in redacted form and a complete
     copy was withheld at the time (per contemporaneous reporting).

8.4 — Adversarial exposure (R81):
     Partial. An external party can evaluate CPP's finances, rates, and
     governance from public records. It cannot fully evaluate the terms,
     duration, and cost structure of the wholesale supply contracts that
     dominate its cost base, nor (historically) the full text of commissioned
     management assessments. Those are the gaps.

8.5 — Known structural failure modes:
     Documented in public sources: (a) long-term wholesale supply costs above
     original projections (Prairie State, Combined Hydro); (b)
     deferred-maintenance and reliability problems, including outages reported
     during mild weather; (c) customer attrition to the competing utility;
     (d) the commissioned assessment's conclusion that the financial
     situation was not sustainable without rate and management changes.

8.6 — Trade-secret / confidentiality declarations:
     - Category restricted: wholesale power-supply contract terms; portions of
       commissioned management/financial assessments.
     - Source of restriction: vendor/contract confidentiality and the City's
       handling of the commissioned report (released only in redacted form).
     - Auditability mitigation in place: aggregate cost figures appear in
       audited financial statements; no independent third-party audit of the
       supply-contract economics is published.
     - R67 commitment despite restriction: none identified. ANNOTATION: this
       is a third-party finding, not a CPP commitment. The restriction
       constrains independent evaluation of CPP's dominant cost driver, which
       is an R67 minimum-auditability-floor concern under SCBP-09 §IX-D.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): Cleveland City Council (oversight of the municipal utility); the courts; the Ohio Public Records Act; the absence of PUCO oversight. Link: https://codes.ohio.gov/ohio-revised-code/section-117.11 — "the auditor of state shall audit each public office at least once every two fiscal years"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from Council, public-records access, and the courts; unlike investor-owned utilities, CPP is not overseen by the PUCO, so external rate/consumer oversight is comparatively limited. (Sources are the cited charter/ORC provisions and Cleveland Public Power's public reporting; the electric-lien question is recorded as UNKNOWN; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the municipal-utility model substitutes electoral/Council accountability for regulatory oversight.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
     ~1,825 days (≈5 years), as a reconstructed estimate. Justification: a
     wind-down is governed not by operational shutdown but by the longest
     binding obligation — multi-decade take-or-pay supply commitments and
     outstanding bond debt — plus the need to transfer ~74,000 customers to
     another provider without interruption. ANNOTATION: estimated, not
     verified (see §9.7); the true floor is set by contract and debt
     termination windows, some of which extend well beyond five years and may
     require buy-out rather than expiry.

9.2 — Dismantling process:
     Week 1: termination decision; service-continuity guarantee announced;
     no disconnections for the transition. Months 1–3: customer-transfer plan
     to the alternative provider; freeze on new long-term commitments; data
     and records preservation. Months 3–6: begin contract-unwind negotiations
     (subject to take-or-pay terms); plan bond defeasance; staff-transition
     plan (≈302 FTE, ~80% union). Year 1+: asset disposition (36 substations,
     interconnections, generation units); bond retirement/defeasance;
     completion of customer migration; final accounting.

9.3 — Entrenchment factors (R61):
     High. (a) Outstanding bond debt, including capital-appreciation bonds;
     (b) long-term take-or-pay wholesale supply obligations that cannot be
     walked away from cheaply; (c) the City's reliance on CPP for
     streetlighting and municipal load; (d) ~302 jobs, mostly union; (e) the
     standing benchmark-price policy rationale. Each makes removal harder than
     an operational timeline implies — an explicit R61 anti-entrenchment
     finding.

9.4 — Data disposition:
     Personal data (customer billing/usage): retain only as long as needed to
     close accounts and meet records-retention law, then dispose. Institutional
     records: archive per public-records law. Derived outputs: final bills and
     any collection records resolved or transferred (R60, R63). Audit logs:
     preserve for the dismantling review.

9.5 — Downstream effect reversibility:
     Propagated effects include outstanding customer balances, bond
     obligations held by bondholders, and CPP's share of jointly financed AMP
     obligations carried by other member municipalities. On termination,
     bond and supply obligations do not simply vanish — they require
     defeasance, buy-out, or assumption; AMP co-members would inherit
     propagation effects (R65). This is the core reversibility difficulty.

9.6 — Replacement feasibility (R51, R61):
     Electric service itself is replaceable: the competing investor-owned
     utility already serves much of Cleveland and could absorb load, so
     service continuity is feasible. The barrier is not service continuity
     but the stranded debt and take-or-pay obligations, which is where the
     R61 finding sits.

9.7 — Reversibility verification:
     Not rehearsed or simulated. The closest real-world test is the 1978–79
     episode, when the City declined to sell the utility (associated with the
     City's default that period) — i.e., dismantling was contemplated and not
     executed. The §9.1 timeline is therefore estimated, not verified (R43).
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): City Charter/ordinance (CPP exists as a City division; no sunset); the option of sale/privatization (historically contested - the "Muny Light" sale fight). Link: https://www.cpp.org/About/History — "In 1983 Muny Light and Power officially became Cleveland Public Power (CPP)."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The utility does not "end" in the ordinary sense; it persists as a City division and would change only through City action (sale/privatization has been politically contested historically); take-or-pay supply obligations may outlast governance changes. (Sources are the cited charter/ORC provisions and Cleveland Public Power's public reporting; the electric-lien question is recorded as UNKNOWN; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat sale/privatization as the realistic structural-change lever, constrained by existing supply contracts.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
      The City of Cleveland, a home-rule municipal corporation. Operating and
      structural authority rest with the Charter of the City of Cleveland (which
      establishes the Department of Public Utilities) and Cleveland City Council
      (which sets rates and appropriations by ordinance), under Ohio
      Constitution Article XVIII. The Mayor appoints the DPU Director, who
      appoints the CPP Commissioner. Not authorized or rate-regulated by PUCO.

10.2 — Date of current authorization:
      Standing authority; founded 1906. Most recent affirmative rate
      authorization: Cleveland City Council ordinance of November 2024
      (effective 2025 and 2026 — first base-rate increase since 1983).
      ANNOTATION: YAML `authorization_date` is set to UNKNOWN because no
      precise founding date is established; the founding year (1906) is recorded
      here.

10.3 — Authorization expiration date:
      None — standing authority with no statutory sunset or fixed term.
      ANNOTATION: under R28 (Expiration Default) and R57 (Expiration
      Enforcement), the absence of any expiration is itself a structural
      finding; YAML `expiration_date` is UNKNOWN because the schema offers no
      "none" value.

10.4 — Renewal interval:
      2 years. ANNOTATION: CPP has no statutory expiration, so per the bundle
      this is set to the most specific recurring re-decision that applies —
      the rate-review cycle (the 2024 ordinance set 2025–2026 rates, and CPP
      stated it would return to Council in 2026 for the following years,
      implying a ~2-year cycle). Alternatives a reviewer might prefer: the
      annual City budget/appropriation cycle (1 year) or the mayoral term
      (4 years). Within the SCBP-09 §V bound of 1–10 years.

10.5 — Renewal evidence declaration:
      [ ] Scope integrity   [ ] Harm compliance   [ ] Stop path integrity
      [ ] Dependency and capture   [ ] Reversibility
      ANNOTATION: not applicable in a third-party record — CPP has made no
      renewal-evidence commitment across the five domains. Left unmarked.

10.6 — Necessity-decay acknowledgment:
      [ ] Acknowledged
      ANNOTATION: not applicable in a third-party record (R62 acknowledgment
      is the authority's to make).

10.7 — Aggregate trigger threshold:
      Number of triggers: 10
      Within window of: 90 days
      ANNOTATION: non-consenting population (§2.3) ≈ 64,000 falls in the
      SCBP-09 §II band 1,000–100,000, whose bounds are 5–25 triggers in
      90 days. 10-in-90 sits in the lower-middle of that band.

10.8 — Aggregate threshold justification:
      Contestability: low — declared well below the §II ceiling of 25.

10.9 — Response time window:
      30 days (SCBP-09 §III default; within the 7–90 bound).

10.10 — Response window justification:
      Not required (not longer than 30 days).
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

> ANNOTATION: §11 records first-person publication commitments by the
> authority. In this third-party record the commitment boxes are left
> unmarked; the notes describe only what CPP is observed to publish.

```
11.1 — Citizen ledger publication:
       [ ] Quarterly  [ ] Annually  [ ] Other:
       Observed practice (not a commitment): CPP/DPU publishes annual audited
       financial statements; Council publishes rate ordinances and hearing
       records.
       Content commitments — left unmarked (third-party record).

11.2 — Threshold change log:
       Not committed (third-party record). No R08 threshold-change-log is
       maintained, as no harm thresholds have been declared by CPP.

11.3 — Interpretation change log:
       Not committed (third-party record).

11.4 — Renewal process visibility:
       [ ] Committed — left unmarked. ANNOTATION: rate changes are decided in
       public Council proceedings, but CPP has made no R37 renewal-independence
       commitment.

11.5 — Stop event log:
       [ ] Acknowledged — left unmarked (registry-side commitment; the
       authority has not confirmed understanding in this third-party record).
```

*Rules addressed: R08, R16, R17, R37, R38, R75.*

---

## SECTION 12 — Honesty assertions

> ANNOTATION: This is a `third_party` / `PUBLIC SOURCES ONLY` record. Per the
> bundle, all five §12 assertions are left unchecked and all five YAML flags
> are `false` — a third party cannot make these first-person commitments on
> Cleveland Public Power's behalf.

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
Submitted by (full name): Produced by AI (Claude) from public sources, per the
   Bounded Power Framework AI Registration Bundle (00-Reading/06-AI-Registration-Bundle.md).
Role / position within or relationship to the authority: Third party — no
   affiliation with, and no authorization from, Cleveland Public Power or the
   City of Cleveland. Structural diagnostic from public sources only.
Date: 2026-06-10
Contact for follow-up (email or other): Registry custodian (filer of record).
```

---

*Registered by: Cleveland Public Power (subject of analysis) — third-party-produced record.*

> ============================================================
> **PUBLIC SOURCES ONLY**
> Produced by a third party (AI) from public sources; not confirmed by
> Cleveland Public Power or the City of Cleveland. Harm thresholds, stop
> paths, and commitments herein are reconstructions, not the authority's
> declarations. If CPP files corrections about itself, this record is updated
> in place: `filed_by` → authority, `status` → ACTIVE, banner removed, and the
> transition logged in the Renewal Log.
> ============================================================
