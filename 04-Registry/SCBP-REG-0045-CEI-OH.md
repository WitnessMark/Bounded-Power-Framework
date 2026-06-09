---
mechanism_id: SCBP-REG-0045
mechanism_name: "The Cleveland Electric Illuminating Company"
authority_acronym: "CEI"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - economic
authority_classification: direct
country: US
region: OH
subregion: "Ashtabula, Cuyahoga, Geauga, Lake, and Lorain counties"
primary_postal_code: 44308
primary_address: "76 South Main Street, Akron, OH 44308"
primary_url: "https://www.firstenergycorp.com"
tax_id: "UNKNOWN"
registered_date: 2026-05-26
snapshot_date: 2026-05-26
last_reviewed_date: 2026-05-26
record_version: v1
authorization_date: UNKNOWN
expiration_date: UNKNOWN
renewal_interval_years: 3
funding_types:
  - self_funded_fee_for_service
  - private_for_profit
funding_concentration_max_pct: 100
affected_party_categories:
  - general_public
  - residents_of_geographic_area
  - customers
  - vulnerable_populations
  - non_consenting_third_parties
affected_population_estimate: 745000
non_consenting_population_estimate: 745000
entity_size: large
geographic_specificity: multi_county
geographic_reach: "Five Northeast Ohio counties (Ashtabula, Cuyahoga, Geauga, Lake, Lorain); PUCO-certified electric distribution territory"
aggregate_threshold_count: 15
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - bodily_harm
  - agency_impairment
  - ecological_damage
  - generational_binding
  - informational_sovereignty
  - bodily_harm_indirect
algorithmic_decision_systems_used: unknown_or_partial
dependency_count_type1: 3
dependency_count_type2: 4
dependency_count_type3: 2
capture_risk_identified: true
disclosure_completeness_assertion: false
update_obligation_committed: false
discoverability_acknowledged: false
burden_of_proof_acknowledged: false
anti_weaponization_acknowledged: false
---

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by an AI from publicly available information. It has **not** been confirmed, reviewed, or filed by the authority it describes. Every §4 threshold, stop path, and commitment below is a third-party reconstruction, not a declaration by the authority. If The Cleveland Electric Illuminating Company files corrections about itself, this record is updated in place.

# Bounded Power Framework — Mechanism Record

## The Cleveland Electric Illuminating Company (CEI)

---

## SECTION 1 — What is this authority?

> ANNOTATION: Scoping. This record is scoped to **The Cleveland Electric Illuminating Company (CEI)** — the regulated electric *distribution* utility — as a single bounded mechanism with one coercive ceiling (service connection/disconnection and tariffed charges within a certified monopoly territory). It is deliberately distinguished from (a) its corporate parent, **FirstEnergy Corp.**, which is a separate legal entity and the party that signed the 2021 federal Deferred Prosecution Agreement; (b) **FirstEnergy Service Company (FESC)**, the shared-services affiliate; and (c) the former generation affiliate **FirstEnergy Solutions / Energy Harbor**, which is a separate generation business. Conduct is attributed to the specific entity responsible throughout. A separate Mechanism Record would be appropriate for FirstEnergy Corp. as a coordinating/holding layer and for the transmission affiliate ATSI.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      The Illuminating Company (legal name: The Cleveland Electric
      Illuminating Company; commonly "CEI"). A FirstEnergy Corp.
      operating subsidiary.

1.2 — Functional description:
      CEI is the certified electric distribution utility for a defined
      Northeast Ohio territory. It owns and operates the physical
      delivery network — poles, overhead and underground conductors
      (the company reports approximately 11,000 miles of underground
      wire), transformers, and substations — that carries electricity
      to end-use premises. Within its certified territory it is the
      sole lawful provider of this distribution function; a customer
      cannot select an alternative wires company.

      In plain functional terms, CEI can:
      - connect, meter, and physically deliver electricity to roughly
        745,000 metered accounts;
      - bill regulated, PUCO-approved distribution charges, and (for
        customers who have not chosen a competitive supplier) the
        Standard Service Offer generation price as provider of last
        resort;
      - require security deposits and assess reconnection charges
        under its PUCO tariff;
      - disconnect electric service to a premises for nonpayment after
        at least 14 days' written notice (Ohio Adm. Code 4901:1-18-06),
        subject to winter, medical-certification, and low-income
        protections described in §3.2;
      - perform vegetation management within its rights-of-way and
        access premises to read meters and operate equipment.

      It does not generate electricity for retail customers (generation
      is competitive under Ohio's retail-choice regime), does not
      detain or physically restrain persons, and cannot impose criminal
      penalties.

1.3 — Authority classification:
     [X] Direct — issues binding directives (charges, deposits, and
         service disconnection) to customers within its territory.
     [ ] Indirect
     [ ] Both
     ANNOTATION: CEI also produces indirect-influence outputs (reliability
     statistics filed with the PUCO; the Standard Service Offer
     "price to compare" that anchors the competitive retail market).
     These are recorded in §3.5. The substantive coercive authority is
     direct, so the classification is direct; the indirect outputs are
     disclosed but do not change the primary classification.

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
     [ ] Other (describe):
     ANNOTATION: The substantive domain is regulated economic
     infrastructure. The YAML `domain` enum offers no "infrastructure"
     value, so `economic` is used there as the nearest enumerated value;
     the §1.4 Infrastructure box is checked to record the substance.

1.5 — Statutory or constitutional basis:
      - Ohio Revised Code Title 49, principally Ch. 4905 (public
        utilities regulation), Ch. 4909 (rates and charges), and
        Ch. 4928 (competitive retail electric service / restructuring),
        which separates regulated distribution from competitive
        generation.
      - Certified-territory framework, ORC 4933.81–4933.90, under which
        a single distribution utility is assigned an exclusive service
        territory.
      - Public Utilities Commission of Ohio (PUCO) certification,
        tariff, and Electric Security Plan / Standard Service Offer
        proceedings.
      - Ohio Adm. Code 4901:1-10 (electric service and safety
        standards) and 4901:1-18 (termination of residential service).
      - Federal Energy Regulatory Commission (FERC) jurisdiction over
        wholesale sales and interconnection; system operated within the
        PJM Interconnection regional market.
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): CEI's PUCO certification as the electric distribution utility for a defined NE Ohio territory (a FirstEnergy operating subsidiary); the delivery network (~11,000 mi underground wire, poles, transformers, substations); ~745,000 metered accounts; the PUCO tariff (distribution charges plus the Standard Service Offer as provider of last resort; deposits/reconnection; disconnection for nonpayment after >=14 days under OAC 4901:1-18-06).
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and the "direct" classification verified against CEI's PUCO tariff and the Ohio Adm. Code; within its certified territory CEI is the sole lawful distribution provider (a regulated monopoly) - a customer cannot choose an alternative wires company. Scale and territory verified against public sources. (Sources are CEI's PUCO tariff/regulatory framework, the documented HB 6 record and PUCO orders, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note generation is competitive (CEI is distribution-only); the record records the monopoly distribution function as the bounded mechanism.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [X] General public (no opt-in required to be affected)
     [X] Residents of defined geographic area (specify): occupants of
         premises in CEI's certified territory across Ashtabula,
         Cuyahoga, Geauga, Lake, and Lorain counties
     [X] Customers / voluntary service users
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [ ] Criminal justice involved individuals
     [ ] Children / minors
     [X] Vulnerable populations (specify): low-income households,
         medical-equipment-dependent residents, and households in the
         highest-poverty counties in the service area (the January 2026
         settlement prioritized weatherization funds for Cuyahoga and
         Ashtabula among others)
     [ ] Future generations (long-duration environmental or financial impact)
     [X] Non-consenting third parties (describe): every premises that
         requires grid electricity within the certified territory is
         served only by CEI's wires regardless of preference

