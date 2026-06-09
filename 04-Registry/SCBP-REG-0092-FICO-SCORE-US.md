---
mechanism_id: SCBP-REG-0092
mechanism_name: "Fair Isaac Corporation — FICO Score (Consumer Credit Scoring Function)"
authority_acronym: "FICO"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - finance
  - standards_setting
  - information_governance_infrastructure
authority_classification: indirect
country: US
region: MT
subregion: Gallatin County
primary_postal_code: UNKNOWN
primary_address: "Bozeman, Montana, US (street address UNKNOWN from sources consulted)"
primary_url: "https://www.fico.com"
tax_id: UNKNOWN
registered_date: 2026-06-07
snapshot_date: 2026-06-07
last_reviewed_date: 2026-06-07
record_version: v1
authorization_date: UNKNOWN
expiration_date: UNKNOWN
renewal_interval_years: 1
funding_types:
  - private_for_profit
  - self_funded_fee_for_service
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - general_public
  - non_consenting_third_parties
  - customers
  - regulated_industry
  - vulnerable_populations
affected_population_estimate: 200000000
non_consenting_population_estimate: 200000000
entity_size: large
geographic_specificity: multi_national
geographic_reach: "Primary authority surface is the United States, where the FICO Score functions as a dominant consumer-credit gatekeeping standard. FICO models are also licensed in numerous other countries. This record scopes principally to the US consumer-credit-scoring function; non-US deployments and FICO's Software/Platform segment are separable facets (see §1 ANNOTATION)."
aggregate_threshold_count: 100
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - informational_sovereignty
  - bodily_harm_indirect
algorithmic_decision_systems_used: true
dependency_count_type1: 3
dependency_count_type2: 3
dependency_count_type3: 1
capture_risk_identified: true
disclosure_completeness_assertion: false
update_obligation_committed: false
discoverability_acknowledged: false
burden_of_proof_acknowledged: false
anti_weaponization_acknowledged: false
---

PUBLIC SOURCES ONLY

> **DRAFT — not a filed registry record.** This file was generated from the Bounded Power Framework bundle. Generating it does not place it in the registry; the `SCBP-REG-NNNN` placeholder becomes a permanent number only if the record is submitted and accepted. To submit, see `05-Reference/02-Registry-Governance/03-Submission-Workflow.md`.

## SECTION 1 — What is this authority?

ANNOTATION: "FICO" (Fair Isaac Corporation) is a single firm operating several genuinely distinct instruments: (a) the consumer FICO Score used in lending, (b) the FICO Platform / Software segment (fraud, decisioning, optimization), and (c) commercial and non-US scoring products. Per the bundle's multi-instrument scoping rule, this record is scoped to the **single most direct, broadest-reach instrument — the US consumer FICO Score**. The Software/Platform segment and non-US deployments are separable facets, each warranting its own Mechanism Record; they are excluded here and noted so a custodian can commission them separately.

