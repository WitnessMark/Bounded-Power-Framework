---
mechanism_id: SCBP-REG-0068
mechanism_name: "Komenda Stołeczna Policji (Warsaw Metropolitan Police Command)"
authority_acronym: "KSP"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - criminal_justice
  - government
authority_classification: direct
country: PL
region: "Mazowieckie"
subregion: "Warsaw and 9 surrounding poviats"
primary_postal_code: "00-150"
primary_address: "Komenda Stołeczna Policji, Pałac Mostowskich, ul. Nowolipie 2, Warsaw, Poland"
primary_url: "https://policja.waw.pl"
tax_id: not_applicable
registered_date: 2026-05-25
snapshot_date: 2026-05-25
last_reviewed_date: 2026-05-26
record_version: v1
authorization_date: 1990-04-06
expiration_date: UNKNOWN
renewal_interval_years: 4
funding_types:
  - national_government_mandatory
funding_concentration_max_pct: 100
affected_party_categories:
  - general_public
  - residents_of_geographic_area
  - criminal_justice_involved
  - non_consenting_third_parties
affected_population_estimate: 3000000
non_consenting_population_estimate: 3000000
entity_size: large
geographic_specificity: multi_county
geographic_reach: "The City of Warsaw and nine surrounding poviats, Masovian Voivodeship, Poland — the territorial policing area of the Komenda Stołeczna Policji, a command of the national Police (Policja) ranked equivalent to a voivodeship command."
aggregate_threshold_count: 25
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - bodily_harm
  - agency_impairment
  - communicative_suppression
  - informational_sovereignty
