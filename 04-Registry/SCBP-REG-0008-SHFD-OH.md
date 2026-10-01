---
mechanism_id: SCBP-REG-0008
mechanism_name: "Shaker Heights Fire Department"
authority_acronym: "SHFD"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - government
  - healthcare
authority_classification: direct
country: US
region: OH
subregion: Cuyahoga County
primary_postal_code: 44120
primary_address: "17000 Chagrin Boulevard, Shaker Heights, OH 44120"
primary_url: "https://www.shakerheightsoh.gov/238/Fire"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: 1932-01-01
expiration_date: UNKNOWN
renewal_interval_years: 4
funding_types:
  - local_government_mandatory
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - general_public
  - residents_of_geographic_area
  - regulated_industry
  - patients
  - vulnerable_populations
affected_population_estimate: 29439
non_consenting_population_estimate: 29439
entity_size: small
geographic_specificity: single_municipality
geographic_reach: "City of Shaker Heights, Cuyahoga County, Ohio (~6.3 sq mi), plus mutual- and automatic-aid response to and from neighboring jurisdictions"
aggregate_threshold_count: 8
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - bodily_harm
  - agency_impairment
  - ecological_damage
  - generational_binding
  - informational_sovereignty
algorithmic_decision_systems_used: unknown_or_partial
dependency_count_type1: 0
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
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

> ## ▣ PUBLIC SOURCES ONLY
> This Mechanism Record was produced by an AI (`produced_by: ai`) from publicly available information as of the snapshot date. It has **not** been reviewed, confirmed, or filed by the Shaker Heights Fire Department or the City of Shaker Heights. All harm thresholds (§4) and stop paths (§5) are **reconstructions** by the analyst, not commitments made by the authority. Fields that public sources do not resolve are marked `UNKNOWN`; estimates are marked `ASSUMPTION`; analyst judgment calls are marked `ANNOTATION`. If the authority later files corrections, this record is updated in place per the registry's authority-after-citizen rule.

---

# Mechanism Record — Shaker Heights Fire Department (SHFD)

## SECTION 1 — What is this authority?

> ANNOTATION (scoping): SHFD is a single, directly-named municipal agency and is recorded here as **one** Mechanism Record. It nonetheless operates several distinguishable instruments — (a) emergency fire suppression / technical rescue, (b) emergency medical services, (c) fire-prevention inspection and fire-code enforcement, and (d) fire cause-and-origin investigation. Their coercive characters differ: (a)/(b) act under emergency/implied-consent authority, (c) carries citation and abatement power, and (d) feeds criminal-justice and insurance processes. They are folded into this single record because they share one chain of command, one budget, and one authorizing body. A custodian who wanted instrument-level granularity could decompose this into sibling records (e.g., a Fire-Prevention/Code-Enforcement record); if so, this record anchors the core direct mechanism and the siblings take the literal `NNNN` placeholder at filing.

> ANNOTATION (identifier): The number `0008` and suffix `SHFD-OH` were treated as **custodian-supplied** from the registry filing plan (step 7.5), so they appear in `mechanism_id` and the filename. If this record is instead being produced by a non-custodian third party, the number should revert to the literal `NNNN` placeholder for the custodian to assign at filing.

**1.1 — Mechanism name (the public identifier, not the legal name):**
Shaker Heights Fire Department (SHFD).

**1.2 — Functional description:**
SHFD is the career fire and emergency-medical service of the City of Shaker Heights, Ohio. In plain functional terms it can:
- Respond to fires, technical rescues, vehicle accidents, and hazardous-materials incidents, and at the scene **direct operations, establish control zones / fire lines, enter property without the owner's consent to fight fire or perform rescue, and require persons to leave a hazard area**. Obstructing firefighting or disobeying lawful emergency-scene orders is a criminal offense under Ohio law (e.g., misconduct at an emergency, ORC 2917.13).
- Deliver emergency medical care and ambulance transport at the EMT/paramedic scope of practice, including treatment of incapacitated patients under implied consent (Ohio EMS law, ORC Chapter 4765).
- Act as the local **fire code official**, inspecting buildings and enforcing the Ohio Fire Code (OAC 1301:7-7) and the City's fire-prevention ordinances: issue citations and orders to correct, **assess civil penalties (see §3.2 for the statutory ceiling)**, and order an imminently hazardous structure or area vacated/closed pending correction.
- Determine the cause and origin of fires and refer suspected arson to police and/or the Ohio State Fire Marshal's investigators (who hold arrest authority that SHFD itself does not).
- Issue permits (e.g., open-burning, certain operational permits) and conduct public fire-safety education and prevention programming, including a collaborative mental-health crisis-response effort ("First CALL").

SHFD states that it was the first department in Ohio to be professionally accredited by the Commission on Fire Accreditation International (CFAI).

**1.3 — Authority classification:**
- [x] **Direct** (issues binding directives)
- [ ] Indirect — describe the form of indirect influence:
- [ ] Both

SHFD primarily exercises **direct** authority (scene commands, citations, abatement orders, EMS care). A minor indirect channel exists — cause-and-origin determinations and inspection records shape downstream insurer, prosecutor, and State-Fire-Marshal decisions — and is recorded at §3.5; it is not large enough to classify the authority as "both."

**1.4 — Domain (select primary; mark others if applicable):**
- [x] Government *(primary)*
- [ ] Economic
- [ ] Technology
- [ ] Infrastructure
- [ ] Data / Information
- [ ] Education
- [x] Healthcare *(emergency medical services)*
- [ ] Cultural / Religious
- [ ] Voluntary association
- [ ] Criminal Justice *(fire investigation feeds this process but arrest/charging authority is referred out)*
- [ ] Standards-setting
- [ ] Other

