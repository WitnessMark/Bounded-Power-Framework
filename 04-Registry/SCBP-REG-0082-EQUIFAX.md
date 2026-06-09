---
mechanism_id: SCBP-REG-0082
mechanism_name: "Equifax Inc."
authority_acronym: "EFX"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - economic
  - information_governance_infrastructure
authority_classification: both
country: US
region: GA
subregion: "Fulton County"
primary_postal_code: 30309
primary_address: "1550 Peachtree Street NW, Atlanta, GA 30309"
primary_url: "https://www.equifax.com"
tax_id: UNKNOWN
registered_date: 2026-06-03
snapshot_date: 2026-06-03
last_reviewed_date: 2026-06-03
record_version: v1
authorization_date: 1970-10-26
expiration_date: none
renewal_interval_years: 3
funding_types:
  - private_for_profit
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - general_public
  - customers_voluntary_users
  - regulated_industry_participants
  - non_consenting_third_parties
affected_population_estimate: 220000000
non_consenting_population_estimate: 220000000
entity_size: massive
geographic_specificity: multi_national
geographic_reach: "Primary operations in the United States, with consumer-reporting and data operations in multiple countries; legal seat in Georgia, USA. This record is scoped to its U.S. consumer-reporting authority."
aggregate_threshold_count: 100
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - communicative_suppression
  - informational_sovereignty
  - bodily_harm_indirect
algorithmic_decision_systems_used: true
dependency_count_type1: 2
dependency_count_type2: 3
dependency_count_type3: 2
capture_risk_identified: true
disclosure_completeness_assertion: false
update_obligation_committed: false
discoverability_acknowledged: false
burden_of_proof_acknowledged: false
anti_weaponization_acknowledged: false
---

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by an AI from publicly available information. It has **not** been confirmed by the authority it describes. Declared thresholds, stop paths, and justifications are reconstructions from public sources, not commitments made by the authority. If Equifax files corrections, this record is updated in place and the banner is removed.

---

# Mechanism Record — Equifax Inc. ★

> ★ LEGAL-PRECISION CASE: Private for-profit subject (strongest defamation standing). Adjudicated/settled facts are stated as such with the proceeding named; nothing unadjudicated is stated as fact. Pre-publication legal read advised.

## SECTION 1 — What is this authority?

```
1.1 — Mechanism name:
     Equifax Inc. — a nationwide consumer reporting agency (credit
     bureau).

1.2 — Functional description:
     Equifax collects, aggregates, retains, scores, and sells
     consumer credit and identity information. It maintains credit
     files on individuals, produces credit reports and scores, and
     sells reports, scores, alerts, identity products, and analytics to
     lenders, employers, insurers, landlords, and other institutions.
     Functionally, the file it holds on a person and the scores it
     derives materially shape whether that person obtains credit,
     housing, employment, or insurance — decisions made by third
     parties using Equifax's outputs.

1.3 — Authority classification:
     [ ] Direct
     [ ] Indirect
     [X] Both
         INDIRECT (dominant mode, R58): Equifax does not itself grant or
         deny credit, housing, or jobs; its reports and scores shape
         those decisions by others.
         DIRECT over contracted parties: it has binding contractual
         relationships with the data furnishers and customers it
         contracts with, and direct statutory duties to consumers under
         the FCRA (e.g., dispute handling, accuracy obligations).

1.4 — Domain:
     [X] Economic   [X] Data / Information

1.5 — Statutory or constitutional basis:
     A private corporation organized under Georgia/Delaware law,
     operating as a "consumer reporting agency" regulated under the
     federal Fair Credit Reporting Act (FCRA) and supervised by the
     Consumer Financial Protection Bureau and the Federal Trade
     Commission, plus state consumer-reporting and data-protection law.
     No governmental charter; authority arises from the data it holds,
     its contracts, and its FCRA-regulated role.
```

*Rules addressed: R04, R58.*

---

### Evidence Basis — Section 1

