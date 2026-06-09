---
mechanism_id: SCBP-REG-0025
mechanism_name: "KeyCorp (operating as KeyBank, National Association)"
authority_acronym: "KEY"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - finance
authority_classification: both
country: US
region: OH
subregion: Cuyahoga County
primary_postal_code: 44114
primary_address: "Key Tower, 127 Public Square, Cleveland, OH 44114"
primary_url: "https://www.key.com"
tax_id: "UNKNOWN"
registered_date: 2026-05-25
snapshot_date: 2026-05-25
last_reviewed_date: 2026-05-25
record_version: v1
authorization_date: 1994-03-01
expiration_date: UNKNOWN
renewal_interval_years: 2
funding_types:
  - private_for_profit
funding_concentration_max_pct: 15
affected_party_categories:
  - customers
  - general_public
  - regulated_industry
  - non_consenting_third_parties
affected_population_estimate: 3000000
non_consenting_population_estimate: 1500000
entity_size: large
geographic_specificity: multi_state
geographic_reach: "Retail and commercial banking under KeyBank N.A. across 15 U.S. states (Midwest, Northeast, Pacific Northwest, plus Alaska, Colorado, Texas, Utah); corporate and investment banking nationally under the KeyBanc Capital Markets trade name."
aggregate_threshold_count: 25
aggregate_threshold_window_days: 90
aggregate_threshold_contestability: low
response_window_days: 30
harm_categories_declared:
  - agency_impairment
  - informational_sovereignty
  - bodily_harm_indirect
  - chronic_asymmetry
algorithmic_decision_systems_used: true
dependency_count_type1: 4
dependency_count_type2: 6
dependency_count_type3: 3
capture_risk_identified: true
disclosure_completeness_assertion: false
update_obligation_committed: false
discoverability_acknowledged: false
burden_of_proof_acknowledged: false
anti_weaponization_acknowledged: false
---

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by an AI from publicly available information. It has **not** been confirmed by KeyCorp or KeyBank, National Association. Every harm threshold, stop path, dependency, and justification below is a third-party reconstruction, not a commitment made by the authority. Adjudicated facts are stated as facts with their source and proceeding; allegations and pending matters are stated only as allegations with their status.

---

# Bounded Power Framework — Mechanism Record

**Mechanism ID:** SCBP-REG-0025
**Filename:** SCBP-REG-0025-KEY-OH.md

---

## SECTION 1 — What is this authority?

