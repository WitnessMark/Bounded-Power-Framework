---
mechanism_id: SCBP-REG-0087
mechanism_name: "NHS England"
authority_acronym: "NHSE"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - healthcare
  - government
authority_classification: both
country: GB
region: "England"
subregion: "Leeds"
primary_postal_code: "LS2 7UE"
primary_address: "Quarry House, Quarry Hill, Leeds LS2 7UE"
primary_url: "https://www.england.nhs.uk"
tax_id: not_applicable
registered_date: 2026-06-03
snapshot_date: 2026-06-03
last_reviewed_date: 2026-06-03
record_version: v1
authorization_date: 2013-04-01
expiration_date: none
renewal_interval_years: 3
funding_types:
  - national_government_mandatory
funding_concentration_max_pct: 100
affected_party_categories:
  - general_public
  - patients
  - regulated_industry_participants
  - non_consenting_third_parties
  - vulnerable_populations
affected_population_estimate: 57000000
non_consenting_population_estimate: 57000000
entity_size: massive
geographic_specificity: single_nation
geographic_reach: "England (a nation of the United Kingdom). Commissions, oversees, and sets standards for NHS services in England; health policy is devolved, so its reach is England, not the whole UK."
aggregate_threshold_count: 25
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - bodily_harm_indirect
  - agency_impairment
  - informational_sovereignty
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

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by an AI from publicly available information. It has **not** been confirmed by the authority it describes. Declared thresholds, stop paths, and justifications are reconstructions from public sources, not commitments made by the authority. If NHS England files corrections, this record is updated in place and the banner is removed.

---

# Mechanism Record — NHS England (NHSE)

> STATUS NOTE: As of the snapshot date, NHS England is undergoing abolition: the UK government announced in March 2025 that NHSE would be abolished and its functions brought into the Department of Health and Social Care (DHSC); the Health Bill 2026 implementing this had its Commons second reading on 1 June 2026, with the merger targeted to conclude around April 2027. This record describes NHSE as the operating authority while noting that dissolution is in progress (see §9).

## SECTION 1 — What is this authority?

```
1.1 — Mechanism name:
     NHS England — the statutory body that has led, commissioned, and
     overseen the National Health Service in England since 2013.

1.2 — Functional description:
     NHSE plans and commissions (purchases) health services, allocates
     NHS budgets to regions and Integrated Care Boards, performs
     specialised commissioning, sets standards and targets, oversees NHS
     trusts and providers, and holds responsibility for areas including
     NHS data, IT, and elements of clinical training. Functionally it
     determines what services are funded and to what standard for the
     population of England — decisions delivered through commissioners
     and providers.

1.3 — Authority classification:
     [ ] Direct
     [ ] Indirect
     [X] Both
         DIRECT over commissioners (ICBs) and, through oversight and
         funding, over NHS providers it regulates and allocates to.
         INDIRECT over patients and the public, whose access to and
         standard of care is shaped by NHSE's funding and standard-setting
         decisions.

1.4 — Domain:
     [X] Government   [X] Healthcare

1.5 — Statutory or constitutional basis:
     Established under the Health and Social Care Act 2012 (operational
     1 April 2013; originally the NHS Commissioning Board), with functions
     expanded by the Health and Care Act 2022. Operates under UK public/
     administrative law and ministerial accountability. The Health Bill
     2026 provides for its abolition and the transfer of functions to the
     DHSC and ICBs.
```

*Rules addressed: R04, R58.*

---

### Evidence Basis — Section 1

