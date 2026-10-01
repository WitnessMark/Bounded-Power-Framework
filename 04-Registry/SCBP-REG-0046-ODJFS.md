---
mechanism_id: SCBP-REG-0046
mechanism_name: "Ohio Department of Job and Family Services"
authority_acronym: "ODJFS"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - government
authority_classification: indirect
country: US
region: OH
subregion: not_applicable
primary_postal_code: 43215
primary_address: "30 East Broad Street, Columbus, OH 43215"
primary_url: "https://jfs.ohio.gov"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: 2000-07-01
expiration_date: UNKNOWN
renewal_interval_years: 2
funding_types:
  - state_government_mandatory
  - federal_government_discretionary
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - general_public
  - residents_of_geographic_area
  - vulnerable_populations
  - children
  - employees
  - non_consenting_third_parties
affected_population_estimate: 11800000
non_consenting_population_estimate: 3000000
entity_size: massive
geographic_specificity: single_state
geographic_reach: "The State of Ohio (all 88 counties), administered through 88 County Departments of Job and Family Services and Public Children Services Agencies under state supervision."
aggregate_threshold_count: 50
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - generational_binding
  - informational_sovereignty
  - bodily_harm_indirect
algorithmic_decision_systems_used: true
dependency_count_type1: 7
dependency_count_type2: 5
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
> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party from publicly available information and has **not** been confirmed by the authority it describes. Every harm threshold, stop path, dependency, and justification below is a reconstruction from public sources (`produced_by: ai`), not a commitment made by the Ohio Department of Job and Family Services. Authority-commitment fields (§4.8, §5.4, §5.6, §6.7, §7.4, §10.5, §10.6, §11.x, §12.x) are left unmarked because a third party cannot bind the authority; where a real-world analog exists, it is recorded as an observation.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

---

# Mechanism Record — Ohio Department of Job and Family Services

*Bounded Power Framework — Structural Disclosure Form (v1 structure; single-class record model)*

---

## SECTION 1 — What is this authority?

> *ANNOTATION (scoping): This record is scoped to the **Ohio Department of Job and Family Services (ODJFS) as a coordinating-layer authority** — the cabinet-level state department, classified `indirect` under §1.3 — and to its multiple program directorates as Type 1 operational extensions (§6.1). ODJFS administers several genuinely distinct coercive instruments, each with its own statutory basis, coercive ceiling, harm profile, and stop paths: (a) Supplemental Nutrition Assistance Program (SNAP / Food Assistance) eligibility and benefit administration; (b) Temporary Assistance for Needy Families / Ohio Works First (OWF) cash-assistance administration; (c) Unemployment Compensation determination and overpayment recovery; (d) Child Support Enforcement (income withholding, license suspension, contempt referral, federal tax offset); (e) Adult Protective Services oversight; (f) Child and Family Services oversight (state supervision of the 88 County Public Children Services Agencies that conduct child welfare investigations, removal recommendations, and foster-care placement); (g) Child Care licensing and subsidy administration; (h) Workforce development including OhioMeansJobs. A full per-program decomposition would yield separate Mechanism Records for at least Child Support Enforcement, Unemployment Compensation, Child Welfare Oversight, and SNAP/OWF administration; each warrants its own per-instrument record. The coordinating-layer reading is used here because (i) the input arrived as a single custodian filing-plan entry, (ii) the coordinating layer holds appointment, budget proposal, and rule-making authority over the directorates, and (iii) registry precedent (OHGOV, OHGA) scopes whole departments at the coordinating layer with directorates flagged as Type 1.*
>
> *ANNOTATION (Medicaid scope): ODJFS does not administer Ohio Medicaid. Medicaid was transferred to the **Ohio Department of Medicaid (ODM)** as a stand-alone cabinet agency in 2013 (Am. Sub. H.B. 59, ORC Chapter 5162). ODJFS continues to handle some integrated-eligibility intake at county JFS offices on behalf of ODM, but Medicaid program authority is not within ODJFS scope and is not bounded by this record. A separate Mechanism Record for ODM is appropriate if not already filed.*
>
> *ANNOTATION (entity attribution, R04): The subject is ODJFS, the cabinet-level state department headquartered in Columbus. It is distinct from (a) the 88 **County Departments of Job and Family Services (CDJFS)**, which are county-level entities that deliver many ODJFS-supervised programs at the local level under state supervision (this distinction is structurally material because CDJFS directors are county appointments, not state appointments, and the recent Athens County CDJFS criminal allegation involved a county-level director, not an ODJFS official); and (b) the 88 **Public Children Services Agencies (PCSAs)**, which conduct child welfare casework at the county level under state supervision. References to county-level conduct in this record are recorded as Type 1 (operationalized) or Type 2 (supervised but independent) dependencies, not as ODJFS's own acts.*

```
1.1 — Mechanism name (the public identifier, not the legal name):
      Ohio Department of Job and Family Services (ODJFS)

1.2 — Functional description:
      ODJFS is the cabinet-level administrative department of Ohio state
      government responsible for supervising and administering the state's
      public assistance, workforce development, unemployment compensation,
      child support, child welfare, child care licensing, and adult
      protective services programs. In plain functional terms, the
      department (or programs it supervises) can:
      - determine eligibility for and the amount of SNAP / Food
        Assistance, Ohio Works First (TANF) cash assistance, and certain
        publicly funded child-care subsidies, and reduce or terminate
        those benefits on a finding of fraud, overpayment, or
        non-cooperation;
      - determine eligibility for Unemployment Compensation, set the
        weekly benefit amount, and recoup overpayments through wage
        garnishment, state and federal tax intercept, and civil action;
      - establish, modify, and enforce child support orders, including
        through income withholding, intercept of state and federal tax
        refunds, suspension of professional and driver's licenses, lien
        on real property, denial or revocation of passports, and
        referral to contempt proceedings in domestic relations court;
      - supervise the 88 County PCSAs that investigate reports of child
        abuse or neglect, recommend removal of children from their homes
        through juvenile court, place children in foster care, license
        foster homes, and oversee adoption;
      - license child care providers, including center- and family-based
        providers, and revoke licenses for safety or regulatory
        violations;
      - operate Adult Protective Services oversight for vulnerable adults
        aged 60+ subject to abuse, neglect, or exploitation;
      - operate the OhioMeansJobs workforce-development system,
        including labor-market information and job-seeker / employer
        matching.
      ODJFS is a state agency of approximately $3.5 billion in annual
      expenditures with approximately 2,600 state employees, plus
      indirect supervisory reach over the staff of 88 county
      departments. The state-level figure does not include county-level
      JFS budgets.

1.3 — Authority classification:
     [ ] Direct
     [x] Indirect — describe the form of indirect influence:
         At the coordinating-layer scope adopted by this record, ODJFS
         exercises authority principally through (a) rule-making under
         the Ohio Revised Code and Ohio Administrative Code,
         (b) directives, audits, and corrective action toward the 88
         CDJFS and 88 PCSAs that deliver programs at the county level,
         (c) administration of unemployment compensation determinations
         and child support enforcement at the state level, and
         (d) submission of state plans to federal partners (USDA-FNS,
         HHS-ACF, DOL-ETA) under which federal funds flow. Coercive
         force experienced by Ohio residents (benefit termination,
         license suspension, child removal recommendation) is most often
         executed at the county level under state direction.
     [ ] Both
     ANNOTATION: Several directorates within ODJFS (e.g., Unemployment
     Compensation determinations, the Office of Child Support overpayment
     recoupment, state-level child-care licensing) operate as direct
     authorities exercising binding determinations against named
     individuals. A per-program decomposition would classify those
     directorates `direct` rather than `indirect`. The coordinating-layer
     scope adopted here yields `indirect` because the department-as-such
     directs and supervises rather than acting in the individual case.

1.4 — Domain (select primary; mark others if applicable):
     [x] Government   (primary; maps to YAML domain "government")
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
     [ ] Other (describe):
     ANNOTATION: The department's substantive activity reaches public
     assistance, employment, child welfare, and child care; "government"
     captures the coordinating-layer character. A per-program record
     for child welfare oversight would also engage "healthcare" and
     children-focused tagging.

1.5 — Statutory or constitutional basis:
      - Ohio Constitution, Article III (executive branch) and statutory
        creation of cabinet departments by the General Assembly.
      - Ohio Revised Code Chapter 5101 (Department of Job and Family
        Services — operations and supervisory authority over CDJFS and
        PCSAs).
      - ORC Chapter 5104 (child care licensing); ORC Chapter 5107 (Ohio
        Works First — TANF state program); ORC Chapter 5115 (Disability
        Financial Assistance); ORC Chapter 5113 (Food Assistance program
        administration); ORC Chapter 4141 (Unemployment Compensation);
        ORC Chapter 3107 (adoption); ORC Chapter 5119 / 5120 / 5121 (as
        applicable); ORC Chapter 5126 (county boards of developmental
        disabilities — coordination); ORC Chapter 3119 / 3121 / 3123
        (child support enforcement and arrears).
      - Ohio Administrative Code 5101 (rules implementing the above
        chapters).
      - Federal authorizing statutes administered through ODJFS state
        plans: Food and Nutrition Act of 2008 (SNAP); Title IV-A (TANF),
        Title IV-D (Child Support), Title IV-E (Foster Care and Adoption
        Assistance), Title IV-B (Child Welfare Services) of the Social
        Security Act; Social Security Act Title III and Federal
        Unemployment Tax Act (UC); Child Care and Development Block
        Grant Act; Workforce Innovation and Opportunity Act.
      ANNOTATION: ODJFS in its current configuration was established
      effective July 1, 2000 by consolidation of the Ohio Department of
      Human Services and the Ohio Bureau of Employment Services. The
      Medicaid program was operated through ODJFS until 2013, when it
      was transferred to the newly stand-alone Ohio Department of
      Medicaid (ORC Chapter 5162).
```