1.1 — Mechanism name: FICO Score (the consumer credit score produced under Fair Isaac Corporation's models), commonly referenced as "your FICO score."

1.2 — Functional description: This mechanism produces a numerical classification of an individual consumer's credit risk (most consumer FICO models use a 300–850 range) together with associated "reason codes." It does not itself grant, deny, price, or revoke credit, housing, or insurance. It computes and licenses the scoring model whose output third parties — lenders, card issuers, some landlords and insurers, and, in the conforming-mortgage channel, the government-sponsored enterprises — use to approve, deny, or price access to credit and related services. In plain terms: it manufactures the standardized number on which other parties' allocation decisions turn.

1.3 — Authority classification:
     [ ] Direct
     [X] Indirect — describe the form of indirect influence: scoring, ranking, and classification of individuals. The score materially shapes lending, pricing, and access decisions made by others; for conforming mortgages it is operationalized through GSE/FHFA rules.
     [ ] Both

1.4 — Domain (primary marked):
     [ ] Government
     [X] Economic (primary; recorded as `finance` in YAML)
     [ ] Technology
     [ ] Infrastructure
     [X] Data / Information
     [ ] Education
     [ ] Healthcare
     [ ] Cultural / Religious
     [ ] Voluntary association
     [ ] Criminal Justice
     [X] Standards-setting (technical / scientific / classification)
     [ ] Other

1.5 — Authority basis: (a) **Market position / technical control** — FICO owns and licenses the scoring algorithm and is the long-standing dominant standard in US consumer credit, including the GSE-mandated mortgage channel. (b) **Contract** — license agreements with the three nationwide consumer reporting agencies, which compute and distribute FICO scores from their data. (c) **Regulatory/statutory acceptance (mortgage channel only)** — Federal Housing Finance Agency and GSE selling-guide acceptance of specified FICO models, against the statutory backdrop of the Fair Credit Reporting Act, the Equal Credit Opportunity Act / Regulation B, and the Credit Score Competition Act of 2018.

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

### Evidence Basis — Section 1

```text
Source(s): FICO FY2025 Annual Report and SEC 8-K filings; en.wikipedia.org/wiki/FICO; FHFA news release "Homebuying Advances into New Era of Credit Score Competition"; HousingWire reporting (2025).
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and classification reconstructed from public corporate and regulatory sources. FICO issues a classification, not a binding directive; classification as "indirect" follows R58. (Public-source reconstruction; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify FICO as "both" if license terms and GSE mandates are read as quasi-binding on the mortgage channel; this record treats those as indirect operationalization under R72.
```

---

## SECTION 2 — Who can this authority act upon?

2.1 — Affected party categories:
     [X] General public (no opt-in required to be affected)
     [ ] Residents of defined geographic area
     [X] Customers / voluntary service users (lenders and other businesses that license scores)
     [ ] Members
     [ ] Employees / workers
     [ ] Students
     [ ] Patients
     [X] Regulated industry participants (credit reporting agencies; lenders applying the score)
     [ ] Criminal justice involved individuals
     [ ] Children / minors
     [X] Vulnerable populations (specify): thin-file, no-file, low-income, and recently-immigrated consumers, for whom a low or absent score disproportionately restricts access
     [ ] Future generations
     [X] Non-consenting third parties (describe): individual consumers who are scored without individually opting in

2.2 — Approximate number directly affected: ASSUMPTION: approximately 200,000,000 — the order of magnitude of US adults with credit files who can be scored. FICO scores are generated billions of times per year across these files. (Estimation basis: public reporting that the nationwide bureaus maintain files on roughly 200M+ Americans; FICO is the dominant scoring model applied to those files.)

2.3 — Non-consenting proportion: ASSUMPTION: approximately 200,000,000. Individuals do not opt in to being scored; a consumer cannot meaningfully decline to have a FICO score computed if a creditor requests one, and the "voluntary-but-stuck" test applies — participation in modern credit, housing, and some employment markets is not realistically exitable. The non-consenting population is therefore treated as approximately co-extensive with the scored population. This places the authority in the SCBP-09 §II band ">100,000,000."

2.4 — Vulnerable population specifics:
     [ ] Children
     [ ] Patients during medical care
     [ ] Detained or confined persons
     [X] Persons in coercive economic relationships — consumers who cannot access housing or credit without a score; protective measures available to them are external (FCRA dispute rights exercised against the bureaus, not FICO).
     [X] Persons unable to advocate for themselves due to disability, incapacity, or circumstance — thin-file and no-file consumers who cannot easily build or correct a score.

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

### Evidence Basis — Section 2

```text
Source(s): Congress.gov CRS report R44125 (consumer credit reporting); CFPB consumer materials; FHFA/HUD 2025 announcements referencing rent-payment inclusion and access.
Claim Type:
[X] Fact
[X] Estimate
[X] Structural Assessment
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Population figures are order-of-magnitude estimates from public reporting on credit-file coverage, not from FICO disclosures of unique scored individuals. (Public-source reconstruction; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A narrower count (only consumers scored in a given year for a credit decision) would still fall in the same SCBP-09 §II band.
```

---

## SECTION 3 — What can it do, and what can it not do?

3.1 — Geographic reach:
     [ ] Single municipality
     [ ] Single state/province
     [X] Multi-national (specify): Primary — United States (the dominant consumer-credit gatekeeping standard). Secondary — FICO models licensed in numerous other countries. This record scopes to the US consumer-credit function; non-US use is a separable facet (§1 ANNOTATION).

3.2 — Coercive ceiling: FICO's **direct** action is bounded to computing and publishing a numerical score (most consumer models: 300–850) and reason codes, and licensing the underlying model. It cannot itself approve, deny, price, revoke, detain, fine, or compel. Its **maximal indirect effect (R72)**: where a lender applies the score mechanically against a cutoff, a score below that cutoff results in that lender denying credit or pricing it higher, and in the conforming-mortgage channel a FICO score is, absent an accepted alternative, a precondition to loan eligibility. The ceiling is therefore "production of a classification that third parties operationalize into credit denial or repricing," not any direct sanction.

3.3 — Resource ceiling:
     Maximum operating budget: ASSUMPTION: company-wide FY2025 revenue $1.99 billion; operating income ~$925 million (Scores segment carries the larger share of operating profit). Segment-level budget for the scoring function specifically is not separately disclosed in a form usable here — UNKNOWN.
     Maximum staff (FTE): ~3,811 company-wide (FY2025). Scoring-function-specific FTE: UNKNOWN.
     Maximum data systems and data volume: FICO does not itself hold the consumer data files; it licenses models applied to bureau-held data. UNKNOWN at the scoring-function level.

3.4 — Explicit exclusions (reconstructed from public structure; not declared by FICO):
     [X] Action exclusions: cannot itself extend, deny, price, or revoke credit; cannot garnish, report delinquencies (that is the furnishers' and bureaus' function), or detain.
     [X] Data exclusions: does not collect consumer data directly from individuals; operates on data furnished to and held by the bureaus.
     [ ] Geographic / Procedural / Temporal exclusions: UNKNOWN as binding commitments.
     ANNOTATION: In a third-party record these are reconstructed boundaries inferred from FICO's role, not exclusions FICO has committed to under this framework.

3.5 — Indirect influence boundaries: Output — the FICO Score and reason codes. Users — lenders, card issuers, auto and mortgage originators, the GSEs (conforming mortgages), and some insurers and landlords. Decision shaped — whether credit/housing is granted and at what price/terms. In the mortgage channel the influence is structural: until the 2025–2026 transition, a FICO score from all three bureaus ("tri-merge") was effectively required for conforming-loan sale to Fannie Mae and Freddie Mac.

3.6 — Anti-proxy declaration: Reconstructed. The score is itself the operative proxy that third parties substitute for individualized credit judgment; the framework concern (R66/R74) is that the classification becomes a stand-in for prohibited bases. FICO publicly states its scores do not use prohibited characteristics (race, religion, sex, etc.). Whether model inputs produce disparate impact under ECOA is a fair-lending question for regulators and is addressed at §4.2 and §8, not resolved here.

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII, §VIII.*

### Evidence Basis — Section 3

```text
Source(s): FICO FY2025 financials (revenue $1.99B; operating income ~$925M; ~3,811 employees); HousingWire and FHFA materials on the tri-merge requirement and 2025 transition.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Coercive ceiling stated as indirect-effect ceiling per R72. Score range is the standard consumer-model range; specialized models vary. (Public-source reconstruction; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): Defenders note FICO sells a tool and lenders set cutoffs; critics note the tool's near-ubiquity makes the distinction thin in the mortgage channel. Both are accommodated by the indirect/R72 framing.
```

---

## SECTION 4 — What harms can it cause?

> All thresholds below are AI-reconstructed candidate thresholds (`produced_by: ai`), not values FICO has declared or committed to.

4.1 — Bodily harm threshold:
     [X] Not applicable — justification: the scoring function involves no physical contact or physical agent. Indirect bodily-harm pathways are recorded under §4 as `bodily_harm_indirect` (below), not here.

4.2 — Agency impairment threshold:
     Candidate threshold: a measurable, sustained pattern in which scored individuals cannot obtain a timely, intelligible explanation of, or correction to, the factors driving an adverse score — e.g., disputes resolved against the consumer at a rate, or with a latency, exceeding documented FCRA-process benchmarks; or model changes that move a material share of consumers across common lending cutoffs without published impact analysis. Rationale: opacity of the model and the routing of correction rights through the bureaus (not FICO) can impair a person's ability to contest a classification that gates credit.
     [ ] Not applicable

4.3 — Ecological damage threshold:
     [X] Not applicable — justification: consumer credit scoring has no direct ecological pathway.
     Irreversible ecological floor (R82):
     [X] None — basis: the authority's activity (statistical scoring of consumer credit data) has no material pathway by which it could authorize, cause, or accumulate toward an irreversible ecological threshold.

4.4 — Generational binding threshold:
     [X] Not applicable — justification: the score creates no obligation legally binding on future generations. (Intergenerational disparities in credit access are real and adjacent but are captured analytically under §4.2/§4.6 and §8, not as a §4.4 binding commitment.)

4.5 — Communicative suppression threshold:
     [X] Not applicable — justification: FICO does not suppress, distort, or monopolize others' communications. The closest concern — opacity of methodology — is recorded under §4.2 (agency impairment) and §8 (auditability).

4.6 — Informational sovereignty threshold:
     Candidate threshold: indefinite or non-correctable classification of an individual — e.g., score-relevant derogatory information persisting beyond the FCRA-defined retention periods, or model behavior that perpetuates an adverse classification a consumer cannot age out of or correct through available process. Rationale: the score is a persistent informational index of the individual derived from long-retained data (R22).
     [ ] Not applicable

4.7 — Additional harm thresholds:
     Category name: `bodily_harm_indirect`.
     Candidate threshold: documented downstream pathways in which score-gated denial or repricing of mortgages/credit contributes to financial distress with associated health effects (e.g., foreclosure- or eviction-linked outcomes), where such effects exceed peer-benchmark rates for comparable populations. Recorded as indirect per the bundle's indirect-harm note.

4.8 — Threshold change-log commitment:
     [ ] Yes — committed
     [X] Cannot commit — explain: third-party record; the filer cannot commit FICO to logging threshold changes. FICO does publish notice of major model releases (e.g., FICO Score 10/10T) and version documentation, but this is not a framework commitment.

*Rules addressed: R07, R08, R21, R22, R78, R82, R83–R90 (Non-Derogable Rights).*

### Evidence Basis — Section 4


      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect (indirect) — pathway: documented indirect bodily-harm pathway (bodily_harm_indirect, per §4.1/§4.7); safeguard: independent stop paths declared in §5 — Regulatory de-designation in the mandated channel; Market substitution; Regulatory / antitrust / fair-lending action; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Regulatory de-designation in the mandated channel; Market substitution; Regulatory / antitrust / fair-lending action; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Regulatory de-designation in the mandated channel; Market substitution; Regulatory / antitrust / fair-lending action; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Regulatory de-designation in the mandated channel; Market substitution; Regulatory / antitrust / fair-lending action; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: indefinite retention or classification of individuals with no built-in exit; safeguard: independent stop paths declared in §5 — Regulatory de-designation in the mandated channel; Market substitution; Regulatory / antitrust / fair-lending action, plus any removal/expiration process; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 R82 none and no generational binding.

```text
Source(s): FCRA / Regulation V framework (NCUA/CFPB compliance materials); FICO public model documentation; FHFA 2025 materials referencing predictiveness and rent-payment inclusion.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Thresholds are reconstructed candidates. Whether FICO's models produce disparate impact under ECOA is contested and unresolved in public sources; stated here as a monitored question, not a finding. (Public-source reconstruction; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer may judge §4.2/§4.6 "Not applicable" on the view that correction belongs to the bureaus under FCRA; this record retains them under R72 because the score is FICO's output.
```

---

## SECTION 5 — What stops it?

> Reconstructed candidate stop paths (`produced_by: ai`). Independence is assessed against the structure visible in public sources; activation is not costless, which is itself a finding (5.4).

STOP PATH 1 — Regulatory de-designation in the mandated channel
  Who can activate: Federal Housing Finance Agency and the GSEs (Fannie Mae, Freddie Mac); HUD/FHA for FHA loans. Parties entirely outside FICO.
  Trigger condition: judgment-based — a determination to accept alternative models. Demonstrated in practice: FHFA's July 2025 acceptance of VantageScore 4.0 for GSE loans and the phased implementation of FICO 10T and VantageScore 4.0 announced jointly by FHFA and HUD.
  What "stopped" means: FICO ceases to be the required scoring standard in the conforming-mortgage channel; lenders may substitute. This does not halt FICO's broader business but removes its mandated authority in mortgages.
  Independence justification: FHFA/GSEs/HUD are public bodies structurally independent of FICO and have acted against FICO's commercial interest.
  Post-stop review process and timeline: phased over multiple years via selling-guide updates and pricing grids; ongoing as of this record.

STOP PATH 2 — Market substitution
  Who can activate: lenders, card issuers, and other users in aggregate, by adopting VantageScore 4.0, FICO alternatives, or proprietary models. Parties outside FICO.
  Trigger condition: both — cost and predictiveness comparisons. Demonstrated: Equifax and TransUnion priced VantageScore 4.0 at roughly $1 per pull in 2025–2026, versus FICO's ~$10 reseller price / $4.95 royalty model; trade groups (MBA, CHLA) publicly pressed for faster substitution.
  What "stopped" means: erosion of FICO's installed-base authority as users switch; in the limit, loss of dominant-standard status.
  Independence justification: market participants are independent of FICO; switching has begun.
  Post-stop review process and timeline: continuous and market-paced; no single decision point.

STOP PATH 3 — Regulatory / antitrust / fair-lending action
  Who can activate: CFPB and FTC (FCRA/ECOA), DOJ/FTC (competition), or courts on suit by parties with standing. Outside FICO.
  Trigger condition: judgment-based — enforcement findings or litigation.
  What "stopped" means: specific FICO practices (e.g., contested pricing or model behavior) constrained or enjoined; not necessarily full cessation.
  Independence justification: regulators and courts are structurally independent.
  Post-stop review process and timeline: per the relevant administrative or judicial process.

ANNOTATION: A fourth path — statutory change by Congress — exists and has operated before (Credit Score Competition Act of 2018), and underlies Stop Path 1.

5.4 — Penalty for activating stop:
     [ ] Confirmed — no penalty applies
     [X] Exception claimed — describe: activation is not costless. Switching imposes transition cost on lenders and the secondary market; regulatory action requires sustained process. The framework's "costless to activate" standard (R15) is only partially met. This is a structural finding.

5.5 — Stop-path independence verification:
     [X] Yes — explain how: each declared path can be activated without FICO's cooperation. FHFA's 2025 acceptance of alternatives and the bureaus' competitive VantageScore pricing both occurred over FICO's commercial objection, demonstrating real independence.

5.6 — Civic trigger acknowledgment:
     [ ] Acknowledged — third-party record; the filer cannot make this acknowledgment on FICO's behalf.

*Rules addressed: R13, R15, R23, R24, R32, R33.*

### Evidence Basis — Section 5

```text
Source(s): FHFA news release on credit-score competition; HousingWire ("FHFA credit models"); MPA / National Mortgage Professional reporting on VantageScore pricing and CHLA/MBA advocacy.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop Paths 1–2 are evidenced by 2025–2026 events. Stop Path 3 is structural (available, not necessarily exercised). (Public-source reconstruction; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could argue Paths 1 and 2 are facets of one "mortgage-channel substitution" path; Path 3 (regulatory/legal) is clearly distinct, and statutory change is a fourth.
```

---

## SECTION 6 — What does it depend on?

6.1 — Type 1 dependencies (operational extensions):
     Count: 3. **Equifax, Experian, TransUnion** — each computes and distributes FICO scores by applying FICO's licensed model to its own consumer data file. The consumer experiences "a FICO score"; the computation and delivery are the bureau's. Compensation structure: [X] Other — describe: per-score royalty paid to FICO under license (historically ~$3.50 per mortgage score in 2024, raised to $4.95 for 2025 originations; resellers historically paid ~$10 per score, with a 2025 direct/"performance" model of $4.95 royalty plus $33 per funded-loan borrower). Note: per-action royalty tied to score volume is a structural detail relevant to R03/R66.

6.2 — Type 2 dependencies (independent authorities with a structural relationship):
     Count: 3.
     - **FHFA + GSEs (Fannie Mae, Freddie Mac):** upstream — they decide whether FICO models are accepted/required for conforming mortgages. Their 2025 decisions materially altered FICO's mandated authority.
     - **CFPB:** independent — supervises the larger consumer reporting agencies and administers FCRA rulemaking; oversees the ecosystem in which FICO scores are used.
     - **FTC:** independent — FCRA enforcement and competition authority.

6.3 — Type 3 dependencies (infrastructure whose failure compromises stop paths or auditability):
     Count: 1. **The nationwide consumer-credit-data infrastructure** held by the bureaus. If this data substrate is withheld or corrupted, FICO scores cannot be produced and — relevant to auditability — independent parties cannot reproduce or audit score behavior against underlying data. (Narrow on purpose: ordinary corporate IT/cloud vendors are excluded as not stop-path- or audit-relevant.)

6.4 — Capture risk identification:
     [ ] No
     [X] Yes — identify and describe: the three nationwide credit reporting agencies are simultaneously (a) FICO's Type 1 distribution channel and (b) the joint owners of VantageScore, FICO's principal direct competitor. This dual role is a standing structural conflict on both sides. Additionally, FICO holds a dominant single-standard position in the mortgage channel; trade groups have characterized the broader credit-reporting structure as a "government-granted oligopoly" (Mortgage Bankers Association, 2025 — characterization attributed, not adopted). Funding-concentration percentage from any single counterparty: UNKNOWN from public sources.

6.5 — Reversibility-affecting dependencies: the installed base of lender underwriting systems calibrated to FICO scores, GSE rule references to FICO, and decades of historical FICO-scored loan data are the dependencies that make unwinding FICO's mandated authority slow (see §9).

6.6 — Coordination disclosures: No public evidence that FICO and the bureaus coordinate as a single shared authority system in the R55/R59 sense; they are in a license relationship and are also competitors via VantageScore. UNKNOWN beyond that.

6.7 — Disclosure completeness assertion:
     [ ] Asserted — third-party record; the filer cannot assert completeness on FICO's behalf. Dependency list reflects what is reconstructable from public sources.

6.8 — External authority operationalization (R72):
     FICO is itself the external authority that others operationalize: lenders and the GSEs operationalize FICO's score as the basis of credit decisions, such that the affected consumer experiences the lender's decision while the underlying classification is FICO's. The affected party frequently cannot distinguish the lender's judgment from the FICO classification embedded in it.

*Rules addressed: R03, R12, R39, R50, R55, R59, R61, R64, R72.*

### Evidence Basis — Section 6

```text
Source(s): HousingWire pricing reporting; certifiedcredit.com FICO score-update timeline; FHFA/Pulte statements; CRS R44125; VantageScore ownership (the three bureaus).
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The bureaus' dual role (channel + competitor-owner) is documented. Royalty figures are from trade-press reporting of FICO and bureau announcements. (Public-source reconstruction; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): FICO frames recent pricing as flat-to-lower via direct licensing; trade groups frame it as steep increases. Both framings are recorded; the registry does not adjudicate.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

7.1 — Declared metrics: FICO publishes the category weighting of its classic consumer model — payment history (~35%), amounts owed (~30%), length of credit history (~15%), new credit (~10%), and credit mix (~10%) — and provides reason codes with each score.
     - Aggregate publication: [Y] (category weights and educational methodology are published)
     - Individual publication: [N] (individual scores/inputs are delivered to the requesting party and consumer, not published)
     - Methodology publication: [Partial] — category-level methodology is published; the exact model coefficients and the FICO 10T trended-data/algorithmic internals are proprietary (see §8.6).

7.2 — Indirect signals: lender-set cutoffs and the choice of FICO model version (e.g., older Classic FICO versus FICO 10T) materially change who clears a threshold, independent of the consumer's behavior. Model-version selection is effectively a decision input controlled by users and the GSEs.

7.3 — Algorithmic decision systems:
     [X] Yes — name/describe: the FICO scoring models are statistical/algorithmic models; FICO Score 10T incorporates trended data and machine-learning techniques per FICO. Vendor/source: Fair Isaac Corporation. Auditability provisions: category weights and reason codes are published; full model internals are proprietary and not independently auditable without FICO/regulator access.
     [ ] No

7.4 — Outcome-versus-declaration check:
     [ ] Committed
     [X] Cannot commit — explain: third-party record. R79's outcome-completeness logic is noted as a monitoring concern: because full model internals are not public, observed disparate outcomes cannot be fully reconciled to declared inputs by an outside party, which under R79 presumes undeclared influence until rebutted. Stated as a structural gap, not a finding of violation.

*Rules addressed: R58, R67, R79, R80.*

### Evidence Basis — Section 7

```text
Source(s): FICO published score-factor education; FICO 10T model materials; FHFA references to model predictiveness.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Category weights are FICO's own published figures and are approximate/illustrative; exact weights vary by model and consumer profile. (Public-source reconstruction; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): FICO holds that published factors plus reason codes satisfy transparency needs; the framework's R79 sets a higher completeness bar, recorded here as unmet from the public vantage.
```

---

## SECTION 8 — How is this authority watched?

8.1 — Drift monitoring mechanism: No framework-style automatic, independent, public drift monitor specific to FICO is identified. External monitoring exists in diffuse form: financial-press coverage, trade-group analyses (MBA, CHLA), academic/consumer-advocacy research, and regulator attention (CFPB, FHFA).

8.2 — Capture risk monitoring: No dedicated public monitor. The bureaus' dual role (§6.4) is observed by regulators and trade groups episodically, not by a standing mechanism.

8.3 — Audit interfaces:
     - Published proactively: category weights, reason-code definitions, model-version documentation, SEC financial filings.
     - Available on request: model details to licensees/regulators under contract or supervisory authority.
     - Restricted: exact model coefficients and FICO 10T internals (trade secret / competitive). See §8.6.

8.4 — Adversarial exposure (R81): An external party with no insider access can evaluate FICO's scope, affected population, dependencies, mandated-channel reversibility, and stop capability from public sources — this record does so. It cannot fully evaluate harm-threshold behavior or fair-lending impact, because the model internals are not public. That is the principal adversarial-exposure gap.

8.5 — Known structural failure modes (observed in this class of authority): (a) single-standard lock-in that suppresses competition until external intervention; (b) opacity that prevents independent disparate-impact analysis; (c) channel/competitor conflict via the bureaus; (d) pricing power in a mandated channel. These are documented features of the 2024–2026 public debate.

8.6 — Trade-secret / confidentiality declarations:
     - Category restricted: model coefficients, algorithm internals, FICO 10T methodology details.
     - Source of restriction: trade secret / competitive harm; vendor IP.
     - Auditability mitigation in place: published category weights, reason codes, version documentation; regulator access under supervisory/contract terms.
     - R67 floor: partially met. Scope, effect, dependencies, reversibility, and stop capability are evaluable from public sources; harm-threshold behavior and full metric completeness are not independently auditable. Under R67 this residual opacity is itself a structural finding.

*Rules addressed: R38, R40, R41, R42, R44, R50, R67, R81.*

### Evidence Basis — Section 8

```text
Source(s): FICO disclosures; SEC filings; CFPB supervisory framework; trade-press and trade-group analyses (2024–2026).
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: No FICO-specific independent automatic drift/capture monitor was located in public sources; absence recorded as a finding, not asserted as nonexistent beyond what sources show. (Public-source reconstruction; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): FICO and licensees may treat regulator supervision of the ecosystem as adequate oversight; the framework's R67/R81 set a higher independent-auditability bar.
```

---

## SECTION 9 — How does it end?

> "Ending" here means winding down FICO's **mandated/standard-setting authority**, not dissolving the corporation.

9.1 — Estimated dismantling time: ASSUMPTION: multi-year — on the order of ~1,095–1,825 days (≈3–5 years). Basis: the FHFA/GSE transition to FICO 10T and VantageScore 4.0, which is the real-world wind-down of FICO's exclusive mandated-mortgage authority, is itself being phased over several years (selling-guide updates beginning 2025, with bi-merge and full-model timelines still being set as of this record).

9.2 — Dismantling process (staged, as observed in the ongoing transition): Phase 1 — alternative models approved and accepted alongside FICO (begun July 2025). Phase 2 — pricing grids and historical data released so lenders can re-tool underwriting (VantageScore 4.0 historical data released 2024; FICO 10T historical data pending). Phase 3 — lenders migrate systems; secondary-market pricing adjusts; the tri-merge requirement potentially moves to bi-merge. Phase 4 — FICO's exclusive mandated status ends; FICO continues as one option among others.

9.3 — Entrenchment factors: lender underwriting systems and risk policies calibrated to FICO; GSE and investor documentation referencing FICO; decades of historical FICO-scored performance data used for modeling; broad consumer/lender familiarity with the 300–850 scale. These make substitution slow even where alternatives are approved and cheaper — a documented R61 entrenchment pattern.

9.4 — Data disposition: FICO does not hold the consumer data files (held by the bureaus). On loss of FICO's authority, individuals' underlying credit data persists at the bureaus under FCRA; FICO-derived scores already used in past decisions remain embedded in those past decisions and securitized loan records. Audit logs / model records remain FICO's.

9.5 — Downstream effect reversibility (R63, R65): scores already propagated into pricing, approvals, and securitization are not retroactively reversed if FICO's authority ends; the score's past effects are effectively irreversible at the level of completed transactions. Forward effects end as users stop applying the model. No mechanism invalidates already-propagated classifications.

9.6 — Replacement feasibility (R51, R61): replacement is feasible and underway — VantageScore 4.0 and FICO 10T are approved substitutes, demonstrating the function can be performed by other models without destabilizing credit markets beyond a managed transition. Reversibility (undoing past effects) is weaker than replaceability (substituting going forward); the two are distinct here.

9.7 — Reversibility verification: the 2025–2026 FHFA/GSE/HUD transition operates as a partial real-world rehearsal of substitutability, confirming the function is replaceable. No rehearsal exists for reversing already-propagated downstream effects; §9.1 is therefore treated as an estimate, not a verified dismantling timeline (R43).

*Rules addressed: R27, R28, R43, R51, R60, R61, R63, R65.*

### Evidence Basis — Section 9

```text
Source(s): FHFA news release; HousingWire transition reporting; certifiedcredit.com timeline; MPA reporting.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Timeline is bounded by the publicly reported, still-incomplete GSE transition; exact end-state and dates are not finalized in sources. (Public-source reconstruction; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): If migration stalls (lender reluctance, cost), effective dismantling could exceed the upper estimate; if accelerated by FHFA, it could be shorter.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

### 10A — Renewal

10.1 — Authorizing body: No single body authorizes FICO. Its authority derives from market position and license contracts. In the **mandated mortgage channel only**, its authority is conditioned on acceptance by FHFA and the GSEs (and HUD/FHA), against the statutory backdrop of FCRA, ECOA/Regulation B, and the Credit Score Competition Act of 2018.

10.2 — Date of current authorization: UNKNOWN as a discrete act. FICO was founded in 1956; GSE use of FICO scores dates to the 1990s (ASSUMPTION). No single authorization date exists.

10.3 — Authorization expiration date: None — FICO operates as a standing private authority with no sunset. Under the framework, "no expiration" is itself a structural finding (R28 expiration default), not a benign "not applicable."

10.4 — Renewal interval: 1 year. ANNOTATION: no statutory renewal exists for FICO as a private standards provider. The most specific recurring re-decision affecting its mandated authority is the annual GSE/FHFA selling-guide and pricing review, which since 2025 actively re-decides model acceptance and pricing. Set to 1 year (conservative within the SCBP-09 §V bound of 1–10).

10.5 — Renewal evidence declaration (reconstructed; not a FICO commitment):
     [ ] Scope integrity evidence
     [ ] Harm compliance evidence
     [ ] Stop path integrity evidence
     [ ] Dependency and capture evidence
     [ ] Reversibility evidence
     ANNOTATION: a third party cannot commit FICO to provide renewal evidence; boxes left unchecked.

10.6 — Necessity-decay acknowledgment:
     [ ] Acknowledged — third-party record; cannot acknowledge on FICO's behalf. R62 note: the 2025 emergence of approved substitutes is evidence that the necessity of a single mandated provider is decaying.

### 10B — Aggregate Review

10.7 — Aggregate trigger threshold:
       Number of triggers: 100
       Within window of: 90 days
       (Non-consenting population ≈200,000,000 → SCBP-09 §II band ">100,000,000," range 100–1,000 in 90 days. Declared at the floor for maximum accessibility.)

10.8 — Aggregate threshold justification: set at the SCBP-09 §II floor for this population band so that aggregate review is as reachable as the bounds allow for a very large non-consenting population. Contestability: **low** (floor-positioned, not ceiling-positioned).

10.9 — Response time window: 30 days (SCBP-09 §III default).

10.10 — Response window justification: not required (equals default).

*Rules addressed: R10, R28, R36, R37, R47, R57, R62, R76.*

---

## SECTION 11 — What does this authority commit to publishing?

> Third-party record: these are not commitments by FICO. Recorded as reconstructed status.

11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly [ ] Annually [X] Other: not a framework citizen-ledger; FICO publishes quarterly/annual SEC financials and periodic research, which are not the framework artifact.
       Content commitments: [ ] (none asserted by filer)

11.2 — Threshold change log: not committed under this framework. FICO does publish notice of major model versions; this is not a §4 threshold change-log per R08.

11.3 — Interpretation change log: not committed under this framework.

11.4 — Renewal process visibility:
       [ ] Committed — not committable by a third party.

11.5 — Stop event log:
       [ ] Acknowledged — registry-side; not asserted on FICO's behalf.

*Rules addressed: R08, R16, R17, R37, R38, R75.*

---

## SECTION 12 — Honesty assertions

> Third-party (`PUBLIC SOURCES ONLY`) record: all five boxes are left unchecked and the corresponding YAML flags are `false`. A third party cannot make these first-person commitments on FICO's behalf.

12.1 — Disclosure completeness assertion: [ ] Asserted
12.2 — Update obligation: [ ] Committed
12.3 — Discoverability acknowledgment: [ ] Acknowledged
12.4 — Burden of proof acknowledgment: [ ] Acknowledged
12.5 — Anti-weaponization acknowledgment: [ ] Acknowledged

*Rules addressed: R53, R69, R75.*

---

## SECTION 13 — Submitter

```
Submitted by (full name): Third-party submitter (record produced by an AI system from public sources; submitter identity not supplied)
Role / position within or relationship to the authority: No affiliation with Fair Isaac Corporation — third-party structural analysis
Date: 2026-06-07
Contact for follow-up (email or other): UNKNOWN
```

ANNOTATION: Per §13, only "Registered by [submitter]" would appear in a published record; contact details are registry metadata. This is a draft and has not been submitted.

---

PUBLIC SOURCES ONLY
