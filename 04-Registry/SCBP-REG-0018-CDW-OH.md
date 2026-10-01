---
mechanism_id: SCBP-REG-0018
mechanism_name: "City of Cleveland Division of Water (Cleveland Water)"
authority_acronym: "CWD (Cleveland Water)"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - government
authority_classification: direct
country: US
region: OH
subregion: "Cuyahoga County, with retail and wholesale service extending into Lake, Geauga, Medina, Summit, and Lorain counties (six-county Greater Cleveland service area)"
primary_postal_code: 44114
primary_address: "Carl B. Stokes Public Utilities Building, 1201 Lakeside Avenue, Cleveland, OH 44114"
primary_url: "https://www.clevelandwater.com"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: UNKNOWN
expiration_date: UNKNOWN
renewal_interval_years: 4
funding_types:
  - self_funded_fee_for_service
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - general_public
  - residents_of_geographic_area
  - customers
  - vulnerable_populations
  - non_consenting_third_parties
affected_population_estimate: 1400000
non_consenting_population_estimate: 1400000
entity_size: large
geographic_specificity: multi_county
geographic_reach: "640-square-mile service area across ~80 communities in six Northeast Ohio counties; drinking water sourced from Lake Erie's Central Basin via four offshore intakes."
aggregate_threshold_count: 25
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
dependency_count_type1: 2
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
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

---
**PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party from publicly available information. It has **not** been confirmed by the authority it describes. Thresholds, stop paths, and commitments below are third-party reconstructions, not declarations made by the authority.
---

# Mechanism Record — City of Cleveland Division of Water (Cleveland Water)

## SECTION 1 — What is this authority?

> ANNOTATION (scope): This record is scoped to the **Division of Water** — the City of Cleveland's drinking-water supply, treatment, distribution, metering, billing, and delinquent-collection function. It **excludes** the separately-organized **Division of Water Pollution Control** (sewer and stormwater management), which is a distinct coercive instrument (it holds enforcement authority to set fines and halt service) and warrants its own Mechanism Record. It also excludes **Cleveland Public Power**, the third division of the Department of Public Utilities. Both excluded divisions imply their own per-instrument records.

> ANNOTATION (filing-plan descriptor "aquifer"): The filing-plan entry for this record carried the descriptor "aquifer." This does not correspond to any source or operation of this authority. Cleveland Water is a **Lake Erie surface-water** system; it draws raw water from four offshore intakes in Lake Erie's Central Basin and operates no groundwater/aquifer source. No aquifer function has been fabricated to satisfy the descriptor. The §4.3 irreversible-ecological-floor analysis is anchored to Lake Erie accordingly. Recommend the custodian correct or remove "aquifer" in the filing plan (the literal term "aquifer" appears in the §4.3 form text only as a generic example of an irreversible-threshold resource, not as a property of this authority).

> ANNOTATION (acronym): The filing-plan suffix is `CDW-OH`; the authority's own documents (e.g., Ohio EPA water-quality reports) abbreviate it `CWD`. The custodian-supplied suffix has been retained in the filename and `mechanism_id`; the YAML `authority_acronym` reflects the form used in the authority's own materials.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      Cleveland Water (City of Cleveland Division of Water).

1.2 — Functional description:
      The authority supplies treated drinking water to residential, commercial,
      and industrial accounts across a 640-square-mile, ~80-community service
      area in Greater Cleveland. It draws raw surface water from Lake Erie
      through four offshore intakes, treats it at four water treatment plants,
      and distributes it through roughly 5,300 miles of water mains, four-plus
      major pump stations, secondary pump stations, and storage tanks and towers.
      It meters consumption, sets and bills charges under rates adopted by
      Cleveland City Council, and operates a delinquent-collection function.

      What it can do to people, in concrete terms:
      - Set the volumetric and fixed water charges every account in its service
        area must pay to receive water (rates adopted by City Council ordinance).
      - Disconnect (terminate) water service to a property for nonpayment, after
        statutory notice.
      - Certify an unpaid, disconnected balance to the county fiscal officer as
        an assessment placed on the property-tax duplicate — a lien on the real
        property collected as property taxes (Ohio Revised Code §743.04). The
        certified lien is released on payment in full.
      - Condition new or restored service on payment of the full outstanding
        balance.
      It is the sole drinking-water supplier across its service area; affected
      parties cannot substitute another provider without vacating the property.

1.3 — Authority classification:
      [X] Direct
      [ ] Indirect
      [ ] Both
      The authority issues binding directives (charges, disconnections, lien
      certifications) that take effect against persons and property regardless
      of their agreement. (R04, R58.)

1.4 — Domain (select primary; mark others if applicable):
      [X] Government   (primary)
      [ ] Economic
      [ ] Technology
      [X] Infrastructure
      [ ] Data / Information
      [ ] Education
      [ ] Healthcare
      [ ] Cultural / Religious
      [ ] Voluntary association
      [ ] Criminal Justice
      [ ] Standards-setting
      [ ] Other
      ANNOTATION: §1.4 marks Government (primary) and Infrastructure. The YAML
      `domain` enumeration does not include an "infrastructure" value, so the
      YAML records the closest available enum value, `government`.

