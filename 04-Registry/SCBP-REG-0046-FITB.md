---
mechanism_id: SCBP-REG-0046
mechanism_name: "Fifth Third Bank, National Association"
authority_acronym: "FITB"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - finance
  - housing
authority_classification: both
country: US
region: OH
subregion: Hamilton County
primary_postal_code: 45263
primary_address: "38 Fountain Square Plaza, Cincinnati, OH 45263"
primary_url: "https://www.53.com"
tax_id: "UNKNOWN"
registered_date: 2026-05-26
snapshot_date: 2026-05-26
last_reviewed_date: 2026-05-26
record_version: v1
authorization_date: UNKNOWN
expiration_date: UNKNOWN
renewal_interval_years: 1
funding_types:
  - private_for_profit
  - self_funded_fee_for_service
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - customers
  - general_public
  - non_consenting_third_parties
  - vulnerable_populations
affected_population_estimate: 5000000
non_consenting_population_estimate: 1000000
entity_size: large
geographic_specificity: multi_state
geographic_reach: "Approximately 15 U.S. states (legacy Midwest and Southeast footprint plus Arizona, California, and Texas added via the Comerica acquisition that closed 2026-02-02); national reach for residential mortgage servicing, indirect auto lending, credit cards, and furnishing to consumer reporting agencies."
aggregate_threshold_count: 50
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - informational_sovereignty
  - bodily_harm_indirect
algorithmic_decision_systems_used: true
dependency_count_type1: 4
dependency_count_type2: 4
dependency_count_type3: 4
capture_risk_identified: true
disclosure_completeness_assertion: false
update_obligation_committed: false
discoverability_acknowledged: false
burden_of_proof_acknowledged: false
anti_weaponization_acknowledged: false
---

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party from publicly available information and has **not** been confirmed by the authority it describes. Every harm threshold, stop path, dependency, and justification below is a reconstruction from public sources (`produced_by: ai`), not a commitment made by Fifth Third Bank, N.A. Authority-commitment fields (§4.8, §5.4, §5.6, §6.7, §7.4, §10.5, §10.6, §11.x, §12.x) are left unmarked because a third party cannot bind the authority; where a real-world analog exists, it is recorded as an observation.

---

# Mechanism Record — Fifth Third Bank, National Association

*Bounded Power Framework — Structural Disclosure Form (v1.0 structure; single-class record model)*

---

## SECTION 1 — What is this authority?

> *ANNOTATION (scoping): This record is scoped to **Fifth Third Bank, N.A.** as one combined consumer-facing financial authority. A national bank wields several genuinely distinct coercive instruments, each with its own coercive ceiling and harm profile: (a) deposit-account control (involuntary closure/"debanking", freezes, overdraft and fee assessment); (b) residential mortgage servicing and foreclosure; (c) consumer and indirect auto lending and repossession; (d) credit-card issuance and collections; (e) recovery/collection on defaulted obligations; (f) furnishing of information to consumer reporting agencies. Per the bundle's multi-instrument rule, this admits either one combined record or a per-instrument decomposition. A full decomposition would yield separate Mechanism Records for at least deposit-account control, mortgage servicing/foreclosure, auto lending/repossession, and consumer-reporting furnishing; if filed, anchor the custodian number to the deposit-account-control record and leave the siblings as `NNNN`. The combined reading is used here because the input arrived as a single custodian filing-plan entry.*
>
> *ANNOTATION (entity attribution, R04): The subject is the operating bank, **Fifth Third Bank, National Association** (OCC-chartered), which exercises the coercive force experienced by customers. Its indirect parent and holding company is **Fifth Third Bancorp** (Nasdaq: FITB). Corporate-level acts (the Comerica acquisition; securities filings) are attributed to the Bancorp; consumer-facing enforcement actions cited below were brought against the Bank, N.A. The "FITB" acronym is the Bancorp's ticker, used here as the record's identifier suffix.*
>
> *ANNOTATION (recent change): On 2026-02-02 Fifth Third Bancorp closed its acquisition of Comerica Incorporated, creating an institution of approximately $294 billion in assets. Comerica Bank's integration (including a planned core-system conversion) is in progress as of the snapshot date; legacy Comerica operations may still run under a separate charter mid-integration and are not separately decomposed here.*

