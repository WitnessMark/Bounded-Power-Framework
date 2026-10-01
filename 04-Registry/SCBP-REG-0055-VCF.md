---
mechanism_id: SCBP-REG-0055
mechanism_name: "September 11th Victim Compensation Fund"
authority_acronym: "VCF"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - government
  - other
authority_classification: direct
country: US
region: not_applicable
subregion: not_applicable
primary_postal_code: 20530
primary_address: "September 11th Victim Compensation Fund, U.S. Department of Justice, Civil Division, Washington, DC"
primary_url: "https://www.vcf.gov"
tax_id: not_applicable
registered_date: 2026-06-10
snapshot_date: 2026-06-10
last_reviewed_date: 2026-10-01
record_version: v1.1
authorization_date: 2001-09-22
expiration_date: 2092-09-30
renewal_interval_years: 5
funding_types:
  - federal_government_discretionary
funding_concentration_max_pct: 100
affected_party_categories:
  - customers_voluntary_service_users
  - vulnerable_populations
affected_population_estimate: 400000
non_consenting_population_estimate: 100000
entity_size: large
geographic_specificity: single_nation
geographic_reach: "United States (federal). Claimants have filed from every state; eligibility derives from presence at the September 11, 2001 crash sites (World Trade Center, Pentagon, Shanksville) or the related rescue, recovery, and cleanup areas."
aggregate_threshold_count: 10
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - informational_sovereignty
  - chronic_asymmetry
algorithmic_decision_systems_used: false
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

