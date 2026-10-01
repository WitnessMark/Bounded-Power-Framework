---
mechanism_id: SCBP-REG-0029
mechanism_name: "Cuyahoga County Prosecutor's Office — Criminal Prosecution Function"
authority_acronym: "CCPO"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - criminal_justice
  - government
authority_classification: both
country: US
region: OH
subregion: Cuyahoga County
primary_postal_code: 44113
primary_address: "Cuyahoga County Justice Center, 1200 Ontario Street, Cleveland, OH 44113"
primary_url: "https://www.ccprosecutor.us/"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: 2025-01-06
expiration_date: 2029-01-04
renewal_interval_years: 4
funding_types:
  - local_government_mandatory
  - federal_government_discretionary
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - general_public
  - residents_of_geographic_area
  - criminal_justice_involved
  - children
  - vulnerable_populations
  - non_consenting_third_parties
affected_population_estimate: 1200000
non_consenting_population_estimate: 1200000
entity_size: large
geographic_specificity: single_county
geographic_reach: "Cuyahoga County, Ohio (R.C. 309.08); assists the Ohio Attorney General before the Supreme Court of Ohio in cases arising in the county"
aggregate_threshold_count: 30
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - informational_sovereignty
  - bodily_harm_indirect
algorithmic_decision_systems_used: unknown_or_partial
dependency_count_type1: 2
dependency_count_type2: 6
dependency_count_type3: 2
capture_risk_identified: false
disclosure_completeness_assertion: false
update_obligation_committed: false
discoverability_acknowledged: false
burden_of_proof_acknowledged: false
anti_weaponization_acknowledged: false
---

> ⚠️ **AI-GENERATED · UNVERIFIED · MAY CONTAIN FABRICATED FACTS.** This record was produced by an AI from public sources and has **not** been checked by any human. It may contain invented or inaccurate statements — including fabricated case citations, dates, statutes, names, or events — presented in a confident, authoritative tone. **Do not rely on anything in this record as fact.** It is an unverified structural draft pending human verification, not a finding, an assessment, or an allegation.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

> **PUBLIC SOURCES ONLY.** This Mechanism Record was produced by an AI from publicly available information. It has **not** been confirmed by the authority it describes. Every §4 harm threshold, every §5 stop path, and every justification is a third-party reconstruction, not a commitment the authority has made. Adjudicated facts are stated as facts with sources; nothing pending or alleged is stated as established fact.

---

## SECTION 1 — What is this authority?

> ANNOTATION (scoping decision, per Part 1): The named target — the Cuyahoga County Prosecutor's Office — is a single statutory authority that wields several genuinely distinct coercive instruments. This record is scoped to the **core direct mechanism: adult criminal prosecution** (charging, plea negotiation, diversion/immunity decisions, sentencing recommendations, and direction of the grand jury as the charging gateway). The custodian-supplied number (0033) is anchored to this core mechanism only. The following distinct instruments are **excluded** from this record and each warrants its own Mechanism Record, left as the literal `NNNN` placeholder for the custodian to assign at filing:
> - `SCBP-REG-NNNN` — **Civil / advisory function** (statutory legal adviser to and litigation counsel for county officials, boards, the board of elections, and tax-supported libraries under R.C. 309.09). Distinct affected population, distinct harm profile.
> - `SCBP-REG-NNNN` — **Civil asset forfeiture.** Distinct coercive instrument (acts on property), and the instrument that carries the funding-linked capture-risk profile relevant to prosecutorial offices; addressed there, not here.
> - `SCBP-REG-NNNN` — **Juvenile prosecution.** Overlaps the criminal function but acts on a distinct population (minors) under a distinct procedural regime.
>
> ANNOTATION (idempotency / cross-reference guard, per step 6.5/7.5): The custodian-supplied number 0033 has been used in the `mechanism_id`, the filename, and in-body references. The live registry was not accessible during production, so it was not independently verified that slot 0033 is unassigned or that no prior CCPO record exists. A maintainer should confirm both before filing.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      Cuyahoga County Prosecutor's Office (criminal prosecution function).
      Commonly "the County Prosecutor" / "CCPO." Current elected
      officeholder in office since 2017.

1.2 — Functional description:
     What can this mechanism compel, restrict, allocate, require, or impose?
     Describe in plain language what it actually does.

     The authority decides, on behalf of the State of Ohio, whether to
     initiate felony criminal charges against a person for conduct
     occurring in Cuyahoga County, and which charges to bring. It
     presents cases to a county grand jury, which returns or declines
     an indictment; it may also proceed by bill of information. Once a
     case proceeds, the authority controls the charges carried, the
     plea offers extended or withheld, grants of immunity or diversion,
     the positions argued on pretrial detention and bond, the evidence
     disclosed, and the sentence recommended to the court. It does not
     itself convict, set bond, or impose a sentence — those acts are
     performed by the court and jury (see §3.5 and §6.8). Its direct
     instrument is the charging and plea-control power; its indirect
     instrument is the influence those decisions exert over detention,
     conviction, and sentencing outcomes decided by others.