```
1.1 — Mechanism name (the public identifier, not the legal name):
      Fifth Third Bank / "5/3 Bank" (legal name: Fifth Third Bank, National Association)

1.2 — Functional description:
      Fifth Third Bank, N.A. is a federally chartered (national association) bank that
      makes binding decisions affecting individuals' access to money, credit, housing,
      and economic participation. In plain functional terms it can:
      - hold, freeze, and involuntarily close deposit accounts, and assess overdraft and
        other fees against account balances;
      - extend, deny, price, and service consumer credit (mortgages, auto loans, credit
        cards, lines of credit), and set the terms a borrower is bound to;
      - initiate residential foreclosure on mortgaged property and repossession of
        financed vehicles upon default;
      - place or maintain force-placed collateral-protection insurance and charge it to a
        borrower's loan (a collateral-protection-insurance program the Bank operated and
        shut down in 2019; see §8.5);
      - pursue collection on defaulted obligations directly and through third parties;
      - furnish account, payment, and default information to nationwide consumer reporting
        agencies, where it persists and is read by other lenders, landlords, and employers.
      It is a top-10-to-top-16 U.S. depository institution by assets (~$294B post-Comerica),
      operating ~1,500 branches.

1.3 — Authority classification:
     [ ] Direct
     [ ] Indirect — describe the form of indirect influence:
     [x] Both
         Direct: issues binding decisions against customers (account closure, fee
         assessment, foreclosure, repossession, adverse-action denials).
         Indirect (R58): its furnishing of payment/default data to consumer reporting
         agencies, and its credit-scoring and adverse-action outputs, materially shape
         decisions made by other lenders, landlords, insurers, and employers who read the
         resulting consumer file. The indirect channel reaches people well beyond the
         Bank's own customer relationship (see §3.5).

1.4 — Domain (select primary; mark others if applicable):
     [ ] Government
     [x] Economic   (primary; maps to YAML domain "finance")
     [ ] Technology
     [ ] Infrastructure
     [x] Data / Information   (furnishing to and reliance on consumer reporting agencies)
     [ ] Education
     [ ] Healthcare
     [ ] Cultural / Religious
     [ ] Voluntary association
     [ ] Criminal Justice
     [ ] Standards-setting (technical / scientific / classification)
     [ ] Other (describe):
     ANNOTATION: The YAML domain list (finance, housing) uses the schema's finance-domain
     vocabulary; the form's "Economic" checkbox is the nearest §1.4 equivalent, with
     "Data / Information" marked for the consumer-reporting dimension. Housing is carried in
     the YAML to reflect the mortgage-servicing/foreclosure instrument.

1.5 — Statutory or constitutional basis:
      - National bank charter under the National Bank Act (12 U.S.C.), supervised by the
        Office of the Comptroller of the Currency (OCC).
      - Federal deposit insurance under the Federal Deposit Insurance Act (FDIC).
      - Holding-company supervision of Fifth Third Bancorp by the Federal Reserve under the
        Bank Holding Company Act.
      - Consumer financial protection authority of the CFPB (Consumer Financial Protection
        Act; institutions with >$10B in assets are subject to CFPB supervision/enforcement).
      - Product-specific federal law: Truth in Lending Act, Real Estate Settlement
        Procedures Act, Fair Credit Reporting Act, Equal Credit Opportunity Act, Electronic
        Fund Transfer Act, Fair Debt Collection Practices Act (as applicable), and state law.
      ANNOTATION: Fifth Third operated for most of its history under an Ohio state charter
      (founded 1858) and converted to a national-association (OCC) charter; the precise
      charter date should be verified against the OCC charter record (see §10.2).
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): Fifth Third Bank, N.A. (Fifth Third Bancorp, Nasdaq: FITB; HQ Cincinnati; founded 1858); a federally chartered national association; ~$294B assets post-Comerica (16th-largest U.S. depository; the ~$10.9B Comerica acquisition closed early 2026), ~1,500 branches; account/credit/foreclosure/FCRA powers; the auto collateral-protection-insurance program shut down in 2019.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description (hold/freeze/close accounts and fees; extend/deny/price/service credit; foreclosure/repossession; force-placed insurance; collection; FCRA furnishing) and the "both" classification verified against the bank's disclosures and the consumer-finance framework; direct = adverse actions against customers, indirect = FCRA reporting read by other lenders/landlords/employers (R58). Scale and the Comerica acquisition verified against public sources. (Sources are Fifth Third's public disclosures, the federal banking / consumer-finance framework, and the documented 2024 CFPB settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify the bank direct-only; the record keeps "both" because its FCRA furnishing is operationalized by other decision-makers.
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [x] General public (no opt-in required to be affected)
         — persons about whom the Bank furnishes information to consumer reporting
           agencies, and persons affected by adverse credit decisions, experience effects
           without an opt-in relationship to the Bank's data practices.
     [ ] Residents of defined geographic area (specify):
     [x] Customers / voluntary service users
     [ ] Members (voluntary affiliation)
     [ ] Employees / workers   (out of scope: this record addresses the consumer-facing
         authority, not the employer relationship)
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [ ] Criminal justice involved individuals
     [ ] Children / minors
     [x] Vulnerable populations (specify): financially distressed borrowers, elderly
         account-holders, and persons facing foreclosure or repossession.
     [ ] Future generations (long-duration environmental or financial impact)
     [x] Non-consenting third parties (describe): household members and co-residents
         affected by foreclosure or vehicle repossession who are not the contracting
         borrower; estates and heirs; and persons in whose names accounts were opened
         without authorization (documented conduct 2010–2016, see §8.5).

2.2 — Approximate number of people directly affected:
      ASSUMPTION: order of magnitude ~5,000,000 customer relationships/households.
      Public sources confirm 1.7 million households use the Bank's "Momentum Banking"
      product as a subset; total customer count is not cleanly disclosed. Post-Comerica the
      figure is materially higher. Treat as an estimate, not a verified count.

2.3 — Of the affected population, what number/proportion are non-consenting:
      ASSUMPTION: ~1,000,000+ (places the authority in the 1,000,000–100,000,000 band of
      SCBP-09 §II). Reasoning: most account-holders technically consented and retain a
      comparatively feasible exit (they can switch banks), so they are partly
      "voluntary-but-stuck" rather than strictly non-consenting. The genuinely
      non-consenting population is principally (a) the full set of borrowers about whom the
      Bank furnishes adverse information to consumer reporting agencies — that data follows
      them across the credit system and cannot be opted out of; (b) non-contracting
      household members affected by foreclosure/repossession; and (c) the historically
      documented victims of unauthorized account openings. The framework's bias is toward
      the most structurally exposed population (SCBP-09 §II), which governs the §10.7 range.

2.4 — Vulnerable population specifics:
      [ ] Children (under age of majority)
      [ ] Patients during medical care
      [ ] Detained or confined persons
      [ ] Persons in coercive economic relationships (e.g., employees where the authority
          is the employer)   — not marked; employer relationship is out of scope here
      [x] Persons unable to advocate for themselves due to disability, incapacity, or
          circumstance
          Protective measures (observed, not authority-asserted): federal consumer
          protections (FCRA dispute rights, RESPA loss-mitigation/servicing rules, ECOA,
          adverse-action notices, error-resolution under EFTA/Reg E) and, for older adults,
          elder-financial-exploitation reporting practices. Adequacy is not assessed here.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): Its deposit and credit customers nationally (the post-Comerica footprint) plus third parties whose data it furnishes; the record's affected/non-consenting estimates.
Claim Type:
[ ] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is the bank's deposit/credit customers and third parties whose data appears in its FCRA furnishing; account-holders contract voluntarily, but adverse FCRA reporting reaches them and others non-consensually. The figure anchors the §10.7 threshold range. (Sources are Fifth Third's public disclosures, the federal banking / consumer-finance framework, and the documented 2024 CFPB settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer with the bank's exact customer count could refine these; the record uses order-of-magnitude estimates.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      Geographic specificity (select one):
      [ ] Single municipality (specify):
      [ ] Multi-municipality (specify each):
      [ ] Single county/parish:
      [ ] Multi-county (specify each):
      [ ] Single state/province:
      [x] Multi-state/multi-province (specify): legacy Midwest and Southeast footprint
          (approximately a dozen states) plus Arizona, California, and Texas added via the
          Comerica acquisition (closed 2026-02-02). National reach for mortgage servicing,
          indirect auto lending, credit cards, and consumer-reporting furnishing.
      [ ] Single nation (specify):
      [ ] Multi-national (specify):
      [ ] Global, with acknowledgment of jurisdictional limits

3.2 — Coercive ceiling:
      The strongest actions this authority can take against a person, with their limits:
      - Involuntary deposit-account closure and freeze; assessment of overdraft and account
        fees against balances (bounded by the Bank's fee schedule and Reg E/UDAAP limits).
      - Denial, repricing, acceleration, or default-declaration on consumer credit (bounded
        by the loan contract, TILA, and state usury/contract law).
      - Residential foreclosure on mortgaged property (bounded by state foreclosure law and
        RESPA loss-mitigation procedure).
      - Repossession of financed vehicles upon default (bounded by UCC Article 9 and state
        repossession law; self-help repossession without breach of the peace).
      - Furnishing of adverse information to consumer reporting agencies, where it persists
        up to the FCRA retention limit (generally 7 years; bankruptcy up to 10).
      The Bank cannot lawfully detain persons, restrict physical movement, or impose
      criminal penalties; its coercion is financial and informational.
      ANNOTATION: stated as a per-instrument ceiling because the combined authority has no
      single numeric ceiling; this is the honest combined-record form rather than a
      fabricated single value.

3.3 — Resource ceiling:
      Maximum operating budget: UNKNOWN (not declared as a ceiling; for scale, the holding
        company reported record net interest income of ~$6B for 2025 and total assets of
        ~$294B post-Comerica).
      Maximum staff (FTE): ASSUMPTION ~36,000 combined (Fifth Third ~28,500 + Comerica
        ~7,500 pre-merger); an earlier figure of ~18,724 reflects a narrower 2023 measure.
        Verify against the next 10-K.
      Maximum data systems and data volume: UNKNOWN (core deposit/loan platforms, card
        systems, and consumer-reporting interfaces; volume not publicly quantified).

3.4 — Explicit exclusions — what this authority may NOT do:
      [x] Geographic exclusions: may not exercise national-bank powers outside the United
          States as a domestic depository; foreign activity is limited and not the subject
          of this record.
      [x] Action exclusions: may not detain persons, restrict movement, or impose criminal
          sanctions; may not repossess in breach of the peace; may not engage in unfair,
          deceptive, or abusive acts or practices (UDAAP).
      [x] Data exclusions: may not furnish information it knows or should know to be
          inaccurate (FCRA); is constrained by GLBA privacy limits on sharing nonpublic
          personal information.
      [x] Procedural exclusions: under the 2024 CFPB consent resolution, may not set sales
          goals that incentivize opening unauthorized accounts (see §8.5).
      [ ] Temporal exclusions (e.g., may not act outside declared operational hours):
      [x] Other exclusions: bound by ECOA not to price or deny credit on prohibited bases.
      ANNOTATION: These are reconstructions from the governing statutes and the 2024 consent
      resolution, not exclusions the authority has declared to this registry.

3.5 — Indirect influence boundaries:
      Outputs that materially influence decisions made by others:
      - Furnished tradeline, payment-history, default, charge-off, foreclosure, and
        repossession records reported to nationwide consumer reporting agencies. Used by:
        other lenders (credit decisions), landlords (tenant screening), insurers, and some
        employers (background checks). Decision shaped: whether a person obtains credit,
        housing, insurance, or employment, and on what terms.
      - Adverse-action and underwriting outputs that propagate into the consumer's file.
      This is the substantive indirect channel for a furnishing authority (Step 7
      calibration); its reach is system-wide and outlives the customer relationship.

3.6 — Anti-proxy declaration:
      Restricted effects (e.g., disparate treatment on prohibited bases under ECOA) may not
      be reproduced through facially neutral proxies (R66, R74) — for example, geographic,
      product-steering, or score-derived variables that reproduce a prohibited classification's
      effect. ANNOTATION: reconstructed obligation; the 2015 CFPB/DOJ action concerning
      auto-loan dealer-markup pricing (see §8.5) is the documented instance where pricing
      discretion produced a prohibited-basis disparity.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): The bank's account/credit powers and account agreements; the FCRA (7-year adverse-data persistence); state foreclosure/repossession law; force-placed-insurance authority.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The coercive ceiling is economic/contractual: freeze/offset/close accounts and impose fees, deny/price credit, foreclose on mortgaged property, repossess collateral, place force-placed insurance, pursue collection, and furnish adverse data to the nationwide CRAs (persisting up to seven years under the FCRA) - per contract and applicable law, not state coercion. (Sources are Fifth Third's public disclosures, the federal banking / consumer-finance framework, and the documented 2024 CFPB settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could rank foreclosure and FCRA reporting as the heaviest practical levers; the record records both.
```

