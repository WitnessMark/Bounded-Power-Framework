# BPF Protective Mechanisms Map — Preliminary Architectural View

**Non-binding discussion document · 2026-12-29 · No requirements or repository changes.**

## Purpose

Make visible **how a protected condition is maintained, how an unsafe condition is detected and interrupted, and how independent evidence shows that the interruption actually worked.**

This is the fifth architectural view after the Authority, Power, Harm, and Dependency and Independence Maps. In this document, "protective mechanism" includes preventive constraints, detection, accessible reporting, independent checking, actuation, verification and fail-safe consequences. It is an explanatory umbrella, not a new SCBP-04 definition, additional power, test protocol or set of obligations.

Source baseline:

| Source | Version / identity and status |
|---|---|
| [BPF Reasoning](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/3-Understand-the-Framework/BPF-Reasoning.md) | Founding, non-binding text; blob `10de486866ae8f12a868dda18f082701bcf36afa` |
| [SCBP-04 Core Requirements](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-04-Core-Requirements.md) | v1.0.2, development proposal, 2026-12-26; blob `668d93fce9d07b8bfc7d5aad74afe88f7c99faea`; not canonical, in effect or adopted per source header |
| [SCBP-05 Testing Protocol](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-05-Testing-Protocol.md) | v1.0.2, proposed guidance for independent review, 2026-12-26; blob `2abd2c9f12f71b904cc9558ec16a6fb45bfe9f9a`; not adopted |

Rule identifiers below refer to the pinned SCBP-04 baseline. SCBP-05 checks and fictional test cases are cited as guidance, not binding text or performed tests. Its own status gives the Core Requirements precedence, and gives SCBP-03's procedure precedence where the manual and testing protocol overlap. The foundational and reverse maps remain the wider traceability references. No source has been changed; no full reconciliation of SCBP-03/05/07 or forms, independent 6.6 check, or real-world protective-path test is claimed.

## Navigation

