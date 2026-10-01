---
mechanism_id: SCBP-REG-0009
mechanism_name: "Shaker Heights Municipal Court"
authority_acronym: "UNKNOWN"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - government
  - criminal_justice
authority_classification: both
country: US
region: OH
subregion: Cuyahoga County
primary_postal_code: 44120
primary_address: "3355 Lee Road, Shaker Heights, Ohio 44120-3499"
primary_url: "http://www.shakerheightscourt.org"
tax_id: "not_applicable"
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: 2024-01-01
expiration_date: 2029-12-31
renewal_interval_years: 6
funding_types:
  - local_government_mandatory
  - self_funded_fee_for_service
funding_concentration_max_pct: 100
affected_party_categories:
  - general_public
  - residents_of_geographic_area
  - customers
  - criminal_justice_involved
  - vulnerable_populations
  - non_consenting_third_parties
affected_population_estimate: 63000
non_consenting_population_estimate: 63000
entity_size: small
geographic_specificity: multi_municipality
geographic_reach: "Five municipal corporations in Cuyahoga County, Ohio: Beachwood, Hunting Valley, Pepper Pike, Shaker Heights, and University Heights (ORC 1901.02)."
aggregate_threshold_count: 10
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - communicative_suppression
  - informational_sovereignty
  - bodily_harm_indirect
algorithmic_decision_systems_used: false
dependency_count_type1: 3
dependency_count_type2: 9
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
> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by an AI from publicly available information. It has not been reviewed, confirmed, or filed by the Shaker Heights Municipal Court. Every harm threshold, stop path, and dependency declaration is a third-party reconstruction (`produced_by: ai`), not a commitment by the authority. If the authority files corrections, this record is updated in place per the authority-after-citizen rule.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

# Mechanism Record — Shaker Heights Municipal Court

*Bounded Power Framework — Structural Disclosure Form (v1.0). Filed under the registry custodian's filing plan as record `SCBP-REG-0009`, suffix `SHMC-OH`.*

---

## SECTION 1 — What is this authority?

> ANNOTATION: This record scopes the target to the **court as a single bounded judicial mechanism** — one statutory court of limited jurisdiction with one elected judge. It excludes (a) the five municipal **police departments** (Beachwood, Hunting Valley, Pepper Pike, Shaker Heights, University Heights), which originate the criminal and traffic filings the court adjudicates and are separate coercive authorities each warranting its own Mechanism Record; (b) the municipal **prosecuting authorities** that charge cases; and (c) the **City of Shaker Heights** in its capacity as fiscal host. Those bodies appear here only as dependencies (§6), not as part of the registered mechanism. A municipal court is a directly named bounded authority, so no composite-scoping question was required.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      Shaker Heights Municipal Court

1.2 — Functional description:
      The court adjudicates, within its statutory territory, (a) non-traffic
      and traffic misdemeanor criminal cases, (b) civil actions where the
      amount in controversy does not exceed $15,000, (c) small claims up to
      $6,000, and (d) landlord-tenant forcible-entry-and-detainer (eviction)
      actions. It conducts preliminary hearings in felony cases and binds
      qualifying felonies over to the Cuyahoga County Court of Common Pleas;
      it may not try felonies. On conviction or judgment it may impose jail
      terms in a local facility, fines, court costs, community-control
      sanctions (probation), community service, restitution, license-related
      sanctions, protection orders, garnishment and replevin in civil
      matters, and orders of restitution of premises in evictions. It sets
      bail and pretrial-release conditions. The court does not initiate
      cases; criminal and traffic matters arrive from the five district
      police departments, and civil and small-claims matters from private
      filers. It collects and disburses fines, costs, and statutory fees;
      it holds no funds of its own (R.C. 1901.14, 1901.31).

1.3 — Authority classification:
     [ ] Direct
     [ ] Indirect — describe the form of indirect influence:
     [x] Both

     Direct: the court issues binding directives — judgments, sentences,
     jail commitments, fines, eviction orders, garnishment orders, and
     protection orders.

     Indirect: the court's adjudicated outputs are operationalized by other
     authorities whose decisions they materially shape (R58). Criminal and
     traffic dispositions are transmitted to the Ohio Bureau of Motor
     Vehicles (license points, suspensions) and to state criminal-history
     systems used in background checks; civil money judgments are
     enforceable through wage and bank garnishment and may be reported to
     consumer credit reporting agencies; eviction judgments propagate to
     tenant-screening databases; protection orders are entered into
     law-enforcement data systems. These derived outputs (§3.5) carry the
     constraints of the originating authority under R60 and R63.

1.4 — Domain (select primary; mark others if applicable):
     [x] Government        (primary)
     [ ] Economic
     [ ] Technology
     [ ] Infrastructure
     [ ] Data / Information
     [ ] Education
     [ ] Healthcare
     [ ] Cultural / Religious
     [ ] Voluntary association
     [x] Other (describe): Criminal justice (trial court of limited
         jurisdiction)