---

## SECTION 4 — What harms can it cause?

> *In a third-party record the thresholds below are reconstructed candidates, not the authority's declared thresholds (per bundle step 6.5). They are stated as measurable conditions so a maintainer can adopt or revise them.*

```
4.1 — Bodily harm threshold:
      Threshold (measurable condition that triggers review):
      [x] Not applicable — justification: The Bank's consumer authority is financial and
          informational; it involves no direct physical contact with persons. Indirect
          bodily-harm pathways (foreclosure-/repossession-/financial-distress-linked health
          and displacement effects) are recorded under §4.7 as bodily_harm_indirect rather
          than forced into this category.

4.2 — Agency impairment threshold:
      Threshold (candidate): a measurable rise in actions that remove a person's ability to
      transact or participate economically — e.g., involuntary account closures or
      sustained freezes in a rolling 90-day period exceeding the peer-bank rate; or adverse
      furnishing later corrected on dispute (FCRA) exceeding a peer-benchmark error rate —
      triggers a stop review. (Account closure cuts off direct deposit, bill payment, and
      access to funds; adverse furnishing impairs access to housing, employment, and credit.)
      [ ] Not applicable — justification:

4.3 — Ecological damage threshold:
      Reversible sub-threshold cost (measurable condition that triggers stop review):
      [x] Not applicable — justification: the consumer-facing instruments in scope here have
          no direct reversible ecological cost.

      Irreversible ecological floor (R82): identify any activity that could authorize,
      cause, or accumulate toward crossing a defined irreversible ecological threshold:
      [ ] None — basis:
      [x] One or more identified — list each, with the stop or reversibility path: The Bank's
          commercial/project lending and financed activity (out of scope for this
          consumer-instrument record) is a pathway through which financed emissions and
          financed land/resource use can accumulate toward irreversible thresholds. Under
          R82 such accumulation may not be priced, offset, or used to justify crossing.
          HAND-OFF: this prong belongs to a separate commercial-lending Mechanism Record; it
          is surfaced here, not resolved here, and must not be papered over with a fabricated
          consumer-side value.

4.4 — Generational binding threshold:
      [x] Not applicable — justification: consumer debts the Bank originates are the
          borrower's own obligations, revisable by refinance, modification, or discharge in
          bankruptcy; they do not bind non-consenting future generations to irrevisable
          obligations in the framework's sense.

4.5 — Communicative suppression threshold:
      [x] Not applicable — justification: the Bank does not monopolize or suppress
          information others need to protect themselves. ANNOTATION: pre-dispute arbitration
          and class-waiver clauses in consumer agreements limit the public airing of
          disputes; this is recorded under §4.2 (agency) rather than as communicative
          suppression.

4.6 — Informational sovereignty threshold:
      Threshold (candidate): indefinite or beyond-FCRA-limit retention or furnishing of
      individual financial information, or furnishing of adverse data not removed after the
      FCRA retention period or after a sustained/verified dispute, triggers a stop review.
      (The Bank indexes individuals' financial behavior and propagates it system-wide; this
      is the persistence/indexing harm R22 addresses.)
      [ ] Not applicable — justification:

4.7 — Additional harm thresholds (any harm category not covered above):
      Category name: bodily_harm_indirect (financial-distress-linked physical and
        displacement harm).
      Threshold (candidate): foreclosure completions or vehicle repossessions arising from
        the Bank's own servicing error (e.g., wrongful or duplicative charges, misapplied
        payments, or force-placed insurance not owed) exceeding zero in any review period,
        or exceeding a peer-benchmark rate for non-error repossessions/foreclosures,
        triggers a stop review. (Documented basis: ~1,000 vehicles repossessed in connection
        with the collateral-protection-insurance conduct resolved in 2024; see §8.5.)

4.8 — Threshold change-log commitment (per R08):
      [ ] Yes — committed
      [ ] Cannot commit — explain:
      ANNOTATION (third-party): a third party cannot commit the authority to a public
      threshold change-log. Observed analog: the Bank publishes regulatory disclosures and
      operates under consent-order reporting obligations, but no framework-style public
      threshold registry exists. Recorded as a gap for the authority to address on any
      authority-filed correction.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect (indirect) — pathway: documented indirect bodily-harm pathway (bodily_harm_indirect, per §4.1/§4.7); safeguard: independent stop paths declared in §5 — Office of the Comptroller of the Currency (OCC); Consumer Financial Protection Bureau (CFPB); Federal and state courts; state attorneys general; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Office of the Comptroller of the Currency (OCC); Consumer Financial Protection Bureau (CFPB); Federal and state courts; state attorneys general; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Office of the Comptroller of the Currency (OCC); Consumer Financial Protection Bureau (CFPB); Federal and state courts; state attorneys general; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Office of the Comptroller of the Currency (OCC); Consumer Financial Protection Bureau (CFPB); Federal and state courts; state attorneys general; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: indefinite retention or classification of individuals with no built-in exit; safeguard: independent stop paths declared in §5 — Office of the Comptroller of the Currency (OCC); Consumer Financial Protection Bureau (CFPB); Federal and state courts; state attorneys general, plus any removal/expiration process; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] Could affect — pathway: irreversible ecological pathway (§4.3 R82); safeguard: independent stop paths declared in §5 — Office of the Comptroller of the Currency (OCC); Consumer Financial Protection Bureau (CFPB); Federal and state courts; state attorneys general; none may rely on an emergency/necessity exception (R83).

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint), R78 (Irreversibility Preemption Rule), R82 (Ecological Floor), R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4

```text
Source(s): Indirect bodily (foreclosure/repossession/financial-distress-linked health effects); agency impairment (account closure cutting off direct deposit/bill payment; FCRA furnishing errors above a peer benchmark); informational sovereignty (beyond-FCRA retention/furnishing); the DOCUMENTED July 2024 CFPB settlement resolving (a) unauthorized-account sales practices (2010-2016) and (b) the auto collateral-protection-insurance program shut down in 2019; the financed-emissions ecological prong handed off to a separate commercial-lending record.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates anchored to documented matters - indirect bodily (financial-distress pathways), agency impairment (account closure and FCRA-furnishing error), and informational sovereignty (beyond-FCRA retention), with the unauthorized-accounts and CPI matters resolved in the 2024 CFPB settlement as the calibration basis. The financed-emissions pathway is scoped to a separate commercial-lending record. (Sources are Fifth Third's public disclosures, the federal banking / consumer-finance framework, and the documented 2024 CFPB settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat the unauthorized-accounts matter as resolved/historical; the record records it as the §8.5 calibration basis for the agency-impairment threshold.
```

---

## SECTION 5 — What stops it?

> *Reconstructed stop paths. Independence is assessed against the bank, not asserted by it.*

```
STOP PATH 1 — Office of the Comptroller of the Currency (OCC)
  Who can activate it: the OCC, the Bank's primary federal prudential regulator.
  Trigger condition: both — supervisory findings (judgment) and defined statutory/safety-
    and-soundness or consumer-law violations (threshold).
  What "stopped" means specifically: specific practices enjoined or restricted by
    cease-and-desist or consent order; civil money penalties; in the extreme, charter
    restriction, conservatorship/receivership, or charter termination — i.e., the authority
    can be partially or wholly halted.
  Independence justification: a federal agency outside the Bank's control and reporting
    structure; acts without the Bank's consent.
  Post-stop review process and timeline: consent orders specify remediation and reporting;
    supervisory cycle is recurring (see §10.4).

STOP PATH 2 — Consumer Financial Protection Bureau (CFPB)
  Who can activate it: the CFPB, for unfair/deceptive/abusive acts or practices and
    consumer-law violations (institutions >$10B in assets).
  Trigger condition: both — investigation findings and statutory violations.
  What "stopped" means specifically: specific consumer practices halted, conduct bans
    (e.g., the 2024 ban on sales goals incentivizing unauthorized accounts), redress orders,
    civil money penalties.
  Independence justification: a federal agency independent of the Bank; demonstrated by the
    2015 and 2024 actions taken without the Bank's cooperation.
  Post-stop review process and timeline: order-specified remediation and reporting.
  ANNOTATION (stop-path robustness): the CFPB's funding and operational capacity have been
    publicly contested during 2025–2026. To the degree that contest reduces the agency's
    ability to act, the independence of this stop path is weakened — a structural finding a
    maintainer should track, not assume away.

STOP PATH 3 — Federal and state courts; state attorneys general
  Who can activate it: private litigants (including class actions where not foreclosed by
    arbitration), and state attorneys general under state UDAP statutes.
  Trigger condition: both — pleaded legal violations (judgment by the court) and statutory
    triggers.
  What "stopped" means specifically: injunctions halting specific practices; damages;
    consent judgments.
  Independence justification: the judiciary is a separate branch; state AGs are outside
    federal-bank supervision. ANNOTATION: pre-dispute arbitration/class-waiver clauses
    narrow the private-litigation channel for many consumers, partially constraining this
    path.
  Post-stop review process and timeline: per court schedule.

STOP PATH 4 — FDIC and the Federal Reserve (supplemental)
  Who can activate it: the FDIC (deposit insurer; can in the extreme terminate deposit
    insurance, a near-fatal stop) and the Federal Reserve (holding-company supervisor).
  Trigger condition: safety-and-soundness and statutory triggers.
  What "stopped" means specifically: activity restrictions; for the FDIC, deposit-insurance
    termination; for the Fed, holding-company enforcement.
  Independence justification: federal agencies independent of the Bank.
  Post-stop review process and timeline: supervisory.

5.4 — Penalty for activating stop:
      [ ] Confirmed — no penalty applies
      [ ] Exception claimed — describe specifically:
      ANNOTATION (third-party): the authority has not asserted this. Observed structural
      fact: no penalty attaches to a regulator or court acting; consumer complainants are
      protected from retaliation by FCRA/ECOA anti-retaliation provisions. Recorded as
      observation, not as the authority's confirmation.

5.5 — Stop-path independence verification:
      [x] Yes — explain how: OCC, CFPB, FDIC, the Federal Reserve, and the courts can each
          act, compel, and impose remedies without the Bank's cooperation. The 2015 and
          2024 enforcement actions are concrete demonstrations that stop paths function
          against the Bank's interest.
      [ ] No — this is a structural finding; explain remediation plan:

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged
      ANNOTATION (third-party): not assertable on the authority's behalf. Any affected party
      may nonetheless file a civic trigger under SCBP-08; the response window in §10.9 is the
      reconstructed default.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): The OCC (primary regulator of the national bank); the Federal Reserve (BHC); the CFPB (the documented settlement; FCRA/FDCPA/UDAAP); the FDIC (deposit insurance); the courts; consumer-finance statutes (FCRA, FDCPA, RESPA) providing individual remedies.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the federal banking regulators (OCC, Federal Reserve, CFPB, FDIC), the courts, and the consumer-finance statutes - the 2024 CFPB settlement is a documented instance of the consumer-protection check operating. (Sources are Fifth Third's public disclosures, the federal banking / consumer-finance framework, and the documented 2024 CFPB settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note CFPB enforcement intensity varies with the political environment; the record records the regulators as available stops.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under this authority):
      1. Indirect auto-loan originators (franchise/independent dealers) — originate
         consumer auto loans the Bank funds and operationalizes as its own. Compensation:
         [x] Other — describe: dealer participation / rate-markup arrangements. ANNOTATION:
         rate-markup discretion is the structure implicated in the 2015 CFPB/DOJ
         disparate-pricing action; it is a capture-/proxy-relevant structure under R03/R66.
      2. Third-party debt-collection agencies and collection law firms — collect defaulted
         obligations on the Bank's behalf. Compensation: [x] Other (contingency/fee).
      3. Repossession agents and foreclosure trustees/servicer agents — execute repossession
         and foreclosure. Compensation: [x] Flat fee per action.
      4. Force-placed / collateral-protection insurance vendor (historical) — placed/charged
         CPI to borrowers; the Bank shut this program down in 2019 (see §8.5). Compensation:
         [x] Other (program-based). Retained as a Type 1 because its outputs were
         operationalized as the Bank's own charges.

6.2 — Type 2 dependencies (independent authorities with a structural relationship):
      1. OCC — upstream prudential chartering/supervision.
      2. Federal Reserve — upstream holding-company supervision; payment-system operator.
      3. FDIC — upstream deposit insurer/back-up supervisor.
      4. CFPB — upstream consumer-protection supervision/enforcement.
      (Courts and state AGs also have a structural relationship; they are recorded as stop
      paths in §5 rather than counted here.)

6.3 — Type 3 dependencies (infrastructure whose failure would compromise stop paths or
      auditability):
      1. Core deposit/loan servicing platform and its data — if data cannot be exported,
         the Bank cannot demonstrate compliance with consent-order or FCRA-accuracy
         obligations, compromising audit-based stop capability.
      2. Federal Reserve payment rails (FedWire/FedNow/ACH) — settlement infrastructure;
         not replaceable by the Bank within 90 days.
      3. Card networks (Visa/Mastercard) — card-transaction infrastructure; not replaceable
         within 90 days.
      4. Nationwide consumer reporting agencies and the national credit-scoring model
         (e.g., FICO/VantageScore) — the channel through which furnished data and adverse
         actions propagate; central to evaluating the §3.5 indirect channel and not
         replaceable within 90 days.

6.4 — Capture risk identification:
      [ ] No
      [x] Yes — identify and describe the structural risk: several Type 3 dependencies
          (payment rails, card networks, consumer reporting agencies, the core platform)
          control critical data or provide infrastructure not replaceable within 90 days,
          meeting the form's capture-risk test. Additionally, the indirect-auto rate-markup
          compensation structure (§6.1) is a capture-/proxy-relevant arrangement under
          R03/R66. Funding-concentration capture is not evident from public sources
          (deposit-funded, diversified), so funding_concentration_max_pct is UNKNOWN.

6.5 — Reversibility-affecting dependencies:
      The core servicing platform and the consumer-reporting furnishing relationships most
      affect wind-down: derived outputs already propagated to consumer files would have to
      be located, corrected, or invalidated (see §9.4–§9.5).

6.6 — Coordination disclosures:
      ANNOTATION: post-2026-02-02 the authority is being integrated with Comerica Bank under
      common ownership (Fifth Third Bancorp). Until the integration/charter consolidation
      completes, the two functions may operate as a coordinated shared authority system
      (R55, R59); this is flagged for re-evaluation.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION (third-party): not assertable. Dependency mapping above is reconstructed
      from public sources and is necessarily incomplete.

6.8 — External authority operationalization (R72):
      - Nationwide consumer reporting agencies / scoring models: decide the score and file
        content that the Bank both furnishes to and relies upon; the affected party
        experiences a Bank denial or pricing decision while the underlying score is external.
        The affected party generally cannot distinguish the Bank's decision from the score's
        contribution.
      - Indirect auto dealers: make front-line origination/pricing decisions operationalized
        as Bank loans; the borrower experiences a Fifth Third loan.
      Under R72 these external decisions are treated as part of the authority for compliance.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): Depositors and capital markets (funding); the federal charter and deposit-insurance license; payment systems and the nationwide CRAs; third-party vendors (incl. the discontinued CPI vendor); the courts (foreclosure/collection).
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: deposit funding and capital markets, the federal charter/deposit-insurance license, payment and credit-reporting infrastructure, third-party vendors, and the courts for foreclosure/collection. (Sources are Fifth Third's public disclosures, the federal banking / consumer-finance framework, and the documented 2024 CFPB settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat the CRAs as a downstream channel rather than a dependency; the record records the bank both as a furnisher to and a user of the CRA system.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      Reconstructed material decision inputs (name; source; role; publication status as
      Aggregate / Individual / Methodology):
      - Consumer credit score and report content; source: consumer reporting agencies;
        role: underwriting, pricing, adverse action; publication: Aggregate N / Individual N
        / Methodology N (scoring model methodology is proprietary).
      - Internal underwriting/risk models and account-screening (e.g., deposit-account
        screening); source: internal/vendor; role: account opening, credit decisions;
        publication: N / N / N.
      - Fraud and AML transaction-monitoring signals; source: internal/vendor; role: account
        freezes/closures, transaction holds; publication: N / N / N.
      - Branch/employee sales and production metrics; role: historically incentivized account
        openings (the 2010–2016 conduct, §8.5); publication: N / N / N.
      ANNOTATION: most inputs are not published at individual or methodology level; this is
      an R79 metric-completeness gap typical of the sector.

