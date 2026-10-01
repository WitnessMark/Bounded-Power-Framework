---
mechanism_id: SCBP-REG-0011
mechanism_name: "City of Shaker Heights Department of Public Works"
authority_acronym: "DPW"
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
primary_postal_code: 44120
primary_address: "15600 Chagrin Boulevard, Shaker Heights, OH 44120"
primary_url: "https://www.shakerheightsoh.gov/192/Public-Works"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: UNKNOWN
expiration_date: UNKNOWN
renewal_interval_years: 1
funding_types:
  - local_government_mandatory
  - self_funded_fee_for_service
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - general_public
  - residents_of_geographic_area
  - customers
  - non_consenting_third_parties
affected_population_estimate: 29439
non_consenting_population_estimate: 29439
entity_size: medium
geographic_specificity: single_municipality
geographic_reach: "City of Shaker Heights, Cuyahoga County, Ohio (approximately 6.3 square miles)"
aggregate_threshold_count: 8
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - bodily_harm
  - agency_impairment
  - ecological_damage
  - informational_sovereignty
  - bodily_harm_indirect
algorithmic_decision_systems_used: false
dependency_count_type1: 3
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
> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party (`produced_by: ai`) from publicly available information. It has **not** been confirmed by the authority it describes. Every §4 harm threshold, stop path, exclusion, and commitment below is a third-party reconstruction from statute and public record, not a declaration made by the Department of Public Works. Reconstructed thresholds are marked as candidates. If the authority files corrections, this record is updated in place: the banner is removed, `filed_by` flips to `authority`, and `status` flips to `ACTIVE`.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

---

# Mechanism Record — City of Shaker Heights Department of Public Works

*Bounded Power Framework — Structural Disclosure Form (v1.0 structure)*

---

## SECTION 1 — What is this authority?

> ANNOTATION (scoping): The named target is a single municipal operating department with one director, one charter chapter (Codified Ordinances Ch. 123), and one coherent service/coercive surface — not a composite or whole-government entity. It therefore runs as a single bounded mechanism and no per-department decomposition question applies. Two functions that residents often associate with "public works" are scoped **out** because they are exercised by other authorities: (a) drinking-water supply, distribution, billing, and shutoff, exercised by the **Cleveland Division of Water** under a long-term service agreement; and (b) regional wastewater conveyance, treatment, and stormwater billing, exercised by the **Northeast Ohio Regional Sewer District (NEORSD)**. Each warrants its own Mechanism Record. This record covers only the DPW's own authority.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      City of Shaker Heights Department of Public Works ("Public Works,"
      "DPW," locally also "the Service Department").

1.2 — Functional description:
      The DPW maintains and operates the City's physical infrastructure and
      core municipal services within city limits. In plain functional terms it:
      - collects refuse, recycling, and yard/bulk waste from residential and
        City properties on a mandatory municipal collection model;
      - maintains and repairs streets, sidewalks, curbs, and the public
        right-of-way, and controls obstructions and street openings within it;
      - maintains the local sanitary and storm sewer collection system, inspects
        and orders work on private sewer laterals, and requires connection to
        sanitary/storm sewers (Ch. 159, Sewers; former §123.05 was repealed by
        Ord. 09-36 in 2009);
      - performs work on or affecting private property (e.g., lateral repair,
        sidewalk repair, nuisance-lot mowing of overgrown/greenspace parcels)
        and charges the owner for that work (service charges, Ch. 123.06/123.08);
      - certifies unpaid service charges and assessments to the Cuyahoga County
        Fiscal Officer, which places them on the real-property tax duplicate as
        special assessments, where they become liens collected as taxes and,
        if unpaid, are enforceable through county tax-foreclosure;
      - performs snow and ice control, forestry/tree maintenance, parks and
        public-grounds maintenance, fleet maintenance, animal control, and
        engineering services.
      What it does NOT do: it does not arrest, detain, criminally fine, or search;
      it does not supply, bill, or shut off drinking water (Cleveland Division of
      Water); and it does not treat regional wastewater or bill regional sewer
      service (NEORSD).

1.3 — Authority classification:
      [x] Direct — issues binding directives (mandatory sewer connection,
          mandatory refuse service charges, owner-billed work, certification of
          charges as property liens).
      [ ] Indirect
      [ ] Both
      ANNOTATION: A limited indirect channel exists and is recorded in §3.5 and
      §6.8 — the DPW's certification of a charge causes the County to place a lien
      on a tax duplicate. The DPW's own authority is classified direct; the County
      operationalization is recorded as an external-system relationship, not as a
      reclassification of the DPW.

1.4 — Domain (select primary; mark others if applicable):
     [x] Government (primary)
     [ ] Economic
     [ ] Technology
     [x] Infrastructure
     [ ] Data / Information
     [ ] Education
     [ ] Healthcare
     [ ] Cultural / Religious
     [ ] Voluntary association
     [ ] Other (describe):
     ANNOTATION: YAML `domain` uses the schema's enumerated value `government`;
     "Infrastructure" is a form checkbox option without a matching YAML enum value.

