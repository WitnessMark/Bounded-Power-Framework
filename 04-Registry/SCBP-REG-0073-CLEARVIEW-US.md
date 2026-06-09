---
mechanism_id: SCBP-REG-0073
mechanism_name: "Clearview AI, Inc. — facial-identification service"
authority_acronym: "Clearview AI"
status: PUBLIC_SOURCES
filed_by: third_party
produced_by: ai
production_continuity: continuous
domain:
  - technology
  - information_governance_infrastructure
  - criminal_justice
authority_classification: both
country: US
region: NY
subregion: not_applicable
primary_postal_code: UNKNOWN
primary_address: "New York, NY (exact street address UNKNOWN from public sources)"
primary_url: "https://www.clearview.ai"
tax_id: UNKNOWN
registered_date: 2026-06-03
snapshot_date: 2026-06-03
last_reviewed_date: 2026-06-03
record_version: v1
authorization_date: UNKNOWN
expiration_date: 2027-06-03
renewal_interval_years: 1
funding_types:
  - private_for_profit
funding_concentration_max_pct: UNKNOWN
affected_party_categories:
  - non_consenting_third_parties
  - general_public
  - criminal_justice_involved
  - regulated_industry
affected_population_estimate: UNKNOWN
non_consenting_population_estimate: UNKNOWN
entity_size: small
geographic_specificity: global
geographic_reach: "Global. The database is built from images that are publicly accessible on the internet worldwide; identification services are supplied principally to government and law-enforcement clients (historically concentrated in the US). Multiple national data-protection regulators have ruled the processing unlawful within their jurisdictions."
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
dependency_count_type1: 1
dependency_count_type2: 2
dependency_count_type3: 1
capture_risk_identified: true
disclosure_completeness_assertion: false
update_obligation_committed: false
discoverability_acknowledged: false
burden_of_proof_acknowledged: false
anti_weaponization_acknowledged: false
---

> **PUBLIC SOURCES ONLY** — This Mechanism Record was produced by a third party from publicly available information and has **not** been confirmed by the authority it describes. Its §12 honesty assertions are left unchecked; gaps are marked `UNKNOWN`.

# Mechanism Record — Clearview AI, Inc. (facial-identification service)

*Scope note: this record treats the authority as one bounded mechanism — the face-identification service, comprising both the image-acquisition pipeline and the biometric matching/return function. These are not split, because they share one coercive ceiling, one harm profile, one non-consenting population, and one dismantling story.*

---

## SECTION 1 — What is this authority?

**1.1 — Mechanism name:** Clearview AI facial-identification service.

**1.2 — Functional description:** The mechanism collects facial images that are publicly accessible on the internet, converts each into a biometric vector, and stores those vectors in a searchable database (the company has publicly described a database in the tens of billions of images). On submission of a probe face image by a client, it returns a ranked set of candidate matches with links to the source images and associated web pages — effectively linking an unknown face to an identity and to other online appearances. It does not itself detain, arrest, fine, or restrict any person; its output is supplied to clients (principally government and law-enforcement agencies) who act on it. The act of indexing a person's face into the searchable database occurs whether or not any client ever queries that person.

**1.3 — Authority classification:** **Both.**
- *Direct* with respect to informational-sovereignty harm: the mechanism directly performs biometric processing on, and indefinitely indexes, individuals who never interact with it. That harm is complete at indexing, independent of any client action.
- *Indirect* with respect to enforcement harm: identification outputs materially shape investigative, locational, and detention decisions made by client agencies.

**1.4 — Domain:** Technology (primary); Data / Information governance infrastructure; Criminal Justice (via clients).

**1.5 — Statutory or constitutional basis:** None identified. The authority operates as a private for-profit corporation under ordinary US corporate law and bilateral client contracts. It holds no public-law authorization for the processing. Multiple data-protection regulators (e.g., authorities in France, Italy, Greece, the UK, Australia, and Canada, per public enforcement records) have found the processing to lack a lawful basis in their jurisdictions. The absence of any authorizing instrument is itself a structural matter, surfaced in §10.

*Rules addressed: R04 (Authority Classification Stability), R58 (Indirect Authority Recognition).*

---

### Evidence Basis — Section 1