**1.5 — Statutory or constitutional basis:**
- **City of Shaker Heights Charter** (adopted 1931; effective January 1, 1932; revised 1974, 1986, 1999) — establishes the municipal government and its departments. ANNOTATION: the exact date the fire department itself was established is UNKNOWN from public sources; `authorization_date` uses the Charter effective date as the best-supported anchor.
- **Ohio Constitution, Article XVIII (Municipal Home Rule)** — source of the City's authority to operate a fire department and adopt local fire regulation.
- **Ohio Revised Code Chapter 737** (municipal police and fire departments) — fire department organization and the chief's authority.
- **Ohio Revised Code Chapter 3737 and the Ohio Fire Code (OAC 1301:7-7)** — the state fire code the department enforces locally as the fire code official, including the civil-penalty and citation provisions of ORC 3737.51 and the appeal route of ORC 3737.43.
- **Ohio Revised Code Chapter 4765** (Emergency Medical Services) — EMS certification and scope of practice.
- **City of Shaker Heights Codified Ordinances** (fire-prevention provisions) and **Civil Service** rules governing appointment and promotion in the fire service.

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): City Charter (eff. 1932; rev. 1974/1986/1999); Ohio Const. Art. XVIII; ORC Ch. 737 (municipal fire department), Ch. 3737 and the Ohio Fire Code OAC 1301:7-7 (incl. ORC 3737.51 civil penalties, 3737.43 appeal), Ch. 4765 (EMS); ORC 2917.13 (misconduct at an emergency); City fire-prevention ordinances; CFAI accreditation (department states first in Ohio). Link: https://codes.ohio.gov/ohio-revised-code/section-737.21 — "may establish and maintain a fire department"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description (scene command, control zones, non-consensual entry/evacuation, EMS under implied consent, fire-code enforcement with citations and civil penalties, cause-and-origin, permits, the "First CALL" mental-health response) and the "direct" classification verified against the cited ORC chapters and the Ohio Fire Code. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could mark "both" for cause/origin determinations feeding insurers/prosecutors; the record keeps "direct" because that channel is minor.
```

---

## SECTION 2 — Who can this authority act upon?

**2.1 — Affected party categories (select all that apply):**
- [x] General public (no opt-in required to be affected) — anyone physically present in the city may be subject to emergency-scene authority or evacuation.
- [x] Residents of defined geographic area — residents of the City of Shaker Heights.
- [ ] Customers / voluntary service users
- [ ] Members (voluntary affiliation)
- [ ] Employees / workers
- [ ] Students / educational participants
- [x] Patients / healthcare recipients — EMS patients.
- [x] Regulated industry participants — building owners, landlords, and businesses subject to fire-code inspection and enforcement.
- [ ] Criminal justice involved individuals
- [ ] Children / minors *(affected as members of the general public and as EMS patients; no distinct program of authority over minors)*
- [x] Vulnerable populations — incapacitated EMS patients; occupants of buildings ordered vacated for hazard.
- [ ] Future generations
- [x] Non-consenting third parties — property owners/occupants subject to inspection, citation, abatement order, scene authority, or investigation without opting in.

**2.2 — Approximate number of people directly affected:**
**29,439** city residents (2020 U.S. Census). ANNOTATION: the operationally affected population is larger and not precisely countable from public sources — it includes the non-resident daytime population (workers, students, visitors, persons traveling through), all of whom may be subject to emergency response or scene authority, plus property owners who do not reside in the city. 29,439 is used as the best-supported lower-bound count.

**2.3 — Of the affected population, what number/proportion are non-consenting:**
**≈ 29,439 (effectively the entire resident population), plus non-resident property owners/occupants.** ANNOTATION: most *service* contact (calling 911) is welcomed and consensual, but the *coercive* surface — fire-code inspection and enforcement, abatement/vacate orders, emergency-scene authority, and fire investigation — applies to occupants and owners by virtue of presence or property ownership, not by opt-in. The non-consenting count is therefore set to the full resident population as a conservative, honest figure; it is the basis for the §10.7 aggregate-threshold band per SCBP-09 §II.

**2.4 — Vulnerable population specifics:**
- [x] Children (under age of majority) — affected as members of the public and as EMS patients; protective measure: standard EMS pediatric protocols and consent-by-guardian where reachable.
- [x] Patients during medical care — EMS patients; protective measures: state-certified scope of practice (ORC 4765), medical-director oversight, and HIPAA protection of records.
- [ ] Detained or confined persons — SHFD does not detain or confine.
- [ ] Persons in coercive economic relationships
- [x] Persons unable to advocate for themselves — incapacitated patients (implied consent) and occupants displaced by a vacate order; protective measures: implied-consent standards, and the notice/appeal rights attached to fire-code orders (§5).

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): 2020 U.S. Census (29,439 residents); anyone present in the city is subject to emergency-scene authority/evacuation; EMS patients. Link: https://ohioauditor.gov/AuditSearch/Reports/2025/City_of_Shaker_Heights_2024_Cuyahoga_FINAL.pdf — "a population of 29,439, (2020 Census)"
Claim Type:
[ ] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: 29,439 resident anchor; the acted-upon set includes any person present in the city during an emergency plus EMS patients (treated under implied consent when incapacitated). Non-consenting (no opt-in). §II 1,000-100,000 band. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): Counting only fire/EMS-incident subjects in a year would be smaller but fall in the same §II band.
```

---

## SECTION 3 — What can it do, and what can it not do?

**3.1 — Geographic reach:**
- [x] Single municipality (specify): **City of Shaker Heights, Cuyahoga County, Ohio (~6.3 square miles).**

Routine authority is bounded to the city limits. SHFD additionally responds outside those limits, and receives response into them, under mutual-aid and automatic-aid arrangements with neighboring departments.