2.2 — Approximate number of people directly affected:
      Approximately 745,000 metered accounts (the figure used in the
      PUCO's November 2025 rate order). Sources variously report
      745,000–755,000 customers.
      ANNOTATION: Accounts are not persons. A residential account
      typically represents a household, so the count of individuals
      affected is materially larger than 745,000. The account figure is
      used as the conservative, directly sourced number.

2.3 — Of the affected population, what number/proportion are
      non-consenting:
      Effectively the entire served population — on the order of
      745,000 accounts. The distribution function is a certified
      monopoly: a customer may choose a competitive *generation*
      supplier, but cannot choose a different *distribution* (wires)
      company and cannot, in a modern urban/suburban setting,
      meaningfully exit grid electricity. Under the framework's test
      ("can they meaningfully leave," not "did they sign up"), the
      distribution relationship is non-consenting for substantially the
      whole base.
      ANNOTATION: This §2.3 figure governs the §10.7 aggregate-threshold
      band (SCBP-09 §II), placing CEI in the 100,000–1,000,000
      non-consenting band.

2.4 — Vulnerable population specifics:
      [X] Children (under age of majority): present in served
          households; not separately targeted by the authority.
      [ ] Patients during medical care
      [X] Persons unable to advocate for themselves due to disability,
          incapacity, or circumstance: medical-equipment-dependent
          residents for whom loss of electric service is a bodily-harm
          pathway.
      [ ] Detained or confined persons
      [ ] Persons in coercive economic relationships
      Protective measures observed in public sources: Ohio's medical
      certification process (deferral of disconnection), the PUCO Winter
      Reconnect Order, PIPP Plus (Percentage of Income Payment Plan),
      and utility hardship funds (e.g., the CEI Co-Op Fuel Fund). These
      are regulatory protections, not CEI-originated commitments.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): The ~745,000 metered accounts and the premises/occupants they serve within the certified territory; the record's affected/non-consenting estimates.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is the ~745,000 metered accounts and the premises they serve; all are non-consenting in the framework's sense (no alternative distribution provider exists in the certified territory). The figure anchors the §10.7 threshold range. (Sources are CEI's PUCO tariff/regulatory framework, the documented HB 6 record and PUCO orders, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could distinguish accounts from the larger number of occupants behind them; the record uses the metered-account count as the anchor.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      [ ] Single municipality
      [ ] Multi-municipality
      [ ] Single county/parish
      [X] Multi-county (specify each): Ashtabula, Cuyahoga, Geauga,
          Lake, and Lorain counties, Ohio (the PUCO-certified
          distribution territory; the territory covers portions, not
          the entirety, of some of these counties)
      [ ] Single state/province
      [ ] Multi-state/multi-province
      [ ] Single nation
      [ ] Multi-national
      [ ] Global

3.2 — Coercive ceiling:
      Strongest action against a person or premises: physical
      disconnection of electric distribution service.
      - Disconnection for nonpayment requires at least 14 days' written
        notice (Ohio Adm. Code 4901:1-18-06); may occur only during
        business hours and not on the day before a day on which
        reconnection cannot be performed.
      - Disconnection is constrained by the annual PUCO Winter Reconnect
        Order (covering roughly mid-October through April 15), which
        lets a customer retain or restore service by paying a capped
        amount (set at $175 in recent seasons) plus a capped
        reconnection charge (recent orders cap this near $36 per
        utility, with any balance billed the following month).
      - Disconnection is deferred for medically certified accounts and
        is constrained for PIPP Plus participants.
      Financial ceiling: imposition of PUCO-approved tariff distribution
      charges, security deposits, late-payment charges, and reconnection
      charges. Generation charges apply only to non-shopping (Standard
      Service Offer) customers and are set through PUCO-supervised
      competitive procurement, not by CEI discretion.
      Bounds: CEI cannot detain, arrest, or physically restrain;
      cannot impose criminal penalties; cannot garnish wages without
      independent court process; cannot change rates without PUCO
      approval; cannot extend service beyond its certified territory.

3.3 — Resource ceiling:
      Maximum operating budget: UNKNOWN from the level of public
      summary used here. CEI files audited consolidated financial
      statements (most recently for the year ended December 31, 2024);
      a precise operating-budget ceiling should be read from those
      filings rather than estimated.
      Maximum staff (FTE): UNKNOWN. Corporate, legal, financial, and
      many operational functions are provided by the shared-services
      affiliate FirstEnergy Service Company (FESC) rather than by CEI
      headcount, so a standalone FTE figure is not cleanly available
      from public summaries.
      Maximum data systems and data volume: physical and metering plant
      includes approximately 11,000 miles of underground wire and an
      overhead distribution network; the company reports having
      installed more than 150,000 smart (AMI) meters in Cuyahoga County
      since 2020, producing granular interval-usage data.

3.4 — Explicit exclusions — what this authority may NOT do:
      [X] Geographic exclusions: may not provide distribution service
          outside its PUCO-certified territory (ORC 4933.81 et seq.).
      [X] Action exclusions: may not detain, arrest, or use physical
          force; may not disconnect without the statutory notice and
          procedures; may not disconnect medically certified accounts
          or violate winter-season protections; may not criminally
          sanction customers.
      [X] Data exclusions: AMI/usage data collection and sharing are
          bounded by tariff and PUCO rules.
          ANNOTATION: The precise contractual/tariff limits on selling
          or sharing personal usage data are not fully resolved from the
          public sources used here; marked as a candidate exclusion.
      [X] Procedural exclusions: may not implement rate or rider changes
          without PUCO approval; corporate-separation rules (ORC 4928.17
          and PUCO orders) bar using regulated distribution charges to
          subsidize unregulated affiliates — the specific prohibition the
          PUCO found violated (see §8.5).
      [X] Temporal exclusions: disconnections for nonpayment are limited
          to business hours and barred immediately before non-service
          days (Ohio Adm. Code 4901:1-18-06).
      [ ] Other exclusions:
      ANNOTATION: All five exclusion categories are populated, exceeding
      the SCBP-09 §IX-E Dimension-1 floor of four.

3.5 — Indirect influence boundaries:
      - Reliability statistics (e.g., SAIDI/SAIFI service-quality
        indices) reported to the PUCO: used by the regulator and
        intervenors to evaluate service adequacy and to set or contest
        capital-investment recovery.
      - The Standard Service Offer "price to compare": used by retail
        customers and competitive suppliers as the benchmark that shapes
        whether and to whom customers switch suppliers.
      - Outage-management and restoration prioritization: shapes which
        areas regain power first during system events, with downstream
        economic and safety effects.

3.6 — Anti-proxy declaration:
      Reconstructed candidate exclusions (third-party, not authority
      commitments): CEI should not use affiliate channels (FESC, the
      parent, or rider mechanisms) to recover unregulated-generation or
      parent-company costs through regulated distribution charges — the
      proxy pathway the PUCO found realized through the Distribution
      Modernization Rider (see §8.5). It should not use vendor or
      affiliate intermediaries to achieve an effect (cross-subsidy of
      unregulated business) it is barred from producing directly under
      corporate-separation law (R64, R66, R74).
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): The PUCO tariff and Ohio Adm. Code (connect/meter/deliver; bill PUCO-approved distribution charges and the SSO generation price as provider of last resort; require deposits/reconnection charges; disconnect for nonpayment after >=14 days under OAC 4901:1-18-06); the limit that it cannot set its own rates unilaterally (PUCO approves).
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is a regulated monopoly's service control - connect/meter/deliver, bill PUCO-approved charges, require deposits/reconnection charges, and disconnect for nonpayment - bounded by the PUCO tariff and the Ohio Adm. Code (incl. winter-reconnection and medical-certification protections). Rates are PUCO-approved, not unilateral. (Sources are CEI's PUCO tariff/regulatory framework, the documented HB 6 record and PUCO orders, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight disconnection (loss of an essential service) as the heaviest edge; the record records it within the regulated service-control ceiling.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION: In this third-party record, every threshold below is a
> reconstructed candidate — an observable condition a reviewer could
> adopt — not a value CEI has declared or committed to.