```text
Source(s): Clearview AI, a private for-profit facial-identification service that scrapes publicly accessible online images, converts each to a biometric vector, and stores them in a searchable database (the company has claimed 20+ billion, later 50+ billion, images); on a probe image it returns ranked candidate matches with source links; clients are principally government/law-enforcement agencies. It holds no public-law authorization, and multiple data-protection regulators (France CNIL, Italy Garante, UK ICO, the Netherlands AP, plus Australia, Canada, Greece) have found the processing unlawful and fined/ordered it.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Functional description and "both" classification verified against public reporting and the enforcement record; direct as to informational-sovereignty harm (it indexes people who never interact with it - the harm is complete at indexing), indirect as to enforcement harm (its outputs shape client agencies' decisions, R58). (Sources are public reporting, the multi-jurisdiction data-protection enforcement record, and the ACLU/BIPA settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could classify it indirect-only (a vendor); the record keeps "both" because the biometric indexing is itself a direct act on non-consenting persons.
```

---

## SECTION 2 — Who can this authority act upon?

**2.1 — Affected party categories:**
- [x] **Non-consenting third parties:** any person whose face appears in a publicly accessible online image. They do not opt in, are typically unaware of inclusion, and in most jurisdictions have no available removal path.
- [x] **General public:** inclusion requires no relationship with the authority.
- [x] **Criminal-justice-involved individuals:** persons identified, located, or investigated on the basis of a returned match.
- [x] **Regulated industry participants:** the client agencies that query the service experience it as a service relationship, but are not the population it acts *upon* in the framework's sense.

**2.2 — Approximate number of people directly affected:** UNKNOWN as a precise count. The company has publicly claimed a database in the tens of billions of *images*; the number of distinct *persons* represented is not publicly established but plainly exceeds 100,000,000.

**2.3 — Non-consenting population:** UNKNOWN as a precise count; **exceeds 100,000,000** and is the dominant affected population. Substantially all indexed individuals are non-consenting in the framework's sense: they never opted in, most cannot meaningfully exit (no account, no contract, no general removal mechanism), and the "they posted it publicly" premise does not constitute consent to biometric enrolment. Per SCBP-09 §II this population places the mechanism in the top (>100,000,000) aggregate-trigger bracket. The smaller consenting population (contracting client agencies) does not govern the §10.7 bound.

**2.4 — Vulnerable population specifics:**
- [x] Children/minors: images of minors are present in publicly accessible sources and are not excluded by the collection method. Protective measures: none identified from public sources.
- [x] Persons unable to advocate for themselves: individuals are generally unaware of inclusion and so cannot advocate against it. Protective measures: none identified.

*Rules addressed: R14 (Non-Participant Exposure Mapping), R26 (Non-Participant Harm Floor).*

---

### Evidence Basis — Section 2

```text
Source(s): Any person whose face appears in a publicly accessible online image - a non-consenting population exceeding 100,000,000 (likely far more), who never opted in, are typically unaware, and in most jurisdictions have no removal path; the contracting client agencies are not the population it acts upon; the record's estimates.
Claim Type:
[X] Fact
[X] Structural Assessment
[ ] Analytical Judgment
[X] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The affected set is the general online public whose faces are scraped - a non-consenting population well over 100,000,000, placing the mechanism in the top aggregate-trigger bracket; the client agencies are not the population acted upon. The figure anchors the §10.7 threshold range. (Sources are public reporting, the multi-jurisdiction data-protection enforcement record, and the ACLU/BIPA settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note distinct-person counts are not publicly established; the record records the lower bound and the dominant non-consenting character.
```

---

## SECTION 3 — What can it do, and what can it not do?

**3.1 — Geographic reach:** [x] **Global, with acknowledgment of jurisdictional limits.** The collection draws from worldwide public internet sources; service delivery has been concentrated among US government/law-enforcement clients. Several jurisdictions have prohibited the processing within their borders.

**3.2 — Coercive ceiling:** The strongest action the mechanism can take against a person is to **generate and return, on a client's probe image, a ranked set of candidate identity matches with links to source images and associated web pages, drawn from its standing biometric database** — i.e., to attach an identity and an online footprint to an otherwise unidentified face, and to retain that person's biometric vector indefinitely. It **cannot** itself detain, arrest, search, fine, restrict movement, or compel any party; all such consequences occur, if at all, through client agencies acting on the output (see §3.5).

**3.3 — Resource ceiling:** Maximum operating budget: UNKNOWN. Maximum staff (FTE): UNKNOWN (public reporting describes a small headcount). Maximum data systems and data volume: a biometric database the company has publicly described as comprising tens of billions of facial images, hosted on commercial cloud infrastructure (provider UNKNOWN).