1.5 — Statutory or constitutional basis:
      - Charter of the City of Shaker Heights, Art. V, Sec. 1 (Service Department).
      - Codified Ordinances of the City of Shaker Heights, Ch. 123 (Department of
        Public Works), §§123.01 (establishment and personnel), 123.02 (organization,
        powers and duties), 123.03 (rules), 123.04 (Superintendent of Parks and
        Forestry), 123.05 (repealed 2009; see Ch. 159), 123.06 (service
        charges for work performed), 123.07 (sale of leaf humus and mulch),
        123.08 (services and equipment charges).
      - Ohio Revised Code 735.01 et seq. (municipal departments of public service).
      - Special-assessment certification and lien collection: Ohio Revised Code
        provisions authorizing political subdivisions to certify unpaid utility,
        refuse, and maintenance charges to the county auditor for placement on the
        tax duplicate (see also R.C. 743.04 for the analogous water-rent lien
        mechanism, applicable to the water provider rather than to the DPW).
        ASSUMPTION: the exact R.C. section(s) the City invokes for refuse/sewer/
        street-maintenance assessment certification are not confirmed from the
        public sources reviewed; the certification-to-lien mechanism itself is
        confirmed by the Cuyahoga County Fiscal Officer's published description of
        special assessments.
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): Shaker Heights Codified Ordinances Ch. 123 (service charges/sewer; §§123.06/123.08; sewer rules in Ch. 159, former §123.05 repealed 2009); City Charter/Administrative Code (the DPW); Cuyahoga County Fiscal Officer (assessment certification); Cleveland Division of Water and NEORSD (services the DPW does NOT provide). Link: https://codelibrary.amlegal.com/codes/shakerhts/latest/shakerhts_oh/0-0-0-6529 — "The Director of Public Works shall be the executive head of the Public Works Department, under the direction of the Mayor."
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description (mandatory refuse, street/right-of-way maintenance, sewer connection, owner-billed work, certification of charges as county liens, snow/forestry/parks/fleet/animal control) and the "direct" classification verified against Ch. 123 and the city DPW page; drinking water (Cleveland) and regional wastewater (NEORSD) are explicitly outside its scope. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could mark "both" for the lien-certification channel; the record keeps "direct" and records the County operationalization as an external-system relationship.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [x] General public (no opt-in required to be affected)
     [x] Residents of defined geographic area: City of Shaker Heights, OH
     [x] Customers / voluntary service users: residents and property owners
         receiving refuse, recycling, and local sewer service
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [ ] Criminal justice involved individuals
     [ ] Children / minors
     [ ] Vulnerable populations (specify):
     [ ] Future generations (long-duration environmental or financial impact)
     [x] Non-consenting third parties (describe): owners and occupants of real
         property in the City, who are subject to mandatory refuse-service charges,
         sewer-connection requirements, owner-billed work, and certification of
         unpaid charges as property liens, without opt-in.

2.2 — Approximate number of people directly affected:
      Approximately 29,439 (2020 Census city population), plus a smaller number of
      non-resident owners of Shaker Heights real property who are subject to the
      DPW's charge and assessment authority. ANNOTATION: 2020 Census; July 2023
      Census estimate ~28,541.

2.3 — Of the affected population, what number/proportion are non-consenting:
      Approximately the entire affected population (~29,439). Residency or property
      ownership in the City subjects a person to the DPW's mandatory service-charge,
      sewer-connection, and assessment authority with no opt-out, and exit (selling
      property and relocating) carries substantial financial, social, and
      relocation cost. Per the form's voluntary-but-stuck test, the relevant
      question is not "did they sign up" but "can they meaningfully leave"; for the
      resident/owner population the answer is no while they hold property in the City.

2.4 — Vulnerable population specifics:
      [ ] Children (under age of majority)
      [ ] Patients during medical care
      [ ] Detained or confined persons
      [ ] Persons in coercive economic relationships
      [ ] Persons unable to advocate for themselves due to disability,
          incapacity, or circumstance
      ANNOTATION: No box checked. The assessment-lien instrument falls hardest on
      fixed-income and elderly homeowners because it attaches to the property-tax
      bill; this is recorded as an indirect harm pathway in §4.7 rather than as a
      declared vulnerable-population designation, because public sources do not show
      the DPW targeting or specifically protecting such persons.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): 2020 U.S. Census (29,439 residents); Ch. 123 (mandatory municipal collection and sewer connection bind all residents/owners). Link: https://ohioauditor.gov/AuditSearch/Reports/2025/City_of_Shaker_Heights_2024_Cuyahoga_FINAL.pdf — "a population of 29,439, (2020 Census)"
Claim Type:
[ ] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: 29,439 resident anchor; mandatory refuse and sewer-connection models make residents/owners non-consenting (no opt-in). §II 1,000-100,000 band. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): Counting non-resident owners would raise the figure slightly but stay in the same §II band.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      [x] Single municipality: City of Shaker Heights, Cuyahoga County, Ohio
          (approximately 6.3 square miles).
      [ ] Multi-municipality
      [ ] Single county/parish
      [ ] Multi-county
      [ ] Single state/province
      [ ] Multi-state/multi-province
      [ ] Single nation
      [ ] Multi-national
      [ ] Global, with acknowledgment of jurisdictional limits
      ANNOTATION: Limited extraterritorial activity may occur under mutual-aid or
      shared-service arrangements with neighboring jurisdictions and regional
      bodies; the DPW's own authority is bounded to city limits.

3.2 — Coercive ceiling:
      The strongest action the DPW can take against a person is financial and
      property-based, not custodial. Specific instruments:
      - Certification of unpaid DPW-originated charges (refuse/recycling, sewer,
        owner-billed work, sidewalk and nuisance-lot work) to the Cuyahoga County
        Fiscal Officer as a special assessment, placing a LIEN on the real-property
        tax duplicate, collected in the same manner as property taxes and, if
        unpaid, enforceable through county tax-foreclosure — the terminal step of
        which is loss of the property. This is the DPW's maximum coercive reach.
      - Mandatory sanitary/storm sewer connection requirements and orders to repair
        or replace private laterals (Ch. 159; former §123.05 repealed 2009).
      - Performance of work on or affecting private property with the cost billed to
        the owner (Ch. 123.06, 123.08).
      - Control of the public right-of-way: street-opening/obstruction permits and
        orders to remove obstructions.
      Numerical/temporal limits: service charges are cost-recovery amounts;
      certified assessments carry statutory penalties plus a county administrative
      fee (the Cuyahoga County special-assessment process adds collection costs).
      ASSUMPTION: specific per-action dollar ceilings and the City's fee schedule
      for refuse, sewer, and work charges are set by ordinance/resolution not fully
      reproduced in the public sources reviewed; marked UNKNOWN at the line-item
      level. The DPW may NOT detain, arrest, criminally fine, search persons, or
      shut off drinking water.

