---
mechanism_id: SCBP-REG-0036
mechanism_name: "Cuyahoga Metropolitan Housing Authority"
authority_acronym: "CMHA"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - housing
  - government
authority_classification: direct
country: US
region: OH
subregion: Cuyahoga County
primary_postal_code: 44104
primary_address: "8120 Kinsman Road, Cleveland, Ohio 44104"
primary_url: "https://www.cmha.net"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: UNKNOWN
expiration_date: UNKNOWN
renewal_interval_years: 5
funding_types:
  - federal_government_discretionary
  - self_funded_fee_for_service
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - residents_of_geographic_area
  - customers
  - children
  - vulnerable_populations
  - regulated_industry
  - non_consenting_third_parties
affected_population_estimate: 50000
non_consenting_population_estimate: 37000
entity_size: large
geographic_specificity: single_county
geographic_reach: "Cuyahoga County, Ohio, excluding Chagrin Falls Township"
aggregate_threshold_count: 12
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - bodily_harm
  - agency_impairment
  - ecological_damage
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

> ⚠️ **AI-GENERATED · UNVERIFIED · MAY CONTAIN FABRICATED FACTS.** This record was produced by an AI from public sources and has **not** been checked by any human. It may contain invented or inaccurate statements — including fabricated case citations, dates, statutes, names, or events — presented in a confident, authoritative tone. **Do not rely on anything in this record as fact.** It is an unverified structural draft pending human verification, not a finding, an assessment, or an allegation.
>
> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by an AI from publicly available information. It has **not** been confirmed by the Cuyahoga Metropolitan Housing Authority. Every harm threshold, stop-path definition, exclusion, and commitment below is a third-party reconstruction of what the framework requires or what public sources indicate, not a declaration the authority has made about itself. Fields marked `ASSUMPTION` are estimates; fields marked `ANNOTATION` flag judgment calls for a human reviewer; `UNKNOWN` marks information that could not be determined from public sources.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

---

# Mechanism Record — SCBP-REG-0036

## SECTION 1 — What is this authority?

> ANNOTATION (scoping decision): CMHA wields more than one genuinely distinct coercive instrument. This record is scoped to CMHA's **core housing-authority mechanism** — its operation as a public-housing landlord and as administrator of the Housing Choice Voucher (Section 8) program — classified as a single direct authority. CMHA also operates the **CMHA Police Department (CMHAPD)**, a state-certified, CALEA-accredited sworn law-enforcement agency whose officers hold full arrest powers and use-of-force authority under Ohio Revised Code §3735.31. The police instrument has a different coercive ceiling (arrest, detention, use of force), a different primary harm profile (bodily harm), and different stop paths (peace-officer decertification, criminal/civil-rights litigation, civilian oversight) than the housing instrument. Per the bundle's multi-instrument rule, it is recorded here as a Type 1 operational extension (§6.1) and flagged as warranting its own Mechanism Record. The custodian-supplied number `0040` is anchored to this core housing mechanism; the CMHAPD sibling record carries the literal `SCBP-REG-NNNN` placeholder until the custodian assigns it. The alternatives considered were (a) a single combined record covering both housing and policing, and (b) full decomposition with no anchor record; the anchor-plus-sibling approach was chosen to keep one bounded mechanism per record while preserving the link.