**3.4 — Explicit exclusions (what this authority may NOT do):** The authority publishes no self-imposed action or data exclusions identifiable from public sources. The principal limits on its scope are **externally imposed**, not self-committed:
- [x] Action/sales exclusions: under a 2022 US settlement arising from Illinois biometric-privacy litigation, the company is barred from selling its database access to most private entities nationwide and to any entity in Illinois for a defined period (per public settlement records).
- [x] Geographic/data exclusions: several national regulators have ordered cessation of processing and deletion of data on residents within their jurisdictions.
- [x] Other: no self-imposed exclusion on collection scope, retention duration, or source type is identifiable from public sources. The absence of self-imposed exclusions is a finding under R35 (Scope Narrowing Default).

**3.5 — Indirect influence boundaries:** The mechanism's output is a candidate-identity match set with source links. **Who uses it:** government and law-enforcement client agencies. **What decision it shapes:** whether to treat a person as an investigative lead, whom to locate, whom to question, surveil, or detain. The match is an input to those decisions; a false or low-confidence match can therefore propagate into an enforcement action. This indirect channel is the mechanism's substantive coercive pathway and is the primary subject of §4.

**3.6 — Anti-proxy declaration:** No self-imposed anti-proxy commitments are identifiable from public sources. Relevant proxy concern: where direct sale of database access is externally barred (per §3.4), equivalent effects could be reached through restructured offerings (e.g., licensing, "consent-based" rebrandings, or government-only channels). Whether such substitution occurs is UNKNOWN from public sources and is flagged for R66 (Anti-Proxy) / R74 (Proxy Equivalence Expansion) attention.

*Rules addressed: R04, R35, R55, R66, R74. SCBP-09 §VII, §VIII.*

---

### Evidence Basis — Section 3

```text
Source(s): The mechanism's asserted ceiling (collect and biometrically index public facial images without consent; match a probe face to identities and other online appearances; supply identifications to clients) - a quasi-surveillance power asserted by a private actor with no authorizing instrument; the indexing harm is complete regardless of any query; it does not itself detain or arrest (clients act); its only legal bounds are general law and the data-protection regimes that have found it unlawful.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The ceiling is a privately-asserted quasi-surveillance power with no authorizing instrument - non-consensual biometric indexing and identification - bounded only by general law and the data-protection regimes that have found it unlawful. (Sources are public reporting, the multi-jurisdiction data-protection enforcement record, and the ACLU/BIPA settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the lack of any authorizing instrument is itself the central structural feature; the record records it as a power asserted rather than granted.
```

---

## SECTION 4 — What harms can it cause?

**4.1 — Bodily harm threshold:** [x] **Not applicable as a primary (direct) threshold** — the mechanism performs no physical action on persons. A documented **indirect** pathway exists and is recorded under §4.7 / `bodily_harm_indirect`: a false or misapplied match can route into a wrongful stop, arrest, or use of force by a client agency.

**4.2 — Agency impairment threshold:** Threshold: a confirmed instance in which an individual is unable to learn of, access, correct, or compel removal of their biometric record, or in which a returned match impairs their ability to contest an enforcement decision because the matching methodology is non-disclosed. Public sources indicate no general removal or correction mechanism exists for most of the world's population; this threshold is presumptively met for the non-consenting population.

**4.3 — Ecological damage threshold:** [x] Not applicable — justification: the mechanism's operations are limited to data collection, storage, and computation; it exercises no authority over land, emissions, extraction, or ecosystems beyond ordinary commercial datacenter use.
- Irreversible ecological floor (R82): [x] None — basis: the authority has no operational pathway that could authorize, cause, or accumulate toward an irreversible ecological threshold; its function is informational.

**4.4 — Generational binding threshold:** [x] Not applicable — justification: the mechanism does not bind future generations to revisable obligations. Its durability harm is informational persistence, captured under §4.6, not generational obligation.

**4.5 — Communicative suppression threshold:** Threshold: deployment to identify participants in lawful assembly, protest, or journalism — creating a chilling effect on protected expression. Met where the service is used to identify individuals photographed at a lawful gathering. Public reporting indicates such use cases have occurred; specifics per deployment are UNKNOWN.

**4.6 — Informational sovereignty threshold:** Threshold (core harm): indefinite biometric indexing of an identifiable individual without consent and without an available removal path. This condition is the mechanism's standing operating state for its non-consenting population and is presumptively met. (R22.)