1.5 — Statutory or constitutional basis:
      - Charter of the City of Cleveland — establishes the Department of Public
        Utilities, which manages and supervises all city-owned utilities,
        including the Division of Water. The Division is reported as an
        Enterprise Fund of the City and is part of the City's primary government.
      - Ohio Revised Code, Title 7 (Municipal Corporations), Chapter 743
        (Utilities — Water), including §743.04 (assessment and collection of
        water rents; certification of unpaid balances as a property-tax lien).
      - Ohio EPA operating license under Ohio's Safe Drinking Water program
        (the authority operated under an unconditioned Ohio EPA license in 2024).
      - Federal Safe Drinking Water Act (SDWA), administered via US EPA and
        delegated to Ohio EPA — Maximum Contaminant Levels (MCLs), the Lead and
        Copper Rule and proposed Lead and Copper Rule Improvements (LCRI), and
        the federally-mandated Lead Service Line Replacement program.
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): City of Cleveland Charter and ORC (municipal waterworks; rate-setting by Council); ORC §743.04 (certification of unpaid balances as property-tax liens); Cleveland Water public reporting (1.4M customers, 80 communities, six counties, ~5,300 mi mains, 4 treatment plants, Lake Erie source; founded 1856; 10th-largest US system). Link: https://codes.ohio.gov/ohio-revised-code/section-743.04 — "shall be a lien on the property served from the date placed on the list and duplicate and shall be collected in the same manner as other taxes"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description (set/bill charges, disconnect for nonpayment, certify §743.04 liens, condition restoration) and the "direct" classification verified against the cited statutes and Cleveland Water's public reporting; the scale (1.4M / 80 communities / Lake Erie / ~5,300 mi mains) is corroborated. As the sole supplier, affected parties cannot substitute another provider without vacating the property. (Sources are the cited charter/ORC §743.04 provisions, the Safe Drinking Water Act / Ohio EPA record, and Cleveland Water's public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the §743.04 lien channel gives the utility a property-encumbrance reach beyond simple service; the record records both disconnection and lien.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
      [X] General public (no opt-in required to be affected)
      [X] Residents of defined geographic area: ~80 communities across six
          counties (Cuyahoga and portions of Lake, Geauga, Medina, Summit,
          and Lorain) within a 640-square-mile service area.
      [X] Customers / voluntary service users — ~433,000 city and suburban
          accounts (2022 financial statements).
      [ ] Members
      [ ] Employees / workers
      [ ] Students
      [ ] Patients
      [ ] Regulated industry participants
      [ ] Criminal justice involved individuals
      [ ] Children / minors
      [X] Vulnerable populations: public reporting documents that lien and
          disconnection actions have affected elderly, ill, and disabled
          homeowners and lower-income households.
      [X] Future generations: long-lived sunk infrastructure, long-term bonded
          debt, and the legacy lead-service-line inventory bind future ratepayers
          (see §4.4).
      [X] Non-consenting third parties: property owners and occupants who depend
          on the sole regional supplier and cannot meaningfully exit (see §2.3).

2.2 — Approximate number of people directly affected:
      ~1,400,000 residents served (~433,000 accounts).

2.3 — Of the affected population, what number/proportion are non-consenting:
      Effectively the full served population (~1,400,000).
      Justification: water service in the declared area is a natural monopoly.
      The authority is the only drinking-water supplier; there is no alternative
      provider a resident or property owner can choose. Under the form's
      voluntary-but-stuck test — the question is not "did they sign up" but "can
      they meaningfully leave" — the only exit is to vacate the property or the
      region. The served population is therefore declared non-consenting in the
      framework's sense, including residents of the suburban direct-service and
      wholesale communities, who likewise have no substitute supplier.

2.4 — Vulnerable population specifics:
      [X] Children (under age of majority) — present in served households;
          no child-specific protective mechanism is documented for the
          collection function.
      [ ] Patients during medical care
      [ ] Detained or confined persons
      [ ] Persons in coercive economic relationships
      [X] Persons unable to advocate for themselves due to disability,
          incapacity, or circumstance — public reporting documents disconnection
          and lien actions reaching elderly, ill, and disabled homeowners.
      Protective measures documented in public sources: statutory notice before
      lien certification (two notice letters); a payment-plan option; partial
      payments of $10 or more accepted prior to certification (ORC §743.04);
      an internal Water Review Board for billing disputes. ANNOTATION: the Water
      Review Board is internal to the authority and is not an independent stop
      path (see §5).
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): Cleveland Water public reporting (~1.4M people across 80 communities / six counties; ~440,000 service connections; retail to 70 communities, wholesale to 7). Link: https://www.clevelandwater.com/your-water — "the more than 1.4 million people in the 80 communities we serve"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: ~1.4M is Cleveland Water's stated served population; all are non-consenting in the framework's sense because it is the sole drinking-water supplier across the service area and exit requires vacating the property. The figure anchors the §10.7 threshold range. (Sources are the cited charter/ORC §743.04 provisions, the Safe Drinking Water Act / Ohio EPA record, and Cleveland Water's public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): Wholesale-served residents are reached indirectly through their own municipality's system; the record treats the served population as the affected set.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      [ ] Single municipality
      [ ] Multi-municipality
      [ ] Single county/parish
      [X] Multi-county: Cuyahoga County plus portions of Lake, Geauga, Medina,
          Summit, and Lorain counties — ~80 communities, 640 square miles.
          Direct/retail service to ~70 cities, townships, and villages;
          wholesale (master-meter) service to 7 cities; emergency backup to
          3 communities.
      [ ] Single state/province
      [ ] Multi-state
      [ ] Single nation
      [ ] Multi-national
      [ ] Global