```
1.1 — Mechanism name (the public identifier, not the legal name):

     Cuyahoga Metropolitan Housing Authority (CMHA)

1.2 — Functional description:
     What can this mechanism compel, restrict, allocate, require, or impose?
     Describe in plain language what it actually does.

     CMHA owns and operates low-income public housing in Cuyahoga County,
     Ohio, and administers federal rent-subsidy programs (the Housing
     Choice Voucher / Section 8 program, Project-Based Vouchers, and
     related programs) on behalf of the U.S. Department of Housing and
     Urban Development (HUD). In its housing-authority capacity it:
       - allocates a scarce subsidized resource by selecting applicants
         from waiting lists and issuing or denying admission to public
         housing and vouchers;
       - sets and enforces the terms of public-housing leases and, for
         voucher holders, the program rules governing continued
         assistance;
       - inspects units for compliance with federal housing-quality
         standards (HQS / NSPIRE) and may withhold Housing Assistance
         Payments for units that fail;
       - terminates tenancy or terminates voucher assistance for
         declared cause (lease violation, program non-compliance,
         certain criminal activity, fraud) under 24 CFR Part 966
         (public housing) and 24 CFR Part 982 (vouchers), and pursues
         eviction judgments through the courts;
       - establishes and collects rent (generally 30% of adjusted
         household income for assisted households), charges, and claimed
         debts, and may pursue repayment or refer balances for
         collection.
     The decision to admit, deny, continue, or terminate housing
     assistance is the authority's principal coercive output: for the
     households affected it determines access to subsidized housing.

1.3 — Authority classification:
     Is this authority direct (issues binding directives), or indirect
     (advisory, scoring, recommending, scoring, ranking, routing,
     filtering, allocating, or otherwise materially shaping decisions
     made by others)?
     [X] Direct
     [ ] Indirect — describe the form of indirect influence:
     [ ] Both

     CMHA issues binding directives in its own name: lease terms,
     admission and denial decisions, voucher terminations, and inspection
     determinations. It is classified direct. ANNOTATION: the authority
     also produces records (eviction filings, debt referrals, screening
     denials) that materially shape later decisions by courts, consumer
     reporting agencies, other landlords, and other PHAs; that indirect
     channel is recorded under §3.5 and §9.5 but does not change the
     primary direct classification.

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
     [ ] Criminal Justice
     [ ] Standards-setting (technical / scientific / classification)
     [X] Other (describe): Housing — public housing ownership/management
         and federal rent-subsidy administration. Secondary domain:
         Government (CMHA is a political subdivision of the State of
         Ohio). ANNOTATION: Criminal Justice applies to the CMHAPD
         instrument, which is carried as a Type 1 extension and flagged
         for its own record (§6.1); it is not the domain of this record.

1.5 — Statutory or constitutional basis (the upstream authority/authorities
      under which this mechanism operates — if any). For complex
      authorities operating under multiple frameworks (e.g.,
      federal + state + accreditation), list each separately:

      - State enabling statute: Ohio Revised Code §§3735.27–3735.50
        (Metropolitan Housing Authority). CMHA is a political subdivision
        of the State of Ohio created under these sections.
      - Federal program authority and funding: U.S. Housing Act of 1937
        as amended; HUD program regulations at 24 CFR (notably Parts 5,
        960, 966, 982, 983); operated under an Annual Contributions
        Contract (ACC) with HUD.
      - Police instrument (Type 1 extension, separate record): Ohio
        Revised Code §3735.31 (concurrent police jurisdiction).
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): ORC ss.3735.27-3735.50 (metropolitan housing authority; a political subdivision of Ohio); the federal public-housing and Housing Choice Voucher framework (24 CFR Parts 966/982) administered for HUD; CMHA serves Cuyahoga County (excluding Chagrin Falls Township) - ~6,500 public-housing units (HUD OIG figure) / >10,500 affordable units plus ~15,500 vouchers, ~55,000 residents; founded 1933 as the nation's first PHA. Link: https://codes.ohio.gov/ohio-revised-code/section-3735.27 — "a metropolitan housing authority shall be declared to exist"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description (allocate scarce subsidized housing via waiting lists; set/enforce leases and voucher rules; HQS/NSPIRE inspections and HAP withholding; terminate tenancy/voucher for cause under 24 CFR 966/982 and pursue eviction) and the "direct" classification verified against ORC Ch. 3735 and the federal framework. Scale and first-PHA status verified against public sources. (Sources are ORC ss.3735.27-3735.50, the federal public-housing/voucher framework (24 CFR Parts 966/982), and the July 2024 HUD OIG audit, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note CMHA allocates a benefit applicants seek (semi-voluntary entry); the record keeps "direct" because termination/eviction is binding coercion.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [ ] General public (no opt-in required to be affected)
     [X] Residents of defined geographic area (specify): residents and
         applicants in Cuyahoga County, Ohio (excluding Chagrin Falls
         Township)
     [X] Customers / voluntary service users (assisted households —
         public-housing tenants and voucher holders)
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [X] Regulated industry participants (private landlords who lease to
         voucher holders and are subject to HQS/NSPIRE inspection and HAP
         contract terms)
     [ ] Criminal justice involved individuals
     [X] Children / minors (a large share of assisted households include
         children)
     [X] Vulnerable populations (specify): low-income households, elderly
         residents, and persons with disabilities, for whom subsidized
         housing is frequently the only affordable option
     [ ] Future generations (long-duration environmental or financial impact)
     [X] Non-consenting third parties (describe): persons present on or
         near CMHA property who interact with the housing rules
         (e.g., unauthorized-occupant and guest provisions) without
         themselves being parties to a lease. ANNOTATION: the larger
         non-consenting third-party population — visitors and members of
         the public on or within 300 feet of CMHA property who are
         subject to CMHAPD policing — is carried in the CMHAPD sibling
         record, not counted here.

2.2 — Approximate number of people directly affected:

     Approximately 37,000 housed residents:
       - Public housing: ~4,890 units managed, ~4,205 occupied
         households, ~6,308 residents (HUD 2023 Picture of Subsidized
         Households / waiting-list data, start of 2024).
       - Housing Choice Vouchers: ~15,857 vouchers managed, ~13,003
         households holding a voucher, ~30,456 residents (same source).
     Plus approximately 13,000 participating private landlords directly
     subject to inspection and HAP-contract terms, and tens of thousands
     of applicants on the public-housing and voucher waiting lists.
     ASSUMPTION: the YAML `affected_population_estimate` of 50,000 sums
     the ~37,000 housed residents and ~13,000 participating landlords;
     waiting-list applicants are additional and not included in that
     figure because the count fluctuates.

2.3 — Of the affected population, what number/proportion are
      non-consenting (i.e., are subject to this authority without
      opting in):

     Approximately 37,000 (the housed assisted population).
     ANNOTATION: Assisted households technically applied for housing or a
     voucher, so they are not non-consenting in the ordinary sense. Under
     the framework's voluntary-but-stuck test (§2.3 note — the question
     is "can they meaningfully leave," not "did they sign up"), the
     assisted population is treated as substantially non-consenting:
     these are low-income households for whom subsidized housing is
     commonly the only affordable option, average public-housing wait
     times are reported at ~27 months and voucher wait times at ~15
     months, and exit means loss of the subsidy that makes housing
     affordable. Participating landlords are treated as consenting
     (they elect to enter the program and can exit it), so they are
     excluded from this count. The §10.7 aggregate-trigger range is keyed
     to this ~37,000 figure, which falls in the SCBP-09 §II band of
     1,000–100,000.

2.4 — Vulnerable population specifics:
      Does this authority act upon any of the following? If yes,
      describe the protective measures in place:
      [X] Children (under age of majority) — a majority of public-housing
          households with children are single-parent households per HUD
          subsidized-household data; lead-based-paint hazards in older
          stock create a child-specific exposure pathway (see §4.1, §8.5)
      [ ] Patients during medical care
      [ ] Detained or confined persons (applies to the CMHAPD sibling
          record, not this one)
      [X] Persons in coercive economic relationships — assisted
          households whose continued housing depends on the authority's
          continued assistance
      [X] Persons unable to advocate for themselves due to disability,
          incapacity, or circumstance — elderly and disabled residents
      ANNOTATION: protective measures (grievance/hearing rights under
      24 CFR Parts 966 and 982, reasonable-accommodation obligations under
      Section 504 and the Fair Housing Act, language access) are federal
      and state requirements applicable to the authority; this record does
      not independently verify the authority's compliance with them.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): The ~55,000 residents served (public housing plus vouchers) and the applicants on its waiting lists; the record's affected/non-consenting estimates. Link: https://codes.ohio.gov/ohio-revised-code/section-3735.27 — "a metropolitan housing authority shall be declared to exist"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is the ~55,000 residents in public housing and the voucher program plus waiting-list applicants; entry is sought, but the coercive edge - termination of tenancy or voucher, and eviction - is non-consensual. The figure anchors the §10.7 threshold range. (Sources are ORC ss.3735.27-3735.50, the federal public-housing/voucher framework (24 CFR Parts 966/982), and the July 2024 HUD OIG audit, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could distinguish current residents from waiting-list applicants; the record uses the served-resident population as the anchor.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      Geographic specificity (select one):
      [ ] Single municipality (specify):
      [ ] Multi-municipality (specify each):
      [X] Single county/parish: Cuyahoga County, Ohio, excluding Chagrin
          Falls Township
      [ ] Multi-county (specify each):
      [ ] Single state/province:
      [ ] Multi-state/multi-province (specify):
      [ ] Single nation (specify):
      [ ] Multi-national (specify):
      [ ] Global, with acknowledgment of jurisdictional limits

3.2 — Coercive ceiling:
      What is the strongest action this authority can take against
      a person, organization, or system? List specific actions and
      their numerical or temporal limits.

      In the housing-authority instrument the strongest actions are:
       - Termination of a public-housing lease for cause and pursuit of
         eviction (forcible entry and detainer) through the courts,
         resulting in loss of the household's subsidized housing.
       - Termination of Housing Choice Voucher assistance for cause under
         24 CFR §982.552/§982.553, resulting in loss of the rent subsidy.
       - Denial of admission to public housing or denial/withholding of a
         voucher based on screening criteria.
       - Withholding of Housing Assistance Payments from a landlord for a
         unit that fails inspection.
       - Assessment and collection of claimed debts (repayment agreements;
         referral of unpaid balances for collection).
      The authority does not itself physically remove occupants: eviction
      is ordered by a court and executed by the court's bailiff or the
      county. ANNOTATION: arrest, detention, and use of force are NOT part
      of this instrument's coercive ceiling — they belong to the CMHAPD
      instrument (Type 1 extension, separate record). At the housing level
      the coercive ceiling resolves to loss of subsidized housing or
      subsidy; physical-coercion detail lives in the CMHAPD record.

3.3 — Resource ceiling:
      Maximum operating budget: ASSUMPTION: approximately $260 million
        annually (per public agency overview). A partial-year public
        budget update reported >$110 million spent on Section 8 vouchers
        and ~$43 million on public housing as of September 2024. Exact
        current annual budget UNKNOWN from the sources reviewed.
      Maximum staff (FTE): ASSUMPTION: approximately 1,000 employees (per
        public agency overview).
      Maximum data systems and data volume: tenant/applicant management
        systems and HUD systems (e.g., PIC/IMS, EIV, VMS) holding
        personally identifying and income data for the affected
        population; exact data volume UNKNOWN.

3.4 — Explicit exclusions — what this authority may NOT do:
      List by category. Each exclusion is a structural commitment;
      the registry will treat any action outside the listed
      authorities as outside the authority's scope.
      ANNOTATION (third-party reconstruction): in a PUBLIC SOURCES record
      these are not commitments the authority has declared. Where an
      exclusion follows from statute or federal regulation it is stated as
      an existing legal bound; where it is a reconstructed structural
      commitment it is marked [candidate].
      [X] Geographic exclusions: may not act as a housing authority
          outside Cuyahoga County, or within Chagrin Falls Township
          (statutory territorial limit, ORC 3735).
      [X] Action exclusions (what enforcement actions are off-limits):
          in the housing instrument, may not physically evict a household
          without a court order; may not terminate assistance without the
          notice-and-hearing process required by 24 CFR Parts 966/982
          [statutory/regulatory bound]. May not itself arrest, detain, or
          use force in its housing-authority capacity [candidate — such
          acts are the CMHAPD instrument's, not this one's].
      [X] Data exclusions (what data may not be collected, retained,
          or shared): may not retain or share personal data beyond the
          purpose and retention limits set by HUD records-retention rules
          and applicable privacy law [regulatory bound]; [candidate]
          should not retain applicant/tenant adverse records beyond the
          period needed for the program purpose (R18, R22).
      [X] Procedural exclusions (e.g., may not enter into
          revenue-share contractor relationships): [candidate] may not
          condition admission, continued assistance, or grievance access
          on a household's waiver of its hearing or fair-housing rights;
          may not use collection contractors compensated as a share of
          amounts recovered from tenants (R03/R66 capture-risk avoidance).
      [ ] Temporal exclusions (e.g., may not act outside
          declared operational hours): none asserted [the housing
          instrument operates on continuous program timelines].
      [X] Other exclusions: may not deny housing on a basis prohibited by
          the Fair Housing Act or Section 504 (race, color, national
          origin, religion, sex, familial status, disability)
          [statutory bound].

3.5 — Indirect influence boundaries:
      If this authority is indirect (per §1.3), what outputs does
      it produce that materially influence decisions made by others
      (scores, rankings, classifications, recommendations,
      authorizations)?
      For each output: who uses it, and what decision does it
      shape?

      Although classified direct, the authority produces outputs that
      shape others' decisions:
       - Eviction filings and judgments — used by courts, other
         landlords, tenant-screening companies, and other PHAs; shape
         future rental-application and admission decisions, often for
         years.
       - Referred debts — used by collection agencies and, where
         reported, consumer reporting agencies under the FCRA; shape
         credit and future housing/credit access.
       - Termination-for-cause and screening-denial records — used by
         other PHAs and HUD systems; shape eligibility for assistance
         elsewhere.

3.6 — Anti-proxy declaration:
      The framework prohibits achieving restricted effects through
      proxies (R66, R74). For each restricted effect this authority
      cannot directly produce, identify any proxies, statistical
      substitutes, or behavioral indicators that this authority
      will not use to produce equivalent outcomes:

      [candidate, third-party reconstruction] The authority should not use
      screening proxies (e.g., neighborhood, prior-address, or
      arrest-record indicators that statistically track protected classes)
      to reproduce admission or termination outcomes that the Fair Housing
      Act and 24 CFR screening rules would prohibit if applied directly
      (R66, R74). It should not achieve indirect, lasting exclusion from
      assistance through debt referral or records propagation that the
      direct termination rules would not by themselves authorize.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): ORC Ch. 3735 and the federal framework (admit/deny from waiting lists; set/enforce lease and voucher terms; HQS/NSPIRE inspection and HAP withholding; terminate tenancy/voucher for cause under 24 CFR 966/982); the limit that the eviction itself is a court judgment. Link: https://codes.ohio.gov/ohio-revised-code/section-3735.27 — "a metropolitan housing authority shall be declared to exist"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is allocation and withdrawal of subsidized housing - admit or deny, set/enforce terms, inspect and withhold payment, and terminate tenancy or voucher for cause (then pursue eviction through the courts). Loss of housing or subsidy is among the most consequential civil deprivations, though the eviction order is the court's. (Sources are ORC ss.3735.27-3735.50, the federal public-housing/voucher framework (24 CFR Parts 966/982), and the July 2024 HUD OIG audit, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could separate the allocation power from the termination/eviction power; the record records both as the housing-authority ceiling.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION (third-party reconstruction): every threshold below is a candidate reconstruction by the AI from public sources, not a threshold the authority has declared or committed to. They are stated as measurable conditions so that a human reviewer or the authority can adopt, revise, or replace them.

```
4.1 — Bodily harm threshold:
      Threshold (measurable condition that triggers review):
      [candidate] Any confirmed case of a child resident with an elevated
      blood lead level (at or above the current CDC blood lead reference
      value) in a CMHA-managed unit that is not reported to HUD within the
      required timeframe; or any instance in which deteriorated
      lead-based paint is painted over or otherwise disturbed in a unit
      with a known elevated-blood-lead case before a lead source
      investigation is completed. (Basis: HUD Office of Inspector General
      audit issued July 16, 2024 found CMHA did not adequately oversee
      lead-based paint, including not reporting 10 confirmed cases of
      children with elevated blood lead levels and, in several cases,
      painting over deteriorated lead-based paint after learning of
      elevated levels, which compromised lead-source investigations. See
      §8.5.) A secondary measurable condition: any unit habitability or
      life-safety inspection failure (e.g., NSPIRE/HQS) left unremedied
      beyond the applicable cure period.
      [ ] Not applicable — justification:

4.2 — Agency impairment threshold:
      (Restrictions on someone's ability to communicate, participate
      in governance, access correction processes, or exercise
      rights)
      Threshold:
      [candidate] If, in any rolling 12-month period, more than a defined
      small percentage of lease terminations or voucher terminations are
      completed without a documented offer of the grievance hearing
      (24 CFR Part 966) or informal hearing (24 CFR Part 982) the affected
      household is entitled to; or if reasonable-accommodation requests
      are denied at a rate or in a manner inconsistent with Section 504
      and Fair Housing Act obligations.
      [ ] Not applicable — justification:

4.3 — Ecological damage threshold:
      Reversible sub-threshold cost (measurable condition that
      triggers stop review):
      [candidate] Improper handling or disposal of lead, asbestos, or
      other regulated hazardous materials during maintenance, abatement,
      or demolition that exceeds applicable EPA/OEPA discharge or
      disposal limits.
      [ ] Not applicable — justification:

      Irreversible ecological floor (R82): identify any activity of
      this authority that could authorize, cause, or accumulate
      toward crossing a defined irreversible ecological threshold
      (e.g., species extinction, a climate tipping point, loss of an
      aquifer or living soil, accumulation of persistent toxins):
      [X] None — basis (independently reproducible evidence, or the
          material pathway by which crossing is foreclosed): the
          authority's activities (owning, maintaining, and demolishing
          residential property; administering subsidies) operate at a
          scale and of a kind that does not authorize or accumulate toward
          a defined irreversible ecological threshold. Reversible
          contamination risks are captured above.
      [ ] One or more identified — list each, with the stop or
          reversibility path that prevents crossing before execution.

