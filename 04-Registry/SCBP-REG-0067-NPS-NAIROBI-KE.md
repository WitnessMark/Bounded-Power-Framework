---
mechanism_id: SCBP-REG-0067
mechanism_name: "National Police Service of Kenya — Nairobi Regional Police Command"
authority_acronym: "NPS"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - criminal_justice
  - government
authority_classification: direct
country: KE
region: "Nairobi"
subregion: "Nairobi City County"
primary_postal_code: 00100
primary_address: "Nairobi Regional Police Command, under National Police Service Headquarters, Vigilance House, Harambee Avenue, Nairobi, Kenya"
primary_url: "https://www.nationalpolice.go.ke"
tax_id: not_applicable
registered_date: 2026-05-25
snapshot_date: 2026-05-25
last_reviewed_date: 2026-05-26
record_version: v1
authorization_date: 2010-08-27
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
affected_population_estimate: 5000000
non_consenting_population_estimate: 5000000
entity_size: large
geographic_specificity: single_county
geographic_reach: "Nairobi City County, Kenya — the territorial policing area of the Nairobi Regional Police Command, operating within the national command of the National Police Service."
aggregate_threshold_count: 30
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - bodily_harm
  - agency_impairment
  - communicative_suppression
  - informational_sovereignty
  - chronic_asymmetry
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

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party (`produced_by: ai`) from publicly available information. It has **not** been confirmed by the authority it describes. Every §4 harm threshold, stop path, exclusion, and commitment below is a third-party reconstruction from the Constitution of Kenya, statute, oversight-body reports, and public reporting, not a declaration made by the National Police Service. Adjudicated and entered matters (the 2022 murder convictions in the Willie Kimani case) are stated as fact with their proceedings named. Matters that are under investigation, alleged, or charged but not adjudicated (the 2024–2025 protest deaths; the 2025 death in custody of Albert Ojwang; abductions and enforced disappearances) are stated as allegations or as findings of the body that documented them, with their status, and not as established fact; the presumption of innocence applies to individuals. Reconstructed thresholds are marked as candidates. If the authority files corrections, this record is updated in place: the banner is removed, `filed_by` flips to `authority`, and `status` flips to `ACTIVE`.

---

# Mechanism Record — National Police Service of Kenya, Nairobi Regional Police Command

*Bounded Power Framework — Structural Disclosure Form (v1.0 structure)*

---

## SECTION 1 — What is this authority?

> ANNOTATION (scoping): Policing in Kenya is national. This record is scoped to the **territorial policing command for Nairobi** — the Nairobi Regional Police Command, primarily the Kenya Police Service (KPS) operating in Nairobi City County — as a single bounded direct authority, analogous to how a city police division is recorded. Command, use-of-force standards, and oversight are set at the national level and are recorded as the statutory basis (§1.5) and as Type 2 dependencies and stop paths (§5–§6): the Inspector-General of the National Police Service, the National Police Service Act 2011, the National Police Service Commission (NPSC), and the Independent Policing Oversight Authority (IPOA). Sibling NPS components are scoped **out**, each warranting its own record: the Administration Police Service (APS), the Directorate of Criminal Investigations (DCI), and the paramilitary General Service Unit (GSU). Where a documented incident is attributed by public sources to a specific unit (e.g., the DCI in an arrest, or plain-clothes or GSU personnel in protest policing), this record attributes it to that unit and notes whether it is in scope.
>
> ANNOTATION (register): This is a high-harm authority and the registry's first record of a national police force. Per the framework's accuracy guards, documented serious conduct is stated plainly and in full, with sources and status; the neutral register is not used to soften severity. The legal status of conduct is held to the line between adjudicated/entered facts and pending/alleged matters.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      The Nairobi Regional Police Command of the National Police Service ("the police,"
      "the NPS"; primarily the Kenya Police Service operating in Nairobi City County).

1.2 — Functional description:
      The command exercises ordinary policing authority in Nairobi City County. In plain
      functional terms it:
      - arrests and detains persons, and is required by Article 49 of the Constitution to
        bring an arrested person before a court within 24 hours;
      - uses force, including firearms, within the limits set by the Sixth Schedule to the
        National Police Service Act 2011 (force must be proportionate; firearms may be used
        only when strictly necessary to protect life);
      - conducts searches, seizures, stops, and roadblocks;
      - polices public assemblies and protests, using crowd-control means including tear gas,
        water cannon, batons, and less-lethal munitions;
      - operates and draws on the Nairobi "Safe City" surveillance network (CCTV feeding the
        national police command/communication centre) in support of patrol, investigation,
        and crowd monitoring.
      Its lawful authority is bounded by the Bill of Rights (Chapter Four of the Constitution),
      which protects the rights to life, freedom from torture and cruel treatment (a
      non-derogable right under Article 25), liberty, fair-trial and arrest rights, assembly,
      expression, and privacy. Documented allegations and findings that conduct has exceeded
      these limits are recorded in §4 and §8 with their sources and status.
      It does NOT set national police policy (the Inspector-General does), prosecute (the
      Director of Public Prosecutions does), or adjudicate (the courts do).