**4.7 — Additional harm thresholds:**
- *Category: indirect bodily harm (`bodily_harm_indirect`).* Threshold: a confirmed wrongful stop, arrest, detention, or use of force in which a match returned by the service was a material input. Measurable via documented incidents.
- *Category: extraterritorial unlawful processing.* Threshold: continued indexing or service delivery affecting residents of a jurisdiction whose competent authority has ordered cessation/deletion. Measurable via regulator findings of non-compliance.

**4.8 — Threshold change-log commitment:** [ ] Not committed — third-party record; the authority has made no such commitment identifiable from public sources.

*Rules addressed: R07, R08, R21, R22, R78, R82, R83–R90 (Non-Derogable Rights).*

---

### Evidence Basis — Section 4


      4.9 — Non-derogable rights (R83–R90):
         These rights may not be suspended; no emergency or claimed benefit justifies a violation (R83).
      a) Bodily Integrity (R84):
         [x] Could affect — pathway: direct bodily-harm pathway declared in §4.1; safeguard: independent stop paths declared in §5 — Data-protection regulator order.**; Court injunction.**; Statutory ban / moratorium.**; none may rely on an emergency/necessity exception (R83).
      b) Agency & Cognitive Integrity (R85):
         [x] Could affect — pathway: agency-impairment pathway declared in §4.2; safeguard: independent stop paths declared in §5 — Data-protection regulator order.**; Court injunction.**; Statutory ban / moratorium.**; none may rely on an emergency/necessity exception (R83).
      c) Due Process & Justification (R86):
         [x] Could affect — pathway: deprivation of liberty, property, standing, or essential access via the authority’s decisions; safeguard: independent stop paths declared in §5 — Data-protection regulator order.**; Court injunction.**; Statutory ban / moratorium.**; none may rely on an emergency/necessity exception (R83).
      d) Informational Sovereignty (R87):
         [x] Could affect — pathway: informational-sovereignty pathway declared in §4.6; safeguard: independent stop paths declared in §5 — Data-protection regulator order.**; Court injunction.**; Statutory ban / moratorium.**; none may rely on an emergency/necessity exception (R83).
      e) Communicative Integrity (R88):
         [x] Could affect — pathway: communicative-suppression pathway declared in §4.5; safeguard: independent stop paths declared in §5 — Data-protection regulator order.**; Court injunction.**; Statutory ban / moratorium.**; none may rely on an emergency/necessity exception (R83).
      f) Freedom from Structural Entrapment (R89):
         [x] Could affect — pathway: indefinite retention or classification of individuals with no built-in exit; safeguard: independent stop paths declared in §5 — Data-protection regulator order.**; Court injunction.**; Statutory ban / moratorium.**, plus any removal/expiration process; none may rely on an emergency/necessity exception (R83).
      g) Protection of Future Generations (R90):
         [x] No effect — basis: §4.3 R82 none and no generational binding.

```text
Source(s): AI-reconstructed candidates: informational-sovereignty harm (non-consensual biometric enrolment of the general public, complete at indexing); enforcement harm via clients (misidentification leading to wrongful investigation/detention; chilling of anonymity in public life); and the absence of any removal path in most jurisdictions. The multi-country unlawfulness findings calibrate these.
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Harm thresholds are AI-reconstructed candidates - population-scale non-consensual biometric indexing (the dominant, query-independent harm), enforcement misidentification via clients, and the absence of a removal path - calibrated by the multi-jurisdiction unlawfulness findings. (Sources are public reporting, the multi-jurisdiction data-protection enforcement record, and the ACLU/BIPA settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could weight the enforcement misidentification risk as the most acute individual harm; the record records the population-scale indexing as the dominant, consent-independent harm.
```

---

## SECTION 5 — What stops it?

> All three declared stop paths are **external**. This is structurally necessary here: the non-consenting population never enters any relationship with the authority — no account, no contract, no exit — so no internal, customer, or affected-party stop path exists. Stop capability must therefore be supplied entirely from outside the authority. (See §5.5.)

**STOP PATH 1 — Data-protection regulator order.**
- Who can activate: a competent data-protection / privacy regulator (e.g., a national DPA, or a state attorney general under a biometric-privacy statute).
- Trigger condition: judgment-based finding that the processing lacks a lawful basis; threshold-based where a statute is triggered by defined conduct.
- What "stopped" means: an enforceable order to cease processing of, and delete, the affected biometric data within the jurisdiction.
- Independence justification: the regulator is a public body with no reporting, ownership, or funding relationship to the authority; it has already exercised this power in multiple jurisdictions.
- Post-stop review process and timeline: regulator-defined compliance verification, typically with a fixed deletion/compliance deadline and follow-up audit.