algorithmic_decision_systems_used: unknown_or_partial
dependency_count_type1: 2
dependency_count_type2: 5
dependency_count_type3: 2
capture_risk_identified: true
disclosure_completeness_assertion: false
update_obligation_committed: false
discoverability_acknowledged: false
burden_of_proof_acknowledged: false
anti_weaponization_acknowledged: false
---

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party (`produced_by: ai`) from publicly available information. It has **not** been confirmed by the authority it describes. Every §4 harm threshold, stop path, exclusion, and commitment below is a third-party reconstruction from the Constitution of Poland, statute, oversight-body reports, EU/ECHR sources, and public reporting, not a declaration made by the Komenda Stołeczna Policji or the Polish Police. Matters that are under investigation, alleged, charged, or contested (the policing of the 2020–2021 Women's Strike protests; charges brought against protesters and organizers) are stated as allegations or as the findings of the body that documented them, with their status, and not as established fact; the presumption of innocence applies to individuals. An adjudicated supranational ruling (the European Court of Human Rights judgment in *Pietrzak and Others v. Poland*, 2024) is stated as fact and attributed to its correct subject (the State surveillance regime operated by the intelligence services), not to this command. Reconstructed thresholds are marked as candidates. If the authority files corrections, this record is updated in place: the banner is removed, `filed_by` flips to `authority`, and `status` flips to `ACTIVE`.

---

# Mechanism Record — Komenda Stołeczna Policji (Warsaw Metropolitan Police Command)

*Bounded Power Framework — Structural Disclosure Form (v1.0 structure)*

---

## SECTION 1 — What is this authority?

> ANNOTATION (scoping): Policing in Poland is national. This record is scoped to the **Komenda Stołeczna Policji (KSP)** — the capital-city command of the national Police (Policja), responsible for the City of Warsaw and nine surrounding poviats, ranked equivalent to a voivodeship command — as a single bounded direct authority. Command, use-of-force standards, and discipline are set nationally and are recorded as the statutory basis (§1.5) and as Type 2 dependencies and stop paths (§5–§6): the Commander-in-Chief of Police (Komendant Główny Policji), the Police Act of 6 April 1990, the Act on Direct Coercive Measures and Firearms of 24 May 2013, the Minister of Interior and Administration, and the Commissioner for Human Rights. The national special-service agencies (the Internal Security Agency ABW, the Central Anti-Corruption Bureau CBA, and the military services) are **separate institutions, not part of the Police**, and are scoped **out**; this distinction is load-bearing for §4.6 (the Pegasus spyware matter belongs to those agencies, not to the Police).
>
> ANNOTATION (register and calibration): this is a police force and therefore a high-ceiling coercive authority, but its documented harm profile is far lighter than that of a force operating outside a supranational rights order. The record states the documented matters plainly and in full, with sources and status, and does not inflate them: the live findings concern proportionality of force in assembly policing, detention practices, charging of protesters, and data handling — not lethal force. This is a deliberate contrast case to a national-police record filed in a different legal order.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      Komenda Stołeczna Policji ("KSP," "Warsaw Metropolitan Police," "Capital Police
      Command"; native label "Policja Warszawska").

1.2 — Functional description:
      KSP exercises ordinary policing authority across Warsaw and nine surrounding poviats.
      In plain functional terms it:
      - arrests and detains persons, subject to the constitutional limits on detention
        (Article 41 of the Constitution: detention may not exceed 48 hours before transfer
        to a court, which then has 24 hours to decide on provisional arrest);
      - uses force, including firearms, within the limits of the Act on Direct Coercive
        Measures and Firearms of 24 May 2013 (means must be proportionate, necessary, and
        the least burdensome effective option; firearms are a last resort);
      - conducts searches, identity checks, and seizures;
      - polices public assemblies, using crowd-control means including cordons ("kettling"),
        pepper spray, and batons;
      - operates police information and records systems (the National Police Information
        System, KSIP) in support of investigation and patrol.
      Its authority is bounded by the Constitution's rights chapter and, as an EU member-state
      body, by the EU Charter of Fundamental Rights, the EU data-protection framework (the
      GDPR and the Law Enforcement Directive 2016/680), and the European Convention on Human
      Rights. Documented allegations and findings that conduct has exceeded these limits are
      recorded in §4 and §8 with their sources and status.
      It does NOT set national police policy (the Commander-in-Chief does), prosecute (the
      public prosecution service does), adjudicate (the courts do), or conduct the operational
      surveillance reserved to the special services (§4.6 annotation).

1.3 — Authority classification:
      [x] Direct — issues binding directives; arrests, detains, searches, and uses force.
      [ ] Indirect
      [ ] Both
      ANNOTATION: the paradigmatic direct coercive authority; the minor indirect channel
      (records feeding downstream prosecution/administrative decisions) is noted in §3.5.

1.4 — Domain (select primary; mark others if applicable):
      [x] Government (primary checkbox; the form has no "criminal justice" value)
      [ ] Economic
      [ ] Technology
      [ ] Infrastructure
      [ ] Data / Information
      [ ] Education
      [ ] Healthcare
      [ ] Cultural / Religious
      [ ] Voluntary association
      [ ] Other (describe):
      ANNOTATION: the YAML records `criminal_justice` (primary) and `government`; the form's
      §1.4 list has no criminal-justice value, so Government is checked as the closest.

1.5 — Statutory or constitutional basis:
      The Police (Policja) is the national civilian police service, established by the Police
      Act of 6 April 1990 (Ustawa o Policji), formed on 10 May 1990 as the successor to the
      communist-era Citizens' Militia (Milicja Obywatelska). It operates under the Minister of
      Interior and Administration and is headed by the Commander-in-Chief of Police; use of
      force is governed by the Act on Direct Coercive Measures and Firearms of 24 May 2013.
      KSP is the command for the capital and nine surrounding poviats, ranked equivalent to a
      voivodeship command, with its headquarters at the Mostowski Palace, Nowolipie 2, Warsaw,
      district commands in each of Warsaw's seven police districts, and county commands in each
      of the nine poviats. Personal-data processing is subject to the EU framework and Polish
      implementing law, supervised in the GDPR sphere by the data-protection authority (UODO).
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): The Polish Constitution (Art. 41 - detention may not exceed 48 hours before transfer to a court, which then has 24 hours to decide on provisional arrest); the Police Act (Ustawa o Policji, 1990); the Act on Direct Coercive Measures and Firearms of 24 May 2013 (means must be proportionate, necessary, and the least burdensome effective option; firearms a last resort); KSP (Komenda Stoleczna Policji / Warsaw Metropolitan Police) policing Warsaw and nine surrounding poviats - arrest/detain, use force incl. firearms, search/ID-check/seize, police assemblies (cordons/"kettling," pepper spray, batons), and operate police information/records systems (KSIP).
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and the "direct" classification verified against the Polish constitutional and statutory framework; the command's coercive acts bind persons directly. As an EU member state, its policing is also subject to EU law and the ECHR. (Sources are the Polish Constitution (Art. 41), the Police Act and the 2013 Act on Direct Coercive Measures and Firearms, and the EU/ECHR oversight framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could scope to a single instrument (assembly policing, detention, records/surveillance); the record keeps the command-level scope.
```

---

## SECTION 2 — Who can this authority act upon?

> ANNOTATION: A police command acts upon everyone within its territory; no one opts into being policed, so substantially the entire resident and transient population of the KSP area is the non-consenting population under §2.3 (the heightened-protection class under R26).

```
2.1 — Affected party categories (select all that apply):
     [x] General public (no opt-in required to be affected)
     [x] Residents of defined geographic area — residents of Warsaw and the nine poviats.
     [ ] Customers / voluntary service users
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [x] Criminal justice involved individuals — arrestees, detainees, suspects.
     [ ] Children / minors — addressed in §2.4.
     [ ] Vulnerable populations (specify): addressed in §2.4.
     [ ] Future generations
     [x] Non-consenting third parties — the entire policed public; no one consents to being
         subject to police coercion.

2.2 — Approximate number of people directly affected:
      ASSUMPTION: on the order of 3,000,000 — Warsaw (about 1.86 million) plus the nine
      surrounding poviats, plus the daily transient population.

2.3 — Of the affected population, what number/proportion are non-consenting:
      ASSUMPTION: substantially all — on the order of 3,000,000. This governs the §10.7
      SCBP-09 §II band (the 1,000,000–100,000,000 band).

2.4 — Vulnerable population specifics:
      [x] Children (under age of majority) — minors are policed and were among those detained
          during the 2020 protests (a 17-year-old was reported held overnight); protective
          measures exist in law but are reconstructed here, not declared by the authority.
      [ ] Patients during medical care
      [x] Detained or confined persons — persons in police custody (the NPM-monitored class;
          see §4.1 on reported detention conditions).
      [ ] Persons in coercive economic relationships
      [x] Persons unable to advocate for themselves — persons held in custody, including those
          taken to stations distant from the point of detention (§4.2).
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): Residents of and visitors to Warsaw and the nine surrounding poviats; the record's affected/non-consenting estimates.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is the people of the Warsaw metropolitan policing area; the relationship is non-consenting. The figure anchors the §10.7 threshold range. (Sources are the Polish Constitution (Art. 41), the Police Act and the 2013 Act on Direct Coercive Measures and Firearms, and the EU/ECHR oversight framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could scope to those subject to a specific operation; the record uses the command-area reach.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      [ ] Single municipality
      [ ] Multi-municipality
      [ ] Single county/parish
      [x] Multi-county — the City of Warsaw (a city with poviat rights) and nine surrounding
          poviats, in the Masovian Voivodeship.
      [ ] Single state/province
      [ ] Multi-state
      [ ] Single nation
      [ ] Multi-national
      [ ] Global
      ANNOTATION: KSP sits within the national Policja; national command and standards are in §1.5 and §6.

