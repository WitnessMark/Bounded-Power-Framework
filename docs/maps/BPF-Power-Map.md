# BPF Power Map — Preliminary Architectural View

**Non-binding discussion document · 2026-12-29 · No requirements or repository changes.**

## Purpose

Make visible **what a power can do, how large it is, where its boundaries are, how it grows, and how those boundaries are maintained or reduced**.

This map concerns the architecture of SCBP-04, not the operational surface map an individual authority must maintain under 7.4. The latter is evidence about a particular authority; this document explains how to read the requirements governing that evidence. It does not establish new requirements, power categories, quantitative scoring, thresholds, or a new evaluation procedure.

Source baseline: [SCBP-04 Core Requirements](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-04-Core-Requirements.md), v1.0.2 development proposal, 2026-12-26, not in effect or adopted per its header; blob `668d93fce9d07b8bfc7d5aad74afe88f7c99faea`. [BPF Reasoning](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/3-Understand-the-Framework/BPF-Reasoning.md), blob `10de486866ae8f12a868dda18f082701bcf36afa`. The companion foundational, reverse and authority maps establish the traceability context. Numbers below refer to existing SCBP-04 requirements.

All groupings and examples below are preliminary analytical aids, not approved design decisions. The source text and applicable definitions govern. In particular, this is not a compliance determination for a real authority, nor an independent 6.6 protection-preservation certification.

## Navigation