3.3 — Resource ceiling:
      Maximum operating budget: UNKNOWN at a precise figure. The DPW is described
      in public reporting as one of the City's largest departments; the City's total
      annual expenditures are in the low tens of millions of dollars, and the City's
      annual capital budgets itemize multiple DPW lines (equipment, streets,
      facilities, sewers). ANNOTATION: a specific DPW operating appropriation should
      be read from the City's published annual General Fund budget and capital
      budget books.
      Maximum staff (FTE): approximately 84 year-round plus approximately 10
      seasonal employees (2024 public reporting).
      Maximum data systems and data volume: work-order/asset-management records and
      performance metrics (a Citistat-style inspection-metrics program is referenced
      in public reporting), GIS, sewer-camera inspection footage, and address-level
      service records. Volume UNKNOWN.

3.4 — Explicit exclusions — what this authority may NOT do:
      ANNOTATION: In a third-party record these exclusions are a reconstruction of
      the DPW's outer bounds from statute and the allocation of functions to other
      authorities, not commitments the DPW has declared. They are marked as
      candidate exclusions.
      [x] Geographic exclusions: may not exercise its authority outside the
          corporate limits of the City of Shaker Heights, except under express
          mutual-aid or shared-service arrangement.
      [x] Action exclusions (what enforcement actions are off-limits): may not
          arrest, detain, criminally cite, or search persons; may not supply, bill,
          meter, or shut off drinking water (Cleveland Division of Water); may not
          treat or bill regional wastewater/stormwater service (NEORSD); may not
          adjudicate zoning, building permits, or housing-code prosecutions (City
          Planning / Building & Housing and the Municipal Court).
      [x] Data exclusions (what data may not be collected, retained, or shared):
          candidate/UNKNOWN — no public commitment limiting collection, retention,
          or sharing of address-level service data or sewer-lateral inspection
          footage was located. The absence of such a commitment is itself recorded
          (see §4.6 and §8.6).
      [x] Procedural exclusions (e.g., may not enter into revenue-share contractor
          relationships): candidate/UNKNOWN — no public structural pre-commitment
          against revenue-share or outcome-tied contractor compensation was located
          for DPW contracts.
      [x] Temporal exclusions (e.g., may not act outside declared operational
          hours): the DPW's Service Center operates Mon–Fri business hours and the
          Recycling Center operates weekend hours; emergency operations (snow/ice,
          sewer backups) run outside those hours by necessity.
      [ ] Other exclusions:

3.5 — Indirect influence boundaries:
      The DPW's certification of an unpaid charge materially shapes a decision made
      by another authority: the Cuyahoga County Fiscal Officer's placement of a lien
      on the property-tax duplicate. Output: a certified charge. User of the output:
      the County. Decision shaped: the attachment of a collectable lien to a specific
      parcel. This is the principal indirect channel and is also recorded under §6.8.

3.6 — Anti-proxy declaration:
      Candidate (third-party reconstruction): the DPW's service-charge and
      assessment authority should not be used as a substitute to achieve outcomes
      reserved to other authorities (e.g., to accomplish housing-code or nuisance
      penalties that belong to Building & Housing or the Municipal Court) where the
      charge mechanism would produce a materially equivalent restrictive effect
      without the procedural protections of the reserved process. No public evidence
      of such proxy use was located; this is recorded as the structural boundary the
      framework asks to be pre-committed.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): Ch. 159 (sewers; former §123.05 repealed 2009), 123.06/123.08 (service charges, owner-billed work); certification of unpaid charges to the Cuyahoga County Fiscal Officer (liens collected as taxes; tax-foreclosure if unpaid; ANNOTATION: the ordinance authorizing certification was not located in Ch. 123 — UNKNOWN); the DPW does not arrest, detain, criminally fine, or search. Link: https://codelibrary.amlegal.com/codes/shakerhts/latest/shakerhts_oh/0-0-0-6543 — "The Director of Public Works is hereby authorized to perform street, driveway and sidewalk repairs"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Coercive ceiling = mandatory service/connection, owner-billed corrective work, and certification of unpaid charges as property-tax liens enforceable through County tax-foreclosure; it exercises no police power. Budget/FTE UNKNOWN. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could read the lien-to-foreclosure pathway as the heaviest practical lever; the record notes the County, not the DPW, executes foreclosure.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION: Every threshold below is a third-party reconstruction (`produced_by: ai`), stated as a candidate measurable condition. The DPW has not declared these thresholds. Candidates are written as observable conditions so they could be adopted or contested; they are not commitments by the authority.