*Rules addressed: R04 (Authority Classification Stability), R55 (Fragmentation), R58 (Indirect Authority Recognition), R64 (External Circumvention).*

---

### Evidence Basis — Section 1

```text
Source(s): ODJFS's enabling framework as Ohio's cabinet department for public assistance and workforce programs - SNAP/Food Assistance and Ohio Works First (TANF) eligibility and termination; Unemployment Compensation (eligibility, weekly amount, overpayment recoupment via wage garnishment, tax intercept, civil action); IV-D child support (establish/modify/enforce orders; income withholding, tax-refund intercept, professional and driver's-license suspension, liens); adult protective services. Link: https://codes.ohio.gov/ohio-revised-code/section-121.02 — "The department of job and family services, which shall be administered by the director of job and family services"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and the "both" classification verified against the SNAP/UC/IV-D frameworks; direct = benefit determinations, garnishment, intercept, and license-suspension referrals, indirect = the county agencies it supervises (R58). UPDATE: since the record was drafted, Ohio's child welfare and publicly-funded child-care functions transferred to the new Department of Children & Youth (DCY, created in the FY24-25 budget; operational across the 2026-27 biennium), so the §1.2 references to "child welfare" and "child care licensing" now sit with DCY (warranting its own record); SNAP/TANF, child support, unemployment, and adult protective services remain with ODJFS (the Director). (Sources are ODJFS's statutory framework (SNAP/TANF, UC, and IV-D child support) and the 2023-24 reorganization record, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could split ODJFS into per-program records (UC vs SNAP vs IV-D), each with distinct coercion; the record keeps the department-level scope and points to the per-program detail.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [x] General public (no opt-in required to be affected)
         — anyone in Ohio may be made the subject of a child abuse /
           neglect report and resulting investigation; anyone receiving
           wages in Ohio may have income withheld pursuant to a child
           support order; any Ohio employer may be subject to UC
           contribution determinations.
     [x] Residents of defined geographic area (specify):
         — the State of Ohio, all 88 counties; SNAP and OWF eligibility
           is tied to Ohio residence; UC is tied to employment with an
           Ohio employer or work performed in Ohio.
     [ ] Customers / voluntary service users
     [ ] Members (voluntary affiliation)
     [x] Employees / workers
         — UC: workers laid off from Ohio employment; employers paying
           contributions; child support obligors subject to income
           withholding.
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [x] Regulated industry participants
         — licensed child care providers (centers, family providers, and
           in-home aides); foster-care providers; some Title IV-E
           contracted entities; UC-contributing Ohio employers.
     [ ] Criminal justice involved individuals
     [x] Children / minors
         — children subject to child abuse / neglect investigations,
           removal recommendations, foster care placement, and adoption
           proceedings; children eligible for Title IV-E foster care
           maintenance and adoption assistance.
     [x] Vulnerable populations (specify): families with minor children
         receiving TANF/OWF; persons with disabilities receiving
         Disability Financial Assistance; vulnerable adults aged 60+
         under APS; foster children; pregnant women receiving public
         assistance; persons facing UC overpayment recoupment or SNAP
         disqualification.
     [ ] Future generations
     [x] Non-consenting third parties (describe):
         — children in foster-care or adoption proceedings whose case
           records and outcomes are determined by adults; non-custodial
           parents subject to administrative child support determinations
           by IV-D agencies; persons named in APS reports; persons whose
           identity is disclosed in child support enforcement (e.g.,
           putative fathers in administrative paternity); persons
           subject to data-matching with the New Hires Directory, IRS,
           and other sources without independent notice.

2.2 — Approximate number of people directly affected:
      ASSUMPTION: order of magnitude up to ~11,800,000 (the entire Ohio
      population, used as the outer bound because any Ohio resident may
      become subject to ODJFS-supervised authority — e.g., the subject
      of a child welfare report or a UC determination — without prior
      opt-in). Active program rolls include: approximately 1.5 million
      Ohioans receiving SNAP benefits (typical recent annual figures);
      hundreds of thousands receiving OWF cash assistance, child care
      subsidies, or UC benefits in any given period; an active child
      support enforcement caseload of approximately 800,000; child
      welfare investigations on the order of 100,000+ per year. Precise
      current totals UNKNOWN at the level of this record; see ODJFS
      Annual Report and county data.

2.3 — Of the affected population, what number/proportion are non-consenting:
      ASSUMPTION: approximately 3,000,000. Reasoning: the populations
      with no meaningful exit option include (a) all children subject to
      Title IV-E foster care, Title IV-B services, or child welfare
      investigations (children cannot consent to or refuse); (b) all
      child support obligors subject to administrative income
      withholding and enforcement orders, including those who never
      had a court hearing or who lost contact with their case; (c) all
      vulnerable adults aged 60+ subject to APS investigation; (d) all
      Ohio workers subject to UC overpayment recoupment without
      independent administrative-due-process review; (e) members of
      households whose data is matched against federal datasets.
      The estimate places the authority in the 1,000,000–100,000,000
      band of SCBP-09 §II.

2.4 — Vulnerable population specifics:
      [x] Children (under age of majority)
          — child welfare investigation subjects; foster children;
            adoption-proceeding children; children of TANF/SNAP
            households.
      [ ] Patients during medical care
      [x] Detained or confined persons
          — children in residential treatment centers placed by PCSAs;
            adults under APS guardianship referrals.
      [x] Persons in coercive economic relationships
          — TANF / SNAP recipients facing work-requirement sanction;
            UC overpayment debtors with limited capacity to contest;
            child support obligors at risk of incarceration for
            non-payment via contempt referral; persons in arrears whose
            driver's license or professional license can be suspended.
      [x] Other (specify):
          — non-custodial parents subject to administrative paternity
            and support orders; immigrant families subject to public-
            charge consequences of program participation; persons with
            limited English proficiency or limited literacy facing
            recertification and overpayment notices.

2.5 — Indirect or downstream affected parties:
      - Children of families denied or terminated from SNAP/OWF
        (household-wide food and income effect);
      - Co-residents and family members of persons subject to child
        welfare investigation;
      - Persons whose data is shared with federal partners (USDA-FNS,
        HHS-ACF, DOL-ETA), state revenue agencies, and other states for
        interstate child support enforcement;
      - Employers whose UC contribution rate is affected by claims
        filed by former employees.

2.6 — Opt-out mechanism:
      - SNAP / OWF / child care subsidy: voluntary application; opt-out
        is closure of case. Recoupment of overpayments survives opt-out.
      - UC: claimant opts in by filing a claim; employers cannot opt out
        of contributions (mandatory under ORC 4141). Overpayment
        recoupment cannot be opted out of.
      - Child support enforcement: cannot be opted out of by either
        obligor or obligee once a child support order is established
        and assigned to a IV-D agency.
      - Child welfare: cannot be opted out of by the subject of a
        report or investigation.
      - APS: cannot be opted out of by the subject of a report or by
        family members.
      - Child care licensing: providers operating without a license can
        be subject to cease-and-desist orders.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): Benefit applicants and recipients, UC claimants, and child-support obligors and obligees statewide (millions across programs); the record's affected/non-consenting estimates. Link: https://codes.ohio.gov/ohio-revised-code/section-121.02 — "The department of job and family services, which shall be administered by the director of job and family services"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set spans benefit recipients, UC claimants, and child-support parties statewide; the figure anchors the §10.7 threshold range. (Sources are ODJFS's statutory framework (SNAP/TANF, UC, and IV-D child support) and the 2023-24 reorganization record, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could scope to a single program's caseload; the record uses the combined department reach.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      Geographic specificity (select one):
      [ ] Single municipality
      [ ] Multi-municipality
      [ ] Single county/parish
      [ ] Multi-county
      [x] Single state/province (specify): State of Ohio (all 88
          counties), administered through 88 CDJFS and 88 PCSAs under
          state supervision.
      [ ] Multi-state/multi-province
      [ ] Single nation
      [ ] Multi-national
      [ ] Global, with acknowledgment of jurisdictional limits

3.2 — Coercive ceiling:
      UNKNOWN at the coordinating-layer scope; see per-program records
      for instrument-specific ceilings. The following are illustrative
      of the ceilings exercised by the directorates supervised by
      ODJFS:
      - Child Support Enforcement: income withholding (cap per CCPA at
        50–65% of disposable earnings depending on family circumstance
        and arrearage); intercept of federal and state tax refunds;
        suspension of state-issued driver's licenses and recreational
        and professional licenses on referral; denial of passport at
        $2,500+ arrears under federal law; lien on real property; bench
        warrant referral via domestic relations court for contempt;
        referral for criminal non-support (felony) prosecution under
        ORC 2919.21 — incarceration outcome is a court determination,
        not ODJFS's direct ceiling.
      - Unemployment Compensation overpayment: recoupment via federal
        and state tax intercept (TOP / OASIS), wage garnishment,
        civil judgment, and disqualification from future benefits for
        fraud determinations.
      - SNAP / OWF eligibility: benefit termination, claim establishment,
        repayment via benefit allotment reduction, disqualification
        periods (12 months / 24 months / lifetime) for fraud findings
        under federal law.
      - Child Welfare oversight: under state supervision, PCSAs at the
        county level recommend removal of children to juvenile court;
        the removal order is the court's, not the agency's; ODJFS's
        coercive ceiling is supervisory (corrective action against a
        PCSA, including financial sanctions).
      - Child Care licensing: license revocation; civil monetary
        penalties; cease-and-desist orders.
      ANNOTATION: per the bundle's coordinating-layer rule (Step 1
      "hand off — do not fabricate"), §3.2 is recorded as UNKNOWN at
      the executive level with the per-instrument ceilings noted above
      as observations pending per-program decomposition records.

3.3 — Resource ceiling:
      Maximum operating budget:
      ASSUMPTION: approximately $3.5 billion annual expenditures
      (current LinkedIn / agency materials), a substantial portion of
      which is federal pass-through funding (TANF, SNAP federal share,
      Title IV-D, Title IV-E, UC trust fund administration, CCDBG, WIOA).
      The state General Revenue Fund share of ODJFS is a minority of
      the total; exact GRF share UNKNOWN at the level of this record;
      see Ohio biennial budget (HB 96 / 97 cycle as applicable).

      Maximum staff (FTE):
      ASSUMPTION: approximately 2,600 state-level employees (LinkedIn /
      agency materials). County-level FTE administered through CDJFS
      and PCSAs is in the thousands additional.

      Maximum data systems and data volume:
      - SACWIS (Statewide Automated Child Welfare Information System):
        statewide case management for PCSA child welfare work.
      - OWCMS (Ohio Works Comprehensive Management System) / SETS (Support
        Enforcement Tracking System): child support administrative case
        management.
      - OhioBenefits: integrated eligibility platform for SNAP, OWF,
        child care subsidy, and (jointly with ODM) Medicaid eligibility
        intake.
      - OhioMeansJobs platform for workforce services.
      - Unemployment Compensation modernized claim system (OJI / OhioJI
        — Ohio Job Insurance).
      - Data sharing with USDA-FNS (SNAP), HHS-ACF (TANF, IV-D, IV-E),
        DOL-ETA (UC), IRS (TOP and FIDM), and other states' IV-D
        agencies (OCSE Federal Parent Locator Service).

3.4 — Explicit exclusions — what this authority may NOT do:
      [x] Geographic exclusions:
          - May not act outside Ohio jurisdiction except through
            interstate cooperative arrangements (e.g., UIFSA for child
            support, interstate compacts for foster-care placements).
      [x] Action exclusions:
          - May not adjudicate criminal liability (referrals to county
            prosecutor for non-support fraud, SNAP fraud, and child
            welfare crimes are prosecutor decisions).
          - May not order custody of a child without juvenile court
            order; PCSAs recommend, the court decides.
          - May not assess a UC overpayment without an opportunity to
            request a hearing (ORC 4141.28).
          - May not impose SNAP Intentional Program Violation
            disqualifications without an administrative disqualification
            hearing or court adjudication under 7 C.F.R. § 273.16.
      [x] Data exclusions:
          - May not disclose SNAP household information except per
            7 U.S.C. § 2020(e)(8) and 7 C.F.R. § 272.1(c).
          - May not disclose UC information except per ORC 4141.21.
          - May not disclose IV-D records except for limited statutory
            purposes (45 C.F.R. § 303.21).
          - SACWIS / child welfare records are confidential under ORC
            2151.421 et seq.
      [x] Procedural exclusions:
          - May not deny benefits without notice and opportunity for
            hearing as required by federal regulation and Goldberg v.
            Kelly, 397 U.S. 254 (1970).
          - May not retaliate against a reporter of suspected child
            abuse or neglect (ORC 2151.421(M)).
      [x] Temporal exclusions:
          - Federal SNAP recertification timelines; UC base-period
            constraints; statute of limitations on overpayment
            collection (varies by program).
      [x] Other exclusions:
          - Cannot administer Medicaid; that authority belongs to ODM
            (see scoping annotation at §1).
          - Cannot adjudicate domestic-relations matters (divorce,
            custody outside child support enforcement); those are court
            matters.

3.5 — Indirect influence boundaries:
      Per §1.3 (indirect at coordinating-layer scope):
      - State rule-making under ORC and OAC binds CDJFS and PCSA
        operations and the experience of program participants statewide.
      - State directives, audit findings, and corrective-action plans
        affect county practice without the department itself acting on
        the individual case.
      - Data infrastructure (SACWIS, OhioBenefits, SETS) materially
        shapes case workflow at the county level: what fields are
        required, what computations are performed, what timelines
        trigger automatic actions.
      - Determinations made by state-level UC and child support
        directorates have direct binding effect on named individuals
        (this is the per-directorate "direct" character that the
        coordinating-layer scope abstracts away).

3.6 — Anti-proxy declaration:
      ASSUMPTION (third-party reconstruction):
      - The department may not use county-level CDJFS or PCSA action
        to achieve effects state law forbids it from directly imposing
        (R66, R74).
      - Outcome-tied or revenue-share contractor relationships in
        fraud investigations or collections are a structural risk; the
        OAG Office of Special Counsel and contracted private collectors
        for child support warrant disclosure in §6.1.
      - Data-matching with non-public sources to identify program
        non-cooperation must follow program-specific notice and
        contestability provisions; bypassing such provisions through
        algorithmic flagging would constitute proxy expansion.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): The SNAP/UC/IV-D statutory ceiling - determine and terminate benefits (SNAP/OWF) on fraud/overpayment/non-cooperation; set and recoup UC (garnishment, tax intercept, civil action); establish/modify/enforce child support (income withholding, refund intercept, license suspension, liens) - bounded by federal program rules and due-process notice/hearing; child-welfare and child-care licensing now sit with DCY. Link: https://codes.ohio.gov/ohio-revised-code/section-121.02 — "The department of job and family services, which shall be administered by the director of job and family services"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is direct economic coercion - benefit termination, garnishment, tax intercept, and license-suspension referral - bounded by federal program rules and due-process requirements, with child-welfare/child-care authority now transferred to DCY. (Sources are ODJFS's statutory framework (SNAP/TANF, UC, and IV-D child support) and the 2023-24 reorganization record, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could rank child-support license suspension (which can cost a person their livelihood) as the heaviest edge; the record records it within the IV-D ceiling.
```