```text
Source(s): Equifax FY2024 Form 10-K (SEC: operating revenue $5.68B; ~14,700 employees in 22 countries); Fair Credit Reporting Act (15 U.S.C. §1681); CFPB and FTC supervision; company founded 1899, NYSE: EFX.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and the direct/indirect/both classification verified against Equifax's SEC filings and its FCRA-regulated role. "Both" reflects direct statutory and contractual duties (FCRA dispute/accuracy) and indirect influence over lending, housing, and employment decisions made by others (R58). (Sources verified against the cited public filings; section classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight Equifax as predominantly indirect (R58), since it neither lends nor hires; this record keeps "both" for its direct FCRA duties and contracts.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories:
     [X] General public (consumers with credit files)
     [X] Customers / voluntary service users (lenders, employers,
         landlords, insurers who buy reports/scores; consumers buying
         monitoring products)
     [X] Regulated industry participants (data furnishers under contract)
     [X] Non-consenting third parties (consumers whose data is collected
         through furnisher relationships, not by their opt-in)

2.2 — Approximate number of people directly affected:
     ~220 million (ASSUMPTION: order-of-magnitude of U.S. adults with
     Equifax credit files, from public reporting). Plus the institutional
     customer/furnisher population.

2.3 — Non-consenting population:
     ~220 million. Consumers do not opt into having a credit file; data
     is collected through their creditors and other furnishers. The
     "can they meaningfully leave" test fails — there is no practical
     way to exit the consumer-reporting system. Anchors §10.7 (the
     >100,000,000 band).

2.4 — Vulnerable population specifics:
     [X] Persons in coercive economic relationships — consumers whose
         access to credit, housing, or employment depends on a file they
         did not create and cannot exit. Protective measures
         (reconstructed): FCRA dispute and accuracy rights, security
         freezes, and adverse-action notice requirements.
```

*Rules addressed: R14, R26.*

---

### Evidence Basis — Section 2

```text
Source(s): CFPB/FTC complaint figure (≈147M consumers in the 2017 breach, as a scale anchor); Equifax FY2024 10-K (The Work Number ≈188M active / 734M total employment records); U.S. adult-population context.
Claim Type:
[ ] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ~220M affected/non-consenting figure is an order-of-magnitude estimate; Equifax does not publish a precise count of unique U.S. consumers with a credit file. Non-consenting reflects that consumers cannot opt out of the reporting system. Either way the figure sits in the SCBP-09 §II >100,000,000 band. (Sources verified against the cited public filings; section classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A narrower count (consumers with an active scored file in a given year) would still fall in the same §II band.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
     [X] Multi-national: primary U.S. consumer-reporting operations,
         with data operations in additional countries. This record is
         scoped to the U.S. consumer-reporting authority; non-U.S.
         operations are noted but not detailed (ANNOTATION).

3.2 — Coercive ceiling:
     Equifax's strongest effects: maintain, score, and disseminate a
     consumer's credit file to decision-makers; furnish data that
     triggers adverse decisions (denied credit/housing/employment); and
     sell identity/analytics products. It cannot itself fine, detain, or
     directly deny anyone credit, housing, or a job — those are
     third-party decisions its outputs inform.

3.3 — Resource ceiling:
     Budget/staff: a large publicly traded corporation; exact current
     figures published in SEC filings; UNKNOWN as precise numbers here.
     Data systems: very large consumer-data holdings on hundreds of
     millions of people.

3.4 — Explicit exclusions:
     [X] Action exclusions: no governmental coercive power; bound by FCRA
         permissible-purpose limits on who may obtain a report and why.
     [X] Data exclusions: FCRA and state law restrict collection,
         retention windows (e.g., time limits on reporting certain
         items), and disclosure; consent decrees may impose further
         limits.
     [X] Procedural exclusions: must provide dispute, correction, and
         adverse-action processes under the FCRA.

3.5 — Indirect influence boundaries:
     Credit reports, scores, risk models, identity verification, and
     analytics shape lending, pricing, hiring, tenancy, and insurance
     decisions made by its customers.

3.6 — Anti-proxy declaration:
     Reconstructed: a framework-bound bureau would not use scoring,
     segmentation, or alternative-data proxies to reconstruct prohibited
     bases (e.g., protected-class proxies) or to evade FCRA accuracy and
     permissible-purpose limits. Candidate declaration.
```

*Rules addressed: R04, R35, R55, R66, R74. SCBP-09 §VII, §VIII.*

---

### Evidence Basis — Section 3