1.5 — Statutory or constitutional basis:
      - Ohio Constitution, Article IV (judicial power).
      - R.C. 1901.01 — establishes the Shaker Heights municipal court.
      - R.C. 1901.02 — territorial jurisdiction: the municipal corporations
        of University Heights, Beachwood, Pepper Pike, and Hunting Valley in
        Cuyahoga County, with the court physically located in Shaker Heights
        (the court's reported district is these four plus Shaker Heights).
      - R.C. 1901.18, 1901.17 — civil subject-matter and monetary
        jurisdiction (up to $15,000); R.C. 1925.02 — small claims (up to
        $6,000); R.C. Chapter 1923 — forcible entry and detainer.
      - R.C. 1901.20 — criminal and traffic jurisdiction; Crim.R. 5 —
        preliminary hearings / bind-over.
      - R.C. 2929.24, 2929.28 — misdemeanor sentencing ceilings;
        R.C. 4511.19 — OVI penalties.
      - R.C. 1901.14, 1901.31 — annual reporting, clerk, and disbursement
        duties.
      - Ohio Supreme Court Rules of Superintendence — superintendence,
        records retention, and public access.
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): Ohio Const. Art. IV; R.C. 1901.01 (establishes the court), 1901.02 (territory: Shaker Heights plus University Heights, Beachwood, Pepper Pike, Hunting Valley), 1901.17/1901.18 (civil to $15,000), 1925.02 (small claims to $6,000), Ch. 1923 (forcible entry & detainer), 1901.20 (criminal/traffic), Crim.R. 5 (bind-over), 2929.24/2929.28 (misdemeanor sentencing), 4511.19 (OVI), 1901.14/1901.31 (clerk/disbursement); Ohio Supreme Court Rules of Superintendence; court website (single-judge; the presiding Judge). Link: https://codes.ohio.gov/ohio-revised-code/section-1901.01 — "Rocky River, Sandusky, Shaker Heights"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Classified "both": direct (judgments, sentences, jail commitments, fines, eviction/garnishment/protection orders) and indirect (dispositions propagate to the Ohio BMV, criminal-history systems, garnishment, credit reporting, tenant-screening databases, and protection-order registries, carrying originating-authority constraints under R60/R63). The five-municipality territory is verified against R.C. 1901.02 and the court site. (Sources are the cited Ohio Revised Code and Rules of Superintendence provisions and public court records, with the court's jurisdiction verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify the court purely direct; the record keeps "both" because adjudicated outputs are operationalized by downstream systems (R58).
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [x] General public (no opt-in required to be affected) — anyone present
         within the five municipal corporations may be cited, charged, or
         sued in this court
     [x] Residents of defined geographic area (specify): residents of
         Beachwood, Hunting Valley, Pepper Pike, Shaker Heights, and
         University Heights, Cuyahoga County, Ohio
     [x] Customers / voluntary service users — private parties who
         voluntarily file civil or small-claims actions invoke the court's
         civil process
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [x] Criminal justice involved individuals
     [ ] Children / minors — generally excluded; juvenile matters are heard
         by the Cuyahoga County Juvenile Court, not this court
     [x] Vulnerable populations (specify): defendants with mental-health or
         substance-use conditions (served through Recovery Resources liaisons
         and the Domestic Violence and Driving-Under-Suspension dockets);
         indigent defendants; tenants facing eviction
     [ ] Future generations (long-duration environmental or financial impact)
     [x] Non-consenting third parties (describe): criminal, traffic,
         eviction, and civil defendants are subject to the court's authority
         without opting in

2.2 — Approximate number of people directly affected:
      ASSUMPTION: approximately 63,000 residents across the five
      communities (2020-census-era figures: Shaker Heights ~29,400,
      University Heights ~13,500, Beachwood ~13,100, Pepper Pike ~6,700,
      Hunting Valley ~700). The population the court may act upon is larger
      than the resident count, because anyone who drives, works, shops, or
      transacts within the territory (including the Beachwood Place retail
      district and the John Carroll University community in University
      Heights) may be cited or sued there. The court reported 9,968 new case
      filings in 2024 (10,632 in 2022; 9,243 in 2023).

2.3 — Of the affected population, what number/proportion are
      non-consenting:
      ASSUMPTION: the non-consenting population is approximately equal to
      the affected population. No one consents to being a criminal, traffic,
      or eviction defendant; the only voluntary segment is private civil and
      small-claims plaintiffs, who choose to file. Criminal and traffic
      matters are the large majority of filings. The structurally exposed
      non-consenting population therefore tracks the resident-plus-transient
      population (~63,000 residents as a floor; the true exposed count is
      higher and not precisely determinable from public sources).
      ANNOTATION: the §10.7 threshold band below is set so that it remains
      valid whether this population is read at the resident floor
      (1,000-100,000 band) or above 100,000 (next band).

2.4 — Vulnerable population specifics:
      [x] Children (under age of majority) — only incidentally; the court's
          adult jurisdiction does not extend to juvenile delinquency.
          Protective measure: juvenile matters are routed to the Cuyahoga
          County Juvenile Court.
      [x] Patients during medical care — only via clinical assessment:
          Recovery Resources liaisons (ADAMHS-funded) screen defendants
          showing mental-health or substance-use symptoms and report to the
          court for bond and sentencing decisions.
      [x] Detained or confined persons — persons held on the court's bail or
          sentencing orders. Protective measure: pretrial-release law and
          Crim.R. 46; bind-over and detention subject to appellate review and
          habeas corpus.
      [ ] Persons in coercive economic relationships
      [x] Persons unable to advocate for themselves due to disability,
          incapacity, or circumstance — addressed through appointed counsel
          for indigent defendants (R.C. 2941.51), interpreters, and
          competency-restoration referral processes.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): R.C. 1901.02 (five-municipality territory); 2020-census-era populations (Shaker Heights ~29,400, University Heights ~13,500, Beachwood ~13,100, Pepper Pike ~6,700, Hunting Valley ~700, totalling ~63,000); the court may act on anyone present in the territory. Link: https://codes.ohio.gov/ohio-revised-code/section-1901.02 — "The Shaker Heights municipal court has jurisdiction within the municipal corporations of University Heights, Beachwood, Pepper Pike, and Hunting Valley"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: ~63,000 is the combined resident population of the five communities; the acted-upon population is larger (anyone who drives, works, shops, or transacts in the territory, including the Beachwood Place retail district and the John Carroll University community). Defendants are non-consenting; civil/small-claims filers invoke the court voluntarily. §II 1,000-100,000 band. (Sources are the cited Ohio Revised Code and Rules of Superintendence provisions and public court records, with the court's jurisdiction verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): Counting only parties in a given year would be smaller but fall in the same §II band.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      Geographic specificity (select one):
      [ ] Single municipality (specify):
      [x] Multi-municipality (specify each): Beachwood, Hunting Valley,
          Pepper Pike, Shaker Heights, and University Heights (Cuyahoga
          County, Ohio) — R.C. 1901.02
      [ ] Single county/parish:
      [ ] Multi-county (specify each):
      [ ] Single state/province:
      [ ] Multi-state/multi-province (specify):
      [ ] Single nation (specify):
      [ ] Multi-national (specify):
      [ ] Global, with acknowledgment of jurisdictional limits