1.3 — Authority classification:
      [x] Direct — issues binding directives; arrests, detains, searches, and uses force.
      [ ] Indirect
      [ ] Both
      ANNOTATION: the paradigmatic direct coercive authority. A minor indirect channel — the
      criminal records and surveillance outputs that shape downstream prosecution and watch
      decisions — is noted in §3.5 but does not change the classification.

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
      Established under the Constitution of Kenya 2010 (promulgated 27 August 2010), Articles
      243–247, which create the National Police Service (comprising the Kenya Police Service and
      the Administration Police Service), the office of the Inspector-General (independent command;
      a single four-year non-renewable term), the National Police Service Commission, and the
      Directorate of Criminal Investigations. Operationalized by the National Police Service Act
      2011 (Cap. 84), including the Sixth Schedule on use of force and firearms. Civilian oversight
      is provided by the Independent Policing Oversight Authority under the IPOA Act 2011. Data
      processing is subject to the Data Protection Act 2019.
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): The Constitution of Kenya (2010) - Art. 243 (establishing the NPS), Art. 49 (arrested person before a court within 24 hours), Arts. 244-245, and the Bill of Rights (Ch. 4, incl. Art. 37 assembly and Art. 31 privacy); the National Police Service Act No. 11A of 2011 (and its Sixth Schedule on use of force - proportionate; firearms only when strictly necessary to protect life); the Nairobi Regional Command of the Kenya Police Service - arrest/detain, use force incl. firearms, search/seize/stop, run roadblocks, police assemblies (tear gas, water cannon, batons, less-lethal munitions), and operate the Nairobi "Safe City" CCTV network feeding the national command centre.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and the "direct" classification verified against the Constitution of Kenya (2010) and the National Police Service Act 2011; the command's coercive acts bind persons directly. (Sources are the Constitution of Kenya (2010), the National Police Service Act 2011 and its Sixth Schedule, and the IPOA framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could scope to a single instrument (protest policing, custody, surveillance); the record keeps the command-level scope.
```

---

## SECTION 2 — Who can this authority act upon?

> ANNOTATION: A police command acts upon everyone within its territory. No one opts into being policed, so substantially the entire resident and transient population of Nairobi is the non-consenting population under §2.3 — the heightened-protection class under R26.

```
2.1 — Affected party categories (select all that apply):
     [x] General public (no opt-in required to be affected)
     [x] Residents of defined geographic area — residents of Nairobi City County.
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
      ASSUMPTION: on the order of 5,000,000 — the resident population of Nairobi City County
      (about 4.4 million at the 2019 census, higher now) plus the daily transient population.

2.3 — Of the affected population, what number/proportion are non-consenting:
      ASSUMPTION: substantially all — on the order of 5,000,000. Everyone within the command's
      territory is subject to its coercive authority without opting in; this governs the §10.7
      SCBP-09 §II band (the 1,000,000–100,000,000 band).

2.4 — Vulnerable population specifics:
      [x] Children (under age of majority) — minors are policed, arrested, and were among those
          affected during the 2024–2025 protests; protective measures exist in law (children's
          rights under the Constitution and the Children Act) but are reconstructed here, not
          declared by the authority.
      [x] Patients during medical care — n/a as a target, but injured persons in custody implicate
          a duty of care (see the §4.1 custody-death item).
      [x] Detained or confined persons — persons in police custody (the central §4.1 concern;
          see the 2025 death of Albert Ojwang in custody).
      [ ] Persons in coercive economic relationships
      [x] Persons unable to advocate for themselves — persons held incommunicado or disappeared,
          who cannot access courts, counsel, or family (see §4.2).
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): The residents of and visitors to Nairobi City County (and, via surveillance, the broader public in monitored areas); the record's affected/non-consenting estimates.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is the people of Nairobi City County and those in monitored areas; the relationship is non-consenting. The figure anchors the §10.7 threshold range. (Sources are the Constitution of Kenya (2010), the National Police Service Act 2011 and its Sixth Schedule, and the IPOA framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could scope to those subject to a specific operation; the record uses the county-wide reach.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      [ ] Single municipality
      [ ] Multi-municipality
      [x] Single county/parish — Nairobi City County (a county-level city; the territorial
          policing area of the Nairobi Regional Police Command).
      [ ] Multi-county
      [ ] Single state/province
      [ ] Multi-state
      [ ] Single nation
      [ ] Multi-national
      [ ] Global
      ANNOTATION: the command sits within the national NPS; national command and standards are
      recorded in §1.5 and §6.

3.2 — Coercive ceiling:
      The lawful strongest actions are arrest, detention, search and seizure, and the use of force.
      Specifically and at their lawful limit:
      - arrest and detain a person, with a constitutional duty (Article 49) to bring the person
        before a court within 24 hours;
      - use force that is proportionate to a legitimate objective, and use firearms only where
        strictly necessary to protect life, per the Sixth Schedule to the National Police Service
        Act 2011;
      - police assemblies and disperse unlawful ones using graduated crowd-control means.
      It may NOT lawfully torture or subject anyone to cruel, inhuman, or degrading treatment
      (Article 25, non-derogable), kill except where the Sixth Schedule strictly permits, detain
      beyond 24 hours without producing the person before a court, or hold a person incommunicado.
      ANNOTATION: this states the *lawful* ceiling per SCBP-09 §VIII. Documented allegations and
      findings that the command or units operating in Nairobi have exceeded these limits — protest
      killings, a death in custody, and enforced disappearances — are recorded in §4 with their
      sources and status. The gap between the lawful ceiling and documented conduct is the central
      finding of this record.