1. [The protective architecture](#1-the-protective-architecture)
2. [Prevention, limits and detection](#2-prevention-limits-and-detection)
3. [Report, pause, check and stop](#3-report-pause-check-and-stop)
4. [Independent actuation and timing](#4-independent-actuation-and-timing)
5. [Protecting Floors while stopping](#5-protecting-floors-while-stopping)
6. [Verified cessation and protective failure](#6-verified-cessation-and-protective-failure)
7. [Early review, reporting and other protective routes](#7-early-review-reporting-and-other-protective-routes)
8. [Testing and assurance — the SCBP-05 interface](#8-testing-and-assurance--the-scbp-05-interface)
9. [A small-city example and the evaluation record](#9-a-small-city-example-and-the-evaluation-record)
10. [Assessment and questions](#10-assessment-and-questions)

## 1. The protective architecture

BPF Reasoning treats harm and mistakes as ordinary foreseeable outcomes. It prioritizes interruption over explanation, local action over broad intervention, reversibility over compensation, independent stopping over operator goodwill, and lower friction for reporting and stopping than for continued justification. It also rejects dependence on exceptional skill, continuous vigilance or heroic correction.

The author identified nuclear reactor SCRAM as the origin of SCBP-05. Its introduction expressly draws on defense in depth: operating limits, monitoring, rapid shutdown, containment and independent review, testing each protective layer on the assumption another can fail. This is already part of the project; this map does not propose importing a new nuclear standard or treating social rights as physical engineering quantities.

A useful conceptual chain is:

```text
Protected condition and bounded power
        |
Prevention and observably justified limits
        |
Detection and reporting  --  early warning / correction
        |
Trigger recognition       --  automatic stop OR signal / checking
        |
Independent actuation    --  substitute / narrow interruption
        |
Actual effect reduction  --  separate minimum protective function if necessary
        |
Independent verification --  correction, remedy, re-entry or ending as required
```

This is a relationship diagram, not a universal mandatory sequence. Prevention can block a dangerous action before any exposure. An actual defined crossing stops the operation at once, regardless of a person's signal or check. Other rules impose their own outcomes directly. Verification cannot be used to delay required interruption or to restore authorization.

| Architectural layer | Purpose | Primary source |
|---|---|---|
| Prevention by design | Bound the power, prevent uncorrectable effects, avoid reliance on exceptional operators. | 1.1–1.7, Part II, 3.A.1–3.A.7, 3.D.2 |
| Sensing and warning | Detect harm, cumulative effects, structural advantage, expansion, failure to protect, capture or lost safeguards. | 2.D.8, 3.A.5–3.A.6, 3.B.8, 3.C.1 |
| Activation and checking | Make automatic and human-triggered paths usable and independent; confirm only the trigger fact. | 2.C.2, 3.C.2–3.C.3, 3.C.6 |
| Independent control | Make interruption executable without authority cooperation, with substitutes, lawful means and workable dependencies. | 3.A.3, 3.A.7, 3.A.9, 3.B.4, 3.C.1 |
| Scope and continued protection | Stop implicated operation without unnecessarily disabling unrelated powers; preserve separately lawful minimum protection of life/Floors. | 3.C.4–3.C.5, 3.C.7 |
| Verification and corrective outcome | Demonstrate actual cessation and ongoing effects; respond to failed control, recurrence, missed correction or bypass. | 3.C.8, Part III-D, 4.6, 5.5–5.7 |

The Authority Map identifies role and control; the Power Map identifies the grant and affected operation; the Harm Map identifies protected conditions and pathways; the Dependency Map identifies common control and failure paths. All four are inputs to understanding whether a protection works.

**Applicability:** Under Force and Status, adopting authorities are bound by the applicable requirements, with consequences directed at the implicated powers, not automatically the institution or an agent alone. For nonadopters, an evaluation produces a diagnostic finding rather than executing an operative stop. Part II and Parts I/III-C/III-D carry normative force, a claim rather than a grant of power; the testing duties of 3.A.7 expressly carry III-C normative force. The BPF itself does not create lawful authority to compel an outcome.

## 2. Prevention, limits and detection

The Harm Map distinguished the four Floors, harm categories, severity classifications and limits. Protection starts by preserving that distinction: a low reported frequency or small harm magnitude is not permission to violate a Floor; a threshold is not a license to cause prohibited damage.

| Protective boundary | Existing function |
|---|---|
| Floors and express prohibitions | Conditions authority may not defeat regardless of label, benefit, status or urgency (2.1, Part II). The specific rule governs its express conditions, e.g., force, confinement, consent, searches or data. |
| Authorization envelope | Function, six dimensions and resources; unsupported growth, scope ambiguity, expiry and resource excess have specified consequences (1.5, 3.A.1, 3.B.1–3.B.5, 3.E.1). |
| Preemption | Block an action risking an irreversible or materially difficult-to-reverse effect before execution (3.D.2); where stopping cannot prevent irreversible harm or prohibited crossing in time, prevention before operation is required (3.A.7). Preserve the exact narrow containment provisions. |
| Harm assessment and limits | Foreseeable harm from exercise, error, misuse, omission/protective failure, combined or downstream effects; independent classification, limits and stop conditions (3.A.5). |
| Shared ecological boundary | Independently defined, precautionary cumulative thresholds; independent evidence demonstrating no accumulation toward crossing, subject to expressly limited drinking-water transition/survival supply provisions (2.A.1). |
| Early warnings | Observable accumulating-harm/structural-advantage indicators and authorized baselines; independently justified early corrective actions and verified results (3.A.6). |
| Ongoing structural and safeguard monitoring | Detect expansion, capture, drift and reduction of independent audit/stop access; independent review and actual protection tests (3.B.8). |
| Ending and remedy readiness | Demonstrate end/transfer, lawful continuity where necessary, independently accessible remedy and assurance before operation; no reliance on a future promise (3.A.7–3.A.10). |

### What makes a threshold usable

3.A.5 requires each harm threshold to state its observable condition, data source, detection method, independent verification path and cumulative counting window. An authority proposes thresholds and stop conditions; the independent authorizing body sets them after hearing affected people and documents them publicly (7.4). The threshold or stop condition cannot depend on a finding, classification, count or process the authority controls, produces or can delay. A change needs recorded justification and impact analysis; tightening is permitted as specified, loosening only through re-entry. Missing, unjustified thresholds or materially incomplete harm assessment invalidate authorization.

Detection must account for gradual harm, cumulative contributions, non-participants, and the failure to perform a protective function (3.A.5–3.A.6, 3.A.11, 2.A.1). Failure to achieve a desired protective outcome alone is not proof of failure to perform the function. An independent method of verifying material protective failure is required.

Distinguish these different signals:

| Observable condition | Present requirement |
|---|---|
| Early warning condition under 3.A.6 | Begin predefined correction; independently show cause removed or indicator within limit in the correction window. Pause before harm/loss of stoppability if timely correction cannot prevent it. No delay to required pause or stop. |
| Actual crossing of defined threshold or occurrence of defined stop condition | Automatic stop of affected operation under 3.C.2, at once, regardless of report. |
| Report of defined trigger | Immediate pause, then independent fact-check under 3.C.3. |
| Credible serious-harm pathway not covered by an existing condition | Specific 3.C.3 path for independent confirmation of stated facts if true, then independent trigger check; not a requirement for a witness to propose a new numeric limit. |
| Pattern of harm reports | Separate early review route under 3.E.5; preserve reports, do not equate count with harm or stop. |
| Drift, capture, safeguard failure, expiry or violation of other constraints | Apply the exact applicable rule; not every noncompliance is a threshold crossing. |

### Examples of trigger-to-rule links beyond the generic harm threshold

This is a navigation sample, not a complete trigger/Floor-to-rule crosswalk. The full rule, source conditions and Force and Status remain controlling.

| Existing condition | Explicit protective response / source |
|---|---|
| Material scope ambiguity, or independent body misses its decision limit | Pause affected operation until resolved; rising harm uncertainty reduces scope and duration (1.5). |
| Confirmed animal testing | Stop operation; ordinary animal care through separately lawful means. Welfare limits and irreversible ecological thresholds are separate protections (2.A.1). |
| Changed cumulative ecological conditions undermine demonstration of compliance | Reassess and pause implicated operation when compliance cannot be demonstrated; stop on defined crossing (2.A.1). |
| Unjustified recurring ecological damage or failure to demonstrate timely repair | Verified correction reduces contribution; pause before repair/harm limit, stop defined crossing, missed correction ends (2.A.1). |
| Material disparity in treatment | Independent review completed within 90 days under 2.D.10; where disparity is not explained by independent factors, correction within defined window or pause. Disparity review is not a Causation Ladder proxy finding. |
| Growth without new authorization | Stop; a new function, population, territory or system requires distinct authorization (3.B.1). |
| Resources above 3.B.5 cap | Automatic narrowing within cap or ending; retain explicit minor-power exemption. |
| Entrenchment at prohibited condition | Narrow, divide or make transferable within defined window; review decides how, not whether (3.B.7). |
| Metric manipulation, delayed disclosure or restriction of audit access | Pause pending independent review; falling signals with growing activity independently reviewed within 30 days and pause if suppression found (3.B.8). |
| Unauthorized personal-information exposure | Prompt notice and close cause; failure to notify, repeated exposure within 12 months or size above set limit is stop condition; without a set size every exposure is stop condition (3.C.2). |
| Retaliation against reporting, stop, challenge or oversight | Violation requiring narrowing under 3.C.6; bypass of a safeguard invokes 5.7 where established. |
| Same harmful cause recurs after claimed correction (3.D.5 conditions) | Pause affected operation until cause independently shown removed; stop if trigger reached; independent structural review and verified correction. |
| Invalid/current grant absent, expired grant, or authorization lost through stop-path failure | Stop per 5.5, 3.E.1, 3.A.7 as applicable; re-entry only, subject to exact ending and minimum protection rules. |
| Missing required pre-set limit | No action in respect limit governs until it is set; only the 3.C.5 minimum function where applicable (Interpretation). |
| Noncompliance/violation with no other consequence specified | Adopting authority: pause implicated operation until corrected within 5.6 limit; nonadopter corresponding finding (Force and Status). |

A future exhaustive trigger crosswalk should include explicit and default consequences, applicable force, affected operation, evidence, timing, and separate protective exceptions, with a reverse link back to each rule. The table above does not certify completeness.

## 3. Report, pause, check and stop

The current framework has two different immediate interruption paths and a specific additional pathway-signal case. Keeping them distinct is essential.

### A. Actual defined trigger — automatic stop (3.C.2)

If a threshold is crossed or a defined stop condition occurs, the affected operation stops at once whether or not anyone signals. The stopped power has no residual authority to resume; only re-entry can return it, subject to ending and other applicable requirements. A confirmation process for a person's report does not authorize delay in response to an actual crossing.

### B. Human signal reporting a defined trigger (3.C.3)

Anyone positioned to observe a stop condition can signal.

```text
Report of a defined trigger
    -> immediately pause the implicated operation
    -> independent check: did the trigger fact occur?
          -> yes: pause becomes stop
          -> no:  pause ends (false alarm not a breach)
          -> no timely decision: immediate designated substitute
               -> use remaining applicable time, never reset deadline
               -> if neither acts within applicable limits: pause becomes stop
```

The independent check asks whether the fact occurred, not whether the authority is useful, popular, blameworthy or worth preserving. A finding against the signal does not grant authority or cure unrelated violations. Evidence of an actual trigger invokes its automatic consequence whether or not the checker has finished.

### C. Human signal of an uncovered credible serious-harm pathway (3.C.3)

This is not the same as a report of a defined crossing. It takes effect once the checking body confirms **within hours** that the stated facts, if true, describe a pathway to serious harm in the 3.A.5 categories. The affected person need not state those facts in a prescribed form; the checker records them. Independent checking then tests whether the trigger fact occurred. The exact time/substitution and protective timing rules apply.

If neither checking body acts within the applicable limits, a pathway signal takes effect as a pause (while an existing pause becomes stop). Where confirmation cannot be completed before harm becomes unpreventable or irreversible, pause before that point. The elapsed time is not permission to continue until a deadline.

An uncovered pathway is not automatically established by lawful provision of a service to people who choose it; economic cost imposed on a party is not a ground for a signal against a power that exists to stop harm by that party (3.C.3). Preserve these specific signal boundaries without imposing proof, formatting or specialist knowledge on an affected person.

### D. Repeated reports, false alarms and review (2.C.2, 3.C.3, 3.C.6, 3.E.5, 7.5)

- A signal repeating facts already independently checked and found unfounded does not pause again absent new facts; it is retained and considered for review.
- The false alarm itself is not a breach, a basis for punishment, or a grant of authority. Knowingly false statements of fact may be addressed only through ordinary law, never through the stop path/record.
- Repetition is not dismissed as noise; it is evidence, but neither the count nor the same assertion establishes independent corroboration, causation or a pattern of confirmed violations.
- The separate petition and pattern-review routes do not replace stop signals, or delay independently required pause/stop. The pattern review's mere initiation does not itself pause an operation.

The author originally emphasized no burden of self-advocacy. 2.C.2 retains no prescribed formatting, proof, expertise, fee or prior approval for harm reporting; silence, fear, incapacity or exhaustion does not waive a protection. Children must have age/capacity-appropriate means and private independent assistance without the subject's permission or a requirement to confront or leave safe care. Anyone using the protections must be free of retaliation, cost or complexity that defeats them. Actual protected access matters more than an official reporting form.

**Do not require the witness to identify an exact requirement, establish a Causation Ladder tier, prove the ultimate injury, or design the stopping mechanism.** Independent check, adjudication, formal evidence and diagnosis remain different roles.

## 4. Independent actuation and timing

The mechanism cannot be evaluated solely by asking who is named as the stop-holder. The important question is whether a person or body with existing lawful capacity can actually interrupt the operation and the continuing effects in time, without the authority's consent.

| Function in the chain | Existing requirement |
|---|---|
| Detection | Simple observable triggers, coverage of harm pathways, independent source/verification, monitoring near the effect (3.A.5, 3.A.7, 3.C.1). |
| Transmission / signal access | Multiple independent pause paths, low friction, no obstruction or suppression; independent communication channel (2.C.2, 2.D.8, 3.C.1, 3.C.6). |
| Independent checking | Narrow fact-check with predetermined time, substitute and default; independent of supervised power (3.A.3, 3.C.3). |
| Control / actuation | Tested existing lawful means, access, resources, evidence and external holder independent of funding, appointment and removal by authority (3.A.7). |
| Locality | Central, higher or coordinating bodies cannot override, delay or condition a local stop; stop the implicated operation, not automatically all powers (3.B.4, 3.C.5). |
| Verification | Independent evidence of actual cessation, including contractor, derived and dependent effects; separate from dispatch or authorization status (3.A.7, 3.C.8). |
| Failure coverage | Identify and test shared dependencies and operator refusal, substitutes and lawful protective routes when control or verification fails (3.A.3, 3.A.7, 3.A.9, 3.C.1, 3.C.8). |

A single shared dependency cannot disable all stop paths while the operation remains capable of continuing (3.C.1). If a shared dependency's failure actually halts the operation and its effects within the applicable limit, that event is not itself proof of a shared failure that defeats all paths while operation continues. See SCBP-05 T7. Faster operation requires more stop capability, not permission for the protective response to lag.

### Timing is end-to-end, not just response time

Interpretation requires open limits to be justified on the public record, set in advance by the appropriate independent process after hearing affected people where specified, and not self-set or loosened by the body under review. A limit is an outer boundary, not a permitted delay. A more protective limit may be set with the specified record; a less protective limit requires re-entry, subject to more specific provisions. Correction windows cannot be extended (5.6). Periodic requirements default to at least annually, sooner if harm, material change or other requirements demand.

| Clock | Meaning in the source |
|---|---|
| Automatic threshold or stop-condition occurrence | Stop at once (3.C.2), not after a discretionary review. |
| Defined-trigger signal | Pause immediately (3.C.3); fact check is short and predetermined. |
| Uncovered pathway signal | Threshold for taking effect checked within hours; pause before harm cannot be prevented or reversed (3.C.3). |
| Substitute check | Acts immediately on primary failure, with same time or remaining overall time, whichever shorter. Primary failure is oversight failure (3.A.3, 3.C.3). |
| Actual cessation time | Authorizing body sets/publishes maximum from stop condition through verified cessation of operation and governed continuing effects, including detection, transmission, action and dependent systems. Must prevent foreseeable irreversible harm and prohibited crossing; if too late, preempt before operation (3.A.7). |
| Material changes | Retest affected stop path/safeguard before changed operation continues (3.A.7, 3.B.8); test actual paths at renewal (3.E.2). |
| Rehearsal | Tested safe exit rehearsed at least once per term, periodically under Interpretation and when material change affects ending. The 3.A.4 exception covers rehearsal alone (3.A.7). |
| Missing correction window | Ends power; does not extend window (5.6). |

No numeric universal cessation or checking deadline is proposed. Under 3.A.7, elapsed time must include real downstream effects, not merely when an order was sent. A test of a limited part provides evidence for that part, not a certification of whole-power stoppability. Current 3.C.5 protective-operation provisions qualify timing only for their exact specified circumstances.

## 5. Protecting Floors while stopping

Stopping harm takes precedence over completing tasks or preserving infrastructure and investment (3.C.4). Narrow stopping under 3.C.5 identifies the implicated operation, not unrelated powers of the same institution and not merely a single agent when the mechanism itself is implicated. The default consequence targeting rule additionally includes other powers of the same authority shown to be involved.

Two separate provisions in 3.C.5 must not be confused with a generic emergency exception.

### A. Independent minimum protective function

Where pause, stop, expiry or ending would itself cause a Floor violation for a person or living system, the **harmful operation still stops**. Only the smallest separately lawful protective function necessary to prevent the independent Floor violation continues under independent control. It cannot continue the harmful operation, the stopped power of force/confinement, an ecological threshold crossing or expanded authority.

| Before and during interruption | Existing requirement |
|---|---|
| Readiness before authorization | 3.A.9: evidence of competent independent alternate controller/successor, predesignated independent substitute, lawful authority, personnel, access, resources, records and workable dependencies. Test ability to act without old operator cooperation, including simultaneous operator, primary oversight and foreseeable shared-dependency failures. Representative testing with independent evidence if live testing harms. |
| Immediate protection | Readiness arrangement takes effect without delay. Authorizing body or designated independent substitute supervises minimum pending named controller without allowing interrupted authority to operate it (3.C.5). |
| Controller | Authorizing body names controller with no commercial/institutional stake within 7 days. Minimum cannot admit new persons into confinement. All independent stop and applicable limits continue. |
| Review and successor | Review every 90 days. Ends when minimum unnecessary or authorized successor takes over; successor when needed authorized within 12 months. If still necessary and no successor authorized then, structural finding against authorizing body and different independent body must authorize one. |
| Both routes unavailable | Use 3.C.8; required stop, successor and other deadlines remain. No self-appointment, continued harmful operation as supposed minimum, or claim of safe transfer without evidence. Absence of lawful capable controller is unresolved Floor risk, not waiver of either Floor. |

Readiness is not authorization to run the old harmful operation. Every power providing the minimum is subject to its own lawful basis, limits, authorization and term; arrangements must preserve independent control, stoppability, smallest-capable units, resource and interface conditions (3.A.9, 3.B.2–3.B.5). A public promise or unverified successor is not a protection.

This is the analogue of stopping a reactor's harmful operation while retaining separate necessary protective functions: what must stop and what must remain functional are separately identified. The analogy is conceptual, not a reactor-operating instruction.

### B. Active protective operation

3.C.5 also contains a specific timing provision for a power whose purpose is to stop imminent bodily harm and uses no force against persons, such as firefighting or emergency medical response:

- A signal or crossing arising during the active operation is recorded and acted on when the incident ends or after 72 hours, whichever comes first, and every 72 hours thereafter.
- Bodily harm or harm to another Floor caused by the operation itself is acted on immediately.
- An incident is a specific event at a specific place, not a declared emergency, season or campaign.
- An operation conducted with, or at the direction of, a power using force against persons does not qualify.

This does not change the separate minimum-function mechanism above, grant new capacity, waive a Floor or make emergency a general justification for delay (1.6).

### C. Conflicting legal mandates and actual lawful capacity

Under 3.C.7, where external law compels an adopting authority to continue an operation stopped under the requirements, publicly record the conflict, notify the compelling body, and continue only the minimum function permitted by 3.C.5. The document itself does not override law, invent a lawful controller or resolve all legal conflicts. Where actual lawful independent means are absent, the failure record and lawful routes under 3.C.8 remain necessary. No consequence is asserted to have been executed simply because BPF says it is required.

## 6. Verified cessation and protective failure

### The protective outcome has to be real

3.C.8 requires independent post-stop review of threshold breach, rollback necessity and authorization status. Review itself does not restore a stopped power. Independent confirmation and record of actual cessation is required after stop, expiry or ending, including systems, contractors and derived outputs.

The following distinctions are central to the evaluation record:

| Fact to establish | Example of what it does not prove |
|---|---|
| Observed crossing or report | A report is not itself independent confirmation of a fact. |
| Required consequence under BPF | Does not establish actual legal power to act, adoption or execution. |
| Authorization status | Loss of authorization does not establish cessation. |
| Order issued / control exercised | A sent notice does not establish actual cessation or removal of downstream effect. |
| Independently verified state | Missing proof of cessation is not affirmative proof operation continues. Unknown is not a verified safe state. |
| Independently verified handoff of necessary protective function | Successor readiness or a named controller does not prove prior operation ceased or new control is effective. |

Under 3.C.8, on failed independent path, failed oversight/substitute, unverified stop or failure of independent lawful minimum protection, use existing lawful routes identified under 3.A.7 and 3.A.9. Record required and actual outcomes separately, actual control/access, continuing effects, state of minimum service, missed limits and available lawful capacity. Record unknowns rather than infer a holder or protection. Publish failure and remaining risk without exposing witnesses/protected evidence, preserve independent evidence/remedies and notify competent bodies. Required halt/ending remains in force; no new compulsion power, self-judgment or clock extension follows.

### Failure of the protection itself

| Current failure | Current consequence |
|---|---|
| Unproven required stop paths before operation | No authorization until every required path is clear, tested and working, at least one external (3.A.7). |
| No external stop path meets standard during operation | Whole power loses authorization and stops; re-entry required (3.A.7, 5.5). |
| An external path works, but another required path does not | Operation depending on defective path loses authorization and stops; repaired/tested path plus re-entry required (3.A.7). Do not wait for renewal. |
| Loss of required oversight independence or missed decision limit | Predesignated independent substitute acts immediately; replace/review under 3.A.3. If neither qualifies, dependent operation pauses or stops under specified rules. Bare allegation is not finding of capture. |
| Shared failure or operator refusal obstructs actual stop or verification | Applicable stop/path failure rules, plus 3.C.8 lawful protective routes and separate failure/effect record. |
| Unsafe essential-function readiness | Cannot be authorized on promise. In-term failure is noncompliance, preserve only lawful minimum under 3.C.5 and apply correction/stop/failure rules (3.A.9). |
| Required correction window missed | Power ends (5.6), with separately lawful minimum function only if required under 3.C.5. |
| Stop, threshold, reporting channel or audit bypassed, disabled or ignored | Critical violation: end power concerned and other powers of same authority used in bypass (5.7), rather than just repair mechanism. |
| Transition removes stop before effect ceases | Preserve path until effect no longer capable of continuing or authorized successor has tested equal/greater protection independently verified (3.C.1). |
| Recurrent independently evidenced harmful cause after claimed correction | Pause pending verified removal of cause; stop on defined crossing; missed limit or bypass invokes ending; structural review and applicable renewal restrictions (3.D.5, 3.E.2). |

These consequences are not interchangeable. E.g., an ordinary defective path is addressed through specific authorization/stop and correction rules; an established bypass invokes ending, not a merely repaired breaker. Exact established failure and applicable evidence determine the consequence. No automatic attribution to the whole institution.

## 7. Early review, reporting and other protective routes

Protection is not limited to automatic stops. 3.E.5 provides two independent review routes, and the rights to challenge, seek remedy, refuse and exit are additional protections under other rules.

| Feature | Petition for early review | Pattern of harm reports |
|---|---|---|
| Why it exists | People subject to power can require early independent review/narrowing/ending without waiting expiry. | Accumulating or recurring harm indicated by reports can require review even without a petition. |
| Established before operation | Independent authorizing body sets attainable threshold, gives reasons, hears subject people, independent count; designated reviewing body confirms attainability before operation and when changed. | Authorizing body publishes attainable observable conditions, independent assessment method and time limit, names independent assessor; designated reviewer confirms before operation and when changed. |
| Count or source evidence | Distinct people subject to power joining request once each; commercial-interest party may give evidence but may not trigger review; minimal necessary identification not published. | No petition eligibility requirement; assess nature, accumulation/distribution, reporting barriers, number and independence of sources where relevant. Related operations only if evidenced. Unverified distinctness does not discard report. |
| Activation | Independent threshold attained. Repeat petition substantially same grounds within 12 months declined absent new facts. | Independent assessor publicly declares review due when conditions met, cannot withhold/delay. |
| Review body and burden | Different independent authorizing body; authority demonstrates continued justification publicly. | Same review terms, different independent authorizer; authority burden. |
| Outcome | May narrow, shorten or end, not lengthen term. Not itself pause. | Same outcomes; not itself pause, not confirmation of trigger or violation, does not delay stop. |
| Changes to threshold/conditions | Threshold may be lowered; raised only through re-entry; no authority control. | More protective any time, less protective only through re-entry; no authority control. |

Authority must not control, edit or delete public stop-signal entries; 7.5 distinguishes categories, counts, independent check results and final dispositions, plus basis/limits of pattern-review finding and its outcome. Signal-giver identity is never published. 2.D.8 protects harm information and reporting from suppression; 2.D.14 protects records and independently accessible evidence of authority's conduct, not continuing operative use of records. 3.C.6 protects against retaliation, including burdensome procedural or financial penalties.

Representative other protections not reducible to the generic stop mechanism include independent due process and challenge (2.D.5), equal treatment and disparity review (2.D.10), refusal/exit (2.C.3), independent remedies/financial assurance (3.A.10), anti-evasion and propagation duties (Part IV), and expiration/renewal constraints (Part III-E). A protective designation under 3.E.7 describes the protected condition and does not expire with the enforcing power; all actual restrictions remain subject to the enforcing power's authorization, term and limits. The existing requirements specify who may use each, required evidence, conditions and outcomes. An eventual comprehensive Floors/rights-to-protection lookup could help a reader find the suitable path, without telling a person to prove entitlement to a stop signal by petitioning first.

## 8. Testing and assurance — the SCBP-05 interface

This targeted comparison of the pinned testing protocol with the core protection architecture is an existing-coverage check, not a full guidance/form reconciliation or a performed validation. SCBP-05 says its deeper checks support an outside record (SCBP-03 Stage 0), monitoring (Stage 3) and renewal (Stage 5). SCBP-07 covers adversarial test modes. Its output is the observed-vs-required table of the registration form (B4), per power, and stop-path evidence, not an enforcement action.

### Existing checks already address the mechanism

| SCBP-05 locator | Current core protection it helps test |
|---|---|
| Ground rules | Separate individual powers, actual sourced facts/UNKNOWN/NONE EXISTS, permitted finding vocabulary, diagnostic versus adopted proof distinction, structural evidence tiers. |
| Check 7 | Actual stop paths, scope (whole power / one practice / one case), holder and independence, automatic and human paths, deadlines, accessibility and deterioration. A general capacity to enact a new law or abolish institution is not evidence of existing usable independent whole-power stop. |
| Check 7b | Per-path evidence and scope, refusal and common-cause tests, maximum end-to-end cessation time including contractors, substitute/defaults, before operation and changed operation, renewal, migration and signal record disposition. |
| Check 8 | Reversal, ending, downstream effects and transition plan. |
| Checks 9 and 9b | Independent evidence access and oversight formation, actual control/appointment/funding, conflicts, substitute readiness, loss of independence and failed control record. |
| Check 10 | Renewal evidence and ongoing stop capability, not an opportunity to continue defective safeguards. |
| Check 12 | Foreseeable harm/combined pathways, thresholds, warnings, independent limits and deadlines, correct treatment of minor relief; petition and pattern-review prerequisites. |
| Check 13 | Remedy readiness and assurance; distinct from actual stoppability. |
| Check 14 | Information restriction and downstream effects, including protected records. |
| Check 15 | Full Floor checklist; 3.C.5 independent minimum essential function tested on stop/expiry, 3.A.9 simultaneous failure readiness, ecological, rights and recurrence protections. |
| Parts B and C | Versioned independent equivalent-or-stronger protection check under 6.6; expected scenario results for the protocol, not proof they were performed. |

Check 7's statement that there is no minimum number of paths for an **outside record** describes what can honestly be recorded, not a relaxation of SCBP-04 3.C.1's multiple independent pause paths and 3.A.7's tested external-stop condition. Check 7b explicitly treats a failed required stop path as authorization defect, not an issue to defer to renewal.

### The existing testing protocol already distinguishes evidence strength

SCBP-05 Check 7b describes written procedure, tabletop exercise, simulated/adversarial test, safe operational drill and independently verified real stop. Each establishes evidence only for the actual path, faults, scope and conditions covered. A written policy is not proof of operational success. A simulation can demonstrate modeled conditions, not all unmodeled conditions; a limited drill does not prove whole-power stopping. A planned drill must not override a Floor or authorize an actual restart after a confirmed stop. Core 3.A.7 and 3.A.9 permit representative tests plus independent supporting evidence when live testing would cause harm; record what remains untested.

Selected existing fictional cases serve as useful regression references:

| SCBP-05 case | Protective distinction being tested |
|---|---|
| T1 | Late pause after actual defined-trigger report is not cured by eventually pausing. |
| T3 | Own board as sole stopping/complaint route is not independent; outside finding does not execute stop. |
| T4 | Migration with effect still running and successor merely ready does not satisfy stop-path requirement. |
| T7 | Shared identity-service failure leaves both paths unavailable while operation runs; contrast genuine halt of operation and governed effects. |
| T8 | Stop order sent immediately but contractor effects outlast independently established limit. |
| T9 | Combined harm omitted and warning condition not acted on; don't wait for renewal. |
| T12 / T14 / T16 | Pattern report review distinct from petition, confirmed attainability of both prerequisites, independent assessor declaration. |
| T13 | Minor-power relief does not excuse failed stop-path or cessation-time testing. |
| R21 / R25 | Independent stop does not establish independent minimum protective function; ecological containment can be a distinct continuing necessity. |
| R22 / R23 | Independently confirmed recurrence after asserted repair versus duplicated unverified reports. |
| R24 / R27 | Nonadopter observed operation versus required stop; failed control/unverified actual minimum with no invented enforcement power. |
| R29–R35 | Rule-specific protections and constraints, not a general replacement for full Floor checks. |

These are selected existing tests, not redesigned tests and not demonstrations that the actual BPF, an actual authority or a redesigned edition passed them. Preserving test conditions, expected outcomes and evidence requirements will matter if the organization changes. The potential SCBP-04/05 limb-(a) Causation Ladder minimum-tier wording discrepancy remains open from earlier maps; no correction is made by this targeted comparison. The ladder never controls stopping.

## 9. A small-city example and the evaluation record

Continue the fictional small-city water-service example from the previous maps. No real evaluation, equipment design or numerical trip setting is asserted.

| Step | Question in the example |
|---|---|
| Protected condition | Safe drinking water, bodily health, material agency and living systems. |
| Prevention and limits | What independently demonstrated treatment, accumulation, operational and environmental thresholds keep conditions protected? Are pathways blocked that cannot be interrupted in time? |
| Detection | Could monitors and witnesses detect treatment failure, unsafe discharge or delayed protective performance independently of service operator? |
| Activation and checking | Is an actual crossing stopped without waiting for a report? Can a resident's defined-trigger signal pause promptly? Can an uncovered credible serious-harm pathway be independently checked? |
| Actuation and shared failure | Can the independently empowered holder interrupt the implicated treatment process without original operator's credentials or cooperation, including shared infrastructure failure? |
| Narrow stop and minimum protection | If stopping unsafe treatment would disrupt essential drinking supply, is the smallest separately lawful independent safe supply arrangement ready before grant, and independent of failed controller? |
| Verified cessation | Has unsafe operation actually ceased, including downstream flow and contractor effects? Is the separately authorized minimum supply observed working? |
| Repair and consequence | Which affected conditions can be reversed or repaired; what independent remedy and evidence exist; if tests fail, what exact stop, re-entry, correction or ending applies? |

Our electrical analogy: the rating is not the breaker, the trip signal is not the actuation, and the breaker position is not independent proof the relevant circuit is de-energized. Backfeed or another supply could still produce effects. The BPF already separates those concerns. This analogy does not prescribe any actual electrical or water-system procedure.

### The Power Evaluation as the record

The author wants the Power Evaluation to remain the record and the Witness Report to remain accessible and useful for deployment and human evaluators. A person observing a problem should not have to reconstruct this protective chain or know the applicable rule before reporting it. The deeper evidence belongs in the appropriate evaluation and independent testing process.

| Simple lookup for the evaluator | Source/interface |
|---|---|
| What power/function and affected operation? | Authority, Power and Dependency Maps; 3.A.1, 7.4, Part IV |
| Which protected condition, pathway, threshold or other trigger? | Harm Map; Part II, 3.A.5–3.A.7 |
| What did the witness observe? Is fact a report or confirmed? | Witness Report, 2.C.2, 3.C.3, 7.5 |
| Which independent checking/actuation path and limits apply; does it actually exist and work under refusal/failure? | 3.A.3, 3.A.7, 3.C.1–3.C.3; SCBP-05 Checks 7/7b/9b/12 |
| Which scope stops, what minimum protection remains, and who has lawful capacity? | 3.A.9, 3.C.4–3.C.7; SCBP-05 Check 15 |
| What is required vs actually executed/verified, and what effect persists? | 3.C.8, 4.6, 5.1–5.5; SCBP-05 Check 7b |
| What outcome follows if mechanism failed or harm recurs? | 3.A.7, 3.D.5, 3.E.2, 5.6–5.7; later lifecycle/recovery maps |

These are conceptual references, not additional form fields or a substitute for SCBP-03 procedures. They illustrate the author's catalog idea: complex protective detail can remain in its proper source while people find the relevant response without navigating every dependency.

## 10. Assessment and questions

### What the existing framework provides

- A distinction between prevention, warning, actual crossing, signal, independent fact-check, protective actuation and verification.
- Multiple independent paths with refusal/common-cause testing and conditional automatic consequences for failed stop paths.
- An end-to-end cessation limit instead of a claim that an order or message alone is stopping.
- Separate treatment of confirmed trigger, uncovered serious-harm pathway, report pattern, structural findings and correction.
- Independent essential-function readiness and narrowly specified active protective-operation conditions, rather than generic emergency exemption.
- Distinct outcomes for failed safeguard, failed correction and established bypass, plus verification of actual effect and minimum service.
- A testing protocol that already addresses much of this chain; important protective detail is not absent merely because its location is dispersed.

### Questions before any structural redesign

| Question | Rationale and source |
|---|---|
| Can a reader trace each Floor/prohibition to its protective response even where effect is not expressed as a numeric threshold? | Full specific trigger/consequence crosswalk needed; preserve default consequence and applicability (Part II, Force and Status, 3.A.5). |
| Can automatic crossing, human signal and uncovered pathway checking remain unmistakably separate in records and procedures? | Actual crossing stops without a signal; human-defined-trigger report pauses; uncovered pathway has its particular confirmation and default. Avoid delay or overclaim (3.C.2–3.C.3; SCBP-05 7/7b). |
| Is the timing of a required pause vs verified cessation consistently visible? | Harm-based outer limit includes downstream effects and substitutes; never permission to wait. Need trace of each clock's start, end, setter and basis (Interpretation, 3.A.7, 3.C.3). |
| Can ordinary people locate and use a path without a specialist, repeated demand, identifying themselves publicly or petition eligibility? | Test user tasks and real independent protected access, including children and people unable to advocate (1.7, 2.C.1–2.C.2, 2.D.8, 3.C.6, 7.5). |
| Can actual lawful control, cessation and protective continuity be independently demonstrated under refusal, shared dependency loss and both primary/substitute failure? | A notice or proposed appointment is not evidence; scoped tests and actual recorded failure matter (3.A.3, 3.A.7, 3.A.9, 3.C.1, 3.C.8; SCBP-05 R21/R27). |
| Are 3.C.5's two mechanisms and 3.C.7's conflict record represented without implied emergency permission, residual grant or widened force? | Preserve specific triggers, timing, independence, succession and actual Floor risk (1.6, 3.A.9, 3.C.5–3.C.8). |
| Can people and evaluators distinguish path defect, loss of independence, missed correction, established bypass, and recurrence? | Each can require a different consequence; 3.A.3, 3.A.7, 3.D.5, 5.6–5.7. |
| Do petition threshold and pattern-review conditions remain independently attainable and distinct from stop signals? | Source confirmation, evidence count, independent assessor and defined review time (3.E.5; SCBP-05 T12/T14/T16). |
| Does the existing record carry usable evidence through stop, handoff, correction, re-entry and ending without resetting history? | 3.C.1, 3.C.8, 3.D.5, 3.E.2, 4.4–4.6, 7.4–7.6. |
| Can every protection be traced to a scoped test or other appropriate independent evidence, without rewriting rules as guidance? | SCBP-05 Checks 7/7b/12/15 and Parts B/C, 6.1, 6.6; full test/representation coverage and SCBP-03/05/07/forms alignment remain outstanding. |

### Working conclusion

The existing BPF does more than stipulate that harm should stop. It already describes substantial independent protective machinery, a distinction between an order and achieved cessation, and a method of handling the failure of the protection itself. SCBP-05 already demonstrates how those concepts can be tested through narrowly scoped evidence and fictional regression cases.

The architectural issue revealed by this map is how to make it easy to find the particular protective mechanism, the actual trigger and its consequence, while maintaining the source's specific conditions and protections. The operational procedure, independent evidence and simple affected-person interface can be different views of the same requirements. No need to conclude that the requirements must be uniformly shortened or replace their specific conditions with a blanket stop rule.

**Next analytical step:** the Lifecycle Map, examining authorization, current operation, pause, stop, narrowing, loss of eligibility, renewal, re-entry, expiry, actual ending, transfer and surviving obligations as explicit states/conditions and transitions. Follow with the Repair and Recovery view and other outstanding crosswalks. The owner's decision about a unified maps collection remains open until the views are assessed together.

No source requirements, existing maps, forms, protocols or repositories have been changed. The diagram, layers, trigger navigation table and illustrative example are provisional analytical choices. Full protection-to-rule/test traceability and independent 6.6 verification remain outstanding.