3.2 — Coercive ceiling:
      Criminal / traffic (misdemeanor only; no felony trials):
      - First-degree misdemeanor: up to 180 days in a local jail and a fine
        up to $1,000 (R.C. 2929.24(A)(1), 2929.28).
      - Second-degree: up to 90 days / $750. Third-degree: up to 60 days /
        $500. Fourth-degree: up to 30 days / $250. Minor misdemeanor: no
        jail, fine up to $150.
      - OVI (R.C. 4511.19): statutorily enhanced and partly mandatory
        penalties — for a first offense, jail of 3 days to 6 months (or a
        3-day driver-intervention program), fines in the $375-$1,075 range,
        and a class license suspension; escalating mandatory minimums for
        repeat offenses.
      - The court may impose community-control sanctions (probation),
        community service, restitution, and license-related sanctions; set
        bail and pretrial-detention conditions; and issue protection orders.
      - It conducts preliminary hearings and may bind felonies over to the
        Cuyahoga County Court of Common Pleas; it may not try felonies and
        may not impose a state prison term.
      Civil:
      - Money judgments up to $15,000 (R.C. 1901.17/1901.18); small claims up
        to $6,000 (R.C. 1925.02); restitution of premises in eviction
        actions (R.C. Chapter 1923); post-judgment garnishment of wages and
        bank accounts and replevin, within statutory exemption limits.
      Outer bound: the court's strongest single coercive act against a person
      is a 180-day local-jail commitment for a first-degree misdemeanor, or
      up to 6 months for OVI; it cannot detain beyond these statutory maxima,
      cannot imprison in a state institution, and cannot act outside its
      five-community territory.

3.3 — Resource ceiling:
      Maximum operating budget: the court set a 2024 budget of $2,463,819 and
      reported underspending it by approximately $387,506 (actual operating
      spend ~$2,076,313). It collected $2,777,938 in fines, costs, and state
      fees in 2024 but holds no funds of its own; collections are disbursed
      by statute.
      Maximum staff (FTE): one elected judge (the presiding Judge); one
      full-time magistrate (civil/small claims/evictions/garnishments/
      replevins) and two part-time traffic magistrates; plus a Clerk of Court
      office (Clerk Steve Tomaszewski), a Bailiff Department, a Probation
      Department, and a law clerk. ANNOTATION: precise total FTE is not
      published — UNKNOWN.
      Maximum data systems and data volume: an electronic case-management
      system, an online-payment portal (about 46% of 2024 revenue; 13,105
      online payments totaling $1,285,344), and email/text notification
      systems. Total data volume: UNKNOWN.

3.4 — Explicit exclusions — what this authority may NOT do:
      [x] Geographic exclusions: may not exercise jurisdiction outside the
          five municipal corporations named in R.C. 1901.02.
      [x] Action exclusions: may not try felonies (preliminary
          hearing/bind-over only); may not impose a state prison term; may
          not adjudicate civil claims exceeding $15,000; may not hear
          domestic-relations, probate, or juvenile matters; may not exceed
          the statutory misdemeanor maxima in §3.2.
      [x] Data exclusions: bound by Ohio Rules of Superintendence on records
          retention and public access (Sup.R. 26, 44-47) and by sealing and
          expungement law (R.C. 2953.31 et seq.), which restrict retention
          and disclosure of sealed records.
      [x] Procedural exclusions: cannot initiate cases (depends on police and
          private filings); the judge is bound by the Ohio Code of Judicial
          Conduct, including limits on ex parte communication and a duty of
          disqualification for conflict.
      [x] Temporal exclusions: operates during published business hours
          (8:30 a.m.-4:30 p.m., Monday-Friday, excluding holidays); the
          officeholder's authorization runs for a six-year elected term.
      [ ] Other exclusions:
      ANNOTATION: these exclusions are statutory and structural; in this
      third-party record they are reconstructed from public law, not declared
      by the court.

3.5 — Indirect influence boundaries:
      The court's adjudicated outputs materially shape decisions made by
      others:
      - Criminal/traffic dispositions -> Ohio BMV: license points,
        suspensions, and reinstatement conditions. Used by: the BMV and, in
        turn, employers and insurers. Shapes: driving privileges, insurance
        rates, and employment requiring a valid license.
      - Criminal dispositions -> state criminal-history systems (BCI). Used
        by: employers, licensing boards, landlords running background checks.
        Shapes: hiring, licensure, and tenancy decisions.
      - Civil money judgments -> garnishment and consumer credit reporting.
        Used by: creditors and credit-reporting agencies. Shapes: access to
        credit, wages, and bank funds.
      - Eviction judgments -> tenant-screening databases. Used by: landlords
        and screening services. Shapes: future rental applications.
      - Protection orders -> law-enforcement data systems (LEADS). Used by:
        police statewide. Shapes: arrest and firearm-possession decisions.

3.6 — Anti-proxy declaration:
      The court adjudicates individual cases on the statutory factors for
      sentencing and judgment; it does not select who is charged or set
      enforcement priorities (those are police and prosecutor functions).
      CANDIDATE (produced_by: ai): a faithful anti-proxy commitment for this
      mechanism would state that disposition and sanction will not be
      determined by a defendant's ability to pay, ZIP code, or prior-contact
      history used as a substitute for adjudicated culpability, and that
      sentencing will rest on the R.C. 2929.22 statutory factors. This is a
      third-party reconstruction, not a commitment the court has made.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): R.C. 1901.17/1901.18 ($15,000 civil), 1925.02 ($6,000 small claims), Ch. 1923 (eviction), 1901.20 (criminal/traffic), 2929.24/2929.28 (misdemeanor max $1,000 / 180 days), 4511.19 (OVI); Crim.R. 5 (felony bind-over; the court may not try felonies); R.C. 1901.14/1901.31 (holds no funds of its own). Link: https://codes.ohio.gov/ohio-revised-code/section-1901.17 — "does not exceed fifteen thousand dollars"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Coercive ceiling = misdemeanor sentencing (jail, fines, community control, restitution), civil judgments to $15,000, evictions, garnishment/replevin, protection orders, and bail/pretrial conditions; it may not try felonies (binds them over to Common Pleas) and holds no funds of its own. Verified against the cited statutes. (Sources are the cited Ohio Revised Code and Rules of Superintendence provisions and public court records, with the court's jurisdiction verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the eviction (FED) docket carries outsized practical stakes despite the court's "limited jurisdiction"; the record records FED authority explicitly.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION: In this third-party record, every threshold below is a
> reconstruction by an AI (`produced_by: ai`), offered as a CANDIDATE for a
> reviewer or the authority to confirm or replace. None is a commitment by
> the court. The court's actual harm limits are statutory; the candidate
> thresholds describe observable conditions that would warrant a stop review.