7.2 — Indirect signals:
      Sales-culture and production-target pressure historically influenced account-opening
      behavior (documented 2010–2016). Prioritization of collections and loss-mitigation
      workflows informally influences which borrowers experience foreclosure/repossession
      timing.

7.3 — Algorithmic decision systems:
      [x] Yes — name the system, describe what decisions it influences, identify the
          vendor/source, and describe auditability provisions: automated/credit-model
          underwriting, account-opening screening, and fraud/AML monitoring materially
          influence credit, account, and freeze/closure decisions. Specific system names,
          vendors, and auditability provisions are not detailed in public sources (UNKNOWN);
          the YAML flag is set true because such systems are clearly in substantive use.
      [ ] No

7.4 — Outcome-versus-declaration check (per R79, R80):
      [ ] Committed — describe process:
      [ ] Cannot commit — explain:
      ANNOTATION (third-party): not assertable. Observed analog: consent-order reporting and
      regulatory examination provide a partial outcome-vs-declaration check, but no
      framework-style public reconciliation exists.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): SEC/10-K and regulatory call-report data; capital ratios; the CFPB complaint database; fee schedules and account agreements; FCRA furnishing data.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are the audited financials and capital ratios, regulatory call reports, the public CFPB complaint database, and fee/credit decisions; proprietary underwriting models limit external visibility into individual credit decisions. (Sources are Fifth Third's public disclosures, the federal banking / consumer-finance framework, and the documented 2024 CFPB settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note proprietary models limit visibility; the record records the public regulatory/complaint data as the available signal.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      Operated externally: OCC and CFPB supervisory examination cycles, Federal Reserve
      holding-company supervision, FDIC monitoring, and public securities reporting
      (10-K/10-Q). No framework-style automatic public drift trigger exists; monitoring is
      supervisory and periodic.

8.2 — Capture risk monitoring:
      Revolving-door, vendor-concentration, and funding-concentration monitoring is not
      publicly evident as a structured mechanism. The Type 3 infrastructure dependencies
      (§6.3) and the indirect-auto compensation structure (§6.1) are the standing capture
      surfaces.

8.3 — Audit interfaces:
      - Published proactively: SEC filings (10-K, 10-Q, 8-K), regulatory call reports,
        consent orders and CFPB enforcement records, CRA performance evaluations.
      - Available on request / to regulators: examination data, internal models, complaint
        records (to supervisors).
      - Restricted: proprietary models, vendor IP, and customer-level data (privacy/GLBA,
        trade secret).

8.4 — Adversarial exposure (R81):
      An external party can evaluate scope, much of the harm profile, dependencies, stop
      capability, and (via FCRA/consent records) some outcomes. Gaps: model internals,
      vendor identities, individual-level outcome data, and any framework-style harm-threshold
      declarations are not externally accessible — partial adversarial exposure.

8.5 — Known structural failure modes:
      Documented adjudicated/settled matters against Fifth Third Bank, N.A. (the Bank did not
      admit or deny wrongdoing in the consent resolutions):
      - 2024 CFPB resolution (~$20M total): resolved a March 2020 CFPB lawsuit alleging the
        opening of unauthorized deposit and credit-card accounts under a cross-sell sales
        strategy (conduct 2010–2016) — $15M penalty and a ban on sales goals incentivizing
        unauthorized openings; and a separate matter on force-placed/collateral-protection
        auto insurance (2011–2020) — $5M penalty. Redress to ~35,000 consumers, including
        ~1,000 whose vehicles were repossessed. (CFPB; Reuters; American Banker, July 2024.)
      - 2015 CFPB/DOJ action ($18M): redress to harmed Black and Hispanic borrowers for
        disparate auto-loan dealer-markup pricing. (CFPB/DOJ, 2015.)
      - 2015 CFPB action ($3M consumer redress + $0.5M penalty): illegal credit-card
        add-on product practices. (CFPB, 2015.)
      Pending (allegation, not adjudicated): HoldCo Asset Management, an activist investor,
      sued Fifth Third and Comerica alleging breach of fiduciary duties related to the
      merger, seeking to block the combination. This is a shareholder/M&A dispute about the
      transaction, attributed to the corporate level; it is not a finding against the Bank's
      consumer authority and is recorded only for completeness. Status as of snapshot:
      the merger nonetheless closed 2026-02-02. Verify current status.

8.6 — Trade-secret / confidentiality declarations:
      - Restricted category: model internals/methodology, vendor IP, customer-level data.
      - Source of restriction: trade secret, vendor contract, regulatory/privacy restriction.
      - Auditability mitigation: aggregate disclosure, regulator review, examination.
      - R67 floor: the non-waivable floor (evaluate scope, effect, harm thresholds,
        dependencies, derived outputs, reversibility, expiration, stop capability) is met
        only partially from public sources; model-internal opacity is the principal gap.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): The OCC, Federal Reserve, CFPB, and FDIC; the SEC; external auditors; the courts; the CFPB complaint database.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from multi-regulator banking supervision (incl. the CRA evaluations and the documented CFPB action), SEC disclosure, external audit, the courts, and the public complaint database - a comparatively dense external-oversight environment. (Sources are Fifth Third's public disclosures, the federal banking / consumer-finance framework, and the documented 2024 CFPB settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note consumer-protection oversight depth is sensitive to the federal enforcement posture; the record records the structure while noting that variability.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      UNKNOWN as a declared figure. Reconstructed: an orderly wind-down of a ~$294B insured
      depository is measured in months to years and would proceed through the FDIC
      resolution/receivership framework rather than a self-executed shutdown. A specific
      day-count is not declarable from public sources without inventing one (the framework
      's own caution against a non-credible "30 days" applies).

9.2 — Dismantling process:
      Reconstructed staged shape: (1) supervisory determination / resolution planning;
      (2) FDIC appointed as receiver, deposit franchise transferred or paid out under
      insurance; (3) loan and servicing books sold or wound down; (4) data archived per
      record-retention law; (5) derived outputs (furnished records) corrected/invalidated
      (see §9.5). Living-will/resolution-plan obligations apply to institutions of this size.

9.3 — Entrenchment factors:
      Deposit-base criticality to households and payroll; embeddedness of servicing in
      borrowers' housing and transportation; integration with payment rails and card
      networks; in-progress Comerica integration; furnished records already propagated
      across the consumer-reporting system. These make wind-down materially harder than a
      simple cessation (R61).

9.4 — Data disposition:
      - Personal data: retained per record-retention law during resolution, then dispositioned.
      - Institutional records: archived/transferred to receiver.
      - Derived outputs (furnished tradelines, scores-influencing records): require active
        correction/invalidation downstream (R60, R63, R65).
      - Audit logs: preserved for resolution and litigation.

9.5 — Downstream effect reversibility:
      Furnished records, adverse actions, foreclosure/repossession records, and charge-offs
      have propagated to consumer reporting agencies and onward to other lenders, landlords,
      insurers, and employers. On termination, reversal requires furnisher correction/deletion
      under FCRA and propagation duties (R65) on every system that received the data — a
      partial and contestable mechanism, not an automatic one.

9.6 — Replacement feasibility:
      Deposit and payment functions are replaceable (transfer to an acquirer is the standard
      FDIC mechanism), so core services can continue without destabilization beyond scope.
      The principal residual barrier is downstream record reversibility (§9.5).

9.7 — Reversibility verification:
      Resolution-plan ("living will") submissions for large institutions are a planning
      analog, but no framework-style dismantling rehearsal is publicly evident; the §9.1
      figure is therefore estimated, not verified (R43).
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): The bank persists under its federal charter; changes through merger/acquisition (as it just expanded via Comerica) or, on failure, FDIC resolution/receivership; customer obligations transfer to a successor or the FDIC; no sunset.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The bank does not "end" in the ordinary sense; it persists under its federal charter and would change through merger/acquisition (the recent Comerica expansion) or, on failure, FDIC resolution/receivership, with customer obligations transferring to a successor or the FDIC. (Sources are Fifth Third's public disclosures, the federal banking / consumer-finance framework, and the documented 2024 CFPB settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat acquisition or FDIC resolution as the realistic structural-change levers.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       Office of the Comptroller of the Currency (OCC), which charters and supervises the
       national bank. (Federal Reserve authorizes the holding company; FDIC insures deposits.)

10.2 — Date of current authorization:
       UNKNOWN. ANNOTATION: Fifth Third was founded in 1858 under an Ohio charter and later
       converted to a national-association (OCC) charter; the precise national-charter date
       should be verified against the OCC charter record before this field is set.

10.3 — Authorization expiration date:
       None (national bank charters carry no fixed statutory expiration; the charter
       continues until surrendered, converted, or terminated by the OCC/FDIC). ANNOTATION:
       the framework default R28 ("all authority expires unless renewed") has no direct
       statutory analog; see §10.4 for the renewal-interval anchor. YAML records UNKNOWN
       because the schema admits only a date or UNKNOWN.

10.4 — Renewal interval:
       1 year. ANNOTATION (per bundle §6 / SCBP-09 §V): a national bank charter is perpetual,
       so the most specific recurring re-decision is used — the annual supervisory examination
       cycle and the annual shareholder/board governance cycle. Set to 1 year; never left
       blank. (A 1–2 year interval is also the recommendation for high-impact mechanisms.)

10.5 — Renewal evidence declaration (five domains):
       [ ] Scope integrity   [ ] Harm compliance   [ ] Stop path integrity
       [ ] Dependency and capture   [ ] Reversibility
       ANNOTATION (third-party): not assertable on the authority's behalf. Supervisory
       examination provides a partial external analog across these domains.

10.6 — Necessity-decay acknowledgment (R62):
       [ ] Acknowledged
       ANNOTATION (third-party): not assertable.

10.7 — Aggregate trigger threshold:
       Number of triggers: 50
       Within window of: 90 days
       (Per SCBP-09 §II, the declared non-consenting population (~1,000,000+, §2.3) places the
       authority in the 1,000,000–100,000,000 band: minimum 25, maximum 250 in 90 days. 50 is
       within bounds, toward the low end.)

10.8 — Aggregate threshold justification:
       Contestability: low. 50-in-90-days sits well below the 250 ceiling, giving the exposed
       population meaningful aggregate-review access without inviting adversarial noise.

10.9 — Response time window:
       30 days (SCBP-09 §III default; within the 7–90 day bounds).

10.10 — Response window justification (required if longer than 30 days):
        Not applicable (30 days is the default; no justification required).
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

> *ANNOTATION (third-party): §11 records authority publication commitments. A third party cannot make them; below are observed real-world analogs, with the framework commitments left unmarked.*

```
11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly  [ ] Annually  [ ] Other:
       Observed analog: quarterly/annual SEC filings, call reports, and CRA evaluations are
       public but are not a framework citizen ledger.
       Content commitments — the ledger will include:
       [ ] Operating expenditures (high-level)
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings)
       [ ] Structural dependency status (changes since last ledger)
       [ ] Other (specify):

11.2 — Threshold change log:
       Within ___ days of change (per R08): not committed by a third party. No
       framework-style threshold log exists.

11.3 — Interpretation change log (per R16):
       Not committed by a third party.

11.4 — Renewal process visibility (R37):
       [ ] Committed
       Observed analog: supervisory examination is conducted by independent regulators, but
       its evidence is not generally public.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: enforcement records (CFPB/OCC) are public; this is a registry-side
       commitment the third-party record cannot make on the authority's behalf.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

> *Third-party (`PUBLIC SOURCES ONLY`) record: all five boxes are left unchecked and the corresponding YAML flags are `false`. These are first-person commitments only the authority filing about itself can make.*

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
Submitted by (full name): UNKNOWN — registry custodian / third-party filer
Role / position within or relationship to the authority: Third party (no relationship to
  Fifth Third Bank, N.A.); record produced from public sources by an AI at the custodian's
  direction.
Date: 2026-05-26
Contact for follow-up (email or other): UNKNOWN
```
*Public record shows: "Registered by [third-party filer] — PUBLIC SOURCES ONLY."*

---

## Renewal Log

- v1 — 2026-05-26: Initial third-party record produced from public sources (`produced_by: ai`). Custodian-supplied filing-plan number 0046 applied. Snapshot reflects the post-Comerica-close state (merger closed 2026-02-02). Open items for any authority-filed correction: §10.2 charter date, affected/non-consenting population counts (§2.2–§2.3), §7.3 system specifics, and the per-instrument decomposition flagged at §1.

---

> **PUBLIC SOURCES ONLY** — Produced by a third party from public sources; not confirmed by Fifth Third Bank, N.A. Registration under the Bounded Power Framework is not endorsement, certification, or validation. Passing the SCBP-09 structural floor is not a finding of substantive adequacy; stakeholders may file Challenge-class triggers under SCBP-08.

*Registered under the Bounded Power Framework. mechanism_id: SCBP-REG-0046.*