**STOP PATH 2 — Court injunction.**
- Who can activate: a court of competent jurisdiction, on motion of any party with standing (e.g., a class of affected individuals, a civil-liberties organization, or a public prosecutor).
- Trigger condition: both — a legal finding of unlawful processing (judgment) or breach of a statutory threshold.
- What "stopped" means: an injunction halting processing and/or sale, and/or ordering deletion; non-compliance carries contempt exposure.
- Independence justification: the judiciary is structurally independent of the authority and of its client agencies.
- Post-stop review process and timeline: court-supervised compliance, with reporting obligations set by the order.

**STOP PATH 3 — Statutory ban / moratorium.**
- Who can activate: a legislature (national, state, or local) enacting a facial-recognition ban, moratorium, or biometric-privacy statute that removes the legal basis for the processing or for client use of it.
- Trigger condition: legislative enactment.
- What "stopped" means: the processing and/or client procurement becomes unlawful within the jurisdiction; the operating basis lapses.
- Independence justification: the legislature is a separate branch with no relationship to the authority; several jurisdictions have already restricted government use of such tools by statute.
- Post-stop review process and timeline: as defined by the enacting statute and its enforcement provisions.

**5.4 — Penalty for activating stop:** [x] Confirmed — no penalty attaches to a regulator, court, or legislature exercising these powers; activation is part of their ordinary function.

**5.5 — Stop-path independence verification:** [x] **Yes.** All three paths operate without the authority's cooperation: a regulator's deletion order, a court's injunction, and a statutory ban each bind regardless of whether the authority assents. This is essential because the affected (non-consenting) population has **no exit and no internal stop lever** — they hold no account or contract to terminate — so the only available stop capability is external. The corresponding structural weakness: each path is jurisdiction-bounded, while the database and processing are global; a stop in one jurisdiction does not stop the mechanism elsewhere. That gap is a finding for stakeholder attention.

**5.6 — Civic trigger acknowledgment:** [ ] Not acknowledged — third-party record; the authority has made no such acknowledgment identifiable from public sources.

*Rules addressed: R13, R15, R23, R24, R32, R33.*

---

### Evidence Basis — Section 5

```text
Source(s): Data-protection regulators (CNIL EUR 20M plus EUR 5.2M, Garante EUR 20M, ICO ~GBP 7.5M, the Dutch AP EUR 30.5M plus a ban; Australia/Canada/Greece orders); the ACLU/BIPA settlement (May 2022), which permanently bars selling the faceprint database to most US private entities and lets Illinois residents block their data; and the courts (the UK Upper Tribunal ruled in Oct 2025 that Clearview is bound by UK GDPR, rejecting its jurisdictional defense).
Claim Type:
[X] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Stop paths reconstructed from the data-protection regulators, the ACLU/BIPA settlement (the one broadly effective US limit), and the courts (the 2025 UK Upper Tribunal jurisdiction ruling) - but the central structural problem is the absence of any authorizing instrument, so the stops are mostly after-the-fact and unevenly enforced, with Clearview contesting jurisdiction. (Sources are public reporting, the multi-jurisdiction data-protection enforcement record, and the ACLU/BIPA settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the BIPA settlement is the one broadly effective US limit; the record records the regulatory findings as numerous but unevenly enforced.
```

---

## SECTION 6 — What does it depend on?

**6.1 — Type 1 dependencies (operational extensions acting under this authority):**
- Image-acquisition / scraping pipeline operators acting under the authority's direction to collect public images at scale. What they do under this authority: gather the source images that become the database. Contractual relationship: UNKNOWN (may be internal staff or contractors). Compensation structure: [x] Other — UNKNOWN from public sources. *(Count: 1; specifics UNKNOWN.)*

**6.2 — Type 2 dependencies (independent authorities with a structural relationship):**
- *Government / law-enforcement client agencies (downstream):* they depend on the authority's output to identify and locate persons; the authority depends on them as its principal customer base.
- *Data-protection regulators and courts (upstream):* they constrain the authority's lawful operating scope, and have ordered cessation/deletion in several jurisdictions. *(Count: 2 categories.)*

**6.3 — Type 3 dependencies (infrastructure whose failure would compromise stop paths or auditability):**
- Commercial cloud compute/storage infrastructure (provider UNKNOWN). What fails if lost: the matching service and the production of audit logs/records needed to demonstrate compliance with any deletion order — compromising verification of Stop Path 1 and Stop Path 2 outcomes. *(Count: 1.)*