```
4.1 — Bodily harm threshold:
      Threshold (CANDIDATE — indirect pathway): a serious medical event or
      death among persons held in detention pursuant to this court's
      pretrial-detention, contempt, or sentencing orders, at a rate exceeding
      the relevant county-jail peer benchmark in any rolling 12-month period.
      [ ] Not applicable
      ANNOTATION: the court issues custody orders but does not itself operate
      a detention facility; physical custody is executed by external jails.
      This is therefore an indirect bodily-harm pathway (YAML:
      bodily_harm_indirect), not a direct one.

4.2 — Agency impairment threshold:
      Threshold (CANDIDATE): in any rolling 90-day period, more than a
      specified percentage of misdemeanor defendants facing possible
      incarceration are adjudicated to disposition without counsel and
      without a valid recorded waiver (Sixth Amendment; R.C. 2941.51); or
      bench warrants issue on failure-to-appear without documented service of
      notice. Either condition triggers a stop review.
      [ ] Not applicable

4.3 — Ecological damage threshold:
      Threshold:
      [x] Not applicable — justification: the court's adjudicative function
          produces no direct ecological effects. A contesting party may file
          a Challenge under SCBP-08.

4.4 — Generational binding threshold:
      Threshold:
      [x] Not applicable — justification: the court does not create
          obligations binding on future generations; money judgments and
          court debt attach to the individual and do not transfer to heirs.
          The long-tail financial consequences of court debt are captured
          instead under §4.7.

4.5 — Communicative suppression threshold:
      Threshold (CANDIDATE): public-records requests under Sup.R. 44-47 /
      R.C. 149.43, or requests for case files and transcripts needed to
      pursue an appeal, are denied or remain unfulfilled beyond the
      applicable statutory or rule deadline in more than a specified
      percentage of requests in any rolling 12-month period; or courtroom or
      docket access is restricted beyond statutory authority.
      [ ] Not applicable

4.6 — Informational sovereignty threshold:
      Threshold (CANDIDATE): personally identifiable case records are
      retained beyond the Sup.R. 26 retention schedule, or eligible
      sealing/expungement applications (R.C. 2953.32) are not processed
      within the statutory timeline, in more than a specified percentage of
      eligible cases in any rolling 12-month period.
      [ ] Not applicable

4.7 — Additional harm thresholds (any harm category not covered above):
      Category name: Collateral and court-debt consequences.
      Threshold (CANDIDATE): more than a specified percentage of
      license-suspension or collections/referral actions in any rolling
      12-month period arise from inability to pay rather than from
      adjudicated culpability. ANNOTATION: the court's 2024 report documents
      mitigations already in place — the Driving-Under-Suspension docket
      lowers financial sanctions for defendants who obtain a valid license,
      and structured eviction settlements can avoid an eviction judgment on
      the tenant's record.

4.8 — Threshold change-log commitment:
      [ ] Yes — committed
      [ ] Cannot commit — explain:
      ANNOTATION: this checkbox records an authority commitment and cannot be
      asserted by a third party. The harm thresholds that actually bind this
      court are statutory; changes to them occur through Ohio General
      Assembly legislation and Ohio Supreme Court rulemaking, both of which
      are logged publicly through those processes. This is a known tension
      between the SCBP-09 §X Dimension-3 floor (which assumes an authority
      filer marks §4.8) and the third-party convention; a reviewer or an
      authority-filed update would complete it.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — Appeal of right to the Eighth District Court of Appeals; Extraordinary writs (prohibition, mandamus, procedendo); Affidavit of disqualification to the Chief Justice; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Appeal of right to the Eighth District Court of Appeals; Extraordinary writs (prohibition, mandamus, procedendo); Affidavit of disqualification to the Chief Justice; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Appeal of right to the Eighth District Court of Appeals; Extraordinary writs (prohibition, mandamus, procedendo); Affidavit of disqualification to the Chief Justice; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Appeal of right to the Eighth District Court of Appeals; Extraordinary writs (prohibition, mandamus, procedendo); Affidavit of disqualification to the Chief Justice; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] Could affect — pathway: communicative-suppression pathway declared in §4.5; safeguard: independent stop paths declared in §5 — Appeal of right to the Eighth District Court of Appeals; Extraordinary writs (prohibition, mandamus, procedendo); Affidavit of disqualification to the Chief Justice; none may rely on an emergency/necessity exception (R83).
      f) Freedom from Structural Entrapment (R89):
         [x] No effect — basis: §4.4 not applicable; no binding of successors.
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 ecological not applicable and §4.4 generational binding not applicable; no irreversible ecological or generational pathway.

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint).*

---

### Evidence Basis — Section 4

```text
Source(s): R.C. Ch. 1923 (eviction); 2929.24/2929.28 (incarceration); 4511.19 (OVI/license sanctions); R.C. 1901.14/1901.31 (fines, costs, fees); Recovery Resources liaisons and the Domestic Violence and Driving-Under-Suspension specialized dockets. Link: https://www.shakerheightscourt.org/documents/2023AnnualReport.pdf — "The Court's Driving Under Suspension Docket educates defendants and helps resolve license suspension issues."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates centered on liberty (jail/bail), housing (eviction judgments propagating to tenant-screening), agency-impairment (indigent-defendant representation and the fines-and-costs burden), and license/collateral consequences. No adjudicated harm asserted. (Sources are the cited Ohio Revised Code and Rules of Superintendence provisions and public court records, with the court's jurisdiction verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat fines and costs as ordinary court operation rather than a chronic-asymmetry harm; the record frames the fines-and-costs burden on indigent defendants as a candidate trigger.
```

---

## SECTION 5 — What stops it?

```
STOP PATH 1 — Appeal of right to the Eighth District Court of Appeals
  Who can activate it: any party with standing to a final order of this
    court (App.R. 3, 4). Activation is outside the trial court's control.
  Trigger condition: judgment-based — the filing of a timely notice of
    appeal; review on the record for legal error.
  What "stopped" means specifically: the appellate court may stay, reverse,
    vacate, or modify the trial court's judgment; on reversal the trial
    court's order ceases to have effect.
  Independence justification: the Eighth District is a separate court of
    record with its own elected judges, structurally outside this court's
    reporting line; it reviews this and the other municipal courts of
    Cuyahoga County.
  Post-stop review process and timeline: briefing and decision under the
    Ohio Rules of Appellate Procedure; further discretionary review by the
    Supreme Court of Ohio.

STOP PATH 2 — Extraordinary writs (prohibition, mandamus, procedendo)
  Who can activate it: any party with standing, by original action filed in
    the Eighth District Court of Appeals or the Supreme Court of Ohio.
  Trigger condition: both — prohibition halts judicial action taken without
    jurisdiction; mandamus/procedendo compels a clear legal duty.
  What "stopped" means specifically: the higher court may forbid the trial
    court from proceeding, or compel a required act; an unauthorized
    proceeding is halted.
  Independence justification: original-action jurisdiction sits with the
    appellate and supreme courts, which do not depend on this court's
    cooperation.
  Post-stop review process and timeline: original-action procedure under the
    Rules of Appellate Procedure and Supreme Court Rules of Practice.