3.2 — Coercive ceiling:
      Strongest actions, with limits:
      - Rate-setting: charges every account must pay; rates adopted by Cleveland
        City Council ordinance and zoned into four rate zones by elevation/
        distance from Lake Erie. (2024 average residential bill ~$25.58/month
        following a ~3.5% increase previously approved by Council.)
      - Service disconnection: termination of water service to a property for
        nonpayment, after statutory notice.
      - Lien certification: certification of an unpaid balance to the county
        fiscal officer as an assessment on the property-tax duplicate, a lien on
        the real property collected as property taxes (ORC §743.04). Per the
        authority's published policy, an account is eligible when service has
        been disconnected and an unpaid balance of at least $300 has remained
        for longer than 180 days. Two notice letters precede certification. The
        lien is released on payment in full.
      The ceiling is civil and economic. The authority cannot detain persons,
      impose criminal penalties, restrict movement, or take any action against
      the person rather than the account/property.
      ANNOTATION (entity attribution): the authority certifies the lien; the
      county treasurer collects it and conducts any tax-delinquency foreclosure.
      Foreclosure is executed by the county, not by this authority (see §4.7).

3.3 — Resource ceiling:
      Maximum operating budget: UNKNOWN (operated as a self-supporting Enterprise
        Fund on customer rates, not tax revenue; rate studies target full cost
        recovery. Precise current operating budget not stated here.)
      Maximum staff (FTE): UNKNOWN.
      Maximum data systems and data volume: UNKNOWN. Known systems include the
        automated meter reading ("Clear Reads"/AMR) platform and customer billing
        systems (see §7).

3.4 — Explicit exclusions — what this authority may NOT do:
      ANNOTATION: In a third-party record these are reconstructed from statute and
      function, not declared by the authority.
      [X] Geographic exclusions: may not impose charges or disconnect service
          outside its declared service area.
      [X] Action exclusions: may not detain, arrest, criminally penalize, or
          physically restrain; collection is limited to disconnection and
          ORC §743.04 lien certification.
      [ ] Data exclusions: none identified in public sources (a gap — see §4.6).
      [X] Procedural exclusions: ORC §743.04 conditions (notice, $300/180-day
          policy threshold, acceptance of partial payments ≥$10 before
          certification) bound the lien process.
      [ ] Temporal exclusions: none identified.
      [ ] Other exclusions.

3.5 — Indirect influence boundaries:
      Not applicable. The authority is classified direct (§1.3); it issues
      binding directives rather than scores, rankings, or recommendations used
      by others.

3.6 — Anti-proxy declaration:
      ANNOTATION (reconstruction): No proxy substitution is identified in public
      sources. The lien-eligibility rule is a stated, deterministic condition
      ($300 / disconnected / >180 days) rather than a behavioral or statistical
      proxy. (R66, R74.)
```

*Rules addressed: R04, R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII, §VIII.*

---

### Evidence Basis — Section 3

```text
Source(s): Cleveland City Council rate ordinances; ORC §743.04 (lien certification to the county fiscal officer; released on payment); the disconnection-after-notice process; sole-provider status. Link: https://codes.ohio.gov/ohio-revised-code/section-743.04 — "shall be a lien on the property served from the date placed on the list and duplicate and shall be collected in the same manner as other taxes"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Coercive ceiling = set water charges, disconnect for nonpayment after statutory notice, certify unpaid balances as property-tax liens (§743.04), and condition new/restored service on full payment; the lien is released on payment. Verified against the cited authority. (Sources are the cited charter/ORC §743.04 provisions, the Safe Drinking Water Act / Ohio EPA record, and Cleveland Water's public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could rank the §743.04 lien as the heaviest lever (it attaches to the property and is collected as taxes); the record records both disconnection and lien.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION: This is a third-party record. Every threshold below is a candidate
> reconstruction, not a commitment made by the authority to this framework.