4.4 — Generational binding threshold:
      (Commitments that bind future generations to obligations they
      cannot revise)
      Threshold:
      [ ] Not applicable — justification: [X] The housing instrument does
      not create obligations that bind future generations to terms they
      cannot revise. Long-tail financial effects on a household (debt,
      records) are captured under §4.6 and §4.7, not here.

4.5 — Communicative suppression threshold:
      (Suppression, distortion, or monopolization of information
      others need to protect themselves or participate)
      Threshold:
      [ ] Not applicable — justification: [X] The authority does not
      monopolize or suppress information third parties need to protect
      themselves. Notice and disclosure failures (e.g., lead-paint
      disclosure, required termination notices) are captured under §4.1
      and §4.2. A reviewer who contests this may file a Challenge under
      SCBP-08.

4.6 — Informational sovereignty threshold:
      (Permanent or indefinite informational indexing of individuals)
      Threshold:
      [candidate] Retention of applicant/tenant adverse records
      (denials, terminations-for-cause, debt records) beyond the period
      needed for the program purpose, or referral of tenant debt to
      collection or consumer reporting in a manner that indefinitely
      indexes a household's housing history and constrains future housing
      and credit access (R18, R22).
      [ ] Not applicable — justification:

4.7 — Additional harm thresholds (any harm category not covered above):
      Category name: Housing-loss-linked harm (indirect bodily/financial)
      Threshold: [candidate] Documented pattern in which terminations or
      evictions produce downstream housing instability — homelessness,
      doubling-up, or displacement — at a rate associated with adverse
      health and financial outcomes. (Recorded under the
      `bodily_harm_indirect` category: the authority's primary frame is
      not bodily harm, but housing loss has documented health and
      financial consequences for affected households.)

4.8 — Threshold change-log commitment:
      The authority commits to logging all threshold modifications
      publicly with justification and impact analysis at the time of
      change (per R08).
      [ ] Yes — committed
      [ ] Cannot commit — explain:
      ANNOTATION (third-party record): no commitment is recorded here. The
      authority has not declared a threshold change-log commitment; a
      third party cannot make it on its behalf. R08 would require this
      commitment in an authority-filed version.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — The U; the courts — Ohio courts (housing/eviction proceedings, civil claims, mandamus) and…; the Auditor of State of Ohio, confirm none rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — The U; the courts — Ohio courts (housing/eviction proceedings, civil claims, mandamus) and…; the Auditor of State of Ohio, confirm none rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — The U; the courts — Ohio courts (housing/eviction proceedings, civil claims, mandamus) and…; the Auditor of State of Ohio, confirm none rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — The U; the courts — Ohio courts (housing/eviction proceedings, civil claims, mandamus) and…; the Auditor of State of Ohio, confirm none rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] Could affect — pathway: communicative-suppression pathway declared in §4.5; safeguard: independent stop paths declared in §5 — The U; the courts — Ohio courts (housing/eviction proceedings, civil claims, mandamus) and…; the Auditor of State of Ohio, confirm none rely on an emergency/necessity exception (R83).
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4; safeguard: independent stop paths declared in §5 — The U; the courts — Ohio courts (housing/eviction proceedings, civil claims, mandamus) and…; the Auditor of State of Ohio, confirm none rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: generational-binding pathway (§4.4); safeguard: independent stop paths declared in §5 — The U; the courts — Ohio courts (housing/eviction proceedings, civil claims, mandamus) and…; the Auditor of State of Ohio, confirm none rely on an emergency/necessity exception (R83).

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption Rule), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): The July 16, 2024 HUD Office of Inspector General audit (CMHA did not adequately oversee lead-based paint in its public housing - it failed to report 10 confirmed cases of children with elevated blood lead levels (and 4 unverified) to HUD, did not follow up on the source in 6, and in some cases painted over deteriorated lead paint, compromising the investigation; sample of 77 units, 67 with lead-based paint); life-safety inspection (NSPIRE/HQS) failures; termination/eviction without the offered grievance hearing (24 CFR 966) or informal hearing (24 CFR 982). Link: https://www.hudoig.gov/reports-publications/report/cuyahoga-metropolitan-housing-authority-cleveland-oh-did-not-have — "did not report all 10 confirmed cases of children with an EBLL to HUD or notify HUD that it was unable to verify 4 additional cases"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates anchored to documented findings - bodily (the documented lead-paint child-exposure oversight failure, with children under 6 at increased risk per the HUD OIG audit), agency impairment (termination without the due-process hearing), and the displacement harm of eviction. These are documented public matters. (Sources are ORC ss.3735.27-3735.50, the federal public-housing/voucher framework (24 CFR Parts 966/982), and the July 2024 HUD OIG audit, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat the lead-paint failure as a remediable management problem rather than a standing threshold; the record records it as the documented bodily-harm calibration basis.
```

---

## SECTION 5 — What stops it?

> ANNOTATION (third-party reconstruction): the stop paths below are reconstructed from the authority's actual oversight and legal environment. Their definitions of "stopped" and review timelines are candidates for a human reviewer or the authority to confirm.

```
For each stop path, complete the following:

STOP PATH 1
  Who can activate it (must include parties outside this authority):
    The U.S. Department of Housing and Urban Development (HUD), including
    its program offices and Office of Inspector General. HUD is the
    federal funder and regulator under the Annual Contributions Contract.
  Trigger condition (threshold-based, judgment-based, or both): both —
    threshold (e.g., PHAS/SEMAP scores triggering "troubled" designation;
    audit findings) and judgment (program-compliance determinations).
  What "stopped" means specifically: HUD can withhold, recapture, or
    redirect funds, impose corrective-action agreements, designate the
    authority "troubled," reassign program administration, or in the
    extreme pursue administrative or judicial receivership — halting or
    overriding the authority's operation of the affected program.
  Independence justification: HUD is a separate federal authority, not
    funded or controlled by CMHA; it does not require CMHA's cooperation
    to act on its own funding and regulatory levers.
  Post-stop review process and timeline: HUD corrective-action and
    recovery processes under its program regulations; OIG audit
    recommendations tracked to closure. Timelines are set by HUD process,
    not by CMHA.