STOP PATH 3 — Affidavit of disqualification to the Chief Justice
  Who can activate it: any party, by affidavit of disqualification against a
    municipal court judge filed with the Clerk of the Supreme Court of Ohio
    (R.C. 2701.031).
  Trigger condition: judgment-based — a showing of bias, prejudice, or
    disqualifying interest.
  What "stopped" means specifically: the Chief Justice may remove the judge
    from the case and assign another judge; the challenged judge's authority
    over that matter halts.
  Independence justification: the determination is made by the Chief Justice
    of the Supreme Court of Ohio, wholly outside this court.
  Post-stop review process and timeline: the Chief Justice rules on the
    affidavit; assignment of a replacement judge follows.

ADDITIONAL STOP PATHS (beyond the required three):
  - Judicial discipline: the Office of Disciplinary Counsel and the Board of
    Professional Conduct may investigate, and the Supreme Court of Ohio may
    suspend or remove a judge (Gov.Bar R. V; Code of Judicial Conduct).
  - Electoral non-renewal: the judgeship is filled by nonpartisan election of
    the five communities' voters every six years; non-re-election ends the
    officeholder's authority.
  - Habeas corpus: a person unlawfully detained on this court's order may
    seek release by writ of habeas corpus.

5.4 — Penalty for activating stop:
      [x] Confirmed — no penalty applies
      [ ] Exception claimed — describe specifically:
      ANNOTATION (legal observation, not an authority commitment): good-faith
      appeal, writ, disqualification, and discipline filings carry no penalty
      under Ohio law. App.R. 23 permits sanctions only for frivolous appeals;
      this is a narrow bad-faith exception, not a penalty on good-faith stop
      activation.

5.5 — Stop-path independence verification:
      [x] Yes — explain how: appellate review, extraordinary writs,
          disqualification, judicial discipline, electoral non-renewal, and
          habeas corpus all operate through bodies outside this court (the
          Eighth District, the Supreme Court of Ohio and its disciplinary
          bodies, and the electorate) and do not require the trial court's
          cooperation.
      [ ] No — this is a structural finding; explain remediation plan:

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged
      ANNOTATION: a third party cannot acknowledge SCBP-08 civic triggers on
      the court's behalf. The functional analogs above (appeal, writ,
      disqualification, discipline, election) are the real-world channels
      through which affected parties contest this court's actions.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): The Eighth District Court of Appeals (appellate review); the Ohio Supreme Court (superintendence); Ohio Const. Art. IV (judicial independence); the electorate (the judge is elected); the Office of Disciplinary Counsel / Board of Professional Conduct (judicial conduct). Link: https://codes.ohio.gov/ohio-constitution/section-4.3 — "Courts of appeals shall have such jurisdiction as may be provided by law to review and affirm, modify, or reverse judgments"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from appellate review (Eighth District), Ohio Supreme Court superintendence, judicial-conduct discipline, and the judge's electoral accountability, all independent of the trial court. (Sources are the cited Ohio Revised Code and Rules of Superintendence provisions and public court records, with the court's jurisdiction verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight appellate reversal and judicial-conduct discipline differently; the record records the appellate, disciplinary, and electoral paths together.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under this
      authority):
      1. Probation Department (internal). What it does: supervises
         community-control sanctions and specialized-docket participants on
         the court's behalf. Compensation: [x] Uncompensated / volunteer —
         court personnel (salaried staff, not a contractor).
      2. Court Community Service (CCS), a not-for-profit agency. What it does:
         schedules and supervises court-ordered community service (288 people
         referred, 7,504 hours in 2024); its supervision is operationalized
         as the court's sentence enforcement. Compensation: [x] Other —
         not-for-profit; not paid by the court on a per-action or
         revenue-share basis.
      3. Recovery Resources. What it does: ADAMHS-Board-funded liaisons
         assess defendants for mental-health/substance-use needs and report
         recommendations the court uses for bond and sentencing.
         Compensation: [x] Other — funded by the county ADAMHS Board, not by
         the court; no revenue-share or outcome-tied arrangement.
      ANNOTATION: none of the three is compensated on a revenue-share or
      outcome-tied basis, so none triggers the SCBP-09 §IX-A capture-signal
      flag.

6.2 — Type 2 dependencies (independent authorities with a structural
      relationship):
      1. Five district police departments (Beachwood, Hunting Valley, Pepper
         Pike, Shaker Heights, University Heights) — UPSTREAM: originate all
         criminal and traffic filings; the court cannot generate cases.
      2. Municipal prosecuting authorities (city law directors/prosecutors)
         — UPSTREAM: charging and plea decisions.
      3. City of Shaker Heights (home municipality) — BOTH: hosts the
         courthouse and funds the court's operating costs from the court
         costs disbursed to it by statute; also receives fines as one of the
         five communities.
      4. Cuyahoga County Court of Common Pleas — DOWNSTREAM of bind-over:
         receives felonies bound over after preliminary hearing.
      5. Eighth District Court of Appeals — DOWNSTREAM: appellate review
         (also Stop Path 1).
      6. Supreme Court of Ohio — both: superintendence, rulemaking,
         discipline, and disqualification (also Stop Path 3 / additional).
      7. Ohio Bureau of Motor Vehicles — DOWNSTREAM: receives conviction and
         suspension data.
      8. Detention facilities (county/municipal jails) — DOWNSTREAM: execute
         custody orders.
      9. Auditor of State — oversight: audits the court's collections and
         disbursements annually (reported full compliance for 26 consecutive
         years as of the 2024 report).

6.3 — Type 3 dependencies (infrastructure whose failure would compromise
      stop paths or auditability):
      1. Electronic case-management and records system — if records were lost
         or inaccessible, appellate review (Stop Path 1) and audit capability
         would be compromised.
      2. Verbatim-record / transcript production — without the trial record
         and transcript, an App.R. appeal cannot proceed effectively;
         failure here directly compromises Stop Path 1.
      3. Public docket / case-search access — needed for independent
         (adversarial) evaluation under R81; its loss would compromise
         external auditability.