3.2 — Coercive ceiling:
      The lawful strongest actions are arrest, detention, search and seizure, and the use of force.
      At their lawful limit:
      - arrest and detain a person, with detention not exceeding 48 hours before transfer to a
        court (which then has 24 hours to decide on provisional arrest), under Article 41 of the
        Constitution;
      - use force or firearms only where proportionate, necessary, and the least burdensome
        effective measure, under the Act on Direct Coercive Measures and Firearms of 24 May 2013;
      - police and, where lawful, disperse assemblies using graduated crowd-control means.
      It may NOT lawfully torture or subject anyone to inhuman or degrading treatment (Article 40,
      Constitution; Article 3 ECHR), detain beyond the constitutional limits, use disproportionate
      force, or suppress lawful assembly or expression.
      ANNOTATION: this states the lawful ceiling per SCBP-09 §VIII. Documented allegations that
      the command exceeded the proportionality limit in assembly policing and detention are
      recorded in §4 with their sources and status.

3.3 — Resource ceiling:
      Maximum operating budget: UNKNOWN for KSP specifically; funded from the national Police
      budget (about 12 billion PLN nationally in 2022). KSP's share is not separately public.
      Maximum staff (FTE): nearly 10,000 police officers and about 2,000 civilian staff (KSP),
      one of the largest commands in Poland; the national Policja fields about 93,600 officers
      (June 2024).
      Maximum data systems and data volume: the National Police Information System (KSIP) and
      custody/records systems; volumes UNKNOWN.

3.4 — Explicit exclusions — what this authority may NOT do (constitutional/statutory limits):
      [x] Geographic exclusions: authority is territorial to the KSP area; national deployment
          requires national command.
      [x] Action exclusions: may not torture or inflict inhuman/degrading treatment (Article 40);
          may not detain beyond the Article 41 limits; may not use disproportionate force.
      [x] Data exclusions: personal-data processing is bound by the EU GDPR and Law Enforcement
          Directive 2016/680 and Polish implementing law, with UODO supervision in the GDPR sphere.
      [x] Procedural exclusions: identity checks and arrests require a lawful basis; assemblies are
          constitutionally protected.
      [ ] Temporal exclusions:
      [x] Other exclusions: may not conduct the operational/covert electronic surveillance that
          Polish law assigns to the special services; may not impose punishment (a court function).
      ANNOTATION: these are the constitutional/statutory/EU limits, reconstructed by a third party,
      not the authority's own declared §3.4 commitments. Documented allegations of breach are in §4/§8.