**3.2 — Coercive ceiling:**
The strongest actions SHFD can take, with limits:
- **Fire-code civil penalties.** As local fire code official enforcing the Ohio Fire Code (OAC 1301:7-7) under ORC Chapter 3737: a civil penalty of **not more than $1,000 per violation** for a serious violation, **not more than $1,000 per violation** for a non-serious violation, and **not more than $1,000 for each day** a cited violation remains uncorrected (ORC 3737.51). A "serious violation" is one with a substantial probability of death or serious physical harm (ORC 3737.51(G)).
- **Criminal liability for fire-code violation.** A knowing violation of the state fire code is a criminal offense under ORC 3737.99. ANNOTATION: the exact misdemeanor degree and whether the City charges locally versus referring to the state is UNKNOWN from public sources; stated here only as "a criminal offense," not at a specific degree.
- **Abatement / vacate orders.** May order correction of hazards and, for an imminent fire hazard, may order a structure or area vacated or closed pending correction.
- **Emergency-scene authority.** The officer in command may direct operations, establish control zones / fire lines, enter property without consent to fight fire or perform rescue, and require persons to leave a hazard area; disobedience or obstruction is an offense (ORC 2917.13).
- **EMS.** May treat and transport patients, including incapacitated patients under implied consent (ORC 4765). Does not detain.
- **Investigation.** May determine fire cause and origin; **may not** itself arrest — suspected arson is referred to police and/or the State Fire Marshal's investigators.

Maximum severity, stated bounded: SHFD may impose monetary civil penalties capped by ORC 3737.51, compel correction or temporary vacating of hazardous premises, and exercise time-limited emergency-scene control. It may **not** detain, arrest, or impose any sanction beyond those the fire code authorizes.

**3.3 — Resource ceiling:**
- Maximum operating budget: **UNKNOWN (specific department appropriation not located in public sources).** ASSUMPTION: the department is funded predominantly from the City of Shaker Heights General Fund; for scale, the City's 2026 *capital* budget is reported at roughly $19 million city-wide and the General-Fund operating budget is in the tens of millions. The fire department's discrete annual appropriation line was not located.
- Maximum staff (FTE): **≈ 67 career (sworn) personnel; 0 volunteers** (public fire-service directories). ANNOTATION: the City's own authoritative authorized strength was not located; for comparison the City lists police authorized sworn strength at 68. Treat 67 as an approximate public-directory figure.
- Maximum data systems and data volume: computer-aided dispatch (CAD) / records management (RMS), an EMS electronic patient-care record (ePCR) system, and NFIRS incident reporting. Specific systems and data volumes: **UNKNOWN.**

**3.4 — Explicit exclusions — what this authority may NOT do:**
> Reconstructed (third-party analysis). Items that restate existing law are factual limits; items marked *(recommended)* are structural commitments SHFD has not publicly made.
- [x] **Geographic exclusions:** may not exercise routine authority outside the Shaker Heights city limits except under mutual-/automatic-aid agreement or active emergency response.
- [x] **Action exclusions:** may not arrest, detain, or impose criminal sanctions (reserved to police / State Fire Marshal investigators); may not impose fire-code penalties exceeding the ORC 3737.51 ceiling; may not conduct non-consensual inspections outside the administrative-inspection and emergency authority permitted by law and the Fourth Amendment (administrative-warrant requirements).
- [x] **Data exclusions:** may not retain identifiable EMS protected health information or investigation records beyond the applicable Ohio retention schedule, or use them outside their collection purpose (HIPAA; ORC 149; R18, R22).
- [x] **Procedural exclusions:** *(recommended)* may not enter revenue-share or outcome-tied compensation arrangements that tie staff or contractor pay to citation volume or EMS-billing volume (R03, R66).
- [x] **Temporal exclusions:** none — emergency response is a 24/7 standing function.
- [x] **Other exclusions:** *(recommended)* may not condition emergency response on a patient's or occupant's ability to pay.

**3.5 — Indirect influence boundaries:**
SHFD is classified **direct** (§1.3). Its minor indirect outputs: fire **cause-and-origin determinations** and **inspection/citation records** are read and operationalized by insurers (claims decisions), prosecutors and the State Fire Marshal (charging decisions), and courts (admissibility). For each: the user is an external decision-maker; the decision shaped is a financial or legal determination about a specific fire or property. These outputs are reversible through the appeal channels in §5 and §9.5.