6.4 — Capture risk identification:
      [ ] No
      [x] Yes — identify and describe the structural risk:
      Funding concentration: the court holds no funds of its own; its
      operating costs are paid by the City of Shaker Heights out of the
      "court costs" that statute directs to the home municipality. A single
      statutory funding channel therefore supplies effectively all operating
      support (special funds and small grants — Court Computer/Legal Research
      Fund, Clerk's Computerization Fund, Court Special Projects Fund — defray
      a minor share), exceeding the 33% single-source test.
      Revenue-to-volume correlation: the court's own 2024 report states that
      "the amount of funds available to collect is directly tied to the
      number of court cases filed." A structurally relevant mitigation is
      also stated in public sources: the court does not initiate cases and
      depends on the five police departments for criminal/traffic filings, so
      filing volume is not within the court's control. Both facts are
      recorded here for stakeholder attention; this is a structural
      disclosure, not an evaluative determination.

6.5 — Reversibility-affecting dependencies:
      The courthouse (owned by the host municipality), the electronic
      case-management system, and the statutory court-cost funding mechanism
      would each have to be addressed to wind the court down within any
      declared timeline (see §9).

6.6 — Coordination disclosures:
      The court participates in the Cuyahoga County Domestic Violence Task
      Force and the Northern Ohio Municipal Judges Association, and refers
      eligible defendants to Cleveland Municipal Court specialized dockets
      (drug, mental-health, veterans). These are coordination and referral
      relationships; they do not consolidate operational control or reduce
      the independent stop-ability of this court, and so do not constitute a
      single shared authority system under R55/R59.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: a third party cannot assert dependency-disclosure
      completeness on the court's behalf. The dependencies above are those
      identifiable from public sources; undisclosed dependencies known only
      internally cannot be ruled out.

6.8 — External authority operationalization (R72):
      1. Recovery Resources clinical assessment. Decides: whether a defendant
         shows mental-health/substance-use needs and what is recommended.
         Operationalized: the court uses the report in setting bond and
         sentencing conditions. Distinguishable? Partly — the order is the
         court's, but the underlying clinical judgment is external.
      2. Charging decisions of the five police departments and municipal
         prosecutors. Decide: what offense is charged. Operationalized: the
         court adjudicates only what is filed. Distinguishable? Yes — the
         charge is visibly the prosecutor's; the disposition is the court's.
      3. Ohio BMV driving-record status. Decides: a defendant's prior
         suspension/points status. Operationalized: used in OVI and
         driving-under-suspension dispositions. Distinguishable? Yes — the
         record is identifiably the BMV's.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): The five district police departments and private filers (case intake); the Clerk of Court (R.C. 1901.31); funding from the five municipalities; downstream systems (Ohio BMV, credit-reporting, tenant-screening, protection-order registries) the court's outputs feed (R60/R63). Link: https://codes.ohio.gov/ohio-revised-code/section-1901.31 — "The clerk of a municipal court shall receive, collect, and issue receipts for all costs, fees, fines, bail"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: case intake from police and private filers (Type 1), the clerk and municipal funding (Type 2), and the downstream systems that operationalize the court's dispositions (R60/R63). (Sources are the cited Ohio Revised Code and Rules of Superintendence provisions and public court records, with the court's jurisdiction verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify the downstream BMV/credit/tenant systems as effects rather than dependencies; the record records them as the indirect-authority channel (R58/R60).
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      1. New case filings by division (traffic/criminal; civil/small claims).
         Source: clerk's case-management system. Role: workload and the basis
         for collections. Aggregate publication: Y (annual report). Individual
         publication: N (aggregate only). Methodology publication: Y (counts
         by division).
      2. Collections and disbursements (fines, court costs, state/county
         fees), with the percentage split by category. Source: clerk's fiscal
         records. Role: statutory disbursement. Aggregate: Y. Individual: N.
         Methodology: Y (statutory disbursement formula).
      3. Appearance / compliance signals (text- and email-reminder
         appearance rates; community-service hours completed). Source: court
         operations. Role: docket management. Aggregate: partial (narrative
         in annual report). Individual: N. Methodology: N.
      ANNOTATION: the case-by-case dispositional inputs are the statutory
      sentencing and judgment factors applied by the judge and magistrates;
      these are legal standards rather than published metrics.

7.2 — Indirect signals:
      Judicial and magistrate discretion under the R.C. 2929.22 misdemeanor
      sentencing factors; magistrate assignment practices (one full-time
      magistrate for civil/eviction; two part-time magistrates for traffic
      and the driving-under-suspension docket); and the
      driving-under-suspension docket's practice of reducing financial
      sanctions for defendants who obtain a valid license. These shape
      outcomes without appearing as formal published metrics.

7.3 — Algorithmic decision systems:
      [ ] Yes
      [x] No
      ANNOTATION: public sources do not document the use of any algorithmic
      pretrial-risk or sentencing tool by this court. If such a tool is in
      use it is not disclosed publicly; that would be a §7.3 / R79 gap to be
      resolved on review (currently treated as not in use — UNKNOWN if
      otherwise).

7.4 — Outcome-versus-declaration check:
      [ ] Committed — describe process:
      [ ] Cannot commit — explain:
      ANNOTATION: a third party cannot make this commitment for the court.
      The existing real-world analogs are the annual report to county and
      municipal officials (R.C. 1901.14) and the annual Auditor of State
      financial audit, which compare collected-and-disbursed amounts against
      statutory requirements. Neither is a framework-style outcome-vs-metric
      reconciliation across non-financial dispositions.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): Ohio Supreme Court annual case statistics and Rules of Superintendence (records retention, public access); the court's published criminal/traffic/civil/housing dockets; R.C. 1901.14 (annual reporting). Link: https://www.shakerheightscourt.org/documents/2023AnnualReport.pdf — "The total number of cases filed in 2023 was 9,243."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping records are the published dockets and dispositions and the court's statutory annual reporting to the Ohio Supreme Court; case records are publicly searchable. No proprietary scoring layer. (Sources are the cited Ohio Revised Code and Rules of Superintendence provisions and public court records, with the court's jurisdiction verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note that searchable case records create lasting collateral effects for defendants (the §4 informational concern); the record treats the public docket as the transparency signal.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      Ohio Supreme Court superintendence (Rules of Superintendence, including
      case-time-guideline reporting); the statutory annual report to the
      Cuyahoga County Executive, County Council, and the mayors and councils
      of the five communities (R.C. 1901.14); and the annual Auditor of State
      financial audit. These are operated by bodies outside the court and run
      at least annually.

8.2 — Capture risk monitoring:
      The Auditor of State's annual audit checks proper collection and
      disbursement; judicial-conduct oversight (Disciplinary Counsel / Board
      of Professional Conduct) monitors the judge. ANNOTATION: there is no
      dedicated public monitor of the funding-concentration feature in §6.4,
      because that feature is fixed by statute rather than chosen by the
      court.