STOP PATH 2
  Who can activate it: the courts — Ohio courts (housing/eviction
    proceedings, civil claims, mandamus) and the federal courts (Fair
    Housing Act, Section 504, and 42 U.S.C. §1983 claims), on the motion
    of any party with standing.
  Trigger condition: judgment-based, on a filed claim or defense.
  What "stopped" means specifically: a court can enjoin a specific
    practice, invalidate a termination, order reinstatement of
    assistance, or award relief that halts or reverses the contested
    action.
  Independence justification: the judiciary is structurally independent
    of CMHA and of its appointing authorities; it acts without CMHA's
    consent.
  Post-stop review process and timeline: ordinary appellate review;
    timelines set by court rules.

STOP PATH 3
  Who can activate it: the Auditor of State of Ohio.
  Trigger condition: both — statutory audit cycle (annual financial
    audit under Government Auditing Standards) and discretionary special
    audit.
  What "stopped" means specifically: the Auditor can issue findings for
    recovery, findings for adjustment, and noncompliance citations, and
    can refer matters; these compel correction of the audited conduct and
    can recover misspent funds.
  Independence justification: the Auditor of State is an independent
    statewide constitutional office, not part of or funded by CMHA.
  Post-stop review process and timeline: statutory audit-report process;
    findings tracked to resolution.

5.4 — Penalty for activating stop:
      The framework requires that no procedural, financial, or
      reputational penalty attach to good-faith stop activation
      (R15, R33).
      [X] Confirmed — no penalty applies
      ANNOTATION (third-party reconstruction): Ohio landlord-tenant law
      (ORC 5321.02) and federal fair-housing law prohibit retaliation
      against tenants for asserting protected rights, which supports this
      at the housing level. This is stated as the applicable legal bound,
      not as a verified absence of retaliation in practice.
      [ ] Exception claimed — describe specifically:

5.5 — Stop-path independence verification:
      Can the stop paths above be activated if the authority itself
      refuses to cooperate?
      [X] Yes — explain how: HUD acts through its own funding and
          regulatory authority; the courts act on filed claims; the
          Auditor of State acts under its own statutory mandate. None
          requires CMHA's cooperation.
      [ ] No — this is a structural finding; explain remediation plan:
      ANNOTATION: CMHA's five-member Board of Commissioners is a fourth
      potential stop point (it sets policy and can halt actions, and its
      members are appointed by the Mayor of Cleveland, Cleveland City
      Council, and the mayor of the second-largest CMHA-unit municipality,
      currently East Cleveland). It is recorded as only partially
      independent because the Board is the governing body of CMHA itself,
      not an external authority; the three paths above are the
      structurally independent ones.

5.6 — Civic trigger acknowledgment:
      The authority acknowledges that any party affected by it may
      file a civic trigger (Tripwire, Challenge, or contribute to
      Aggregate) per SCBP-08, and commits to publicly responding
      within the response window declared in §10.
      [ ] Acknowledged
      ANNOTATION (third-party record): not acknowledged on the authority's
      behalf; this would be the authority's commitment in a self-filed
      version.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): HUD (oversight, the OIG audit, funding conditions, the Lead Safe Housing Rule); the grievance hearing (24 CFR 966) and voucher informal hearing (24 CFR 982); the courts (eviction due process); the CMHA board. Link: https://www.hudoig.gov/reports-publications/report/cuyahoga-metropolitan-housing-authority-cleveland-oh-did-not-have — "did not report all 10 confirmed cases of children with an EBLL to HUD or notify HUD that it was unable to verify 4 additional cases"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from HUD oversight (incl. the documented OIG audit and the Lead Safe Housing Rule), the tenant/voucher due-process hearings, the courts, and the board - federal oversight and the hearing rights are the primary external checks. (Sources are ORC ss.3735.27-3735.50, the federal public-housing/voucher framework (24 CFR Parts 966/982), and the July 2024 HUD OIG audit, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the grievance/informal hearings are CMHA-administered while HUD and the courts are external; the record records both layers.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under
      this authority):
      For each: name, what they do under this authority, contractual
      relationship, and compensation structure (select one).

      (1) CMHA Police Department (CMHAPD) — a state-certified,
          CALEA-accredited sworn law-enforcement agency that polices CMHA
          residents and property under ORC §3735.31 (concurrent
          jurisdiction with municipal police). Relationship: internal
          department of CMHA staffed by CMHA employees.
          [X] Other — describe: salaried internal department (not a
              fee/outcome-tied contractor).
          FLAG: this is a genuinely distinct coercive instrument
          (arrest, detention, use of force) and warrants its own
          Mechanism Record (sibling, SCBP-REG-NNNN). It is recorded here
          as a Type 1 extension because its acts are exercised under
          CMHA's authority (R64, R72), but its coercive ceiling, harm
          thresholds, and stop paths are not reconstructed in this record.

      (2) Operational service contractors — e.g., contract towing,
          landscaping/snow removal, and maintenance vendors whose work is
          operationalized as the authority's property operation.
          [X] Flat fee per action / project-based (varies by contract;
              public board materials show fixed-value contract awards,
              e.g., snow-removal contracts not to exceed a stated total).

      (3) RAD / Low-Income Housing Tax Credit (LIHTC) ownership entities
          that CMHA controls (e.g., limited partnerships in which a
          CMHA-owned entity is the controlling member/limited partner) and
          that own or operate converted units under CMHA direction.
          [X] Other — describe: affiliated ownership/operating entities
              controlled by CMHA; treated as operational extensions under
              R55/R59 for containment purposes.

6.2 — Type 2 dependencies (independent authorities with a
      structural relationship to this one):
      For each: name, nature of relationship, upstream/downstream.

      (1) HUD — funder and regulator; decisions are UPSTREAM (CMHA
          depends on HUD funding, rules, and program authority).
      (2) Private landlords participating in the voucher program —
          independent property owners; relationship is mutual
          (DOWNSTREAM of CMHA's HAP and inspection decisions, and CMHA is
          dependent on their participation to place voucher holders).
      (3) Municipal and county courts — independent judiciary that
          adjudicates evictions and claims; relationship is structural
          (CMHA depends on the courts to obtain eviction judgments;
          courts are not controlled by CMHA).
      (4) City of Cleveland Division of Police and the Cuyahoga County
          Sheriff — concurrent/mutual-aid relationship with the CMHAPD
          instrument under ORC §3735.31; independent law-enforcement
          authorities.

6.3 — Type 3 dependencies (infrastructure whose failure would
      compromise stop paths or auditability):
      For each: name, what fails, what stop path/audit capability is
      compromised.

      (1) HUD reporting and verification systems (e.g., PIC/IMS, EIV,
          VMS): if access is lost, CMHA cannot demonstrate program
          compliance or be evaluated by HUD, compromising Stop Path 1
          (HUD oversight) and the §8 audit interface.
      (2) Financial and accounting records systems supporting the Auditor
          of State's annual audit: if these records are unavailable or
          unreliable, Stop Path 3 (Auditor of State findings) and general
          auditability (R67) are compromised.