1. [The unit being mapped](#1-the-unit-being-mapped)
2. [The six dimensions of power](#2-the-six-dimensions-of-power)
3. [Structural size beyond the individual power](#3-structural-size-beyond-the-individual-power)
4. [The authorization envelope and actual operation](#4-the-authorization-envelope-and-actual-operation)
5. [Function, harm and applicable protections](#5-function-harm-and-applicable-protections)
6. [Minor power and procedural relief](#6-minor-power-and-procedural-relief)
7. [Lifecycle and loss of authority](#7-lifecycle-and-loss-of-authority)
8. [An example and the evaluation record](#8-an-example-and-the-evaluation-record)
9. [Assessment and questions](#9-assessment-and-questions)

## 1. The unit being mapped

BPF Reasoning begins with keeping power small, rather than assuming that an authorized institution may do anything useful to its mission. SCBP-04 translates that into a specific function with its own authorization, bounds, harm thresholds, stops, term and ending plan (1.1–1.5, 3.A.1).

| Distinction | Architectural significance | Source |
|---|---|---|
| Authority or institution | The holder, capacity and relationship through which power is exercised; identify actual controllers rather than relying on titles. | Definitions; 1.3; 4.1–4.3; 4.7; Authority Map |
| Power | One specific capacity/function with an identifiable boundary. It is the basic unit of authorization, not the institution or program as a whole. | Definitions; 3.A.1 |
| Operation | The particular activity through which a power is exercised. An implicated operation can stop without stopping unrelated powers. | Definitions; 3.C.5 |
| Authorized capacity | What is actually granted, with its exact limitations and term; permission does not prove readiness or compliance. | 3.A.1, 3.A.7, 7.2 |
| Actual capacity and effects | What the holder and its systems can in practice do, including indirect or retained capability, derived effects and dependencies; this is not necessarily all authorized. | 1.3, 3.B.1, 4.1–4.7, 5.4 |
| Combined structure | Coupled powers, mechanisms of coordination, or cross-domain combinations are examined in their own right. Their separate authorization does not renew the individual powers. | 3.B.3–3.B.4 |
| Protective function | A function that prevents, stops or contains harm can itself be a power and must stay bounded. Stopping the harmful power does not create authority for a replacement. | 3.A.5, 3.A.7, 3.A.9, 3.C.5, 3.C.8 |

The individual power is the unit, not necessarily a single person, contract, office, device, algorithm, transaction or line item. Fragmentation and functional continuity matter (4.2). Conversely, ordinary voluntary cooperation or influence is not automatically authority; use the definitions, Causation Ladder and Authority Map.

The Power Map can be used diagnostically for nonadopters; it must preserve the distinction between an evaluation against the framework and an actual binding adoption and lawful authority to act (Force and Status, 5.5, 7.1). Neither the map nor an evaluation grants new authority.

## 2. The six dimensions of power

The founding Reasoning section “Surface Area: Duration, Scope, Reach, Speed, Opacity” identifies five dimensions; SCBP-04 3.B.1 explicitly includes **intensity**, drawing on the framework's wider concern with means, resources and consequences.

These are distinct dimensions, not a composite score. Each is independently bounded by authorization. Growth in just one dimension is growth; a decrease in one cannot itself authorize an increase in another. The following examples are indicators an evaluator might look for, not new metrics or required fields.

| Dimension | What is being bounded? | Example evidence or boundary in a small city |
|---|---|---|
| Scope | What functions, actions, decisions and access restrictions are permitted? | Water treatment rather than policing; explicit limits on changing access eligibility. |
| Duration | How long may the power exist or exercise authority within its grant? | Grant expiry, event activation and authorized time limits. Continuing effects assessed separately. |
| Reach | Who, what assets, territory, systems or downstream parties can be affected? | Served neighborhoods, connected facilities and population; data recipients and external dependencies. |
| Speed | How quickly, frequently or simultaneously can the power act or effects propagate? | Manual versus automated valve or account actions; detection and stop latency compared with operating speed. |
| Intensity | How much force, enforcement or resources can be deployed or controlled? | Volume controlled, budget, equipment, intensity of restrictions; numeric resource caps where applicable. |
| Opacity | How effectively is the existence, boundary, exercise and expansion of the power visible to affected people and independent reviewers? | Public authority record, explanation of criteria, audit access, justified and expiring withholding. Complexity that conceals counts as opacity. |

**Primary sources:** 3.B.1, 3.B.5, 3.B.8–3.B.9, 3.A.7, 7.2, 7.4; Reasoning, “Surface Area,” “Influence, Information, and Necessity,” and “Drift and Compliance.”

**Important boundaries already present in the requirements:**

- A new function, population, territory or system is a new power needing its own authorization (3.B.1), not merely a larger number in an existing record.
- Changed criteria for restricting/removing access change scope. An accumulation of small changes can be growth even without a dramatic single event.
- No implied authority transfers between domains. Efficiency, convenience, urgency, necessity claims or successful past performance do not widen the grant (1.4–1.6, 3.B.1, 3.E.3).
- Uncertainty contracts power; there is no presumption of permission where the requirements demand evidence (1.5, 5.2).
- Faster power needs stronger stop-path capacity, not a relaxed response window (3.C.1, 3.A.7).
- Some details can legitimately be protected; the power's existence and boundaries must remain knowable. Withholding itself exercises authority, with reasons, expiry and independent review (3.B.9).

**Assessment:** This is already a recognizable architectural model. It is distributed across the grant, stop tests, harm records, public ledger and renewal provisions. The opportunity is to see them together without restating them as new rules.

## 3. Structural size beyond the individual power

The dimensions describe a particular power. A second view asks whether that power remains small and independently replaceable within the larger system.

| Structural concern | Existing requirement | Why it matters |
|---|---|---|
| Smallest demonstrated capable unit | 3.A.1, 3.B.2 | Compare feasible smaller units; existing structure and lack of alternative evidence do not justify larger size. |
| Independent redundancy | 3.B.2 | Necessary function remains transferable or independently provided without shared control; existing exception for unavoidable single provider has specific tested-transfer or freely exit-able mutual-aid conditions. |
| Coupling and aggregation | 3.B.3, 4.1–4.3 | Coordination that weakens independent stoppability is growth; alignment/prioritization mechanisms are evaluated separately; cross-domain combination independently reviewed and authorized. Reduced stoppability through aggregation must be rejected. |
| Interfaces and scarcity | 3.B.4 | Explicit narrow interfaces; conservative separately justified limits on structures and direct interfaces; no entrenchment, forced cooperation beyond grants or override of local stops. Raising limits is loosening, with specified re-entry and combined review. |
| Resources | 3.B.5, 3.A.4 | Numeric caps normally bound resources; accumulation beyond them requires automatic narrowing or ending. Existing minor-power exemption is explicit. |
| Capture / conflicts of interest | 3.B.6 | Disclose structural dependency; separate personal financial interests and penalty proceeds as required. |
| Entrenchment | 3.B.7 | Reduce irreplaceability; narrow, divide or transfer within specified window when dependency reaches prohibited condition; no self-created necessity. |
| Cumulative advantage | 3.A.6 | Baselines, warning indicators, corrective action and independent evidence protect people who would stop, challenge, replace, renew or exit a power. |
| Monitoring and drift | 3.B.8, 7.7 | Self-monitoring informs, not authorizes; independent review/tests and defined consequences remain effective. |
| Decline and ending | 3.A.8–3.A.9, 3.E.1–3.E.7 | Renewal requires continued justification and necessary reduction; termination and enduring protections must be planned. |

Electrical analogy: a properly rated individual circuit can still create an unsafe installation if every circuit shares the same inaccessible breaker or a single point of failure. That is why the map needs both the individual rating and a wiring/dependency view. Independent redundancy, limiting the number of interconnections, and avoiding concentrated control can sometimes pull in different directions. 3.A.1 and 3.B.2–3.B.4 explicitly require the authorizing findings to address those concerns together, not solve one at the expense of the others.

**No new limits are proposed.** The independent Dependency Map will examine the links, common control, delegated actions and common-cause failures; this view identifies where they affect the individual power.

## 4. The authorization envelope and actual operation

A useful representation of the existing rules is an **authorization envelope**: the set of applicable bounds for a single power, together with evidence of its operating state. This is an explanatory name rather than a proposed definition.

| Aspect of the envelope | Existing sources |
|---|---|
| One function, holder, affected domain and defined six-dimensional boundary | 3.A.1; 3.B.1 |
| Structural justification, redundancy, coordination, resource and interface limits | 3.A.1; 3.B.2–3.B.5 |
| Harm assessment, independent thresholds, failure-to-protect indicators and cumulative warnings | 3.A.5–3.A.6; 3.A.11–3.A.12 |
| Tested independent stop paths, times to verified cessation, lawful routes and substitutes | 3.A.7; 3.C.1–3.C.8 |
| Applicable Floors, prohibitions and rights; evidence and independence | Part II; 5.1–5.7 |
| Ending, successor readiness and obligations continuing beyond term | 3.A.8–3.A.10; 3.E.1–3.E.7 |
| Term, public records, registry, warning signs | 7.2–7.7 |

A threshold is not permission to act up to it against a Floor or other prohibition. A resource ceiling is not a harm threshold. The end of a term is not proof of actual cessation. These are different kinds of boundaries.

### Changes to evaluate against the envelope

- **Before operation:** demonstrate smallest capable unit, justified bounds, harm assessment, workable and tested protection, actual lawful independent control, ending and remedy arrangements as applicable. Missing prerequisites block authorization under the relevant rules.
- **During operation:** compare actual capability, functions, resources, reach and continuing effects with the grant and independently verifiable evidence. The public 7.4 surface map, ledger and failure record support this comparison. A change affecting safeguards requires the corresponding independent test before changed operation continues (3.A.7, 3.B.8).
- **Expansion:** growth without new authorization is stopped; new function/population/territory/system separately authorized (3.B.1). Threshold loosening requires re-entry (3.A.5); raising structure/interface limits requires the specified re-entry (3.B.4). Clarification is not a route around the grant (4.8, 7.3).
- **Contraction:** warning or failure can require correction, narrowing, pause, stop or ending. Thresholds may be tightened with the recorded justification and impact analysis under 3.A.5; shorter terms under 7.2. Persistent unauthorized growth cannot be excused by benefits.
- **Renewal:** not simply resetting a date. Examine necessity, baseline, dependency, evidence, warning signs, applicable term and whether continued authorization is justified (3.A.6, 3.E.2–3.E.3, 7.2, 7.7).
- **After ending:** independently verify actual cessation and downstream effects; retain surviving obligations, remedies and enduring protections (3.A.8–3.A.10, 3.C.8, 3.E.6–3.E.7).

The author's earlier clarification is retained: “Power that requires action to remain safe is over-sized” in BPF Reasoning concerns unplanned corrective intervention required to compensate for a deficient founding architecture. It is not a prohibition on the intended, planned actions of firefighting, medical care, ordinary maintenance or tested protective mechanisms. This is the author's explanation, not a revision of Reasoning or 04.

## 5. Function, harm and applicable protections

Power size and harm capability are related, but neither establishes the other. Identifying the kind of function helps find applicable rules; it does not assign a moral ranking or excuse other obligations.

| Functional characteristic | Examples of specifically relevant current provisions |
|---|---|
| Force, detention, or bodily intervention | 2.D.1–2.D.3; 3.A.4; 7.2 |
| Allocating or restricting access to essentials or economic resources | 2.B.1–2.B.4; 2.C.3; 3.C.5 |
| Collecting, deriving, retaining or using personal information | 2.D.11–2.D.14; 3.C.2; 4.4–4.6; 7.6 |
| Ecological effects or control of drinking water | 2.A.1 and associated requirements; 2.D.7; 3.D.2 |
| Protective function, including omission or delay | 3.A.5; 3.A.7; 3.C.5; 3.E.7 |
| Coordinating several powers or operating across domains | 3.B.3–3.B.4; 4.1–4.7 |
| Authorization, oversight, checking, monitoring or adjudicating review | 3.A.2–3.A.3; 3.B.8; 3.C.3, 3.C.8; 3.E.5; Authority Map |

This table is a navigation aid, not an exhaustive applicability matrix. A power can occupy several characteristics. None of these labels replaces the Floors, universal constraints, cause and evidence requirements, or the full evaluation.

There are therefore three questions, rather than one general rating:

1. **Who exercises or controls the power, and who can constrain it?** Authority Map.
2. **What is its function, how big is its capacity, and how is it bounded?** Power Map.
3. **What can happen to people and living systems through exercise, error, misuse, failure to protect or propagation?** Harm Map (3.A.5).

A person controlling a small device may have a narrow power with severe foreseeable harm. A citywide administrative function may have large reach, even if a particular effect appears slight. The first must not qualify as low harm merely because the device or unit is small; the second cannot be presumed low harm without evidence of combined, downstream and other effects. Neither size nor severity determines whether a stop trigger actually occurred (3.C.3), and neither can excuse a Floor breach.

## 6. Minor power and procedural relief

### Current architecture — unchanged

3.A.4 makes minor status a **conjunctive eligibility finding**, not solely a size classification or a harm label. Every condition must be demonstrated:

| Current eligibility condition | What kind of question is being asked? |
|---|---|
| No force or confinement against anyone | Mode of exercise |
| No effect lasting beyond 30 days or resisting ordinary reversal | Duration and reversibility of effects (not the grant's term) |
| Low-cost substitute or only allocation of a voluntarily provided institutional benefit | Exit, dependency and function |
| Annual spending below the same institution-independent limit; powers serving one function counted together | Resource size and anti-fragmentation |
| No confirmed stop, Floor finding, successful review petition or adverse pattern-review decision | Operational and review history |
| Independent, public, evidenced finding that every reasonably foreseeable harm is low, including combined/downstream harm and failure to protect | Harm assessment and independent verification |

Missing, disputed or insufficient evidence of the required finding does not qualify. Material change/new evidence requires reassessment; failure of any eligibility condition automatically loses minor status. Continuation under relief is unavailable until ordinary independent authorization where required; no required pause or stop is delayed.

### The current relief and its limits

| Relief for minor powers | Distinction to preserve |
|---|---|
| One authorization may cover all an institution's minor powers | Does not make their functions or specific operational stops indistinguishable. |
| Modified authorizing-body eligibility in 3.A.4 (lot or election from affected people, exclusions, independent appeal) | Other 3.A.2 conditions still apply. |
| Standard short-form harm assessment | The substantive low-harm finding remains independently evidenced. |
| No 3.B.5 numeric resource cap or 3.A.7 exit rehearsal duty | Annual spending criterion still applies; stop-path definition/testing remains required. |
| Up to five-year terms, including first authorization | Specific existing exception to ordinary new-power term restrictions. |
| Deletion may be recorded by schedule (7.6) | Not a general exemption from deletion duties. |

The Floors, stop paths, Parts III-C, IV and V remain applicable in full. Remedy readiness is governed separately by 3.A.10: independent process and financial assurance proportionate to the harm; more than one independent remedy route for serious-harm capability, and unknown serious-harm capability treated as serious for this purpose. Minor power receives the particular simplified remedy arrangement only with the specified independent finding of no serious-harm capability, a named independent complaint route able to require correction/compensation and adequate ordinary liability insurance; otherwise full duties apply.

7.2 likewise determines term by separate conditions: an absolute ten-year maximum; two years for force/confinement, irreversible or hard-to-reverse effects, broad reach, new/untested powers or significant uncertainty (first grants count as new except minor; unclear conditions treated conservatively); otherwise five years unless a second independent body confirms a longer term within ten years carries no greater risk. It provides the explicit minor exception and refers emergency powers to 1.6 (90-day maximum, at most two successively shorter continuations through re-entry, then ordinary authorization). No term extends in its course. The authorizing body must reassess a material change in evidence affecting the shorter-term conditions before operation continues; if the shorter maximum applies, count it from the start of the current term.

### Assessment — the unresolved classification issue

The author has told us minor power predates the low-harm concept and was never fully resolved. The architectural finding is that the present minor-power rule blends structural constraint, harm capability, substitutability, track record, independent evidence and administrative relief.

This does not establish that the present criteria are wrong. They may be a defensible conservative gate. But questions about size, harm, proof and relief should be mapped distinctly so we can inspect why each exemption depends on each condition. For example, is the justification for simplifying a form the same as for omitting a numeric resource cap or exit rehearsal? They are different kinds of relief.

The current possible harm classifications in 3.A.5 — low, serious, other assessed harm, unresolved — describe individual foreseeable harms, not a global size rating. The existing independent eligibility finding connects them to minor status; do not collapse the two concepts or assign new classes. No recommendation to change the rule is made here.

## 7. Lifecycle and loss of authority

The lifecycle is a separate architectural view in its own right. The Power Map needs these interfaces to avoid confusion between the grant and the actual state of the power.

| Event/condition | What the current framework distinguishes |
|---|---|
| Proposed power | Not authorized simply by need, institutional membership, designation, a successful trial or a safety claim. |
| Authorization / activation | Actual lawful grant and tested readiness, including relevant independent means of stopping and ending (3.A.1, 3.A.7, 3.A.9). |
| Operational | Within grant, thresholds, applicable protections, term and continuing readiness; monitoring never adjusts own limits (3.B.8). |
| Pause | Triggered checking/protection condition; not a verdict; narrow according to 3.C.3 and 3.C.5. |
| Stop | Defined stop occurs or confirmed trigger; no residual authority to resume the stopped scope; re-entry necessary (3.C.2–3.C.3). |
| Narrow | Capacity/operation contracted within authorized boundaries; actual consequences verified where required (3.B.5, 3.B.7, 3.D.4). |
| Expire / end | Power ceases lawfully; independent verification of actual cessation across systems, contractors and derived output (3.C.8, 3.E.1, 3.E.6). |
| Continuing protection/remedy | Distinct surviving obligations and lawfully bounded minimum protective/essential functions; not a continuation of the stopped harmful operation (3.A.8–3.A.10, 3.C.5, 3.E.7). |

Track **three separate facts**: the required consequence, the status of legal/authorized capacity, and the independently verified actual state. Under 3.C.8, missing proof of cessation does not prove operation continues; loss of authorization does not prove cessation. A failed independent control path must be recorded and lawful protective routes used, not invented. The particular obligations, timelines and conditions of 3.C.5, 3.C.8, 5.6–5.7 remain controlling.

The specific 3.C.5 protective-operation provision also qualifies the timing of action on stop signals and crossed thresholds during an active incident for powers stopping imminent bodily harm without force against persons. Its incident-end/72-hour timing, immediate action for bodily harm or other Floor harm caused by the operation itself, and exclusion of operations conducted with or at the direction of powers using force remain applicable. This is not a general emergency exception. The separate Floor-continuity provision requires the smallest separately lawful protective function under independent control and specifies readiness, controller, review and successor time limits.

The future Protective Mechanisms and Lifecycle Maps should detail trigger, detection, activation, response, independent execution, substitutes, verification, actual impact and re-entry. No new lifecycle states or authority are introduced here.

## 8. An example and the evaluation record

### Small-city water service

This is a fictional illustration of separable functions, not proposed government structure or any real evaluation finding.

| Possible power or function | Boundary question | Harm/protection question |
|---|---|---|
| Treat drinking water | What water/process, equipment, chemicals, territory, throughput and operating period? | Unsafe water, failure to protect, ecological impacts; independent thresholds and effective stops. |
| Allocate available supply | For which population and access criteria? What happens during scarcity? | Essential service and agency; impact of denial and unequal treatment. |
| Assess charges | What can be charged, to whom, on what basis and with what consequences? | Economic agency and leverage over essentials; separate power from treating water. |
| Maintain customer data for a specified purpose | Which data, authorized use, recipients, retention and downstream access? | Informational sovereignty, deletion, visibility and propagation. |
| Independently check or stop an implicated operation | What actual lawful control and scope, independent access, resources and substitute are demonstrated? | Stop latency and shared dependencies; independent minimum lawful supply if stopping would itself breach a Floor. |

Combination, shared controls and dependencies could change each of these assessments. Neither sharing an institution nor labeling a function separately establishes actual separability. The point is to see the individual circuits, their shared wiring, their ratings and safeguards, not prescribe where a water service must be divided.

### Connection to the existing Power Evaluation and Witness Report

The author intends to keep the Power Evaluation as **the record** and the Witness Report as an important way to demonstrate value and bring in human evaluators. This architectural map need not become another form. Potential cross-references for analysis of the existing record:

| Question the evaluator must be able to answer | Source of the answer |
|---|---|
| Who holds/controls this particular function, and by what capacity? | Authority Map; definitions; Causation Ladder; actual evidence |
| What current grant, adoption status and six-dimensional limits apply? | Power Map; 3.A.1, 3.B.1, 7.1–7.4 |
| What actual capabilities, surface changes, resource levels and operating effects are evidenced? | Operational surface map/ledger, independent evidence, 3.B.8–3.B.9, 5.1–5.4, 7.4 |
| What shared systems or relationships could defeat separability or independence? | Dependency Map (future); 3.B.2–3.B.7, Part IV |
| What harms and thresholds, including omissions/combined harms, are assessed? | Harm and Protective Mechanisms Maps (future); 3.A.5–3.A.7 |
| What relief, remedies, term and status apply, and on whose evidence? | 3.A.4, 3.A.10, 7.2, 3.C.8, 5.1–5.7 |
| What did a witness actually observe, what remains unknown, and what independently verified consequence followed? | Witness Report, 3.C.3, 3.C.8, 5.1–5.4, 7.5 |

These are candidate lookup relationships, not required evaluation fields, and this exercise does not audit the current form for complete coverage. Reported observations, evaluator findings, authorization decisions and independently verified actual execution remain different things.

## 9. Assessment and questions

### What appears to be working

- BPF already treats the individual power as a bounded function and explicitly identifies six growth dimensions.
- It already distinguishes resource caps, harm thresholds, grant scope, term, structural dependence, stop paths and actual cessation.
- It addresses expansion by gradual accumulation, aggregation, coordination, delegation, functional continuity and retained effects rather than relying on organizational labels.
- It explicitly connects operational speed with stopping capability and independent evidence with authorization and renewal.
- It recognizes the dangers of a power becoming indispensable and requires planning for removal, transfer and lasting remedies.

### What deserves further investigation, before design changes

| Question | Why it matters | Existing trace |
|---|---|---|
| Are the six dimensions consistently observable without false precision? | Some overlap (reach/scope, speed/intensity, opacity/reach); authorization may set distinct, qualitative and quantitative bounds. Do not invent a total score. | 3.B.1, 3.B.9, 7.4 |
| Is the boundary of an individual power consistently identifiable in complex chains? | Over-partitioning creates evasion; over-grouping undermines local stoppability and may obscure specific grants. Test functional continuity and changed systems/populations. | 3.A.1, 3.B.1–3.B.4, 4.1–4.7 |
| Are minor-power criteria and each relief appropriately connected? | The current gate is not just a low-harm determination. Separate administrative simplification from substantive relief; examine its history and justifications. | 3.A.4–3.A.5, 3.A.7, 3.A.10, 3.B.5, 7.2, 7.6 |
| How can evidence establish smallest capable unit without preventing independent redundancy or creating an incumbent advantage? | Requires comparison, interface and dependency evidence, not only organizational charts. | 3.A.1, 3.B.2–3.B.7 |
| Can a human evaluate control beyond an authority's formal boundary? | The existing Causation Ladder discrepancy concerning limb (a) and express minimum-tier wording in SCBP-04 versus SCBP-05 remains an open source-consistency question from the reverse map. It is not resolved by this view. | Definitions, Causation Ladder, SCBP-05, 4.3, 4.7 |
| Are changes, interpretation, actual growth, tighter limits and re-entry distinguishable in practice? | Prevent silent expansion, preserve independently reviewable evidence and keep history intelligible. | 3.A.5, 3.B.1, 3.B.4, 4.8, 7.3 |
| Can loss of control, ending and surviving protection be represented without claiming safety prematurely? | Requires actual cessation and continuing effects to be distinguishable from an order or status. | 3.C.5, 3.C.8, 3.E.6–3.E.7 |
| Can affected people understand what power exists, what stops it and where to go without mastering this whole map? | A complex architecture can still be navigable. Test with human users, rather than count words. | 1.7, 2.C.1–2.C.2, 3.B.9, 7.4 |

### Working conclusion

The existing architecture contains much of the machinery needed to keep power small. Its shape becomes clearer if we distinguish the **holder and relationships**, **the individual power and its permitted envelope**, and **the harm pathways and corresponding protections**.

This is not an argument to delete any protection or to minimize word count. It is an argument for making the relationships visible, then assessing whether the organization makes reliable use possible. The map's headings, envelope representation and example groupings are provisional. This view links major clauses; it does not repeat every rule or certify every protection. The foundational and reverse maps remain the traceability references.

**Next analytical step:** the Harm Map — foreseeable harm, affected parties, direct and combined pathways, omission and downstream consequences, the Floors, classification, uncertainty, and the interfaces to thresholds and remedy. Subsequently test the views together against the anti-evasion and existing SCBP-05/evaluation materials. Keep the question of one unified SCBP-04-Maps document open until the map collection is understood and tested.

No source requirements, existing maps, evaluation forms, or repositories have been changed.