```
4.1 — Bodily harm threshold:
      Direct pathway: contact with energized downed conductors,
      substation or equipment fires, and electrical-contact injuries to
      the public or workers.
      Candidate threshold: any public electrical-contact fatality, or a
      year-over-year increase in serious electrical-contact injuries or
      equipment-caused ignitions attributable to distribution-asset
      condition, triggers stop review.
      [ ] Not applicable

4.2 — Agency impairment threshold:
      Loss of electric service removes the ability to communicate, run
      medical and assistive devices, refrigerate medication, heat or
      cool a dwelling, and participate in work and civic life.
      Candidate threshold: residential disconnections for nonpayment in
      any rolling 90-day period exceeding a defined share of accounts,
      or any confirmed disconnection of a medically certified or
      PIPP-Plus-protected account in violation of Ohio Adm. Code
      4901:1-18, triggers review.
      [ ] Not applicable

4.3 — Ecological damage threshold:
      Reversible sub-threshold cost (candidate): reportable releases of
      transformer dielectric fluid or SF6 switchgear gas above
      regulatory reporting thresholds; herbicide application in
      vegetation management exceeding label or permit conditions.
      [ ] Not applicable

      Irreversible ecological floor (R82):
      [X] None — basis: CEI operates the distribution (delivery)
          function only. Electricity generation, and the fuel-cycle and
          emissions pathways that could accumulate toward an irreversible
          ecological threshold, sit with separate generation entities,
          not with CEI. CEI's distribution activities do not, on the
          public record, authorize, cause, or accumulate toward crossing
          a defined irreversible ecological threshold.
      [ ] One or more identified

4.4 — Generational binding threshold:
      Securitization: CEI formed CEI Funding LLC in 2012 to issue
      phase-in recovery bonds, repaid by irrevocable, non-bypassable
      usage-based charges on retail customers in CEI's territory. Such
      charges bind future ratepayers to recover past costs and persist
      independently of CEI's general credit.
      Candidate threshold: issuance of new non-bypassable, multi-year
      ratepayer-backed securitization beyond amounts authorized by the
      PUCO, or extension of a recovery period, triggers review.
      [ ] Not applicable

4.5 — Communicative suppression threshold:
      [X] Not applicable — justification: CEI's distribution function
          does not monopolize or suppress information the public needs
          to protect itself. The disclosure-integrity failures
          surrounding cost allocation are recorded as a capture and
          auditability matter under §6.4, §8.2, and §8.5 rather than as
          a communicative-suppression harm. A contesting party may file
          a Challenge under SCBP-08.

4.6 — Informational sovereignty threshold:
      Advanced metering produces granular, time-stamped household
      consumption data capable of indefinite indexing of occupancy and
      behavior patterns.
      Candidate threshold: retention of individual interval-usage data
      beyond the period necessary for billing and service, or sharing of
      individual usage data outside authorized purposes, triggers review.
      [ ] Not applicable

4.7 — Additional harm thresholds:
      Category name: Service reliability degradation (sustained
      inadequate service).
      Threshold (candidate): any distribution circuit or substation
      remaining among the company's worst-performing for two or more
      consecutive reporting periods without a remediation plan, or
      reliability indices for an area exceeding PUCO benchmarks — the
      pattern the PUCO identified in the Lakewood / West Park area in
      July 2025 (see §8.5).

4.8 — Threshold change-log commitment:
      [ ] Yes — committed
      [X] Cannot commit — explain: This is a third-party record; CEI has
          not made an R08 threshold change-log commitment to this
          registry. Left for the authority to assert if it files.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — PUCO regulatory order; Judicial review; Legislative and municipal structural exit; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — PUCO regulatory order; Judicial review; Legislative and municipal structural exit; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — PUCO regulatory order; Judicial review; Legislative and municipal structural exit; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — PUCO regulatory order; Judicial review; Legislative and municipal structural exit; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4; safeguard: independent stop paths declared in §5 — PUCO regulatory order; Judicial review; Legislative and municipal structural exit; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: generational-binding pathway (§4.4); safeguard: independent stop paths declared in §5 — PUCO regulatory order; Judicial review; Legislative and municipal structural exit; none may rely on an emergency/necessity exception (R83).

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption Rule), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): Bodily: electrical-contact fatality and disconnection-linked harm (esp. medically-certified accounts, winter); agency impairment: residential disconnections for nonpayment above a benchmark; informational: interval-usage data enabling occupancy indexing; generational binding: non-bypassable multi-year ratepayer charges; the DOCUMENTED HB 6 matter - CEI was one of the three FirstEnergy Ohio utilities whose customer-funded charges PUCO found "contributed to the conduct giving rise to" the $60M bribery scheme (Householder convicted, 20-yr sentence; FirstEnergy's $230M deferred prosecution; PUCO ordered ~$250M+ in refunds/forfeitures, Nov 2025/Jan 2026).
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates anchored to documented matters - bodily (electrical-contact and disconnection-linked harm), agency impairment (excess disconnections), informational (usage-data occupancy indexing), generational binding (non-bypassable multi-year charges), and the regulatory-capture/corruption pathway documented in the HB 6 scandal, in which CEI's customer charges were the conduit PUCO penalized. (Sources are CEI's PUCO tariff/regulatory framework, the documented HB 6 record and PUCO orders, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the HB 6 conduct was the parent's (FirstEnergy) and aimed at a generation bailout, with CEI as the rate-collection vehicle; the record records CEI's role as the customer-charge conduit PUCO penalized.
```