```
4.1 — Bodily harm threshold:
      Threshold (candidate, measurable): a stop review is warranted if, in any
      rolling 12-month period, sanitary-sewer backups into occupied structures
      attributable to City main-line blockage or failure exceed a per-connection
      rate to be set against a peer benchmark of comparable Ohio inner-ring
      suburbs; OR if a work-zone or DPW-operations incident results in a member of
      the public sustaining injury requiring medical treatment. ANNOTATION: the
      specific peer-benchmark rate is UNKNOWN from public sources and must be set
      from NEORSD/Ohio EPA backup data and regional peer data.
      [ ] Not applicable

4.2 — Agency impairment threshold:
      (Restrictions on someone's ability to communicate, participate in governance,
      access correction processes, or exercise rights)
      Threshold (candidate, measurable): a stop review is warranted if the
      proportion of special assessments certified to the County in any cycle without
      documented prior written notice to the owner and a stated opportunity to
      contest exceeds zero; i.e., any certification lacking a documented
      notice-and-contest step is a reviewable agency-impairment event.
      [ ] Not applicable

4.3 — Ecological damage threshold:
      Threshold (candidate, measurable): any sanitary sewer overflow (SSO) or
      unpermitted discharge from City-maintained collection sewers that is
      reportable to the Ohio EPA, or any exceedance of an applicable NPDES/NEORSD
      permit condition for the City's stormwater or collection system, triggers a
      stop review. ANNOTATION: this category is live for Shaker Heights because the
      City drains to the Doan Brook watershed and the Shaker Lakes and participates
      in NEORSD regional stormwater/consent-decree programs; SSO reportability is an
      observable, externally verifiable condition.
      [ ] Not applicable

4.4 — Generational binding threshold:
      [x] Not applicable — justification: the DPW does not create commitments that
      bind future generations to obligations they cannot revise beyond ordinary
      municipal capital debt and infrastructure-maintenance obligations, which are
      revisable through the City's normal budget and bonding processes and are not
      unique to the DPW. A contesting party may file a Challenge under SCBP-08.

4.5 — Communicative suppression threshold:
      [x] Not applicable — justification: the DPW does not suppress, distort, or
      monopolize information others need to protect themselves or participate.
      Information-availability concerns are addressed as auditability gaps in §8,
      not as a communicative-suppression harm. A contesting party may file a
      Challenge under SCBP-08.

4.6 — Informational sovereignty threshold:
      (Permanent or indefinite informational indexing of individuals)
      Threshold (candidate, measurable): a stop review is warranted if address-level
      service records or sewer-lateral inspection footage are retained beyond the
      period necessary for the maintenance, billing, or compliance purpose for which
      they were collected, or are retained on an indefinite basis without a stated
      retention limit (R18, R22). ANNOTATION: no public retention schedule for these
      records was located; the candidate threshold targets indefinite retention.
      [ ] Not applicable

4.7 — Additional harm thresholds (any harm category not covered above):
      Category name: Financial-distress / housing-stability harm (indirect bodily
      and agency pathway).
      Threshold (candidate, measurable): a stop review is warranted if the number of
      DPW-originated special assessments that become delinquent and enter Cuyahoga
      County tax-foreclosure proceedings in any 12-month period exceeds a benchmark
      to be set against comparable Ohio municipalities, OR shows year-over-year
      increase for two consecutive years. Rationale: the assessment-to-lien
      instrument converts an unpaid service charge into an obligation collected as
      property tax and ultimately enforceable through foreclosure; concentration of
      this effect is a measurable structural-harm signal. ANNOTATION: recorded in
      YAML as `bodily_harm_indirect` per the schema's foreclosure-linked pathway
      convention.

4.8 — Threshold change-log commitment (per R08):
      [ ] Yes — committed
      [x] Cannot commit — explain: this is a third-party record. A change-log
          commitment is a first-person commitment only the authority can make; no
          public DPW threshold change-log commitment was located. Marked per the
          third-party convention.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — City Council legislative action; Judicial order / statutory assessment appeal; State/regional environmental regulator; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — City Council legislative action; Judicial order / statutory assessment appeal; State/regional environmental regulator; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — City Council legislative action; Judicial order / statutory assessment appeal; State/regional environmental regulator; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — City Council legislative action; Judicial order / statutory assessment appeal; State/regional environmental regulator; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: indefinite retention or classification of individuals with no built-in exit; safeguard: independent stop paths declared in §5 — City Council legislative action; Judicial order / statutory assessment appeal; State/regional environmental regulator, plus any removal/expiration process; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] No effect — basis: the §4.3 ecological cost is reversible and NPDES-regulated (captured under §4.3); no irreversible-floor crossing or generational binding is declared.

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint).*

---

### Evidence Basis — Section 4

```text
Source(s): NEORSD / Ohio EPA (sewer-backup and SSO/NPDES data; Doan Brook watershed and consent-decree programs); Ch. 123 assessment process; Cuyahoga County tax-foreclosure data; address-level service/inspection records. Link: https://codelibrary.amlegal.com/codes/shakerhts/latest/shakerhts_oh/0-0-0-8037 — "No person shall discharge or cause or allow to be discharged into the sanitary sewer"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates: bodily (sewer backups into occupied structures), ecological (reportable SSO/permit exceedance in the Doan Brook/Shaker Lakes watershed under NEORSD/NPDES), agency-impairment (assessments certified without process), informational (indefinite retention of address-level records/lateral footage), and a tax-foreclosure-volume benchmark. Specific peer rates UNKNOWN from public sources. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat SSO/permit compliance as wholly NEORSD/Ohio EPA's domain; the record frames the City's collection-system performance as the contributing lever.
```

---

## SECTION 5 — What stops it?

> ANNOTATION: Stop paths below are reconstructed by a third party from the City's governance structure and Ohio law. Independence is assessed against that structure.

```
STOP PATH 1 — City Council legislative action
  Who can activate it: Shaker Heights City Council (seven members), a legislative
    body separate from the appointed DPW Director and the executive.
  Trigger condition: judgment-based — by ordinance or resolution and through the
    annual appropriation, Council may amend or repeal Ch. 123, defund or restructure
    the department, or halt specific programs.
  What "stopped" means: operations of a defunded or repealed function halt;
    statutory authorization for that function lapses.
  Independence justification: Council is the City's legislative branch; it is not
    within the DPW's reporting chain and controls the DPW's appropriation. The
    Council's Safety & Public Works Committee separately reviews DPW action plans
    and legislation referred by the department.
  Post-stop review process and timeline: through the public Council legislative and
    budget calendar; meetings and agendas are public. Specific timeline UNKNOWN.