8.3 — Audit interfaces:
      - Published proactively: annual reports (caseload and finances); online
        civil and criminal/traffic case search; financial audit results.
      - Available on request: case files and dockets subject to Sup.R. 44-47
        and R.C. 149.43.
      - Restricted: sealed and expunged records (R.C. 2953); presentence and
        probation records; victim-identifying information — restricted by
        statute and rule.

8.4 — Adversarial exposure (R81):
      Largely yes. An external analyst with no insider access can evaluate
      the court's scope, coercive ceiling, geographic reach, stop paths,
      dependencies, and expiration from statutes, public dockets, annual
      reports, and audits. Gaps: case-level sentencing and pretrial-detention
      outcomes are not published in disaggregated form, so disparity analysis
      is not possible from public sources alone.

8.5 — Known structural failure modes:
      Documented failure modes for trial courts of this type (offered as
      design-assumption risks observed in similar authorities;
      produced_by: ai):
      - Structural reliance on fines, costs, and fees, where operating
        funding correlates with case-filing volume (the §6.4 feature).
      - Debt-based license suspension and failure-to-appear bench warrants
        producing cascading consequences disproportionate to the underlying
        offense.
      - Unrepresented misdemeanor defendants facing incarceration.
      The court's 2024 report documents mitigations against several of these:
      the driving-under-suspension docket lowering sanctions for valid
      drivers, structured eviction settlements that can avoid an eviction
      judgment, treatment and community-service referrals, and reminder
      systems that raise appearance rates.

8.6 — Trade-secret / confidentiality declarations:
      - Restricted category: sealed/expunged records, presentence and
        probation records, and victim-identifying data.
      - Source of restriction: Ohio statute and Rules of Superintendence
        (R.C. 2953; Sup.R. 44-47), not vendor IP or trade secret.
      - Auditability mitigation: aggregate caseload and financial reporting,
        public dockets for non-restricted matters, and annual external audit.
      - R67 floor: met — scope, effect, harm thresholds, dependencies,
        derived outputs, reversibility, expiration, and stop capability are
        all evaluable from public law and public records, with only
        narrow statutory confidentiality carve-outs.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): Ohio Supreme Court superintendence and the Rules of Superintendence (public access, records); the Eighth District Court of Appeals (appellate review); the Board of Professional Conduct / Disciplinary Counsel; judicial elections; the Ohio Public Records Act. Link: https://codes.ohio.gov/ohio-constitution/section-4.5 — "the supreme court shall have general superintendence over all courts in the state"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from Supreme Court superintendence, appellate review, judicial-conduct discipline, public-records access, and elections, all external to the trial court. (Sources are the cited Ohio Revised Code and Rules of Superintendence provisions and public court records, with the court's jurisdiction verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note that single-judge limited-jurisdiction courts receive less routine scrutiny than higher courts; the record distinguishes available from exercised oversight.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      CANDIDATE / ASSUMPTION: approximately 730 days (about 24 months) from a
      statutory repeal to complete cessation. ANNOTATION: this court is
      created by statute and cannot be wound down administratively; abolition
      requires the Ohio General Assembly to amend R.C. 1901.01/1901.02 and
      reassign its jurisdiction. The estimate reflects the time to transfer
      pending cases, transfer records under the retention schedule, and
      reconcile final disbursements.

9.2 — Dismantling process:
      Week 1-Month 1: legislative repeal/amendment enacted; new filings
      redirected to the successor court. Months 1-3: pending caseload
      inventoried; hearing schedule frozen and transferred. Months 3-12:
      cases transferred to the successor court (e.g., a county court or a
      neighboring municipal court); staff reassigned; vendor and facility
      arrangements unwound. Months 12-24: records transferred per Sup.R. 26;
      final Auditor reconciliation of collections and disbursements;
      downstream notifications to the BMV, credit-reporting, and
      tenant-screening recipients of derived outputs.

9.3 — Entrenchment factors:
      - The home municipality's reliance on court-cost disbursements (Shaker
        Heights received $2,220,717 in 2024, the source of the court's
        operating funding).
      - The courthouse and its sunk infrastructure.
      - The statutory embedding of the five-community arrangement.
      - Derived outputs already propagated to the BMV, credit reporting, and
        tenant-screening systems, which persist independently of the court.
      Together these make a clean wind-down non-trivial — an R61
      anti-entrenchment consideration recorded here neutrally.

9.4 — Data disposition:
      - Personal data: retained or transferred under the Ohio Rules of
        Superintendence retention schedule (Sup.R. 26).
      - Institutional records: transferred to the successor court / archived.
      - Derived outputs (BMV suspensions, credit-reported judgments,
        tenant-screening entries): require downstream reversal or correction
        per R63/R65 (see §9.5).
      - Audit logs: retained for the statutory audit and records period.

9.5 — Downstream effect reversibility:
      Convictions and suspensions propagated to the BMV; criminal records to
      state background systems; civil judgments to credit reporting and
      garnishment; eviction judgments to tenant-screening services;
      protection orders to LEADS. CANDIDATE finding: reversal of these
      effects on termination currently runs case-by-case through statutory
      sealing/expungement (R.C. 2953.32) rather than through any automatic
      propagation-and-purge mechanism — an R63/R65 reversibility gap a
      reviewer should weigh.

9.6 — Replacement feasibility:
      Jurisdiction could be reassigned to a neighboring municipal court, a
      county court, or the Cuyahoga County Court of Common Pleas without
      destabilizing services beyond the court's authorized scope, provided
      the home-municipality funding mechanism is replaced. Structural
      barrier: the §6.4 funding arrangement, which would need a substitute
      revenue source for the host city.

9.7 — Reversibility verification:
      No public evidence indicates that dismantling has ever been rehearsed
      or simulated. The §9.1 figure is therefore an estimate, not a verified
      timeline (R43).
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): R.C. Ch. 1901 (the court exists by state statute; territory set by R.C. 1901.02); the Ohio General Assembly (statutory creation, consolidation, or abolition of municipal courts). Link: https://codes.ohio.gov/ohio-constitution/section-4.1 — "such other courts inferior to the Supreme Court as may from time to time be established by law"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The court does not "end" in the ordinary sense; it exists by state statute and changes only through legislative action altering R.C. Ch. 1901, or through a change in the judgeship by election; no self-executing sunset. (Sources are the cited Ohio Revised Code and Rules of Superintendence provisions and public court records, with the court's jurisdiction verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat legislative consolidation of municipal courts as the realistic structural-change lever rather than dissolution.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       The Ohio General Assembly creates and defines the court by statute
       (R.C. 1901.01-1901.02); the judgeship is filled by nonpartisan
       election of the voters of the five communities; the Supreme Court of
       Ohio exercises superintendence over the court.