---

## SECTION 5 — What stops it?

> ANNOTATION: Stop paths below are reconstructed from the public
> structure of Ohio utility regulation. CEI has not declared them.

```
STOP PATH 1 — PUCO regulatory order
  Who can activate it: The Public Utilities Commission of Ohio, on a
    customer or intervenor complaint, on staff investigation, or on the
    Commission's own motion. The Office of the Ohio Consumers' Counsel
    (OCC) may initiate or intervene on behalf of residential customers.
  Trigger condition (both): service-adequacy violation, tariff or rate
    violation, corporate-separation violation, or safety violation
    (judgment- and threshold-based).
  What "stopped" means: the PUCO can order remediation, suspend or
    modify the tariff / Electric Security Plan, order refunds and
    restitution, impose civil forfeitures, condition the certificate,
    and direct specific service-quality fixes.
  Independence justification: the PUCO is the state regulator,
    structurally separate from CEI in funding, staffing, and authority.
    (A capture-risk qualification is recorded in §6.4 and §8.5.)
  Post-stop review process and timeline: docketed Commission proceeding
    with hearings, orders, and statutory rehearing; reviewable on appeal.

STOP PATH 2 — Judicial review
  Who can activate it: The Supreme Court of Ohio (which hears appeals of
    PUCO orders); courts of general jurisdiction for tort, contract, and
    injunctive matters. Any party with standing may file.
  Trigger condition (both): appeal of a PUCO order; suit alleging unlawful
    conduct or seeking an injunction.
  What "stopped" means: a court can vacate or remand PUCO orders and can
    enjoin specific conduct.
  Independence justification: the judiciary is independent of both CEI
    and the PUCO.
  Post-stop review process and timeline: ordinary appellate and trial
    procedure and timelines.

STOP PATH 3 — Legislative and municipal structural exit
  Who can activate it: the Ohio General Assembly (which can amend the
    certified-territory and retail-choice statutes) and municipalities
    (which retain home-rule authority to operate municipal electric
    systems — Cleveland Public Power already operates in parts of
    Cleveland — and to form governmental aggregation for generation
    supply, e.g., the City of Cleveland aggregation administered through
    SOPEC).
  Trigger condition (both): statutory change to the franchise/territory
    regime; a municipal decision to expand municipal distribution or to
    aggregate supply.
  What "stopped" means: contraction or removal of CEI's exclusive
    franchise in an area; migration of supply away from the Standard
    Service Offer; in the limit, transfer of distribution service to a
    municipal operator.
  Independence justification: the legislature and municipalities are
    independent of CEI and act without its consent.
  ANNOTATION: This path is asymmetric. Supply-side exit (choosing a
  competitive generation supplier or municipal aggregation) is readily
  available and low-friction. Distribution-side exit (replacing CEI's
  wires with a municipal system) is high-friction and capital-intensive
  because of sunk physical plant — this is the entrenchment finding
  recorded at §5.5, §6.5, and §9.

5.4 — Penalty for activating stop:
      [X] Confirmed — no penalty applies: Ohio law provides the right to
          complain to the PUCO and to be represented by the OCC; good-faith
          complaints and appeals carry no procedural or financial penalty.
      [ ] Exception claimed

5.5 — Stop-path independence verification:
      [X] Yes — explain how: PUCO action, judicial review, and
          legislative/municipal action can each proceed without CEI's
          cooperation. STRUCTURAL FINDING (R61): while the regulatory,
          judicial, and supply-side paths are genuinely independent and
          low-friction, full distribution-side cessation is not
          low-friction; CEI's physical embedding makes wholesale removal
          impractical without a successor operator. This is disclosed,
          not resolved.
      [ ] No

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged
      ANNOTATION: Third-party record; CEI has not made this acknowledgment.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): PUCO (rate/tariff regulation, disconnection rules, and - as the HB 6 orders show - restitution/penalty enforcement); the Ohio Consumers' Counsel (residential ratepayer advocate); the courts and federal prosecutors (the HB 6 prosecutions); FERC (transmission); the OAC disconnection protections (winter, medical certification).
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from PUCO (rate regulation, disconnection rules, and the HB 6 restitution/penalty orders), the Ohio Consumers' Counsel, the courts and federal prosecutors, FERC, and the OAC's disconnection protections. The HB 6 scandal shows PUCO was itself compromised (its chair implicated) before becoming the enforcement stop - a documented capture-then-correction dynamic. (Sources are CEI's PUCO tariff/regulatory framework, the documented HB 6 record and PUCO orders, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the primary regulator was itself captured during HB 6; the record records both the capture and the eventual enforcement.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under this
      authority):
      1. Vegetation-management contractors (publicly named examples
         include Asplundh, Davey Tree, and Penn Line) — perform
         right-of-way tree work under CEI direction.
         Compensation: [X] Other — describe: contracted forestry
         services under company direction; specific fee basis not
         resolved from public sources.
      2. FirstEnergy Service Company (FESC) — provides legal, financial,
         and corporate support services operationalized as CEI's own.
         Compensation: [X] Other — describe: intercompany shared-services
         charges allocated among FirstEnergy operating companies.
         ANNOTATION: The mechanism by which costs are allocated through
         affiliate channels is the same surface implicated in the
         corporate-separation findings at §8.5.
      3. Metering / AMI and field-service contractors — meter
         installation, reads, and field operations including connections
         and disconnections.
         Compensation: [X] Other — describe: contracted field services;
         specific fee basis not resolved from public sources.

6.2 — Type 2 dependencies (independent authorities with a structural
      relationship):
      1. Public Utilities Commission of Ohio (PUCO) — regulator; upstream
         (CEI's rates, tariff, and certificate depend on its decisions).
      2. PJM Interconnection — regional transmission organization /
         wholesale market operator; upstream (system operation and
         wholesale energy).
      3. American Transmission Systems, Inc. (ATSI) — FirstEnergy
         transmission affiliate owning regional transmission facilities;
         upstream (physical delivery into CEI's distribution system).
      4. Competitive retail electric suppliers — downstream (they depend
         on CEI's wires and billing to reach customers who have switched).
      ANNOTATION: The Office of the Ohio Consumers' Counsel is a further
      structurally related body; it acts principally through the PUCO
      process and is folded into Stop Path 1 rather than counted again.

6.3 — Type 3 dependencies (infrastructure whose failure would
      compromise stop paths or auditability):
      1. Metering (AMI) and reliability-reporting data systems — if the
         data CEI controls (interval usage, SAIDI/SAIFI inputs, outage
         records) is unavailable or unverifiable, the PUCO stop path
         loses the evidentiary basis to evaluate service adequacy.
      2. Billing and cost-allocation / financial-records systems — if
         these records are incomplete or opaque, the corporate-separation
         and rate-prudence reviews that anchor Stop Paths 1 and 2 are
         compromised. The 2025 PUCO proceedings noted costs that auditors
         found misallocated or undocumented (see §8.5), illustrating this
         dependency in practice.

6.4 — Capture risk identification:
      [ ] No
      [X] Yes — identify and describe the structural risk:
          a) Parent control. FirstEnergy Corp. owns CEI entirely and,
             through FESC, provides shared services and capital direction.
             The funding base is a single captive ratepayer population
             within a monopoly territory (reflected as
             funding_concentration_max_pct: 100).
          b) Cross-subsidy pathway (adjudicated). In orders issued
             November 19, 2025, the PUCO found that CEI, Ohio Edison, and
             Toledo Edison did not adhere to the 2016 order authorizing
             the Distribution Modernization Rider — money collected from
             customers in 2017–2019 was used in a manner the Commission
             found subsidized FirstEnergy's unregulated generation
             business, in violation of Ohio law and Commission orders.
             This is the capture pathway realized in fact.
          c) Regulatory-capture exposure (alleged; not adjudicated).
             FirstEnergy Corp. admitted in its July 21, 2021 federal
             Deferred Prosecution Agreement that it paid $4.3 million to
             Sam Randazzo around the time he became PUCO chairman. Randazzo
             was later indicted on state and federal charges, pleaded not
             guilty, and died in April 2024 before any trial; his charges
             were never adjudicated. Former FirstEnergy executives Charles
             Jones and Michael Dowling face state charges arising from the
             same matter; as of this record they have pleaded not guilty
             and their trial is ongoing — these are allegations, not
             adjudicated findings. The admitted payor is FirstEnergy Corp.;
             the favorable treatment occurred at the PUCO. None of this
             conduct is attributed to CEI as the entity; it is recorded
             here because it bears directly on the independence of CEI's
             primary stop path (Stop Path 1).

6.5 — Reversibility-affecting dependencies:
      Sunk physical plant (substations, overhead and underground
      networks) and the CEI Funding LLC securitization charges most
      strongly affect reversibility: their presence is what makes
      dismantling impractical without a successor operator (§9.3).

6.6 — Coordination disclosures:
      CEI is one of three FirstEnergy Ohio operating utilities (with Ohio
      Edison and Toledo Edison) that file and litigate jointly before the
      PUCO and share FESC services. The 2025 PUCO orders and the January
      2026 settlement treated the three together. Under R55 and R59, this
      coordinated operation is relevant to whether the three are evaluated
      as components of a single FirstEnergy Ohio authority function;
      flagged for the parent/coordinating-layer record noted in §1.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: Third-party record; the authority has not asserted this.

6.8 — External authority operationalization (R72):
      - PJM Interconnection makes wholesale dispatch and system-operation
        decisions that CEI operationalizes in delivery; customers
        experience CEI service but the underlying market decision is PJM's,
        and a customer generally cannot distinguish the two.
      - Standard Service Offer generation prices are set through
        PUCO-supervised competitive procurement; CEI bills the result to
        non-shopping customers as a pass-through.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): PUCO certification/tariff (the franchise to operate); FirstEnergy (parent) capital and shared services; the transmission grid (FERC/PJM); generation suppliers (for the Standard Service Offer); the physical distribution network.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: the PUCO franchise, parent capital and shared services, the FERC/PJM transmission grid, generation suppliers for the SSO, and the physical network. (Sources are CEI's PUCO tariff/regulatory framework, the documented HB 6 record and PUCO orders, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the parent-company dependency was the channel through which the HB 6 conduct reached CEI's customers; the record records it among the dependencies.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      Reconstructed from public sources (publication status as observed):
      - Reliability indices (SAIDI, SAIFI, CAIDI), per-circuit and
        system: filed with the PUCO. Aggregate publication: Y (via PUCO
        filings). Individual: N. Methodology: partial.
      - Advanced metering interval-usage data: source for billing and
        load analysis. Aggregate: partial. Individual: N. Methodology: N.
      - Load forecasts and capital-investment prioritization. Aggregate:
        partial. Individual: N. Methodology: partial.
      - Vegetation-management prioritization (outage-pattern review).
        Aggregate: N. Individual: N. Methodology: N.
      - Regulated/unregulated cost allocation. Aggregate: partial.
        Individual: N. Methodology: partial.
        ANNOTATION: SCBP-09 §IX-C flags low aggregate + low methodology
        publication as an R67 auditability concern. The 2025 PUCO findings
        that auditors could not fully document certain allocated costs
        indicate this concern has materialized for the cost-allocation
        metric.

7.2 — Indirect signals:
      Parent-company financial objectives, intercompany service
      arrangements through FESC, and capital-allocation priorities set
      above the operating-company level influence which investments and
      programs CEI pursues, beyond any single published metric.

7.3 — Algorithmic decision systems:
      [X] Yes — name the system, describe, vendor, auditability: outage
          management, AMI analytics, and outage-pattern-based prioritization
          for hardening and vegetation work are used; specific systems,
          vendors, and auditability provisions are not documented in the
          public sources used here.
      [ ] No
      ANNOTATION: Recorded as algorithmic_decision_systems_used:
      unknown_or_partial — substantively used but not publicly specified.

7.4 — Outcome-versus-declaration check:
      [ ] Committed
      [X] Cannot commit — explain: third-party record; CEI has made no
          R79/R80 outcome-versus-declaration commitment to this registry.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): PUCO filings and rate cases; reliability/outage metrics (SAIDI/SAIFI); disconnection data; the HB 6 audit and restitution record.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are PUCO filings and rate cases, reliability/outage metrics, disconnection data, and the HB 6 audit/restitution record; PUCO proceedings are the primary public window. (Sources are CEI's PUCO tariff/regulatory framework, the documented HB 6 record and PUCO orders, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the HB 6 audits revealed cost-allocation that routine filings had not surfaced; the record records both.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      PUCO service-quality and reliability reporting requirements, rate
      and Electric Security Plan reviews, and management/financial audits
      function as the external drift-detection mechanism. These are
      operated by the regulator, not by CEI, and recur on regulatory
      cycles.

8.2 — Capture risk monitoring:
      Corporate-separation auditing under ORC 4928.17 and PUCO orders is
      the standing capture-monitoring mechanism. It is the mechanism that
      surfaced the Distribution Modernization Rider findings (§8.5).
      Regulatory-capture exposure at the regulator level is described in
      §6.4(c) with its precise (largely unadjudicated) legal status.

8.3 — Audit interfaces:
      - Published proactively: rate cases, tariffs, reliability filings,
        and orders are public in PUCO dockets; audited consolidated
        financial statements are published.
      - Available on request / through process: discovery and audit
        records within PUCO proceedings.
      - Restricted: granular individual usage data; certain vendor and
        internal cost detail.

8.4 — Adversarial exposure (R81):
      Substantial. An external party can evaluate scope, coercive ceiling,
      dependencies, and stop capability from public PUCO dockets, the
      certified-territory statutes, and financial filings. The documented
      gap is cost-allocation transparency: auditors in the 2025
      proceedings identified costs that were misallocated or lacked
      documentation, indicating that the regulated/unregulated boundary
      was not fully externally evaluable at the time.

8.5 — Known structural failure modes:
      a) Corporate-separation breach (ADJUDICATED, regulatory). In orders
         dated November 19, 2025, the PUCO found CEI, Ohio Edison, and
         Toledo Edison in violation of Ohio law, PUCO regulations, and
         PUCO orders concerning the Distribution Modernization Rider
         (2017–2019) and ordered approximately $250.7 million in
         refunds/restitution and civil forfeitures (the refund component
         set at treble the $60 million identified in the federal matter,
         plus about $6.64 million in misallocated or undocumented costs
         with interest). On January 7, 2026, the PUCO approved a
         settlement totaling about $275 million — roughly $249 million in
         customer restitution from the three utilities over three billing
         cycles, $20 million for low-income programs, a $6.6 million
         refund plus interest, and $5 million to the Retail Energy Supply
         Association — resolving four proceedings (Corporate Separation
         Rider, Rider DMR, Rider DCR, and the Political and Charitable
         Spending review).
      b) Underlying bribery scheme (ADMITTED by the parent). FirstEnergy
         Corp. entered a federal Deferred Prosecution Agreement on
         July 21, 2021, admitting a roughly $60 million scheme and paying
         a $230 million penalty; the scheme served its then-generation
         affiliate (FirstEnergy Solutions, now Energy Harbor). Former
         Ohio House Speaker Larry Householder was convicted in 2023. This
         conduct is attributed to FirstEnergy Corp., not to CEI.
      c) Pending criminal matter (NOT adjudicated). Former FirstEnergy
         executives Charles Jones and Michael Dowling face state
         racketeering and bribery charges; as of this record they have
         pleaded not guilty and trial is ongoing. Former PUCO chairman
         Sam Randazzo's related charges were never adjudicated (he died in
         April 2024). Stated here as allegations, with status.
      d) Localized reliability failure (PENDING regulatory). In July 2025
         the PUCO issued a "notice of probable non-compliance" to
         FirstEnergy (doing business as CEI), stating that the utility had
         likely failed its obligation to furnish adequate service in and
         around Lakewood and the West Park area of Cleveland, citing
         substation equipment failures and circuits that had been among
         the worst-performing for years. The investigation was ongoing;
         no final finding had issued as of this record.

8.6 — Trade-secret / confidentiality declarations:
      - Restricted categories: granular individual usage data; certain
        vendor pricing and internal cost detail.
      - Source of restriction: a mix of competitive/commercial and
        privacy grounds (not fully specified in public sources).
      - Auditability mitigation: aggregate reliability and financial
        disclosure; PUCO audit access within proceedings.
      - R67 floor: the cost-allocation findings in §8.5 indicate the R67
        minimum-auditability floor for the dependencies/effect dimensions
        was not fully met during 2017–2019; subsequent audits and orders
        were the corrective mechanism. Flagged for stakeholder review.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): PUCO; the Ohio Consumers' Counsel; FERC; the courts and federal prosecutors (HB 6); the SEC (FirstEnergy's $100M settlement); the press.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from PUCO, the Ohio Consumers' Counsel, FERC, the courts/prosecutors, the SEC, and the press - the HB 6 scandal drew unusually intense multi-forum scrutiny that routine utility oversight had not. (Sources are CEI's PUCO tariff/regulatory framework, the documented HB 6 record and PUCO orders, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the HB 6 oversight was largely after-the-fact (prosecution and restitution); the record records the regulatory and criminal-justice forums together.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      Not expressible as simple cessation. Electric distribution is
      essential service that cannot lawfully be terminated and left
      unserved; "ending" CEI means transferring its distribution function
      to a successor operator (a municipal utility or another regulated
      utility). A realistic transfer is multi-year.
      ANNOTATION: A specific duration is required by SCBP-09 §IX-E
      Dimension 6, but cessation-without-successor is not a permissible
      outcome for essential infrastructure. The honest declaration is a
      transfer measured in years, estimated at 36+ months, not a
      shutdown. This is recorded as an estimate, not a verified value.

9.2 — Dismantling process:
      Staged transfer rather than wind-down: (week 1) PUCO order
      initiating transfer and continuity-of-service safeguards; (months
      1–3) successor-operator designation and asset/valuation process;
      (months 3–24+) physical and operational handover of network,
      metering, billing, and customer records; securitization obligations
      addressed; (closing) certificate reassigned. Service continuity is
      maintained throughout.

9.3 — Entrenchment factors:
      High. Sunk physical plant (substations, ~11,000 miles of
      underground wire, overhead network) cannot be relocated; natural
      monopoly economics make duplicate networks impractical; CEI Funding
      LLC securitization imposes irrevocable, non-bypassable charges on
      customers that survive independently of CEI's continuation. Under
      R61 this level of embedding is itself a structural finding.

9.4 — Data disposition:
      - Personal data (usage, billing, payment history): transferred to
        the successor operator under PUCO supervision, or purged where no
        longer necessary.
      - Institutional records: retained/transferred per regulatory
        record-keeping rules.
      - Derived outputs (collections records, credit-bureau reporting):
        require correction/propagation handling (R63, R65).
      - Audit logs: preserved for regulatory continuity.

9.5 — Downstream effect reversibility:
      Non-bypassable securitization charges and any adverse credit /
      collections records propagated to credit bureaus are the principal
      downstream effects. On any termination or transfer, reversing or
      reassigning these requires affirmative action (R63, R65); they do
      not lapse automatically.

9.6 — Replacement feasibility:
      Replaceable only by a municipal distribution utility (a model that
      already exists locally in Cleveland Public Power) or by sale to
      another regulated utility. Structural barriers are the sunk plant,
      securitization obligations, and continuity-of-service requirements
      (R51, R61). No replacement is feasible without a designated successor.

9.7 — Reversibility verification:
      No public record of a rehearsed or simulated transfer/dismantling.
      The §9.1 estimate is therefore treated as estimated, not verified
      (R43).
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): PUCO certification (a regulated franchise that does not lapse ordinarily); structural change via PUCO/legislative action or corporate restructuring of FirstEnergy; no sunset.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The utility does not "end" in the ordinary sense; it persists by PUCO certification, with structural change coming via PUCO/legislative action or corporate restructuring of the parent - not sunset. (Sources are CEI's PUCO tariff/regulatory framework, the documented HB 6 record and PUCO orders, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat a PUCO franchise modification or FirstEnergy restructuring as the realistic structural-change levers.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       The Public Utilities Commission of Ohio (certificate, tariff, and
       Electric Security Plan), under authority of the Ohio General
       Assembly (ORC Title 49). FERC for wholesale/transmission matters.

10.2 — Date of current authorization:
       UNKNOWN as a single date. CEI has operated continuously since the
       19th century (the CEI name dates to 1894) and is authorized on a
       rolling basis through successive PUCO tariff and Electric Security
       Plan / rate proceedings rather than a single dated grant.

10.3 — Authorization expiration date:
       UNKNOWN / none. The distribution authority is standing; it has no
       statutory sunset. Individual Electric Security Plans and rate
       schedules have defined terms and are periodically re-decided.

10.4 — Renewal interval:
       3 years.
       ANNOTATION: CEI has no statutory expiration. Per SCBP-09 §V and the
       bundle's instruction to use the most specific recurring
       re-decision, this is set to the Electric Security Plan / rate-review
       cadence (commonly multi-year; FirstEnergy indicated it would file a
       new Ohio rate case in early 2026 following the late-2025 order). 3
       years is within the SCBP-09 §V bounds of 1–10.

10.5 — Renewal evidence declaration:
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: Third-party record; CEI has not made these
       commitments. Left unchecked for the authority to assert. (Note:
       comparable evidence is in practice produced within PUCO rate and
       audit proceedings, but that is regulatory process, not an R47
       commitment to this registry.)

10.6 — Necessity-decay acknowledgment:
       [ ] Acknowledged
       ANNOTATION: Third-party record; not acknowledged by the authority.

10.7 — Aggregate trigger threshold:
       Number of triggers: 15
       Within window of: 90 days
       ANNOTATION: §2.3 non-consenting population (~745,000) places CEI
       in the SCBP-09 §II band 100,000–1,000,000, for which the bounds are
       10–50 triggers in 90 days. 15 in 90 days sits low in that band.

10.8 — Aggregate threshold justification:
       Contestability: low. 15 in 90 days is near the floor of the
       applicable band, not the ceiling, so it does not raise the
       contestability flag.

10.9 — Response time window:
       Days from a stop trigger filing to required public response: 30
       (the SCBP-09 §III default; within the 7–90 bound).

10.10 — Response window justification:
        Not required (30 days is the default, not an extension).
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

> ANNOTATION: Third-party record. The boxes below are left unchecked
> because they are authority commitments. What CEI *currently* publishes
> through the regulatory process (PUCO docket filings, reliability
> reports, audited financial statements) is recorded as observation, not
> as a commitment to this registry.

```
11.1 — Citizen ledger publication:
       [ ] Quarterly  [ ] Annually  [ ] Other:
       Observed today: annual audited financial statements; periodic PUCO
       reliability and rate filings. Not an R17 commitment to this registry.