**3.6 — Anti-proxy declaration:**
SHFD does not produce a restricted effect through statistical proxies in the manner R66/R74 principally target. One forward-looking concern: if SHFD uses **risk-based inspection targeting** (§7.3), the targeting model must not function as a proxy for protected characteristics of neighborhoods or occupants. *(recommended)* SHFD should commit not to use proxies that reproduce restricted classifications in inspection prioritization (R66, R74).

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): ORC Ch. 737; Ohio Fire Code OAC 1301:7-7; ORC 3737.51 (civil-penalty ceiling), 3737.43 (appeal); ORC 4765 (EMS scope of practice); ORC 2917.13 (misconduct at an emergency). Link: https://codes.ohio.gov/ohio-revised-code/section-3737.51 — "shall be assessed a civil penalty of not more than one thousand dollars for each such violation"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Coercive ceiling = scene command and evacuation, non-consensual entry for fire/rescue, EMS care, and fire-code enforcement (correction orders, civil penalties under ORC 3737.51, vacate orders); arson arrest authority is referred out to police / the Ohio State Fire Marshal. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could read non-consensual entry/evacuation as a heavy coercive ceiling; the record bounds it to emergency and fire-code statutory authority.
```

---

## SECTION 4 — What harms can it cause?

> Every threshold below is a **reconstructed candidate** (third-party analysis, `produced_by: ai`); none is a commitment the Shaker Heights Fire Department has declared. Thresholds target **excess** harm beyond the harm that ordinary, competent fire and EMS operations unavoidably involve.

**4.1 — Bodily harm threshold:**
Candidate threshold (reconstructed): a stop review is warranted if, over a rolling 12-month period, any of the following is observed — (a) a civilian fire fatality or serious injury occurs in a structure where SHFD had cited an uncorrected fire-code violation causally related to the outcome; (b) the firefighter line-of-duty injury rate exceeds the applicable NFPA/peer benchmark; or (c) the EMS clinical adverse-event or protocol-deviation rate exceeds the state/medical-director peer benchmark. ANNOTATION: ordinary operational risk (fireground injury, expected EMS outcomes) is the cost of operation, not the threshold; only excess is captured.
- [ ] Not applicable

**4.2 — Agency impairment threshold:**
Candidate threshold (reconstructed): fire-code enforcement can restrict use or occupancy of property (orders to correct, occupancy restriction, vacate orders). A stop review is warranted if, over a rolling 12-month period, the share of citations or orders **reversed or vacated on appeal** (Ohio Board of Building Appeals / common pleas, per ORC 3737.43) exceeds a defined rate, or if any vacate order is issued without the statutory notice-and-appeal rights under ORC 3737.43 / ORC Chapter 119.
- [ ] Not applicable

**4.3 — Ecological damage threshold:**
Reversible sub-threshold cost (candidate, reconstructed): measurable discharge of firefighting foam, fuels, or suppression-runoff to soil or storm sewer exceeding the applicable reportable-quantity threshold in any year triggers a stop review.
- [ ] Not applicable

Irreversible ecological floor (R82):
- [ ] None
- [x] **One or more identified.** Pathway: **PFAS-containing aqueous film-forming foam (AFFF)**. Stockpiling or use of legacy AFFF can accumulate toward persistent-toxin (PFAS) contamination of soil and groundwater, which is effectively irreversible. Per R78/R82 this cost may not be priced, offset, or used to justify crossing the threshold. Prevention path: transition to fluorine-free foam and proper disposal/take-back of legacy AFFF (Ohio operates a State-Fire-Marshal AFFF collection/replacement effort). ANNOTATION: this is a category-level pathway applicable to fire departments generally; **whether SHFD currently holds AFFF stock is UNKNOWN** from public sources and is not asserted here.

**4.4 — Generational binding threshold:**
Candidate threshold (reconstructed): assumption of new long-duration obligations that bind future budgets or residents without a sunset or review — principally (a) pension obligations administered through the Ohio Police & Fire Pension Fund and (b) any irreversible PFAS contamination (cross-reference §4.3). A stop review is warranted on the creation of a new long-horizon environmental or financial obligation lacking a defined review point.
- [ ] Not applicable

**4.5 — Communicative suppression threshold:**
- [x] **Not applicable** — justification: SHFD does not control, monopolize, distort, or suppress information channels that others need to protect themselves or participate; its public-information role is advisory and additive. A contesting party may file a Challenge under SCBP-08.

**4.6 — Informational sovereignty threshold:**
Candidate threshold (reconstructed): a stop review is warranted if identifiable **EMS patient-care records (HIPAA-covered PHI)** or fire-investigation records are retained beyond the applicable Ohio records-retention schedule or used outside their collection purpose, or if any system creates indefinite indexing of individuals contrary to R22 (R18, R22).
- [ ] Not applicable

**4.7 — Additional harm thresholds:**
Category name: none beyond the categories above.
Threshold: n/a.

**4.8 — Threshold change-log commitment:**
- [ ] Yes — committed
- [ ] Cannot commit — explain:

Third-party record: this is a first-person commitment SHFD has not made; both boxes are left unmarked. *(recommended)* SHFD could commit to logging threshold and standard-operating-procedure changes publicly with justification and impact analysis (R08).

*Rules addressed: R07, R08, R21, R22, R78, R82, R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4


      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — City Council (legislative).**; Judicial and administrative appeal.**; State regulatory oversight.**; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — City Council (legislative).**; Judicial and administrative appeal.**; State regulatory oversight.**; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — City Council (legislative).**; Judicial and administrative appeal.**; State regulatory oversight.**; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — City Council (legislative).**; Judicial and administrative appeal.**; State regulatory oversight.**; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] Could affect — pathway: communicative-suppression pathway declared in §4.5; safeguard: independent stop paths declared in §5 — City Council (legislative).**; Judicial and administrative appeal.**; State regulatory oversight.**; none may rely on an emergency/necessity exception (R83).
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4; safeguard: independent stop paths declared in §5 — City Council (legislative).**; Judicial and administrative appeal.**; State regulatory oversight.**; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: generational-binding pathway (§4.4); safeguard: independent stop paths declared in §5 — City Council (legislative).**; Judicial and administrative appeal.**; State regulatory oversight.**; none may rely on an emergency/necessity exception (R83).

```text
Source(s): Ohio Fire Code OAC 1301:7-7; ORC 4765 (EMS standards); ORC 2917.13; ORC 3737.43 (fire-code appeal route); the "First CALL" mental-health response program. Link: https://codes.ohio.gov/ohio-revised-code/section-2917.13 — "Hamper the lawful operations of any law enforcement officer, firefighter, rescuer, medical person"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates: indirect bodily harm via EMS response time/quality and forced evacuation, and agency-impairment via fire-code orders without accessible appeal (ORC 3737.43 is the appeal route). No adjudicated harm asserted. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat fire/EMS response as protective rather than harm-causing; the record frames response quality and order-appeal access as candidate review triggers.
```

---

## SECTION 5 — What stops it?

> Stop paths are **reconstructed** from public structure (third-party analysis), not declared by the authority. ANNOTATION: SHFD's most immediate operational control is the Mayor / Chief Administrative Officer, who direct the administration and appoint the chief. Because that control sits **above** the department in the same executive branch (hierarchical, not structurally independent), it is **not counted** among the three independent stop paths below; it is noted as an internal control.

**STOP PATH 1 — City Council (legislative).**
- Who can activate it: the seven-member Shaker Heights City Council (elected at-large), outside the fire chain of command.
- Trigger condition: judgment-based — ordinance or appropriation vote.
- What "stopped" means: Council controls the department's existence and funding; it can defund, restructure, suspend, abolish, or transfer the function by legislation/appropriation.
- Independence justification: the legislative branch is structurally separate from the department it funds; Council members are not within the fire command structure.
- Post-stop review process and timeline: ordinary public legislative process (noticed meetings, public comment); Ohio Open Meetings Act applies.

**STOP PATH 2 — Judicial and administrative appeal.**
- Who can activate it: any aggrieved party, via the Ohio Board of Building Appeals (ORC 3781.19) on a fire-code citation/order under ORC 3737.43 / ORC Chapter 119 (30-day window), with further appeal to the Cuyahoga County Court of Common Pleas; and the courts generally for injunctive relief; fire-code prosecutions are heard in Shaker Heights Municipal Court.
- Trigger condition: both — a filing by an aggrieved party (threshold: receipt of a citation/order) and judicial judgment.
- What "stopped" means: a specific citation, penalty, or vacate order may be stayed or vacated; a court may enjoin a specific unlawful action.
- Independence justification: the judiciary and the state appeals board are structurally independent of the City executive.
- Post-stop review process and timeline: ORC Chapter 119 administrative process and ordinary judicial timelines; 30-day appeal windows at each stage.

**STOP PATH 3 — State regulatory oversight.**
- Who can activate it: the Ohio Department of Commerce, Division of State Fire Marshal (state fire-code authority) and the Ohio EMS regulatory authority under ORC Chapter 4765 (the State Board of Emergency Medical, Fire, and Transportation Services), which can investigate and suspend or revoke EMS certifications.
- Trigger condition: complaint or investigation; both threshold- and judgment-based.
- What "stopped" means: suspension/revocation of EMS certifications halts EMS delivery; state fire-code authority can compel correction of the department's own deficiencies.
- Independence justification: state agencies are funded and governed independently of the City of Shaker Heights.
- Post-stop review process and timeline: state administrative process (ORC Chapter 119); timelines vary by matter.

ANNOTATION (additional, uncounted path): the **electorate** is a further independent check — the City Charter incorporates Ohio's initiative and referendum provisions, voters can reject tax levies funding safety forces, and Ohio recall (signatures equal to 15% of the vote at the last regular municipal election) can remove the Mayor who directs the department.

**5.4 — Penalty for activating stop:**
- [x] Confirmed — no penalty applies (reconstructed). The external channels (court access, administrative appeals, elections, public-records requests) carry no lawful penalty for good-faith use. ANNOTATION: stated as a structural feature of those channels, not as a commitment by SHFD (R15, R33).
- [ ] Exception claimed

**5.5 — Stop-path independence verification:**
- [x] **Yes** — the courts, the State Board of Building Appeals, the State Fire Marshal, the State EMS authority, and the electorate all function regardless of whether SHFD cooperates. City Council controls appropriations independently of the department.
- [ ] No

**5.6 — Civic trigger acknowledgment:**
- [ ] Acknowledged

Third-party record: this first-person acknowledgment is one only the authority can make; left unmarked.

*Rules addressed: R13, R15, R23, R24, R32, R33.*

---

### Evidence Basis — Section 5

```text
Source(s): ORC 3737.43 (statutory fire-code appeal); the courts (EMS/tort liability; §1983 where applicable); the Ohio State Fire Marshal; CFAI accreditation review; Mayor/Council controls. Link: https://codes.ohio.gov/ohio-revised-code/section-3737.43 — "of the responsible person's right to appeal the citation and penalty"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the statutory fire-code appeal (ORC 3737.43), the courts, State Fire Marshal involvement in investigations, CFAI external review, and elected executive/legislative controls, all independent of the department. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight tort/medical-malpractice exposure on EMS as a distinct check; the record records the fire-code appeal and judicial paths.
```

---

## SECTION 6 — What does it depend on?

**6.1 — Type 1 dependencies (operational extensions acting under this authority):**
**None clearly identified from public sources.** Justification: SHFD performs its core fire, rescue, and EMS functions with its own sworn personnel. ANNOTATION (candidates not confirmed): an **EMS-billing contractor**, if one is used, would be a Type 1 dependency (compensation structure should be flat-fee, not a percentage of collections, to avoid an R03/R66 capture signal — public sources do not confirm whether SHFD bills for EMS transport or how a billing agent, if any, is compensated); and **automatic-aid units operating under SHFD incident command** function as operational extensions during SHFD-commanded incidents. Both are noted for a reviewer to confirm.

**6.2 — Type 2 dependencies (independent authorities with a structural relationship):**
1. **Mutual-/automatic-aid fire and EMS departments** in neighboring jurisdictions (e.g., Cleveland, Cleveland Heights, University Heights, Beachwood, Warrensville Heights) — relationship is reciprocal (both upstream and downstream); specific agreements UNKNOWN.
2. **Judicial and administrative appeal venues** — Shaker Heights Municipal Court (fire-code prosecutions), the Ohio Board of Building Appeals (ORC 3781.19), and the Cuyahoga County Court of Common Pleas — downstream of SHFD enforcement (they review it).
3. **Ohio Division of State Fire Marshal** — state fire-code authority and arson-investigation support; upstream (SHFD enforces the state code) and downstream (referrals).
4. **Ohio EMS regulatory authority (ORC Ch. 4765)** — certifies EMS personnel and sets scope of practice; upstream.
5. **Receiving hospitals / area emergency departments** — EMS transport destinations; downstream.
6. **Ohio Police & Fire Pension Fund (OP&F)** — administers firefighter pensions; structural funding/benefits relationship.

**6.3 — Type 3 dependencies (infrastructure whose failure would compromise stop paths or auditability):**
1. **Regional 911 dispatch and public-safety radio** — the Cuyahoga Emergency Communications System (CECOMS) routes 911 calls to SHFD. If dispatch/communications fail, both response and the authoritative call/response record (used to evaluate and contest the department's performance) are compromised.
2. **Incident records / CAD-RMS and the EMS ePCR system** — if these records systems are lost or inaccessible, auditability of operations and the evidentiary basis for appeals (Stop Path 2) is compromised.

ANNOTATION: the municipal water/hydrant supply is operationally critical to firefighting but is excluded here because its failure does not principally compromise a stop path or auditability (Type 3 is intentionally narrow).

**6.4 — Capture risk identification:**
- [ ] No
- [x] **Yes** — a single source provides more than 33% of operating support: the **City of Shaker Heights General Fund** funds substantially all of the department. ANNOTATION: this is **public, mandatory municipal funding, not concentrated private interest**, so it is not "capture" in the R03 private-influence sense; its structural significance is **fiscal dependence on the municipality**, which bears on entrenchment and reversibility (§9.3) rather than on regulatory capture. `funding_concentration_max_pct` is left `UNKNOWN` because the exact percentage (and any EMS-billing offset) was not located, though the dominant share clearly exceeds 33%.

**6.5 — Reversibility-affecting dependencies:**
Removal of any of the following would make dismantling/transition harder within the §9.1 timeline: OP&F pension obligations and the collective-bargaining relationship (labor transition); the mutual-/automatic-aid network (neighbors rely on SHFD coverage); and the records systems (§6.3) needed to hand off operations cleanly.

**6.6 — Coordination disclosures:**
SHFD coordinates operationally with neighboring departments through mutual-/automatic-aid and shares regional dispatch via CECOMS. This coordination is the ordinary regional-response model; it increases interdependence but is not structured to evade containment (R55, R59). No single shared authority system supplants SHFD's independent command.

**6.7 — Disclosure completeness assertion:**
- [ ] Asserted

Third-party record: this first-person assertion is one only the authority can make; left unmarked.

**6.8 — External authority operationalization (R72):**
SHFD does not appear to operationalize an external party's decisions as its own in the R72 sense; its determinations are made by its own personnel under state scope-of-practice and code authority. The nearest external inputs are the EMS medical director's protocols (which govern clinical decisions) and state fire-code definitions (which SHFD applies). ANNOTATION: stated as "none material" from public sources; a reviewer should confirm against any EMS-billing or third-party inspection arrangement.

*Rules addressed: R03, R12, R39, R50, R55, R59, R61, R64, R72.*

---

### Evidence Basis — Section 6

```text
Source(s): City funding (Council appropriation); mutual-aid agreements with neighboring departments; ORC 4765 EMS certification and medical direction; dispatch/communications infrastructure; the police / Ohio State Fire Marshal (investigation dependency). Link: https://codes.ohio.gov/ohio-revised-code/section-4765.35 — "A first responder may perform any of the emergency medical services specified for first responders"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: city appropriation, mutual-aid partners and EMS medical direction (Type 1/2), dispatch/communications infrastructure (Type 3), and the investigation/referral relationship with police and the State Fire Marshal. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify mutual-aid partners as independent authorities rather than extensions; the record notes the operational interdependence.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