10.2 — Date of current authorization:
       Current officeholder term began 2024-01-01 (the presiding Judge,
       first elected in 2021 to an unexpired term ending 12/31/2023, then
       re-elected unopposed in November 2023 to a full six-year term).
       ANNOTATION: the institution itself is far older — the court's roster
       of former judges begins with a judge seated in 1958, so the court
       dates to approximately 1958. The exact statutory establishment date
       was not separately verified — treat the institutional founding year as
       ASSUMPTION (~1958).

10.3 — Authorization expiration date:
       Officeholder term expires 2029-12-31 (subject to re-election).
       ANNOTATION: the institution has no statutory sunset — it does not
       expire absent legislative repeal. The absence of an institutional
       expiration is itself a structural finding under R28 (Expiration
       Default); the only periodic affirmative-authorization event is the
       six-year judicial election.

10.4 — Renewal interval:
       6 years. ANNOTATION: this is the judicial-election cycle — the only
       recurring affirmative-authorization mechanism that applies to this
       authority. The institution itself is not subject to affirmative
       renewal. 6 years is within the SCBP-09 §V bound of 1-10 years.

10.5 — Renewal evidence declaration:
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: these are authority commitments and are left unchecked in
       a third-party record. The real-world analogs are the annual report
       (R.C. 1901.14) and the annual Auditor of State audit, which evidence
       financial scope and compliance but not the framework's full five-domain
       renewal package.

10.6 — Necessity-decay acknowledgment:
       [ ] Acknowledged
       ANNOTATION: a third party cannot acknowledge R62 necessity-decay on
       the court's behalf.

10.7 — Aggregate trigger threshold:
       Number of triggers: 10
       Within window of: 90 days

10.8 — Aggregate threshold justification:
       The declared non-consenting population (§2.3) sits at roughly 63,000
       residents, placing it in the SCBP-09 §II "1,000-100,000" band (range
       5-25 in 90 days); the true exposed population is higher and may fall
       in the "100,000-1,000,000" band (range 10-50 in 90 days). A threshold
       of 10 in 90 days is valid in both bands, so the declaration is robust
       to the population-band ambiguity while keeping aggregate review
       reachable for the non-consenting population. Contestability is low —
       the value sits mid-range, not near a ceiling.

10.9 — Response time window:
       Days from a witness report filing to required public response: 30

10.10 — Response window justification (required if longer than 30 days):
        Not applicable — 30 days is the SCBP-09 §III default.
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

```
11.1 — Citizen ledger publication:
       Frequency:
       [ ] Quarterly  [x] Annually  [ ] Other:
       Content commitments — the ledger will include:
       [x] Operating expenditures (high-level)
       [x] Renewal status — (officeholder-election status is public)
       [ ] Stop events (triggers filed, responses, findings)
       [x] Structural dependency status (changes since last ledger) —
           partial; the annual report describes funding flows and
           collaborations
       [x] Other (specify): caseload by division; collections and
           disbursements by recipient
       ANNOTATION: this describes the court's actual annual-report practice
       (R.C. 1901.14), not a commitment asserted on its behalf. Appeals and
       other "stop events" are public via dockets and appellate records but
       are not compiled into a single framework-style log.

11.2 — Threshold change log:
       Within ___ days of change: not applicable.
       ANNOTATION: the court's binding thresholds are statutory; changes
       occur via legislation and Supreme Court rulemaking, logged through
       those public processes rather than by the court within a fixed window.

11.3 — Interpretation change log:
       ANNOTATION: scope is set by statute; reinterpretations occur through
       published appellate precedent, which is publicly auditable, rather
       than through a court-maintained interpretation log.

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION: the judicial election and the Supreme Court superintendence
       and discipline processes are public and structurally independent of
       this court; this reflects existing public practice rather than a
       commitment asserted by a third party.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: appeals, writs, disqualifications, and dispositions are
       publicly recorded through court and appellate dockets but are not
       consolidated into a single Mechanism-Record stop-event log.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

> Third-party convention: all five assertions are first-person commitments
> that only the authority filing about itself can make. In this
> `PUBLIC SOURCES ONLY` record they are left unchecked and the corresponding
> YAML flags are `false`.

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
Submitted by (full name): Bounded Power Framework — Registry Custodian
Role / position within or relationship to the authority: Registry custodian
   filing a third-party, AI-produced structural diagnostic from public
   sources; no relationship to or affiliation with the Shaker Heights
   Municipal Court.
Date: 2026-06-10
Contact for follow-up (email or other): WitnessMarkGitHub@proton.me
```

*Public-record line: Registered by Bounded Power Framework Registry (third-party / public sources).*

---

## Renewal Log

- v1 — 2026-06-10: Initial third-party record produced by AI from public
  sources. `filed_by: third_party`, `status: PUBLIC_SOURCES`,
  `produced_by: ai`. Filed under custodian filing plan as record 0009,
  suffix SHMC-OH.

---

## Sources (public)

- Ohio Revised Code §§ 1901.01, 1901.02, 1901.14, 1901.17, 1901.18, 1901.20,
  1901.31; 1923 (forcible entry and detainer); 1925.02 (small claims);
  2929.22, 2929.24, 2929.28 (misdemeanor sentencing); 2941.51 (counsel for
  indigent defendants); 2701.031 (affidavit of disqualification); 2953.31-.32
  (sealing/expungement); 4511.19 (OVI). Ohio Rules of Appellate Procedure;
  Rules of Superintendence (incl. Sup.R. 26, 44-47); Code of Judicial Conduct.
- Shaker Heights Municipal Court, 2024 Annual Report (the presiding Judge); court website (shakerheightscourt.org).
- Supreme Court of Ohio, judicial-system structure pages; Eighth District
  Court of Appeals (Cuyahoga County).
- Ballotpedia; Judicial Votes Count; local election reporting (2021 and 2023
  results) for officeholder-term facts.

---

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by an AI from publicly available information. It has not been reviewed, confirmed, or filed by the Shaker Heights Municipal Court. Harm thresholds, stop paths, and dependency declarations are third-party reconstructions (`produced_by: ai`), not commitments by the authority.