6.4 — Capture risk identification:
      Does any single funding source, contractor, vendor, or partner
      provide more than 33% of operating support, OR control critical
      data, OR provide infrastructure that cannot be replaced within
      90 days?
      [ ] No
      [X] Yes — identify and describe the structural risk: HUD provides
          the large majority of the authority's operating support
          (operating subsidy, Housing Assistance Payments, and capital
          funds) and controls the reporting/verification systems and
          program rules CMHA operates under. ASSUMPTION: the exact
          federal share is UNKNOWN from the sources reviewed but plainly
          exceeds the 33% threshold. The structural consequence (R03,
          R61): the authority's capacity, scope, and continuity are
          governed by a single federal funder and its appropriations and
          policy decisions; reduced federal funding directly reduces the
          housing the authority can provide. This is a dependency/
          capture-risk disclosure, not a finding of wrongdoing.

6.5 — Reversibility-affecting dependencies:
      Which dependencies, if removed, would make it harder to
      dismantle this authority within its declared dismantling
      timeline (§9.1)?
      HUD program continuity (voucher administration cannot simply stop
      without a successor administrator); CMHA-owned real property and
      LIHTC partnership obligations; and the embedded CMHAPD role. Each is
      addressed in §9.3.

6.6 — Coordination disclosures:
      Does this authority coordinate, synchronize, or align
      operationally with any other authority in ways that, taken
      together, function as a single shared authority system (R55,
      R59)? If yes, name and describe.
      CMHA coordinates with HUD (program administration) and, through the
      CMHAPD instrument, with municipal/county law enforcement via
      mutual-aid and concurrent-jurisdiction arrangements (ORC §3735.31).
      These are disclosed for R55/R59 purposes; the law-enforcement
      coordination is detailed in the CMHAPD sibling record.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION (third-party record): not asserted on the authority's
      behalf. Dependency mapping here is reconstructed from public
      sources and is not represented as complete.

6.8 — External authority operationalization (R72):
      - Name of external authority: HUD.
        What they decide: program eligibility rules, income limits, Fair
        Market Rents, housing-quality standards, and screening/termination
        regulations.
        How operationalized: CMHA applies these federal determinations as
        its own admission, assistance, inspection, and termination
        decisions.
        Can the affected party distinguish CMHA's decision from HUD's:
        often no — the household experiences a CMHA decision while the
        governing rule originates with HUD.
      - Name of external authority: courts and external records sources
        (e.g., criminal-history and tenant-screening data).
        What they decide: the underlying records CMHA may rely on in
        screening.
        How operationalized: incorporated into admission/denial decisions.
        Can the affected party distinguish: not reliably.
      ANNOTATION: this satisfies the Section IX-B four-element requirement
      for the HUD entry; the second entry is reconstructed and may be
      incomplete.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): HUD funding (Capital Fund, operating subsidy, Housing Assistance Payments) and rules; the CMHA board; private landlords (for the voucher program); the courts (for eviction); the outside firm conducting HQS inspections. Link: https://codes.ohio.gov/ohio-revised-code/section-3735.27 — "a metropolitan housing authority shall be declared to exist"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: HUD funding and rules (CMHA is HUD-funded), the board, the private-landlord market the voucher program relies on, the courts for eviction, and the contracted inspection function. (Sources are ORC ss.3735.27-3735.50, the federal public-housing/voucher framework (24 CFR Parts 966/982), and the July 2024 HUD OIG audit, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could foreground HUD funding as the existential dependency; the record records it among the structural dependencies.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      For each: name, source, role in decision-making, and publication
      status (Aggregate / Individual / Methodology).

      - HUD performance assessments — PHAS (public housing) and SEMAP
        (voucher administration). Source: HUD scoring of CMHA. Role:
        determine "standard/high performer/troubled" status and HUD
        oversight intensity. Publication: Aggregate Y (scores are
        reportable) / Individual N / Methodology Y (HUD methodology is
        public).
      - Waiting-list selection — applicants are selected through
        preliminary-application databases and, per the authority's public
        materials, "multiple mini lotteries." Source: CMHA. Role:
        determines who receives a scarce subsidy. Publication: Aggregate
        partial / Individual N / Methodology partial (the use of lottery
        selection is disclosed; full selection logic is not detailed in
        public sources).
      - Screening criteria — income limits, eligibility, and admission
        screening (including criminal-history and prior-tenancy factors
        within HUD rules). Source: HUD rules + CMHA admissions/occupancy
        policy. Role: admission/denial. Publication: Methodology partial
        (the Admissions and Continued Occupancy Policy and HCV
        Administrative Plan are published with the PHA Plan) / Individual
        N.
      - Inspection results — HQS/NSPIRE unit inspections. Source: CMHA.
        Role: HAP payment and habitability decisions. Publication:
        Aggregate partial / Individual N / Methodology Y (federal
        standard).

7.2 — Indirect signals:
      Are there factors that influence outcomes informally? If yes,
      describe.
      [candidate] Caseworker and inspector judgment within program rules,
      and prioritization driven by funding availability (e.g., the number
      of vouchers that can be issued is bounded by appropriations) and by
      waiting-list management practices. These materially influence who is
      housed and when even where not expressed as a formal metric.

7.3 — Algorithmic decision systems:
      [X] Yes — name the system, decisions influenced, vendor/source,
          auditability: the waiting-list "mini lottery" selection process
          allocates a scarce subsidy among preliminary applicants.
          Vendor/source and the exact selection logic are UNKNOWN from
          public sources; auditability of the selection method is not
          documented publicly. (YAML set to `unknown_or_partial`.)
      [ ] No

7.4 — Outcome-versus-declaration check:
      [ ] Committed — describe process:
      [ ] Cannot commit — explain:
      ANNOTATION (third-party record): no commitment recorded on the
      authority's behalf. R79/R80 would require an outcome-versus-
      declaration process in an authority-filed version; the lottery
      selection logic (§7.3) is the most likely R79 metric-completeness
      gap a reviewer should probe.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): Waiting-list and admission data; inspection (NSPIRE/HQS) results; termination and eviction counts; HUD/REAC scores; the HUD OIG audit findings. Link: https://www.hudoig.gov/reports-publications/report/cuyahoga-metropolitan-housing-authority-cleveland-oh-did-not-have — "did not report all 10 confirmed cases of children with an EBLL to HUD or notify HUD that it was unable to verify 4 additional cases"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are waiting-list/admission data, inspection results, termination/eviction counts, HUD performance scores, and the OIG audit findings; HUD-reported, with the OIG audit a key external signal. (Sources are ORC ss.3735.27-3735.50, the federal public-housing/voucher framework (24 CFR Parts 966/982), and the July 2024 HUD OIG audit, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note that the documented oversight gaps surfaced through a HUD OIG audit rather than routine reporting; the record records that.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      What detects expansion beyond the original mandate; who operates it;
      how often.
      External: HUD program monitoring and PHAS/SEMAP scoring; HUD OIG
      audits; the Ohio Auditor of State's annual financial audit
      (Government Auditing Standards). Internal drift monitoring specific
      to scope expansion is UNKNOWN from public sources.