11.2 — Threshold change log:
       Not committed (third-party record).

11.3 — Interpretation change log:
       Not committed (third-party record).

11.4 — Renewal process visibility:
       [ ] Committed
       Observed today: rate and ESP proceedings are public PUCO dockets
       conducted by the independent regulator.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: Registry-side commitment; not asserted by the authority
       in this third-party record.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

> *Third-party (`PUBLIC SOURCES ONLY`) record: all five boxes are left
> unchecked and all five YAML flags are `false`. These are first-person
> commitments only the authority can make about itself.*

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
Submitted by (full name): Registry custodian (third-party civic analysis)
Role / position within or relationship to the authority: Third party; not
   affiliated with The Cleveland Electric Illuminating Company. Record
   produced by an AI from public sources and filed under a
   custodian-assigned number from the registry filing plan.
Date: 2026-05-26
Contact for follow-up (email or other): UNKNOWN
```

*Public record line: Registered by third party (public-sources analysis).*

---

## Renewal Log

- v1 — 2026-05-26: Initial third-party (`PUBLIC SOURCES ONLY`) record produced by AI from public sources. Custodian-assigned id SCBP-REG-0045, suffix CEI-OH.

---

> **PUBLIC SOURCES ONLY** — This record was produced by an AI from public information and has not been confirmed by The Cleveland Electric Illuminating Company. Adjudicated facts (the November 2025 PUCO orders, the January 2026 settlement, the 2021 FirstEnergy Corp. Deferred Prosecution Agreement, the 2023 Householder conviction) are stated as established; pending matters (the ongoing executive trial, the Randazzo charges that were never adjudicated, the July 2025 Lakewood "notice of probable non-compliance") are stated as allegations or pending, with status. Conduct is attributed to the specific entity responsible (FirstEnergy Corp., FESC, or CEI). Stakeholders may contest any reconstructed value through the SCBP-08 Challenge process.