3.5 — Indirect influence boundaries:
      Classified Direct (§1.3). The minor indirect channel: police records (KSIP) and identity-check
      data shape downstream prosecution and administrative-fine decisions by other bodies (see §4.6 on
      the transmission of protesters' identity data to the sanitary inspectorate).

3.6 — Anti-proxy declaration:
      Reconstructed concern (R66, R74): two documented practices function as proxies that evade
      assembly and liberty safeguards — (a) checking the identity of, and recording, persons merely
      walking toward a demonstration, and forwarding that data to an administrative body to impose
      fines, achieving a penalty for assembly without a charge; and (b) transporting detainees to
      stations far from the point of detention, which lengthens deprivation of liberty and impedes
      access to counsel without formally extending detention. Recorded as reconstructed anti-proxy
      findings tied to documented allegations (§4.2, §4.5), not asserted as declared policy.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): The Constitution and the Police Act (arrest and detain within the 48-hour constitutional limit; use force including firearms within the 2013 Act's proportionality/necessity/last-resort limits; search, ID-check, and seize; police assemblies with crowd-control means; operate police records/information systems); the bounds of the Constitution, the 2013 coercive-measures Act, and (as an EU member) EU law and the ECHR.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is ordinary policing power - arrest, force incl. firearms, search/seizure, assembly policing, and records - bounded by the Constitution's 48-hour limit, the 2013 Act's use-of-force standard, and EU/ECHR law. (Sources are the Polish Constitution (Art. 41), the Police Act and the 2013 Act on Direct Coercive Measures and Firearms, and the EU/ECHR oversight framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could single out firearms use and assembly policing as the heaviest edges; the record records them within the policing ceiling.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION: Thresholds below are third-party reconstructions, stated as candidate measurable conditions anchored to the 2013 proportionality standard and to the monitoring mandate of the National Mechanism for the Prevention of Torture (NMPT/KMPT, operated by the Commissioner for Human Rights under OPCAT). Documented conduct is stated with its source and legal status. Several matters are charges or oversight findings, not adjudicated facts.

```
4.1 — Bodily harm threshold:
      Threshold (candidate, measurable): a stop review is warranted upon documented use of force in
      assembly policing or arrest that exceeds the proportionality/necessity/least-burdensome standard
      of the 2013 Act (e.g., pepper spray at close range, expandable batons, or physical force against
      compliant or non-resisting persons), or upon detention conditions that the NMPT documents as
      ill-treatment. Documented record (with sources and status):
      - DOCUMENTED BY THE OVERSIGHT BODY (stated with attribution): after the 2020 Women's Strike
        protests, the Commissioner for Human Rights' National Mechanism for the Prevention of Torture
        reported, from interviews with detainees at police stations, accounts of beatings, personal
        searches, the use of gas and handcuffs, and verbal abuse.
      - DOCUMENTED BY RIGHTS ORGANIZATIONS (stated with attribution): Amnesty International, Human Rights
        Watch, and the CIVICUS Monitor reported pepper spray used at close range, hours-long cordoning
        ("kettling"), and, on 18 November 2020, plain-clothes anti-terrorist officers within the crowd,
        one of whom was recorded striking a person with an expandable baton. The then-Commissioner for
        Human Rights publicly criticized these practices.
      - STATUS: these are oversight findings and documented allegations. The Control Bureau of the
        National Police Headquarters investigated allegations; this record does not assert any officer
        conviction. No pattern of lethal force is alleged.
      [ ] Not applicable

4.2 — Agency impairment threshold:
      Threshold (candidate, measurable): a stop review is warranted upon hours-long cordoning that
      confines non-arrested persons; identity checks of persons not engaged in unlawful conduct as a
      condition of leaving an assembly; or transporting detainees to stations distant from the point of
      detention. Documented record: the Commissioner for Human Rights and the CIVICUS Monitor documented
      cordoning of demonstrators for hours, ID checks as a condition of release from a cordon, and the
      practice of taking detainees to stations dozens of kilometres away. Stated as oversight findings
      and documented allegations.
      [ ] Not applicable

4.3 — Ecological damage threshold:
      Reversible sub-threshold cost (measurable condition that triggers stop review):
      [x] Not applicable — justification: policing carries no ecological authority.
      Irreversible ecological floor (R82): any activity that could authorize, cause, or
      accumulate toward crossing a defined irreversible ecological threshold:
      [x] None — basis: a metropolitan police command has no physical operations, emissions,
      land use, or resource extraction by which an irreversible ecological threshold could be
      crossed. A contesting party may file a Challenge under SCBP-08.

4.4 — Generational binding threshold:
      [x] Not applicable — justification: the command creates no financial or contractual obligation
      binding future generations. Long-duration effects on individuals (records) are recorded under §4.6.
      A contesting party may file a Challenge under SCBP-08.

4.5 — Communicative suppression threshold:
      Threshold (candidate, measurable): a stop review is warranted upon policing that suppresses lawful
      assembly or expression — declaring lawful assemblies "illegal," conditioning movement on identity
      disclosure, or pursuing disproportionate charges against participants or organizers. Documented
      record: police vehicles broadcast that assemblies were "illegal" during 2021 protests; participants
      were charged with offences including taking part in "illegal gatherings," insulting officers, and
      breaching COVID-era sanitary rules; the Women's Strike organizer Marta Lempart reported about a
      dozen proceedings initiated against her; the activist known as Margot and others were arrested in
      connection with protest activity. Amnesty International characterized several such charges as
      disproportionate. Stated as charges and contested matters with their status; the presumption of
      innocence applies.
      [ ] Not applicable

4.6 — Informational sovereignty threshold:
      Threshold (candidate, measurable): a stop review is warranted if police data systems (KSIP and
      custody records) retain identifying data beyond stated necessity, or if identity data collected at
      assemblies is transmitted for purposes beyond policing. Documented record: the CIVICUS Monitor and
      civil-society lawyers reported that identity data taken from demonstrators was forwarded to the
      State Sanitary Inspectorate to support administrative fines (up to 30,000 PLN). The EU framework
      (GDPR; Law Enforcement Directive 2016/680) and UODO supervision apply.
      CORRECT-ATTRIBUTION NOTE (R72, accuracy guard): the Pegasus spyware deployed against 578 people in
      Poland (2017–2022) was used by the Central Anti-Corruption Bureau and the intelligence services
      (ABW, SKW), **not** by the Police; in 2024 the Prosecutor General reported this to Parliament, and
      in *Pietrzak and Others v. Poland* (2024) the European Court of Human Rights found the State's
      surveillance regime in breach of Article 8 ECHR. These matters concern the special services and are
      out of scope for this command; they are recorded here only to prevent misattribution.
      [ ] Not applicable

4.7 — Additional harm thresholds (any harm category not covered above):
      None declared as a separate category. ANNOTATION: the documented identity/viewpoint dimension of the
      2020–2021 policing (concentration on a particular protest movement and on LGBT activists) is recorded
      under §4.5 (communicative suppression) rather than as a separate chronic-asymmetry category, because
      the public sources do not establish a structural socioeconomic distributional asymmetry of the kind
      that category denotes. Honest calibration, per the §1 register annotation.

4.8 — Threshold change-log commitment (per R08):
      [ ] Yes — committed
      [x] Cannot commit — explain: this is a third-party record; a change-log commitment is a first-person
          commitment only the authority can make. The use-of-force framework is set in the 2013 Act and
          national regulations; no public command-level harm-threshold change log was located.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — The Polish courts; The Commissioner for Human Rights and the National Mechanism for the Prevention of Torture; Supranational European courts and mechanisms (ECtHR, CJEU, EU rule-of-law); none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — The Polish courts; The Commissioner for Human Rights and the National Mechanism for the Prevention of Torture; Supranational European courts and mechanisms (ECtHR, CJEU, EU rule-of-law); none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — The Polish courts; The Commissioner for Human Rights and the National Mechanism for the Prevention of Torture; Supranational European courts and mechanisms (ECtHR, CJEU, EU rule-of-law); none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — The Polish courts; The Commissioner for Human Rights and the National Mechanism for the Prevention of Torture; Supranational European courts and mechanisms (ECtHR, CJEU, EU rule-of-law); none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] Could affect — pathway: communicative-suppression pathway declared in §4.5; safeguard: independent stop paths declared in §5 — The Polish courts; The Commissioner for Human Rights and the National Mechanism for the Prevention of Torture; Supranational European courts and mechanisms (ECtHR, CJEU, EU rule-of-law); none may rely on an emergency/necessity exception (R83).
      f) Freedom from Structural Entrapment (R89):
         [x] No effect — basis: §4.4 not applicable; no binding of successors.
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 R82 none and no generational binding.

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption Rule), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): AI-reconstructed candidates targeting EXCESS harm above lawful policing: death/serious injury from disproportionate force or firearms (against the 2013 Act's floor); detention beyond the 48-hour limit; excessive force or unlawful "kettling" in assembly policing (a documented concern in Poland, e.g., the 2020-2021 protest-policing episodes); and data/surveillance overreach via police records systems (EU data-protection limits). Measured against the statutory floor, not the authorized function.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates following the framework's convention of targeting excess harm - disproportionate force, over-long detention, assembly-policing excess, and data overreach - measured against the 2013 Act and constitutional floor. (Sources are the Polish Constitution (Art. 41), the Police Act and the 2013 Act on Direct Coercive Measures and Firearms, and the EU/ECHR oversight framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight assembly-policing force as the most salient recent concern; the record records it among the excess-harm thresholds.
```

---

## SECTION 5 — What stops it?

> ANNOTATION: KSP sits inside a supranational rights order, so its strongest stop paths include external European courts that no domestic actor controls — the principal structural contrast with a national police force outside such an order. The honest qualification is that during 2015–2023 Poland experienced a documented rule-of-law contraction (including the merger of the Prosecutor General with the Justice Minister, which compromised prosecutorial independence); reforms began after the change of government in December 2023. Independence and effectiveness are recorded separately.

```
STOP PATH 1 — The Polish courts
  Who can activate it: any person, through detention review, administrative-court and criminal
    proceedings, and civil suits; officers can be prosecuted for offences.
  Trigger condition: both — unlawful arrest, force, or detention (threshold-based) and a judicial
    decision (judgment-based).
  What "stopped" means: release, acquittal of wrongly charged protesters, exclusion of unlawful
    measures, damages, or conviction of officers.
  Independence justification: structurally independent of the police. ANNOTATION: judicial
    independence was strained by the 2015–2023 reforms (the disciplinary-chamber controversy) and is
    the subject of post-2023 restoration; the courts nonetheless functioned as a check throughout.
  Post-stop review process and timeline: ordinary judicial timelines.

STOP PATH 2 — The Commissioner for Human Rights and the National Mechanism for the Prevention of Torture
  Who can activate it: any person, by complaint; the Commissioner (Rzecznik Praw Obywatelskich) is an
    independent constitutional ombudsman, and its NMPT (KMPT) is the OPCAT national preventive mechanism
    with a mandate to visit places of detention.
  Trigger condition: threshold-based — complaints, or detention monitoring.
  What "stopped" means: documented findings, recommendations, and referrals; the Commissioner publicly
    documented and criticized the 2020–2021 protest-policing practices.
  Independence justification: a separate constitutional body, not under police or ministerial command.
  Post-stop review process and timeline: per the Commissioner's statutory mandate.

STOP PATH 3 — Supranational European courts and mechanisms (ECtHR, CJEU, EU rule-of-law)
  Who can activate it: any person, after exhausting domestic remedies, before the European Court of Human
    Rights (Article 34 ECHR); national courts may refer EU-law questions to the Court of Justice of the EU;
    EU institutions operate rule-of-law mechanisms binding on Poland as a member state.
  Trigger condition: both — a Convention or EU-law violation (threshold-based) and a court judgment
    (judgment-based). A live example is *Pietrzak and Others v. Poland* (2024), an Article 8 ruling on the
    State surveillance regime.
  What "stopped" means: binding judgments requiring Poland to remedy violations and, prospectively, to
    change law or practice.
  Independence justification: fully external to the Polish state — the principal contrast with a force
    outside any supranational order.
  Post-stop review process and timeline: ECtHR/CJEU timelines (years).

  ANNOTATION (additional checks): the public prosecution service (charging officers) — with the
  independence caveat above for 2016–2023; the Police internal-affairs bureau (Biuro Spraw Wewnętrznych
  Policji), which is internal and is NOT counted toward the three independent paths; the data-protection
  authority (UODO) for §4.6 matters; the Sejm and Senate; and a free press and civil society (the Helsinki
  Foundation for Human Rights; women's-rights and civil-development organizations).

5.4 — Penalty for activating stop:
      [ ] Confirmed — no penalty applies
      [x] Exception claimed — describe specifically: de jure, assembly, complaint, and petition rights are
          protected under the Constitution, the EU Charter, and the ECHR (R15, R33). De facto, rights
          organizations and the Commissioner documented disproportionate charges against protest organizers
          and participants during 2020–2021 (for "illegal gatherings," insulting officers, and sanitary-rule
          breaches), characterized by Amnesty International as a chilling response to protected assembly. The
          gap between the no-penalty rule and the documented charging practice is a structural finding under
          R15/R33. Stated as charges and contested matters, not adjudicated wrongdoing.

5.5 — Stop-path independence verification:
      [x] Yes — explain how: the courts, the Commissioner/NMPT, and the European courts can each act without
          the command's cooperation. ANNOTATION: independence is satisfied and, via the European courts,
          unusually strong; the 2015–2023 contraction of prosecutorial and judicial independence is a recorded
          effectiveness/independence caveat (R32/R03), partly addressed by post-2023 reforms.
      [ ] No

5.6 — Civic trigger acknowledgment (per SCBP-08):
      [ ] Acknowledged
      ANNOTATION: left unchecked per the third-party convention.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): The courts (the 48-hour rule, judicial review of detention, criminal liability for excess force); the Polish Commissioner for Human Rights (Rzecznik Praw Obywatelskich / RPO, the ombudsman); the prosecution service; EU law and the European Court of Human Rights (Strasbourg); the Constitution.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the courts, the RPO ombudsman, the prosecution service, and EU/ECHR review - the supranational layer being distinctive to an EU member state. (Sources are the Polish Constitution (Art. 41), the Police Act and the 2013 Act on Direct Coercive Measures and Firearms, and the EU/ECHR oversight framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note EU/ECHR review is slow and external; the record records the domestic courts and the RPO as the front-line stops.
```

---

## SECTION 6 — What does it depend on?

> ANNOTATION: Dependencies below are reconstructed from public sources and limited to what is known and stop-path- or auditability-relevant.

```
6.1 — Type 1 dependencies (operational extensions acting under this authority):
      1. Prevention Police units (Oddział Prewencji Policji) deployed in Warsaw crowd-control operations
         under KSP command. Compensation: [x] Other — public salaried officers deployed under command.
      2. Independent Anti-Terrorist Subunits of Police (SPAP) and related specialist units when deployed
         into KSP operations. Compensation: [x] Other — public salaried officers deployed under command.

6.2 — Type 2 dependencies (independent authorities with a structural relationship):
      1. Commander-in-Chief of Police / National Police Headquarters — national command (upstream).
      2. Minister of Interior and Administration (MSWiA) — ministerial oversight (upstream).
      3. The public prosecution service (prokuratura) — charging decisions (with the 2016–2023
         independence caveat in §5).
      4. The courts — detention review, warrants, criminal and administrative proceedings.
      5. The Commissioner for Human Rights / NMPT — independent oversight and detention monitoring.

6.3 — Type 3 dependencies (infrastructure whose failure would compromise stop paths or auditability):
      1. The National Police Information System (KSIP) and custody/records systems — if records are
         unavailable or withheld, oversight and complaint adjudication are impaired.
      2. Operational recording (any CCTV/body-worn or incident footage) — footage availability bears on
         independent review of use-of-force incidents (the 18 November 2020 baton incident was established
         largely through recordings).

6.4 — Capture risk identification:
      [ ] No
      [x] Yes — identify and describe the structural risk: the command structure is susceptible to political
          direction. Police leadership is appointed by the executive and, in practice, turns over with
          governments (the Commander-in-Chief changed in March 2024 following the December 2023 change of
          government); during 2016–2023 prosecutorial independence was compromised by the merger of the
          Prosecutor General with the Justice Minister, and the 2020–2021 protest policing was widely
          characterized as politically directed. This is an R03/R12 institutional-capture finding — political
          direction and a compromised accountability channel — distinct from financial capture. ANNOTATION:
          `funding_concentration_max_pct` is recorded as 100 because, like any police force, KSP is funded
          ~entirely from the national budget; this is ordinary government funding, not the capture finding.

6.5 — Reversibility-affecting dependencies:
      The records systems (KSIP) and the political-direction susceptibility (§6.4); the EU/ECHR overlay is a
      reversibility *aid* rather than a barrier, providing external correction (§9).

6.6 — Coordination disclosures:
      KSP coordinates with national HQ and, in major operations, with national special units. The special
      services (ABW, CBA, military services) are separate institutions and are not coordinated extensions of
      this command (§4.6 note).

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: left unchecked per the third-party convention.

6.8 — External authority operationalization (R72):
      - Administrative fines: identity data collected by police at assemblies was forwarded to the State
        Sanitary Inspectorate, which imposed fines — an external body acting on a police-supplied input; the
        affected person experiences a fine arising from a police identity check (§4.5, §4.6).
      ANNOTATION: per SCBP-09 §IX-B the four elements apply; precise data-flow terms not fully public are
      flagged UNKNOWN.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): The Constitution and the Police Act (authority); the national government and the Komendant Glowny Policji (command, funding); the courts (to try those it charges); records/IT infrastructure; public legitimacy.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: constitutional/statutory authority, national command and funding, the courts, the records infrastructure, and public legitimacy. (Sources are the Polish Constitution (Art. 41), the Police Act and the 2013 Act on Direct Coercive Measures and Firearms, and the EU/ECHR oversight framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note policing by consent depends on public legitimacy; the record records it.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      Reconstructed; for each: aggregate / individual / methodology publication (Y/N).
      - Reported crime and clearance statistics. Aggregate: Y (national reporting). Individual: N. Methodology: partial.
      - Arrest, detention, and identity-check records (KSIP). Aggregate: partial. Individual: N. Methodology: N.
      - Use-of-force and complaint data. Aggregate: partial (Commissioner/NMPT and NGO reporting fill gaps).
        Individual: N. Methodology: N.
      ANNOTATION: the absence of comprehensive published command-level use-of-force data — with the gap filled
      by the Commissioner/NMPT and NGOs — is an R79/R67 finding, though materially smaller than in higher-harm
      contexts.

7.2 — Indirect signals:
      Reconstructed: assembly-policing posture and political direction (§6.4) shape outcomes beyond formal
      metrics and are not documented in a way that explains observed outcomes (R79).

7.3 — Algorithmic decision systems:
      [x] Unknown / partial — Polish police use various ICT and analytics tools, and KSIP is the records
          backbone, but no automated decision system making determinations about individuals at KSP is publicly
          established; error rates, human-review, and audit interfaces are not public. Recorded as
          `unknown_or_partial`. (Pegasus is a special-services matter, not a KSP system — §4.6.)
      [ ] Yes  [ ] No

7.4 — Outcome-versus-declaration check:
      [ ] Committed
      [x] Cannot commit — explain: a first-person commitment only the authority can make; left per the
          third-party convention.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): Detention and use-of-force data; complaint records; RPO and court reports; assembly-policing records.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are detention and use-of-force data, complaints, and RPO/court reports - the ombudsman's and courts' findings being key external signals. (Sources are the Polish Constitution (Art. 41), the Police Act and the 2013 Act on Direct Coercive Measures and Firearms, and the EU/ECHR oversight framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note independent RPO data is more reliable than internal figures; the record records both.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      Reconstructed: external. The Commissioner for Human Rights/NMPT, the courts, the Sejm and Senate, the
      data-protection authority (UODO), the European courts, the press, and civil society (the Helsinki
      Foundation for Human Rights) monitor and document police conduct. No internal automated drift trigger
      specific to KSP was located.

8.2 — Capture risk monitoring:
      Reconstructed: the political-direction susceptibility (§6.4) is monitored by Parliament, the press, and
      civil society, and is the subject of post-2023 rule-of-law restoration; UODO supervises data processing.

8.3 — Audit interfaces:
      - Published proactively: national crime statistics; the use-of-force legal framework; Commissioner/NMPT
        reports; ECtHR/CJEU judgments.
      - Available on request: records under the access-to-public-information regime, subject to exemptions.
      - Restricted: operational, security, and personal-data records.

8.4 — Adversarial exposure (R81):
      Comparatively strong. The legal framework, oversight findings, NMPT reports, and European judgments are
      public and evaluable. Gaps: comprehensive command-level use-of-force data (§7.1) and the outcomes of
      internal investigations into the 2020–2021 policing.

8.5 — Known structural failure modes:
      Reconstructed and documented: (a) disproportionate force and cordoning in assembly policing (2020–2021);
      (b) identity checks and data transfer used to penalize assembly (§4.5–§4.6); (c) susceptibility to
      political direction (§6.4); (d) detention practices (distant transport; conditions) documented by the NMPT.

8.6 — Trade-secret / confidentiality declarations:
      Reconstructed: confidentiality is asserted for operational, security, and personal-data records. Where it
      prevents independent evaluation of force or detention, it is an R67-floor concern (§7.1, §8.4).
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): The courts; the RPO (ombudsman); the prosecution service; the European Court of Human Rights and EU bodies; Parliament; the press and civil society.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from the courts, the RPO, the prosecution service, the ECtHR and EU bodies, Parliament, and the press/civil society - EU membership adds a supranational oversight layer. (Sources are the Polish Constitution (Art. 41), the Police Act and the 2013 Act on Direct Coercive Measures and Firearms, and the EU/ECHR oversight framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the supranational ECHR layer is a distinctive external check; the record records it.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      A capital police command is not "dismantled" but reformed or restructured through statutory change and
      national command decisions; a reasonable estimate for a structural reorganization is 1–3 years. The
      policing function persists under any successor structure. ANNOTATION: the 1990 replacement of the
      Citizens' Militia by the Policja is a worked example of a deliberate democratic re-founding of the
      Polish police.

9.2 — Dismantling process:
      Reconstructed: statutory amendment of the Police Act or ministerial/command reorganization; reassignment
      of personnel and units; transfer or decommissioning of records systems under the EU/Polish data-protection
      regime.

9.3 — Entrenchment factors:
      Moderate-to-high as a national security institution, but materially mitigated by the EU/ECHR overlay,
      which supplies external correction the institution cannot disable, and by the demonstrated capacity for
      government-driven leadership and policy change (2024). Under R61, the entrenchment concern is the
      political-direction susceptibility (§6.4) rather than irreversibility.

9.4 — Data disposition:
      - Personal data (arrest, identity-check, KSIP): handled under the GDPR/Law Enforcement Directive and
        Polish implementing law; retention limits apply but command-specific schedules were not located.
      - Institutional records: archived or transferred.
      - Derived outputs (records, administrative-fine referrals): would persist and require correction/expungement
        so individuals are not bound by an effect of an ended structure (R60, R63, R65).
      - Audit logs and case files: preserved for oversight and successor use.

9.5 — Downstream effect reversibility:
      Propagated effects include police records and any administrative fines arising from assembly identity
      checks. Reversal requires correction/expungement of records and reversal of fines found unlawful; Polish
      and European courts provide the mechanism (R63, R65).

9.6 — Replacement feasibility:
      High: the policing function can be restructured (as in 1990) without ending public-safety provision; the
      barriers a successor inherits are institutional scale and the political-direction susceptibility (R51, R61).

9.7 — Reversibility verification:
      Partially demonstrated. The 1990 re-founding shows institutional restructuring is feasible; the 2024
      leadership change and post-2023 rule-of-law reforms show course-correction in practice; the European
      courts provide a verified external correction channel (e.g., the 2024 Article 8 ruling on the State
      surveillance regime). Verified more strongly than in a context lacking supranational review (R43).
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): The command persists under the Police Act; its officers are subject to discipline and prosecution; structural change requires statutory action; no sunset.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The command does not "end" in the ordinary sense; individual officers are subject to discipline and prosecution, while structural change requires statutory action. (Sources are the Polish Constitution (Art. 41), the Police Act and the 2013 Act on Direct Coercive Measures and Firearms, and the EU/ECHR oversight framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat statutory reform as the realistic structural-change lever.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       The Police is established by the Police Act of 6 April 1990 (formed 10 May 1990) under the Minister of
       Interior and Administration (Tomasz Siemoniak as of 2024; ministers change). The Commander-in-Chief of
       Police is Insp. Gen. Marek Boroń (since 21 March 2024), appointed by the Prime Minister on the Minister's
       nomination. KSP operates under the national command; its head is the Komendant Stołeczny Policji
       (incumbent UNKNOWN — not confirmed in public sources reviewed; annotate at filing).

10.2 — Date of current authorization:
       2010 — n/a; use 1990-04-06 (the Police Act). The institution is standing, with no fixed re-authorization
       date. ANNOTATION: KSP as the capital command exists under this national framework; the YAML
       `authorization_date` records the Police Act date.

10.3 — Authorization expiration date:
       UNKNOWN / none. ANNOTATION: under R28/R57 the absence of an expiration is a structural finding. Unlike
       some national-police models, Polish police commanders serve without a fixed statutory term, so there is
       no leadership-term re-decision cycle; see §10.4.

10.4 — Renewal interval:
       4 years (reconstructed). ANNOTATION: the institution does not expire and police commanders have no fixed
       term; 4 years is a third-party characterization keyed to the parliamentary/electoral cycle, after which
       police leadership and policy effectively turn over with governments (as in 2024). It falls within the
       SCBP-09 §V bound of 1–10 years and is not an authority-declared renewal commitment.

10.5 — Renewal evidence declaration (per SCBP-03 §5.1, R47):
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: left unchecked per the third-party convention. In practice Commissioner/NMPT reports, court
       and ECtHR judgments, and national reporting supply substantial scope and harm-compliance evidence.

10.6 — Necessity-decay acknowledgment (R62):
       [ ] Acknowledged
       ANNOTATION: left unchecked per the third-party convention.

10.7 — Aggregate trigger threshold:
       Number of triggers: 25
       Within window of: 90 days
       (Per SCBP-09 §II: the declared non-consenting population of ~3,000,000 falls in the 1,000,000–100,000,000
       band, for which the bounds are minimum 25-in-90-days and maximum 250-in-90-days. The declared value sits
       at the band floor, reflecting the lighter documented harm profile.)

10.8 — Aggregate threshold justification:
       The non-consenting population governs the band (SCBP-09 §II). For a command policing about three million
       non-consenting people with a lighter documented harm profile, a band-floor threshold of 25-in-90-days keeps
       aggregate review reachable while filtering noise. `aggregate_threshold_contestability` is `low`.

10.9 — Response time window:
       30 days (the SCBP-09 §III default; within the 7–90 day bound).

10.10 — Response window justification (required if longer than 30 days):
        Not applicable — the declared window is the 30-day default.
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

> ANNOTATION: Items below describe what is published in practice (observable from public sources). Forward commitments are first-person and are left unchecked per the third-party convention.

```
11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly  [x] Annually  [ ] Other:
       Content commitments — published in practice:
       [x] Operating expenditures (high-level) — through the national budget and Police reporting
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings) — the Commissioner/NMPT and courts publish some
       [ ] Structural dependency status
       [x] Other: national crime statistics; the use-of-force legal framework
       ANNOTATION: characterizes existing publication practice; the use-of-force data gap is noted in §7.1.