STOP PATH 2 — Judicial order / statutory assessment appeal
  Who can activate it: any person with standing (e.g., a property owner) before the
    Cuyahoga County Court of Common Pleas or other court of competent jurisdiction,
    including the statutory right to object to or appeal a special assessment.
  Trigger condition: both — threshold-based (a defective or unlawful assessment or
    charge) and judgment-based (injunctive relief).
  What "stopped" means: a specific assessment or action is enjoined, vacated, or
    reversed; collection of a contested lien is stayed.
  Independence justification: the judiciary is structurally independent of the City
    executive and of the DPW.
  Post-stop review process and timeline: ordinary civil/appeal timelines; UNKNOWN
    at a specific figure.

STOP PATH 3 — State/regional environmental regulator
  Who can activate it: the Ohio EPA (NPDES and water-quality authority) and, for
    regional sewer/stormwater, the Northeast Ohio Regional Sewer District and the
    federal consent-decree framework governing the regional system.
  Trigger condition: threshold-based — a permit exceedance, reportable discharge,
    or consent-decree noncompliance.
  What "stopped" means: noncompliant collection-system operations are subject to
    enforcement, required corrective action, or compelled cessation of the
    offending activity.
  Independence justification: Ohio EPA is a state agency and NEORSD is a separate
    regional authority; neither is within the City's or the DPW's control.
  Post-stop review process and timeline: statutory/administrative enforcement
    timelines; UNKNOWN at a specific figure.

  ANNOTATION (additional path): the Mayor, who appoints and directs the DPW
  Director, may also halt or redirect operations; this path is recorded but NOT
  counted toward the three required independent paths because it is internal to the
  executive the framework treats as the authority. The electoral check on the Mayor
  and the Ohio Auditor of State's fiscal oversight are further external checks.

5.4 — Penalty for activating stop:
      [x] Confirmed — no penalty applies (reconstructed): Ohio law provides a right
          to object to and appeal special assessments, and to petition courts and
          regulators, without penalty for good-faith use. ANNOTATION: confirmation
          rests on statutory appeal/objection rights, not on a DPW declaration.
      [ ] Exception claimed

5.5 — Stop-path independence verification:
      [x] Yes — explain how: Council (legislative), the courts, and Ohio EPA/NEORSD
          (state/regional regulators) can each act without the DPW's cooperation
          and survive the DPW's or the executive's refusal to act.
      [ ] No

5.6 — Civic trigger acknowledgment (per SCBP-08):
      [ ] Acknowledged
      ANNOTATION: left unchecked per the third-party convention — this is a
      first-person acknowledgment only the authority can make. No public DPW
      acknowledgment of a civic-trigger response obligation was located.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): ORC Ch. 2506 (appeal of assessments/orders to the Court of Common Pleas); Cuyahoga County (assessment/foreclosure process); Ohio EPA / NEORSD (permit enforcement); City Council; the courts. Link: https://codes.ohio.gov/ohio-revised-code/section-2506.01 — "may be reviewed by the court of common pleas of the county in which the principal office of the political subdivision is located"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the R.C. 2506 assessment-appeal route, Ohio EPA/NEORSD permit enforcement, the County process, and Council oversight, all independent of the DPW. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight Ohio EPA/NEORSD enforcement above the assessment appeal; the record records both.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under this authority):
      (1) Refuse, recycling, and waste-disposal contractor(s) and the transfer
          station/landfill that receive City-collected waste.
          Relationship: service/disposal contract. Compensation: [x] Flat fee per
          action / [x] Hourly / project-based (per contract). ANNOTATION: specific
          contract terms UNKNOWN; no public revenue-share or outcome-tied structure
          was located.
      (2) Street, sidewalk, and sewer construction/paving contractors performing
          capital and repair work under City contracts.
          Compensation: [x] Hourly / project-based.
      (3) Forestry/tree-service contractors performing tree maintenance and removal.
          Compensation: [x] Hourly / project-based.
      (Count: 3)

6.2 — Type 2 dependencies (independent authorities with a structural relationship):
      (1) Cleveland Division of Water — supplies and maintains water distribution
          within the City under a long-term (20-year) service agreement; upstream
          relationship for water infrastructure; coordinates on street openings.
      (2) Northeast Ohio Regional Sewer District (NEORSD) — regional wastewater
          conveyance/treatment, stormwater program, consent-decree obligations, and
          community cost-share funding; upstream and structurally entangled with the
          City's collection-system obligations.
      (3) Cuyahoga County Fiscal Officer / County Treasurer — receives the DPW's
          certified charges and collects them as special assessments/liens; the
          operationalizing authority for the DPW's coercive ceiling (see §6.8).
      (4) Ohio EPA — NPDES/water-quality permitting and enforcement over the
          collection and stormwater system.
      (5) City of Shaker Heights Planning and Building & Housing Departments and the
          Municipal Court — adjacent City authorities with which the DPW coordinates
          on right-of-way, nuisance, and code matters.
      (Count: 5)

6.3 — Type 3 dependencies (infrastructure whose failure would compromise stop paths
      or auditability):
      (1) The DPW's work-order/asset-management and records systems, GIS, and
          sewer-camera inspection records — if lost or inaccessible, the DPW cannot
          demonstrate compliance with maintenance, retention, or threshold
          conditions, compromising audit-based and regulator-based stop paths.
      (2) The Cuyahoga County tax-duplicate and assessment-recording system — the
          authoritative record of certified DPW charges and liens; its failure
          would compromise the record on which assessment appeals (Stop Path 2)
          depend.
      (Count: 2)