8.2 — Capture risk monitoring:
      The dominant federal-funding dependency (§6.4) is monitored
      externally through HUD's funding and reporting processes and the
      annual financial audit. A dedicated internal capture-risk monitor
      (e.g., for contractor or revenue-tie drift) is UNKNOWN from public
      sources.

8.3 — Audit interfaces:
      - Published proactively: PHA Plans and Capital Fund plans (with a
        45-day review period and public hearing); board meeting agendas
        and materials (public, monthly, with independent "Documenters"
        coverage); annual financial audits via the Ohio Auditor of State;
        HUD OIG reports.
      - Available on request: records subject to Ohio public-records law
        (ORC 149.43).
      - Restricted: individual tenant/applicant personal and income data
        (privacy); law-enforcement investigatory records (CMHAPD
        instrument).

8.4 — Adversarial exposure (R81):
      An external party can evaluate the authority's scope, funding,
      governance, planning, and audited finances from public sources
      (PHA Plans, board materials, state audits, HUD OIG reports). Gaps:
      unit-level inspection and termination outcome data, the waiting-list
      selection logic (§7.3), and disaggregated harm data (e.g.,
      eviction/termination rates and lead-hazard remediation status) are
      not fully exposed in public sources.

8.5 — Known structural failure modes:
      - Lead-based-paint oversight: a HUD Office of Inspector General
        audit report issued July 16, 2024 found that CMHA did not have
        adequate oversight of lead-based paint in its public housing. The
        report found that CMHA did not report 10 confirmed cases of
        children with elevated blood lead levels and did not notify HUD
        that it could not verify 4 additional cases, and that in several
        cases CMHA painted over deteriorated lead-based paint after
        learning of elevated levels, compromising lead-source
        investigations. HUD issued recommendations (improved environmental
        investigations, timely visual assessments, staff training and
        technical assistance). This is a published federal audit finding,
        not a criminal or civil adjudication. CMHA stated it was reviewing
        the report and implementing remediation strategies, with a goal of
        eliminating lead-based paint through modernization or disposal.
      - Aging housing stock: CMHA is among the ten largest PHAs nationally
        with a public-housing portfolio the majority of which predates the
        federal lead-paint ban, a standing source of habitability and
        lead-hazard exposure (related to §4.1).
      ANNOTATION: federal reviews of CMHA have identified compliance gaps
      across decades (e.g., a 1988 GAO review of CMHA operations); the
      2024 HUD OIG lead finding is the current documented item.

8.6 — Trade-secret / confidentiality declarations:
      - Category restricted: individual tenant/applicant personal and
        income data; law-enforcement investigatory records (CMHAPD).
      - Source of restriction: privacy law and HUD rules; law-enforcement
        record exemptions under Ohio public-records law.
      - Auditability mitigation: aggregate reporting; HUD oversight;
        independent state financial audits; public board process.
      - R67 floor commitment: as a public body subject to Ohio
        public-records law and HUD/state audit, the authority's scope,
        finances, dependencies, and governance are externally evaluable;
        the restriction is privacy/law-enforcement-record based, not a
        trade-secret bar to compliance evaluation.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): HUD and its Office of Inspector General (the documented July 2024 audit); the courts; the grievance/informal-hearing process; the CMHA board; the Ohio Auditor; the press. Link: https://www.hudoig.gov/reports-publications/report/cuyahoga-metropolitan-housing-authority-cleveland-oh-did-not-have — "did not report all 10 confirmed cases of children with an EBLL to HUD or notify HUD that it was unable to verify 4 additional cases"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from HUD and its OIG, the courts, the tenant/voucher hearing process, the board, state audit, and the press - federal oversight is the primary external check, as the documented audit illustrates. (Sources are ORC ss.3735.27-3735.50, the federal public-housing/voucher framework (24 CFR Parts 966/982), and the July 2024 HUD OIG audit, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note federal oversight is periodic/risk-based rather than continuous; the record records the audit as a key instance.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      Express as a number of days, with justification.
      ASSUMPTION (third-party estimate): approximately 1,095 days
      (~36 months). Justification: dissolution cannot be a cold shutdown
      because ~37,000 residents depend on the authority for housing.
      Wind-down requires transferring voucher administration to HUD or
      another administrator, transferring or disposing of owned real
      property with continued tenancy protection, unwinding LIHTC/RAD
      partnership obligations and long-window contracts, transferring or
      winding down the CMHAPD function to municipal/county law
      enforcement, and archiving/transferring records. A faster timeline
      is not credible given these dependencies (R61).

9.2 — Dismantling process:
      Week 1: freeze new admissions and new voucher issuance; notify HUD,
      residents, landlords, and the courts.
      Months 1-3: arrange transfer of voucher administration to a
      successor (HUD or another PHA) so that subsidies continue; begin
      property-disposition planning with tenancy protections.
      Months 3-6: transfer or sell owned property to a successor owner
      bound to honor existing tenancies; begin unwinding service
      contracts and LIHTC/RAD obligations within their termination
      windows.
      Months 6-36: complete property transfers, wind down or transfer the
      CMHAPD function, reassign or separate staff, archive/transfer
      records, and close out HUD contracts. Operations are frozen and
      contracts unwound on this staged schedule; data is archived or
      transferred per §9.4.

9.3 — Entrenchment factors (R61):
      - Resident dependence: subsidized housing is housing of last resort
        for the affected population; abrupt removal would cause
        displacement beyond the authority's scope.
      - Federal funding streams and the ACC with HUD.
      - Owned real property and LIHTC/RAD partnership obligations with
        long unwinding horizons.
      - The embedded CMHAPD law-enforcement function.
      Each is a genuine anti-entrenchment finding: the authority cannot be
      removed without a successor arrangement, which is itself an R61
      consideration.

9.4 — Data disposition:
      - Personal data: tenant/applicant PII retained or transferred to the
        successor administrator under HUD and Ohio records-retention
        schedules, then destroyed when retention lapses.
      - Institutional records: transferred to successor / archived per
        public-records retention.
      - Derived outputs (eviction records, debt referrals, screening
        denials propagated downstream): see §9.5 (R60, R63, R65).
      - Audit logs: retained for the applicable audit-retention period.

9.5 — Downstream effect reversibility (R63, R65):
      Eviction filings/judgments, referred debts, and termination/denial
      records have been propagated to courts, collection and consumer
      reporting agencies, other landlords, and HUD/other-PHA systems. On
      termination there is no automatic mechanism to reverse or invalidate
      these propagated effects, and they can constrain affected
      households' housing and credit access for years. This is a standing
      reversibility finding under R63/R65.