---

## SECTION 4 — What harms can it cause?

```
4.1 — Bodily harm threshold:
      Threshold (measurable condition that triggers review):
      [x] Not applicable — justification: at the coordinating-layer
          scope, ODJFS does not directly inflict bodily harm. Indirect
          pathways (foster-care placement adverse outcomes, denial of
          food assistance correlating with health effects, deaths in
          child welfare cases) are recorded under §4.7
          (bodily_harm_indirect) and as known structural failure modes
          in §8.5. Per-program records (notably child welfare oversight)
          may need to declare bodily-harm thresholds directly.

4.2 — Agency impairment threshold:
      (Restrictions on someone's ability to communicate, participate
      in governance, access correction processes, or exercise rights)
      Threshold:
      ASSUMPTION (third-party candidate threshold):
      - A rolling 12-month period in which more than 5% of Notice of
        Overpayment determinations (UC, SNAP, OWF combined) are
        reversed on first-level appeal, indicating systemic
        agency-impairment risk to recipients.
      - Any pattern in which more than 5% of license suspensions
        (driver's, professional) under child support enforcement are
        rescinded as erroneously issued within 90 days.
      - Any administrative action taken without statutorily required
        notice (federal SNAP regulations, state UC regulations, IV-D
        regulations).
      [ ] Not applicable

4.3 — Ecological damage threshold:
      Reversible sub-threshold cost:
      [x] Not applicable — justification: the department's authority
          does not authorize or conduct activity with ecological-damage
          pathways. Office operations have ordinary commercial
          environmental footprints; no pathway to ecological floor.

      Irreversible ecological floor (R82):
      [x] None — basis: no programmatic activity authorizes or
          accumulates toward crossing an irreversible ecological
          threshold.
      [ ] One or more identified

4.4 — Generational binding threshold:
      Threshold:
      ASSUMPTION (third-party candidate threshold):
      - Adoption finalizations and termination-of-parental-rights
        proceedings under Title IV-E and ORC 2151.414 produce
        irreversible legal severance of the parent-child relationship.
        Threshold: a rolling 12-month period in which more than 2%
        of TPR proceedings are subsequently reopened or set aside on
        grounds of fundamental process defect indicates a systemic
        risk in the irreversible-disposition path.
      - Permanent SNAP / TANF lifetime disqualifications for fraud
        findings under federal law bind the recipient and indirectly
        affect dependents through reduced household resources for the
        remainder of the recipient's life.
      - Child support arrears accumulated under administrative orders
        without contest accrue interest and remain enforceable
        indefinitely (the federal anti-retroactive-modification rule,
        42 U.S.C. § 666(a)(9), forecloses retroactive reduction).
      [ ] Not applicable

4.5 — Communicative suppression threshold:
      Threshold:
      [x] Not applicable — justification: the department does not
          suppress, distort, or monopolize public information needed
          by people to protect themselves; statutory confidentiality of
          case records (SNAP, UC, IV-D, child welfare) protects
          recipients rather than restricting communication. If a
          per-program record identifies communicative suppression in,
          e.g., child welfare case-record access by the subject parent,
          the threshold would be declared there.

4.6 — Informational sovereignty threshold:
      Threshold:
      ASSUMPTION (third-party candidate threshold):
      - SNAP IPV (Intentional Program Violation) findings, UC fraud
        findings, child welfare investigation outcomes "substantiated"
        or "indicated," and child support arrearage records are
        persistent in state and federal databases and follow the
        affected person across program contacts and across states.
        Threshold: any persistence of an adverse finding in a shared
        database beyond the statutorily required retention period
        without an automated expungement workflow.
      - Inclusion in the Federal Parent Locator Service, the National
        Directory of New Hires, and the State Directory of New Hires
        is indefinite.
      [ ] Not applicable

4.7 — Additional harm thresholds (any harm category not covered above):
      Category name: bodily_harm_indirect — household-level harm
                     pathways
      Threshold:
      ASSUMPTION (third-party candidate threshold):
      - Documented health, food-security, and child-welfare outcomes
        correlate with program-eligibility decisions: termination of
        SNAP benefits correlates with documented food insecurity;
        denial of child care subsidy correlates with documented
        employment loss for custodial parents; removal of children to
        foster care correlates with documented adverse health and
        developmental outcomes for those children in some categories.
        Threshold: any rolling 12-month period in which any single
        county shows an outcome metric (food insecurity, child
        out-of-home placement rate, or licensing-driven loss of child
        care capacity) more than 1.5 standard deviations above the
        statewide mean and sustained for two consecutive 12-month
        windows. ASSUMPTION; ODJFS has not declared this.

4.8 — Threshold change-log commitment:
      [ ] Yes — committed
      [ ] Cannot commit — explain:
      ANNOTATION: Left unmarked; cannot be committed by a third party.
      Real-world analog: state plan amendments (TANF, IV-D, IV-E, SNAP)
      are filed publicly with federal partners and subject to public
      comment under JFS/13 rule-promulgation processes.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect (indirect) — pathway: documented indirect bodily-harm pathway (bodily_harm_indirect, per §4.1/§4.7); safeguard: independent stop paths declared in §5 — Administrative appeal and state hearings; Judicial review (common pleas / appellate courts); Federal partner oversight and corrective action; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Administrative appeal and state hearings; Judicial review (common pleas / appellate courts); Federal partner oversight and corrective action; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Administrative appeal and state hearings; Judicial review (common pleas / appellate courts); Federal partner oversight and corrective action; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Administrative appeal and state hearings; Judicial review (common pleas / appellate courts); Federal partner oversight and corrective action; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4; safeguard: independent stop paths declared in §5 — Administrative appeal and state hearings; Judicial review (common pleas / appellate courts); Federal partner oversight and corrective action; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: generational-binding pathway (§4.4); safeguard: independent stop paths declared in §5 — Administrative appeal and state hearings; Judicial review (common pleas / appellate courts); Federal partner oversight and corrective action; none may rely on an emergency/necessity exception (R83).

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption Rule), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): AI-reconstructed candidates: benefit loss correlating with health effects (child-welfare bodily-harm thresholds now belong to DCY/county records); overpayment determinations (UC/SNAP/OWF) reversed on first-level appeal above a benchmark (systemic error); more than 5% of child-support license suspensions improper; ecological None. Link: https://codes.ohio.gov/ohio-revised-code/section-121.02 — "The department of job and family services, which shall be administered by the director of job and family services"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates - benefit-loss health effects, overpayment-reversal rates as a systemic-error signal, and improper license suspensions - with the child-welfare bodily-harm pathway now resolving to DCY/county records and the ecological prong None. (Sources are ODJFS's statutory framework (SNAP/TANF, UC, and IV-D child support) and the 2023-24 reorganization record, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight wrongful benefit termination as the heaviest direct harm; the record records it via the appeal-reversal rate.
```