```text
Source(s): Equifax FY2024 10-K (operating revenue $5.68B; net income $604M; ~14,700 employees); FCRA permissible-purpose and accuracy provisions; CFPB/FTC oversight.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Resource figures taken from the FY2024 10-K. The coercive ceiling is an indirect-effect ceiling: Equifax furnishes data and scores that trigger third-party adverse decisions but cannot itself deny credit, housing, or employment. Exclusions track FCRA permissible-purpose and retention limits. (Sources verified against the cited public filings; section classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): Defenders frame Equifax as a regulated data vendor; critics note file ubiquity makes the "third party decides" line thin. The R58/R72 framing holds both.
```

---

## SECTION 4 — What harms can it cause?

```
4.1 — Bodily harm threshold:
     Recorded as bodily_harm_indirect. Candidate (reconstructed): file
     errors or breaches that demonstrably cause loss of housing,
     employment, or credit access at rates beyond a defined benchmark,
     with documented downstream health/financial-distress pathways,
     trigger a stop review. Direct bodily harm is N/A.

4.2 — Agency impairment threshold:
     Candidate: inaccurate file content or unresolved disputes that
     block a consumer's access to credit, housing, or employment, where
     the FCRA dispute/correction pathway is not completed within statutory
     timeframes, trigger a stop review.

4.3 — Ecological damage threshold:
     [X] Not applicable. Irreversible floor (R82): [X] None.

4.4 — Generational binding threshold:
     [X] Not applicable — justification: reporting items are subject to
         statutory time limits rather than permanent binding. (Long-lived
         identity exposure is captured under §4.6.)

4.5 — Communicative suppression threshold:
     Candidate: dissemination of materially inaccurate derogatory
     information about a consumer that distorts their financial
     reputation, without timely correction, triggers a stop review.

4.6 — Informational sovereignty threshold:
     Candidate: retention, aggregation, or cross-linking of consumer
     financial/identity data beyond FCRA-permitted purposes and defined
     retention limits, or a security failure exposing that data,
     triggers a stop review. ANNOTATION: the 2017 data-security incident
     (below) is the public history this threshold tracks.

4.7 — Additional harm thresholds:
     Category: data-security harm. Candidate: a breach exposing
     identifiable consumer data above a defined scale. FACTUAL CONTEXT
     (adjudicated/settled): in 2017 Equifax disclosed a data breach
     affecting on the order of 147 million people; in 2019 Equifax
     entered a settlement with the FTC, the CFPB, and states (a signed
     consent order with a fund reported up to roughly $700 million).
     Stated as a settled matter with the proceeding identified, not as
     an open allegation.

4.8 — Threshold change-log commitment:
     [X] Cannot commit — third-party record; thresholds are AI
         reconstructions.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — FCRA regulatory enforcement; Federal and state courts; Legislative/structural + furnisher and customer withdrawal; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — FCRA regulatory enforcement; Federal and state courts; Legislative/structural + furnisher and customer withdrawal; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — FCRA regulatory enforcement; Federal and state courts; Legislative/structural + furnisher and customer withdrawal; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — FCRA regulatory enforcement; Federal and state courts; Legislative/structural + furnisher and customer withdrawal; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] Could affect — pathway: communicative-suppression pathway declared in §4.5; safeguard: independent stop paths declared in §5 — FCRA regulatory enforcement; Federal and state courts; Legislative/structural + furnisher and customer withdrawal; none may rely on an emergency/necessity exception (R83).
      f) Freedom from Structural Entrapment (R89):
         [x] No effect — basis: §4.4 not applicable; no binding of successors.
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 R82 none and no generational binding.

```