1.3 — Authority classification:
     Is this authority direct (issues binding directives), or indirect
     (advisory, scoring, recommending, scoring, ranking, routing,
     filtering, allocating, or otherwise materially shaping decisions
     made by others)?
     [x] Direct
     [x] Indirect — describe the form of indirect influence:
         Charging decisions, plea positions, detention positions, and
         sentencing recommendations materially shape outcomes that are
         formally decided by the grand jury, the trial court, the jury,
         and the parole authority.
     [x] Both
     ANNOTATION: Classified as "both." The charging/declination/plea/
     diversion/immunity decisions are binding exercises of prosecutorial
     discretion (direct); the resulting detention, conviction, and
     sentence are decided by other bodies the authority influences
     (indirect). §3.5 is populated accordingly.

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
     [x] Criminal Justice  (primary)
     [ ] Standards-setting (technical / scientific / classification)
     [x] Other (describe): Government (county office of state-delegated
         criminal-justice authority)

1.5 — Statutory or constitutional basis:
     - Ohio Revised Code Chapter 309 (county prosecuting attorney).
       R.C. 309.01 (quadrennial election; four-year term beginning the
       first Monday of January after election); R.C. 309.06 (appointment
       and compensation of assistant prosecuting attorneys, clerks, and
       staff, paid from the county general fund); R.C. 309.07 (investigative
       officers); R.C. 309.08 (powers and duties — inquiry into and
       prosecution of crimes in which the state is a party).
     - Cuyahoga County Charter (county operates under a charter form of
       government; the elected prosecutor is retained as a county office).
     - Ohio Rules of Criminal Procedure (incl. Crim.R. 6, grand jury;
       Crim.R. 16, discovery) and the Ohio Rules of Professional Conduct
       (licensure and ethical duties of the attorneys who staff the office).
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): ORC felony-prosecution authority (the county prosecutor charges on behalf of the State; grand jury / bill of information; plea, immunity, diversion, disclosure, and sentence-recommendation powers); the current officeholder (D, in office since 2017, re-elected 2024, term to Jan 2029). Link: https://codes.ohio.gov/ohio-revised-code/section-309.08 — "The prosecuting attorney may inquire into the commission of crimes within the county."
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description (charging decisions, grand-jury presentation, plea/immunity/diversion control, pretrial-detention positions, evidence disclosure under Brady, sentence recommendations) and the "both" classification verified against Ohio criminal procedure; direct = the charging/plea-control power, indirect = its influence over detention/conviction/sentencing decided by the court and jury (R58). Officeholder and term verified against election records. (Sources are ORC felony-prosecution provisions and Crim.R., the office's public record incl. the 2026 jail-audit request, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify the office direct-only on its charging power; the record keeps "both" because the gravest outcomes (detention, conviction, sentence) are decided by others its decisions heavily shape.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [x] General public (no opt-in required to be affected)
     [x] Residents of defined geographic area (specify): residents of and
         visitors to Cuyahoga County, Ohio
     [ ] Customers / voluntary service users
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [x] Criminal justice involved individuals
     [x] Children / minors (charged adults are not minors; minors arise
         where adult cases touch child victims/witnesses — juvenile
         defendants are scoped to the sibling juvenile record)
     [x] Vulnerable populations (specify): pretrial detainees; victims
         and witnesses compelled into proceedings; persons with mental
         illness or substance-use disorder in the criminal process
     [x] Non-consenting third parties (describe): no person consents to
         being investigated, charged, or named as a victim/witness

2.2 — Approximate number of people directly affected:
     ASSUMPTION: On the order of ~12,000 felony defendants per year. Public
     reporting indicates roughly 69,000 felony cases were filed in the
     Cuyahoga County Court of Common Pleas across 2016–2021, and that
     nearly 12,000 cases were set for arraignment in 2022 (one defendant
     per case-number tally). Victims and witnesses compelled into these
     proceedings add an undetermined further population. Exact annual
     charging/declination counts: UNKNOWN from public sources at the
     declination level.

2.3 — Of the affected population, what number/proportion are
      non-consenting:
     Effectively the entire population subject to the authority is
     non-consenting. The directly-acted-upon cohort (~12,000 felony
     defendants/year, plus compelled victims and witnesses) did not opt
     in. The latent population the authority *may* act upon without
     consent is every person within the county's criminal jurisdiction —
     ASSUMPTION ~1,200,000 county residents (2020 U.S. Census ~1.26M,
     declining), plus visitors.
     ANNOTATION: §10.7 / SCBP-09 §II band is set from the latent
     "can-act-upon" population (~1,200,000), which is the population the
     §2 diagnostic prompt directs us to count ("people we can act upon,"
     not only "people we served"). This places the authority in the
     1,000,000–100,000,000 band. Alternative scoping: if the
     directly-processed annual cohort (~12,000) governed instead, the
     band would be 1,000–100,000 (5–25 in 90 days). The choice is
     annotated rather than made silently because it moves the band.

2.4 — Vulnerable population specifics:
      [x] Children (under age of majority): as victims/witnesses in adult
          cases; protective measures are court- and statute-based (e.g.,
          child-witness procedures). Juvenile defendants: sibling record.
      [x] Patients during medical care: arises where competency, civil
          commitment, or treatment-in-lieu-of-conviction intersects the
          case; governed by court and statute.
      [x] Detained or confined persons: persons held pretrial in the
          county jail while the authority argues detention/bond positions
          (the authority argues; the court decides — see §4.1).
      [ ] Persons in coercive economic relationships
      [x] Persons unable to advocate for themselves: indigent defendants
          (represented by the County Public Defender or appointed
          counsel), and persons with mental illness or disability in the
          criminal process.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): Persons subject to felony charging decisions in Cuyahoga County (defendants, victims, witnesses); the record's affected/non-consenting estimates. Link: https://codes.ohio.gov/ohio-revised-code/section-309.08 — "The prosecuting attorney may inquire into the commission of crimes within the county."