3.3 — Resource ceiling:
      Maximum operating budget: UNKNOWN for the Nairobi command specifically. The National Police
      Service is funded from the national budget (the largest item in the security vote); the
      Nairobi command's share is not separately public.
      Maximum staff (FTE): UNKNOWN for Nairobi specifically. The NPS nationally fields on the order
      of 100,000 officers (Kenya Police Service ~65,000; APS ~30,000; GSU ~10,000); the national
      command/communication centre supports more than 9,000 officers and 195 stations.
      Maximum data systems and data volume: the Nairobi "Safe City" CCTV network (reported at
      ~1,800 cameras at launch, ~2,000 citywide) feeding the police Integrated Command and Control
      Centre; the Occurrence Book and custody records; the DCI's criminal and forensic records.

3.4 — Explicit exclusions — what this authority may NOT do (constitutional/statutory limits):
      [x] Geographic exclusions: authority is territorial to Nairobi (national deployment requires
          national command).
      [x] Action exclusions: may not torture or inflict cruel/inhuman/degrading treatment (Article
          25, non-derogable); may not kill outside the Sixth Schedule limits; may not detain beyond
          24 hours without producing before court (Article 49); may not hold incommunicado.
      [x] Data exclusions: personal-data processing is subject to the Data Protection Act 2019 and
          the oversight of the Office of the Data Protection Commissioner; surveillance must comply
          with privacy rights under Article 31.
      [x] Procedural exclusions: arrests must follow the Article 49 safeguards; the use of unmarked
          vehicles and plain-clothes officers to detain without those safeguards is addressed in §3.6.
      [ ] Temporal exclusions:
      [x] Other exclusions: may not impose punishment (that is the courts' function).
      ANNOTATION: these are the constitutional/statutory limits, reconstructed by a third party, not
      the authority's own declared §3.4 commitments. Documented allegations of breach are in §4/§8.

3.5 — Indirect influence boundaries:
      Classified Direct (§1.3). The minor indirect channel is that arrest records, the DCI's criminal
      records, and surveillance outputs shape downstream prosecution, bail, and watch-list decisions
      by other bodies. This is noted for completeness; it is not the command's principal authority.

3.6 — Anti-proxy declaration:
      Reconstructed concern (R66, R74): detaining a person through plain-clothes officers and unmarked
      vehicles without acknowledgment — the pattern documented by oversight bodies and the Law Society
      of Kenya as "abductions" or enforced disappearances during 2024 — functions as a proxy for arrest
      that evades the Article 49 safeguards (production before court, access to counsel, a custody
      record). Recorded here as a reconstructed anti-proxy finding tied to documented allegations (see
      §4.2), not asserted as declared policy.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): The Constitution and the NPS Act (arrest and detain, subject to the 24-hour rule; use force including firearms within the Sixth Schedule limits; search, seize, stop, and run roadblocks; police assemblies with crowd-control means; operate the Safe City surveillance network); the bounds of the Bill of Rights, the NPS Act and its Sixth Schedule, and the courts; the limit that it may not use force disproportionately or detain beyond constitutional limits.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is ordinary policing power - arrest, force incl. firearms, search/seizure, assembly policing, and surveillance - bounded by the Bill of Rights, the NPS Act's Sixth Schedule, and the courts. (Sources are the Constitution of Kenya (2010), the National Police Service Act 2011 and its Sixth Schedule, and the IPOA framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could single out firearms use and assembly policing as the heaviest edges; the record records them within the policing ceiling.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION: Thresholds below are third-party reconstructions, stated as candidate measurable conditions anchored to oversight benchmarks (IPOA mandatory notification of deaths and serious injuries; the Sixth Schedule firearms limits; KNCHR documentation). Documented conduct is stated with its source and its legal status: adjudicated matters as fact with the proceeding named; investigated, alleged, or charged matters as such.