11.2 — Threshold change log:
       No command harm-threshold change log exists, because no command harm thresholds have been declared (§4).
       The use-of-force framework is set in the 2013 Act and national regulations. Window: not applicable.

11.3 — Interpretation change log:
       No public command-level interpretation change log was located (R16 gap).

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION: the Commander-in-Chief's appointment is public; left unchecked as a forward commitment per
       the third-party convention.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: registry-side commitment; left unchecked per the third-party convention. The Commissioner and
       the courts maintain their own records.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

> Filer note: this is a third-party (`PUBLIC SOURCES ONLY`) record. All five assertions are first-person commitments only the authority can make; per the framework's third-party convention all five boxes are left unchecked and all five YAML flags are `false`.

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
Submitted by (full name): Third-party structural analysis, produced by an AI (Claude) from public sources using
  the Bounded Power Framework AI Registration Bundle.
Role / position within or relationship to the authority: None. Not affiliated with, authorized by, or speaking for
  the Komenda Stołeczna Policji or the Polish Police. Independent third-party diagnostic.
Date: 2026-05-25
Contact for follow-up (email or other): Registry custodian of record. The custodian supplied the sequential number
  0068 from the filing plan; it appears in the mechanism_id, the filename (SCBP-REG-0068-KSP-PL.md), and any in-body
  reference.