**6.4 — Capture risk identification:** [x] **Yes.** Customer concentration in government/law-enforcement procurement, and dependence on a single category of cloud infrastructure that may not be replaceable within 90 days, each present capture/continuity risk. Funding concentration percentage: UNKNOWN.

**6.5 — Reversibility-affecting dependencies:** The cloud-infrastructure dependency affects reversibility: orderly deletion and proof of deletion depend on the provider's cooperation and export capability. Loss of that cooperation would make verified dismantling (per §9) harder within the declared timeline.

**6.6 — Coordination disclosures:** UNKNOWN from public sources whether the authority coordinates operationally with other identification or surveillance systems such that they function as a single shared authority system (R55, R59). Flagged for attention.

**6.7 — Disclosure completeness assertion:** [ ] Not asserted — third-party record; completeness cannot be asserted on the authority's behalf. Dependency listing is limited to what public sources support.

**6.8 — External authority operationalization (R72):** [x] **None.** The authority does not operationalize an external party's decisions inside its own surface; rather, its *own* outputs are operationalized by external client agencies — that direction is declared in §3.5. R72 is therefore inapplicable in the inbound direction.

*Rules addressed: R03, R12, R39, R50, R55, R59, R61, R64, R72.*

---

### Evidence Basis — Section 6

```text
Source(s): The public availability of scrapeable images; its client contracts (principally government/law-enforcement revenue); its biometric-matching technology; and the practical limits of cross-border enforcement (which it has exploited).
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Dependencies reconstructed structurally: scrapeable public images, government/law-enforcement client revenue, the matching technology, and the gaps in cross-border enforcement it has exploited. (Sources are public reporting, the multi-jurisdiction data-protection enforcement record, and the ACLU/BIPA settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note its viability depends on the continued availability of scrapeable images and on enforcement gaps; the record records both.
```

---

## SECTION 7 — What metrics, signals, and decision inputs shape outcomes?

**7.1 — Declared metrics:**
- *Biometric similarity score* between a probe image and database vectors. Source: the matching model. Role: ranks and returns candidate matches. Publication — Aggregate: N; Individual: N; Methodology: N.
- *Database composition* (which images are ingested). Source: the acquisition pipeline. Role: determines who can be matched. Publication — Aggregate: N (only company claims of total size); Individual: N; Methodology: N.

**7.2 — Indirect signals:** Source-selection choices in the acquisition pipeline (which platforms and sites are scraped, how often) materially shape who is over- or under-represented in the database and therefore who can be identified. Not formally published. UNKNOWN in detail.

**7.3 — Algorithmic decision systems:** [x] **Yes.** The proprietary face-recognition model is the core of the mechanism. Decisions influenced: every candidate match returned. Vendor/source: developed in-house (per company statements). Auditability provisions: limited — the company has publicly cited third-party accuracy benchmarking (e.g., NIST facial-recognition testing) for the algorithm, but the deployed identification pipeline, its real-world error rates, and the database composition are not subject to any independent audit identifiable from public sources. This is an R67 (Minimum Auditability Floor) gap.

**7.4 — Outcome-versus-declaration check:** [ ] Not committed — third-party record; no such process is identifiable from public sources (R79, R80 gap).

*Rules addressed: R58, R67, R79, R80.*

---

### Evidence Basis — Section 7

```text
Source(s): Its own (sparse) disclosures and marketing claims; regulators' published decisions; litigation filings; investigative journalism (the 2020 NYT expose).
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Decision-shaping signals come mostly from regulators' decisions, litigation, and investigative journalism rather than the company - much of what is known is external. (Sources are public reporting, the multi-jurisdiction data-protection enforcement record, and the ACLU/BIPA settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note the company's own disclosures are sparse and self-serving; the record records the external sources as primary.
```

---

## SECTION 8 — How is this authority watched?

**8.1 — Drift monitoring mechanism:** No drift-monitoring mechanism operated by the authority is identifiable from public sources. De facto monitoring is external — by regulators, litigants, and journalists — and is reactive, not systematic.

**8.2 — Capture risk monitoring:** None identifiable from public sources.

**8.3 — Audit interfaces:**
- Published proactively: company claims about database size and accuracy benchmarks.
- Available on request: UNKNOWN; no public audit interface for affected individuals.
- Restricted: the matching algorithm, database composition, and client-use logs are treated as proprietary / confidential.