*Rules addressed: R07, R08, R21, R22, R78, R82, R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): CFPB enforcement action "Equifax, Inc." (consumerfinance.gov: 2019 global settlement up to $700M; $425M consumer relief; $100M civil money penalty; breach impacted ≈147M); Equifax Form 8-K, July 2019 (SEC: $380.5M non-reversionary Consumer Restitution Fund; no admission of liability); FTC consumer-alert pages.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The §4.7 data-security matter is recorded as adjudicated/settled with the proceeding identified, not as an open allegation: the 2017 breach affected ~147M and the 2019 CFPB/FTC/states settlement reached up to $700M. Other harm thresholds are reconstructed candidates. (Sources verified against the cited public filings; section classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the settlement's "no admission of liability" limits how the breach is characterized; this record states it as a settled matter, not a liability finding.
```

---

## SECTION 5 — What stops it?

```
STOP PATH 1 — FCRA regulatory enforcement
  Who: the CFPB and the FTC (and state regulators).
  Trigger: supervisory findings or enforcement action under the FCRA and
    related authorities.
  What "stopped" means: mandated practice changes, civil penalties,
    consumer redress, or consent orders constraining conduct.
  Independence: regulators are external to Equifax.
  Timeline: per enforcement process. (The 2019 settlement is a concrete
    instance of this path operating.)

STOP PATH 2 — Federal and state courts
  Who: consumers (FCRA private right of action), classes, and regulators.
  Trigger: litigation for FCRA violations, inaccuracy, or breach harm.
  What "stopped" means: injunctions, damages, and court-ordered practice
    changes.
  Independence: judiciary independent of Equifax.
  Timeline: case-dependent.

STOP PATH 3 — Legislative/structural + furnisher and customer withdrawal
  Who: Congress and state legislatures (amend the FCRA/data law); data
    furnishers and customers (withdraw data or business).
  Trigger: statutory change; market withdrawal.
  What "stopped" means: altered legal authority, or loss of the data
    supply and customer base the business depends on.
  Independence: legislatures and counterparties are external to Equifax.
  Timeline: legislative cycle / market-driven.
  ANNOTATION: ordinary consumer "exit" is NOT a meaningful stop path here
    — consumers cannot opt out of the reporting system (R61 entrenchment).
    The effective stops are regulatory, judicial, legislative, and
    counterparty, not individual exit.

5.4 — Penalty for activating stop:
     [X] Confirmed — no lawful penalty for filing FCRA disputes,
         litigation, or regulatory complaints.

5.5 — Stop-path independence verification:
     [X] Yes — regulators, courts, and legislatures operate without
         Equifax's cooperation. The non-consenting consumer's individual
         exit is structurally unavailable — a finding, recorded here.

5.6 — Civic trigger acknowledgment:
     [ ] Acknowledged — third-party record.
```

*Rules addressed: R13, R15, R23, R24, R32, R33.*

---

### Evidence Basis — Section 5

```text
Source(s): FCRA enforcement framework (CFPB supervisory authority over larger consumer-reporting agencies; FTC FCRA enforcement; FCRA private right of action, 15 U.S.C. §1681n/§1681o); Congress's authority to amend the FCRA.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the public FCRA enforcement framework. Independence is rated "yes" for regulators, courts, and legislatures, which act without Equifax's cooperation; the record explicitly logs that individual consumer exit is structurally unavailable (R61). (Sources verified against the cited public filings; section classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight private FCRA litigation as a weaker stop given arbitration and procedural barriers; the record treats regulatory and legislative paths as the effective stops.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions):
     1. Data furnishers (creditors, lenders, courts, collectors) that
        supply the file content Equifax operationalizes. [X] Other —
        contractual data-furnishing relationships.
     2. Scoring/model and identity-verification systems operated by or
        for Equifax. [X] Uncompensated / internal (where in-house).

6.2 — Type 2 dependencies (independent authorities):
     1. CFPB / FTC and state regulators (binding oversight). Upstream.
     2. The courts (FCRA enforcement). Upstream.
     3. Customers — lenders, employers, insurers, landlords (revenue
        base; also the decision-makers acting on Equifax outputs).
        Downstream/mutual.

6.3 — Type 3 dependencies (infrastructure whose failure compromises
      stop/audit):
     1. Equifax's data and security infrastructure — a failure both harms
        consumers (see §4.7) and impairs the integrity of the records
        needed to audit accuracy and disputes.
     2. The dispute-handling and disclosure systems — if they fail, the
        FCRA correction pathway (Stop Path 1/2 basis) is compromised.

6.4 — Capture risk identification:
     [X] Yes: the consumer-reporting market is concentrated among a few
         bureaus; consumers (the affected non-consenting population) are
         not the customers, and the customer/furnisher relationships
         shape incentives. Structural misalignment between who is scored
         and who is served is a recognized capture/incentive risk
         (R03/R50).

6.5 — Reversibility-affecting dependencies:
     The furnisher network and accumulated data holdings; their scale
     makes the authority hard to wind down or unwind.

6.6 — Coordination disclosures:
     Operates within the broader credit-reporting and data-broker
     ecosystem alongside other bureaus; no single merged authority
     indicated from public sources.

6.7 — Disclosure completeness assertion:
     [ ] Asserted — third-party; not exhaustive.

6.8 — External authority operationalization (R72):
     Operationalizes furnisher-supplied data and third-party model inputs
     within its scores and reports; the affected consumer experiences
     Equifax's output while underlying inputs originate with furnishers.
```

*Rules addressed: R03, R12, R39, R50, R55, R59, R61, R64, R72.*

---

### Evidence Basis — Section 6

```text
Source(s): Equifax FY2024 10-K (business-unit and data-asset description, incl. The Work Number); public reporting on credit-bureau market concentration; FCRA furnisher framework.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependency types and the capture-risk "yes" are reconstructed structurally: the scored consumers are not the paying customers (furnishers/lenders), a recognized incentive misalignment (R03/R50). Data and security infrastructure is a Type 3 dependency whose failure both harms consumers and degrades audit integrity. (Sources verified against the cited public filings; section classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify the furnisher network as Type 2 (independent) rather than Type 1; the record treats furnished data as operationalized within Equifax's outputs (R72).
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
     Credit files, tradelines, inquiries, public-record and collection
     items, dispute records, fraud/identity signals, and scoring models
     shape outputs. Source: Equifax data systems and disclosures.
     Aggregate: partial | Individual: N (consumer files are private) |
     Methodology: partial (score factors disclosed at a high level).

7.2 — Indirect signals:
     Commercial incentives (customer demand for predictive products),
     regulatory constraints, and model-development choices shape what is
     collected and how it is scored.

7.3 — Algorithmic decision systems:
     [X] Yes — credit scoring and risk/identity models are core outputs.
         Vendor/source: Equifax and co-developed scores. Auditability:
         high-level factor disclosure plus FCRA dispute rights; model
         internals are proprietary.

7.4 — Outcome-versus-declaration check:
     [X] Cannot commit — third-party record.
```

*Rules addressed: R58, R67, R79, R80.*

---

### Evidence Basis — Section 7

```text
Source(s): Equifax FY2024 10-K (analytics/scoring product description); FCRA high-level score-factor and adverse-action disclosure requirements; public reporting on credit-scoring methodology.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Publication status reconstructed from what is public: aggregate and high-level factor disclosure exist under the FCRA, while model internals remain proprietary. Algorithmic scoring is a core output; auditability is partial (factor disclosure plus dispute rights, not internals). (Sources verified against the cited public filings; section classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could read proprietary model internals as legitimately confidential rather than an auditability gap; the record marks the gap without asserting concealment.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
     CFPB supervision and examinations, FTC oversight, FCRA private
     litigation, and SEC disclosure. Operated by bodies independent of
     Equifax.

8.2 — Capture risk monitoring:
     Regulatory supervision and consumer-advocacy scrutiny; no public
     program specifically monitors the scored-vs-served misalignment in
     §6.4 — a gap.

8.3 — Audit interfaces:
     Published: SEC filings, consumer disclosures, dispute processes,
     legally required notices. On request: a consumer's own file (FCRA).
     Restricted: model internals and most data holdings — grounds: trade
     secret and privacy.

8.4 — Adversarial exposure (R81):
     Partial: finances and high-level practices are publicly evaluable;
     model internals and the full data holdings are not — a documented
     auditability gap.

8.5 — Known structural failure modes:
     File inaccuracy and dispute-handling failures; data-security breach
     (see §4.7); scored-population/customer-incentive misalignment;
     proxy/disparate-impact risk in models. Stated as known categories.

8.6 — Trade-secret / confidentiality declarations:
     Restricted category: scoring-model internals and consumer data.
     Source: trade secret, privacy/FCRA. Mitigation: factor disclosure,
     dispute rights, regulatory examination. R67 floor: finances, FCRA
     duties, and stop mechanisms remain evaluable.
```

*Rules addressed: R38, R40, R41, R42, R44, R50, R67, R81.*

---

### Evidence Basis — Section 8

```text
Source(s): CFPB supervision and examination authority; FTC oversight; SEC periodic disclosure (10-K/8-K); FCRA private litigation; consumer access to one's own file (FCRA §1681g).
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from the public supervisory and disclosure regime. The R67 floor (finances, FCRA duties, stop mechanisms) is publicly evaluable; model internals and full data holdings are restricted on trade-secret/privacy grounds — a documented R81 auditability gap. No public program specifically monitors the §6.4 scored-vs-served misalignment. (Sources verified against the cited public filings; section classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat CFPB supervision as sufficient drift monitoring; the record distinguishes general supervision from a function-drift monitor and marks the latter a gap.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
     No sunset. As a private firm it ends only through corporate action,
     bankruptcy, or structural remedy; no defined wind-down of its
     consumer-reporting role exists. STRUCTURAL FINDING under R28.

9.2 — Dismantling process:
     Undefined; winding down would require transfer, correction,
     retention, or deletion of extensive consumer-data assets and
     replacement of reporting infrastructure — measured in years.

9.3 — Entrenchment factors:
     HIGH (R61): the credit economy depends on bureau data; consumers
     cannot exit; accumulated data and furnisher relationships raise
     switching costs sharply.

9.4 — Data disposition:
     Consumer data governed by FCRA retention limits and privacy law;
     corporate records per SEC/legal requirements.

9.5 — Downstream effect reversibility:
     Score and report effects propagate into lending, housing, and
     employment decisions already made; reversing a wrongful adverse
     decision after the fact is partial at best.

9.6 — Replacement feasibility:
     A successor bureau is conceivable, but uncoordinated cessation would
     disrupt credit markets well beyond Equifax's own footprint
     (R51/R61 finding).

9.7 — Reversibility verification:
     No public rehearsal of wind-down; §9.1 is estimated, not verified
     (R43).
```

*Rules addressed: R27, R28, R43, R51, R60, R61, R63, R65.*

---

### Evidence Basis — Section 9

```text
Source(s): Equifax FY2024 10-K and corporate history (founded 1899; ongoing NYSE-listed company; no declared sunset); FCRA retention limits; SEC record-retention requirements.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: No sunset exists; ending would require corporate action, bankruptcy, or a structural remedy, with wind-down of consumer-data assets measured in years (R28 finding). Entrenchment is high (R61): the credit economy depends on bureau data and consumers cannot exit. Reversibility is unverified — no public wind-down rehearsal (R43). (Sources verified against the cited public filings; section classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat a regulatory structural remedy as the realistic "ending" lever rather than corporate dissolution; both are external, not self-executing.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
     No governmental authorization. Corporate existence under state law;
     its consumer-reporting role is defined and constrained by the FCRA.

10.2 — Date of current authorization:
     1970-10-26 (enactment of the FCRA, the statute that defines and
     constrains the consumer-reporting authority; used as the anchor for
     the regulated role). The corporate predecessor dates to 1899.

10.3 — Authorization expiration date:
     none — STRUCTURAL FINDING (R28): neither the corporation nor the
     FCRA role expires.

10.4 — Renewal interval:
     3 years (CANDIDATE; declared only to satisfy SCBP-09 §V, 1–10). No
     self-imposed renewal exists.

10.5 — Renewal evidence declaration:
     [ ] all five — third-party; cannot assert on Equifax's behalf.

10.6 — Necessity-decay acknowledgment:
     [ ] Acknowledged — third-party record.

10.7 — Aggregate trigger threshold:
     100 in 90 days. Non-consenting ~220 million → SCBP-09 §II
     >100,000,000 band (min 100, max 1,000 in 90 days). Declared at the
     floor.

10.8 — Aggregate threshold justification:
     Floor placement maximizes access to aggregate review for the vast,
     fully non-consenting consumer population; contestability low.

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
     Observed: Equifax publishes SEC filings, consumer disclosures, and
     required notices.

11.2 — Threshold change log: not applicable (third-party).

11.3 — Interpretation change log: not asserted.

11.4 — Renewal process visibility:
     [ ] Committed — not applicable.

11.5 — Stop event log:
     [ ] Acknowledged — registry-side; not asserted on Equifax's behalf.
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
     the direction of the registry custodian. No relationship to Equifax.
Date: 2026-06-03
Contact for follow-up: UNKNOWN
```

*Registered by: third-party submission (Equifax Inc. — public-sources analysis).*

---

> **PUBLIC SOURCES ONLY** — Produced by an AI from publicly available information; not confirmed by the authority. Reconstructed thresholds and stop paths are candidates, not commitments; adjudicated/settled matters are identified as such. Should Equifax file corrections, this record is updated in place, the YAML flips to `filed_by: authority` / `status: ACTIVE`, and this banner is removed.