6.4 — Capture risk identification:
      [ ] No
      [x] Yes — identify and describe the structural risk: several single-source
          dependencies cannot be replaced within 90 days and control infrastructure
          or channels essential to the DPW's function: (a) drinking-water
          distribution within the City is provided solely by the Cleveland Division
          of Water under a 20-year agreement; (b) regional wastewater treatment and
          stormwater compliance run solely through NEORSD; (c) the DPW's coercive
          ceiling is operationalized solely through the Cuyahoga County Fiscal
          Officer. None is substitutable on a short timeline. Funding concentration
          (share of DPW support from any single source) is UNKNOWN from public
          sources; recorded as UNKNOWN rather than assumed.

6.5 — Reversibility-affecting dependencies:
      NEORSD consent-decree and regional-program obligations, City capital debt tied
      to DPW infrastructure, collective-bargaining obligations for DPW staff, and
      special assessments already certified to the County (which persist as liens
      independent of the DPW) would each make dismantling within a short declared
      timeline harder (see §9.3, §9.5).

6.6 — Coordination disclosures:
      The DPW coordinates operationally with the Cleveland Division of Water, NEORSD,
      the Cuyahoga County Fiscal Officer, Ohio EPA, and neighboring jurisdictions
      (mutual aid / shared services). These coordinations do not appear to constitute
      a single shared authority system under R55/R59, but the water and regional-sewer
      relationships are structurally significant and are recorded here.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: left unchecked per the third-party convention; a completeness
      assertion is a first-person commitment only the authority can make.

6.8 — External authority operationalization (R72):
      (1) External authority: Cuyahoga County Fiscal Officer / County Treasurer.
          What they decide: placement of a certified charge as a special assessment
          and lien on the property-tax duplicate, and its collection as taxes.
          How operationalized as the DPW's authority: the DPW certifies an unpaid
          charge; the County's placement is what gives the charge its lien force and
          foreclosure exposure. The affected party experiences the consequence on
          their County tax bill.
          Can the affected party distinguish the DPW's decision from the County's?
          Partly — the charge originates with the City/DPW but appears and is
          enforced through the County tax system; the distinction is not obvious to
          a typical property owner.
      (2) External authority: Cleveland Division of Water.
          What they decide: water service, billing, and shutoff for City addresses.
          How operationalized: residents experience water service as a City utility
          matter though the deciding authority is Cleveland; the DPW does not control
          it. Recorded here to mark the boundary, not as a DPW operationalization.
          Distinguishable by the affected party? Often not, without inquiry.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): City funding (Council appropriation plus service charges); Cuyahoga County Fiscal Officer (lien operationalization, R60); NEORSD (regional wastewater) and Cleveland Division of Water (coordinated with, not controlled); the ORC/Ohio EPA permit framework. Link: https://codelibrary.amlegal.com/codes/shakerhts/latest/shakerhts_oh/0-0-0-6580 — "the Director of Finance is hereby authorized to charge such rates to the public for such services rendered"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: city appropriation plus fee revenue, the County for lien collection (R60), and the regional water/wastewater authorities the DPW coordinates with but does not control. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify NEORSD/Cleveland Water as independent authorities rather than dependencies; the record records the coordination boundary.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      Reconstructed from public reporting; for each: name / source / role /
      publication status (Aggregate / Individual / Methodology):
      - Work-order completion and inspection metrics (a Citistat-style program is
        referenced) / DPW operations / prioritizes and tracks service delivery /
        Aggregate: partial (some figures appear in budget and management reporting);
        Individual: N; Methodology: N. FLAG: Aggregate-partial + Methodology-N is an
        R67 auditability concern.
      - Refuse/recycling tonnage and route data / DPW sanitation / sizing and routing
        of collection / Aggregate: UNKNOWN; Individual: N; Methodology: N.
      - Sewer backup / SSO and lateral-inspection records / DPW sewers + NEORSD/Ohio
        EPA / triggers repair and reporting / Aggregate: partial via regulators;
        Individual: N; Methodology: N.
      - Pavement-condition and snow-route-completion data / DPW streets / capital and
        operational prioritization / Aggregate: partial (capital budget); Individual:
        N; Methodology: N.
      ANNOTATION: publication-status values are reconstructed; the DPW has not
      declared a metric set. Any metric materially influencing outcomes that is
      Aggregate-N + Individual-N + Methodology-N would be a presumptive R79 concern.

7.2 — Indirect signals:
      Prioritization of streets, snow routes, and nuisance-lot mowing; performance
      targets associated with the inspection-metrics program; resident complaint
      volume and Council-member referrals. These informally influence where and how
      quickly the DPW acts and are disclosed here though they do not appear as formal
      public metrics.

7.3 — Algorithmic decision systems:
      [ ] Yes
      [x] No — ANNOTATION: a performance-management/inspection-metrics dashboard
          (Citistat-style) is referenced in public reporting, but no automated or
          AI-based decision system that determines enforcement, allocation, or
          charge outcomes was located. YAML `algorithmic_decision_systems_used: false`.