**7.1 — Declared metrics:**
The following materially shape SHFD operations (publication status: Aggregate / Individual / Methodology):
- **Response-time intervals** (turnout and travel time) — source: CAD. Role: deployment and accreditation performance. Publication: Aggregate **Y** (via CFAI accreditation and any annual report), Individual **N**, Methodology **partial**.
- **Call volume by type** (fire, EMS, rescue, hazmat) — source: CAD/NFIRS. Aggregate **Y**, Individual **N**, Methodology **partial**.
- **NFIRS fire-loss data** — source: incident reporting. Aggregate **Y** (state/national rollups), Individual **N**, Methodology **Y** (NFIRS is a published standard).
- **Inspection counts / completion and violation rates** — source: Fire Prevention Bureau. Aggregate **UNKNOWN**, Individual **N**, Methodology **UNKNOWN**.
- **EMS clinical quality measures** — source: ePCR / medical director. Aggregate **UNKNOWN**, Individual **N** (PHI), Methodology **partial**.
- **CFAI accreditation performance measures** — source: accreditation self-assessment. Aggregate **Y**, Individual **N**, Methodology **Y**.

ANNOTATION: precise publication status per metric is UNKNOWN where marked; CFAI accreditation implies a public performance-reporting discipline above the typical municipal baseline.

