---
mechanism_id: SCBP-REG-0085
mechanism_name: "Unique Identification Authority of India"
authority_acronym: "UIDAI"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - government
  - technology
  - information_governance_infrastructure
authority_classification: both
country: IN
region: "Delhi"
subregion: "New Delhi"
primary_postal_code: 110001
primary_address: "UIDAI Headquarters, Bangla Sahib Road, Behind Kali Mandir, Gole Market, New Delhi 110001"
primary_url: "https://uidai.gov.in"
tax_id: not_applicable
registered_date: 2026-06-03
snapshot_date: 2026-06-03
last_reviewed_date: 2026-06-03
record_version: v1
authorization_date: 2016-07-12
expiration_date: none
renewal_interval_years: 5
funding_types:
  - national_government_mandatory
funding_concentration_max_pct: 100
affected_party_categories:
  - general_public
  - regulated_industry_participants
  - vulnerable_populations
  - non_consenting_third_parties
  - children
affected_population_estimate: 1380000000
non_consenting_population_estimate: 1380000000
entity_size: massive
geographic_specificity: single_nation
geographic_reach: "Republic of India — issues and operates the Aadhaar unique-identity system for residents nationwide; legal seat in New Delhi."
aggregate_threshold_count: 100
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - informational_sovereignty
  - agency_impairment
  - bodily_harm_indirect
  - generational_binding
algorithmic_decision_systems_used: true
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

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by an AI from publicly available information. It has **not** been confirmed by the authority it describes. Declared thresholds, stop paths, and justifications are reconstructions from public sources, not commitments made by the authority. If UIDAI files corrections, this record is updated in place and the banner is removed.

---

# Mechanism Record — Unique Identification Authority of India (UIDAI) ★