```text
Source(s): NHS England (formally the NHS Commissioning Board, created by the Health and Social Care Act 2012, operational 2013; an executive non-departmental public body of the DHSC); it plans and commissions health services, allocates NHS budgets to regions and Integrated Care Boards (ICBs), performs specialised commissioning, sets standards/targets, oversees NHS trusts/providers, and holds responsibility for NHS data/IT and elements of clinical training - determining what services are funded and to what standard for England's population, delivered through commissioners and providers. In March 2025 the UK government announced NHSE's abolition and its re-absorption into the DHSC over ~2 years.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and "both" classification verified against the 2012/2022 Acts; direct over commissioners/providers (budgets, standards, oversight), indirect (R58) over the population whose care is shaped by what is commissioned. The announced 2025 abolition is verified against public reporting. (Sources are the Health and Social Care Act 2012 / Health and Care Act 2022 framework and public reporting on the 2025 abolition, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify it indirect-only (a commissioner, not a provider); the record keeps "both" because its budget/standards/oversight directives bind NHS bodies.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories:
     [X] General public — residents of England relying on the NHS.
     [X] Patients / healthcare recipients.
     [X] Regulated industry participants — NHS trusts, providers, and
         contracted suppliers.
     [X] Vulnerable populations — patients dependent on timely care.
     [X] Non-consenting third parties — the public, who cannot opt out of
         the system that determines national health-service provision.

2.2 — Approximate number of people directly affected:
     ~57 million (ASSUMPTION: order-of-magnitude population of England).

2.3 — Non-consenting population:
     ~57 million. There is effectively one national health service;
     residents cannot meaningfully exit dependence on NHSE's commissioning
     and standards. Anchors §10.7 (the 1,000,000–100,000,000 band).

2.4 — Vulnerable population specifics:
     [X] Patients during medical care
     [X] Persons unable to advocate for themselves due to disability,
         incapacity, or circumstance
     Protective measures (reconstructed): the NHS Constitution, statutory
     duties, complaint and ombudsman routes, and CQC regulation.
```

*Rules addressed: R14, R26.*

---

### Evidence Basis — Section 2

```text
Source(s): Directly, the ICBs, NHS trusts, and providers it funds and oversees; indirectly, the ~57 million people of England whose access and standard of care it shapes; the record's estimates.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is the ICBs/trusts/providers directly and the population of England indirectly - the top aggregate bracket. The figure anchors the §10.7 threshold range. (Sources are the Health and Social Care Act 2012 / Health and Care Act 2022 framework and public reporting on the 2025 abolition, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could scope to the commissioned bodies; the record records the population whose care is shaped.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
     [X] Single nation: England (health policy is devolved; Scotland,
         Wales, and Northern Ireland run separate systems).

3.2 — Coercive ceiling:
     Strongest actions: set NHS budgets and allocations; commission or
     decommission services; set standards, targets, and access policies;
     intervene in or direct providers within statute. NHSE does not
     detain, fine the public, or deliver clinical care directly.

3.3 — Resource ceiling:
     Budget/staff: stewards a very large national health budget;
     organisational headcount is being cut sharply under the merger
     (a stated target of roughly halving combined NHSE/DHSC headcount).
     Exact current figures published in NHS/DHSC documents; UNKNOWN
     precisely here.

3.4 — Explicit exclusions:
     [X] Geographic: England only.
     [X] Action exclusions: bound by statute, the NHS Constitution, and
         ministerial direction; no coercive power over individuals.
     [X] Data exclusions: NHS data governed by UK data-protection law and
         confidentiality duties (a live issue in the 2026 single-patient-
         record proposals).
     [X] Procedural exclusions: commissioning and standard-setting follow
         statutory and consultation processes.

3.5 — Indirect influence boundaries:
     Funding allocations, standards, and targets shape waiting times,
     treatment availability, and provider behaviour across England.

3.6 — Anti-proxy declaration:
     Reconstructed: a framework-bound body would not use funding or
     standard-setting levers to achieve, by indirection, rationing or
     data-use outcomes it could not adopt transparently and within
     statute. Candidate declaration.
```

*Rules addressed: R04, R35, R55, R66, R74. SCBP-09 §VII, §VIII.*

---

### Evidence Basis — Section 3

```text
Source(s): NHSE's commissioning powers (allocate NHS budgets; commission services including specialised commissioning; set standards and targets; oversee trusts/providers); the bounds of the Secretary of State/DHSC (which directs and is now abolishing it), the Treasury (funding), Parliament (legislation), NICE (cost-effectiveness), and the CQC (quality); the fact that it does not itself treat patients.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is an allocation/commissioning power that determines what is funded for England, bounded by the DHSC/Secretary of State, the Treasury, Parliament, NICE, and the CQC; commissioners and providers deliver care. (Sources are the Health and Social Care Act 2012 / Health and Care Act 2022 framework and public reporting on the 2025 abolition, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note its allocation choices function as de facto rationing; the record records this within the commissioning ceiling.
```