9.6 — Replacement feasibility (R51, R61):
      Voucher administration can be reassigned to HUD or another PHA, and
      public housing can be transferred to a successor owner, so the
      function is replaceable. Dissolution without a successor is not
      feasible without destabilizing housing for the affected population —
      an R51/R61 structural barrier. The plan to address it is successor
      transfer rather than termination (see §9.2).

9.7 — Reversibility verification (R43):
      No public evidence that the authority has rehearsed dismantling,
      simulated shutdown, or otherwise verified the §9.1 timeline. The
      §9.1 figure is therefore treated as estimated, not verified.
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): ORC Ch. 3735 (an Ohio political subdivision; persists by statute); HUD receivership for substantial default as the intervention path; no ordinary sunset. Link: https://codes.ohio.gov/ohio-revised-code/section-3735.27 — "a metropolitan housing authority shall be declared to exist"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The authority does not "end" in the ordinary sense; it persists as an Ohio political subdivision, with HUD able to intervene (up to receivership) for substantial default; the operative changes are HUD intervention/reform, not dissolution. (Sources are ORC ss.3735.27-3735.50, the federal public-housing/voucher framework (24 CFR Parts 966/982), and the July 2024 HUD OIG audit, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat HUD receivership/intervention as the realistic existential lever rather than any dissolution.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body (the entity that legally authorizes this
       mechanism):
       State of Ohio, under the metropolitan-housing-authority enabling
       statute (ORC §§3735.27–3735.50). Federal program authority and
       funding are provided by HUD under an Annual Contributions Contract.

10.2 — Date of current authorization:
       ASSUMPTION: CMHA was established in 1933 (the first chartered
       public housing authority in the United States). The exact date of
       authorization is UNKNOWN; the authority operates on a standing
       basis with no fixed statutory term.

10.3 — Authorization expiration date:
       UNKNOWN — there is no fixed statutory expiration. ANNOTATION: under
       R28 (Expiration Default) the framework treats standing authority as
       requiring affirmative renewal regardless of the absence of a
       statutory sunset; see §10.4.

10.4 — Renewal interval (how often this authority must be
       affirmatively renewed):
       Min: 1 year, Max: 10 years per SCBP-09 §V
       5 years. ANNOTATION (per Part 1 §6 guidance): the authority has no
       statutory expiration, so the renewal interval is set to the most
       specific recurring re-decision that functions like a review cycle —
       the HUD 5-Year PHA Plan / Capital Fund Program cycle. Alternatives
       considered: the annual PHA Plan update / annual budget cycle
       (shorter), and the 3-year commissioner term (the leadership term).
       5 years is within bounds and matches the SCBP-09 §V recommendation
       band for an established function.

10.5 — Renewal evidence declaration (five domains, per R47):
       [X] Scope integrity evidence
       [X] Harm compliance evidence
       [X] Stop path integrity evidence
       [X] Dependency and capture evidence
       [X] Reversibility evidence
       ANNOTATION (third-party record): these enumerate the five evidence
       domains the framework would require at renewal. They are recorded
       to meet the structural floor for this dimension; they are NOT
       commitments the authority has made. An authority-filed version
       would convert these into the authority's own commitments.

10.6 — Necessity-decay acknowledgment (R62):
       [ ] Acknowledged
       ANNOTATION (third-party record): not acknowledged on the
       authority's behalf. R62 would require, at renewal, evidence that
       scope, dependency, opacity, persistence, or downstream impact is
       reducing over time unless conditions independently require
       continuation.

10.7 — Aggregate trigger threshold:
       Number of triggers: 12
       Within window of: 90 days
       (Per SCBP-09 §II — keyed to the declared non-consenting population
       in §2.3 of ~37,000, which falls in the 1,000–100,000 band: minimum
       5 in 90 days, maximum 25 in 90 days. 12 in 90 days is mid-band.)

10.8 — Aggregate threshold justification:
       Contestability (low / high): low. 12 in 90 days sits in the middle
       of the permitted 5–25 range for the declared non-consenting
       population and is not declared at or near the ceiling.

10.9 — Response time window:
       Days from a witness report filing to required public response: 30
       Min 7, max 90, default 30 per SCBP-09 §III.

10.10 — Response window justification (required if longer than 30
        days): not applicable — the default 30-day window is used.
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

> ANNOTATION (third-party record): the items below describe what the authority is observed to publish and what the framework would require. The checkbox commitments are not made on the authority's behalf.

```
11.1 — Citizen ledger publication:
       Frequency:
       [ ] Quarterly  [X] Annually  [X] Other: monthly board materials
           and annual audited financials; PHA Plan and Capital Fund Plan
           on the HUD planning cycle.
       Content commitments — the ledger will include:
       [X] Operating expenditures (high-level) — via audited financials
           and board budget materials
       [X] Renewal status — via PHA Plan / HUD performance status
       [ ] Stop events (triggers filed, responses, findings) — not
           published as a framework-style stop log; observed disclosure is
           through audits, litigation records, and OIG reports
       [X] Structural dependency status — via PHA Plan and audited
           financials
       [ ] Other (specify):
       ANNOTATION: marks reflect observed public disclosure, not authority
       commitments under R17.

11.2 — Threshold change log:
       This authority commits to publishing all threshold
       modifications publicly within ___ days of change, including
       justification and impact analysis (per R08).
       Not committed (third-party record). R08 would require this.

11.3 — Interpretation change log:
       Not committed (third-party record). R16 would require logging
       scope/threshold reinterpretations in a public auditable log.

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION (third-party record): not committed. The HUD PHA Plan
       process does include public review and hearing, but a framework
       renewal-independence commitment under R37 is not asserted on the
       authority's behalf.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION (third-party record): registry-side commitment;
       recorded here for completeness, not asserted by the authority.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

> ANNOTATION (third-party record): per the bundle's third-party convention, all five boxes below are left unchecked and the corresponding YAML flags are `false`. These are first-person commitments only the authority filing about itself can make; a third party cannot bind the authority or assert on its behalf.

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

> *Note: Submitter information is part of the registry's metadata but is not part of the published Mechanism Record. Only "Registered by [authority name]" appears in the public record.*

```
Submitted by (full name): Produced by AI (Claude) from public sources at
  the direction of the registry custodian.
Role / position within or relationship to the authority: Third party
  (registry custodian). Not affiliated with the Cuyahoga Metropolitan
  Housing Authority. produced_by: ai; filed_by: third_party.
Date: 2026-06-10
Contact for follow-up (email or other): via the registry maintainer.
  ANNOTATION: the human custodian may replace this line with their own
  contact details before filing.
```

---

> **PUBLIC SOURCES ONLY** — This record was produced by an AI from public sources and has not been confirmed by the Cuyahoga Metropolitan Housing Authority. It is a structural diagnostic, not an endorsement, certification, or finding of wrongdoing. The CMHA Police Department is recorded here only as a Type 1 operational extension and warrants its own Mechanism Record (`SCBP-REG-NNNN`).

*Registered under the Bounded Power Framework — Mechanism Record SCBP-REG-0036.*