**8.4 — Adversarial exposure (R81):** An external party without insider access **cannot** fully evaluate the mechanism's scope (database composition), error rates, dependencies, or reversibility from public sources. Scope, harm thresholds, and stop capability are partially observable through regulator findings and litigation records; the core algorithm and data holdings are not. This is an R81 gap.

**8.5 — Known structural failure modes:** False or low-confidence matches propagating into enforcement actions; demographic differential error rates documented in facial-recognition systems generally; over-collection of minors' and bystanders' images; jurisdictional non-compliance where deletion has been ordered. These are observed in this class of system; their specific incidence here is UNKNOWN.

**8.6 — Trade-secret / confidentiality declarations:**
- Restricted category: algorithm internals, database composition, client-use logs.
- Source of restriction: asserted competitive/proprietary interest.
- Auditability mitigation: partial third-party accuracy benchmarking; no independent audit of the deployed pipeline or data holdings.
- R67 commitment: none identifiable. The minimum auditability floor is **not demonstrably met** from public sources — itself a structural finding.

*Rules addressed: R38, R40, R41, R42, R44, R50, R67, R81.*

---

### Evidence Basis — Section 8

```text
Source(s): Data-protection regulators worldwide; the courts; the ACLU and privacy organizations (Privacy International, noyb); and investigative journalists.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: Oversight reconstructed from data-protection regulators, the courts, privacy organizations, and journalists - dense in rights-respecting jurisdictions but limited where the company denies jurisdiction. (Sources are public reporting, the multi-jurisdiction data-protection enforcement record, and the ACLU/BIPA settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note oversight effectiveness varies sharply by jurisdiction; the record records that unevenness.
```

---

## SECTION 9 — How does it end?

**9.1 — Estimated dismantling time:** Estimated **90 days** from a termination order to verified cessation and deletion, on the assumption of cloud-provider cooperation for export and verified deletion. This is an estimate only (see §9.7); entrenchment factors in §9.3 could extend it.

**9.2 — Dismantling process:**
- *Week 1:* freeze new image acquisition and halt query processing; notify client agencies that the service is suspended.
- *Months 1–3:* delete biometric vectors and stored source images; instruct downstream clients to purge match results held in their case records (a propagation duty under R65, not enforceable by the authority alone); produce deletion verification logs.
- *Months 3–6 (if needed):* unwind client contracts; complete jurisdiction-by-jurisdiction deletion confirmations; archive only the audit records required to evidence the wind-down.

**9.3 — Entrenchment factors:** Match results already propagated into client agencies' investigative files and decisions cannot be recalled by the authority (R63/R65); global jurisdictional fragmentation means deletion must be verified separately in many forums; dependence on the cloud provider for verified deletion.

**9.4 — Data disposition:**
- Personal data (biometric vectors, source images): deleted.
- Institutional records: retained only as needed to evidence deletion and contractual wind-down.
- Derived outputs (match results held downstream): subject to a propagation/purge request to clients; reversibility outside the authority's control (R63).
- Audit logs: retained per the terminating order.

**9.5 — Downstream effect reversibility:** Identifications already supplied to clients may have shaped arrests, charges, or surveillance decisions. On termination, the only available mechanism is a purge request to clients; the authority cannot itself reverse a downstream enforcement decision already taken. This is a standing R63 reversibility gap.

**9.6 — Replacement feasibility:** The service could be dissolved without destabilizing any function the authority is itself authorized to provide (it holds no public mandate). Client agencies relying on it would lose an investigative input but retain their own lawful identification methods. No structural barrier to dissolution beyond the entrenchment factors above.

**9.7 — Reversibility verification:** [x] **Not yet attempted** — no public rehearsal, simulation, or verification of the dismantling timeline is identifiable. The §9.1 figure is therefore estimated, not verified (R43).

*Rules addressed: R27, R28, R43, R51, R60, R61, R63, R65.*

---

### Evidence Basis — Section 9

```text
Source(s): As a private corporation it persists at will; it would be curtailed by binding enforcement, loss of its client base, or comprehensive biometric-privacy legislation; no sunset, and no authorizing instrument to lapse - its operation is the default unless externally stopped.
Claim Type:
[ ] Fact
[X] Structural Assessment
[X] Analytical Judgment
[ ] Estimate
Basis:
[ ] Observed
[X] Reported
[X] Inferred
Evidence Notes: The mechanism does not "end" in the ordinary sense; with no authorizing instrument to lapse, its operation is the default unless curtailed by binding enforcement, loss of clients, or new legislation. (Sources are public reporting, the multi-jurisdiction data-protection enforcement record, and the ACLU/BIPA settlement, verified against public sources; classification AI-assembled, pending human verification.)
Alternative Interpretation (optional): A reviewer could note that unlike chartered authorities, there is nothing to expire - the structural asymmetry is that stopping it requires affirmative action; the record records this.
```

