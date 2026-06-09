---
mechanism_id: SCBP-REG-0012
mechanism_name: "Laurel School"
authority_acronym: "Laurel"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - education
authority_classification: both
country: US
region: OH
subregion: "Cuyahoga County (Lyman Campus) and Geauga County (Butler Campus)"
primary_postal_code: 44122
primary_address: "1 Lyman Circle, Shaker Heights, OH 44122 (Lyman Campus); 7420 Fairmount Road, Russell Township / Novelty, OH 44072 (Butler Campus)"
primary_url: "https://www.laurelschool.org"
tax_id: "UNKNOWN"
registered_date: 2026-05-25
snapshot_date: 2026-05-25
last_reviewed_date: 2026-05-25
record_version: v1
authorization_date: UNKNOWN
expiration_date: UNKNOWN
renewal_interval_years: 7
funding_types:
  - self_funded_fee_for_service
  - private_nonprofit
  - voluntary_contributions
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - students
  - children
  - employees
  - customers
affected_population_estimate: 750
non_consenting_population_estimate: 575
entity_size: small
geographic_specificity: multi_county
geographic_reach: "Two campuses in Northeast Ohio: the Lyman Campus in Shaker Heights (Cuyahoga County) and the Butler Campus in Russell Township / Novelty (Geauga County), plus school-sponsored activities and transportation between them."
aggregate_threshold_count: 5
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - bodily_harm
  - agency_impairment
  - communicative_suppression
  - informational_sovereignty
algorithmic_decision_systems_used: unknown_or_partial
dependency_count_type1: 3
dependency_count_type2: 5
dependency_count_type3: 2
capture_risk_identified: false
disclosure_completeness_assertion: false
update_obligation_committed: false
discoverability_acknowledged: false
burden_of_proof_acknowledged: false
anti_weaponization_acknowledged: false
---

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by an AI from publicly available information and has **not** been confirmed by Laurel School. Every threshold, stop path, exclusion, and commitment below is a third-party reconstruction, not a declaration the authority has made about itself. Items marked `ANNOTATION` flag reconstruction or judgment calls a reviewer should resolve. If Laurel School files corrections, this record is updated in place and the banner is removed.

---

# Mechanism Record — Laurel School

*Bounded Power Framework Registration Form (v1.0). Reproduced in full; field structure preserved.*

---

## SECTION 1 — What is this authority?