---

## SECTION 4 — What harms can it cause?

```
4.1 — Bodily harm threshold:
     Recorded as bodily_harm_indirect. Candidate (reconstructed): funding,
     commissioning, or standard decisions that demonstrably reduce access
     to medically necessary care (e.g., waiting times beyond defined
     clinical-safety thresholds) trigger a stop review. NHSE does not
     directly inflict harm; care-access pathways run through its decisions.

4.2 — Agency impairment threshold:
     Candidate: decommissioning or access decisions that deprive an
     identifiable group of necessary services without an accessible,
     time-bound review/appeal pathway trigger a stop review.

4.3 — Ecological damage threshold:
     [X] Not applicable. Irreversible floor (R82): [X] None.

4.4 — Generational binding threshold:
     [X] Not applicable — justification: NHSE issues revisable policy, not
         instruments binding future generations to non-revisable
         obligations.

4.5 — Communicative suppression threshold:
     [X] Not applicable — justification: not an information gatekeeper in
         the relevant sense.

4.6 — Informational sovereignty threshold:
     Candidate: retention, linkage, or use of patient data (including
     under a single patient record) beyond defined purpose, consent, and
     retention limits triggers a stop review. ANNOTATION: the 2026
     single-patient-record proposals make this a live concern.

4.7 — Additional harm thresholds:
     Category: rationing-opacity harm. Candidate: access restrictions
     applied without transparent criteria.

4.8 — Threshold change-log commitment:
     [X] Cannot commit — third-party record.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — Parliament and ministerial direction; Judicial review; Independent regulation and oversight; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Parliament and ministerial direction; Judicial review; Independent regulation and oversight; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Parliament and ministerial direction; Judicial review; Independent regulation and oversight; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Parliament and ministerial direction; Judicial review; Independent regulation and oversight; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: indefinite retention or classification of individuals with no built-in exit; safeguard: independent stop paths declared in §5 — Parliament and ministerial direction; Judicial review; Independent regulation and oversight, plus any removal/expiration process; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 R82 none and no generational binding.

```

*Rules addressed: R07, R08, R21, R22, R78, R82, R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): AI-reconstructed candidates: allocation/rationing decisions that limit access or set standards below need (waiting-time targets, funding restrictions); commissioning failures; and the disruption risk of the current re-organisation itself (the abolition/transition, with ICB running-cost cuts of ~50% and large headcount reductions, carries documented service-disruption risk). The register is allocation/standard-setting, not bodily coercion.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates - allocation/rationing limits, commissioning failures, and the documented disruption risk of the in-progress abolition/transition - in the allocation register, not bodily coercion. (Sources are the Health and Social Care Act 2012 / Health and Care Act 2022 framework and public reporting on the 2025 abolition, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note many funding limits originate with the Treasury/government; the record records NHSE's commissioning role and the transition-disruption risk.
```

---

## SECTION 5 — What stops it?

```
STOP PATH 1 — Parliament and ministerial direction
  Who: the UK Parliament and the Secretary of State for Health and Social
    Care.
  Trigger: legislation, direction, or oversight.
  What "stopped" means: NHSE's authority, funding, or existence altered —
    demonstrated concretely by the Health Bill 2026 abolishing it.
  Independence: Parliament is sovereign and external to NHSE.
  Timeline: legislative cycle.

STOP PATH 2 — Judicial review
  Who: affected parties (patients, providers, bodies).
  Trigger: claim that an NHSE decision is unlawful, irrational, or
    procedurally improper.
  What "stopped" means: decisions quashed or remitted by the courts.
  Independence: the judiciary is independent of NHSE.
  Timeline: case-dependent.

STOP PATH 3 — Independent regulation and oversight
  Who: the Care Quality Commission, the Parliamentary and Health Service
    Ombudsman, the National Audit Office, and (until its proposed
    abolition) Healthwatch.
  Trigger: regulatory finding, complaint, or audit.
  What "stopped" means: specific practices corrected; failings reported
    and acted upon.
  Independence: these bodies are statutorily independent of NHSE.
  Timeline: per process.

5.4 — Penalty for activating stop:
     [X] Confirmed — no lawful penalty for complaint, judicial review, or
         oversight cooperation.

5.5 — Stop-path independence verification:
     [X] Yes — Parliament, courts, and independent regulators operate
         without NHSE's cooperation. (The Health Bill is a live
         demonstration of Stop Path 1.)