**7.2 — Indirect signals:**
Staffing levels and overtime pressure, reliance on mutual-/automatic-aid for concurrent calls, and internal prioritization practices influence outcomes without appearing as formal published metrics.

**7.3 — Algorithmic decision systems:**
- [x] **Yes** — computer-aided dispatch (CAD) prioritizes and routes responses; risk- or occupancy-based **inspection scheduling** may be used. Vendors, logic, and auditability provisions: **UNKNOWN.** `algorithmic_decision_systems_used` is set to `unknown_or_partial` accordingly.
- [ ] No

**7.4 — Outcome-versus-declaration check:**
- [ ] Committed — describe process:
- [ ] Cannot commit

Third-party record: not an authority commitment. *(recommended)* SHFD could periodically compare observed outcomes (e.g., enforcement distribution, response times by area) against its declared metric set and surface discrepancies (R79, R80).

*Rules addressed: R58, R67, R79, R80.*

---

### Evidence Basis — Section 7

```text
Source(s): Fire/EMS incident and run data; Ohio Fire Code inspection records; CFAI accreditation metrics; public fire-prevention reporting. Link: https://ohioauditor.gov/AuditSearch/Reports/2025/City_of_Shaker_Heights_2024_Cuyahoga_FINAL.pdf — "Police and Fire Protection, Emergency Medical Services, Refuse Collection, Street Maintenance"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals = incident/run data, inspection findings, and response-time metrics; publication is partial (aggregate run/response data and CFAI metrics public; individual patient/incident records restricted by EMS privacy). (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could read EMS/patient-record restriction as legitimate privacy rather than a gap; the record marks publication status without asserting concealment.
```

---

## SECTION 8 — How is this authority watched?

**8.1 — Drift monitoring mechanism:**
External: CFAI re-accreditation cycles and annual City budget review by Council/Finance Committee. Internal: command review. ANNOTATION: a public, automatic drift trigger (e.g., enforcement or response-time disparities by area exceeding a set ratio for two consecutive periods) is **not evident** in public sources; this is a gap relative to the framework's preferred standard.