```
1.1 — Mechanism name (the public identifier, not the legal name):
      Laurel School (founded 1896 as "Miss Prentiss' School"; incorporated 1899 as the
      Wade Park Home School for Girls; renamed Laurel Institute 1899 and later Laurel School).

1.2 — Functional description:
      Laurel School is a private, all-girls, college-preparatory independent day school
      (Kindergarten through Grade 12) with a coeducational Early Childhood program
      (ages 18 months to 5 years), operating on two campuses in Northeast Ohio.

      Within the bounds of enrollment, the school makes binding decisions over enrolled
      minors and over its employees. Specifically, it can:
      - admit, deny admission to, and condition continued enrollment of students;
      - set and enforce a conduct code during school hours and at school-sponsored
        activities; impose discipline up to and including suspension and dismissal
        (expulsion) or non-renewal of enrollment;
      - assign grades, determine credit, decide promotion and retention, and award or
        withhold the diploma;
      - create, retain, correct, release, or decline to release a student's academic
        record, transcript, disciplinary record, and college recommendations;
      - as employer, hire, supervise, discipline, and terminate faculty and staff
        (at-will under Ohio law, subject to statutory anti-discrimination protections);
      - require payment of contractually-owed tuition and pursue unpaid balances through
        ordinary civil collection.

      It does not exercise governmental coercion: it cannot detain, arrest, fine in the
      governmental sense, use corporal punishment, or compel a family that chooses to
      withdraw. Its most durable lever over an individual is control of the academic
      record and credential (see §3.2, §4.6).

1.3 — Authority classification:
     [X] Direct — issues binding directives over enrolled students (discipline, grading,
         promotion, conduct) and over employees (employment decisions).
     [X] Indirect — describe the form of indirect influence: transcripts, grades,
         disciplinary records, and recommendations materially shape college-admission and
         downstream-opportunity decisions made by other institutions (see §3.5).
     [X] Both

     ANNOTATION: Substantive answer is "both"; YAML authority_classification is therefore "both."

1.4 — Domain (select primary; mark others if applicable):
     [ ] Government
     [ ] Economic
     [ ] Technology
     [ ] Infrastructure
     [ ] Data / Information
     [X] Education   (primary)
     [ ] Healthcare
     [ ] Cultural / Religious
     [ ] Voluntary association
     [ ] Other (describe):

1.5 — Statutory or constitutional basis (the upstream authority/authorities
      under which this mechanism operates — if any):
      Laurel operates under several overlapping frameworks rather than a single statute:
      - Ohio nonprofit corporation status (Ohio Secretary of State); governed by its
        Board of Trustees under the corporation's charter and bylaws.
      - Ohio "chartered nonpublic school" recognition (Ohio Department of Education and
        Workforce), which conditions operating status on compliance with state minimum
        standards (health, safety, instruction, reporting).
      - ISACS accreditation (Independent Schools Association of the Central States).
      - Athletic participation governed by the Ohio High School Athletic Association
        (OHSAA).
      ANNOTATION: Exact incorporation instrument and current charter cycle dates were not
      confirmed from public sources; mapped from the school's recognized status.
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): Laurel School public materials (founded 1896 by Jennie Prentiss; all-girls K-12 plus coed Early Childhood; two campuses, Shaker Heights and Novelty); ISACS accreditation; Ohio chartered-nonpublic-school recognition (Ohio Department of Education and Workforce); OHSAA; Ohio nonprofit corporation status.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Founding, two-campus structure, and accreditation/recognition verified against the school's public materials and ISACS; the "both" classification reflects direct authority over students/employees plus indirect influence via transcripts/recommendations that shape college admission (R58). The exact incorporation instrument and charter-cycle dates were not confirmed from public sources. (Sources are the school's public materials, ISACS accreditation, Ohio chartered-nonpublic recognition, and IRS filings; enrollment verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify Laurel direct-only; the record keeps "both" because credential/transcript outputs are operationalized by other institutions.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [ ] General public (no opt-in required to be affected)
     [ ] Residents of defined geographic area (specify):
     [X] Customers / voluntary service users — tuition-paying families (the contracting party).
     [ ] Members (voluntary affiliation)
     [X] Employees / workers — faculty and staff across two campuses.
     [X] Students / educational participants — enrolled girls, K–12, plus EC participants.
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [ ] Criminal justice involved individuals
     [X] Children / minors — substantially the entire K–12 student body, plus EC children.
     [ ] Vulnerable populations (specify):
     [ ] Future generations (long-duration environmental or financial impact)
     [ ] Non-consenting third parties (describe):

2.2 — Approximate number of people directly affected:
     ~575 enrolled students (578 reported for 2023–2024, including the Early Childhood
     program; other public listings report 446–540 depending on year and whether EC is
     counted), plus an estimated ~150–200 faculty and staff. Total directly subject to the
     school's authority: ~750. Approximately ~400 tuition-paying households form the
     voluntary contracting population.
     ANNOTATION: Enrollment and staff figures are from public listings (Wikipedia/NCES,
     U.S. News, Niche, NAIS search postings); staff count is estimated from the reported
     6:1–7:1 student-teacher ratio and is not a published figure.

2.3 — Of the affected population, what number/proportion are
      non-consenting:
      ~575 — i.e., the enrolled minor students. Under the framework's test ("can they
      meaningfully leave," not "did they sign up"), the students are treated as
      non-consenting: a parent or guardian, not the student, entered the relationship, and
      a minor can neither consent to nor unilaterally exit the school's authority. Mid-year
      exit also carries real switching costs (paid tuition, academic continuity, social
      disruption). Tuition-paying families are the voluntary population and are not counted
      here.
      ANNOTATION: This is the §2.3 calibration the bundle flags for membership/embedded
      populations. Non-consenting population is <1,000, which sets the §10.7 band (3–10
      triggers / 90 days per SCBP-09 §II).

2.4 — Vulnerable population specifics:
      [X] Children (under age of majority) — substantially the entire student body.
          Protective measures evident from public sources / applicable law: Ohio mandatory
          reporting of suspected child abuse or neglect (R.C. 2151.421) binds school
          personnel; ISACS accreditation and Ohio chartered-nonpublic standards include
          health-and-safety requirements; the school publishes safety and privacy policies.
      [ ] Patients during medical care
      [ ] Detained or confined persons
      [X] Persons in coercive economic relationships — employees, for whom the school is
          the employer (at-will under Ohio law, subject to anti-discrimination statutes).
      [ ] Persons unable to advocate for themselves due to disability, incapacity,
          or circumstance
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): School public materials (enrollment ~578, 2023-24; faculty/staff; tuition-paying families); the K-12 student body is substantially minors.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: ~750 affected approximates students plus faculty/staff plus contracting families; ~575 non-consenting approximates the enrolled student body (minors who did not choose enrollment), mapping to the verified ~578 enrollment. Families contract voluntarily; minors do not. §II band. (Sources are the school's public materials, ISACS accreditation, Ohio chartered-nonpublic recognition, and IRS filings; enrollment verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): Counting only students yields ~578; counting the full community is larger, both within the §II band.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      Geographic specificity (select one):
      [ ] Single municipality (specify):
      [ ] Multi-municipality (specify each):
      [ ] Single county/parish:
      [X] Multi-county (specify each): Cuyahoga County — Lyman Campus, 1 Lyman Circle,
          Shaker Heights, OH 44122 (~11 acres); and Geauga County — Butler Campus,
          7420 Fairmount Road, Russell Township / Novelty, OH 44072 (~140–150 acres,
          opened 2002), plus transportation and school-sponsored activities between them.
      [ ] Single state/province:
      [ ] Multi-state/multi-province (specify):
      [ ] Single nation (specify):
      [ ] Multi-national (specify):
      [ ] Global, with acknowledgment of jurisdictional limits

3.2 — Coercive ceiling:
      The strongest actions available to the authority, with bounds:
      - Over students: dismissal/expulsion or non-renewal of enrollment; suspension
        (duration set by school policy); determination of grades, credit, promotion, and
        award or withholding of the diploma; creation, retention, correction, release, or
        non-release of the academic record, transcript, disciplinary record, and
        recommendations.
      - Over employees: termination of employment (at-will, Ohio), subject to statutory
        anti-discrimination protections and any individual contract terms.
      - Financial: civil collection of contractually-owed tuition; withholding of records
        or transcripts for unpaid balances (a real coercive lever, bounded by the school's
        own policy and applicable consumer law).
      The authority CANNOT detain, arrest, fine in the governmental sense, use corporal
      punishment, or compel attendance against a family's decision to withdraw.
      ANNOTATION: Reconstructed from the school's status as a private entity; the school
      has not published a single "coercive ceiling" statement. The most durable lever over
      an individual is control of the credential and record (see §4.6).

3.3 — Resource ceiling:
      Maximum operating budget: UNKNOWN.
        ASSUMPTION: As a ~575-student independent school with net tuition plus endowment
        draw and gifts, the operating budget is plausibly in the low tens of millions USD;
        no published figure was located. The school files an IRS Form 990 (public) from
        which an exact figure could be obtained.
      Maximum staff (FTE): ~150–200 (estimated; faculty ~85–95 implied by the reported
        6:1–7:1 ratio).
      Maximum data systems and data volume: UNKNOWN specifics; presumed standard
        independent-school stack (student information system, learning management system,
        admissions/enrollment-management software, financial systems).
      ANNOTATION: Per SCBP-09 §IX-E Dimension 1, a bounded resource ceiling is met here via
      enrollment capacity (~575 students, two campuses) and staffing (~150–200 FTE); budget
      is the missing precise figure and is obtainable from the public Form 990.

3.4 — Explicit exclusions — what this authority may NOT do:
      ANNOTATION: A third party cannot bind the authority; the following reconstruct the
      outer bounds implied by Laurel's status and applicable law. They are candidates the
      authority would confirm, narrow, or expand on a self-filing.
      [X] Geographic exclusions: authority does not extend beyond the two campuses,
          school transportation, and school-sponsored activities; no general authority over
          students' off-campus private conduct except where a published conduct code ties
          to school activities.
      [X] Action exclusions: may not detain, arrest, fine (governmental sense), use
          corporal punishment, or physically compel; is not a law-enforcement authority.
      [X] Data exclusions: candidate — collection, retention, and sharing of student and
          family data are governed by the school's published privacy policy and applicable
          law; specific category-level limits were not located in public sources (UNKNOWN).
      [X] Procedural exclusions: candidate — disciplinary and grievance procedures are set
          by school policy; the specific committed process was not located in public
          sources (UNKNOWN).
      [ ] Temporal exclusions:
      [X] Other exclusions: does not confer post-secondary degrees; is a day school (the
          residential dormitory closed in the 1970s), so it asserts no custodial overnight
          authority except during supervised, time-bounded school programs.

3.5 — Indirect influence boundaries:
      Outputs that materially influence decisions made by others:
      - Transcripts and grades — used by colleges, universities, and scholarship bodies in
        admission and award decisions.
      - College recommendations and the school's standing/profile — shape how a given
        applicant is read by admissions offices.
      - Disciplinary records — may be requested by transfer schools or colleges and can
        shape an admission or transfer decision.
      The substantive indirect channel is the credential-and-record pathway: decisions the
      school records about a student propagate into institutions the school does not control.

3.6 — Anti-proxy declaration:
      ANNOTATION: No public evidence that the school uses proxies or statistical substitutes
      to achieve effects it cannot directly produce. Not reconstructable from public sources;
      marked UNKNOWN pending a self-filing.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): School enrollment contract and conduct code; Ohio at-will employment law and anti-discrimination statutes; ordinary civil collection for unpaid tuition.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Coercive ceiling = admission/enrollment decisions, discipline up to dismissal/non-renewal, control of grades/credit/diploma, control of records/transcripts, employment actions, and civil collection of tuition; it holds no governmental coercive power (no detention, governmental fine, corporal punishment, or compelled enrollment). The most durable lever is control of the academic record/credential. (Sources are the school's public materials, ISACS accreditation, Ohio chartered-nonpublic recognition, and IRS filings; enrollment verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat credential control as a heavier lever than discipline; the record records both at §3.2/§4.6.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION (whole section): In a `third_party` record, every threshold below is a
> reconstructed candidate, not a value the authority has declared. They are written as
> measurable conditions so a self-filing can adopt, revise, or replace them. Thresholds
> target *excess* harm beyond the normal, expected incidents of operating a school, per the
> bundle's authorized-harm note.

```
4.1 — Bodily harm threshold:
      Candidate threshold: athletic injury or concussion incidence, transportation-related
      injury (inter-campus and field-trip travel), or outdoor-program incident rate at the
      Butler Campus exceeding peer benchmarks for comparable ISACS / National Coalition of
      Girls' Schools day schools over a rolling 12-month period; OR any serious injury
      attributable to inadequate supervision, facility condition, or failure to follow a
      published safety protocol.
      [ ] Not applicable — justification:
      ANNOTATION: Bodily-harm pathways are real for this authority (OHSAA athletics, a
      150-acre experiential campus, inter-campus transportation). "Not applicable" would be
      inaccurate. The threshold targets excess/preventable harm, not ordinary athletic risk.