> ⚠️ **AI-GENERATED · UNVERIFIED · MAY CONTAIN FABRICATED FACTS.** This record was produced by an AI from public sources and has **not** been checked by any human. It may contain invented or inaccurate statements — including fabricated case citations, dates, statutes, names, or events — presented in a confident, authoritative tone. **Do not rely on anything in this record as fact.** It is an unverified structural draft pending human verification, not a finding, an assessment, or an allegation.
>
> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party (`produced_by: ai`) from publicly available information. It has **not** been confirmed by the authority it describes. Every §4 harm threshold, stop path, exclusion, and commitment below is a third-party reconstruction from the authorizing statutes, the administering department's published materials, Congressional Research Service reports, and public reporting, not a declaration made by the September 11th Victim Compensation Fund. Adopted, publicly recorded facts (the authorizing Acts, the statutory litigation waiver, the statutory preclusion of judicial review, published award totals) are stated as fact with their sources named. Reconstructed thresholds are marked as candidates. If the authority files corrections, this record is updated in place: the banner is removed, `filed_by` flips to `authority`, and `status` flips to `ACTIVE`.
>
> **Are you the organization described in this record?** You can respond to it or correct it. File an [Authority Response](https://github.com/WitnessMark/BPF/issues/new?template=authority-response.yml) or email WitnessMarkGitHub@proton.me. Corrections are made in place, and the record's history is kept.

---

# Mechanism Record — September 11th Victim Compensation Fund

*Bounded Power Framework — Structural Disclosure Form (v1.0 structure)*

---

## SECTION 1 — What is this authority?

> ANNOTATION (why a harm-repair body is an authority): The VCF exists to *repair* harm — to compensate persons injured or bereaved by the September 11, 2001 attacks and their aftermath. It is recorded here because repair is itself an exercise of bounded power: the Fund defines who is eligible, what conditions and losses count, how much repair is owed, and on what terms it is paid. Its defining instrument is a trade — to receive compensation, a claimant waives the right to sue — and its determinations are, by statute, final and not subject to judicial review. Those are real, disclosable powers over a person's legal rights, and the framework applies to them no less than to a coercive authority. The benevolent purpose is precisely why the structural disclosure matters: benevolence lowers scrutiny.
>
> ANNOTATION (register): This record concerns the structure of the *compensation authority*, not the events of September 11, 2001. Documented critiques (award disparities; the finality and unreviewability of determinations) are stated plainly with sources; the neutral register does not soften them, and the Fund's genuinely protective and well-regarded features are not inflated away.

```
1.1 — Mechanism name (the public identifier, not the legal name):
      September 11th Victim Compensation Fund ("the VCF," "the Fund").

1.2 — Functional description:
      The VCF provides cash compensation to certain persons whose health was affected by,
      or who died as a result of, the September 11, 2001 attacks and the rescue, recovery,
      and cleanup that followed. In plain functional terms it:
      - determines a claimant's eligibility (presence at a covered site within defined
        periods, and a physical health condition certified under the World Trade Center
        Health Program);
      - determines the amount of compensation, comprising economic loss (such as lost
        earnings, subject to statutory limits) and noneconomic loss (such as pain and
        suffering, subject to limits), reduced by collateral offsets; punitive damages are
        prohibited by statute;
      - requires, as a condition of filing, that the claimant waive the right to bring or be
        party to a civil action for September 11–related damages (with limited statutory
        exceptions, and rules requiring prior related litigation to have been resolved);
      - issues determinations that are, by statute, final and not subject to judicial review;
        a dissatisfied claimant may appeal to a VCF-appointed hearing officer and may amend a
        claim with new material, but there is no further appeal and no judicial review.
      It does NOT compel anyone to file, deliver health care (that is the World Trade Center
      Health Program), legislate its own authorization or funding (Congress does), or pay
      punitive damages.

1.3 — Authority classification:
      [x] Direct — issues binding determinations of eligibility and compensation and
          conditions payment on a binding waiver of litigation rights.
      [ ] Indirect
      [ ] Both
      ANNOTATION: a minor indirect channel — the Fund's valuations and the waiver shape the
      surrounding litigation and insurance landscape — is noted in §3.5; it does not change
      the classification.

1.4 — Domain (select primary; mark others if applicable):
      [x] Government (primary)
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
      [x] Other (describe): federal victim-compensation / harm-redress authority.
      ANNOTATION: the YAML records `government` (primary) and `other`; there is no dedicated
      "redress / compensation" value in the enum, so `other` carries the functional descriptor.

1.5 — Statutory or constitutional basis:
      Created by Title IV of the Air Transportation Safety and System Stabilization Act
      (enacted September 22, 2001). The original Fund ("VCF1") operated 2001–2004 under
      a Special Master. The Fund was reopened by the James Zadroga 9/11 Health
      and Compensation Act of 2010 (effective 2011), reauthorized in 2015, and permanently
      authorized by the Never Forget the Heroes: James Zadroga, Ray Pfeifer, and Luis Alvarez
      Permanent Authorization of the September 11th Victim Compensation Fund Act of 2019
      (P.L. 116-34), which set a claim-filing deadline of October 1, 2090, authorized the
      Fund through the end of FY2092, and appropriated "such sums as may be necessary." The
      Fund is administered by the Civil Division of the U.S. Department of Justice; the
      Attorney General appoints the Special Master and up to two deputies.
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): The VCF's authorizing statutes - Title IV of the Air Transportation Safety and System Stabilization Act (P.L. 107-42, 2001; original VCF administered by a Special Master); the James Zadroga 9/11 Health and Compensation Act of 2010 (reactivated the VCF, opened Oct 2011); the 2015 Reauthorization (caps on noneconomic loss; WTC Health Program to 2090); and the 2019 "Never Forget the Heroes" Permanent Authorization Act (P.L. 116-34; full funding; claim deadline Oct 1, 2090); administered by DOJ via a Special Master. Link: https://www.vcf.gov/about — "appropriates such funds as may be necessary to pay all eligible claims"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and the indirect/administrative classification verified against the statutes and DOJ materials; the VCF is a compensation authority - it determines eligibility (a covered-site presence plus a WTC Health Program-certified condition) and amount (capped economic plus noneconomic loss, minus collateral offsets; no punitive damages), and requires a tort waiver as a condition of filing. (Sources are the VCF's authorizing statutes (the 2001 Act, the 2010/2015 Zadroga Acts, and the 2019 Permanent Authorization Act) and DOJ program materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify the VCF as purely beneficial (not an "authority" that harms); the record records its real bounded-power dimensions - the litigation waiver and the eligibility/amount determinations that can deny or reduce.
```

---

## SECTION 2 — Who can this authority act upon?

> ANNOTATION: The VCF is opt-in: it acts upon persons who *elect* to file. The framework-relevant population is therefore "voluntary-but-bound" — once a claimant files, the determination and the waiver bind them, with no judicial recourse. The §2.3 figure reflects that bound-once-elected population, not a coerced one.

```
2.1 — Affected party categories (select all that apply):
     [ ] General public
     [ ] Residents of defined geographic area
     [x] Customers / voluntary service users — claimants who elect to seek compensation
         (9/11 responders, survivors, and the personal representatives of those who died).
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [ ] Criminal justice involved individuals
     [ ] Children / minors
     [x] Vulnerable populations — persons who are ill or injured, and bereaved families,
         engaging with the Fund while unwell or grieving.
     [ ] Future generations
     [ ] Non-consenting third parties
     ANNOTATION: defendants who would otherwise have been sued benefit from (rather than are
     harmed by) the waiver; they are not recorded as an affected harmed party.

2.2 — Approximate number of people directly affected:
      ASSUMPTION: on the order of 400,000 — the broad population potentially eligible
      (responders and survivors exposed at the covered sites; the World Trade Center Health
      Program enrolls well over 100,000 members, and the potentially eligible exposed
      population is larger). Order-of-magnitude estimate.

2.3 — Of the affected population, what number/proportion are non-consenting:
      ASSUMPTION: on the order of 100,000 — claimants who have filed and are therefore bound
      by final, judicially unreviewable determinations and by the litigation waiver. Since
      its reopening the Fund has made awards to nearly 56,000 claimants (per CRS, cumulative
      as of that report and growing); the bound population includes awarded, denied, and
      pending claimants. ANNOTATION: this is the "voluntary-but-bound" sense of non-consent;
      the figure governs the §10.7 SCBP-09 §II band and is set at the band floor in §10.7 to
      reflect the Fund's opt-in, non-coercive footprint.

2.4 — Vulnerable population specifics:
      [ ] Children (under age of majority)
      [x] Patients during medical care — many claimants are actively ill (cancers and
          respiratory conditions) while navigating the claims process.
      [ ] Detained or confined persons
      [ ] Persons in coercive economic relationships
      [x] Persons unable to advocate for themselves — the bereaved and the seriously ill,
          for whom the application and appeal process imposes real burden.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): Eligible 9/11 responders, survivors, and the representatives of the deceased who file claims; the record's affected estimates. Link: https://www.vcf.gov/about — "extends the VCF's claim filing deadline from December 18, 2020, to October 1, 2090"
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is eligible responders, survivors, and representatives of the deceased; filing is voluntary, but the tort waiver conditions it. The figure anchors the §10.7 threshold range. (Sources are the VCF's authorizing statutes (the 2001 Act, the 2010/2015 Zadroga Acts, and the 2019 Permanent Authorization Act) and DOJ program materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the universe expands over time as latent illnesses are certified; the record uses the eligible-claimant population.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      [ ] Single municipality   [ ] Multi-municipality   [ ] Single county/parish
      [ ] Multi-county   [ ] Single state/province   [ ] Multi-state
      [x] Single nation — a federal program; claimants have filed from every state.
      [ ] Multi-national   [ ] Global
      ANNOTATION: eligibility derives from presence at the covered crash/recovery sites, but
      claimants reside nationwide.

3.2 — Coercive ceiling:
      The Fund's strongest action against any party is to **determine eligibility and the
      amount of compensation, to make that determination final and not subject to judicial
      review, and to require — as the condition of compensation — a binding waiver of the
      right to sue for September 11–related damages.** Specifically and at its limit, it can:
      - grant, reduce, or deny an award, applying statutory formulas and limits;
      - define, within statutory and regulatory bounds, the covered periods, covered sites,
        and (via the World Trade Center Health Program) the eligible health conditions;
      - bind the claimant to the waiver and to a determination from which there is no appeal
        beyond an internal hearing officer and no judicial review.
      It has NO power to compel a person to file, to detain, fine, or tax, to award punitive
      damages, or to act against anyone who does not bring a claim.
      ANNOTATION: per SCBP-09 §VIII the coercive ceiling is specific and bounded — the power
      to define eligible harm, set the award, require a release, and decide with finality.

3.3 — Resource ceiling:
      Maximum operating budget: the 2019 Act appropriates "such sums as may be necessary"
      through FY2092; there is no cap on total awards. Cumulative awards since reopening
      exceed $12.6 billion to nearly 56,000 claimants (per CRS, as of that report).
      Maximum staff (FTE): a unit within the DOJ Civil Division, the Special Master and up to
      two deputies, plus a panel of (largely pro bono) hearing officers appointed by the
      Attorney General. Exact FTE UNKNOWN; the administrative footprint is modest relative to
      the financial throughput.
      Maximum data systems and data volume: the VCF claims and records systems, holding
      claimants' medical, employment, and financial records. Volumes UNKNOWN.

3.4 — Explicit exclusions — what this authority may NOT do:
      [x] Action exclusions: may not award punitive damages (statutory prohibition); may not
          compel participation; may not pay for losses already compensated from collateral
          sources (offset).
      [x] Procedural exclusions: limits each claimant to a single claim (amendable with new
          material); requires any prior 9/11-related litigation to have been resolved before
          filing.
      [x] Data exclusions: ANNOTATION — claimant data is collected for adjudication; this
          record reconstructs (it does not assert as the Fund's commitment) that such data
          should not be retained beyond necessity or used outside adjudication (see §4.6).
      [ ] Geographic exclusions:   [ ] Temporal exclusions:
      [x] Other exclusions: cannot itself extend its own authorization or appropriate its own
          funds (Congress does); cannot deliver health care (the WTC Health Program does).
      ANNOTATION: these are statutory/regulatory limits, reconstructed by a third party, not
      the authority's own declared §3.4 commitments.

3.5 — Indirect influence boundaries:
      Classified Direct (§1.3). The indirect channel: the waiver removes claims from the tort
      system, and the Fund's valuations function as a de facto schedule that shapes
      expectations in related litigation and insurance. Noted for completeness.

3.6 — Anti-proxy declaration:
      Reconstructed (R66): the waiver-for-compensation structure is the Fund's central
      mechanism, openly stated in statute rather than achieved by proxy. The framework-
      relevant concern is the inverse of proxy substitution — that "repair" via a final,
      unreviewable, litigation-extinguishing determination can substitute for the
      accountability a lawsuit's discovery might have produced. This is recorded in §4.2 as a
      declared harm surface, not as a hidden proxy.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII, §VIII.*

---

### Evidence Basis — Section 3

```text
Source(s): The authorizing statutes (determine eligibility and compensation amount; reduce awards by collateral offsets and statutory caps; require, as a condition of any award, a waiver of the right to sue for 9/11-related damages); the bounds of the statute, the Special Master's published procedures, and an appeal process; the limits that it cannot award punitive damages or compensate outside the statutory criteria. Link: https://www.vcf.gov/about — "appropriates such funds as may be necessary to pay all eligible claims"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is an administrative benefit-granting power - eligibility and amount determinations, with statutory caps and a required tort waiver - bounded by the statute, the Special Master's procedures, and appeal. (Sources are the VCF's authorizing statutes (the 2001 Act, the 2010/2015 Zadroga Acts, and the 2019 Permanent Authorization Act) and DOJ program materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could rank the tort waiver as the key bounded-power feature (a rights-for-compensation trade); the record records it as a condition of filing.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION: A repair authority's harms are not coercive injuries; they are the harms of *exercising the power to repair* — defining harm too narrowly, valuing it unequally, foreclosing recourse, or holding sensitive data. Thresholds below are third-party reconstructions, stated as candidate measurable conditions. Three of the six core categories are marked Not applicable rather than fitted with invented thresholds.

```
4.1 — Bodily harm threshold:
      [x] Not applicable — justification: the Fund responds to bodily harm; it does not cause
      it. A contesting party may file a Challenge under SCBP-08.

4.2 — Agency impairment threshold:
      Threshold (candidate, measurable): a stop review is warranted if eligibility or
      valuation determinations of broad consequence are made without an accessible,
      independent review path, or if the waiver-and-finality structure forecloses recourse
      disproportionate to the repair offered. Rationale and documented basis: by statute, the
      Special Master's determinations are final and not subject to judicial review (a claimant
      may appeal to a VCF-appointed hearing officer and amend with new material, but no court
      may review the decision); and by statute, filing waives the right to sue. Together these
      remove a claimant's legal recourse and can let final, private redress substitute for the
      accountability that litigation discovery might have produced. Stated as adopted statutory
      features, not as alleged misconduct.
      [ ] Not applicable

4.3 — Ecological damage threshold:
      Reversible sub-threshold cost (measurable condition that triggers stop review):
      [x] Not applicable — justification: the Fund responds to harm and exercises no ecological
      authority.
      Irreversible ecological floor (R82): any activity that could authorize, cause, or
      accumulate toward crossing a defined irreversible ecological threshold:
      [x] None — basis: the Fund's function is adjudicating and paying compensation claims; it
      has no physical operations, emissions, land use, or resource extraction by which an
      irreversible ecological threshold could be crossed.

4.4 — Generational binding threshold:
      [x] Not applicable — justification: the Fund creates no obligation binding future
      generations; it has a built-in sunset (filing deadline 2090; authorization through
      FY2092). The permanence that does exist is the finality of an individual award, recorded
      under §4.2.

4.5 — Communicative suppression threshold:
      [x] Not applicable — justification: the Fund does not police speech or assembly. The
      waiver constrains litigation, not expression (recorded under §4.2).

4.6 — Informational sovereignty threshold:
      Threshold (candidate, measurable): a stop review is warranted if claimant data (medical,
      employment, financial records, and the WTC Health Program certifications the Fund relies
      on) is retained beyond the period necessary for adjudication and program integrity, or is
      used or shared outside adjudication. Rationale: eligibility and valuation require
      claimants — often seriously ill — to disclose extensive sensitive records, which the Fund
      holds.
      [ ] Not applicable

4.7 — Additional harm thresholds (any harm category not covered above):
      Category name: Chronic distributional asymmetry (unequal repair).
      Threshold (candidate, measurable): a stop review is warranted if award distributions show
      systematic disparity correlated with claimants' pre-harm income or status beyond what the
      statutory loss formula transparently justifies. Rationale: because economic-loss awards
      track lost earnings, higher-earning claimants receive larger awards; the equity of this
      design was a prominent documented critique of VCF1's methodology. Recorded in YAML as
      `chronic_asymmetry`.

4.8 — Threshold change-log commitment (per R08):
      [ ] Yes — committed
      [x] Cannot commit — explain: this is a third-party record; a change-log commitment is a
          first-person commitment only the authority can make. The Fund does publish its
          policies and procedures and reassesses them at least every five years by statute.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] No effect — basis: §4.1 not applicable; no direct physical-contact pathway.
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Congress; Audit and oversight bodies; Internal appeal and amendment (claimant-level); none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Congress; Audit and oversight bodies; Internal appeal and amendment (claimant-level); none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Congress; Audit and oversight bodies; Internal appeal and amendment (claimant-level); none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4 / chronic_asymmetry; safeguard: independent stop paths declared in §5 — Congress; Audit and oversight bodies; Internal appeal and amendment (claimant-level); none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 R82 none and no generational binding.

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption Rule), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): AI-reconstructed candidates, in the administrative register: erroneous eligibility denials or under-compensation; the tort-waiver tradeoff (a claimant surrenders the right to sue to receive compensation); and funding-driven award reductions - documented in Feb 2019, when a funding shortfall forced announced cuts of 50% (pending) and 70% (future) before the 2019 Act restored full funding. No bodily/liberty harm; the harm register is economic/procedural. Link: https://www.vcf.gov/about — "appropriates such funds as may be necessary to pay all eligible claims"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates in the economic/procedural register - denial/under-compensation, the waiver tradeoff, and funding-contingent award cuts (the documented 2019 shortfall) - with no bodily or liberty harm available to this authority. (Sources are the VCF's authorizing statutes (the 2001 Act, the 2010/2015 Zadroga Acts, and the 2019 Permanent Authorization Act) and DOJ program materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat the VCF as purely remedial; the record records the waiver condition and the funding-contingency as its bounded-power features.
```

---

## SECTION 5 — What stops it?

> ANNOTATION: The framework-defining finding here is at the individual level: because judicial review of VCF determinations is precluded by statute, a single claimant has **no independent stop path** — only an internal appeal to a VCF-appointed hearing officer. The genuinely independent checks are systemic (Congress; audit bodies). Independence and the individual-level gap are recorded separately.

```
STOP PATH 1 — Congress
  Who can activate it: Congress, which authorized, funds, amends, and may terminate or
    restructure the Fund.
  Trigger condition: both — structural concern (threshold/oversight) and legislation
    (judgment). Congress has exercised this repeatedly: reopening the Fund (2011), removing
    caps and curing a funding shortfall (2019), and setting the reassessment cadence.
  What "stopped" means: the Fund's mandate, funding, terms, or existence are changed by law.
  Independence justification: Congress is external to and superior to the Fund.
  Post-stop review process and timeline: the legislative process.

STOP PATH 2 — Audit and oversight bodies
  Who can activate it: the Government Accountability Office and the DOJ Office of the Inspector
    General (audit and investigation), together with the statutory requirement that the Fund
    reassess its policies and procedures at least every five years, and public/advocacy
    oversight (e.g., responder and survivor advocacy organizations) and the press.
  Trigger condition: threshold-based — findings of error, inequity, or maladministration.
  What "stopped" means: documented findings and recommendations, statutory reassessment, and
    political pressure that constrain or correct the Fund.
  Independence justification: GAO and the OIG are independent of the Fund's line management.
  Post-stop review process and timeline: those bodies' own processes.

STOP PATH 3 — Internal appeal and amendment (claimant-level)
  Who can activate it: a dissatisfied claimant, by appealing to a VCF-appointed hearing officer
    (non-adversarial hearing) or amending a claim with new material.
  Trigger condition: judgment-based — disagreement with an eligibility or award decision.
  What "stopped" means: a determination is revised in the claimant's favor.
  Independence justification: ANNOTATION — this is INTERNAL. The hearing officers are appointed
    under the Fund's authority, and there is no further appeal and no judicial review. This path
    is counted because it is the only individual-level recourse, but it is expressly not
    independent; STOP PATHS 1 and 2 are the independent (systemic) checks. The statutory
    preclusion of judicial review is itself the central R13/R32 finding of this record.

5.4 — Penalty for activating stop:
      [x] Confirmed — no penalty applies: the appeal and amendment process is a provided right,
          and hearings are non-adversarial; appealing does not reduce or jeopardize an award.
      [ ] Exception claimed
      ANNOTATION: the litigation waiver is the *condition of entry*, not a penalty for
      challenging a decision; it is recorded in §3.2 and §4.2, not here.

5.5 — Stop-path independence verification:
      [ ] Yes
      [x] No — explain: only the systemic checks (Congress; GAO/OIG) are independent. At the
          individual claimant level there is no independent stop, because judicial review is
          precluded by statute and the only recourse is an internal hearing officer. This is a
          structural finding under R13 (Unplug-Ability) and R32 (Independent Stop Authority),
          recorded honestly rather than papered over.

5.6 — Civic trigger acknowledgment (per SCBP-08):
      [ ] Acknowledged
      ANNOTATION: left unchecked per the third-party convention.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): The authorizing statutes and Congress (which set the criteria and the funding - the 2019 Act being the decisive example); the Special Master's published procedures and the claim-appeal process; judicial review (limited); the WTC Health Program's independent medical certification (a gatekeeping check on eligibility). Link: https://www.vcf.gov/about — "extends the VCF's claim filing deadline from December 18, 2020, to October 1, 2090"
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from Congress (criteria and funding), the Special Master's procedures and appeals, limited judicial review, and the independent WTC Health Program certification - the 2019 funding restoration being the decisive instance. (Sources are the VCF's authorizing statutes (the 2001 Act, the 2010/2015 Zadroga Acts, and the 2019 Permanent Authorization Act) and DOJ program materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the 2019 funding fix shows Congress is the ultimate stop on award adequacy; the record records it.
```

---

## SECTION 6 — What does it depend on?

> ANNOTATION: Dependencies reconstructed from public sources, limited to what is known and stop-path- or auditability-relevant.

```
6.1 — Type 1 dependencies (operational extensions acting under this authority):
      1. VCF-appointed hearing officers (largely pro bono, under special appointment by the
         Attorney General) who decide claimant appeals. Compensation: [x] Other — pro bono /
         special appointment.
      2. Claims-administration staff and contractors who intake, process, and document claims
         under the Fund's authority. Compensation: [x] Other — federal staff/contract; terms
         UNKNOWN.

6.2 — Type 2 dependencies (independent authorities with a structural relationship):
      1. Attorney General / U.S. Department of Justice (Civil Division) — appoints and oversees
         the Special Master, who serves at the Attorney General's pleasure (upstream).
      2. Congress — authorization, funding, and amendment (upstream).
      3. World Trade Center Health Program (administered through the CDC/NIOSH) — certifies the
         health conditions on which VCF eligibility for physical conditions depends.
      4. U.S. Treasury — disbursement of awards.
      5. The judiciary — interacts with the waiver and prior-litigation rules, though judicial
         review of VCF determinations themselves is precluded by statute.

6.3 — Type 3 dependencies (infrastructure whose failure would compromise function or
      auditability):
      1. The VCF claims and records systems — the authoritative record of determinations; loss
         or withholding would impair oversight and the amendment/appeal process.
      2. The appropriations mechanism — awards depend on funding; a shortfall in 2019 forced
         pro rata award reductions until Congress acted, illustrating this dependency.

6.4 — Capture risk identification:
      [ ] No
      [x] Yes — identify and describe: two structural concentrations. (a) The Special Master
          serves at the pleasure of the Attorney General, placing the redress authority's
          decision-maker under executive removal power (an R03 political-direction
          susceptibility). (b) Eligibility for health-condition claims depends on the externally
          controlled WTC Health Program covered-conditions list, a critical-input dependency the
          Fund does not control. ANNOTATION: `funding_concentration_max_pct` is 100 because the
          Fund is entirely federally funded — ordinary government funding, not the capture
          finding; the §6.4 findings are the removal power over the Special Master and the
          external eligibility-certification dependency.

6.5 — Reversibility-affecting dependencies:
      The finality/unreviewability of determinations and the irrevocable waiver mean an
      individual award, once elected, is effectively unwindable (§9.5); the appropriations
      dependency affects program continuity.

6.6 — Coordination disclosures:
      The Fund coordinates with the WTC Health Program (eligibility certification) and operates
      within DOJ. These are distinct authorities; the Fund is a bounded program, not a merged
      authority.

6.7 — Disclosure completeness assertion:
      [ ] Asserted — left unchecked per the third-party convention.

6.8 — External authority operationalization (R72):
      - The WTC Health Program's condition certifications are operationalized by the Fund as the
        basis for health-condition eligibility; a claimant experiences "the VCF's" eligibility
        decision, though the underlying medical certification is the Health Program's. Precise
        data-flow terms not fully public are flagged UNKNOWN.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): Congressional authorization and funding; DOJ administration and the Special Master; the WTC Health Program (medical certification); claimant documentation; the Treasury. Link: https://www.vcf.gov/about — "appropriates such funds as may be necessary to pay all eligible claims"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: Congressional authorization/funding, DOJ administration, the WTC Health Program's certification, claimant documentation, and the Treasury. (Sources are the VCF's authorizing statutes (the 2001 Act, the 2010/2015 Zadroga Acts, and the 2019 Permanent Authorization Act) and DOJ program materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note eligibility depends on the separate WTC Health Program's certification; the record records that gatekeeping dependency.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      Reconstructed; for each: aggregate / individual / methodology publication (Y/N).
      - Award totals, claim counts, eligibility and award rates. Aggregate: Y (the Fund
        publishes regular status reports and an annual report). Individual: N. Methodology:
        Y (published policies and procedures; loss formulas in statute/regulation).
      - Loss computation (economic and noneconomic). Aggregate: partial. Individual: N.
        Methodology: Y (statutory formulas, limits, and collateral offsets are published).
      ANNOTATION: the Fund is comparatively transparent at the aggregate level (regular public
      reporting and a statutory five-year reassessment). The auditability gap is at the
      individual level, where determinations are final and judicially unreviewable (§5, §8).

7.2 — Indirect signals:
      Reconstructed: the WTC Health Program's evolving covered-conditions list materially shapes
      who is eligible over time; no undisclosed signal material to outcomes was identified.

7.3 — Algorithmic decision systems:
      [ ] Yes
      [x] No — determinations are made by the Special Master and staff applying statutory
          formulas and published policies; the loss computation is formulaic but human-
          administered, not an automated/ML decision system about individuals. Recorded `false`.

7.4 — Outcome-versus-declaration check:
      [ ] Committed
      [x] Cannot commit — a first-person commitment only the authority can make; left per the
          third-party convention.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): The VCF's published policies and procedures; award and claim-volume data; the Special Master's reports; administrative-cost ratios. Link: https://www.vcf.gov/about — "appropriates such funds as may be necessary to pay all eligible claims"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are the published policies, award/claim data, Special Master reports, and administrative-cost ratios - the program's reporting is public. (Sources are the VCF's authorizing statutes (the 2001 Act, the 2010/2015 Zadroga Acts, and the 2019 Permanent Authorization Act) and DOJ program materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the published award data makes the program unusually transparent; the record records it.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      Reconstructed: external and statutory. The Fund publishes frequent status reports and an
      annual report; the 2019 Act requires reassessment of policies and procedures at least
      every five years; Congress, GAO, the DOJ OIG, advocacy organizations, and the press
      monitor it. No internal automated drift trigger was located, nor is one obviously needed
      for a published, opt-in program.

8.2 — Capture risk monitoring:
      Reconstructed: the Special-Master-at-the-AG's-pleasure structure and the WTC Health
      Program eligibility dependency (§6.4) are visible in public materials; oversight is by
      Congress, GAO, and the OIG. No dedicated capture-risk monitor specific to these was located.

8.3 — Audit interfaces:
      - Published proactively: status reports, annual reports, the five-year policy reassessment,
        eligibility and award policies, and the statutory loss formulas.
      - Available on request: records under the Freedom of Information Act, subject to exemptions.
      - Restricted: individual claimant files (sensitive medical/financial data).

8.4 — Adversarial exposure (R81):
      Strong at the aggregate level (regular public reporting; published methodology), weak at
      the individual level (no judicial review of a specific determination; appeal is internal).
      The principal gaps: independent review of an individual award, and the equity of award
      distribution across income strata (§4.7).

8.5 — Known structural failure modes:
      Reconstructed and documented: (a) funding shortfalls forcing award reductions (2019, until
      Congress acted); (b) award disparities tracking pre-harm earnings (the VCF1 equity
      critique); (c) eligibility exclusions where a condition or presence cannot be certified;
      (d) the substitution of final, unreviewable, litigation-extinguishing redress for
      adversarial accountability (§4.2).

8.6 — Trade-secret / confidentiality declarations:
      Reconstructed: confidentiality attaches to individual claimant data (appropriate), not to
      methodology (which is published). No R67-floor secrecy concern at the methodology level was
      located; the auditability concern is the statutory bar on judicial review of determinations.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): Congress (which reauthorizes and funds); the DOJ; the Special Master's transparency reporting; advocates and the press; the courts. Link: https://www.vcf.gov/about — "extends the VCF's claim filing deadline from December 18, 2020, to October 1, 2090"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from Congress, the DOJ, the Special Master's reporting, advocates/press, and the courts - the 2019 funding fight a prominent instance of public/Congressional oversight. (Sources are the VCF's authorizing statutes (the 2001 Act, the 2010/2015 Zadroga Acts, and the 2019 Permanent Authorization Act) and DOJ program materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note responder/survivor advocacy was decisive in the 2019 reauthorization; the record records it.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      The Fund has a built-in end: the claim-filing deadline is October 1, 2090, and
      authorization runs through the end of FY2092. Congress could also wind it down earlier by
      statute. An orderly closure of intake and adjudication is a matter of months to a few
      years once triggered. ANNOTATION: VCF1 closed in 2004 and the Fund was later reopened —
      a demonstrated wind-down-and-restart precedent.

9.2 — Dismantling process:
      Reconstructed: statutory sunset (or earlier legislation) ends intake; pending claims are
      adjudicated and paid; records are retained or transferred under federal records and
      privacy rules; remaining functions close.

9.3 — Entrenchment factors:
      Moderate. The Fund is sympathetic, permanently authorized through 2090, and well funded,
      which entrenches it politically — but, unlike a standing institution with no sunset, it
      carries a statutory expiration (a positive R28/R57 finding). The entrenchment concern is
      less about cessation than about the irreversibility of individual determinations (§9.5).

9.4 — Data disposition:
      - Personal data (medical, employment, financial): retained under federal records/privacy
        rules during and after the program; retention limits not specified here (§4.6).
      - Institutional records and determinations: preserved as the authoritative record.
      - Derived outputs (awards, waivers): final; the waiver is irrevocable once an award is
        accepted (R60, R63).

9.5 — Downstream effect reversibility:
      Low at the individual level. An accepted award is final and the waiver of litigation rights
      is irrevocable; a claimant cannot later un-elect the Fund to pursue a lawsuit. This is the
      Fund's central reversibility limitation (R63, R65) and the counterpart to its expedited,
      certain compensation.

9.6 — Replacement feasibility:
      High at the program level: Congress has shown it can close and reopen the Fund and could
      replace it with a successor mechanism without ending compensation. The barrier a successor
      inherits is the set of already-final determinations and waivers (R51, R61).

9.7 — Reversibility verification:
      Partially demonstrated. Program-level reversibility is verified by precedent (VCF1 closed
      2004; reopened 2011) (R43). Individual-determination reversibility is, by design, low —
      verified in the opposite direction by the statutory finality and waiver.
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): The VCF is permanently authorized with claims accepted through Oct 1, 2090; it would "end" only by that sunset or by Congressional action; no near-term sunset. Link: https://www.vcf.gov/about — "extends the VCF's claim filing deadline from December 18, 2020, to October 1, 2090"
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The Fund does not "end" in the near term; it is permanently authorized through the Oct 1, 2090 claim deadline and would change only by Congressional action. (Sources are the VCF's authorizing statutes (the 2001 Act, the 2010/2015 Zadroga Acts, and the 2019 Permanent Authorization Act) and DOJ program materials, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the 2090 horizon functions as a long sunset; the record records the permanent authorization.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       Congress. Created by Title IV of the Air Transportation Safety and System Stabilization
       Act (September 22, 2001); reopened by the James Zadroga 9/11 Health and Compensation Act
       of 2010; reauthorized 2015; permanently authorized by P.L. 116-34 (2019). Administered by
       the Civil Division of the U.S. Department of Justice. The Special Master is appointed by, and serves at the pleasure of, the Attorney General,
       who may also appoint up to two deputies.

10.2 — Date of current authorization:
       2001-09-22 (original creation). The current permanent authorization dates to 2019
       (P.L. 116-34).

10.3 — Authorization expiration date:
       2092-09-30 (end of FY2092). ANNOTATION: the claim-filing deadline is 2090-10-01; the
       Fund's authorization runs through the end of FY2092. Unlike a standing institution, the
       Fund carries an explicit sunset (a positive finding under R28/R57).

10.4 — Renewal interval:
       5 years. ANNOTATION: the 2019 Act requires the Fund to reassess its policies and
       procedures at least once every five years — a defined, recurring re-decision cycle within
       the SCBP-09 §V bound of 1–10 years. (The standing-authority proxy rule is not needed here:
       the Fund has both an expiration and a statutory reassessment cadence.)

10.5 — Renewal evidence declaration (per SCBP-03 §5.1, R47):
       [ ] Scope integrity evidence   [ ] Harm compliance evidence
       [ ] Stop path integrity evidence   [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: left unchecked per the third-party convention. In practice the Fund's status
       reports, annual reports, and five-year reassessments supply substantial evidence.

10.6 — Necessity-decay acknowledgment (R62):
       [ ] Acknowledged — left unchecked per the third-party convention.

10.7 — Aggregate trigger threshold:
       Number of triggers: 10
       Within window of: 90 days
       (Per SCBP-09 §II: the declared non-consenting population of ~100,000 sits at the boundary
       of the 100,000–1,000,000 band, for which the bounds are minimum 10-in-90-days and maximum
       50-in-90-days. The declared value sits at the band floor, reflecting the Fund's opt-in,
       non-coercive footprint.)

10.8 — Aggregate threshold justification:
       The non-consenting (voluntary-but-bound) population governs the band (SCBP-09 §II). For an
       opt-in redress program binding on the order of 100,000 claimants, a band-floor threshold of
       10-in-90-days keeps aggregate review reachable while filtering noise.
       `aggregate_threshold_contestability` is `low`.

10.9 — Response time window:
       30 days (the SCBP-09 §III default; within the 7–90 day bound).

10.10 — Response window justification (required if longer than 30 days):
        Not applicable — the declared window is the 30-day default.
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

> ANNOTATION: describes observed publication practice; forward commitments are first-person and left unchecked per the third-party convention.

```
11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly  [x] Annually  [ ] Other: (also frequent interim status reports)
       Content commitments — published in practice:
       [x] Operating expenditures (high-level) — award totals and program statistics
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings)
       [x] Structural dependency status — partial (relationship to the WTC Health Program is public)
       [x] Other: regular status reports, an annual report, the five-year policy reassessment, and
           published eligibility/award policies and loss formulas.

11.2 — Threshold change log:
       No first-person harm-threshold change log exists (third-party record). The Fund publishes
       and periodically reassesses its policies and procedures (statutory five-year cadence).
       Window: not applicable.

11.3 — Interpretation change log:
       Policy and procedure changes are recorded in the Fund's published reassessments and policy
       documents (R16 partial).

11.4 — Renewal process visibility:
       [ ] Committed — the statutory reassessment and reauthorization history are public; left
       unchecked as a forward commitment per the third-party convention.

11.5 — Stop event log:
       [ ] Acknowledged — registry-side commitment; left unchecked per the third-party convention.
```

*Rules addressed: R08, R16, R17 (Citizen Ledger Output), R37, R38, R75.*

---

## SECTION 12 — Honesty assertions

> Filer note: third-party (`PUBLIC SOURCES ONLY`) record. All five assertions are first-person commitments only the authority can make; per the framework's third-party convention all five boxes are left unchecked and all five YAML flags are `false`.

```
12.1 — Disclosure completeness assertion:   [ ] Asserted
12.2 — Update obligation:                    [ ] Committed
12.3 — Discoverability acknowledgment:       [ ] Acknowledged
12.4 — Burden of proof acknowledgment:       [ ] Acknowledged
12.5 — Anti-weaponization acknowledgment:    [ ] Acknowledged
```

*Rules addressed: R53 (Anti-Weaponization Clause), R69 (Burden of Proof Reversal), R75 (Evidence Integrity Requirement).*

---

## SECTION 13 — Submitter

```
Submitted by (full name): Third-party structural analysis, produced by an AI (Claude) from public
  sources using the Bounded Power Framework AI Registration Bundle.
Role / position within or relationship to the authority: None. Not affiliated with, authorized by, or
  speaking for the September 11th Victim Compensation Fund or the U.S. Department of Justice.
  Independent third-party diagnostic.
Date: 2026-06-10
Contact for follow-up (email or other): Registry custodian of record. The custodian supplied the
  sequential number 0069 from the filing plan; it appears in the mechanism_id, the filename
  (SCBP-REG-0055-VCF.md), and any in-body reference.

────────────────────────────────────────────────────────────────────────────
REVIEWER NOTES / OPEN ITEMS  (custodian-facing; not part of the published record)
   VERIFY / DECIDE BEFORE UPGRADE:
   [ ] §10.1 — Special Master incumbent (current per CRS); confirm incumbent at filing.
   [ ] funding_types — used `federal_government_discretionary`, the only US-federal value, but the 2019
       Act's "such sums as may be necessary" appropriation is effectively MANDATORY. Candidate future enum
       addition: `federal_government_mandatory`. Flagged, not acted on, to avoid a mid-batch bundle edit.
   [ ] §2.2/§2.3 — populations (~400,000 eligible; ~100,000 bound) are ASSUMPTIONS; reconcile against
       current WTC Health Program enrollment and cumulative VCF claim counts.
   [ ] §3.3 — cumulative award figure ($12.6B / ~56,000) is from CRS and grows; refresh at filing.
   [ ] domain — `government` + `other`; there is no `redress`/`compensation` enum value (candidate).

   FRAMEWORK NOTE:
   - This is the registry's first harm-REPAIR authority. Its §4 harms are harms of exercising repair power
     (foreclosed recourse, unequal repair, sensitive-data holding), not coercion. Its signature finding is
     §5.5 = No: judicial review is statutorily precluded, so individual claimants have no independent stop —
     a striking result for a benevolent authority, and the reason the record exists.
────────────────────────────────────────────────────────────────────────────
```

> *Note: Only "Registered by [authority name]" appears in the public record; submitter contact details and the Reviewer Notes block above are retained by the registry for follow-up only. This record is `filed_by: third_party` and is not registered by the authority.*

---

> **PUBLIC SOURCES ONLY** — Third-party Mechanism Record produced by AI (`produced_by: ai`) from public sources. Not confirmed by the September 11th Victim Compensation Fund or the U.S. Department of Justice. Harm thresholds, stop paths, exclusions, and commitments are third-party reconstructions and candidates, not the authority's declarations. The authorizing Acts, the statutory litigation waiver, the statutory preclusion of judicial review, and published award totals are stated as fact with their sources named. If the authority files corrections, this record is updated in place and the banner removed.