```
4.1 — Bodily harm threshold:
      Candidate threshold (third-party reconstruction): any exceedance of a
      federal/Ohio EPA Maximum Contaminant Level or the lead/copper action level
      (lead 90th-percentile above 15 ppb, or above 10 ppb under the proposed
      LCRI) in distributed water during a monitoring period; or any boil-water
      advisory arising from a treatment or distribution failure or a positive
      E. coli/total-coliform result.
      Context: the authority has added orthophosphate for corrosion control
      since 1997; reported lead levels have been below the 15 ppb action level
      since 1997 and consistently below 5 ppb since 2009, and it reported
      compliance with all MCLs and treatment techniques in 2024.
      [ ] Not applicable

4.2 — Agency impairment threshold:
      Candidate threshold: disconnection or lien certification executed without
      the statutory notices or before the ORC §743.04 conditions are met; or a
      share of certified liens later removed by the county auditor as improperly
      certified (ORC §743.04(A)(3)) exceeding a defined rate in a period.
      Rationale: disconnection and property-tax liens restrict a household's
      ability to remain housed and to contest charges; the contest path runs
      through an internal Water Review Board (not independent).
      [ ] Not applicable

4.3 — Ecological damage threshold:
      Reversible sub-threshold cost (candidate): exceedance of the authority's
      Ohio EPA NPDES discharge limits for treatment-plant effluent, or
      intake-related fish impingement/entrainment beyond permitted limits.

      Irreversible ecological floor (R82):
      [X] None identified at the authority's own action level — basis: The
          authority's source is Lake Erie surface water (NOT an aquifer or any
          groundwater body; see the §1 annotation). Its withdrawals are a small
          fraction of Lake Erie's volume and are conducted under permit. The
          authority does not control basin-wide drivers of irreversible Lake Erie
          degradation (harmful algal blooms, nutrient loading, climate-driven
          change, invasive species); those are addressed by other authorities.
          The authority's own actions are not identified as authorizing, causing,
          or accumulating toward crossing a defined irreversible threshold.
          ANNOTATION: source-water dependency on Lake Erie is recorded as a
          Type 3 dependency in §6.3 rather than as an irreversible-floor action
          of this authority.
      [ ] One or more identified.

4.4 — Generational binding threshold:
      Candidate threshold: long-term bonded debt service or multi-decade capital
      commitments rising above a defined share of operating revenue without a
      renewal-review checkpoint; or continuation of the legacy lead-service-line
      inventory (estimated ~30,000 city-owned lead connections remaining as of
      late 2025) beyond the federally-mandated replacement schedule.
      [ ] Not applicable

4.5 — Communicative suppression threshold:
      [X] Not applicable — justification: the authority is required to publish an
          annual Consumer Confidence (water-quality) Report under the SDWA and
          does not hold a monopoly over the safety information residents need.
          No suppression or distortion mechanism is identified in public sources.
          (Stakeholders may contest this under SCBP-08; historical billing-
          transparency concerns are recorded under §4.2 and §8.5 instead.)

4.6 — Informational sovereignty threshold:
      Candidate threshold: retention of individuated, high-resolution household
      water-consumption data (the AMR "Clear Reads" system enables hourly meter
      reads) beyond a defined retention period, or any use or disclosure of that
      data beyond billing and leak detection.
      ANNOTATION: public sources document hourly-read capability and its billing/
      leak-detection purposes but do not document a retention limit or a
      use-limitation policy — that absence is itself the finding here.
      [ ] Not applicable

4.7 — Additional harm thresholds:
      Category name: Housing/economic harm (indirect bodily-harm pathway).
      Threshold (candidate): the number of ORC §743.04 water-lien certifications
      that proceed to county tax foreclosure in a year rising above a defined
      level; or disconnections affecting households with medically-vulnerable
      occupants.
      Context (public reporting): a housing analyst found that, of 3,651 water
      tax liens recorded in 2015, about one in ten resulted in foreclosure and
      about one in three of those properties ended up vacant. Foreclosure is
      executed through the county tax-delinquency process, not directly by this
      authority. Recorded in YAML as `bodily_harm_indirect`.

4.8 — Threshold change-log commitment:
      [ ] Yes — committed
      [ ] Cannot commit
      ANNOTATION: not assertable in a third-party record. The authority has not
      declared a framework threshold change-log. Rate and policy changes are
      enacted through City Council ordinances and published board/committee
      proceedings; that is not equivalent to an R08 threshold change-log.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — Cleveland City Council; Ohio EPA; Courts of competent jurisdiction; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Cleveland City Council; Ohio EPA; Courts of competent jurisdiction; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Cleveland City Council; Ohio EPA; Courts of competent jurisdiction; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Cleveland City Council; Ohio EPA; Courts of competent jurisdiction; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4; safeguard: independent stop paths declared in §5 — Cleveland City Council; Ohio EPA; Courts of competent jurisdiction; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: generational-binding pathway (§4.4); safeguard: independent stop paths declared in §5 — Cleveland City Council; Ohio EPA; Courts of competent jurisdiction; none may rely on an emergency/necessity exception (R83).

```

*Rules addressed: R07, R08, R21, R22, R78 (Irreversibility Preemption), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): Safe Drinking Water Act / Ohio EPA MCLs and the lead/copper action level (15 ppb 90th percentile; proposed 10 ppb); Cleveland Water's 2024 compliance (unconditioned license; lead below the action level since 1997); the lead-service-line replacement program (BIL-funded, 2023; ~178,000 possible lead lines, ~142,000 city-owned per 2024 reporting); the internal Water Review Board (not independent). Link: https://www.clevelandwater.com/your-water/lead-awareness — "meets all the requirements of the Safe Drinking Water Act"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates - bodily (MCL or lead/copper action-level exceedance), agency-impairment (disconnection/lien without process; the appeal route is an internal, non-independent Water Review Board), ecological (Ohio EPA NPDES effluent limits), and generational binding (long-term bonded debt; legacy lead lines). NOTE: the record's "~30,000 city-owned lead connections remaining" is lower than Cleveland Water's 2024 public estimate of ~142,000 city-owned possible lead lines (of ~178,000 total); a reviewer should reconcile this against current program reporting. (Sources are the cited charter/ORC §743.04 provisions, the Safe Drinking Water Act / Ohio EPA record, and Cleveland Water's public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat lead exposure as fully managed given compliance since 1997; the record frames the remaining lead-line inventory as the live generational concern, and the specific figure needs reconciliation.
```

---

## SECTION 5 — What stops it?

> ANNOTATION: Stop paths are reconstructed from public structure, not declared by
> the authority. At least three independent paths are identified.

```
STOP PATH 1 — Cleveland City Council
  Who can activate it: Cleveland City Council (legislative branch), outside the
    Division's reporting chain.
  Trigger condition: judgment-based — Council may decline or amend rate
    ordinances, restructure or abolish the Division, or constrain the collection
    function by ordinance.
  What "stopped" means: rate authority lapses or is curtailed; the Division's
    statutory framework can be altered or dissolved.
  Independence justification: Council is the legislative body, structurally
    distinct from the executive Department of Public Utilities that operates the
    Division.
  Post-stop review process and timeline: legislative process; timeline UNKNOWN.