```
4.1 — Bodily harm threshold:
      Threshold (candidate, measurable): a stop review is warranted upon any death or serious injury
      in custody or during a police operation that is reportable to IPOA; upon the use of firearms or
      live ammunition against a crowd; or when killings or serious injuries attributable to the command
      in a rolling period exceed the Sixth Schedule's strict-necessity standard. Rationale and documented
      record (with sources and status):
      - ADJUDICATED (stated as fact): in the killing of human-rights lawyer Willie Kimani, his client
        Josephat Mwenda, and driver Joseph Muiruri in June 2016, three police officers and a civilian
        informant were convicted of murder in July 2022; in February 2023 the Milimani High Court
        (Justice Jessie Lesiit) sentenced the lead officer to death and the others to 20–30 years.
      - UNDER INVESTIGATION (stated as such): Albert Ojwang, a teacher and blogger arrested in June 2025
        and held at Nairobi's Central Police Station, died in custody in June 2025; IPOA took over the
        investigation and the Officer Commanding Station and others were interdicted. Court proceedings
        followed; outcomes were pending as of this record. Stated as an ongoing matter, not an adjudicated
        finding; the presumption of innocence applies to the individuals involved.
      - DOCUMENTED BY OVERSIGHT/RIGHTS BODIES (stated with attribution): the Kenya National Commission on
        Human Rights (KNCHR) reported that police killed at least 63 people in connection with the June–
        October 2024 anti–Finance Bill protests; KNCHR also reported on the order of 94 extrajudicial
        killings attributed to police in 2022. In connection with 2025 protests (including those following
        the Ojwang death), human-rights organizations and local media reported at least 31, and by some
        accounts 65, further protest deaths and several hundred serious injuries. Human Rights Watch
        reported in 2025–2026 that authorities had not investigated or prosecuted most of these killings.
        These are documented allegations and oversight findings, not adjudicated facts.
      [ ] Not applicable

4.2 — Agency impairment threshold:
      Threshold (candidate, measurable): a stop review is warranted upon any detention beyond the
      24-hour Article 49 limit without production before a court; upon incommunicado or unacknowledged
      detention (enforced disappearance), which removes access to courts, counsel, and family; or upon
      arbitrary arrest in connection with protest or expression. Documented record: KNCHR reported on the
      order of 1,376 arbitrary arrests and dozens of enforced-disappearance cases in connection with the
      2024 protests, with at least 26 people still missing as of late 2024; the Law Society of Kenya
      documented specific abductions of named individuals. Stated as documented allegations and oversight
      findings.
      [ ] Not applicable

4.3 — Ecological damage threshold:
      Reversible sub-threshold cost (measurable condition that triggers stop review):
      [x] Not applicable — justification: policing carries no ecological authority.
      Irreversible ecological floor (R82): any activity that could authorize, cause, or
      accumulate toward crossing a defined irreversible ecological threshold:
      [x] None — basis: a regional police command has no physical operations, emissions, land
      use, or resource extraction by which an irreversible ecological threshold could be
      crossed. A contesting party may file a Challenge under SCBP-08.

4.4 — Generational binding threshold:
      [x] Not applicable — justification: the command creates no financial or contractual obligation binding
      future generations. Long-duration effects on individuals (criminal records, surveillance data) are
      recorded under §4.6 rather than here. A contesting party may file a Challenge under SCBP-08.

4.5 — Communicative suppression threshold:
      Threshold (candidate, measurable): a stop review is warranted upon the use of policing to suppress
      lawful assembly or expression — restricting communications networks during protests, targeting or
      injuring journalists, or arresting persons for online expression. Documented record: communications
      restrictions were reported during the 2024 protests; the Media Council of Kenya documented on the
      order of 24 injuries to journalists during the protests; and arrests for online publication occurred
      (the June 2025 arrest of Albert Ojwang was made on an allegation of false publication / defamation of
      a senior officer). Stated with attribution.
      [ ] Not applicable

4.6 — Informational sovereignty threshold:
      Threshold (candidate, measurable): a stop review is warranted if the Nairobi surveillance network
      (CCTV and any facial-recognition capability) operates without warrant safeguards, retains identifying
      data beyond a stated necessity period, or shares it outside the Data Protection Act 2019; or if
      individuals' personal data is exposed by police action. Documented record: Nairobi's "Safe City"
      network (Huawei/Safaricom-built, with Hikvision facial-recognition cameras reported in the central
      business district) feeds the police command centre; civil-society and academic analyses have raised
      the absence of warrant requirements, the foreign-vendor data pipeline, and weak independent oversight.
      KNCHR also noted the public display of protesters' personal information during the 2024 protests.
      [ ] Not applicable

4.7 — Additional harm thresholds (any harm category not covered above):
      Category name: Chronic distributional asymmetry (disproportionate exposure of low-income and young
      populations).
      Threshold (candidate, measurable): a stop review is warranted if killings, serious injuries, arbitrary
      arrests, or disappearances attributable to the command fall disproportionately on residents of low-income
      and informal-settlement areas or on young people, relative to their share of the population, over a defined
      period. Rationale: longstanding documentation (KNCHR; the Missing Voices coalition; the 2013 Truth, Justice
      and Reconciliation Commission) records that police bodily-integrity violations in Kenya have concentrated on
      the poor and, in 2024–2025, on young protesters. Recorded in YAML as `chronic_asymmetry`.

4.8 — Threshold change-log commitment (per R08):
      [ ] Yes — committed
      [x] Cannot commit — explain: this is a third-party record; a change-log commitment is a first-person
          commitment only the authority can make. The NPS publishes Service Standing Orders and the use-of-force
          framework, but no public harm-threshold change log specific to the command was located.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — The courts and the Bill of Rights; The Independent Policing Oversight Authority (IPOA); The Director of Public Prosecutions and the National Police Service Commission; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — The courts and the Bill of Rights; The Independent Policing Oversight Authority (IPOA); The Director of Public Prosecutions and the National Police Service Commission; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — The courts and the Bill of Rights; The Independent Policing Oversight Authority (IPOA); The Director of Public Prosecutions and the National Police Service Commission; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — The courts and the Bill of Rights; The Independent Policing Oversight Authority (IPOA); The Director of Public Prosecutions and the National Police Service Commission; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] Could affect — pathway: communicative-suppression pathway declared in §4.5; safeguard: independent stop paths declared in §5 — The courts and the Bill of Rights; The Independent Policing Oversight Authority (IPOA); The Director of Public Prosecutions and the National Police Service Commission; none may rely on an emergency/necessity exception (R83).
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4 / chronic_asymmetry; safeguard: independent stop paths declared in §5 — The courts and the Bill of Rights; The Independent Policing Oversight Authority (IPOA); The Director of Public Prosecutions and the National Police Service Commission; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 R82 none and no generational binding.

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption Rule), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): AI-reconstructed candidates targeting EXCESS harm above lawful policing: deaths or serious injuries from use of force, especially firearms (the Sixth Schedule's "strictly necessary to protect life" being the floor); deaths in custody; excessive force in protest policing (a documented concern in Kenya, investigated by IPOA and the KNCHR); arbitrary or beyond-24-hour detention; and surveillance overreach via the Safe City network (Art. 31 privacy). These are measured against the constitutional/statutory floor and IPOA's caseload, not the authorized policing function.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates following the framework's convention of targeting excess harm - use-of-force deaths, custody deaths, protest-policing force, arbitrary detention, and surveillance overreach - measured against the constitutional/Sixth-Schedule floor and IPOA's caseload. (Sources are the Constitution of Kenya (2010), the National Police Service Act 2011 and its Sixth Schedule, and the IPOA framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight protest-policing deaths and deaths in custody as the gravest; the record records them as the excess-harm thresholds the oversight bodies track.
```