```
1.1 — Mechanism name (the public identifier, not the legal name):

     KeyBank (operated by KeyBank, National Association; principal
     subsidiary of KeyCorp, a bank holding company).

1.2 — Functional description:

     This authority holds and administers deposit accounts, extends
     and services credit (residential mortgages, auto and consumer
     loans, credit cards, student-loan refinancing, small-business
     and commercial loans, commercial leases), processes payments,
     and provides wealth management and corporate/investment banking
     services. In the course of these functions it can, against an
     individual or organization:
       - place holds on, freeze, offset, or close deposit accounts;
       - decline applications for credit, deposit accounts, or
         account features;
       - impose fees (overdraft, non-sufficient-funds, account
         maintenance, late, and similar charges) per its account
         agreements and fee schedules;
       - report account and payment performance (including
         delinquency, charge-off, and default) to the nationwide
         consumer reporting agencies, where it persists and shapes
         third-party decisions for up to seven years under the FCRA;
       - refer defaulted balances to internal or third-party
         collections and pursue civil judgment for deficiency
         balances;
       - initiate foreclosure on real property securing a defaulted
         mortgage, and repossess vehicles or other collateral
         securing a defaulted secured loan, per the loan contract and
         applicable state law;
       - place force-placed (lender-placed) insurance on a mortgaged
         property where the borrower's coverage lapses.
     The strongest actions reach a person's housing (foreclosure),
     transportation and secured property (repossession), access to
     deposited funds (freeze/closure/offset), and access to the
     broader credit system (adverse credit furnishing).

1.3 — Authority classification:
     [X] Direct
     [X] Indirect — describe the form of indirect influence:
         The authority furnishes account and credit-performance data
         to the nationwide consumer reporting agencies; that data is
         operationalized by other lenders, landlords, insurers, and
         employers in their own decisions about the data subject
         (R58). Its underwriting and lending decisions also shape
         third parties' access to housing, vehicles, and business
         capital.
     [ ] Both
     ANNOTATION: The substantive answer is "both" (direct coercive
     acts on customers AND indirect influence through credit
     furnishing and lending allocation); both individual boxes are
     checked and the YAML value is `both`, per the bundle's
     YAML-vs-body rule.

     ANNOTATION (scoping): This record is scoped to KeyCorp acting
     through its principal operating subsidiary KeyBank, N.A., treated
     as one financial-services authority. The holding company
     (KeyCorp) is the chartering/governance layer; the operating bank
     (KeyBank, N.A.) exercises the coercive instruments on customers.
     Where conduct or an order attaches to one legal entity and not
     the other, this record names the specific entity (e.g., the OCC
     order and consumer-law obligations attach to KeyBank, N.A.). The
     KeyBanc Capital Markets broker-dealer activity and the wealth/
     trust businesses are noted but not separately decomposed; a
     full per-line-of-business decomposition (e.g., a separate record
     for the registered broker-dealer regulated by the SEC/FINRA)
     would be a legitimate alternative scoping a maintainer may elect.

1.4 — Domain (select primary; mark others if applicable):
     [X] Economic
     [ ] Government
     [ ] Technology
     [ ] Infrastructure
     [ ] Data / Information
     [ ] Education
     [ ] Healthcare
     [ ] Cultural / Religious
     [ ] Voluntary association
     [X] Other (describe): Finance / regulated depository banking.
     ANNOTATION: The framework's YAML domain vocabulary uses
     `finance`; that is the primary value recorded in the YAML.

1.5 — Statutory or constitutional basis:
     - National Bank Act, 12 U.S.C. §21 et seq. (charter and powers of
       KeyBank, N.A. as a national bank).
     - Bank Holding Company Act of 1956, 12 U.S.C. §1841 et seq.
       (KeyCorp's status as a bank holding company and financial
       holding company).
     - Federal Deposit Insurance Act (FDIC deposit insurance and
       resolution authority over the insured depository institution).
     - Federal consumer financial law administered/enforced across
       these layers, including the Truth in Lending Act, Equal Credit
       Opportunity Act, Fair Credit Reporting Act, Fair Housing Act,
       Real Estate Settlement Procedures Act, Electronic Fund Transfer
       Act, Fair Debt Collection Practices Act (as applicable), the
       Bank Secrecy Act / anti-money-laundering regime, and the
       Consumer Financial Protection Act (Title X, Dodd-Frank).
     - As a public company (NYSE: KEY): the Securities Exchange Act
       and SEC disclosure regime. KeyBanc Capital Markets activity is
       additionally subject to SEC and FINRA broker-dealer regulation.
```

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): KeyCorp FY2025 Form 10-K (BHC under the BHCA; ~$184.4B total assets at 12/31/2025; KeyBank N.A. principal subsidiary; 940 branches + 1,120 ATMs across 15 states; 17,883 employees; Consumer Bank + Commercial Bank; SEC CIK 0000091576; NYSE: KEY); the FCRA (adverse-data reporting).
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description (deposit administration, credit extension/servicing, account holds/closures/offset, fees, FCRA reporting, collections, foreclosure/repossession, force-placed insurance) and the "both" classification verified against the 10-K and the consumer-finance framework; the indirect channel is FCRA reporting that shapes third-party credit/housing/employment decisions for up to seven years. (Sources are the cited FY2025 10-K and the federal banking / consumer-finance regulatory framework (OCC, Federal Reserve, CFPB, FDIC, FCRA), verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify the bank direct-only; the record keeps "both" because its FCRA reporting is operationalized by other decision-makers (R58).
```

---

## SECTION 2 — Who can this authority act upon?

```
2.1 — Affected party categories (select all that apply):
     [X] General public (no opt-in required to be affected) —
         non-customers are affected through credit-report furnishing
         about co-signers and joint parties, fraud/scam exposure on
         the payment networks the bank participates in, and
         community-level effects of lending and branch decisions.
     [ ] Residents of defined geographic area
     [X] Customers / voluntary service users — depositors, borrowers,
         cardholders, wealth and commercial clients.
     [ ] Members (voluntary affiliation)
     [X] Employees / workers — approximately 17,000–18,000 FTE.
     [ ] Students / educational participants
     [ ] Patients / healthcare recipients
     [ ] Regulated industry participants
     [ ] Criminal justice involved individuals
     [ ] Children / minors
     [ ] Vulnerable populations
     [ ] Future generations
     [X] Non-consenting third parties (describe): individuals whose
         personal data the authority held or transmitted but who were
         not the contracting party (e.g., the ~600,000+ KeyBank
         mortgage customers whose data was exposed in the 2022
         vendor (Overby-Seawell) breach); data subjects about whom
         the authority furnishes credit information that follows them
         for up to seven years.

2.2 — Approximate number of people directly affected:
     ASSUMPTION: Several million retail deposit and credit customers
     across 15 states, plus commercial/institutional clients.
     KeyBank does not publish an exact customer count; ~3,000,000 is
     used as an order-of-magnitude estimate consistent with a
     ~$184B-asset regional bank operating ~940 branches. Treat the
     YAML integer as an estimate, not a disclosed figure.

2.3 — Of the affected population, what number/proportion are
      non-consenting:
     ASSUMPTION: ~1,500,000. The non-consenting population, in the
     framework's sense, comprises (a) borrowers about whom the
     authority furnishes credit-performance data to the nationwide
     consumer reporting agencies — furnishing is non-optional while
     the account exists and persists for up to seven years, so the
     "can they meaningfully leave" test is not met for the data's
     downstream use; (b) individuals subject to collections,
     deficiency judgment, foreclosure, or repossession; and (c)
     third parties whose data was exposed without their participation
     (the 2022 vendor breach population). Deposit customers who can
     change banks at low cost are treated as consenting and are not
     counted here.
     ANNOTATION: This estimate drives the §10.7 threshold band. An
     alternative, narrower reading (counting only the documented
     ~600,000+ breach-exposed individuals) would place the population
     in the 100,000–1,000,000 band (threshold range 10–50 in 90
     days). A maintainer should select the band that matches the
     registry's chosen reading of "non-consenting."

2.4 — Vulnerable population specifics:
      [ ] Children (under age of majority)
      [ ] Patients during medical care
      [ ] Detained or confined persons
      [X] Persons in coercive economic relationships (e.g., employees
          where the authority is the employer) — the authority is the
          employer of its workforce, and is the creditor/account
          holder for customers whose wages or benefits are
          direct-deposited with it, which raises exit cost.
      [X] Persons unable to advocate for themselves due to disability,
          incapacity, or circumstance — applies to a subset of
          account holders (e.g., elder customers targeted by scams on
          payment networks; estate/fiduciary accounts).
      ANNOTATION: Protective measures (e.g., elder-fraud programs,
      hardship/forbearance options, fee-waiver policies) exist in
      industry practice and in the authority's published materials;
      their specifics are not independently verified for this record.
```

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): FY2025 10-K (retail and commercial clients across 15 states; ~$147.8B deposits, ~$107.7B loans per recent reporting); the record's affected/non-consenting estimates (~3M / ~1.5M).
Claim Type:
[ ] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set spans deposit and credit customers across 15 states; the ~3M affected / ~1.5M non-consenting figures approximate the customer base and the subset subject to adverse actions (holds, denials, FCRA reporting, foreclosure) plus third parties whose data appears in the bank's reporting. Account-holders contract voluntarily, but adverse FCRA reporting reaches them and others non-consensually. The figure anchors the §10.7 threshold range. (Sources are the cited FY2025 10-K and the federal banking / consumer-finance regulatory framework (OCC, Federal Reserve, CFPB, FDIC, FCRA), verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer with KeyCorp's exact customer count could refine these; the record uses order-of-magnitude estimates pending that figure.
```

---

## SECTION 3 — What can it do, and what can it not do?

```
3.1 — Geographic reach:
      [ ] Single municipality
      [ ] Multi-municipality
      [ ] Single county/parish
      [ ] Multi-county
      [ ] Single state/province
      [X] Multi-state/multi-province (specify): Retail and commercial
          banking under KeyBank, N.A. in 15 U.S. states across the
          Midwest, Northeast, and Pacific Northwest, plus Alaska,
          Colorado, Texas, and Utah. Corporate and investment banking
          is offered nationally under the KeyBanc Capital Markets
          trade name.
      [ ] Single nation
      [ ] Multi-national
      [ ] Global

3.2 — Coercive ceiling:
      The strongest actions available against a person or organization,
      with their governing limits:
      - Foreclosure on real property securing a defaulted mortgage
        (ceiling: loss of the mortgaged property; bounded by the loan
        contract, state foreclosure procedure, and federal servicing
        rules under RESPA/Reg X).
      - Repossession of a vehicle or other collateral securing a
        defaulted secured loan (bounded by UCC Article 9 and state
        law).
      - Freezing, offsetting, or closing a deposit account (bounded by
        the deposit agreement, EFTA/Reg E for electronic transfers,
        and applicable garnishment/exemption law).
      - Adverse credit furnishing to nationwide consumer reporting
        agencies, persisting up to seven years (bounded by the FCRA).
      - Referral to collections and pursuit of civil judgment for
        deficiency balances (bounded by FDCPA where applicable and
        state collection law).
      - Force-placed insurance on a mortgaged property (bounded by
        RESPA servicing rules).
      The authority cannot detain persons, restrict physical movement,
      or impose criminal penalties; its coercion is financial and
      property-based.

3.3 — Resource ceiling:
      Maximum operating budget: ASSUMPTION ~$4.5–5.0 billion annual
        noninterest expense (order of magnitude; exact figure in the
        FY2025 10-K). Consolidated total assets were approximately
        $184.4 billion at December 31, 2025.
      Maximum staff (FTE): ASSUMPTION ~17,000–18,000 (17,333 reported
        for 2023).
      Maximum data systems and data volume: Core deposit and loan
        systems of record, card and payment processing, a consumer
        reporting furnishing pipeline, AML transaction-monitoring
        systems, and wealth/brokerage platforms, holding identifying
        and financial data on millions of individuals and entities.
        Exact volumes are not public.

3.4 — Explicit exclusions — what this authority may NOT do:
      ANNOTATION: In a third-party record these are not voluntary
      commitments by the authority; they are the outer bounds imposed
      by charter and law, recorded from public sources.
      [X] Geographic exclusions: As a U.S. national bank it operates
          under U.S. jurisdiction; it does not exercise sovereign or
          extraterritorial coercive authority.
      [X] Action exclusions: May not detain persons, restrict
          movement, or impose criminal sanctions; may not exceed the
          national-bank lending limit (12 U.S.C. §84) for a single
          borrower; may not engage in activities impermissible for a
          national bank / financial holding company under the BHCA.
      [X] Data exclusions: May not furnish information it knows to be
          inaccurate (FCRA accuracy duties); may not use or share data
          beyond Gramm-Leach-Bliley Act privacy and safeguards limits.
      [X] Procedural exclusions: May not discriminate in credit on a
          prohibited basis (ECOA, Fair Housing Act); subject to UDAAP
          prohibitions (CFPA §1031) and to BSA/AML program
          requirements.
      [ ] Temporal exclusions: None specific (a depository operates
          continuously).
      [X] Other exclusions: Deposit-insurance and capital/liquidity
          rules cap leverage and risk-taking (Basel III capital
          rules; enhanced prudential standards for $100B+ banking
          organizations).

3.5 — Indirect influence boundaries:
      Output 1 — Adverse and routine credit-performance furnishing to
        nationwide consumer reporting agencies. Used by: other
        lenders, landlords, insurers, and some employers. Shapes:
        the data subject's access to credit, housing, insurance
        pricing, and certain employment, for up to seven years.
      Output 2 — Underwriting/credit decisions and risk ratings.
        Used by: the authority itself and, via syndication and loan
        sales, by downstream investors and secondary-market
        purchasers (e.g., GSEs for conforming mortgages). Shapes:
        whether and on what terms a borrower obtains housing,
        vehicles, or business capital.
      Output 3 — Account-closure / de-risking decisions. Used by:
        other financial institutions indirectly (a closure for cause
        can be reported to deposit-account screening systems). Shapes:
        the person's ability to obtain a deposit account elsewhere.

3.6 — Anti-proxy declaration:
      ANNOTATION (third-party reconstruction; not an authority
      commitment): The restricted effect most relevant here is
      prohibited-basis discrimination in credit (ECOA / Fair Housing
      Act). The framework's anti-proxy concern (R66/R74) is whether
      facially neutral variables (geography, neighborhood, product
      channel) reproduce a prohibited disparate effect. Publicly
      filed Home Mortgage Disclosure Act data is the standard
      external instrument for testing this; an advocacy organization
      used that data to allege geographic/racial disparities in
      KeyBank's mortgage lending (see §8.5). The authority has not
      declared which proxy variables it commits not to use.
```

*Rules addressed: R04 (Functional Effect), R35 (Scope Narrowing Default), R55 (Fragmentation), R66 (Anti-Proxy), R74 (Proxy Equivalence Expansion). SCBP-09 §VII (Geographic Specificity), §VIII (Coercive Ceiling Specificity).*

---

### Evidence Basis — Section 3

```text
Source(s): FY2025 10-K and account agreements/fee schedules; the FCRA (7-year adverse-data persistence); state foreclosure/repossession law; force-placed-insurance authority.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Coercive ceiling is economic/contractual: freeze/offset/close accounts, deny credit, impose fees, report adverse data to the nationwide CRAs (persisting up to seven years under the FCRA), pursue collections and deficiency judgments, foreclose on mortgaged real property, repossess collateral, and place force-placed insurance - all per contract and applicable law, not state coercion. (Sources are the cited FY2025 10-K and the federal banking / consumer-finance regulatory framework (OCC, Federal Reserve, CFPB, FDIC, FCRA), verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could rank foreclosure and FCRA reporting as the heaviest practical levers (loss of home; durable credit damage); the record records both.
```

---

## SECTION 4 — What harms can it cause?

ANNOTATION: All thresholds below are third-party candidate
reconstructions per bundle step 6.5. They are not values the
authority has declared or committed to. They are stated as
measurable conditions so that a maintainer or the authority could
adopt or revise them.

```
4.1 — Bodily harm threshold:
      [X] Not applicable (direct) — justification: The authority's
          actions are financial and property-based; it does not make
          physical contact with persons. An INDIRECT bodily-harm
          pathway is documented in §4.7 (financial-distress and
          foreclosure-linked health effects), recorded in the YAML as
          `bodily_harm_indirect`.

4.2 — Agency impairment threshold:
      Candidate threshold: In any rolling 90-day period, (a) a
      furnishing-accuracy dispute rate, or (b) a rate of account
      freezes/closures later reversed as erroneous, that exceeds the
      authority's trailing 12-month median by a defined multiple
      (candidate: 2.0x), triggers a stop review. Rationale: erroneous
      adverse furnishing, wrongful account freezes, and wrongful
      collection directly impair a person's ability to transact,
      access funds, and correct their record.

4.3 — Ecological damage threshold:
      [X] Not applicable (direct) — justification: The authority does
          not directly emit or discharge. ANNOTATION: An indirect
          financed-emissions pathway exists through commercial lending
          to carbon-intensive borrowers; this record does not declare
          a financed-emissions threshold because the authority's
          financed-emissions accounting is not established from public
          sources. A maintainer may add one under §4.7.

4.4 — Generational binding threshold:
      [X] Not applicable — justification: Long-dated obligations
          (e.g., 30-year mortgages) bind the contracting borrower but
          remain revisable by refinancing, sale, prepayment, or
          discharge; they do not bind future generations to
          obligations they cannot revise.

4.5 — Communicative suppression threshold:
      [X] Not applicable — justification: The authority does not
          control a communications channel the public depends on for
          self-protection. Information-handling harms are captured
          under §4.6.

4.6 — Informational sovereignty threshold:
      Candidate threshold: A reportable breach, loss, or unauthorized
      disclosure of customer personal or financial data exceeding a
      defined count (candidate: any incident affecting ≥5,000
      individuals, the threshold at which several breach-notification
      regimes attach) triggers a stop review, as does any furnishing
      of indefinitely retained adverse data beyond the FCRA's
      seven-year limit. Basis: the 2022 vendor (Overby-Seawell)
      incident exposed the data of ~600,000+ KeyBank mortgage
      customers (names, property and mortgage details, partial Social
      Security numbers); a related class action settled for $6 million
      paid by the vendor, with no admission of wrongdoing by the
      vendor or the bank.

4.7 — Additional harm thresholds:
      Category name: Chronic financial asymmetry (fee and
        distress burden).
      Threshold (candidate): The share of total consumer deposit-fee
        revenue (overdraft, NSF, maintenance) borne by accounts in the
        lowest balance decile, measured annually, exceeding a defined
        ceiling (candidate: 40%), triggers a review. Rationale:
        concentration of fee burden on low-balance accounts is a
        measurable chronic-asymmetry signal.
      Category name: Indirect bodily harm (financial-distress
        pathway) — recorded in YAML as `bodily_harm_indirect`.
      Threshold (candidate): A completed-foreclosure rate, or a
        forced-displacement count, exceeding peer-servicer benchmarks
        over a rolling 12 months triggers a review, on the basis that
        foreclosure-linked displacement is associated in the public
        health literature with adverse health outcomes. Stated as an
        indirect pathway, not a claim of direct physical harm.

4.8 — Threshold change-log commitment:
      [ ] Yes — committed
      [ ] Cannot commit — explain:
      ANNOTATION: Not checked. This is a first-person commitment that
      only the authority filing about itself can make; a third-party
      record does not bind the authority. R08 would require such a
      log if the authority adopts these thresholds.

      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect (indirect) — pathway: documented indirect bodily-harm pathway (bodily_harm_indirect, per §4.1/§4.7); safeguard: independent stop paths declared in §5 — Office of the Comptroller of the Currency (OCC); Federal Deposit Insurance Corporation (FDIC); Federal and state judiciary; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Office of the Comptroller of the Currency (OCC); Federal Deposit Insurance Corporation (FDIC); Federal and state judiciary; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Office of the Comptroller of the Currency (OCC); Federal Deposit Insurance Corporation (FDIC); Federal and state judiciary; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Office of the Comptroller of the Currency (OCC); Federal Deposit Insurance Corporation (FDIC); Federal and state judiciary; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] No effect — basis: §4.5 not applicable.
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: generational/entrenchment pathway declared in §4.4 / chronic_asymmetry; safeguard: independent stop paths declared in §5 — Office of the Comptroller of the Currency (OCC); Federal Deposit Insurance Corporation (FDIC); Federal and state judiciary; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 ecological not applicable and §4.4 generational binding not applicable; no irreversible ecological or generational pathway.

```

*Rules addressed: R07 (Pre-Authorization Harm Threshold Requirement), R08 (Threshold Registry and Change Log), R21 (Open Harm Categories), R22 (Informational Sovereignty Constraint).*

---

### Evidence Basis — Section 4

```text
Source(s): Foreclosure-linked health/displacement effects (indirect bodily pathway); FCRA 7-year retention and reporting accuracy; the 2022 Overby-Seawell vendor data breach (exposed personal data incl. SSNs; a related class action settled for $6M paid by the vendor, no admission); CFPB / FDCPA fee and collection rules.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates - bodily (indirect: foreclosure-linked displacement/health effects), agency impairment (account closures/credit denials without an accessible cure path), and informational sovereignty (a reportable data breach - the 2022 Overby-Seawell vendor incident is the documented example - or adverse data retained beyond the FCRA's seven-year limit). A financed-emissions ecological pathway exists via commercial lending but is not established as a threshold from public data. (Sources are the cited FY2025 10-K and the federal banking / consumer-finance regulatory framework (OCC, Federal Reserve, CFPB, FDIC, FCRA), verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat the vendor breach as the vendor's liability (the $6M settlement was vendor-paid); the record records it as a dependency-borne informational-sovereignty exposure.
```

---

## SECTION 5 — What stops it?

ANNOTATION: Stop paths below are reconstructed from the public
regulatory and legal structure. Unlike many authorities, a national
bank sits within several genuinely independent stop structures; the
reconstruction here is comparatively strong.

```
STOP PATH 1 — Office of the Comptroller of the Currency (OCC)
  Who can activate it: The OCC, the chartering and primary federal
    supervisor of KeyBank, N.A. Activation does not require the bank's
    cooperation.
  Trigger condition: Both — supervisory findings (judgment-based) and
    defined violations of law or unsafe-or-unsound practice
    (condition-based).
  What "stopped" means specifically: The OCC may issue a cease-and-
    desist order halting a practice, impose civil money penalties,
    restrict activities or growth, remove institution-affiliated
    parties, and in the limit appoint a receiver / move to revoke the
    charter — ending the authority.
  Independence justification: The OCC is a bureau of the U.S. Treasury,
    funded by assessments across all national banks, and is
    structurally outside the authority's control.
  Post-stop review process and timeline: Enforcement actions are
    public; compliance is supervised to termination. (Historical
    example: in 2005 KeyBank, N.A. consented to an OCC order to improve
    Bank Secrecy Act / anti-money-laundering controls; no fine was
    imposed; the order was later terminated.)

STOP PATH 2 — Federal Deposit Insurance Corporation (FDIC)
  Who can activate it: The FDIC, as insurer of the depository
    institution and resolution authority.
  Trigger condition: Condition-based — critical undercapitalization,
    insolvency, or failure triggers resolution.
  What "stopped" means specifically: Placement of the insured bank
    into FDIC receivership; the franchise is sold, transferred, or
    wound down and the legal entity ceases to operate.
  Independence justification: The FDIC is an independent federal
    agency funded by the Deposit Insurance Fund, outside the
    authority's control.
  Post-stop review process and timeline: Resolution under the Federal
    Deposit Insurance Act; insured deposits are typically made
    available within days, with full wind-down over a longer period.

STOP PATH 3 — Federal and state judiciary
  Who can activate it: Any party with standing — federal/state
    regulators, the U.S. Department of Justice, state attorneys
    general, or private plaintiffs (including class actions).
  Trigger condition: Both — a justiciable claim of unlawful conduct.
  What "stopped" means specifically: A court may enjoin a specific
    practice, order restitution, or compel changes; injunctions halt
    the contested conduct regardless of the authority's cooperation.
  Independence justification: The judiciary is constitutionally
    independent of the authority. (Example: the consolidated
    multidistrict litigation over the 2022 vendor data breach, and
    consumer class actions, proceeded through the federal courts.)
  Post-stop review process and timeline: Ordinary litigation timeline;
    consent decrees and settlements are court-supervised.

STOP PATH 4 (additional) — Board of Governors of the Federal Reserve
  and the CFPB
  The Federal Reserve supervises KeyCorp as a bank holding company and
  can restrict the holding company's activities, dividends, and
  acquisitions; the CFPB has supervisory and enforcement authority over
  the bank for federal consumer financial law (institutions above $10B
  in assets). ANNOTATION: The CFPB's practical enforcement capacity was
  materially reduced during 2025 (reported staff reductions and
  transfer of pending litigation to the DOJ); this affects the
  real-world strength of this particular path, though the statutory
  authority remains.

5.4 — Penalty for activating stop:
      [ ] Confirmed — no penalty applies
      [ ] Exception claimed
      ANNOTATION: Not checked (third-party record). As a matter of
      external law, no penalty attaches to a regulator, court, or
      good-faith complainant for activating these paths; consumer
      and whistleblower anti-retaliation protections apply.

5.5 — Stop-path independence verification:
      [X] Yes — explain how: Paths 1–4 are operated by the OCC, FDIC,
          Federal Reserve, CFPB, and the courts, each of which can act
          without the authority's cooperation. No single path depends
          on the authority's internal sign-off.
      [ ] No
      ANNOTATION recorded as an observation, not an authority
      assertion.

5.6 — Civic trigger acknowledgment:
      [ ] Acknowledged
      ANNOTATION: Not checked — a third party cannot make this
      acknowledgment for the authority.
```

*Rules addressed: R13 (Unplug-Ability), R15 (Stop Friction Prohibition), R23 (Tripwire Protocol), R24 (Redundant Stop Activation), R32 (Independent Stop Authority), R33 (No Penalty for Good-Faith Challenge).*

---

### Evidence Basis — Section 5

```text
Source(s): The Office of the Comptroller of the Currency (KeyBank N.A.'s primary regulator); the Federal Reserve (BHC supervision); the CFPB (consumer-financial protection; FCRA/FDCPA/UDAAP); the FDIC (deposit insurance); the courts; SEC reporting; shareholders.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the federal banking regulators (OCC, Federal Reserve, CFPB, FDIC), the courts, SEC oversight, and shareholder governance, all external to the bank; consumer-finance statutes (FCRA, FDCPA, RESPA) provide individual remedies. (Sources are the cited FY2025 10-K and the federal banking / consumer-finance regulatory framework (OCC, Federal Reserve, CFPB, FDIC, FCRA), verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note regulatory intensity varies with the political environment (e.g., CFPB enforcement posture); the record records the regulators as available stops.
```

---

## SECTION 6 — What does it depend on?

```
6.1 — Type 1 dependencies (operational extensions acting under this
      authority):
      1. Third-party / sub-servicers and collection agencies acting on
         the authority's loans. Compensation: [ ] Other — UNKNOWN
         (varies by contract; not public). Their actions (collection
         contact, default servicing) are operationalized as the
         authority's own.
      2. Insurance-tracking / force-placed-insurance vendor (the 2022
         breach involved such a vendor, Overby-Seawell). Compensation:
         UNKNOWN. Its coverage-lapse determinations drive force-placed
         insurance billed to borrowers.
      3. Card and payment processors / network participation
         (including the bank-owned P2P network operator for Zelle,
         Early Warning Services). Compensation: UNKNOWN. Payment
         authorization and fraud-scoring outputs are operationalized
         as the authority's transaction decisions.
      4. Core banking and credit-decisioning technology providers and
         models. Compensation: UNKNOWN (license/service contracts).
      ANNOTATION: Specific vendor names, percentages, and revenue-share
      vs. flat-fee structures are not established from public sources;
      §6.1 compensation is therefore UNKNOWN. Per SCBP-09 §IX-A, an
      authority self-filing would be required to specify these.

6.2 — Type 2 dependencies (independent authorities with a structural
      relationship):
      1. Office of the Comptroller of the Currency — chartering/primary
         supervisor (upstream).
      2. Federal Reserve — holding-company supervisor (upstream).
      3. FDIC — deposit insurer / resolution authority (upstream).
      4. CFPB — consumer-financial-law supervisor (upstream).
      5. Nationwide consumer reporting agencies (the three major U.S.
         credit bureaus) — the authority both supplies data to and
         purchases data from them (bidirectional).
      6. Secondary-market purchasers / GSEs (e.g., for conforming
         mortgages) and Federal Home Loan Bank funding (downstream and
         funding relationships).

6.3 — Type 3 dependencies (infrastructure whose failure would
      compromise stop paths or auditability):
      1. Core systems of record (deposit and loan ledgers). If
         unavailable or corrupted, the authority cannot demonstrate
         compliance or reconstruct records for audit — compromising
         regulatory and judicial stop paths that rely on its books.
      2. National payment rails (Fedwire, ACH, card networks, FedNow).
         Failure would impair the ability to freeze, reverse, or
         trace transactions under a stop order.
      3. Books-and-records / regulatory-reporting systems (call
         reports, HMDA, audit logs). Failure degrades the public and
         supervisory auditability that R67/R81 require.

6.4 — Capture risk identification:
      [ ] No
      [X] Yes — identify and describe the structural risk:
          - Scotiabank (The Bank of Nova Scotia) completed a strategic
            minority investment in December 2024 and holds
            approximately 14.9% of KeyCorp's common stock — the single
            largest equity holder — with the right to designate two
            directors and a standstill keeping its stake below 20% for
            at least five years. This is a concentration of ownership
            and board influence to disclose (below the §6.4 33%
            funding test, but structurally significant).
          - Critical technology and core-systems vendors (§6.3,
            item 1) cannot plausibly be replaced within 90 days.
          ANNOTATION: Deposit funding, the dominant funding source, is
          broadly distributed across customers and is not a single
          concentrated source; `funding_concentration_max_pct` (15)
          reflects the largest single equity holder, not deposits.

6.5 — Reversibility-affecting dependencies:
      Core-systems and payment-rail dependencies (§6.3) and the
      secondary-market/servicing relationships (§6.2) lengthen any
      orderly wind-down; loans and servicing rights must be
      transferred, not merely switched off (see §9).

6.6 — Coordination disclosures:
      The authority participates in shared payment and fraud-data
      infrastructure (e.g., the bank-owned operator of the Zelle
      network and deposit-account screening systems). Such
      consortium participation is a coordination disclosure under
      R55/R59 but does not, on public information, function as a
      single shared authority displacing the bank's own decisions.

6.7 — Disclosure completeness assertion:
      [ ] Asserted
      ANNOTATION: Not asserted — third-party record; the dependency
      list is reconstructed from public sources and is not
      represented as complete.

6.8 — External authority operationalization (R72):
      - External authority: Nationwide consumer reporting agencies /
        third-party credit-score providers. What they decide: the
        score and report content used in underwriting. How
        operationalized: incorporated into credit decisions the
        customer experiences as "the bank's decision." Can the
        affected party distinguish? Often not without an adverse-action
        notice.
      - External authority: Insurance-tracking vendor. What they
        decide: whether a borrower's hazard coverage has lapsed. How
        operationalized: triggers force-placed insurance billed by the
        bank. Distinguishable? Generally not by the borrower.
      - External authority: Payment-network fraud-scoring. What they
        decide: a transaction's fraud risk. How operationalized:
        holds/declines applied by the bank. Distinguishable? No.
```

*Rules addressed: R03 (Institutional Capture Prohibition), R12 (Dependency and Capture Review), R39 (Structural Dependency Disclosure), R50 (Capture Risk Monitoring), R55 (Fragmentation), R59 (Functional Continuity), R61 (Anti-Entrenchment), R64 (External Circumvention), R72 (External System Equivalence).*

---

### Evidence Basis — Section 6

```text
Source(s): Depositors and capital markets (funding); the Federal Reserve / payment systems and the nationwide CRAs (operational infrastructure); the OCC/Fed charter and license to operate; third-party vendors (e.g., the 2022 breach vendor).
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: deposit funding and capital markets, the federal charter and deposit-insurance license, payment and credit-reporting infrastructure, and third-party vendors (a documented data-handling risk surface). (Sources are the cited FY2025 10-K and the federal banking / consumer-finance regulatory framework (OCC, Federal Reserve, CFPB, FDIC, FCRA), verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat the CRAs as a downstream channel rather than a dependency; the record records the bank both as a furnisher to and a user of the CRA system.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

```
7.1 — Declared metrics:
      (Reconstructed; publication status reflects general industry
      practice, not a verified per-metric disclosure.)
      - Credit scores / bureau data — source: external CRAs; role:
        underwriting and pricing. Aggregate pub: N · Individual pub: N
        · Methodology pub: N.
      - Internal risk ratings / probability-of-default models —
        source: internal; role: credit approval, reserves, pricing.
        Aggregate: N · Individual: N · Methodology: N.
      - Fraud / AML transaction-monitoring scores — source:
        internal/vendor; role: holds, closures, SARs. Aggregate: N ·
        Individual: N · Methodology: N.
      - Overdraft / deposit-behavior signals — source: internal; role:
        fee assessment, account actions. Aggregate: partial ·
        Individual: N · Methodology: N.
      - HMDA mortgage data — source: internal, filed publicly; role:
        fair-lending analysis. Aggregate: Y · Individual: Y
        (loan-level public) · Methodology: partial.
      ANNOTATION: Per SCBP-09 §IX-C, the Aggregate-N + Methodology-N
      combinations above are R67 auditability flags; any
      outcome-material metric that is N/N/N is a presumptive R79
      concern. HMDA is the principal externally auditable input.

7.2 — Indirect signals:
      Branch and lending footprint decisions, marketing/targeting, and
      de-risking/account-closure practices influence who is served and
      on what terms without appearing as a formal published metric.

7.3 — Algorithmic decision systems:
      [X] Yes — name the system, describe what decisions it
          influences, identify the vendor/source, and describe
          auditability provisions: Automated underwriting/credit
          scoring, fraud detection, and AML transaction monitoring
          materially influence credit, payment, and account-action
          decisions. Vendors/models are partly internal and partly
          third-party; specifics and auditability provisions are not
          public. (YAML: `algorithmic_decision_systems_used: true`.)
      [ ] No

7.4 — Outcome-versus-declaration check:
      [ ] Committed — describe process:
      [ ] Cannot commit
      ANNOTATION: Not checked — third-party record. R79/R80 would
      require the authority to maintain such a process.
```

*Rules addressed: R58 (Indirect Authority Recognition), R67 (Minimum Auditability Floor), R79 (Metric Completeness), R80 (Outcome Dominance Principle).*

---

### Evidence Basis — Section 7

```text
Source(s): SEC filings (10-K/10-Q; capital ratios, loan/deposit data); regulatory call reports; the CFPB complaint database; fee schedules and account agreements; FCRA furnishing data.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals are the audited financials and capital ratios, regulatory call reports, the public CFPB complaint database, and the bank's credit and fee decisions; the underwriting/scoring models themselves are proprietary and not public. (Sources are the cited FY2025 10-K and the federal banking / consumer-finance regulatory framework (OCC, Federal Reserve, CFPB, FDIC, FCRA), verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note that proprietary underwriting models limit external visibility into individual credit decisions; the record records the public regulatory/complaint data as the available signal.
```

---

## SECTION 8 — How is this authority watched?

```
8.1 — Drift monitoring mechanism:
      External: continuous/cyclical supervision by the OCC and Federal
      Reserve, periodic CFPB examination, annual supervisory stress
      tests (CCAR/DFAST) for $100B+ banking organizations, Community
      Reinvestment Act examinations, and SEC periodic disclosure
      (10-K/10-Q/8-K). Operated by external regulators on defined
      cycles. Internal drift monitoring exists but is not independently
      verified here.

8.2 — Capture risk monitoring:
      Ownership concentration is observable through SEC beneficial-
      ownership filings (the Scotiabank stake; §6.4). Affiliate-
      transaction limits (Regulation W) constrain dealings with
      affiliates. Vendor-concentration monitoring is a supervisory
      expectation but not publicly detailed.

8.3 — Audit interfaces:
      - Published proactively: SEC filings; quarterly call reports;
        HMDA loan-level data; CRA performance evaluations; Pillar 3 /
        capital disclosures; resolution-plan public sections.
      - Available on request / to regulators: examination materials,
        model documentation (supervisory, non-public).
      - Restricted: proprietary model internals, vendor IP, customer-
        identifying data (privacy law), SAR/AML filings (legally
        confidential).

8.4 — Adversarial exposure (R81):
      Comparatively high for the publicly mandated dimensions: an
      external analyst can evaluate scope, capital, lending patterns
      (HMDA), and financial condition from public filings — indeed an
      advocacy organization did exactly this to raise the lending
      allegations in §8.5. Gaps: internal model logic, fraud/AML
      thresholds, and vendor arrangements are not externally
      evaluable, an R67 limitation noted in §8.6.

8.5 — Known structural failure modes:
      - Vendor data-security failure: the 2022 Overby-Seawell incident
        exposed ~600,000+ KeyBank mortgage customers' data; resolved by
        a $6 million class-action settlement paid by the vendor, no
        admission of wrongdoing (adjudicated as a settlement).
      - Fair-lending / community-reinvestment dispute (ALLEGATION,
        not an adjudicated finding): In late 2022 the National
        Community Reinvestment Coalition, an advocacy group, published
        a report alleging that KeyBank's mortgage lending to Black
        borrowers was low relative to peers and that the bank had not
        fulfilled a 2016 community-benefits plan tied to its First
        Niagara acquisition; the group asked the OCC and Federal
        Reserve to investigate alleged redlining and to downgrade the
        bank's CRA rating. KeyBank denied discriminating on the basis
        of race, commissioned an independent third-party review, and
        in April 2024 entered a collaborative agreement with the
        coalition that included a $25 million pledge. No regulatory
        redlining finding, consent order, or civil penalty against
        KeyBank arising from these allegations is established in public
        sources as of this record's date.
      - Historical BSA/AML control deficiency: a 2005 OCC consent order
        (adjudicated; consented; no fine) required improvements; later
        terminated.

8.6 — Trade-secret / confidentiality declarations:
      - Restricted category: credit/fraud/AML model internals; vendor
        IP; customer-identifying and SAR data.
      - Source of restriction: competitive harm (models), vendor
        contract (vendor IP), regulatory/statutory restriction
        (privacy, SAR confidentiality).
      - Auditability mitigation: aggregate public disclosures (HMDA,
        call reports, SEC filings), supervisory review of models.
      - R67 commitment: ANNOTATION — a third party cannot make the
        R67 floor commitment; the public-disclosure regime supplies a
        partial floor, but model-internal opacity is an open R67
        question a self-filing authority would need to address.
```

*Rules addressed: R38 (Transparency Sufficiency), R40 (Authority Surface Mapping), R41 (Institutional Drift Monitoring), R42 (Structural Failure Documentation), R44 (Independent Audit Capability), R50 (Capture Risk Monitoring), R67 (Minimum Auditability Floor), R81 (Adversarial Exposure Requirement).*

---

### Evidence Basis — Section 8

```text
Source(s): The OCC, Federal Reserve, CFPB, and FDIC (prudential and consumer-protection supervision, incl. CRA performance evaluations); the SEC; external auditors; the courts; the CFPB complaint database.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from multi-regulator banking supervision, SEC disclosure, external audit, the courts, and the public complaint database, a comparatively dense external-oversight environment. (Sources are the cited FY2025 10-K and the federal banking / consumer-finance regulatory framework (OCC, Federal Reserve, CFPB, FDIC, FCRA), verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the depth of consumer-protection oversight (CFPB) is sensitive to the federal enforcement posture; the record records the structure while noting that variability.
```

---

## SECTION 9 — How does it end?

```
9.1 — Estimated dismantling time:
      No single "off switch." Two reconstructed scenarios: (a) FDIC
      resolution of the insured bank can transfer insured deposits to
      an acquirer within days, with full estate wind-down over months
      to years; (b) a voluntary wind-down or franchise sale of a
      ~$184B institution would realistically run 12–36 months given
      loan-portfolio and servicing transfers. Candidate declared
      value: ~730 days (24 months), with the deposit-access function
      preservable in days under (a).

9.2 — Dismantling process:
      Week 1: regulatory determination; if resolution, FDIC appointed
      receiver; insured deposits made available or transferred.
      Months 1–3: freeze new origination; identify acquirers for
      deposit franchise, loan portfolios, and servicing rights.
      Months 3–12: transfer or sell loan books and servicing; novate
      or terminate vendor contracts under their notice terms.
      Months 12–24+: resolve litigation and contingent liabilities;
      archive or destroy data per retention law; reassign or separate
      staff; dissolve the legal entity.

9.3 — Entrenchment factors:
      Systemic interconnectedness via payment rails; reliance of
      communities and commercial borrowers on credit continuity;
      long-tail servicing obligations; the seven-year persistence of
      furnished credit data in third-party systems; capital-markets
      counterparties. These make wind-down a transfer-and-unwind
      problem, not a shutdown (R61).

9.4 — Data disposition:
      - Personal data: retained per legal retention schedules, then
        destroyed; transferred to an acquirer where accounts move.
      - Institutional records: archived under records-retention law.
      - Derived outputs (credit furnishings, scores, classifications):
        require correction/cessation of furnishing on termination
        (R60, R63, R65).
      - Audit logs: preserved for supervisory and litigation needs.

9.5 — Downstream effect reversibility:
      Adverse credit furnishings, foreclosure and judgment records,
      and account-screening entries have propagated to CRAs, courts,
      and screening databases. On termination, the propagation duty
      (R65) would require notice and correction/purge of
      invalidated entries; in practice many records persist for their
      statutory period (e.g., FCRA seven years) absent affirmative
      correction — a reversibility limitation to flag.

9.6 — Replacement feasibility:
      The depository and credit functions are replaceable by other
      institutions and by FDIC resolution mechanics without
      destabilizing the broader system beyond authorized scope, given
      the bank's regional (not G-SIB) scale; the structural barriers
      are transfer logistics and downstream-record correction, not
      irreplaceability.

9.7 — Reversibility verification:
      Large banking organizations file resolution plans ("living
      wills") that are reviewed by the FDIC and Federal Reserve;
      actual dismantling has not been rehearsed in live conditions.
      Per R43, the §9.1 timeline is therefore treated as ESTIMATED,
      not verified.
```

*Rules addressed: R27 (Reversibility), R28 (Expiration Default), R43 (Reversibility Verification), R51 (Institutional Replacement Feasibility), R60 (Derived Authority Inheritance), R61 (Anti-Entrenchment), R63 (Downstream Effect Reversibility), R65 (Propagation Duty Requirement).*

---

### Evidence Basis — Section 9

```text
Source(s): The OCC / Federal Reserve charter (the bank persists under its charter; FDIC resolution/receivership on failure); Ohio corporate law (KeyCorp the holding company); merger/acquisition.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The bank does not "end" in the ordinary sense; it persists under its federal charter and would change only through merger, acquisition, or - on failure - FDIC resolution/receivership; obligations to customers transfer to a successor or the FDIC. (Sources are the cited FY2025 10-K and the federal banking / consumer-finance regulatory framework (OCC, Federal Reserve, CFPB, FDIC, FCRA), verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could treat acquisition or FDIC resolution as the realistic structural-change levers, with customer obligations transferring.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

```
10.1 — Authorizing body:
       Office of the Comptroller of the Currency (charter of KeyBank,
       N.A.); Board of Governors of the Federal Reserve System
       (KeyCorp's bank-holding-company / financial-holding-company
       status).

10.2 — Date of current authorization:
       1994-03-01 (formation of present-day KeyCorp via the
       Society Corporation / Old KeyCorp merger). ANNOTATION: The
       underlying KeyBank, N.A. national-bank charter predates and
       postdates this corporate event; an exact charter-grant date is
       not established here (UNKNOWN).

10.3 — Authorization expiration date:
       UNKNOWN — a national-bank charter and BHC status have no fixed
       statutory expiration. ANNOTATION: Under R28 (Expiration
       Default) and R57 (Expiration Enforcement) the absence of an
       expiration is itself a structural finding; the framework treats
       perpetual authority as non-conforming. The renewal interval in
       §10.4 is a reconstructed proxy.

10.4 — Renewal interval:
       Candidate: 2 years (within the SCBP-09 §V bound of 1–10 years).
       ANNOTATION: There is no statutory renewal; this maps to the
       large-bank supervisory examination cycle (roughly 12–18 months)
       and annual supervisory stress testing. Recorded in YAML as
       `renewal_interval_years: 2`.

10.5 — Renewal evidence declaration:
       [ ] Scope integrity evidence
       [ ] Harm compliance evidence
       [ ] Stop path integrity evidence
       [ ] Dependency and capture evidence
       [ ] Reversibility evidence
       ANNOTATION: Boxes unchecked — these are authority commitments a
       third party cannot make. Much of the underlying evidence
       (capital, lending, condition) is already produced for
       supervisors and, in part, publicly.

10.6 — Necessity-decay acknowledgment:
       [ ] Acknowledged
       ANNOTATION: Not checked (third-party record). R62/R76 would
       apply if the authority self-files.

10.7 — Aggregate trigger threshold:
       Number of triggers: 25
       Within window of: 90 days
       Basis: the §2.3 non-consenting estimate (~1,500,000) places the
       authority in the SCBP-09 §II "1,000,000–100,000,000" band
       (range 25–250 in 90 days). The value is declared at the band
       floor (25), maximizing aggregate-review accessibility for the
       non-consenting population, consistent with SCBP-09 §II's stated
       bias.

10.8 — Aggregate threshold justification:
       Declaring at the floor (rather than the ceiling) keeps aggregate
       review reachable. `aggregate_threshold_contestability` is `low`
       because the value sits at the band floor, not near the ceiling.
       If a maintainer adopts the narrower non-consenting reading in
       §2.3 (~600,000), the band becomes "100,000–1,000,000" and the
       floor becomes 10 in 90 days.

10.9 — Response time window:
       30 days (SCBP-09 §III default; within the 7–90 bound).

10.10 — Response window justification:
       Not applicable — the default (30 days) is used, not a longer
       window.
```

*Rules addressed: R10 (Renewal Decision Rule), R28 (Expiration Default), R36 (Renewal Eligibility Condition), R37 (Renewal Process Independence), R47 (Renewal Evidence Standard), R57 (Expiration Enforcement), R62 (Necessity Decay), R76 (Mandatory Degradation).*

---

## SECTION 11 — What does this authority commit to publishing?

ANNOTATION: §11 records publication commitments. A third-party record
does not bind the authority; boxes are left unchecked. Several listed
items already exist as regulatory disclosures (noted inline).

```
11.1 — Citizen ledger publication:
       Frequency: [ ] Quarterly  [ ] Annually  [ ] Other:
       Content commitments — the ledger will include:
       [ ] Operating expenditures (high-level) — partially public via
           SEC filings.
       [ ] Renewal status
       [ ] Stop events (triggers filed, responses, findings) —
           litigation and public enforcement actions are discoverable.
       [ ] Structural dependency status
       [ ] Other (specify):
       ANNOTATION: Unchecked (third-party record).

11.2 — Threshold change log:
       Commits to publishing all threshold modifications publicly
       within ___ days of change (per R08).
       ANNOTATION: Not committed — third-party record.

11.3 — Interpretation change log:
       ANNOTATION: Not committed — third-party record (R16).

11.4 — Renewal process visibility:
       [ ] Committed
       ANNOTATION: Not checked — third-party record (R37). Supervisory
       review is conducted by independent regulators.

11.5 — Stop event log:
       [ ] Acknowledged
       ANNOTATION: Not checked — third-party record. Public
       enforcement actions and litigation dockets serve as a partial
       external stop-event record.
```

*Rules addressed: R08 (Threshold Registry and Change Log), R16 (Interpretation Change Log), R17 (Citizen Ledger Output), R37 (Renewal Process Independence), R38 (Transparency Sufficiency), R75 (Evidence Integrity Requirement).*

---

## SECTION 12 — Honesty assertions

ANNOTATION: This is a third-party (`PUBLIC SOURCES ONLY`) record. Per
the bundle's third-party convention, all five boxes are left unchecked
and all five YAML flags are `false` — these are first-person
commitments only the authority can make about itself.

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
Submitted by (full name): UNKNOWN (registry custodian to complete)
Role / position within or relationship to the authority: Third party —
  record produced by an AI from public sources at the direction of the
  registry custodian; no relationship to the authority.
Date: 2026-05-25
Contact for follow-up (email or other): UNKNOWN (registry custodian to
  complete)
```

---

*Registered as a third-party Mechanism Record under the Bounded Power Framework. Produced by AI from public sources; not confirmed by the authority described. If KeyCorp / KeyBank, N.A. later files corrections, this record is updated in place per the authority-after-citizen rule (mechanism_id and filename unchanged; `filed_by` → authority; `status` → ACTIVE; banner removed; transition logged).*

---

> **PUBLIC SOURCES ONLY** — Produced by an AI from publicly available information; not confirmed by KeyCorp or KeyBank, National Association. Thresholds, stop paths, and dependencies are third-party reconstructions, not the authority's declarations.