7.4 — Outcome-versus-declaration check (per R79, R80):
      [ ] Committed — describe process:
      [ ] Cannot commit
      ANNOTATION: left unmarked as a commitment per the third-party convention. The
      City's annual budget and management reporting provide a partial outcome record
      against which a declared metric set could be tested, but no DPW commitment to a
      formal outcome-vs-declaration process was located.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): Ch. 123 service/assessment records; address-level service and sewer-lateral inspection records; County assessment/foreclosure records; the Ohio Public Records Act. Link: https://codes.ohio.gov/ohio-revised-code/section-149.43 — "all public records responsive to the request shall be promptly prepared and made available for inspection"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping records are service/assessment records and inspection findings, subject to the Ohio Public Records Act; County assessment and foreclosure data are the downstream signals. No proprietary scoring layer. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note address-level record retention is the §4.6 concern; the record treats the public-records framework as the transparency signal.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      The Council's Safety & Public Works Committee reviews the DPW's annual action
      plans and legislation referred to Council, and the annual budget/appropriation
      process reviews scope and spending. These are operated by the legislative
      branch and run at least annually. ANNOTATION: they are judgment-based and not
      a dedicated automatic drift-detection mechanism with public triggers.

8.2 — Capture risk monitoring:
      No dedicated capture-risk monitoring mechanism (for funding concentration,
      contractor-dependency drift, or revolving-door risk) specific to the DPW was
      located in public sources. Recorded as a gap.

8.3 — Audit interfaces:
      - Published proactively: annual operating and capital budget books, Council
        and committee agendas/minutes, the City website's Public Works pages.
      - Available on request: records under the Ohio Public Records Act.
      - Restricted: personnel records, security-sensitive infrastructure details,
        and specific vendor terms may be withheld or redacted under public-records
        exemptions.

8.4 — Adversarial exposure (R81):
      An external party with no insider access can evaluate the DPW's scope,
      authorizing basis, staffing, and general budget posture from public records and
      Ohio public-records law. Gaps that limit full external evaluation: line-item
      DPW operating appropriation, the City's fee/charge schedules, data-retention
      schedules, assessment/foreclosure outcome data attributable to DPW charges, and
      specific contractor compensation terms.

8.5 — Known structural failure modes (per R42):
      Sanitary/storm sewer backups and overflows tied to legacy/combined-system
      conditions in the region (the subject of NEORSD consent-decree work); aging
      street and sewer infrastructure and capital backlog; snow/ice-response service
      complaints; disputes over special assessments and owner-billed work. ANNOTATION:
      drawn from the general profile of comparable Ohio inner-ring suburbs and public
      reporting; not an authority-declared list.

8.6 — Trade-secret / confidentiality declarations:
      - Restricted information category: limited — primarily personnel data,
        security-sensitive infrastructure detail, and vendor contract specifics.
      - Source of restriction: statutory public-records exemptions and vendor terms.
      - Auditability mitigation: aggregate disclosure through budgets and public
        meetings; records available on request.
      - R67 floor: the DPW's core scope, effect, and authorizing basis are
        publicly evaluable; the principal R67 gaps are the data-retention and
        outcome-data items noted in §8.4, recorded as findings rather than as
        claimed exemptions.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): Ohio Auditor of State audit; ORC 2506 judicial review; Ohio EPA/NEORSD permit oversight; City Council; the Ohio Public Records Act. Link: https://codes.ohio.gov/ohio-revised-code/section-117.11 — "the auditor of state shall audit each public office at least once every two fiscal years"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from the mandatory state audit, judicial review, environmental-permit oversight, Council, and public-records access, all external to the DPW. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note available oversight is not the same as exercised oversight for routine service operations.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      Candidate estimate: approximately 180–365 days to abolish or restructure the
      department by ordinance and transfer its functions, with the strong caveat that
      core services (sewer maintenance, refuse collection, snow/ice control) cannot
      cease and would have to be transferred to contractors or regional bodies rather
      than stopped. Justification: dismantling is a transfer-of-function exercise, not
      a true cessation; the binding constraint is continuity of essential services,
      not administrative wind-down speed.

9.2 — Dismantling process:
      Week 1: Council action to abolish/restructure; freeze on new DPW commitments.
      Months 1–3: procurement of replacement providers (private hauler for refuse,
      regional/contract provider for sewer maintenance, county/contract for roads);
      notice to staff and unions.
      Months 3–6: unwinding of contracts within their termination windows; archiving
      of records; transfer of sewer maintenance obligations; reassignment or
      reduction of staff.
      Throughout: NEORSD consent-decree and Ohio EPA obligations must be carried by
      whatever entity assumes the collection system.

9.3 — Entrenchment factors:
      Essential-service entrenchment (sewers, refuse, snow cannot stop without a
      replacement provider); NEORSD consent-decree and regional obligations; City
      capital debt tied to DPW infrastructure; collective-bargaining obligations for
      DPW staff; sunk infrastructure. These constitute an R61 anti-entrenchment
      finding: removal is not impractical, but it is structurally constrained and
      cannot be instantaneous.

9.4 — Data disposition:
      - Personal data (address-level service and billing records): disposition
        UNKNOWN; no public retention/destruction schedule located.
      - Institutional records: archived under the City's records-retention schedule
        and the Ohio public-records framework.
      - Derived outputs (certified charges, assessments): see §9.5 — these persist
        at the County.
      - Audit logs / work-order and inspection records: disposition UNKNOWN.

9.5 — Downstream effect reversibility (R63, R65):
      Special assessments already certified to the Cuyahoga County Fiscal Officer
      become liens on the tax duplicate and persist independent of the DPW's
      existence; they are collected and released through the County, not the DPW.
      On DPW dissolution there is no automatic mechanism to reverse or invalidate
      certified liens — an R63 downstream-reversibility finding. Reversal would
      require separate County-level action on each affected parcel.

9.6 — Replacement feasibility (R51, R61):
      The DPW's functions are individually replaceable (private hauler, regional
      sewer authority, county/contract road maintenance), but dissolution without
      pre-arranged continuity would destabilize essential services beyond the
      authorized scope. The structural barrier is service continuity, not the
      existence of substitutes; the plan to address it is staged transfer (§9.2).