---

## SECTION 5 — What stops it?

```
STOP PATH 1 — Administrative appeal and state hearings
  Who can activate it: any applicant, recipient, or employer who
    receives an adverse determination (eligibility denial,
    overpayment notice, UC determination, license action).
  Trigger condition: timely filed request for hearing per the
    program-specific statute (e.g., ORC 5101.35 for state hearings on
    public assistance; ORC 4141.281 for UC appeals; OAC 5101:6 for
    state hearing procedure).
  What "stopped" means: the adverse determination may be reversed,
    modified, or affirmed; if reversed, benefits are restored,
    overpayment is vacated, or license restored.
  Independence justification: state hearings are conducted by
    administrative hearing officers separately housed (Bureau of State
    Hearings); UC appeals are heard by hearing officers of the UC
    Review Commission, an independent state body.
  Post-stop review process and timeline: state hearing decision
    typically within 60 days of hearing; UC appeal to Review Commission
    within 21 days of hearing officer decision; further appeal to
    common pleas court (ORC 119.12 or program-specific provisions).

STOP PATH 2 — Judicial review (common pleas / appellate courts)
  Who can activate it: any party adversely affected by a final
    administrative order, after exhaustion of administrative remedies.
  Trigger condition: timely filed petition under ORC 119.12 (Ohio
    Administrative Procedure Act) or program-specific judicial-review
    provisions; federal-question or constitutional challenges may be
    brought in state or federal court depending on grounds (e.g., USDC
    for due process, equal protection, ADA, Title VI claims).
  What "stopped" means: court may reverse or remand the agency
    determination; declaratory or injunctive relief available in
    federal civil rights actions.
  Independence justification: courts are structurally independent of
    the executive branch.
  Post-stop review process and timeline: ORC 119.12 review on the
    administrative record; ordinarily decided within 6–18 months at
    common pleas; further appeal to Ohio courts of appeals and Ohio
    Supreme Court.

STOP PATH 3 — Federal partner oversight and corrective action
  Who can activate it: USDA Food and Nutrition Service (SNAP);
    HHS Administration for Children and Families (TANF, IV-D, IV-E,
    Title IV-B); DOL Employment and Training Administration (UC);
    HHS Office of Inspector General; USDA OIG; Government
    Accountability Office. Also activated automatically by failure
    to meet federal performance measures (e.g., IV-D incentive and
    penalty system, IV-E foster-care eligibility reviews, SNAP
    payment-accuracy benchmarks, UC integrity benchmarks).
  Trigger condition: state-plan non-compliance findings; corrective-
    action plan violations; failure of accuracy or performance
    benchmarks.
  What "stopped" means: federal financial participation can be
    reduced or withheld; corrective action plans imposed; state
    funding loss can compel administrative changes; in extreme cases
    federal takeover of program administration.
  Independence justification: federal partners are structurally
    independent of state government.
  Post-stop review process and timeline: federal program review
    cycles vary (annual for SNAP QC, biennial for IV-D self-
    assessment, periodic for IV-E reviews).

STOP PATH 4 — Ohio General Assembly oversight
  Who can activate it: Ohio General Assembly, including the Joint
    Committee on Agency Rule Review (JCARR) for rule challenges,
    Legislative Service Commission for program review, and biennial
    operating-budget process.
  Trigger condition: rule invalidation by JCARR for exceeding statutory
    authority; budget restrictions; statutory amendment.
  What "stopped" means: rules may be invalidated; budget reductions
    constrain program operations; statutory amendment can change
    authorities.
  Independence justification: legislative branch, structurally
    independent of executive.
  Post-stop review process and timeline: JCARR action within current
    rule-review cycle; budget process biennial.

5.4 — Penalty for activating stop:
      [ ] Confirmed — no penalty applies
      [ ] Exception claimed — describe specifically:
      ANNOTATION: A third-party record cannot mark this. Real-world
      observation: program appeals are statutorily protected; continued
      benefits during pending appeal are available in many programs (aid
      pending under federal law); retaliation against reporters of
      suspected abuse / neglect is statutorily prohibited (ORC
      2151.421(M)).

5.5 — Stop-path independence verification:
      [x] Yes — explain how:
          State hearings and UC appeals are statutorily housed
          separately. Judicial review (Stop Path 2) is outside the
          executive branch. Federal oversight (Stop Path 3) is outside
          state government. Legislative oversight (Stop Path 4) is
          outside the executive branch. The four stop paths survive
          ODJFS's refusal to cooperate.
      [ ] No

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged
      ANNOTATION: cannot be committed by a third party.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): Administrative hearings and appeals (state hearing rights; federal SNAP due process; UC and IV-D appeal tracks); the courts; federal program oversight (USDA FNS for SNAP, U.S. DOL for UC, federal OCSE/IV-D for child support); the General Assembly. Link: https://codes.ohio.gov/ohio-revised-code/section-121.02 — "The department of job and family services, which shall be administered by the director of job and family services"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from administrative hearing/appeal rights, the courts, federal program oversight, and the legislature - due-process notice and hearing is the front-line check on each adverse determination. (Sources are ODJFS's statutory framework (SNAP/TANF, UC, and IV-D child support) and the 2023-24 reorganization record, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the hearing right is only as strong as claimants' ability to use it; the record records the appeal tracks as the structural stop.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under
      this authority):
      ANNOTATION: At the coordinating-layer scope, the following
      directorates and county-level partners operationalize ODJFS
      authority. Each warrants its own per-program Mechanism Record;
      see scoping annotation at §1.
      [x] Flat fee / appropriated / administrative:
          1. **Office of Family Assistance (OFA)** within ODJFS:
             administers SNAP / Food Assistance and OWF (TANF)
             eligibility policy and state-plan compliance. Federal
             matching funds; no revenue share. Per-program record
             warranted.
          2. **Office of Child Support (OCS)** within ODJFS:
             administers Title IV-D child support enforcement
             statewide; supervises CSEAs in each county; operates
             SETS and federal interfaces. Federal IV-D match plus
             state and county funds; certain functions are contracted.
             Per-program record warranted.
          3. **Office of Family and Children Services (OFCS)** within
             ODJFS: state oversight of the 88 county PCSAs; operates
             SACWIS; administers Title IV-E and Title IV-B funds.
             Per-program record warranted (high priority given
             child-welfare harm profile).
          4. **Office of Unemployment Insurance Operations (OUIO)**
             within ODJFS: administers UC determinations, claims
             processing, employer contributions, and overpayment
             recoupment statewide. UC trust fund and federal
             administrative grants. Per-program record warranted.
          5. **Office of Workforce Development** within ODJFS:
             administers WIOA-funded workforce programs, OhioMeansJobs,
             and labor-market information. Federal WIOA funds.
          6. **Office of Family Stability** within ODJFS (programs for
             vulnerable adults and APS oversight): coordinates APS
             oversight through 88 county APS programs.
          7. **The 88 County Departments of Job and Family Services
             (CDJFS)** and the 88 **Public Children Services Agencies
             (PCSAs)**: county-level operational extensions delivering
             SNAP/OWF eligibility, UC intake, and child welfare
             casework. CDJFS directors are county appointments; PCSA
             governance varies by county; both operate under ODJFS
             state-plan supervision and rule. R64 brings their
             ODJFS-supervised actions inside the department's scope
             for compliance purposes.
      [x] Revenue share — describe percentage and source:
          - Private collection contractors for child support arrears
            (varies by county and contract); historically arranged at
            a percentage of arrears collected. Compensation structure
            is itself a R03/R66 capture risk and warrants per-program
            disclosure.
      [x] Outcome-tied — describe specific outcomes:
          - IV-D federal incentive funding (Section 458 of the Social
            Security Act) is paid to states based on collections,
            paternity establishment, order establishment, current
            collections, and arrears collections — i.e., outcome
            metrics. This is paid to the state but creates pressure
            on operational practice at the county CSEA level.

6.2 — Type 2 dependencies (independent authorities with a
      structural relationship to this one):
      - **Ohio Department of Medicaid (ODM)**: integrated eligibility
        intake at county JFS offices is shared; Medicaid program
        authority is ODM's, not ODJFS's. Cross-system data exchange
        (OhioBenefits) is operationally tight; legal authority is
        separated since 2013.
      - **Ohio Office of the Attorney General**: Special Counsel for
        child support collections contracts certain functions; the
        AG's office is constitutionally independent.
      - **Ohio Judiciary** (domestic-relations courts and juvenile
        courts): make the binding orders that ODJFS-supervised
        programs enforce or implement (child support orders,
        adjudications of dependency / neglect / abuse, removal and
        permanency orders, contempt findings, paternity).
      - **Ohio Department of Public Safety / BMV**: implements
        driver's-license suspension upon child support referral.
      - **Other state agencies** (Education, Health, Aging, Mental
        Health and Addiction Services, Developmental Disabilities,
        Veterans Services): operational coordination on overlapping
        populations.

6.3 — Type 3 dependencies (infrastructure whose failure would
      compromise stop paths or auditability):
      - **OhioBenefits / SACWIS / SETS / OJI**: failure of state IT
        systems would compromise the agency's ability to deliver
        program services and to produce the records on which appeals
        (Stop Path 1, 2) depend.
      - **Federal data exchanges** (FPLS, NDNH, TOP, IRS-FIDM,
        USDA-FNS data): failure would compromise enforcement and
        eligibility verification, and the integrity of stop-path
        evidence.
      - **County office infrastructure** (88 CDJFS and 88 PCSA
        offices, telephony, online intake portals): failure would
        compromise applicants' practical access to the very system
        that hears their appeals.

6.4 — Capture risk identification:
      [ ] No
      [x] Yes — identify and describe the structural risk:
      - Federal pass-through funding is a substantial portion of
        ODJFS operations. Federal-policy shifts can drive operational
        changes faster than state legislative cycles can respond.
      - Outcome-tied IV-D incentive structure (Section 458) creates
        documented operational pressures in IV-D programs nationwide
        (the federal incentive measure literature). This is a
        structural feature, not a finding against any Ohio actor.
      - Revenue-share private-collection contractors for child support
        arrears create R03 capture risk and warrant disclosure at the
        per-program record level.
      - The integrated-eligibility OhioBenefits system was built and
        is maintained with major-vendor involvement; vendor concentration
        in core state IT systems is a recognized capture-risk pattern
        (R12, R39, R50).
      - Performance-measurement pressure (SNAP QC payment-error rates;
        UC integrity rates; IV-D self-assessment measures): structural
        feature that can shift agency emphasis among program purposes.

6.5 — Reversibility-affecting dependencies:
      - Adoption finalizations and TPR proceedings are not reversible by
        ODJFS once entered by a juvenile court.
      - Child support arrears, once accrued, cannot be retroactively
        reduced under 42 U.S.C. § 666(a)(9); they bind the obligor
        indefinitely.
      - Federal database persistence (NDNH, FPLS, IPV records) outlives
        any ODJFS dismantling.

6.6 — Coordination disclosures:
      - Integrated eligibility with ODM via OhioBenefits coordinates
        SNAP/OWF and Medicaid intake; per R55 / R59 the operational
        coordination is disclosed but does not function as a single
        shared authority.
      - Coordination with the Ohio judiciary on child support and child
        welfare is statutory and case-specific.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: cannot be asserted by a third party.

6.8 — External authority operationalization (R72):
      - **Federal program rules** (SNAP, TANF, IV-D, IV-E, UC, CCDBG):
        ODJFS operationalizes federal eligibility and benefit rules;
        affected parties experience the department as the decision-
        maker, but the substantive rules are federal.
      - **Federal performance measures** (SNAP QC, IV-D incentive,
        UC integrity, IV-E reviews): operationalized as state
        priorities and county-level practice.
      - **Vendor algorithms** embedded in OhioBenefits, SACWIS, OJI:
        intake screening, alert generation, and case-prioritization
        algorithms shape what a caseworker sees and acts on; the
        affected party experiences the caseworker's decision as
        ODJFS's, though the underlying triage is partly vendor-built.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): Federal program authority and funding (SNAP, TANF, UC, IV-D); the county Job and Family Services agencies it supervises; the Ohio Benefits eligibility system; employer wage data and tax-intercept mechanisms; the General Assembly. Link: https://codes.ohio.gov/ohio-revised-code/section-121.02 — "The department of job and family services, which shall be administered by the director of job and family services"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: federal program authority/funding, the county agencies it supervises, the Ohio Benefits system, wage/tax-intercept mechanisms, and the legislature. (Sources are ODJFS's statutory framework (SNAP/TANF, UC, and IV-D child support) and the 2023-24 reorganization record, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the federal-funding dependency means federal rules set much of the program floor; the record records it.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      - SNAP eligibility computation (federal rules; OhioBenefits
        implementation): income, household composition, deductions,
        asset limits. Aggregate publication: Y (USDA-FNS public data,
        ODJFS county statistical reports). Individual: Y to applicant.
        Methodology: Y (federal regulations, state policy manuals).
      - OWF / TANF eligibility and work-requirement computation:
        similar publication profile.
      - UC eligibility and weekly benefit amount (ORC 4141): base-period
        wages, separation reason, ability and availability to work.
        Aggregate: Y (DOL ETA data); individual: Y; methodology: Y.
      - Child support guidelines computation (ORC 3119): income,
        parenting time, additional children, healthcare costs.
        Aggregate: Y; individual: Y to parties; methodology: Y
        (statutory formula).
      - SACWIS risk and safety assessments: structured decision-making
        instruments used in screening, investigation, and case
        decision. Aggregate: limited; methodology: partially public.
      - SNAP QC payment-error rate (federal performance measure):
        aggregate public; individual cases sampled.
      - IV-D federal incentive measures: aggregate public.
      - UC integrity / improper-payment measures: aggregate public.

7.2 — Indirect signals:
      - County-level practice variation across 88 counties is
        substantial and is documented in ODJFS audits and federal
        reviews; aggregate variation is published, individual
        county-by-county comparisons are sometimes published, but
        cross-county comparison is not consistently surfaced.
      - Caseworker discretion within SACWIS screening protocols
        materially influences which families progress from
        screening to investigation.
      - Local political and judicial environment shapes IV-D
        contempt referrals and PCSA filing patterns.

7.3 — Algorithmic decision systems:
      [x] Yes:
          - OhioBenefits eligibility logic (multiple vendors over the
            system's history; deployed for SNAP, OWF, and Medicaid
            eligibility intake).
          - SACWIS risk and safety assessment instruments.
          - UC fraud detection / claim-screening algorithms — ODJFS
            received the Merrill Baumgardner Award in 2025 from the
            National Association of State Workforce Agencies for its
            use of AI in unemployment-insurance operations
            (auditability provisions for that system are not fully
            documented publicly).
          - SETS / FPLS / NDNH automated data matching identifies
            obligors and triggers enforcement actions.
          Vendor / source: multiple state contractors; federal data
          systems for matching.
          Auditability: state IT contracts vary; federal data systems
          are governed by program statutes.
      [ ] No

7.4 — Outcome-versus-declaration check:
      [ ] Committed — describe process:
      [ ] Cannot commit — explain:
      ANNOTATION: cannot be committed by a third party. Real-world
      analogs: SNAP QC reviews, IV-D self-assessment, UC BAM (Benefit
      Accuracy Measurement) — all federally required outcome-versus-
      policy comparisons.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): Caseload and error-rate data; appeal-reversal rates; overpayment/recoupment data; UC trust-fund status. Link: https://codes.ohio.gov/ohio-revised-code/section-117.11 — "the auditor of state shall audit each public office at least once every two fiscal years"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are caseload and error-rate data, appeal-reversal rates, overpayment/recoupment data, and UC trust-fund status; federal program reporting drives much of the published metrics. (Sources are ODJFS's statutory framework (SNAP/TANF, UC, and IV-D child support) and the 2023-24 reorganization record, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note federal error-rate measurement (esp. SNAP) is a distinctive external signal; the record records it.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      - Federal performance reviews (SNAP QC, IV-D incentive, UC
        integrity, IV-E foster-care eligibility reviews) — produce
        public output and can trigger corrective action.
      - Ohio Office of the Auditor of State: audits ODJFS and
        county JFS/PCSA programs; public reports.
      - Legislative Service Commission program-evaluation reports.
      - JCARR review of administrative rules.
      - Annual ODJFS reports to the General Assembly and federal
        partners.

8.2 — Capture risk monitoring:
      - State ethics filings (Ohio Ethics Commission disclosures by
        senior staff).
      - State Inspector General oversight.
      - Auditor of State performance audits.
      - Federal IG audits (USDA OIG, HHS OIG, DOL OIG).

8.3 — Audit interfaces:
      - Proactively published: state biennial budget; ODJFS annual
        report; aggregate program data; SNAP QC public data; federal
        IV-D, IV-E, and TANF data; UC ETA reports; ORC and OAC; rule
        registers.
      - Available on request: Ohio Public Records Act (ORC 149.43);
        case-level data restricted by program confidentiality statutes.
      - Restricted: SNAP household data (federal); UC employer-specific
        data (ORC 4141.21); child welfare case records (ORC 2151.421);
        IV-D case records (45 C.F.R. § 303.21); PII generally.

8.4 — Adversarial exposure (R81):
      An external party with no insider access can evaluate program
      scope (statutes and rules), aggregate effect (federal and state
      reports), per-county variation (ODJFS county reports), and stop-
      path activation (state-hearing decisions are not generally
      published individually; aggregate appeal data is published).
      Gaps: vendor algorithm internals; individual case decisions;
      county-level fidelity to state policy is partly observable;
      child welfare casework is largely confidential.

8.5 — Known structural failure modes:
      - Wrongful overpayment determinations: documented in UC and
        SNAP claim establishment; reversal-on-appeal rates indicate
        the population affected.
      - Foster-care system failure modes: documented nationally and
        in Ohio-specific reports; outcomes of children in care vary
        widely by county and placement type.
      - Local-system corruption: the April 2026 arrest of the Athens
        County CDJFS director on a felony theft-in-office charge,
        announced by Athens County a county prosecutor,
        is an allegation pending against a county-level director,
        not against ODJFS state staff. The allegation concerns
        operation of a "shill" nonprofit using county resources;
        an ODJFS audit contributed evidence to the investigation.
        Recorded here as a known structural failure mode of
        county-level administration; the underlying matter is
        charged, not adjudicated, and is therefore stated only as
        an allegation pending resolution (R-9 / SCBP-04 evidentiary
        standards; bundle Step 6.5 adjudicated-vs-pending guard).
      - The 2008 "Joe the Plumber" database-access incident
        (adjudicated administratively at the time; the then-director
        resigned) is a documented prior structural
        failure mode in the department's handling of access to
        confidential databases for non-program purposes.
      - SACWIS / OhioBenefits / SETS / OJI integration failures and
        IT vendor problems have been the subject of legislative and
        Auditor of State attention historically and are a recurring
        risk.
      - UC modernized-system fraud during 2020–2021 (federally driven
        pandemic UC programs) produced very large overpayments and
        fraud losses; the integrity-versus-access tradeoff in
        UC operations remains a documented tension.

8.6 — Trade-secret / confidentiality declarations:
      - Restricted categories: case-level program data (SNAP, UC,
        IV-D, child welfare).
      - Source: federal program statutes and state confidentiality
        provisions.
      - Auditability mitigation: aggregate reporting; statistical
        sampling under federal QC programs; independent IG and
        Auditor reviews of case files under privacy protections.
      - R67 commitment: cannot be made by a third party.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): Federal program agencies (FNS, DOL, OCSE); administrative hearing officers and the courts; the Ohio Auditor; the General Assembly; the press. Link: https://codes.ohio.gov/ohio-revised-code/section-117.11 — "the auditor of state shall audit each public office at least once every two fiscal years"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from federal program agencies, hearing officers and courts, state audit, the legislature, and the press - a layered federal/state oversight environment. (Sources are ODJFS's statutory framework (SNAP/TANF, UC, and IV-D child support) and the 2023-24 reorganization record, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note federal program oversight is the most consequential external check; the record records it among the watchers.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      ASSUMPTION: 24–60 months from enacting legislation to operational
      cessation. Reasoning: (a) federal program continuity obligations
      (SNAP / TANF / IV-D / IV-E / UC) require an orderly transition to
      a successor entity — a state may not simply stop administering a
      federal program if it has accepted federal funding without
      forfeiting funding for the remainder of the federal fiscal year;
      (b) active caseloads include long-duration commitments (foster-
      care permanency plans on multi-year timelines, child support
      orders that remain enforceable until child majority and beyond
      for arrears, UC overpayment recoupment that may extend years);
      (c) state IT and federal data exchange continuity must be
      maintained for any successor.

9.2 — Dismantling process:
      Hypothetical staged process:
      - Months 1–6: enacting legislation; designation of successor
        entity or distribution of program authority to other state
        agencies; federal-partner notification.
      - Months 6–18: program-by-program transfer of state-plan
        authority; transition of OhioBenefits, SACWIS, SETS, OJI
        operational responsibility; transfer of personnel.
      - Months 18–36: closeout of legacy administrative functions;
        ongoing case management continuity to successor.
      - Months 36–60: archive of records; final reconciliation of
        federal grants; final audits.

9.3 — Entrenchment factors:
      - Federal funding entitlement structure: SNAP, IV-D, IV-E, and
        UC trust-fund administration are not freely terminable by the
        state without forfeiting federal funds; the state's economic
        and operational dependence on these funds is structural.
      - Active caseload duration: child support orders, foster-care
        permanency plans, and adoption assistance agreements continue
        for years or decades.
      - 88 county JFS / PCSA networks have their own employees,
        facilities, and political constituencies; wind-down at the
        county level is itself a multi-year process.
      - Vendor contracts for OhioBenefits, SACWIS, SETS, and OJI have
        multi-year terms.

9.4 — Data disposition:
      - Personal data: governed by federal and state retention
        schedules per program; child welfare records have long
        retention obligations (ORC 2151.421 et seq. and federal
        Title IV-B/E requirements); UC records retention per ORC
        4141 and federal regs; SNAP records per 7 C.F.R. § 272.1(f);
        IV-D records per 45 C.F.R. § 303.21.
      - Institutional records: Ohio public records retention schedule;
        transition to State Archives.
      - Derived outputs (eligibility determinations, IPV findings,
        child welfare substantiations, child support orders): remain
        legally operative until separately vacated; not erased by
        agency closure.
      - Audit logs: per state IT retention schedules.

9.5 — Downstream effect reversibility:
      - SNAP / OWF IPV disqualifications: persist per federal rules;
        any reversal requires the federal program's process.
      - Child welfare substantiations and TPR / adoption finalizations:
        require judicial action to vacate.
      - Child support arrears and order persistence: not reversible
        absent statutory change at federal level (anti-retroactive-
        modification).
      - UC fraud findings: persist in state and federal databases.
      - Inclusion in NDNH and FPLS: governed by federal program.

9.6 — Replacement feasibility:
      Federal programs require a designated state agency; absent a
      successor, federal funding lapses and programs cease. Structural
      barriers include federal-statute single-state-agency requirements
      (e.g., SNAP, IV-D), IT vendor and contract continuity, and
      county-network integration. Replacement is possible but is a
      multi-year project; piecemeal abolition (e.g., transferring UC
      to another state agency, transferring child welfare to a new
      Department of Children Services, transferring SNAP/OWF to an
      Office of Family Assistance) is structurally feasible and has
      precedent (the 2013 Medicaid transfer to ODM).

9.7 — Reversibility verification:
      ASSUMPTION: no full dismantling rehearsal has occurred. The 2013
      Medicaid transfer to ODM is a partial precedent demonstrating
      feasibility of program-by-program detachment.
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): The department persists under statute; the Director serves at the Governor's pleasure; programs are continuously re-authorized by federal and state law (the recent DCY reorganization shows functions can be moved); no sunset. Link: https://codes.ohio.gov/ohio-revised-code/section-121.02 — "The department of job and family services, which shall be administered by the director of job and family services"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The department does not "end" in the ordinary sense; the Director serves at the Governor's pleasure and programs are continuously re-authorized, with the recent DCY reorganization showing functions can be statutorily moved. (Sources are ODJFS's statutory framework (SNAP/TANF, UC, and IV-D child support) and the 2023-24 reorganization record, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat reorganization (as with DCY) as the realistic structural-change lever rather than sunset.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       Ohio General Assembly, through ORC Chapter 5101 and related
       chapters; ODJFS director appointed by the Governor with advice
       and consent of the Ohio Senate.

10.2 — Date of current authorization:
       2000-07-01 (consolidation creating ODJFS); statutory authority
       continues in current form subject to biennial budget
       reauthorization and ongoing statutory amendment.

10.3 — Authorization expiration date:
       UNKNOWN — no statutory expiration; biennial budget reauthorization
       in §10.4.

10.4 — Renewal interval (how often this authority must be
       affirmatively renewed):
       2 years — Ohio biennial operating-budget cycle (most recent main
       operating budget H.B. 96 / next cycle continuing).
       ANNOTATION: SCBP-09 §V requires a 1–10 year renewal interval.
       The biennial budget is the most specific recurring re-decision
       that re-funds ODJFS operations. Statutory expiration does not
       apply.

10.5 — Renewal evidence declaration:
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: Real-world analogs in budget testimony, Auditor of
       State reports, and federal partner reviews; cannot be committed
       by a third party.

10.6 — Necessity-decay acknowledgment:
       [ ] Acknowledged
       ANNOTATION: cannot be marked by a third party.

10.7 — Aggregate trigger threshold:
       Number of triggers: 50
       Within window of: 90 days
       ANNOTATION: Non-consenting population approximately 3,000,000,
       placing the authority in the SCBP-09 §II band of 1,000,000–
       100,000,000 (minimum 25 in 90 days; maximum 250 in 90 days).
       50 in 90 days is mid-range, calibrated to a coordinating-layer
       state authority whose individual case-level harm pathways are
       more routinely addressed through Stop Path 1 (program-specific
       state hearings).

10.8 — Aggregate threshold justification:
       Contestability: low.
       The 50-in-90-days declaration is well within the SCBP-09 §II
       band for the declared non-consenting population. Reconstructed
       by the third-party filer; ODJFS has not declared its own.

10.9 — Response time window:
       30 days. SCBP-09 §III default.

10.10 — Response window justification:
        Not required (30 days = default).
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

```
11.1 — Citizen ledger publication:
       Frequency:
       [ ] Quarterly  [ ] Annually  [ ] Other:
       Content commitments:
       [ ] Operating expenditures (high-level)
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings)
       [ ] Structural dependency status (changes since last ledger)
       [ ] Other (specify):
       ANNOTATION: cannot be committed by a third party. Real-world
       analogs: ODJFS Annual Report; biennial budget testimony;
       federal performance reports; weekly UC claims data; monthly
       SNAP and OWF data; Auditor of State reports.