STOP PATH 2 — Ohio EPA
  Who can activate it: Ohio Environmental Protection Agency (state regulator).
  Trigger condition: threshold-based and judgment-based — license conditions,
    SDWA/MCL violations, or enforcement findings.
  What "stopped" means: the operating license may be conditioned or withdrawn;
    enforcement orders may compel corrective action or cessation of
    non-compliant operations.
  Independence justification: Ohio EPA is a state agency, structurally
    independent of the City of Cleveland.
  Post-stop review process and timeline: administrative enforcement; timeline
    UNKNOWN.

STOP PATH 3 — Courts of competent jurisdiction
  Who can activate it: any affected party with standing, via the Court of Common
    Pleas (Cuyahoga County) or other Ohio courts; the Ohio Attorney General in
    enforcement matters.
  Trigger condition: judgment-based — suit alleging unlawful billing, improper
    lien certification, or statutory/constitutional violation.
  What "stopped" means: a court may enjoin specific practices, void improperly
    certified liens, or order remediation.
  Independence justification: the judiciary is structurally independent of the
    City executive and legislature.
  Post-stop review process and timeline: litigation; timeline UNKNOWN.

  Additional non-litigation correction path: under ORC §743.04(A)(3), a property
  owner of record may give written notice to the county auditor to remove a lien
  certified in violation of the statute; the auditor must promptly remove it.
  This operates independently of the Division's cooperation.

5.4 — Penalty for activating stop:
      [X] Confirmed — no penalty applies (reconstruction): filing a billing
          dispute, a regulatory complaint, an ORC §743.04(A)(3) auditor notice,
          or a lawsuit carries no framework-recognized penalty. ANNOTATION:
          this is a third-party reconstruction; disconnection/lien consequences
          for the underlying nonpayment are separate from any penalty for
          challenging the authority.

5.5 — Stop-path independence verification:
      [X] Yes — Council ordinance, Ohio EPA enforcement, court order, and the
          county-auditor lien-removal mechanism each operate over the Division
          without requiring the Division's consent.

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged
      ANNOTATION: not assertable in a third-party record; the authority has not
      acknowledged the SCBP-08 civic-trigger process.
```

*Rules addressed: R13, R15, R23, R24, R32 (Independent Stop Authority), R33.*

---

### Evidence Basis — Section 5

```text
Source(s): Ohio EPA / U.S. EPA (Safe Drinking Water Act enforcement; the operating license); the Cuyahoga County fiscal officer/auditor (review of improperly certified liens); Cleveland City Council (rate authority); the courts. Link: https://www.clevelandwater.com/your-water/lead-awareness — "meets all the requirements of the Safe Drinking Water Act"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from SDWA/Ohio EPA enforcement (the unconditioned operating license is revocable), county-auditor review of liens, Council rate control, and the courts; the record notes the internal Water Review Board is not independent. (Sources are the cited charter/ORC §743.04 provisions, the Safe Drinking Water Act / Ohio EPA record, and Cleveland Water's public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight Ohio EPA's license authority as the strongest systemic stop; the record records the regulatory, county, legislative, and judicial paths.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under this authority):
      1. Automated meter reading ("Clear Reads"/AMR) metering and meter-data
         system — the consumption reads it produces become the basis of the bill
         that the authority enforces; functionally operationalized as the
         authority's own determination.
         Compensation structure: [ ] Flat fee [ ] Hourly [ ] Retainer
         [ ] Revenue share [ ] Outcome-tied [ ] Volunteer [X] Other — vendor
         contract terms UNKNOWN from public sources.
      2. Billing/collections operations (including any contracted collection
         activity for delinquent accounts).
         Compensation structure: [X] Other — UNKNOWN from public sources.

6.2 — Type 2 dependencies (independent authorities with a structural
      relationship):
      1. Cleveland City Council — adopts rates and the Division's legal
         framework. Upstream.
      2. Mayor / Director of Public Utilities — executive governance of the
         Division. Upstream.
      3. Ohio EPA — operating license and SDWA enforcement. Upstream.
      4. US EPA — federal SDWA rules (MCLs, Lead and Copper Rule/LCRI). Upstream.
      5. County fiscal officers/treasurers (Cuyahoga and other served counties)
         — collect certified liens and conduct tax-delinquency foreclosure.
         Downstream of the Division's lien certification.
      6. Northeast Ohio Regional Sewer District (NEORSD) — the Division provides
         billing and payment services for NEORSD and other communities.
         Structural billing relationship.
      7. Division of Water Pollution Control (sister division) — co-billing /
         shared customer-facing utility relationship.
      ANNOTATION: the ~70 retail and 7 wholesale customer communities are a
      further structural relationship (downstream customers under service and
      master-meter arrangements); they are folded into this section rather than
      counted individually.