5.6 — Civic trigger acknowledgment:
     [ ] Acknowledged — third-party record.
```

*Rules addressed: R13, R15, R23, R24, R32, R33.*

---

### Evidence Basis — Section 5

```text
Source(s): The Secretary of State and DHSC (which direct it - and, as of March 2025, are abolishing it); Parliament (the legislation required to formalise abolition); the Treasury; NICE and the CQC; and judicial review and patient complaint/appeal mechanisms. NHSE was created in 2012 to be semi-independent of ministers; the 2025 abolition reverses that, returning commissioning to direct government control.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the DHSC/Secretary of State (now abolishing it), Parliament, the Treasury, NICE and the CQC, and judicial review - with the 2025 abolition noted as reversing the 2012 independence. (Sources are the Health and Social Care Act 2012 / Health and Care Act 2022 framework and public reporting on the 2025 abolition, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could debate whether re-absorption increases or reduces accountability; the record records the abolition as reversing the 2012 independence.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions):
     1. Integrated Care Boards (commission services locally under NHSE
        allocation/oversight). [X] Uncompensated / internal (statutory
        NHS bodies).
     2. NHS trusts and providers (deliver care). Mutual.
     3. Contracted suppliers and IT/data providers. [X] Other — contract.

6.2 — Type 2 dependencies (independent authorities):
     1. DHSC (parent department; absorbing NHSE). Upstream.
     2. Parliament (statute/funding). Upstream.
     3. CQC and NICE (regulation and clinical/cost standards). Mutual.
     4. The judiciary and ombudsman. External.

6.3 — Type 3 dependencies (infrastructure whose failure compromises
      stop/audit):
     1. NHS data and IT systems — failure impairs operations and the data
        needed to audit access and outcomes.
     2. Court/ombudsman access — failure compromises external stop paths.

6.4 — Capture risk identification:
     [X] Yes: political-cycle pressure (frequent reorganisation),
         supplier/contractor influence, and centralisation of data and
         decision-making are recognised risks (R03/R50). The current
         re-absorption into DHSC heightens the centralisation concern.

6.5 — Reversibility-affecting dependencies:
     Data systems and provider networks; the ongoing reorganisation
     itself affects continuity.

6.6 — Coordination disclosures:
     Coordinates with DHSC, ICBs, providers, and regulators; ordinary
     public-health-system coordination, now consolidating into DHSC.

6.7 — Disclosure completeness assertion:
     [ ] Asserted — third-party; not exhaustive.

6.8 — External authority operationalization (R72):
     Operationalizes commissioning through ICBs and care through
     providers; patients experience NHSE-shaped provision while delivery
     is downstream.