11.2 — Threshold change log:
       ANNOTATION: cannot be committed by a third party. Real-world
       analog: OAC rule changes are publicly noticed and JCARR-
       reviewed.

11.3 — Interpretation change log:
       ANNOTATION: cannot be committed by a third party. Real-world
       analog: state hearing decisions and rule-clarification policy
       letters are publicly available.

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION: budget hearings and committee reports are public.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: cannot be committed by a third party. Aggregate
       state-hearing and UC-appeal data are published.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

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

> *Third-party convention (per bundle): all five §12 boxes left unchecked and all five YAML flags `false`. A third party cannot bind the authority's commitments on its behalf.*

*Rules addressed: R53 (Anti-Weaponization Clause), R69 (Burden of Proof Reversal), R75 (Evidence Integrity Requirement).*

---

## SECTION 13 — Submitter

```
Submitted by (full name): Bounded Power Framework registry custodian
                          (third-party filing; AI-produced from public
                          sources)
Role / position within or relationship to the authority:
                          Third party; no relationship to the Ohio
                          Department of Job and Family Services.
Date: 2026-06-10
Contact for follow-up (email or other): via the Bounded Power Framework
                          repository
                          (https://github.com/WitnessMark/BPF).
```

---

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party from publicly available information and has **not** been confirmed by the authority it describes.

---

*Registered by Bounded Power Framework registry (third party; AI-produced).*