---

## SECTION 5 — What stops it?

> ANNOTATION: Kenya has a genuinely independent and constitutionally entrenched oversight architecture; the stop paths below are real and structurally independent. The accompanying, honest finding is that their *effectiveness* is contested — documented killings have largely gone uninvestigated or unprosecuted, and one oversight body has not pursued the disappearance allegations. Independence (which the framework requires) and effectiveness (which it also probes) are recorded separately.

```
STOP PATH 1 — The courts and the Bill of Rights
  Who can activate it: any person, through constitutional petitions, habeas corpus applications,
    judicial review, and civil suits in the High Court and appellate courts; the judiciary is
    independent (headed by the Chief Justice).
  Trigger condition: both — unlawful arrest, detention, force, or surveillance (threshold-based) and
    injunctive/constitutional relief (judgment-based). During the 2024 protests, courts issued orders
    restraining the use of certain crowd-control means.
  What "stopped" means: an unlawful act is enjoined or declared unconstitutional; a detained person is
    released or produced; damages or release are ordered.
  Independence justification: the judiciary is structurally independent of the police and the executive.
  Post-stop review process and timeline: ordinary civil/constitutional and appellate timelines.

STOP PATH 2 — The Independent Policing Oversight Authority (IPOA)
  Who can activate it: any person, by complaint; IPOA also acts on mandatory notifications of deaths and
    serious injuries. Established by the IPOA Act 2011 as a civilian body independent of the NPS.
  Trigger condition: threshold-based — death, serious injury, or misconduct involving police.
  What "stopped" means: independent investigation, recommendations to the Director of Public Prosecutions
    for charges, and disciplinary referrals; IPOA took over the 2025 Ojwang custody-death investigation.
  Independence justification: IPOA is a separate statutory body, not under NPS command.
  Post-stop review process and timeline: per the IPOA Act. ANNOTATION (effectiveness): Human Rights Watch
    reported that IPOA did not pursue investigations into the 2024 abduction and disappearance allegations —
    an effectiveness gap, distinct from the path's independence.

STOP PATH 3 — The Director of Public Prosecutions and the National Police Service Commission
  Who can activate it: the Director of Public Prosecutions (independent prosecution decisions under Article
    157), who can charge officers; and the National Police Service Commission (Article 246), which exercises
    disciplinary control over and can remove officers.
  Trigger condition: both — evidence of an offence (threshold-based) and a charging or disciplinary decision
    (judgment-based). The Willie Kimani convictions ran through this prosecution-and-courts route.
  What "stopped" means: officers are charged, removed, or disciplined.
  Independence justification: the DPP and the NPSC are constitutional bodies independent of NPS command.
  Post-stop review process and timeline: prosecutorial and disciplinary timelines.

  ANNOTATION (additional checks): the Kenya National Commission on Human Rights (documents and refers),
  Parliament (approves and can initiate removal of the Inspector-General; conducts oversight), and a free
  press and civil society (the Law Society of Kenya, the Missing Voices coalition) provide further external
  checks; the NPS's own Internal Affairs Unit is internal and is NOT counted toward the three independent paths.

5.4 — Penalty for activating stop:
      [ ] Confirmed — no penalty applies
      [x] Exception claimed — describe specifically: de jure, the Constitution and the IPOA Act protect the
          right to complain and to petition without penalty (R15, R33). De facto, oversight and rights bodies
          have documented reprisals, intimidation, and — during 2024 — abductions of protest organizers,
          activists, and witnesses. The gap between the no-penalty rule and the documented reprisals is a
          structural finding under R15/R33. Stated as documented allegations/findings.

5.5 — Stop-path independence verification:
      [x] Yes — explain how: the courts, IPOA, the DPP, and the NPSC can each act without the command's
          cooperation and survive its refusal to act. ANNOTATION: independence is satisfied; effectiveness is
          contested (see §5.2 annotation and §8), which is itself a finding under R69 (burden of proof on the
          authority) — documented killings that go uninvestigated or unprosecuted are non-compliance findings.
      [ ] No

5.6 — Civic trigger acknowledgment (per SCBP-08):
      [ ] Acknowledged
      ANNOTATION: left unchecked per the third-party convention.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): IPOA (the Independent Policing Oversight Authority, est. by the IPOA Act 2011 - independent civilian oversight; investigates deaths/serious injuries from police action; recommends prosecution/discipline; inspects detention facilities; can take over from the internal unit); the courts (the 24-hour rule, habeas, criminal liability for excess force); the NPS Internal Affairs Unit and the National Police Service Commission; the KNCHR; Parliament; the Bill of Rights.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from IPOA (independent civilian oversight), the courts, the Internal Affairs Unit and NPSC, the KNCHR, Parliament, and the Bill of Rights - IPOA being the central independent investigative check. (Sources are the Constitution of Kenya (2010), the National Police Service Act 2011 and its Sixth Schedule, and the IPOA framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note IPOA's recommendations depend on prosecutorial follow-through; the record records IPOA as the central independent stop while noting that dependency.
```

---

## SECTION 6 — What does it depend on?

> ANNOTATION: Dependencies below are reconstructed from public sources and limited to what is known and stop-path- or auditability-relevant.