Claim Type:
[ ] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is persons against whom felony charges are or could be brought in the county, plus victims and witnesses; all are non-consenting. The figure anchors the §10.7 threshold range. (Sources are ORC felony-prosecution provisions and Crim.R., the office's public record incl. the 2026 jail-audit request, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could scope to charged defendants specifically; the record uses the broader set the charging power reaches.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      [ ] Single municipality
      [ ] Multi-municipality
      [x] Single county/parish: Cuyahoga County, Ohio (R.C. 309.08).
          The office also assists the Ohio Attorney General before the
          Supreme Court of Ohio in cases arising in the county.
      [ ] Multi-county
      [ ] Single state/province

3.2 — Coercive ceiling:
      What is the strongest action this authority can take against
      a person, organization, or system?

      The authority's strongest direct act is the charging decision: it
      may bring felony charges up to and including aggravated murder with
      capital specifications (R.C. 2929.04), thereby exposing a person to
      a sentence up to and including death, and to charges carrying life
      imprisonment. It may seek pretrial detention (arguing for bond
      conditions or no bond), seek forfeiture as part of a criminal case
      (the dedicated civil-forfeiture instrument is a sibling record),
      offer or withhold plea agreements, grant or withhold immunity or
      diversion, and recommend a specific sentence to the court.
      Temporal/numerical limits derive from the charged offenses' statutory
      penalty ranges (R.C. Title 29).
      ANNOTATION: The authority cannot itself convict, detain, or execute.
      The death-penalty exposure is the apex of its *charging* power; the
      penalty is imposed only by a jury and court (§3.5, §6.8). The ceiling
      is recorded at the charging level because that is the act the
      authority directly controls.

3.3 — Resource ceiling:
      Maximum operating budget: UNKNOWN.
        ANNOTATION: The office is funded from the Cuyahoga County general
        fund; its appropriation is set annually in the county budget
        (public source: county budget documents). A specific dollar
        ceiling was not confirmed and is left UNKNOWN per "do not guess."
        Order of magnitude is comparable to peer large-county offices.
      Maximum staff (FTE): ~400 total. Office public statements (2026)
        describe "over 230 prosecuting attorneys and over 170
        administrative staff" across "more than 15 units"; an earlier
        office statement described "over 350 people, including 210
        assistant prosecuting attorneys." Cap is fixed by the judges of
        the Court of Common Pleas via the compensation limit in R.C. 309.06.
      Maximum data systems and data volume: UNKNOWN (case-management and
        records systems; not publicly specified).

3.4 — Explicit exclusions — what this authority may NOT do:
      [x] Geographic exclusions: may not prosecute offenses outside
          Cuyahoga County's jurisdiction (cross-county matters run through
          venue rules, the Ohio AG, or other counties' prosecutors).
      [x] Action exclusions: may not convict, set bond, impose sentence,
          or operate the jail (those are the court's and sheriff's
          functions); may not initiate prosecution without legal basis;
          bound by Crim.R. 6 grand-jury process and Brady/Crim.R. 16
          disclosure duties.
      [x] Data exclusions: bound by grand-jury secrecy (Crim.R. 6),
          sealing/expungement orders, and victim-privacy statutes; may not
          disclose sealed records.
      [x] Procedural exclusions: assistant prosecutors must be licensed
          Ohio attorneys subject to the Rules of Professional Conduct;
          conflicts require recusal and appointment of a special
          prosecutor.
      [ ] Temporal exclusions: none specific.
      ANNOTATION: In a third-party record these exclusions are a
      reconstruction of the legal limits that bind the office, not a set
      of voluntary commitments the office has filed.

3.5 — Indirect influence boundaries:
      As an authority classified "both," the indirect outputs are:
      - Charging level and capital specifications → shape the detention
        decision and sentencing exposure decided by the court/jury.
      - Plea offers → shape conviction and sentence (the large majority of
        cases resolve by plea).
      - Sentencing recommendations and victim-impact presentation → shape
        the court's sentence and later parole-board decisions.
      - Declination decisions → shape the conduct of referring police
        agencies and what reaches the court at all.
      For each: the user is the court, jury, grand jury, or parole
      authority; the decision shaped is detention, conviction, sentence,
      or release.

3.6 — Anti-proxy declaration:
      Reconstructed (third-party): the framework would require that effects
      the office cannot lawfully produce directly (e.g., punishment without
      conviction) not be produced through proxies such as charge-stacking
      to coerce pleas, or detention positions used to obtain cooperation.
      ANNOTATION: No public anti-proxy commitment by the office is on
      record; this field states the proxies a registration would need to
      foreclose, not a declaration the office has made.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): Ohio criminal procedure (the charging, grand-jury, plea, immunity, diversion, disclosure, and sentence-recommendation powers); the limit that the office does not convict, set bond, or sentence. Link: https://codes.ohio.gov/ohio-revised-code/section-309.08 — "The prosecuting attorney may inquire into the commission of crimes within the county."
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is prosecutorial discretion - initiate/decline charges, select charges, extend/withhold pleas, grant immunity/diversion, argue detention/bond, disclose or withhold evidence (bounded by Brady), and recommend sentence - binding in effect but not the final adjudication, which the court and jury control. Charging discretion is among the least externally-checked powers at the charging stage. (Sources are ORC felony-prosecution provisions and Crim.R., the office's public record incl. the 2026 jail-audit request, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note charging discretion is largely unreviewable pre-indictment; the record records the grand jury and the court as the downstream checks.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION (whole section): All thresholds below are third-party reconstructions offered as **candidate** thresholds (`produced_by: ai`). None is a threshold the authority has declared or committed to. The "authorized harm" distinction applies: ordinary, lawful prosecution of crime is the function, not a harm; the thresholds target *excess* — preventable error, rates exceeding peer benchmarks, and process failures.

```
4.1 — Bodily harm threshold:
      [x] Not applicable (direct) — justification: The authority's own acts
          (charging, plea, recommendation) involve no direct physical
          contact. Bodily-harm pathways run indirectly through pretrial
          detention (the authority argues detention; the court and the
          bond commissioner set bond, and the sheriff operates the jail)
          and through incarceration following conviction. Recorded as an
          indirect pathway below rather than omitted.
      Indirect bodily-harm pathway (bodily_harm_indirect) — candidate
      threshold: adverse health outcomes (including in-custody deaths and
      serious medical events) among the pretrial population the office
      argued to detain, at a rate exceeding the relevant peer/jail
      benchmark over a rolling 12-month period. ANNOTATION: Cuyahoga
      County's jail has been the subject of documented in-custody-death
      and conditions findings in prior years; the indirect pathway is
      recorded for completeness, with the causal qualifier that detention
      is ordered by the court, not the office.

4.2 — Agency impairment threshold:
      Candidate threshold: convictions or charges vacated, reversed, or
      dismissed for prosecutorial error — including disclosure (Brady /
      Crim.R. 16) violations found by a court — exceeding a defined rate
      of dispositions in a rolling 12-month period. Agency impairment
      includes a defendant's impaired ability to mount a defense (e.g.,
      withheld exculpatory material) and the downstream restrictions of
      conviction on participation (incarceration, post-release control).
      [ ] Not applicable

4.3 — Ecological damage threshold:
      Reversible sub-threshold cost:
      [x] Not applicable — justification: the criminal-prosecution function
          does not authorize, cause, or accumulate toward ecological harm.
          (Environmental enforcement, where the office participates, runs
          through the civil/advisory sibling record.)
      Irreversible ecological floor (R82):
      [x] None — basis: no pathway by which the charging/plea function
          could cause or accumulate toward an irreversible ecological
          threshold.
      [ ] One or more identified

4.4 — Generational binding threshold:
      [x] Not applicable — justification: the function binds the charged
          individual, not future generations who cannot revise the
          obligation. Collateral consequences that touch a defendant's
          family are recorded under informational sovereignty (§4.6) and
          agency impairment (§4.2) rather than as generational binding.

4.5 — Communicative suppression threshold:
      [x] Not applicable — justification: the office's information
          control is bounded by court rules (grand-jury secrecy,
          discovery obligations) and the Ohio Public Records Act. The
          information-suppression concern most relevant to prosecution —
          withholding exculpatory material — is captured as agency
          impairment in §4.2 to avoid double-counting.
      ANNOTATION: A challenger could argue selective public
      communication about cases belongs here; it is appealable under
      SCBP-08.

4.6 — Informational sovereignty threshold:
      Candidate threshold: indefinite retention and downstream propagation
      of charging records for persons who were not convicted (cases
      dismissed, acquitted, or no-billed) without timely support for
      sealing/expungement — e.g., the proportion of eligible
      non-conviction records not sealed within a defined window of
      eligibility. Indictment and arrest records persist in state and
      federal indices independently of outcome.
      [ ] Not applicable

4.7 — Additional harm thresholds (any harm category not covered above):
      Category name: Wrongful conviction / actual innocence.
      Threshold (candidate): exonerations or actual-innocence findings —
      including those produced by the office's own Conviction Integrity
      Unit (established 2014) — above a defined count in a rolling
      multi-year window, treated as a signal of systemic charging or
      disclosure error rather than as isolated events.

4.8 — Threshold change-log commitment:
      [ ] Yes — committed
      [ ] Cannot commit — explain: Third-party record. The office has not
          committed to a public threshold change-log; this box is left
          unchecked because only the authority can make that commitment.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect (indirect) — pathway: documented indirect bodily-harm pathway (bodily_harm_indirect, per §4.1/§4.7); safeguard: independent stop paths declared in §5 — Electoral; Judicial; Attorney discipline (statewide judicial); none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Electoral; Judicial; Attorney discipline (statewide judicial); none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Electoral; Judicial; Attorney discipline (statewide judicial); none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Electoral; Judicial; Attorney discipline (statewide judicial); none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: indefinite retention or classification of individuals with no built-in exit; safeguard: independent stop paths declared in §5 — Electoral; Judicial; Attorney discipline (statewide judicial), plus any removal/expiration process; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 R82 none and no generational binding.

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption Rule), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): Wrongful-conviction and prosecutorial-error records (convictions/charges vacated, reversed, or dismissed for disclosure/Brady or other error); conviction-integrity review; the "excess" framing (preventable error vs lawful prosecution). Link: https://codes.ohio.gov/ohio-constitution/section-4.3 — "Courts of appeals shall have such jurisdiction as may be provided by law to review and affirm, modify, or reverse judgments"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates centered on excess/preventable error - convictions or charges vacated/reversed/dismissed for prosecutorial error (incl. Brady disclosure failures) and impairment of a defendant's ability to mount a defense; the office has no direct bodily or ecological harm pathway (detention/incarceration harm is borne via the court and jail). (Sources are ORC felony-prosecution provisions and Crim.R., the office's public record incl. the 2026 jail-audit request, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note in-custody harm to pretrial detainees the office argued to detain is a causally-attenuated pathway; the record records it for completeness with that qualifier.
```

---

## SECTION 5 — What stops it?

> ANNOTATION: Stop paths below are reconstructed from existing constitutional and statutory structure. Relative to most authorities, this office sits within unusually strong, genuinely independent external checks. The framework treats that honestly: these are recorded as strong, not manufactured as weak.

```
STOP PATH 1 — Electoral
  Who can activate it: the electorate of Cuyahoga County.
  Trigger condition: the quadrennial general election (R.C. 309.01),
    judgment-based; the officeholder may be replaced.
  What "stopped" means: the officeholder is replaced; the office persists,
    but the exercise of charging discretion and office policy changes with
    new leadership.
  Independence justification: voters are wholly outside the office's
    reporting structure; the office cannot prevent or penalize the vote.
  Post-stop review process and timeline: a new officeholder takes office
    the first Monday of January after the election and sets policy.
  ANNOTATION: This path changes who exercises the authority; it does not
    by itself halt a specific prosecution. Ohio does not provide a general
    recall for county prosecutors.

STOP PATH 2 — Judicial
  Who can activate it: any defendant with standing (by motion), and the
    court itself; the Eighth District Court of Appeals and the Supreme
    Court of Ohio on review.
  Trigger condition: both threshold- and judgment-based — motions to
    dismiss or suppress, acquittal/Rule 29 judgment, appellate reversal,
    or disqualification of the office with appointment of a special
    prosecutor.
  What "stopped" means: the specific prosecution is halted, evidence
    excluded, charges dismissed, a conviction reversed, or the office
    removed from the case.
  Independence justification: the courts are a separate branch with
    separately elected judges (34 elected Common Pleas judges hear
    criminal cases); they act without the office's cooperation.
  Post-stop review process and timeline: ruling-dependent; appeals run on
    the appellate calendar.

STOP PATH 3 — Attorney discipline (statewide judicial)
  Who can activate it: any person, by grievance to the Office of
    Disciplinary Counsel / the Board of Professional Conduct of the
    Supreme Court of Ohio.
  Trigger condition: professional-misconduct findings against the
    prosecutor or assistant prosecutors.
  What "stopped" means: sanction, suspension, or disbarment of the
    attorney(s); because the office must be staffed by licensed attorneys
    (R.C. 309.06), loss of licensure removes the ability to act.
  Independence justification: the Supreme Court of Ohio's disciplinary
    apparatus is a statewide judicial body, not county-controlled and not
    answerable to the office.
  Post-stop review process and timeline: disciplinary process timeline;
    public orders.

ADDITIONAL PATHS (declared beyond the required three):
  - Supersession / special prosecutor: a court may appoint a special
    prosecutor on conflict; the Ohio Attorney General may participate in
    defined circumstances. Statutory removal of public officers for
    misconduct (R.C. 3.07–3.10) is a further external path.
  - Appropriations: the Cuyahoga County Council and Executive set the
    office's general-fund appropriation; the legislative branch is
    structurally independent. (A partial lever — it constrains capacity,
    it does not direct case decisions.)

5.4 — Penalty for activating stop:
      [x] Confirmed — no penalty applies.
      ANNOTATION: This reflects existing legal structure — voting, prevailing
      on a motion, winning on appeal, and filing a good-faith bar grievance
      carry no penalty imposed by the office. It is a statement about the
      external structure, not a commitment by the office.

5.5 — Stop-path independence verification:
      [x] Yes — explain how: courts, voters, and the Supreme Court of Ohio
          each act without the office's cooperation; none depends on the
          office's internal sign-off. No single point of capture disables
          all three.

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged.
      ANNOTATION: Left unchecked — third-party record. The office is not
      registered and has made no SCBP-08 response commitment; a third party
      cannot acknowledge on its behalf.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): The grand jury; the trial court and jury; appellate and post-conviction review (incl. conviction-integrity processes); the disciplinary bar (professional-conduct rules, incl. Brady duties); the electorate (the office is elective). Link: https://codes.ohio.gov/ohio-constitution/section-4.3 — "Courts of appeals shall have such jurisdiction as may be provided by law to review and affirm, modify, or reverse judgments"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the grand jury, the trial court and jury, appellate/post-conviction review, attorney-discipline rules, and the electorate - the prosecutor's charging discretion is checked chiefly downstream (court/jury/appeal) and periodically (election). The office's own 2026 request for a state audit of the jail project illustrates its independent check role within county government. (Sources are ORC felony-prosecution provisions and Crim.R., the office's public record incl. the 2026 jail-audit request, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note pre-indictment charging discretion has the fewest external checks; the record records the downstream and electoral checks.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under
      this authority):
      1. Office investigators (R.C. 309.07) — investigate and support
         charging within the office's authority. Compensation:
         [x] Other — describe: salaried county employees.
      2. Appointed special prosecutors / outside counsel — act in the
         office's stead on conflict cases. Compensation:
         [x] Other — describe: appointment-based, public funds.
      (Count: 2.)

6.2 — Type 2 dependencies (independent authorities with a structural
      relationship):
      1. Law-enforcement agencies (Cleveland Division of Police, Cuyahoga
         County Sheriff, and ~50+ suburban departments) — UPSTREAM: supply
         arrests and investigations that become charging inputs.
      2. The county grand jury (residents) — UPSTREAM gateway: returns or
         declines indictments the office presents.
      3. Court of Common Pleas (General Division) and the Eighth District
         Court of Appeals — BOTH: adjudicate the office's cases (also a
         stop path).
      4. Ohio Attorney General — relationship for Supreme Court matters and
         supersession in defined circumstances.
      5. County Medical Examiner / Cuyahoga County Regional Forensic
         Science Laboratory and Ohio BCI — UPSTREAM: forensic evidence.
      6. Cuyahoga County Public Defender / appointed defense bar —
         structural adversary required for the adversarial process.
      (Count: 6.)

6.3 — Type 3 dependencies (infrastructure whose failure would
      compromise stop paths or auditability):
      1. Cuyahoga County Clerk of Courts docket and records system — the
         public record by which external parties audit charging volumes
         and outcomes; its failure compromises adversarial-exposure
         auditability (§8.4).
      2. Court case-management / e-filing infrastructure — its failure
         would impede the judicial stop path (§5, path 2) and case tracking.
      (Count: 2.)

6.4 — Capture risk identification:
      [x] No — for the core criminal-prosecution mechanism.
      ANNOTATION: The core mechanism is funded from the county general fund
      (R.C. 309.06); no single private funder, vendor, or partner provides
      >33% of operating support, controls critical data, or supplies
      irreplaceable infrastructure. The funding-linked capture-risk vector
      associated with prosecutorial offices — civil asset forfeiture, where
      proceeds can flow to law-enforcement use — is scoped to the sibling
      forfeiture record (`SCBP-REG-NNNN`) and assessed there, not here.
      Discretionary federal/state grant funding for specific units is a
      monitoring item but is below the 33% threshold.

6.5 — Reversibility-affecting dependencies:
      Pending-case obligations, victim/witness obligations, and records
      custody held jointly with the Clerk of Courts would all slow any
      wind-down (see §9.3).

6.6 — Coordination disclosures:
      The office coordinates operationally with county and municipal law
      enforcement and with multi-agency task forces. ANNOTATION: such
      coordination is ordinary to the function; whether any arrangement
      rises to a shared-authority system under R55/R59 is a question a
      challenger could raise.

6.7 — Disclosure completeness assertion:
      [ ] Asserted.
      ANNOTATION: Left unchecked — third-party record; the dependency list
      is a public-sources reconstruction, not the authority's assertion.

6.8 — External authority operationalization (R72):
      - The county grand jury decides probable cause; the office presents,
        and the public experiences "the State's charge," but the
        indictment rests on the residents' determination. The affected
        party can partially distinguish (the indictment names the grand
        jury).
      - Police probable-cause determinations and arrests are
        operationalized as the factual basis for charges; partially
        distinguishable (the referring agency is identified).
      - Forensic laboratory results (Medical Examiner / BCI) are
        operationalized as evidence; distinguishable via discovery.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): Law-enforcement agencies (which investigate and refer cases); the courts (which adjudicate); the grand jury; county appropriation; the cooperation of victims and witnesses. Link: https://codes.ohio.gov/ohio-revised-code/section-309.08 — "The prosecuting attorney may inquire into the commission of crimes within the county."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: police investigation/referral as the case input, the courts and grand jury for outcomes, county funding, and victim/witness cooperation - the office cannot generate convictions without these. (Sources are ORC felony-prosecution provisions and Crim.R., the office's public record incl. the 2026 jail-audit request, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat police referral as the upstream dependency that most shapes the caseload; the record records it among the structural dependencies.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      Materially-influential inputs to the authority's outcomes include:
      - Charging / declination criteria (source: internal; role: whether
        and what to charge). Aggregate pub: N. Individual pub: partial via
        court docket once charged. Methodology pub: N.
      - Plea-offer practices (source: internal; role: resolution terms).
        Aggregate: N. Individual: N. Methodology: N.
      - Case-prioritization (e.g., dedicated gun-violence and major-trial
        units). Aggregate: partial (press statements). Individual: N.
        Methodology: N.
      - Diversion eligibility criteria. Aggregate: partial. Individual: N.
        Methodology: partial.
      ANNOTATION: Charged-case outcomes are visible through the Clerk's
      public docket; declination decisions (cases never charged) and
      internal charging guidelines are largely not published — an R79
      metric-completeness gap recorded factually.

7.2 — Indirect signals:
      Prosecutorial discretion, unit-level priorities, and office charging
      culture materially influence outcomes without appearing in formal
      published metrics.

7.3 — Algorithmic decision systems:
      [x] Yes — name the system... : Case-management software is used for
          docket and workflow. Whether any predictive or analytic tool
          informs charging, plea, or prioritization is not documented in
          public sources. YAML records `unknown_or_partial`.
      [ ] No

7.4 — Outcome-versus-declaration check:
      [ ] Committed
      [x] Cannot commit — explain: Third-party record; the office has made
          no public R79/R80 outcome-vs-declaration commitment.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): Charging/declination and disposition data; plea and diversion rates; conviction-integrity and exoneration outcomes; appellate reversal rates; the public docket. Link: https://codes.ohio.gov/ohio-revised-code/section-149.43 — "all public records responsive to the request shall be promptly prepared and made available for inspection"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are charging/declination patterns, plea and diversion rates, exoneration/conviction-integrity outcomes, and appellate reversals - much of which is on the public docket, though internal charging criteria are discretionary and not fully published. (Sources are ORC felony-prosecution provisions and Crim.R., the office's public record incl. the 2026 jail-audit request, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note charging discretion is hard to audit from outcome data; the record records the public docket and reversal data as the available signal.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      External: quadrennial elections; judicial review; statewide attorney
      discipline; Ohio Public Records Act (R.C. 149.43) requests; sustained
      press and civic-data scrutiny (e.g., court-data journalism on
      charging and outcomes). Internal: the Conviction Integrity Unit
      reviews innocence claims. A standing, automatic, publicly-reported
      internal drift monitor specific to scope expansion: not documented
      (UNKNOWN).

8.2 — Capture risk monitoring:
      The county budget/appropriations process and public forfeiture
      accounting (the latter in the sibling forfeiture record) are the
      relevant external monitors.

8.3 — Audit interfaces:
      - Proactive: press releases; some aggregate statements; charged-case
        records via the Clerk's public docket (court-side).
      - On request: records under the Ohio Public Records Act.
      - Restricted: grand-jury material (Crim.R. 6), attorney work product,
        ongoing-investigation material, sealed/expunged records, and
        victim-protected information.

8.4 — Adversarial exposure (R81):
      Partial. An external party can evaluate charged-case volumes and
      outcomes through public court records, but declination decisions,
      plea-bargaining patterns, and internal charging guidelines are
      largely not externally visible. Gap recorded.

8.5 — Known structural failure modes:
      Documented categories for prosecutorial authorities generally, and
      reflected in this office's own structures: wrongful conviction (the
      office created a Conviction Integrity Unit in 2014 to review such
      claims); disclosure (Brady / Crim.R. 16) failure; and charging or
      outcome disparity (the subject of published court-data analysis).
      Stated as categories of risk; no pending or alleged matter is stated
      here as established fact.

8.6 — Trade-secret / confidentiality declarations:
      - Category restricted: grand-jury material, work product, ongoing
        investigations, sealed records.
      - Source of restriction: statute and court rule (not trade secret).
      - Auditability mitigation: charged-case outcomes remain visible via
        the public court record; aggregate disclosure is feasible for
        charging/declination data without breaching the above.
      - R67 floor: scope, coercive ceiling, dependencies, reversibility,
        and stop capability are externally assessable from public legal
        structure; the live auditability gap is declination and
        plea-pattern data.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): The courts and appellate review; the disciplinary bar; the electorate; the grand jury; Ohio Public Records (case dockets); any conviction-integrity unit. Link: https://codes.ohio.gov/ohio-constitution/section-4.3 — "Courts of appeals shall have such jurisdiction as may be provided by law to review and affirm, modify, or reverse judgments"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from judicial and appellate review, attorney discipline, the electorate, the grand jury, and public-records access - external accountability primarily downstream and electoral. (Sources are ORC felony-prosecution provisions and Crim.R., the office's public record incl. the 2026 jail-audit request, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note conviction-integrity review is the office's own internal check whose independence varies; the record records the external checks alongside it.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      Reconstructed: ≥730 days (24+ months) from any termination decision
      to full cessation and transfer. Justification: the office is a
      creature of state statute (R.C. Chapter 309); no county actor can
      abolish it. Ending it requires Ohio General Assembly action plus
      transfer of all active prosecutions, victim/witness obligations,
      and records to a successor authority. The figure is an estimate, not
      a verified rehearsal (§9.7). ANNOTATION: not "indefinite" — the floor
      requires a specific duration; this is the reconstructed lower bound.

9.2 — Dismantling process:
      Week 1: cease new charging; freeze intake.
      Months 1–3: transfer pending prosecutions to the designated successor
      (e.g., the Ohio Attorney General or a reconstituted office); notify
      courts and defense.
      Months 3–6: transfer victim/witness obligations; move records custody
      to the Clerk of Courts and successor; wind down the grand-jury
      relationship; reassign or separate staff.
      Beyond 6 months: complete or hand off long-tail cases (capital and
      complex matters) and post-conviction obligations.

9.3 — Entrenchment factors:
      - Statutory basis: cannot be ended at the county level.
      - Active-case and victims'-rights obligations: Ohio's constitutional
        victims' rights (Ohio Const. Art. I §10a) attach to active
        prosecutions and constrain abrupt cessation.
      - Mandatory-function constraint: criminal prosecution is a
        non-optional state function; the office can be dissolved only by
        replacing it with another prosecuting authority (see §9.6).
      - Records custody and downstream propagation (see §9.5).

9.4 — Data disposition:
      - Personal data (victims/witnesses): protected; transferred under
        statute, not released.
      - Institutional / case records: court records held by the Clerk are
        permanent under records-retention schedules; office files
        transferred or retained per schedule.
      - Derived outputs (convictions, charging records): propagated to
        state/federal indices (see §9.5); not unilaterally reversible.
      - Audit logs: retained/transferred to successor.

9.5 — Downstream effect reversibility:
      Convictions and charging records propagate to the Ohio BCI, FBI
      NCIC/III, background-screening systems, and (for qualifying offenses)
      sex-offender registries. On termination, these persist independently;
      no single mechanism in the office's control reverses them. R63/R65
      reversibility is structurally limited — recorded as a finding.

9.6 — Replacement feasibility:
      The authority cannot be dissolved without replacement: some
      prosecuting authority must exist for the county (R51). The structural
      barrier is the mandatory nature of the function; the plan to address
      it is statutory transfer to a successor authority, not simple
      cessation.

9.7 — Reversibility verification:
      No rehearsal or simulated shutdown is on record. The §9.1 figure is
      therefore estimated, not verified (R43).
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): Ohio law (the elected prosecutor serves a four-year term; the office persists by statute, not sunset); elections. Link: https://codes.ohio.gov/ohio-revised-code/section-309.08 — "The prosecuting attorney may inquire into the commission of crimes within the county."
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The office does not "end" in the ordinary sense; the elected prosecutor is term-bounded and re-authorized by election (the current officeholder won a third term in 2024), and the office persists by statute; the realistic change lever is electoral. (Sources are ORC felony-prosecution provisions and Crim.R., the office's public record incl. the 2026 jail-audit request, and public reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat electoral defeat as the operative change lever for the officeholder.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       The State of Ohio (R.C. Chapter 309) establishes and empowers the
       office; the Cuyahoga County electorate authorizes the officeholder
       via quadrennial election.

10.2 — Date of current authorization:
       2025-01-06 (start of the current four-year term, first Monday of
       January following the November 2024 election). ANNOTATION: term-
       boundary dates vary slightly across public sources (some list the
       term end as on or about January 1, 2029); 2029-01-04 is used for
       expiration to match the contemporaneous county term cycle.

10.3 — Authorization expiration date:
       2029-01-04 (current term). ANNOTATION: the *office* is a standing
       statutory authority with no sunset; the recurring re-decision is
       the four-year electoral term, recorded as the operative expiration.

10.4 — Renewal interval:
       4 years.
       ANNOTATION (per SCBP-09 §V and the standing-authority rule): the
       office has no statutory expiration; the most specific recurring
       re-decision is the four-year electoral term (R.C. 309.01), so the
       interval is set to 4 — within the 1–10 bound.

10.5 — Renewal evidence declaration:
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: Left unchecked — third-party record; these are
       commitments only the authority can make at a renewal review.

10.6 — Necessity-decay acknowledgment:
       [ ] Acknowledged.
       ANNOTATION: Left unchecked — authority-only commitment.

10.7 — Aggregate trigger threshold:
       Number of triggers: 30
       Within window of: 90 days
       (Per SCBP-09 §II, set from the declared non-consenting population in
       §2.3 of ~1,200,000, placing the authority in the 1,000,000–
       100,000,000 band: min 25, max 250 in 90 days. 30 sits near the floor.)

10.8 — Aggregate threshold justification:
       Contestability: low (near the §II floor, not the ceiling).

10.9 — Response time window:
       30 days (the SCBP-09 §III default; within the 7–90 bound).

10.10 — Response window justification:
        Not required (not longer than 30 days).
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

```
11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly  [ ] Annually  [ ] Other:
       Content commitments:
       [ ] Operating expenditures (high-level)
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings)
       [ ] Structural dependency status
       ANNOTATION: Left unchecked — third-party record. Existing public
       outputs (press releases; Ohio Public Records Act compliance; the
       Clerk's public docket) exist but are not a framework citizen-ledger
       commitment, which only the authority can make.

11.2 — Threshold change log:
       Within ___ days of change: not committed (third-party record).

11.3 — Interpretation change log:
       Not committed (third-party record).

11.4 — Renewal process visibility:
       [ ] Committed. (Authority-only commitment.)

11.5 — Stop event log:
       [ ] Acknowledged. (Authority-only; registry-side commitment.)
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

> Third-party record: all five assertions are first-person commitments only the authority can make. All boxes are left unchecked and the corresponding YAML flags are `false`.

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
Submitted by (full name): Produced by an AI from public sources on behalf
   of a third-party filer; filer name withheld in the public record.
Role / position within or relationship to the authority: Third party
   (no affiliation with the authority being described).
Date: 2026-06-10
Contact for follow-up (email or other): [to be completed by the filer]
```

---

> **PUBLIC SOURCES ONLY.** This record was produced by an AI from publicly available information and has not been confirmed by the Cuyahoga County Prosecutor's Office. Harm thresholds (§4) and stop paths (§5) are third-party reconstructions, not declarations by the authority. If the authority files corrections about itself, this record is updated in place: `filed_by` flips to `authority`, `status` to `ACTIVE`, the banner is removed, and the Renewal Log records the transition.