---

## SECTION 10 — Authorization, renewal, and trigger declarations

**10.1 — Authorizing body:** **None.** No external body authorizes the mechanism. It operates under private incorporation and client contracts. In several jurisdictions, competent regulators have found it operates without lawful basis. The absence of any authorizing body is a structural finding under R28 (Expiration Default) and R57 (Expiration Enforcement).

**10.2 — Date of current authorization:** UNKNOWN (the company was founded c. 2017; no public-law authorization date exists).

**10.3 — Authorization expiration date:** **2027-06-03 — framework-imputed.** The authority declares no expiration. Because R28 makes expiration the default for any authority not affirmatively renewed, this record imputes a sunset one renewal-interval (1 year) from the snapshot date. The date is *not* asserted by the authority; the authority's failure to declare any expiration is itself the finding.

**10.4 — Renewal interval:** **1 year.** Within SCBP-09 §V bounds (1–10 years); the §V recommendation for a high-coercion / novel mechanism is 1–2 years.

**10.5 — Renewal evidence declaration:** [ ] none of the five domains committed — third-party record; the authority has made no renewal-evidence commitments identifiable from public sources. The five domains (scope, harm, stop-path, dependency/capture, reversibility) are listed here as the evidence a compliant renewal would require.

**10.6 — Necessity-decay acknowledgment:** [ ] Not acknowledged — third-party record (R62).

**10.7 — Aggregate trigger threshold:** Number of triggers: **100**. Within window of: **90 days**. This is the floor of the SCBP-09 §II bracket for a non-consenting population exceeding 100,000,000 (range 100–1,000 / 90 days). The floor is declared deliberately, consistent with the framework's bias toward giving the largest, most structurally exposed non-consenting population the most accessible route to aggregate review.

**10.8 — Aggregate threshold justification:** Contestability: **low** — the value sits at the bracket floor, not the ceiling.

**10.9 — Response time window:** **30 days** (SCBP-09 §III default).

**10.10 — Response window justification:** Not applicable — default window declared.

*Rules addressed: R10, R28, R36, R37, R47, R57, R62, R76.*

---

## SECTION 11 — What does this authority commit to publishing?

*Third-party record: the authority has made no publication commitments identifiable from public sources. The boxes below are left unchecked and recorded as gaps.*

**11.1 — Citizen ledger publication:** [ ] None identifiable. (R17 gap.)

**11.2 — Threshold change log:** [ ] None identifiable. (R08 gap.)

**11.3 — Interpretation change log:** [ ] None identifiable. (R16 gap.)

**11.4 — Renewal process visibility:** [ ] Not committed. (R37 gap.)

**11.5 — Stop event log:** Registry-side commitment; recorded here. Public stop events to date are visible through regulator and court records rather than through any authority-maintained log.

*Rules addressed: R08, R16, R17, R37, R38, R75.*

---

## SECTION 12 — Honesty assertions

*Third-party convention: all five boxes are left unchecked and the corresponding YAML flags are `false`. A third party cannot make these first-person commitments on the authority's behalf.*

**12.1 — Disclosure completeness assertion:** [ ] Not asserted.
**12.2 — Update obligation:** [ ] Not committed.
**12.3 — Discoverability acknowledgment:** [ ] Not acknowledged.
**12.4 — Burden of proof acknowledgment:** [ ] Not acknowledged.
**12.5 — Anti-weaponization acknowledgment:** [ ] Not acknowledged.

*Rules addressed: R53, R69, R75.*

---

## SECTION 13 — Submitter

Registered by: third-party filer (AI-produced from public sources). Submitter contact withheld per §13 (registry metadata, not part of the public record).

---

## Renewal Log

- **2026-06-03 — v1, registered.** Initial third-party record produced from public sources (`produced_by: ai`). `status: PUBLIC_SOURCES`, `filed_by: third_party`. Custodian number 0073 assigned from the registry filing plan. Awaiting any authority correction under the authority-after-third-party update path (SCBP-08).

---

> **PUBLIC SOURCES ONLY** — Not confirmed by the authority described. Produced by a third party from public information; gaps marked `UNKNOWN`. Passing the registry's structural floor is not endorsement of substantive adequacy.