```
6.1 — Type 1 dependencies (operational extensions acting under this authority):
      1. Specialized national units when deployed into Nairobi operations under the command — notably the
         paramilitary General Service Unit (GSU) in crowd control. Compensation: [x] Other — public salaried
         officers; deployed under command, not contracted.
      2. The Nairobi "Safe City" surveillance operation (built by Huawei with Safaricom; Hikvision
         facial-recognition cameras reported) operated for the police at the command/communication centre —
         its outputs are operationalized as the command's own surveillance capability. Compensation: [x] Other —
         vendor-built infrastructure; terms UNKNOWN.

6.2 — Type 2 dependencies (independent authorities with a structural relationship):
      1. Office of the Inspector-General of the NPS — national command (upstream).
      2. National Police Service Commission (NPSC) — recruitment, discipline, removal (upstream).
      3. Independent Policing Oversight Authority (IPOA) — civilian oversight and investigation.
      4. Office of the Director of Public Prosecutions (ODPP) — independent charging decisions.
      5. The Judiciary — warrants, remand/custody decisions, habeas corpus, and constitutional relief.

6.3 — Type 3 dependencies (infrastructure whose failure would compromise stop paths or auditability):
      1. Custody records, the Occurrence Book, and the Safe City CCTV/command-centre footage — if records or
         footage are unavailable, withheld, or not retained, IPOA and court oversight of an incident is
         compromised (the Ojwang custody case turned in part on custody records and CCTV).
      2. The surveillance and records data systems and their foreign vendors (Huawei/Hikvision via Safaricom) —
         a vendor-controlled data pipeline that the command cannot independently replace within 90 days, bearing
         on auditability (R67/R81).

6.4 — Capture risk identification:
      [ ] No
      [x] Yes — identify and describe the structural risk: the Nairobi surveillance infrastructure depends on a
          single foreign vendor stack (Huawei/Hikvision via Safaricom) for cameras, the command-centre platform,
          and data storage — a critical-data/infrastructure concentration that cannot be replaced within 90 days,
          meeting the §6.4 prong. ANNOTATION: `funding_concentration_max_pct` is recorded as 100 because, like any
          police force, the command is funded ~entirely from the national exchequer; this is ordinary government
          funding, not private financial capture. The §6.4 finding is the vendor/data-infrastructure dependency.

6.5 — Reversibility-affecting dependencies:
      The embedded surveillance infrastructure and the foreign-vendor data dependency would complicate any
      restructuring; the deep institutional entrenchment of the national police is addressed in §9.3.

6.6 — Coordination disclosures:
      The command coordinates operationally with sibling NPS units (DCI, APS, GSU) and with the national command
      centre. Under R55/R59 this coordinated operation is, for framework purposes, part of one national authority
      system; this record scopes to the Nairobi territorial command and points to the sibling units' own records.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: left unchecked per the third-party convention.

6.8 — External authority operationalization (R72):
      - External system: the Safe City surveillance platform (vendor-built). What it decides/produces: identification
        and tracking outputs from CCTV/analytics. Operationalization: the command acts on these outputs as its own.
        Can the affected party distinguish? Generally no — a person experiences police action, not the vendor system.
      - External unit: the DCI, when it makes an arrest later held at a Nairobi station (the Ojwang arrest originated
        with the DCI). The affected person experiences "the police," though the originating decision was the DCI's.
      ANNOTATION: per SCBP-09 §IX-B each entry should carry the four elements; vendor and inter-unit terms not fully
      public are flagged UNKNOWN.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): The Constitution and the NPS Act (authority); the Inspector-General's command and the national government (funding, direction); the courts (to try those it charges); the Safe City / Huawei surveillance infrastructure; public cooperation and legitimacy.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: constitutional/statutory authority, the Inspector-General's command and government funding, the courts, the surveillance infrastructure, and public legitimacy. (Sources are the Constitution of Kenya (2010), the National Police Service Act 2011 and its Sixth Schedule, and the IPOA framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the dependence on public cooperation is itself a constraint on policing by consent; the record records it.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      Reconstructed; for each: aggregate / individual / methodology publication (Y/N).
      - Reported crime statistics. Aggregate: Y (NPS annual reports). Individual: N. Methodology: partial.
      - Arrest, charge, and custody records (Occurrence Book). Aggregate: partial. Individual: N. Methodology: N.
      - Use-of-force and deaths/serious-injury data. Aggregate: N (no comprehensive official public dataset was
        located). Individual: N. Methodology: N.
      - Safe City CCTV and any analytics. Aggregate: N. Individual: N. Methodology: N.
      ANNOTATION: the absence of a comprehensive, published use-of-force and deaths dataset — with the gap filled
      by IPOA, KNCHR, and the Missing Voices coalition — is an R79 (metric completeness) and R67 (auditability)
      finding. Several inputs carry Aggregate-N + Methodology-N (SCBP-09 §IX-C concern).

7.2 — Indirect signals:
      Reconstructed: deployment priorities, protest-policing posture, and informal practice shape outcomes beyond
      formal metrics; these are not publicly documented in a way that explains observed outcomes (R79).

7.3 — Algorithmic decision systems:
      [x] Yes — facial-recognition cameras (Hikvision) and Safe City analytics are reported in use in Nairobi to
          identify and track persons. Vendor identity is known (Huawei/Hikvision via Safaricom); error rates, human-
          review provisions, retention, and audit interfaces are not public. Recorded in YAML as `unknown_or_partial`.
      [ ] No

7.4 — Outcome-versus-declaration check:
      [ ] Committed
      [x] Cannot commit — explain: a first-person commitment only the authority can make; left per the third-party
          convention.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): IPOA investigation and inspection reports; crime and use-of-force data; complaint records; court outcomes; KNCHR reports.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are IPOA investigation/inspection reports, use-of-force and complaint data, court outcomes, and KNCHR reports - IPOA's published reports being a key external signal. (Sources are the Constitution of Kenya (2010), the National Police Service Act 2011 and its Sixth Schedule, and the IPOA framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note independent IPOA/KNCHR data is more reliable than internal figures; the record records both.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      Reconstructed: external. IPOA, KNCHR, Parliament, the courts, the press, and civil-society coalitions
      (the Law Society of Kenya; Missing Voices) monitor and document police conduct. No internal automated
      drift trigger specific to the command was located.

8.2 — Capture risk monitoring:
      Reconstructed: the foreign-vendor surveillance dependency (§6.4) is documented by academic and civil-society
      analyses; the Office of the Data Protection Commissioner has a statutory role over personal-data processing.
      No dedicated capture-risk monitor specific to the command was located.

8.3 — Audit interfaces:
      - Published proactively: NPS annual reports, Service Standing Orders, the use-of-force framework, and IPOA's
        own public reports.
      - Available on request: records under the Access to Information Act 2016, subject to exemptions.
      - Restricted: operational, security, and personal-data records; surveillance-system details.

8.4 — Adversarial exposure (R81):
      Partial. The legal framework, oversight findings, and the Willie Kimani judgment are public and evaluable.
      Gaps: comprehensive official use-of-force and deaths data (§7.1), the surveillance system's auditability
      (§4.6, §7.3), and the outcomes of investigations into the 2024–2025 killings and disappearances.

8.5 — Known structural failure modes:
      Reconstructed and documented: (a) excessive and lethal force in protest policing (2024–2025); (b) deaths in
      custody (the 2025 Ojwang case); (c) enforced disappearance / incommunicado detention (2024); (d) a documented
      historical pattern — the 2013 Truth, Justice and Reconciliation Commission found state security agencies, and
      the police in particular, to have been principal perpetrators of bodily-integrity violations; (e) accountability
      gaps — prosecutions of officers are rare, and repeated police-reform recommendations (the 2009 National Task
      Force on Police Reforms; the TJRC) remain largely unimplemented per civil-society analysis.

8.6 — Trade-secret / confidentiality declarations:
      Reconstructed: confidentiality is asserted for operational, security, and surveillance details. Where such
      confidentiality prevents independent evaluation of deaths, force, or detention, it is an R67-floor concern
      (§7.1, §8.4).
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): IPOA (independent civilian oversight); the courts; the KNCHR; the NPSC and Internal Affairs Unit; Parliament; the press and civil society.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from IPOA, the courts, the KNCHR, the NPSC/Internal Affairs Unit, Parliament, and the press/civil society - protest-policing episodes have drawn intense IPOA, KNCHR, and media scrutiny. (Sources are the Constitution of Kenya (2010), the National Police Service Act 2011 and its Sixth Schedule, and the IPOA framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note civil society and the press have been pivotal in surfacing abuses; the record records them among the watchers.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      A national police command is not "dismantled" but reformed or restructured through constitutional and
      statutory change and command decisions. A reasonable estimate for a structural reorganization of the Nairobi
      command (mandate, units, oversight) through legislation and IG/NPSC action is 1–3 years. The policing function
      itself persists under any successor structure. ANNOTATION: the 2010 Constitution and the NPS Act 2011 are
      themselves a recent worked example of restructuring the Kenyan police.

9.2 — Dismantling process:
      Reconstructed: constitutional/statutory amendment or executive-and-NPSC reform initiates change; command
      structures, units, and oversight are reorganized; surveillance and records systems are transferred or
      decommissioned; personnel are reassigned or vetted; records and data are handled under the Data Protection
      Act and records schedules.

9.3 — Entrenchment factors:
      High. The command is part of a national security institution of roughly 100,000 officers, with embedded
      surveillance infrastructure and a foreign-vendor data dependency. Under R61, the central entrenchment finding
      is reform inertia: successive official commissions (the 2009 police-reform task force; the 2013 TJRC) have
      recommended reforms that, per civil-society analysis, remain largely unimplemented — recommendations that
      recur without being executed are an anti-entrenchment finding.

9.4 — Data disposition:
      - Personal data (arrest, custody, surveillance): handled under the Data Protection Act 2019 on any restructuring;
        retention limits for surveillance data were not located (§4.6).
      - Institutional records: archived or transferred.
      - Derived outputs (criminal records, watch entries): would persist and require correction/expungement so a person
        is not bound by an effect of an ended structure (R60, R63, R65).
      - Audit logs and case files: preserved for oversight and successor use.

9.5 — Downstream effect reversibility:
      Propagated effects include criminal records, surveillance data, and any watch entries. On restructuring, reversal
      requires correction or expungement of records tied to unlawful action and secure handling of surveillance data
      (R63, R65). No public mechanism specific to this reversal was located.

9.6 — Replacement feasibility:
      The policing function could be restructured (as in 2010–2011) without ending public safety provision; the barriers
      a successor inherits are the institutional scale, the surveillance dependency, and the unimplemented-reform backlog
      (R51, R61).

9.7 — Reversibility verification:
      Partially demonstrated and partially not. Kenya restructured its police under the 2010 Constitution and the NPS Act,
      showing institutional restructuring is feasible; but the persistence of the documented harm pattern indicates the
      reforms were not fully implemented, so reform is verified as possible but not as effective (R43, R76).
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): The command persists under the Constitution and NPS Act; its officers are subject to discipline/removal via the NPSC and IPOA-recommended prosecution; structural change requires constitutional/statutory action; no sunset.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The command does not "end" in the ordinary sense; individual officers are subject to discipline/removal and prosecution, while structural change requires constitutional/statutory action. (Sources are the Constitution of Kenya (2010), the National Police Service Act 2011 and its Sixth Schedule, and the IPOA framework, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the 2011 constitutional reorganization itself shows the structure is reformable; the record records that statutory/constitutional lever.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       Established under the Constitution of Kenya 2010 (Articles 243–247) and the National Police Service Act 2011.
       Commanded by the Inspector-General of the National Police Service — currently Douglas Kanja Kirocho, sworn in on
       19 September 2024 for a single four-year non-renewable term — with Deputy Inspectors-General for the Kenya Police
       Service (Eliud Lagat) and the Administration Police Service (Gilbert Masengeli). The Nairobi command operates under
       the Inspector-General's national command. Personnel matters are exercised by the National Police Service Commission;
       oversight by IPOA.

10.2 — Date of current authorization:
       2010-08-27 (constitutional establishment; promulgation of the 2010 Constitution). The NPS Act 2011 operationalized
       the Service. The institution is standing, with no fixed re-authorization date.

10.3 — Authorization expiration date:
       UNKNOWN / none. ANNOTATION: under R28 (Expiration Default) and R57 (Expiration Enforcement) the absence of an
       expiration is a structural finding. The nearest recurring re-decision of command is the Inspector-General's
       four-year non-renewable term.

10.4 — Renewal interval:
       4 years. ANNOTATION (reconstructed): the institution does not expire; the recurring leadership re-decision is the
       Inspector-General's four-year non-renewable term, which falls within the SCBP-09 §V bound of 1–10 years. This is a
       third-party characterization, not an authority-declared renewal commitment.

10.5 — Renewal evidence declaration (per SCBP-03 §5.1, R47):
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: left unchecked per the third-party convention. In practice IPOA reports, KNCHR documentation, court
       judgments, and NPS annual reports supply substantial scope and harm-compliance evidence.

10.6 — Necessity-decay acknowledgment (R62):
       [ ] Acknowledged
       ANNOTATION: left unchecked per the third-party convention.

10.7 — Aggregate trigger threshold:
       Number of triggers: 30
       Within window of: 90 days
       (Per SCBP-09 §II: the declared non-consenting population of ~5,000,000 falls in the 1,000,000–100,000,000 band,
       for which the bounds are minimum 25-in-90-days and maximum 250-in-90-days. The declared value of 30-in-90-days sits
       near the band floor.)

10.8 — Aggregate threshold justification:
       The non-consenting population governs the band (SCBP-09 §II). For a command policing about five million non-consenting
       people, a threshold of 30 independent triggers in 90 days keeps aggregate review reachable while filtering noise; given
       the documented harm volume, a near-floor value is appropriate. `aggregate_threshold_contestability` is `low`.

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
       [x] Operating expenditures (high-level) — through the national budget and NPS reporting
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings) — IPOA publishes some of this, not the command
       [ ] Structural dependency status
       [x] Other: NPS annual crime reports; Service Standing Orders; the use-of-force framework
       ANNOTATION: characterizes existing publication practice; the use-of-force and deaths data gap is noted in §7.1.

11.2 — Threshold change log:
       No command harm-threshold change log exists, because no command harm thresholds have been declared (see §4).
       The use-of-force framework is set in the NPS Act Sixth Schedule and Service Standing Orders. Window: not applicable.

11.3 — Interpretation change log:
       No public interpretation change log specific to the command's scope was located (R16 gap).

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION: the Inspector-General's appointment is public (parliamentary approval); left unchecked as a forward
       commitment per the third-party convention.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: registry-side commitment; left unchecked per the third-party convention. IPOA maintains its own case records.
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
Submitted by (full name): Third-party structural analysis, produced by an AI (Claude) from public sources using the
  Bounded Power Framework AI Registration Bundle.
Role / position within or relationship to the authority: None. Not affiliated with, authorized by, or speaking for the
  National Police Service of Kenya. Independent third-party diagnostic.
Date: 2026-05-25
Contact for follow-up (email or other): Registry custodian of record. No sequential number was supplied from the filing
  plan for this record this session; the mechanism_id and filename retain the literal NNNN placeholder for the custodian
  to assign at filing (the next sequential number appears to be 0067).
```

> *Note: Only "Registered by [authority name]" appears in the public record; submitter contact details are retained by the registry for follow-up only. This record is `filed_by: third_party` and is not registered by the authority.*

---

> **PUBLIC SOURCES ONLY** — Third-party Mechanism Record produced by AI (`produced_by: ai`) from public sources. Not confirmed by the National Police Service of Kenya. Harm thresholds, stop paths, exclusions, and commitments are third-party reconstructions and candidates, not the authority's declarations. The 2022 murder convictions in the Willie Kimani case are stated as fact with the proceeding named; the 2024–2025 protest deaths, the 2025 death in custody of Albert Ojwang, and the abduction/enforced-disappearance allegations are stated as the findings of the bodies that documented them or as matters under investigation, with their status, and not as adjudicated facts. The presumption of innocence applies to all individuals. If the authority files corrections, this record is updated in place and the banner removed.