> ★ LEGAL-PRECISION / FOREIGN-SOVEREIGN CASE: A statutory authority of the Republic of India. Adjudicated facts (notably the Supreme Court of India's Puttaswamy judgments) are stated as such; contested harms are flagged as contested; no individuals are named. This record analyzes a non-U.S. authority and is bounded by its own jurisdiction. Pre-publication legal read advised.

## SECTION 1 — What is this authority?

```
1.1 — Mechanism name:
     The Unique Identification Authority of India — the statutory body
     that issues and operates Aadhaar, India's 12-digit unique-identity
     number linked to biometric and demographic data.

1.2 — Functional description:
     UIDAI enrolls residents and issues Aadhaar numbers; collects and
     stores biometric (fingerprint, iris, photograph) and demographic
     data in the Central Identities Data Repository (CIDR); and provides
     identity authentication services used by government and (within
     legal limits) private requesting entities to verify identity for
     access to subsidies, benefits, and services. It is the largest
     biometric identity system in the world by enrollment.

1.3 — Authority classification:
     [ ] Direct
     [ ] Indirect
     [X] Both
         DIRECT over enrolled residents: it issues, manages, updates, and
         can suspend/deactivate the identity credential and performs
         authentication.
         INDIRECT (high-impact): because Aadhaar functions as a gateway
         to subsidies, benefits, and many services, UIDAI's authentication
         outcomes shape residents' access to essential goods — decisions
         operationalized by other agencies and entities.

1.4 — Domain:
     [X] Government   [X] Technology   [X] Data / Information

1.5 — Statutory or constitutional basis:
     The Aadhaar (Targeted Delivery of Financial and Other Subsidies,
     Benefits and Services) Act, 2016, under which UIDAI is established as
     a statutory authority (under the Ministry of Electronics and
     Information Technology). Constitutionally bounded by the Supreme
     Court of India's judgments in Justice K.S. Puttaswamy v. Union of
     India — the 2017 judgment recognizing a fundamental right to privacy
     and the 2018 judgment upholding Aadhaar's core validity while
     limiting mandatory linkages and reading down private-sector use.
```

*Rules addressed: R04, R58.*

---

### Evidence Basis — Section 1

```text
Source(s): The Unique Identification Authority of India (a statutory body under the Aadhaar Act 2016, within MeitY) issuing and operating Aadhaar - a 12-digit ID linked to biometric (fingerprint, iris, photo) and demographic data in the Central Identities Data Repository (CIDR); it enrolls residents and provides authentication used by government and (within legal limits) private entities to gate subsidies, benefits, and services; it is the world's largest biometric identity system (~1.3-1.4 billion enrolled).
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and "both" classification verified against the Aadhaar Act and the Supreme Court record; direct over enrollees and their data, indirect (R58) over access to the subsidies/benefits/services that authentication gates. (Sources are the Aadhaar Act 2016, the Supreme Court of India's Puttaswamy/2018 judgments, and documented reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify it indirect-only (an identity utility); the record keeps "both" because enrollment and biometric storage are direct acts on the individual.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories:
     [X] General public — residents of India who enroll or are required
         to authenticate for services.
     [X] Regulated industry participants — requesting entities (banks,
         telecoms, agencies) that authenticate via Aadhaar within legal
         limits.
     [X] Vulnerable populations — the poor and welfare-dependent, for whom
         authentication gates access to subsidized food and benefits.
     [X] Children / minors — enrolled children.
     [X] Non-consenting third parties — residents for whom Aadhaar became
         a de facto precondition for essential services, limiting any
         meaningful ability to opt out.

2.2 — Approximate number of people directly affected:
     ~1.38 billion (ASSUMPTION: order-of-magnitude of Aadhaar enrollment /
     India's population, from public reporting).

2.3 — Non-consenting population:
     ~1.38 billion. Although enrollment is nominally voluntary, Aadhaar
     became a practical precondition for many subsidies and services; the
     "can they meaningfully leave" test fails for those dependent on
     Aadhaar-gated benefits. Anchors §10.7 (the >100,000,000 band).

2.4 — Vulnerable population specifics:
     [X] Children (under age of majority)
     [X] Persons in coercive economic relationships — welfare-dependent
         residents whose access to food/benefits depends on successful
         authentication.
     Protective measures (reconstructed): statutory data-protection
     provisions, grievance mechanisms, and the Supreme-Court-imposed
     limits on mandatory linkage and private use. Adequacy is contested
     in the public record and not adjudicated here.
```

*Rules addressed: R14, R26.*

---

### Evidence Basis — Section 2

```text
Source(s): Nearly all residents of India (~1.3-1.4 billion enrolled), with the dependent population being those whose access to rations, pensions, and services is gated by Aadhaar authentication; the record's estimates.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is nearly all residents of India, with the dependent population being those whose essential benefits are gated by authentication - the top aggregate bracket. The figure anchors the §10.7 threshold range. (Sources are the Aadhaar Act 2016, the Supreme Court of India's Puttaswamy/2018 judgments, and documented reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could scope to active authentication users; the record records the near-universal enrollment base.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
     [X] Single nation: the Republic of India.

3.2 — Coercive ceiling:
     Strongest actions: enroll and assign identity; collect, store, and
     update biometric/demographic data; provide or deny authentication;
     and suspend/deactivate Aadhaar in defined circumstances. UIDAI does
     not itself arrest, detain, or directly deliver/withhold benefits —
     but its authentication result is determinative for agencies that do.

3.3 — Resource ceiling:
     Budget/staff: a national statutory authority funded by the central
     government; exact figures published in Indian budget documents;
     UNKNOWN precisely here. Data systems: the CIDR — a biometric and
     demographic repository on over a billion people.

3.4 — Explicit exclusions:
     [X] Action exclusions: bound by the Aadhaar Act and the Supreme
         Court's limits — mandatory linkage to bank accounts and mobile
         connections was struck down, and Section 57 (broad private-sector
         use) was read down.
     [X] Data exclusions: collection, retention, and sharing constrained
         by the Act and applicable data-protection law; certain
         metadata/transaction-data retention was limited by the Court.
     [X] Procedural exclusions: authentication and deactivation are
         subject to statutory procedure and judicial review.

3.5 — Indirect influence boundaries:
     Authentication outcomes and Aadhaar-linkage requirements shape
     access to subsidies, banking, telecom, and services across the
     economy.

3.6 — Anti-proxy declaration:
     Reconstructed: a framework-bound authority would not permit Aadhaar
     to be used, via requesting entities or linkage requirements, to
     accomplish surveillance or service-gating beyond its statutory and
     constitutional limits. Candidate declaration. ANNOTATION: this maps
     to the function-creep concern the Court addressed.
```

*Rules addressed: R04, R35, R55, R66, R74. SCBP-09 §VII, §VIII.*

---

### Evidence Basis — Section 3

```text
Source(s): The Aadhaar Act framework (enroll residents and store their biometric/demographic data; operate authentication that gates access to subsidies/benefits/services; set authentication rules for requesting entities); the bounds of the Act and, decisively, the Supreme Court's 2018 Puttaswamy judgment, which upheld Aadhaar under a proportionality test but read down Section 57 (barring most private-entity authentication), struck down mandatory bank/SIM linking, and limited data retention; the fact that it does not itself grant the benefits - it gates them.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is an identity-infrastructure power - enrollment, biometric storage, and access-gating authentication - bounded decisively by the 2018 Puttaswamy proportionality judgment (private-use limits, no mandatory linking, retention limits); it gates benefits rather than granting them. (Sources are the Aadhaar Act 2016, the Supreme Court of India's Puttaswamy/2018 judgments, and documented reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the gating function is what converts an ID into a coercive bottleneck; the record records it within the constrained ceiling.
```

---

## SECTION 4 — What harms can it cause?

> ANNOTATION: Stated structurally. Adjudicated points (the Puttaswamy judgments) are stated as such; harm reports whose scale or causation is contested are flagged as contested.

```
4.1 — Bodily harm threshold:
     Recorded as bodily_harm_indirect. There are documented reports that
     authentication failures have, in some cases, contributed to denial
     of subsidized food rations and benefits; the scale and causation of
     resulting harm are contested in the public record.
     Candidate threshold (reconstructed): any authentication-failure
     pattern that results in denial of essential subsidies (food, health,
     income support) without an immediate manual fallback triggers a stop
     review.

4.2 — Agency impairment threshold:
     Candidate: authentication failure, enrollment error, or deactivation
     that blocks a person's access to essential services, without an
     accessible, time-bound correction and fallback pathway, triggers a
     stop review.

4.3 — Ecological damage threshold:
     [X] Not applicable. Irreversible floor (R82): [X] None.

4.4 — Generational binding threshold:
     Candidate: a permanent biometric identity assigned in childhood and
     used lifelong creates long-duration binding; architecture or
     retention decisions that lock residents into non-revisable
     biometric dependence trigger a stop review.

4.5 — Communicative suppression threshold:
     [X] Not applicable — justification: UIDAI is an identity authority,
         not an information gatekeeper in the relevant sense. (If
         contested, file under SCBP-08.)

4.6 — Informational sovereignty threshold (PRIMARY):
     Candidate: centralization, retention, aggregation, or cross-linking
     of biometric/demographic data beyond statutory purpose and defined
     limits, or a security failure exposing CIDR data, triggers a stop
     review. ANNOTATION: a centralized biometric repository on a billion+
     people is the core informational-sovereignty exposure; data-leak and
     function-creep concerns are documented and contested.

4.7 — Additional harm thresholds:
     Category: exclusion harm. Candidate: use of Aadhaar as a single point
     of access such that its failure excludes a person from multiple
     essential services simultaneously.

4.8 — Threshold change-log commitment:
     [X] Cannot commit — third-party record; thresholds are AI
         reconstructions.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — The Supreme Court of India / constitutional judiciary; Parliament of India; Executive oversight + grievance/forensic mechanisms; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — The Supreme Court of India / constitutional judiciary; Parliament of India; Executive oversight + grievance/forensic mechanisms; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — The Supreme Court of India / constitutional judiciary; Parliament of India; Executive oversight + grievance/forensic mechanisms; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — The Supreme Court of India / constitutional judiciary; Parliament of India; Executive oversight + grievance/forensic mechanisms; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4; safeguard: independent stop paths declared in §5 — The Supreme Court of India / constitutional judiciary; Parliament of India; Executive oversight + grievance/forensic mechanisms; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: generational-binding pathway (§4.4); safeguard: independent stop paths declared in §5 — The Supreme Court of India / constitutional judiciary; Parliament of India; Executive oversight + grievance/forensic mechanisms; none may rely on an emergency/necessity exception (R83).

```

*Rules addressed: R07, R08, R21, R22, R78, R82, R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): AI-reconstructed candidates anchored to a documented record: exclusion by authentication failure - documented denials of rations, pensions, and medical services, and reported starvation deaths linked to ration-card/Aadhaar delinking (e.g., the 2017 Jharkhand/Simdega case); privacy and surveillance concerns; and data-security breaches (a reported 2018 exposure of over a billion records). The gravest is exclusion-by-failure denying essential, life-sustaining benefits.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates anchored to a documented record - exclusion by authentication failure (the gravest, denying life-sustaining benefits), privacy/surveillance concerns, and data breaches - consistent with the documented exclusion cases. Handled at a sober level. (Sources are the Aadhaar Act 2016, the Supreme Court of India's Puttaswamy/2018 judgments, and documented reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight privacy as the central concern; the record records exclusion-by-authentication-failure as the gravest documented harm, consistent with Justice Chandrachud's dissent that Aadhaar "led to exclusion."
```

---

## SECTION 5 — What stops it?

```
STOP PATH 1 — The Supreme Court of India / constitutional judiciary
  Who: any affected party or public-interest petitioner.
  Trigger: constitutional challenge (writ petition).
  What "stopped" means: provisions or practices struck down, read down,
    or constrained — demonstrated by the Puttaswamy judgments, which
    recognized privacy as a fundamental right and limited Aadhaar's
    mandatory linkages and private use.
  Independence: the judiciary is independent of UIDAI and the executive.
  Timeline: case-dependent.

STOP PATH 2 — Parliament of India
  Who: the legislature.
  Trigger: amendment of the Aadhaar Act or related law; oversight.
  What "stopped" means: statutory authority, scope, or safeguards altered.
  Independence: separate branch.
  Timeline: legislative cycle.

STOP PATH 3 — Executive oversight + grievance/forensic mechanisms
  Who: the parent ministry (MeitY); statutory grievance and data-
    protection mechanisms; and (prospectively) a data-protection
    authority.
  Trigger: oversight finding; complaint.
  What "stopped" means: specific practices corrected; redress for
    individuals.
  Independence: ministry oversight is internal to the executive; the
    judicial path (Stop Path 1) is the genuinely independent stop.
    ANNOTATION: UIDAI's own grievance mechanisms are not independent of
    UIDAI — an R32 limitation.

5.4 — Penalty for activating stop:
     [X] Confirmed — no lawful penalty for petitioning the courts,
         pursuing grievances, or seeking legislative change.

5.5 — Stop-path independence verification:
     [X] Yes — the constitutional judiciary and Parliament operate
         without UIDAI's cooperation; the courts have already constrained
         the authority in practice. Internal grievance mechanisms are
         noted as non-independent.

5.6 — Civic trigger acknowledgment:
     [ ] Acknowledged — third-party record.
```

*Rules addressed: R13, R15, R23, R24, R32, R33.*

---

### Evidence Basis — Section 5

```text
Source(s): The Supreme Court of India (the 2018 Puttaswamy proportionality framework - the operative external check, which constrained private use, mandatory linking, and data retention); the Aadhaar Act's (limited) safeguards; Parliament; and the courts/grievance mechanisms. A documented weakness (per the Chandrachud dissent) is the lack of an independent monitoring/redress authority and robust data-protection principles - the accountability gap most relevant to the exclusion harm.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the Supreme Court (the decisive 2018 proportionality framework), the Act's limited safeguards, Parliament, and grievance mechanisms - with the documented weakness, per the Chandrachud dissent, of an absent independent monitoring/redress authority. (Sources are the Aadhaar Act 2016, the Supreme Court of India's Puttaswamy/2018 judgments, and documented reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the proportionality limits are court-imposed rather than built-in; the record records the SC framework as the decisive bound and the redress gap as the weakness.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions):
     1. Enrolment agencies / registrars that capture biometric and
        demographic data. [X] Other — contracted/registrar arrangements.
     2. Authentication infrastructure and CIDR operations (including
        technology vendors). [X] Other — mixed internal/contracted.
     3. Requesting entities executing authentication at point of service.

6.2 — Type 2 dependencies (independent authorities):
     1. MeitY (parent ministry) and the central government. Upstream.
     2. Parliament (statute). Upstream.
     3. The Supreme Court / judiciary. Upstream/external.
     4. Requesting entities — banks, telecoms, welfare departments.
        Downstream/mutual.

6.3 — Type 3 dependencies (infrastructure whose failure compromises
      stop/audit):
     1. The CIDR and authentication systems — failure both excludes
        residents from services and risks exposing the data needed to
        audit the authority; a single-point-of-failure concentration.
     2. Judicial access — failure compromises the primary stop path.

6.4 — Capture risk identification:
     [X] Yes: centralization of a nation's biometric data in one
         repository, reliance on technology vendors, and function-creep
         pressure (use beyond the original subsidy purpose) are recognized
         capture/over-reach risks (R03/R50). The Court's reading-down of
         private use addressed part of this.

6.5 — Reversibility-affecting dependencies:
     The CIDR and judicial access; impairing either defeats correction or
     constraint of the authority.

6.6 — Coordination disclosures:
     Coordinates with the central government, requesting entities, and
     enrolment ecosystem; ordinary statutory coordination.

6.7 — Disclosure completeness assertion:
     [ ] Asserted — third-party; not exhaustive.

6.8 — External authority operationalization (R72):
     Operationalizes enrollment via registrars and service-gating via
     requesting entities; the resident experiences UIDAI's authentication
     while execution is partly external.
```

*Rules addressed: R03, R12, R39, R50, R55, R59, R61, R64, R72.*

---

### Evidence Basis — Section 6

```text
Source(s): The enrollment base and the CIDR; the authentication infrastructure and its reliability (the failure mode that drives exclusion); the Aadhaar Act and Supreme Court constraints; the government schemes that rely on it; and public trust in the system.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: the enrollment base and CIDR, the authentication infrastructure (whose failure mode drives exclusion), the legal constraints, the reliant government schemes, and public trust. (Sources are the Aadhaar Act 2016, the Supreme Court of India's Puttaswamy/2018 judgments, and documented reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note authentication reliability is both a dependency and the direct cause of the exclusion harm; the record records it.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
     Enrollment counts, authentication transactions, success/failure
     rates, and update/grievance volumes shape and report outcomes.
     Source: UIDAI reporting. Aggregate: Y | Individual: N |
     Methodology: partial.

7.2 — Indirect signals:
     Government policy on Aadhaar linkage, vendor performance, and
     biometric-matching error rates shape access outcomes.

7.3 — Algorithmic decision systems:
     [X] Yes — biometric deduplication and authentication matching are
         core algorithmic functions; false-reject/false-accept rates
         directly affect service access. Vendor/source: UIDAI biometric
         systems. Auditability: aggregate reporting; algorithmic internals
         proprietary/contested.

7.4 — Outcome-versus-declaration check:
     [X] Cannot commit — third-party record.
```

*Rules addressed: R58, R67, R79, R80.*

---

### Evidence Basis — Section 7

```text
Source(s): Enrollment and authentication-success/failure data; breach reports; grievance data; and audit/court findings.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are enrollment and authentication-success/failure data, breach reports, grievance data, and audit/court findings - authentication-failure rates are the signal most tied to the exclusion harm. (Sources are the Aadhaar Act 2016, the Supreme Court of India's Puttaswamy/2018 judgments, and documented reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note failure-rate transparency is itself contested; the record records the signals.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
     Judicial review (the principal external check, demonstrated by
     Puttaswamy), parliamentary oversight, audits, and the press.
     Operated by bodies independent of UIDAI.

8.2 — Capture risk monitoring:
     Judicial limits and audit; no fully independent standing monitor of
     the biometric-centralization/function-creep risk internal to UIDAI —
     a recognized gap.

8.3 — Audit interfaces:
     Published: enrollment/authentication statistics, regulations,
     annual reporting. On request: per Indian transparency law.
     Restricted: biometric data and security-sensitive systems — grounds:
     security and privacy.

8.4 — Adversarial exposure (R81):
     Partial: statistics, regulations, and judicial findings are
     evaluable; CIDR internals and full data practices are restricted —
     a documented auditability gap.

8.5 — Known structural failure modes:
     Authentication-failure exclusion from benefits (contested scale);
     data-leak and security concerns; function creep beyond statutory
     purpose; single-point-of-failure centralization. Stated as documented
     or actively contested categories.

8.6 — Trade-secret / confidentiality declarations:
     Restricted category: biometric data and matching-system internals.
     Source: security and privacy law. Mitigation: aggregate reporting,
     judicial review, statutory grievance. R67 floor: authority, statutory
     basis, and stop paths remain evaluable.
```

*Rules addressed: R38, R40, R41, R42, R44, R50, R67, R81.*

---

### Evidence Basis — Section 8

```text
Source(s): The Supreme Court and courts; Parliament; the Comptroller and Auditor General; privacy and civil-society organizations and journalists; and (as the Supreme Court noted, inadequately) internal redress.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from the Supreme Court and courts, Parliament, the CAG, privacy/civil-society organizations and journalists, and (noted as inadequate) internal redress - judicial review has been the most consequential watcher. (Sources are the Aadhaar Act 2016, the Supreme Court of India's Puttaswamy/2018 judgments, and documented reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note judicial review, not internal mechanisms, has driven the binding limits; the record records that.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
     No sunset. UIDAI continues unless Parliament amends/repeals the
     Aadhaar Act. STRUCTURAL FINDING under R28.

9.2 — Dismantling process:
     Undefined; would require statutory change plus a plan for the CIDR
     data and for services that now depend on Aadhaar authentication.

9.3 — Entrenchment factors:
     HIGH (R61): a billion+ enrollments, deep service integration, and
     accumulated biometric data make exit and replacement very costly.

9.4 — Data disposition:
     Biometric/demographic data governed by the Aadhaar Act and data-
     protection law; disposition on wind-down would be a major undertaking.

9.5 — Downstream effect reversibility:
     Service-gating effects are reversible prospectively; biometric data
     already collected and any leaks are not fully reversible — basis for
     the §4.6 emphasis.

9.6 — Replacement feasibility:
     A successor identity system is conceivable but would require
     coordinated transition to avoid mass service exclusion (R51/R61).

9.7 — Reversibility verification:
     The Court has already revised Aadhaar's permissible scope, verifying
     that the authority's reach can be constrained; full dissolution is
     unrehearsed, and biometric-data reversibility is verified NOT to
     exist (R43 / R78).
```

*Rules addressed: R27, R28, R43, R51, R60, R61, R63, R65.*

---

### Evidence Basis — Section 9

```text
Source(s): UIDAI persists as a statutory body under the Aadhaar Act; structural change comes via Parliament or further Supreme Court rulings; an individual cannot readily exit a near-universal system on which benefits depend; no sunset.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: UIDAI does not "end" in the ordinary sense; structural change comes via Parliament or further Supreme Court rulings, and individuals cannot readily exit a near-universal benefits-gating system. (Sources are the Aadhaar Act 2016, the Supreme Court of India's Puttaswamy/2018 judgments, and documented reporting, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the practical impossibility of individual exit is itself a bounded-power feature; the record records it.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
     The Parliament of India, via the Aadhaar Act, 2016; administered
     under MeitY. Constitutionally bounded by the Supreme Court of India.

10.2 — Date of current authorization:
     2016-07-12 (commencement of the Aadhaar Act establishing UIDAI as a
     statutory authority). Anchor date. (The programme began earlier in
     2009 by executive notification.)

10.3 — Authorization expiration date:
     none — STRUCTURAL FINDING (R28): continuing statutory authority.

10.4 — Renewal interval:
     5 years (CANDIDATE; to satisfy SCBP-09 §V, 1–10). No statutory
     sunset/renewal exists.

10.5 — Renewal evidence declaration:
     [ ] all five — third-party; cannot assert on UIDAI's behalf.

10.6 — Necessity-decay acknowledgment:
     [ ] Acknowledged — third-party record.

10.7 — Aggregate trigger threshold:
     100 in 90 days. Non-consenting ~1.38 billion → SCBP-09 §II
     >100,000,000 band (min 100, max 1,000 in 90 days). Declared at the
     floor.

10.8 — Aggregate threshold justification:
     Floor placement, warranted by the scale of the fully non-consenting
     population and the essential-services and biometric stakes;
     contestability low.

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
     Observed: UIDAI publishes enrollment/authentication statistics,
     regulations, and periodic reports.

11.2 — Threshold change log: not applicable (third-party).

11.3 — Interpretation change log: not asserted.

11.4 — Renewal process visibility:
     [ ] Committed — not applicable.

11.5 — Stop event log:
     [ ] Acknowledged — registry-side; not asserted on UIDAI's behalf.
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
     the direction of the registry custodian. No relationship to UIDAI.
Date: 2026-06-03
Contact for follow-up: UNKNOWN
```

*Registered by: third-party submission (Unique Identification Authority of India — public-sources analysis).*

---

> **PUBLIC SOURCES ONLY** — Produced by an AI from publicly available information; not confirmed by the authority. Adjudicated matters (the Puttaswamy judgments) stated as such; contested harms flagged as contested. Reconstructed thresholds and stop paths are candidates, not commitments. Should UIDAI file corrections, this record is updated in place, the YAML flips to `filed_by: authority` / `status: ACTIVE`, and this banner is removed.