9.7 — Reversibility verification (R43):
      No public evidence that the City has rehearsed or simulated a DPW wind-down was
      located. The §9.1 estimate is therefore treated as ESTIMATED, not verified.
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): City Charter/Administrative Code (the DPW exists by ordinance, not by sunset); Ch. 123; lien release on payment. Link: https://ohioauditor.gov/AuditSearch/Reports/2025/City_of_Shaker_Heights_2024_Cuyahoga_FINAL.pdf — "The Public Works Department offers backyard collection of refuse and recycling"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The DPW does not "end" in the ordinary sense; it persists by ordinance and changes through Council restructuring; its charges and liens release on payment rather than binding indefinitely. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat Council restructuring or regionalization of services as the realistic structural-change lever.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       The City of Shaker Heights — its City Council (Charter Art. V §1; Codified
       Ordinances Ch. 123) and its Mayor (who appoints and directs the Director of
       Public Works).

10.2 — Date of current authorization:
       UNKNOWN. The department exists by charter/ordinance of long standing (the City
       was incorporated in 1912); the precise establishment/most-recent-amendment
       date of Ch. 123 was not confirmed from the public sources reviewed.

10.3 — Authorization expiration date:
       UNKNOWN / none. As a standing municipal department, the DPW has no statutory
       expiration date. ANNOTATION: under R28 (Expiration Default) and R57
       (Expiration Enforcement), the absence of an expiration is itself a structural
       finding; the closest existing periodic-reauthorization mechanism is the City's
       annual budget appropriation (see §10.4).

10.4 — Renewal interval:
       1 year. ANNOTATION (reconstructed): the DPW is functionally re-authorized each
       year through the City's annual budget appropriation, which is the closest
       existing renewal mechanism and falls within the SCBP-09 §V bound of 1–10 years.
       This is a third-party characterization, not a DPW-declared renewal commitment.

10.5 — Renewal evidence declaration (per SCBP-03 §5.1, R47):
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: left unchecked per the third-party convention — these are
       forward commitments only the authority can make. The City's annual budget
       process supplies partial scope/financial evidence in practice.

10.6 — Necessity-decay acknowledgment (R62):
       [ ] Acknowledged
       ANNOTATION: left unchecked per the third-party convention.

10.7 — Aggregate trigger threshold:
       Number of triggers: 8
       Within window of: 90 days
       (Per SCBP-09 §II: declared non-consenting population ~29,439 falls in the
       1,000–100,000 band, for which the bounds are minimum 5-in-90-days and maximum
       25-in-90-days. The declared value of 8-in-90-days sits in the lower-middle of
       that band.)

10.8 — Aggregate threshold justification:
       The non-consenting population governs the band (SCBP-09 §II). For a city of
       roughly 29,000 residents/owners with no opt-out, a threshold of 8 independent
       triggers in 90 days is high enough to filter background noise yet low enough to
       keep aggregate review reachable. The value is set below the band ceiling, so
       `aggregate_threshold_contestability` is `low`.

10.9 — Response time window:
       30 days (the SCBP-09 §III default; within the 7–90 day bound).

10.10 — Response window justification (required if longer than 30 days):
        Not applicable — the declared window is the 30-day default.
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

> ANNOTATION: Publication items below describe what the City currently publishes in practice (observable from public sources). Forward commitments are first-person and are left unchecked per the third-party convention.

```
11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly  [x] Annually  [ ] Other:
       Content commitments — the ledger (in practice, the City's annual budget and
       capital books and Council reporting) includes:
       [x] Operating expenditures (high-level)
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings)
       [x] Structural dependency status (changes since last ledger) — partial, via
           capital budget and contract reporting
       [ ] Other (specify):
       ANNOTATION: characterizes existing City publication practice, not a DPW
       commitment to a framework-style citizen ledger.

11.2 — Threshold change log:
       No DPW harm-threshold change log exists, because no DPW harm thresholds have
       been declared (see §4). Window: not applicable.

11.3 — Interpretation change log:
       No public interpretation change log specific to DPW scope/threshold
       reinterpretations was located (R16 gap).

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION: the City's annual budget process is public and is conducted by
       Council (independent of the DPW Director), which partially satisfies R37 in
       practice; left unchecked as a forward commitment per the third-party convention.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: registry-side commitment; left unchecked per the third-party
       convention.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

> Filer note: this is a third-party (`PUBLIC SOURCES ONLY`) record. All five assertions are first-person commitments only the authority can make; per the framework's third-party convention all five boxes are left unchecked and all five YAML flags are `false`. A third party does not assert these on the authority's behalf.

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
Submitted by (full name): Third-party structural analysis, produced by an AI
  (Claude) from public sources using the Bounded Power Framework AI Registration
  Bundle.
Role / position within or relationship to the authority: None. Not affiliated with,
  authorized by, or speaking for the City of Shaker Heights or its Department of
  Public Works. Independent third-party diagnostic.
Date: 2026-06-10
Contact for follow-up (email or other): Registry custodian of record (filed from the
  registry filing plan as record 0011 / suffix SHPW-OH).
```

> *Note: Only "Registered by [authority name]" appears in the public record; submitter contact details are retained by the registry for follow-up only. This record is `filed_by: third_party` and is not registered by the authority.*

---

> **PUBLIC SOURCES ONLY** — Third-party Mechanism Record produced by AI (`produced_by: ai`) from public sources. Not confirmed by the City of Shaker Heights Department of Public Works. Harm thresholds, stop paths, exclusions, and commitments are third-party reconstructions and candidates, not the authority's declarations. If the authority files corrections, this record is updated in place and the banner removed.

*Registered under the Bounded Power Framework. All authority governed solely by the Structural Constitution (SCBP-04); declarations validated against SCBP-09 Registry Acceptance Standards.*