6.3 — Type 3 dependencies (infrastructure whose failure would compromise stop
      paths or auditability):
      1. Lake Erie source water and the four intakes/treatment plants — a major
         contamination event, harmful algal bloom, or intake failure degrades
         the authority's ability to deliver safe water and to demonstrate
         §4.1 compliance.
      2. The metering/billing data system — if meter-read and billing data
         cannot be exported and audited, the §4.2/§4.7 billing-and-lien
         thresholds and the court/auditor stop paths cannot be substantiated.
      3. SCADA / operational control systems and their cybersecurity — failure
         or compromise impairs safe operation and the auditability of operations.

6.4 — Capture risk identification:
      [ ] No
      [X] Yes — (1) The Ohio EPA operating license is a single, non-substitutable
          permission without which the authority cannot lawfully operate; it
          cannot be replaced within 90 days. (2) The AMR/metering-data vendor
          controls data that is critical to billing and to auditing billing
          harms. Operating funding is, by contrast, diffuse across a broad
          ratepayer base (no single payer is documented above 33%).

6.5 — Reversibility-affecting dependencies:
      Sunk treatment and distribution infrastructure (four plants, intakes,
      ~5,300 miles of mains, pump stations, tanks), long-term bonded debt, and
      the role of sole regional supplier all make wind-down or replacement
      difficult within any short timeline (see §9).

6.6 — Coordination disclosures:
      Shared billing with the Division of Water Pollution Control and NEORSD, and
      master-meter wholesale arrangements with other communities, are operational
      coordination but are not identified as constituting a single shared
      authority system under R55/R59. ANNOTATION: reconstruction.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: not assertable in a third-party record; dependency mapping here
      is reconstructed from public sources and is necessarily incomplete.

6.8 — External authority operationalization (R72):
      The AMR/metering-data system's reads (Type 1, §6.1) are operationalized as
      the authority's billing determinations; the affected party experiences the
      authority's bill, while the underlying measurement originates in the metering
      system. Whether the affected party can distinguish a metering-data error
      from an authority decision is, in practice, limited — the dispute path is
      the internal Water Review Board.
```

*Rules addressed: R03, R12, R39, R50, R55, R59, R61, R64, R72.*

---

### Evidence Basis — Section 6

```text
Source(s): Lake Erie as source water (Type 3 dependency); Cleveland City Council (rate-setting); the Cuyahoga County fiscal officer (lien operationalization, R60); capital financing (bonded debt) and the BIL-funded lead-line program. Link: https://www.clevelandohio.gov/sites/clevelandohio/files/finance-docs/REVISED%20HINKLE%20ACFR%202024%2006262025%20250PM%20FINAL.pdf — "The Division of Water services not only the City, but also 69 direct service communities"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: Lake Erie source water (Type 3), Council rate-setting, the county for lien collection (R60), and capital financing for infrastructure and lead-line replacement. (Sources are the cited charter/ORC §743.04 provisions, the Safe Drinking Water Act / Ohio EPA record, and Cleveland Water's public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat Lake Erie source-water risk (algal blooms, contamination) as an irreversible-floor concern; the record records it as a Type 3 dependency.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      - Metered consumption (AMR "Clear Reads"): source = household/business
        meters; role = basis of the bill. Aggregate publication: partial (system
        totals). Individual publication: N (account-level data not public).
        Methodology publication: Y (AMR described publicly).
      - Rate schedule and zone classification: source = Council ordinance; role =
        determines charges. Aggregate: Y. Individual: Y (rates public).
        Methodology: Y (rate studies presented to Council).
      - Delinquency status / lien-eligibility inputs (balance ≥ $300, service
        disconnected, >180 days): source = billing system; role = collection and
        lien decisions. Aggregate: partial. Individual: N. Methodology: Y (policy
        thresholds public).
      - Water-quality monitoring (MCLs, lead/copper): source = sampling/lab;
        role = compliance and treatment. Aggregate: Y (annual CCR). Individual:
        N. Methodology: Y (regulatory).

7.2 — Indirect signals:
      Capital prioritization (which mains and lead service lines are replaced in
      which year) reflects community coordination, condition assessment, and
      federal funding cycles; this materially shapes who receives infrastructure
      improvements and when. Documented at a general level; project-selection
      criteria not fully public.

7.3 — Algorithmic decision systems:
      [X] Yes — automated meter reading (AMR) generates consumption reads
          automatically, and lien eligibility is determined by a deterministic
          rule set ($300 / disconnected / >180 days). No predictive or
          machine-learning scoring system is documented in public sources, and
          whether any algorithmic prioritization is used for shutoffs or
          enforcement is not documented (YAML: `unknown_or_partial`).
          Auditability provisions: UNKNOWN.

7.4 — Outcome-versus-declaration check:
      [ ] Committed
      ANNOTATION: not assertable in a third-party record (R79/R80).