4.2 — Agency impairment threshold:
      Candidate threshold: any disciplinary action carrying lasting consequence (dismissal,
      non-renewal, or a recorded disciplinary finding) imposed without a documented,
      consistently-applied process and a route to respond or appeal; OR denial of a
      student's or family's access to that student's own records or to a grievance process.
      [ ] Not applicable — justification:

4.3 — Ecological damage threshold:
      [X] Not applicable — justification: The authority's function is education on two
          campuses; it does not conduct industrial or land-disturbing operations. The Butler
          Campus is managed as conservation and outdoor-education land. Ordinary facilities
          impact is the normal cost of operation, not an excess-harm threshold. A
          stakeholder contesting this may file a Challenge under SCBP-08.

4.4 — Generational binding threshold:
      [X] Not applicable — justification: Enrollment is annual and contractual; the
          authority imposes no perpetual or non-revisable obligation on students or
          families that binds future generations.

4.5 — Communicative suppression threshold:
      Candidate threshold: non-disclosure to the affected community of material
      health-and-safety information the community needs to protect itself or its children
      (e.g., a known safety hazard or a substantiated pattern of misconduct), including
      where a settlement or agreement would suppress such disclosure.
      [ ] Not applicable — justification:

4.6 — Informational sovereignty threshold:
      Candidate threshold: indefinite retention or onward disclosure of a student's
      disciplinary record without a defined retention limit and a correction/expungement
      pathway; OR release of an individual student's records without authorization or a
      lawful basis.
      [ ] Not applicable — justification:

4.7 — Additional harm thresholds (any harm category not covered above):
      Category name: Child-safety / mandated-reporting failure.
      Threshold: any failure by school personnel to make a required report of suspected
      child abuse or neglect under Ohio R.C. 2151.421, or any practice that discourages,
      delays, or routes around such a report.
      ANNOTATION: For any authority serving minors this is the highest-priority
      harm-prevention threshold; it is grounded in standing Ohio law, not reconstructed
      from the school's own commitments.

4.8 — Threshold change-log commitment:
      [ ] Yes — committed
      [ ] Cannot commit — explain:
      ANNOTATION: Left unmarked. The R08 change-log commitment can only be made by the
      authority filing about itself; a third party cannot assert it on Laurel's behalf.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — The State of Ohio — Department of Education and Workforce (chartered-nonpublic-school…; ISACS (Independent Schools Association of the Central States), the school's accreditor; County child-protection authorities (Cuyahoga County Division of Children and Family…, confirm none rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — The State of Ohio — Department of Education and Workforce (chartered-nonpublic-school…; ISACS (Independent Schools Association of the Central States), the school's accreditor; County child-protection authorities (Cuyahoga County Division of Children and Family…, confirm none rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — The State of Ohio — Department of Education and Workforce (chartered-nonpublic-school…; ISACS (Independent Schools Association of the Central States), the school's accreditor; County child-protection authorities (Cuyahoga County Division of Children and Family…, confirm none rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — The State of Ohio — Department of Education and Workforce (chartered-nonpublic-school…; ISACS (Independent Schools Association of the Central States), the school's accreditor; County child-protection authorities (Cuyahoga County Division of Children and Family…, confirm none rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] Could affect — pathway: communicative-suppression pathway declared in §4.5; safeguard: independent stop paths declared in §5 — The State of Ohio — Department of Education and Workforce (chartered-nonpublic-school…; ISACS (Independent Schools Association of the Central States), the school's accreditor; County child-protection authorities (Cuyahoga County Division of Children and Family…, confirm none rely on an emergency/necessity exception (R83).
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: indefinite retention or classification of individuals with no built-in exit; safeguard: independent stop paths declared in §5 — The State of Ohio — Department of Education and Workforce (chartered-nonpublic-school…; ISACS (Independent Schools Association of the Central States), the school's accreditor; County child-protection authorities (Cuyahoga County Division of Children and Family…; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 ecological not applicable and §4.4 generational binding not applicable; no irreversible ecological or generational pathway.

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint).*

---

### Evidence Basis — Section 4

```text
Source(s): School discipline and records policies; ISACS standards; Ohio mandatory-reporter law (standing law, not reconstructed); athletic and transportation safety (two-campus busing); Ohio chartered-nonpublic minimum standards.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates - bodily (athletic-injury/concussion and transportation benchmarks), agency-impairment (discipline without a consistent process/appeal or denial of record access), and informational sovereignty (indefinite disciplinary-record retention or unauthorized release) - except the mandatory-reporter threshold, which is grounded in standing Ohio law. Private K-12 schools are generally not FERPA-bound, so record handling is framed against the school's own policy and state standards, not a FERPA obligation. (Sources are the school's public materials, ISACS accreditation, Ohio chartered-nonpublic recognition, and IRS filings; enrollment verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat record handling under the school's policy as sufficient; the record frames retention/appeal gaps as candidate triggers.
```

---

## SECTION 5 — What stops it?

> ANNOTATION (whole section): Stop paths are reconstructed from public structure. Per the
> bundle's calibration note, the stop paths available against a private school are weaker
> and slower than those against a government authority; that is stated honestly rather than
> overclaimed.

```
STOP PATH 1
  Who can activate it: The State of Ohio — Department of Education and Workforce
    (chartered-nonpublic-school recognition) and state/local health, fire, and building
    authorities.
  Trigger condition: Both — threshold-based (failed inspection, non-compliance with
    minimum standards) and judgment-based (regulatory finding).
  What "stopped" means specifically: loss or suspension of chartered-nonpublic status and
    of the standing it confers; orders to remediate or close specific facilities/operations.
  Independence justification: A government body outside the school's governance and funding;
    it does not require the school's cooperation to act.
  Post-stop review process and timeline: governed by the relevant agency's administrative
    process; UNKNOWN specifics.

STOP PATH 2
  Who can activate it: ISACS (Independent Schools Association of the Central States), the
    school's accreditor.
  Trigger condition: Judgment-based — adverse findings on reaccreditation review or for
    cause.
  What "stopped" means specifically: probation or withdrawal of accreditation, which
    jeopardizes standing, peer-association memberships (NAIS, OAIS), and college-matriculation
    standing — substantial pressure though not an immediate operational halt.
  Independence justification: A separate accrediting organization, structurally independent
    of the school's board and budget.
  Post-stop review process and timeline: ISACS accreditation/probation procedures;
    typical cycle ~7 years with interim reporting. UNKNOWN specifics.

STOP PATH 3
  Who can activate it: County child-protection authorities (Cuyahoga County Division of
    Children and Family Services; Geauga County Job and Family Services) and law
    enforcement, plus the civil courts.
  Trigger condition: Both — statutory (mandatory-report-triggered investigation under
    R.C. 2151.421) and judgment-based (civil claim for injunctive relief or damages).
  What "stopped" means specifically: investigation and, where warranted, intervention,
    referral, or a court order enjoining specific conduct or compelling remediation;
    permanent record of any adjudicated finding.
  Independence justification: Government agencies and the judiciary; they act regardless of
    the school's cooperation and sit entirely outside its governance.
  Post-stop review process and timeline: agency investigation timelines and ordinary civil
    litigation timelines; UNKNOWN specifics.

  Supplementary (noted, not counted toward the three): (a) the Board of Trustees may
  replace the Head of School or change policy — internal governance, limited independence,
  flagged because it sits at the top of the authority rather than outside it; (b) collective
  market exit by tuition-paying families — a real but diffuse and slow check, given the
  school's full dependence on voluntary enrollment.

5.4 — Penalty for activating stop:
      [ ] Confirmed — no penalty applies
      [ ] Exception claimed — describe specifically:
      ANNOTATION: A third party cannot confirm the authority's no-penalty commitment for
      good-faith stop activation (R15/R33). For the government and child-protection paths,
      retaliation against a reporter is independently prohibited by Ohio law.

5.5 — Stop-path independence verification:
      [X] Yes — Stop Paths 1, 2, and 3 can each be activated without the school's
          cooperation, because each rests in a body external to the school (state agency,
          independent accreditor, courts/child-protection agencies).
      [ ] No — this is a structural finding; explain remediation plan:

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged
      ANNOTATION: This is the authority's acknowledgment to make; left unmarked in a
      third-party record.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): Ohio Department of Education and Workforce (chartered-nonpublic status - a government body outside the school's governance and funding); ISACS accreditation review; the courts (contract, employment, tort); the Board of Trustees.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the state's chartered-nonpublic recognition (suspendable for non-compliance), ISACS accreditation review, the courts, and trustee governance; the first two are independent of school management. (Sources are the school's public materials, ISACS accreditation, Ohio chartered-nonpublic recognition, and IRS filings; enrollment verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note accreditation/recognition rarely intervene in individual disciplinary cases; the record distinguishes systemic from case-level stops.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under this authority):
      Reconstructed categories (specific vendors UNKNOWN); compensation structure presumed
      flat-fee/contract unless noted:
      1. Student transportation (inter-campus and field-trip travel) — acts under the
         school's authority for student safety in transit.  [X] Flat fee per action / contract (presumed)
      2. Food service — operates on campus under the school's authority.  [X] Other — service contract (presumed)
      3. Before/after-care and enrichment / outdoor-program providers — supervise minors
         under the school's authority.  [X] Other — service contract (presumed)
      ANNOTATION: Whether any of these is operated in-house vs. contracted, and the exact
      compensation structures, were not confirmed from public sources. No revenue-share or
      outcome-tied structure is evident.

6.2 — Type 2 dependencies (independent authorities with a structural relationship):
      1. Ohio Department of Education and Workforce — upstream (charter recognition).
      2. ISACS — upstream (accreditation).
      3. OHSAA — upstream (athletic eligibility and competition rules).
      4. NAIS / OAIS / Cleveland Council of Independent Schools — peer/membership bodies.
      5. Colleges, universities, and testing organizations — downstream recipients of the
         school's transcripts and recommendations.

6.3 — Type 3 dependencies (infrastructure whose failure would compromise stop paths or
      auditability):
      1. Student records / student-information system — if records cannot be produced or
         exported, the school cannot demonstrate compliance to an accreditor or regulator,
         compromising Stop Paths 1 and 2 and the audit interfaces in §8.
      2. Financial/accounting records system underlying the public Form 990 — if unavailable,
         the principal external financial-transparency channel (§8.3) is compromised.

6.4 — Capture risk identification:
      [X] No
      [ ] Yes — identify and describe the structural risk:
      ANNOTATION: No single funder, vendor, or partner providing >33% of operating support,
      controlling critical data, or supplying 90-day-irreplaceable infrastructure was
      identifiable from public sources. Note separately: the school's overall dependence on
      tuition revenue (collectively the majority of operating funds, but spread across ~400
      families, not a single source) is recorded as a reversibility/entrenchment factor in
      §6.5 and §9, not as single-source capture.

6.5 — Reversibility-affecting dependencies:
      Tuition-revenue dependence (a mid-year wind-down would disrupt enrolled families);
      two-campus real estate and any donor-restricted endowment funds; employment contracts;
      and students' mid-cycle academic continuity. Each makes an abrupt dismantling harder
      than the §9.1 estimate and shapes the staged process in §9.2.

6.6 — Coordination disclosures:
      Membership in OAIS, the Cleveland Council of Independent Schools, NAIS, and the
      National Coalition of Girls' Schools involves coordination and shared standards, but
      these do not function as a single shared-authority system over students (R55/R59);
      each member school retains independent authority.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: A third party cannot assert dependency-disclosure completeness on the
      authority's behalf; left unmarked.

6.8 — External authority operationalization (R72):
      - External authority: OHSAA. What they decide: student athletic eligibility and
        competition rules. How operationalized: the school applies OHSAA eligibility
        determinations to its own students. Can the affected party distinguish? Partially —
        a student experiences the outcome through the school, though the rule source is OHSAA.
      - External authority: College Board / testing organizations and college admissions
        offices. What they decide: test administration/scoring and admission outcomes. How
        operationalized: the school administers/transmits results and records; the
        downstream decision is the college's. Can the affected party distinguish? Generally
        yes, though the school's records feed the external decision (see §3.5).
      ANNOTATION: Reconstructed; a self-filing should confirm the full §6.8 list.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): Tuition revenue and families (funding); the Board of Trustees (governance); ISACS/ODEW status; downstream colleges and employers that read transcripts/recommendations (R60).
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: tuition/enrollment (Type 1), trustee governance and accreditation/recognition status (Type 2), and the downstream institutions that operationalize the school's credential outputs (R60). (Sources are the school's public materials, ISACS accreditation, Ohio chartered-nonpublic recognition, and IRS filings; enrollment verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify the downstream colleges as effects rather than dependencies; the record records them as the indirect-authority channel.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      Reconstructed principal inputs that materially shape outcomes, with publication status
      (Aggregate / Individual / Methodology):
      - Admission inputs (assessment/testing, prior records, interview/observation).
        Aggregate: partial (some admissions statistics) / Individual: N (and appropriately
        so — minors) / Methodology: N.
      - Grades, credit, and promotion decisions. Aggregate: partial / Individual: N /
        Methodology: partial (curriculum/grading policy generally available to families).
      - Standardized test performance and college-matriculation outcomes. Aggregate: Y
        (matriculation lists / school profile commonly published) / Individual: N /
        Methodology: partial.
      - Disciplinary determinations. Aggregate: N / Individual: N / Methodology: UNKNOWN.
      - Variable-tuition / financial-aid determinations (family ability-to-pay). Aggregate:
        N / Individual: N / Methodology: partial (the school describes the variable-tuition
        approach publicly).
      ANNOTATION: Individual-level non-publication here is a legitimate privacy protection
      for minors, not an auditability failure; aggregate and methodology disclosure are the
      relevant R67 dimensions for this authority.

7.2 — Indirect signals:
      Admissions and retention judgment, family ability-to-pay (variable tuition), and donor
      relationships can informally influence outcomes; these are disclosed here as influencing
      factors even though they do not appear in formal published metrics.

7.3 — Algorithmic decision systems:
      [X] Yes — name the system, describe what decisions it influences, identify the
          vendor/source, and describe auditability provisions:
          Enrollment-management and learning-platform software are standard in the sector
          and likely in use; specific systems, the decisions they shape, vendors, and
          auditability provisions were not documented in public sources.
      [ ] No
      ANNOTATION: Marked Yes-with-UNKNOWN-specifics; YAML algorithmic_decision_systems_used
      is "unknown_or_partial."

7.4 — Outcome-versus-declaration check:
      [ ] Committed — describe process:
      [ ] Cannot commit — explain:
      ANNOTATION: The R79/R80 outcome-vs-declaration commitment is the authority's to make;
      left unmarked in a third-party record.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): School records (grades, transcripts, disciplinary findings, recommendations); the published policies/handbook; ISACS reporting; OHSAA eligibility.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping records are grades, transcripts, disciplinary findings, and recommendations; the methodology is the published academic/conduct policy. Records are private (not publicly posted), shared with the family and, on authorization, downstream institutions. (Sources are the school's public materials, ISACS accreditation, Ohio chartered-nonpublic recognition, and IRS filings; enrollment verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note record privacy limits external auditability (the §8 concern); the record treats the handbook/policy as the disclosed methodology.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      The principal external drift check is the ISACS reaccreditation cycle (~7 years, with
      interim reports), operated by the independent accreditor. Internally, the school's
      published strategic plan (2023–2028) and Board governance frame mission and scope.

8.2 — Capture risk monitoring:
      Board governance and the annual independent financial audit underlying the public IRS
      Form 990 are the standing capture/financial-concentration checks identifiable from
      public sources.

8.3 — Audit interfaces:
      - Published proactively: IRS Form 990 (annual, public); strategic plan; school profile
        and matriculation information; general policies on the school website.
      - Available on request: accreditation outcomes and certain compliance documentation
        (limited distribution).
      - Restricted: individual student records and disciplinary files (privacy of minors),
        personnel matters, and donor information — restrictions that are largely legitimate
        for an institution serving minors.

8.4 — Adversarial exposure (R81):
      An external party can evaluate the school's scope, finances (via Form 990), accreditation
      and charter standing, and broad outcomes without insider access. It generally cannot
      evaluate, from public sources alone, the school's internal disciplinary process,
      individual-case handling (appropriately restricted), detailed safety-incident data, or
      specific data-handling limits. These are the gaps; several reflect appropriate
      minor-privacy protection rather than avoidable opacity.

8.5 — Known structural failure modes:
      Failure modes documented across the independent-school sector (stated as sector risks,
      not as findings about Laurel): inadequate handling or non-disclosure of student-safety
      or misconduct allegations; governance influence concentrated in major donors;
      mission/scope drift; and financial distress driven by enrollment decline. R42 asks that
      such modes be documented; this is the third-party reconstruction of them.

8.6 — Trade-secret / confidentiality declarations:
      - Restricted categories: individual student and family records; personnel matters;
        donor information.
      - Source of restriction: student-privacy norms and law; ordinary employment/donor
        confidentiality.
      - Auditability mitigation: aggregate disclosure (Form 990, accreditation standing,
        matriculation/profile data) and independent audit.
      - R67 floor commitment: the aggregate and methodology disclosures above support a
        baseline evaluation of scope, finances, and standing; individual-record restriction
        does not eliminate the floor because evaluation does not require individual data.
      ANNOTATION: Reconstructed; a self-filing would state the authority's own R67 commitment.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): ISACS accreditation (periodic external review); Ohio Department of Education and Workforce (chartered-nonpublic compliance); the courts; the Board of Trustees; family grievance processes.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from ISACS external review, state chartered-nonpublic compliance, the courts, trustee governance, and family grievance routes; there is no public regulator of day-to-day decisions as there is for public schools. (Sources are the school's public materials, ISACS accreditation, Ohio chartered-nonpublic recognition, and IRS filings; enrollment verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat ISACS accreditation as substantive oversight; the record distinguishes periodic accreditation from case-level review.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      ~365 days. Justification: an orderly wind-down of a K–12 school requires teaching out
      the current academic year and placing students before cessation; a one-academic-year
      horizon is the credible floor for ending without inflicting avoidable harm on enrolled
      minors mid-cycle.

9.2 — Dismantling process:
      Week 1: Board decision; notice to families, students, and staff; admissions paused.
      Months 1–3: arrange transfers and records transfer for affected students; begin
      unwinding vendor contracts; plan endowment and asset disposition under Ohio nonprofit
      dissolution law (including cy-près for donor-restricted funds).
      Months 3–9: teach out the academic year; place students; honor or settle employment
      obligations.
      Months 9–12: cease instruction; archive and transfer records to a designated custodian
      for ongoing transcript verification; dispose of real estate and remaining assets;
      file dissolution.

9.3 — Entrenchment factors:
      Two-campus real estate (~11 acres + ~140–150 acres); donor-restricted endowment funds
      (cy-près constraints); employment contracts; the 130-year alumnae network and
      institutional identity; and students' mid-cycle academic continuity. These extend
      timelines and constrain an abrupt shutdown.

9.4 — Data disposition:
      - Personal data: handled per privacy policy and law; minimized/destroyed where not
        required to be retained.
      - Institutional records: archived.
      - Derived outputs (transcripts, credentials): retained by a successor custodian for
        alumnae transcript verification (typically long-term/permanent for transcripts).
      - Audit logs: archived per retention policy.
      ANNOTATION: Specific retention schedules were not located in public sources.

9.5 — Downstream effect reversibility:
      Transcripts, diplomas, and recommendations already issued persist in colleges',
      employers', and graduates' hands by design; these are largely irreversible on
      termination, which is the intended durability of an academic credential rather than a
      remediable propagation (noted honestly under R63/R65).

9.6 — Replacement feasibility:
      Feasible without destabilizing services beyond the authority's scope. Displaced students
      could enroll in Shaker Heights public schools or other area independent schools
      (e.g., Hathaway Brown, Hawken, other ISACS members). The school is not critical
      infrastructure; its dissolution does not cascade beyond its own community (R51/R61).

9.7 — Reversibility verification:
      Not rehearsed. No public evidence of a shutdown simulation; the §9.1 figure is treated
      as estimated, not verified (R43).
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): Ohio nonprofit corporation law (the school exists as a chartered nonprofit governed by the Board of Trustees under charter/bylaws); no sunset; annually renewable enrollment.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The school does not "end" in the ordinary sense; it persists as a nonprofit corporation and would dissolve only by trustee/charter action under Ohio nonprofit law; enrollment is annually renewable, so an individual's relationship is not a permanent binding. (Sources are the school's public materials, ISACS accreditation, Ohio chartered-nonpublic recognition, and IRS filings; enrollment verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat closure/merger as the realistic institutional-ending lever, governed by the trustees and Ohio nonprofit law.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       No single governmental authorizer. Authority derives from: the school's Ohio nonprofit
       corporate charter (Ohio Secretary of State), held and exercised by its Board of
       Trustees; its chartered-nonpublic-school recognition (Ohio Department of Education and
       Workforce); and its ISACS accreditation.

10.2 — Date of current authorization:
       UNKNOWN (precise). Founded 1896; incorporated 1899. Chartered-nonpublic recognition
       and ISACS accreditation renew on their own cycles (see §10.3–§10.4).

10.3 — Authorization expiration date:
       UNKNOWN. The school's corporate existence is perpetual unless dissolved; the operative
       renewals are the ISACS reaccreditation cycle (~7 years) and Ohio chartered-nonpublic
       annual compliance.

10.4 — Renewal interval:
       7 years.
       ANNOTATION: Reconstructed by mapping the framework's renewal concept to the ~7-year
       ISACS reaccreditation cycle (the substantive periodic structural review). The Ohio
       charter compliance cycle is annual. 7 is within the SCBP-09 §V bound of 1–10 years.

10.5 — Renewal evidence declaration:
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: These are commitments the authority makes for itself; left unmarked in a
       third-party record. ISACS reaccreditation already requires evidence spanning several
       of these domains.

10.6 — Necessity-decay acknowledgment:
       [ ] Acknowledged
       ANNOTATION: Authority's acknowledgment to make; left unmarked.

10.7 — Aggregate trigger threshold:
       Number of triggers: 5
       Within window of: 90 days
       ANNOTATION: Non-consenting population (§2.3, ~575) is <1,000, so the SCBP-09 §II band
       is 3–10 triggers / 90 days. 5/90 is a mid-band candidate.

10.8 — Aggregate threshold justification:
       For a small authority acting upon a non-consenting minor population under ~1,000, a
       handful of independent triggers within a quarter is a credible signal of organized
       concern while staying above the floor that would generate constant noise. 5/90 sits
       between the band's floor (3) and ceiling (10).

10.9 — Response time window:
       30 days.

10.10 — Response window justification (required if longer than 30 days):
        Not applicable — 30 days is the SCBP-09 §III default.
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

```
11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly  [X] Annually  [ ] Other:
       ANNOTATION: Mapped to existing public outputs rather than a committed "citizen
       ledger." The authority files an annual IRS Form 990 (public) and publishes a school
       profile and matriculation information.
       Content commitments — the ledger will include:
       [X] Operating expenditures (high-level) — via the public Form 990.
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings)
       [ ] Structural dependency status (changes since last ledger)
       [ ] Other (specify): matriculation / school-profile data; strategic plan.

11.2 — Threshold change log:
       This authority commits to publishing all threshold modifications publicly within
       ____ days of change (per R08).
       ANNOTATION: No declared thresholds yet exist to log (this is a third-party
       reconstruction); commitment is the authority's to make.

11.3 — Interpretation change log:
       ANNOTATION: No public interpretation-change log identified; commitment is the
       authority's to make (R16).

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION: ISACS reaccreditation is conducted by an independent body (R37), but the
       public-visibility commitment is the authority's to make; left unmarked.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: Registry-side commitment; not asserted by a third party.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

> Filer note: This is a `third_party` (`PUBLIC SOURCES ONLY`) record. Per the bundle
> convention, all five boxes are left unchecked and the five YAML flags are `false` — these
> are first-person commitments only Laurel School can make about itself.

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
Submitted by (full name): [Registry custodian to complete — third-party filing]
Role / position within or relationship to the authority: Third party; no affiliation with
   Laurel School. Record content produced by an AI from publicly available information.
Date: 2026-05-25
Contact for follow-up (email or other): [Registry custodian to complete]
```

ANNOTATION: §13 retained as required (it is the most-skipped section). Public record shows
only "Registered by [authority name]"; this metadata is for registry follow-up.

---

> **PUBLIC SOURCES ONLY** — Produced by an AI from public information; not confirmed by
> Laurel School. Thresholds, stop paths, exclusions, and commitments above are third-party
> reconstructions. If Laurel School files corrections, this record is updated in place,
> `filed_by` flips to `authority`, `status` flips to `ACTIVE`, and this banner is removed.

*Registered under the Bounded Power Framework. Registration is not endorsement, certification, or validation.*