**8.2 — Capture risk monitoring:**
No dedicated public capture-monitoring mechanism is evident. The principal structural risk (fiscal dependence on the City General Fund, §6.4) is monitored only through ordinary budget transparency.

**8.3 — Audit interfaces:**
- Published proactively: City budget documents; CFAI accreditation status; general department information.
- Available on request: records under the Ohio Public Records Act (ORC 149.43).
- Restricted: EMS patient-care records (HIPAA PHI); certain personnel records; security-sensitive operational details.

**8.4 — Adversarial exposure (R81):**
An external party with no insider access can evaluate scope, coercive ceiling (statutory), authorizing body, budget scale, and stop capability from public records, accreditation materials, and statute. Gaps that limit full external evaluation: the department's discrete budget line, authorized staffing from the City's own records, inspection/enforcement distribution data, EMS clinical outcomes (PHI-restricted), and dispatch/records-system specifics.

**8.5 — Known structural failure modes:**
Sector-level failure modes that apply (R42): staffing/response-time degradation under concurrent demand; EMS PHI breach; fire-prevention inspection backlog; legacy PFAS/AFFF liability (§4.3); firefighter occupational-illness exposure. ANNOTATION: stated as known sector failure modes; SHFD's own documented failure history was not located in public sources.

**8.6 — Trade-secret / confidentiality declarations:**
- Restricted categories: vendor CAD/RMS internals; HIPAA-restricted EMS PHI; security-sensitive tactical details.
- Source of restriction: vendor contract; statutory (HIPAA, ORC 149 exemptions); security.
- Auditability mitigation: aggregate reporting; CFAI peer assessment; public-records access to non-exempt material.
- R67 floor: appears satisfiable — scope, coercive ceiling, dependencies, reversibility, expiration, and stop capability are all evaluable from public/statutory sources despite the restrictions above.

*Rules addressed: R38, R40, R41, R42, R44, R50, R67, R81.*

---

### Evidence Basis — Section 8

```text
Source(s): CFAI accreditation (external review); ORC 3737.43 appeal; Ohio Public Records Act; City Council/Mayor oversight; the Ohio EMS Board (ORC 4765) for EMS practice. Link: https://codes.ohio.gov/ohio-revised-code/section-149.43 — "all public records responsive to the request shall be promptly prepared and made available for inspection"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from CFAI external review, the statutory appeal route, public-records access, EMS-board regulation, and elected controls, all external to the department. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat CFAI accreditation as substantive oversight; the record distinguishes accreditation from outcome review.
```

---

## SECTION 9 — How does it end?

> ANNOTATION: SHFD delivers an essential life-safety service under a statutory/charter duty. "Dismantling" therefore realistically means an orderly **transition to an alternative provider** (a regional fire authority, a service contract, or a neighboring department), not unreplaced cessation — which would be neither lawful nor safe. The declaration below is framed accordingly.

**9.1 — Estimated dismantling time:**
**≈ 365–730 days** for an orderly transition to a successor provider. Justification: time is governed by negotiating a successor agreement, transferring apparatus, stations, and records, transferring or honoring EMS/fire certifications, and managing labor and OP&F pension obligations — not by the physical speed of standing down.

**9.2 — Dismantling process:**
- Week 1: freeze new long-term commitments; notify mutual-/automatic-aid partners and CECOMS.
- Months 1–3: negotiate successor-provider agreement; labor and pension transition planning.
- Months 3–12: transfer apparatus, stations, and records; effect certification and dispatch transitions; maintain uninterrupted coverage throughout.
- Months 12–24: cutover to the successor; decommission the legacy organization; archive or transfer records per retention schedule.

**9.3 — Entrenchment factors:**
≈ 67 unionized career staff and OP&F pension obligations; sunk capital (two stations, apparatus); the mutual-/automatic-aid network's reliance on SHFD coverage; the statutory/charter duty to provide fire protection; and CFAI accreditation. These make **unreplaced removal impractical** — an honest R61 finding that reversibility here is *transition*, not elimination. The function is necessary; what must remain reversible is the *particular organization*, not the existence of fire/EMS service.

**9.4 — Data disposition:**
- Personal data (EMS PHI): transferred to the successor provider or archived per the Ohio retention schedule, then destroyed.
- Institutional records: archived as public records.
- Derived outputs (investigation determinations, citations): retained/transferred so that downstream reliance (insurers, courts) remains traceable and contestable (R60, R63, R65).
- Audit logs: preserved through transition.

**9.5 — Downstream effect reversibility:**
Cause-and-origin determinations and citations already propagated to insurers, prosecutors, and courts remain reversible through the existing appeal channels (Stop Path 2; ORC 3737.43 / Ch. 119). On dissolution, the successor inherits the records and the duty to honor corrections or reversals (R63, R65).

**9.6 — Replacement feasibility:**
Feasible. Regionalization, shared-services, and contracted fire/EMS models are established in the greater Cleveland area. The structural barriers are labor/pension transition and local political will, not technical capacity (R51, R61).

**9.7 — Reversibility verification:**
**Not verified.** No public evidence of a rehearsed dismantling or transition exists; the §9.1 estimate is therefore treated as **estimated, not verified** (R43).

*Rules addressed: R27, R28, R43, R51, R60, R61, R63, R65.*

---

### Evidence Basis — Section 9