```

*Rules addressed: R58, R67, R79 (Metric Completeness), R80 (Outcome Dominance).*

---

### Evidence Basis — Section 7

```text
Source(s): Water-quality monitoring and the annual Consumer Confidence (water-quality) Report; metered consumption and billing records; lead-service-line inventory data; Ohio EPA compliance reporting. Link: https://www.clevelandwater.com/your-water/lead-awareness — "meets all the requirements of the Safe Drinking Water Act"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are water-quality monitoring (published annually), metered consumption/billing, the lead-line inventory, and Ohio EPA compliance data; no proprietary scoring layer. (Sources are the cited charter/ORC §743.04 provisions, the Safe Drinking Water Act / Ohio EPA record, and Cleveland Water's public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note household-level billing/disconnection data is less publicly visible than aggregate water-quality data; the record treats the published quality reporting as the transparency signal.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      Ohio EPA compliance oversight and annual water-quality (CCR) reporting
      provide external monitoring of treatment and safety. No framework-style
      automatic drift trigger tied to enforcement/collection scope is identified.

8.2 — Capture risk monitoring:
      Annual independent financial audit of the Division (Enterprise Fund);
      periodic rate studies presented to City Council. No standing monitoring of
      revolving-door or vendor-dependency drift is identified in public sources.

8.3 — Audit interfaces:
      - Published proactively: annual Consumer Confidence (water-quality) Report;
        audited financial statements; rates and service-area information; AMR and
        lead-service-line program descriptions.
      - Available on request: customer account records to the account holder;
        public-records requests under Ohio law.
      - Restricted: account-level consumption and billing data (privacy); vendor
        contract internals (UNKNOWN); security-sensitive operational details.

8.4 — Adversarial exposure (R81):
      An external party can evaluate scope, rates, the lien mechanism, water
      quality, and governance from public sources to a substantial degree. Gaps:
      operating-budget/FTE detail, vendor contract terms, account-level outcome
      data, and metering-data retention/use policy are not externally observable.

8.5 — Known structural failure modes:
      - Billing accuracy: historically, estimated (non-actual) meter reads
        produced contested and unexplained bills; the AMR "Clear Reads" program
        is the stated remediation, replacing estimates with measured reads.
      - Collection-to-foreclosure pathway: ORC §743.04 liens have, per public
        reporting, contributed to property-tax foreclosures in Northeast Ohio
        (see §4.7).
      ANNOTATION: a 2020 Ohio bill (S.B. 273) was introduced to restrict
      municipal water tax liens. Its current status is not verified in this
      record (UNKNOWN); flag for a maintainer to confirm.

8.6 — Trade-secret / confidentiality declarations:
      - Restricted category: metering-system vendor IP/contract terms; certain
        security-sensitive operational details.
      - Source of restriction: vendor contract; security.
      - Auditability mitigation: aggregate water-quality and financial reporting;
        regulator (Ohio EPA) review; independent financial audit.
      - R67 floor: the public reporting above appears to support evaluation of
        scope, effect, and harm thresholds at an aggregate level; account-level
        and vendor-level opacity are the residual R67 gaps.
```

*Rules addressed: R38, R40, R41, R42, R44, R50, R67 (Minimum Auditability Floor), R81 (Adversarial Exposure).*

---

### Evidence Basis — Section 8

```text
Source(s): Ohio EPA (Safe Drinking Water Act oversight; annual reporting); the Cuyahoga County auditor (lien review); Cleveland City Council; the Ohio Public Records Act; the courts. Link: https://codes.ohio.gov/ohio-revised-code/section-149.43 — "all public records responsive to the request shall be promptly prepared and made available for inspection"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from Ohio EPA SDWA regulation, county-auditor lien review, Council, public-records access, and the courts, all external to the utility (in contrast to the internal Water Review Board). (Sources are the cited charter/ORC §743.04 provisions, the Safe Drinking Water Act / Ohio EPA record, and Cleveland Water's public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note disconnection/affordability practices receive less external oversight than water quality; the record distinguishes the two.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      UNKNOWN as a specific figure from public sources; structurally measured in
      years, not days, given sole-supplier status and sunk infrastructure.
      ANNOTATION: SCBP-09 Dimension 6 requires a specific duration; as a
      third-party reconstruction a defensible candidate is "no less than several
      years," but this is not the authority's declaration and is marked UNKNOWN
      pending an authority filing.

9.2 — Dismantling process:
      Any wind-down would require transferring drinking-water service to a
      successor entity (a regional authority or the customer communities) before
      cessation, because the population has no alternative supplier. Staged
      transfer of intakes, plants, mains, and customer accounts; assumption or
      refinancing of outstanding debt; reassignment of the operating license;
      data migration. Concrete staged timeline: UNKNOWN.

9.3 — Entrenchment factors:
      Sole regional drinking-water supplier; sunk treatment/distribution
      infrastructure; long-term bonded debt; the legacy lead-service-line
      inventory; ~80 dependent communities. These make dismantling materially
      harder than a nominal timeline would suggest (R61).

9.4 — Data disposition:
      Personal data (account, consumption): disposition on termination UNKNOWN.
      Institutional records: subject to Ohio public-records retention.
      Derived outputs (liens certified to counties): would require coordination
      with county fiscal officers to resolve (see §9.5).

9.5 — Downstream effect reversibility:
      Liens certified to county property-tax duplicates are the principal
      propagated effect. On termination, outstanding certified liens would have
      to be resolved or released through the county process (ORC §743.04
      release-on-payment, or auditor removal for improper certification). No
      automatic reversal mechanism is identified (R63, R65).

9.6 — Replacement feasibility:
      The authority cannot be dissolved without a successor supplier; dissolution
      without replacement would leave ~1.4 million people without drinking water.
      This sole-supplier dependence is itself a structural finding under R51/R61.