```

*Rules addressed: R03, R12, R39, R50, R55, R59, R61, R64, R72.*

---

### Evidence Basis — Section 6

```text
Source(s): Government funding (the Treasury/DHSC settlement); the legal framework (the 2012/2022 Acts); the ICBs and provider trusts that deliver; the NHS workforce; and political direction.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: government funding, the statutory framework, the ICBs/trusts that deliver, the workforce, and political direction. (Sources are the Health and Social Care Act 2012 / Health and Care Act 2022 framework and public reporting on the 2025 abolition, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note its dependence on Treasury funding bounds everything it commissions; the record records it.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
     Waiting times, access and outcome targets, budget allocations, and
     performance metrics shape and report outcomes. Source: NHSE/DHSC
     reporting. Aggregate: Y | Individual: N | Methodology: Y (published
     frameworks).

7.2 — Indirect signals:
     Fiscal constraints, ministerial priorities, and NICE cost-
     effectiveness assessments shape what is funded.

7.3 — Algorithmic decision systems:
     unknown_or_partial: data/analytics tools support planning; no public
     source documents a consequential automated decision system as the
     basis of commissioning. Single-patient-record analytics raise future
     questions. Not resolved to a clean Yes/No.

7.4 — Outcome-versus-declaration check:
     [X] Cannot commit — third-party record.
```

*Rules addressed: R58, R67, R79, R80.*

---

### Evidence Basis — Section 7

```text
Source(s): Budget allocations; waiting-time and performance targets; commissioning decisions; and the transition/transformation plans.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are budget allocations, waiting-time/performance targets, commissioning decisions, and the transition plans - NHSE's performance data is public. (Sources are the Health and Social Care Act 2012 / Health and Care Act 2022 framework and public reporting on the 2025 abolition, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note waiting-time targets are the most visible performance signal; the record records them.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
     Parliamentary oversight, CQC regulation, the National Audit Office,
     the ombudsman, and published performance data. Operated by bodies
     independent of NHSE.

8.2 — Capture risk monitoring:
     Audit and regulation address parts; no standing monitor specifically
     tracks the reorganisation/centralisation risk in §6.4 — a gap,
     heightened by the merger.

8.3 — Audit interfaces:
     Published: performance data, board papers, allocations, standards,
     annual reports. On request: UK FOI. Restricted: patient data and
     some commercial terms — grounds: data protection, commercial
     confidentiality.

8.4 — Adversarial exposure (R81):
     High at the system level (extensive published data and board papers);
     gaps around patient-level data and some supplier contracts.

8.5 — Known structural failure modes:
     Access/waiting-time failures; rationing opacity; data-governance
     concerns; disruption from frequent reorganisation. Stated as known
     categories.

8.6 — Trade-secret / confidentiality declarations:
     Restricted category: patient data, certain commercial terms. Source:
     data-protection and commercial law. Mitigation: aggregate reporting,
     audit, FOI. R67 floor: funding, standards, and stop mechanisms remain
     evaluable.
```

*Rules addressed: R38, R40, R41, R42, R44, R50, R67, R81.*

---

### Evidence Basis — Section 8

```text
Source(s): The DHSC and Secretary of State; Parliament (and the Health and Social Care Select Committee); the National Audit Office; the CQC; and the press; during the transition the DHSC transformation team is the proximate overseer.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from the DHSC/Secretary of State, Parliament and its select committee, the NAO, the CQC, and the press - with the DHSC transformation team the proximate overseer during the transition. (Sources are the Health and Social Care Act 2012 / Health and Care Act 2022 framework and public reporting on the 2025 abolition, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the abolition shifts oversight from an arms-length body toward direct ministerial control; the record records that shift.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
     UNUSUALLY, a defined wind-down is in progress: the government's
     stated timeline targets completion of the NHSE–DHSC merger by around
     April 2027. This is a live example of an authority being dismantled
     by external (legislative/executive) action — rather than the more
     common "no sunset" finding.

9.2 — Dismantling process:
     Functions transfer to the DHSC and to ICBs under the Health Bill
     2026, with substantial workforce reductions, over a roughly two-year
     period. Many details remain to be settled.

9.3 — Entrenchment factors:
     HIGH as a function (the NHS persists), but the NHSE organisational
     layer is being removed — demonstrating that an entrenched function
     can be re-homed without ending the underlying service.

9.4 — Data disposition:
     NHS data and systems transfer to successor bodies under UK data law;
     a key live concern given the single-patient-record proposals.

9.5 — Downstream effect reversibility:
     Commissioning and standard decisions are revisable; the structural
     reorganisation is itself hard to reverse once complete.

9.6 — Replacement feasibility:
     Demonstrated: functions are being re-homed into DHSC/ICBs. The risk
     is disruption and centralisation, not loss of the function (R51/R61).

9.7 — Reversibility verification:
     The current abolition verifies that this authority's organisational
     form is changeable; prior reorganisations (e.g., absorbing NHS
     Improvement in 2022) further demonstrate this (R43).
```

*Rules addressed: R27, R28, R43, R51, R60, R61, R63, R65.*

---

### Evidence Basis — Section 9

```text
Source(s): NHSE is being abolished (announced March 2025) and re-absorbed into the DHSC over ~2 years; this is a concrete, in-progress ending - its functions revert to direct government control, requiring legislation to complete; a near-term sunset by design rather than indefinite persistence.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Unlike most authorities, NHSE has a concrete, in-progress ending: the announced 2025 abolition and re-absorption into the DHSC over ~2 years, requiring legislation to complete. (Sources are the Health and Social Care Act 2012 / Health and Care Act 2022 framework and public reporting on the 2025 abolition, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the functions persist (in the DHSC) even as the body ends; the record records the dissolution of the independent body.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
     The UK Parliament (Health and Social Care Act 2012; Health and Care
     Act 2022), under ministerial accountability; abolition under the
     Health Bill 2026.

10.2 — Date of current authorization:
     2013-04-01 (NHSE operational). Anchor date.

10.3 — Authorization expiration date:
     none as an internal sunset — but note (atypically) an EXTERNAL
     dissolution is in progress via the Health Bill 2026. Recorded as a
     live wind-down rather than a built-in expiration.

10.4 — Renewal interval:
     3 years (CANDIDATE; to satisfy SCBP-09 §V, 1–10).

10.5 — Renewal evidence declaration:
     [ ] all five — third-party; cannot assert on NHSE's behalf.

10.6 — Necessity-decay acknowledgment:
     [ ] Acknowledged — third-party record. (The current merger is, in
         effect, a necessity-reassessment by Parliament.)

10.7 — Aggregate trigger threshold:
     25 in 90 days. Non-consenting ~57 million → SCBP-09 §II
     1,000,000–100,000,000 band (min 25, max 250 in 90 days). Declared at
     the floor.

10.8 — Aggregate threshold justification:
     Floor placement maximizes access to aggregate review for the whole
     population of England; contestability low.

10.9 — Response time window:
     30 days (SCBP-09 §III default).

10.10 — Response window justification: not applicable; default.
```

*Rules addressed: R10, R28, R36, R37, R47, R57, R62, R76.*

---

## SECTION 11 — What does this authority commit to publishing?

> ANNOTATION: Third-party record; boxes left unmarked. Descriptions note observed practice.

```
11.1 — Citizen ledger publication:
     [ ] Quarterly [ ] Annually [ ] Other
     Observed: NHSE publishes performance data, board papers, allocations,
     and annual reports.

11.2 — Threshold change log: not applicable (third-party).

11.3 — Interpretation change log: not asserted.

11.4 — Renewal process visibility:
     [ ] Committed — not applicable.

11.5 — Stop event log:
     [ ] Acknowledged — registry-side; not asserted on NHSE's behalf.
```

*Rules addressed: R08, R16, R17, R37, R38, R75.*

---

## SECTION 12 — Honesty assertions

> Third-party convention: all five unchecked; YAML flags false.

```
12.1 — Disclosure completeness assertion: [ ] Asserted
12.2 — Update obligation: [ ] Committed
12.3 — Discoverability acknowledgment: [ ] Acknowledged
12.4 — Burden of proof acknowledgment: [ ] Acknowledged
12.5 — Anti-weaponization acknowledgment: [ ] Acknowledged
```

*Rules addressed: R53, R69, R75.*

---

## SECTION 13 — Submitter

```
Submitted by (full name): UNKNOWN (third-party registry custodian)
Role / relationship: Third party — AI-produced from public sources at
     the direction of the registry custodian. No relationship to NHSE.
Date: 2026-06-03
Contact for follow-up: UNKNOWN
```

*Registered by: third-party submission (NHS England — public-sources analysis).*

---

> **PUBLIC SOURCES ONLY** — Produced by an AI from publicly available information; not confirmed by the authority. NHS England is undergoing abolition into the DHSC (Health Bill 2026); this record describes it as the operating authority while noting the in-progress dissolution. Reconstructed thresholds and stop paths are candidates, not commitments. Should NHSE (or its successor) file corrections, this record is updated in place and the banner is removed.