────────────────────────────────────────────────────────────────────────────
REVIEWER NOTES / OPEN ITEMS  (custodian-facing; not part of the published record)
   — Demonstration of the consolidated punch-list convention. This block collects, in one place, the
     judgment calls and verification items otherwise scattered as inline ANNOTATIONs above, so a maintainer
     can clear them before upgrading status from PUBLIC_SOURCES. It is metadata, like the rest of §13, and
     is not part of the public-facing Mechanism Record.

   VERIFY BEFORE UPGRADE:
   [ ] §10.1 — KSP commander (Komendant Stołeczny Policji) left UNKNOWN; confirm the incumbent and date.
   [ ] §10.1 — Interior Minister given as Tomasz Siemoniak "as of 2024"; confirm current holder at filing.
   [ ] §4 — All 2020–2021 protest-policing items are oversight findings / contested charges, NOT adjudicated
           officer misconduct; confirm none has since been adjudicated (which would move it to stated fact).
   [ ] §4.6 / §6 — Pegasus is attributed to the CBA/ABW/SKW (special services), explicitly NOT the Police;
           confirm this attribution is preserved through any future edits (correct-entity guard).
   [ ] §2.2–§2.3 — Population (~3,000,000) is an ASSUMPTION (Warsaw + 9 poviats); reconcile against the
           current KSP-area figure.
   [ ] §10.4 — renewal_interval_years = 4 is a RECONSTRUCTED proxy (electoral cycle), since Polish police
           commanders have no fixed term; flag as a framework characterization, not a statutory fact.

   SCOPE NOTES:
   - Scoped to KSP as the capital territorial command; the special services (ABW, CBA, military) are separate
     institutions, scoped out. National command/standards/oversight recorded as basis + Type 2 deps.
   - Deliberate contrast case to SCBP-REG-0067 (a national-police command outside a supranational rights order):
     same machinery, EU/ECHR external stop paths (§5 PATH 3), lighter documented harm profile (§1, §4).
────────────────────────────────────────────────────────────────────────────
```

> *Note: Only "Registered by [authority name]" appears in the public record; submitter contact details and the Reviewer Notes block above are retained by the registry for follow-up only. This record is `filed_by: third_party` and is not registered by the authority.*

---

> **PUBLIC SOURCES ONLY** — Third-party Mechanism Record produced by AI (`produced_by: ai`) from public sources. Not confirmed by the Komenda Stołeczna Policji or the Polish Police. Harm thresholds, stop paths, exclusions, and commitments are third-party reconstructions and candidates, not the authority's declarations. The 2020–2021 protest-policing matters are stated as oversight findings or contested charges with their status, not as adjudicated facts, and the presumption of innocence applies to all individuals. The Pegasus spyware matter is attributed to the special services (CBA, ABW, SKW), not to the Police, and the 2024 European Court of Human Rights ruling (*Pietrzak and Others v. Poland*) concerns the State surveillance regime, not this command. If the authority files corrections, this record is updated in place and the banner removed.