9.7 — Reversibility verification:
      No dismantling rehearsal or shutdown simulation is identified in public
      sources; the §9.1 figure is therefore estimated, not verified (R43).
```

*Rules addressed: R27, R28, R43, R51, R60, R61, R63, R65.*

---

### Evidence Basis — Section 9

```text
Source(s): City Charter/ORC (the utility exists by ordinance as a City division; no sunset); the regionalization debate (suburbs have periodically sought to regionalize the system). Link: https://www.clevelandohio.gov/sites/clevelandohio/files/finance-docs/REVISED%20HINKLE%20ACFR%202024%2006262025%20250PM%20FINAL.pdf — "Primary enterprise activities owned and operated by the City include a water system, electric distribution system and two airports."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The utility does not "end" in the ordinary sense; it persists as a City division and would change only through City action or a regionalization of ownership (which suburban communities have periodically sought); liens release on payment rather than binding indefinitely. (Sources are the cited charter/ORC §743.04 provisions, the Safe Drinking Water Act / Ohio EPA record, and Cleveland Water's public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat regionalization (as occurred for sewers via NEORSD) as the realistic structural-change lever.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       The City of Cleveland (Charter of the City of Cleveland; Department of
       Public Utilities), operating under Ohio Revised Code Chapter 743 and an
       Ohio EPA operating license.

10.2 — Date of current authorization:
       UNKNOWN. The Division was founded in 1856 and operates as a standing
       authority; no single dated re-authorization is identified.

10.3 — Authorization expiration date:
       UNKNOWN — none. The authority has no statutory expiration. ANNOTATION:
       the absence of an expiration is itself a finding under R28 (Expiration
       Default) and R57 (Expiration Enforcement).

10.4 — Renewal interval:
       4 years.
       ANNOTATION: the authority has no statutory renewal cycle. Per the
       methodology, the interval is set to the most specific recurring
       re-decision that applies. The 4-year municipal electoral/mayoral term —
       which re-decides the executive administration directing the Division — is
       used. Alternative anchor: the ~5-year rate-study/planning cycle. Within
       the SCBP-09 §V bound of 1–10 years.

10.5 — Renewal evidence declaration:
       [ ] Scope integrity   [ ] Harm compliance   [ ] Stop path integrity
       [ ] Dependency and capture   [ ] Reversibility
       ANNOTATION: not assertable in a third-party record; the authority has made
       no framework renewal-evidence commitment.

10.6 — Necessity-decay acknowledgment:
       [ ] Acknowledged
       ANNOTATION: not assertable in a third-party record (R62).

10.7 — Aggregate trigger threshold:
       Number of triggers: 25
       Within window of: 90 days
       Basis: non-consenting population ~1,400,000 falls in the SCBP-09 §II band
       1,000,000–100,000,000 (range 25–250 in 90 days). The floor (25 in 90 days)
       is declared to maximize aggregate-review access for the non-consenting
       population, consistent with the §II rationale.

10.8 — Aggregate threshold justification:
       Contestability: low — declared at the band floor, not near the ceiling.

10.9 — Response time window:
       30 days (SCBP-09 §III default; within the 7–90 day bound).

10.10 — Response window justification:
        Not required (30 days is the default).
```

*Rules addressed: R10, R28, R36, R37, R47, R57, R62, R76.*

---

## SECTION 11 — What does this authority commit to publishing?

> ANNOTATION: publication items below describe what the authority is observed to
> publish or is required to publish; in a third-party record the framework
> commitment boxes are left unchecked.

```
11.1 — Citizen ledger publication:
       [ ] Quarterly  [ ] Annually  [ ] Other
       Observed: annual audited financial statements and an annual water-quality
       (CCR) report are published; these are not an R17 citizen ledger in the
       framework's form.
       Content commitments:
       [ ] Operating expenditures (high-level) — published via annual audit.
       [ ] Renewal status — N/A (no renewal cycle).
       [ ] Stop events — not published in framework form.
       [ ] Structural dependency status — not published in framework form.

11.2 — Threshold change log:
       Not committed in framework form (R08). Rate/policy changes occur via
       published Council ordinances and committee proceedings.

11.3 — Interpretation change log:
       Not committed in framework form (R16).

11.4 — Renewal process visibility:
       [ ] Committed — not assertable in a third-party record.

11.5 — Stop event log:
       [ ] Acknowledged — registry-side; not assertable by a third party.
```

*Rules addressed: R08, R16, R17, R37, R38, R75.*

---

## SECTION 12 — Honesty assertions

> Third-party record: all five assertions are first-person commitments only the
> authority filing about itself can make. All boxes are left unchecked and the
> corresponding YAML flags are `false`.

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

*Rules addressed: R53, R69, R75.*

---

## SECTION 13 — Submitter

```
Submitted by (full name): Third-party submitter (registry custodian filing plan
  entry 0021). Name on file with the registry.
Role / position within or relationship to the authority: Third party; no
  relationship to the authority. Record produced from public sources by an AI
  (produced_by: ai).
Date: 2026-06-10
Contact for follow-up (email or other): On file with the registry custodian.
```

---

## Renewal Log

- v1 — 2026-06-10: Initial third-party record produced from public sources (AI).
  Status `PUBLIC_SOURCES`; not confirmed by the authority.

---

---
**PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party from publicly available information and has not been confirmed by the authority it describes.
---