```text
Source(s): City Charter / ORC Ch. 737 (the department exists by charter/ordinance; Civil Service); no sunset; authorization_date anchored to the Charter effective date (exact founding date UNKNOWN). Link: https://codes.ohio.gov/ohio-revised-code/section-737.11 — "The fire department shall protect the lives and property of the people in case of fire."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The department does not "end" in the ordinary sense; it persists by charter/ordinance and changes only through restructuring (e.g., regionalization of fire/EMS); no self-executing sunset. The authorization_date uses the Charter effective date as the best-supported anchor. (Sources are the cited charter/ordinance/ORC provisions and public records, with city facts verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat fire/EMS regionalization as the realistic structural-change lever.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

**10.1 — Authorizing body:**
The **City of Shaker Heights** — the City Council authorizes and appropriates under the Charter; the Mayor is the executive who directs the department. Underlying authority: Ohio municipal home rule (Ohio Const. Art. XVIII) and ORC Chapters 737 and 3737.

**10.2 — Date of current authorization:**
Standing department under the City Charter (effective January 1, 1932), continuously re-authorized through annual appropriation. ANNOTATION: exact fire-department establishment date UNKNOWN.

**10.3 — Authorization expiration date:**
**No statutory expiration** (standing municipal department). Operationally re-decided each budget cycle. `expiration_date` is `UNKNOWN` accordingly.

**10.4 — Renewal interval:**
**4 years.** ANNOTATION: there is no charter-mandated periodic review of the department itself. Per the standing-authority rule, the recurring affirmative re-decision used is the **Mayoral electoral term (4 years)** — the point at which the electorate re-decides the executive that directs the department. The **annual Council appropriation (1 year)** is a more frequent fiscal re-decision and is the alternative reading. Both fall within SCBP-09 §V bounds (1–10 years).

**10.5 — Renewal evidence declaration:**
> Third-party record: presented as the evidence that **would** apply at a renewal review; the boxes are reconstructions, not commitments by SHFD.
- [ ] Scope integrity evidence — authorized vs. operational scope (enforcement and response within city limits).
- [ ] Harm compliance evidence — §4 threshold monitoring, appeal-reversal rates, EMS quality data.
- [ ] Stop path integrity evidence — confirmation that appeal venues, state oversight, and Council authority remain functional and independent.
- [ ] Dependency and capture evidence — current mutual-aid, dispatch, and funding inventory.
- [ ] Reversibility evidence — updated transition plan; rehearsal records, if any.

**10.6 — Necessity-decay acknowledgment:**
- [ ] Acknowledged

Third-party record: not an authority commitment; left unmarked (R62).

**10.7 — Aggregate trigger threshold:**
- Number of triggers: **8**
- Within window of: **90** days

Per SCBP-09 §II, the band is set by the non-consenting population (§2.3 ≈ 29,439), which falls in the **1,000–100,000** tier: minimum 5 in 90 days, maximum 25 in 90 days. The declared **8 in 90 days** sits in the lower-middle of that band.

**10.8 — Aggregate threshold justification:**
8-in-90 gives a non-consenting population of roughly 29,000 meaningful access to aggregate review while staying clear of background-noise levels. Contestability: **low** (well below the §II ceiling of 25).

**10.9 — Response time window:**
**30** days (SCBP-09 §III default; within the 7–90 day bounds).

**10.10 — Response window justification:**
Not required (not longer than 30 days).

*Rules addressed: R10, R28, R36, R37, R47, R57, R62, R76.*

---

## SECTION 11 — What does this authority commit to publishing?

> Third-party record: publication commitments are first-person commitments only the authority can make. The boxes below are **reconstructed / recommended**, not commitments by SHFD. SHFD's CFAI accreditation already entails a degree of public performance reporting.

**11.1 — Citizen ledger publication:**
- Frequency: [ ] Quarterly  [ ] Annually  [ ] Other
- Content commitments (recommended): operating expenditures (high-level); renewal/appropriation status; stop events (triggers, responses, findings); structural dependency status.

**11.2 — Threshold change log:**
Recommended: publish threshold/SOP modifications within a defined number of days of change, with justification and impact analysis (R08). Days: *(not committed)*.

**11.3 — Interpretation change log:**
Recommended: log reinterpretations affecting enforcement scope in a publicly auditable log (R16).

**11.4 — Renewal process visibility:**
- [ ] Committed

Not an authority commitment; left unmarked (R37).

**11.5 — Stop event log:**
- [ ] Acknowledged

Registry-side commitment; not asserted on the authority's behalf in a third-party record.

*Rules addressed: R08, R16, R17, R37, R38, R75.*

---

## SECTION 12 — Honesty assertions

> Third-party (`PUBLIC SOURCES ONLY`) record. Per the framework's filer convention, all five assertions are **first-person commitments only the authority filing about itself can make**. A third party does not assert them on the authority's behalf, so all five boxes are left unchecked and the corresponding YAML flags are `false`.

**12.1 — Disclosure completeness assertion:**
- [ ] Asserted

**12.2 — Update obligation:**
- [ ] Committed

**12.3 — Discoverability acknowledgment:**
- [ ] Acknowledged

**12.4 — Burden of proof acknowledgment:**
- [ ] Acknowledged

**12.5 — Anti-weaponization acknowledgment:**
- [ ] Acknowledged

*Rules addressed: R53, R69, R75.*

---

## SECTION 13 — Submitter

> Registry metadata; not part of the published Mechanism Record body. Only "Registered by [filer]" would appear in the public record.

```
Submitted by (full name):       [Registry custodian / third-party filer — per filer]
Role / position / relationship: Third-party structural analysis; no affiliation with the Shaker Heights Fire Department or the City of Shaker Heights
Record authored by:             Claude (AI) — produced from public sources (produced_by: ai)
Date:                           2026-06-10
Contact for follow-up:          UNKNOWN (supplied by filer at submission)
```

---

> ## ▣ PUBLIC SOURCES ONLY
> Produced by an AI from public sources as of 2026-06-10; not confirmed by the Shaker Heights Fire Department. Harm thresholds (§4) and stop paths (§5) are analyst reconstructions, not authority commitments. `UNKNOWN` marks gaps in public sources. If the authority files corrections, this record is updated in place (mechanism_id and filename unchanged; `filed_by` → `authority`, `status` → `ACTIVE`, banner removed).

*Mechanism Record produced under the Bounded Power Framework. The registry custodian assigns the permanent sequence number at filing; this record was prepared with custodian-supplied number 0008.*
