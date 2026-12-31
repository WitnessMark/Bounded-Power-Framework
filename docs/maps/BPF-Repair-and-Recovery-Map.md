# BPF Repair and Recovery Map — Preliminary Architectural View

**Non-binding discussion document · 2026-12-29 · No requirements or repository changes.**

## Purpose

Make visible **how the effects of a mistake are reduced, reversed or contained; how harmed people and living systems obtain remedy; how correction is independently demonstrated; and how a power is contracted, replaced or ended when it cannot be made conforming.**

This is the seventh architectural view following the Authority, Power, Harm, Dependency and Independence, Protective Mechanisms and Lifecycle Maps. With the foundational and reverse maps it completes the initial mapping sequence through the three founding aims: keeping power small, stopping harm and fixing mistakes. It does not complete every detailed crosswalk or independent protection-preservation check.

Source baseline:

| Source | Identity and status |
|---|---|
| [BPF Reasoning](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/3-Understand-the-Framework/BPF-Reasoning.md) | Founding non-binding text; blob `10de486866ae8f12a868dda18f082701bcf36afa` |
| [SCBP-04 Core Requirements](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-04-Core-Requirements.md) | v1.0.2 development proposal, 2026-12-26; blob `668d93fce9d07b8bfc7d5aad74afe88f7c99faea`; not canonical, in effect or adopted per header |
| [SCBP-05 Testing Protocol](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-05-Testing-Protocol.md) | v1.0.2 proposed guidance, 2026-12-26; blob `2abd2c9f12f71b904cc9558ec16a6fb45bfe9f9a`; not adopted |

Rule identifiers refer to the pinned SCBP-04. SCBP-05 is testing guidance, not a new source of normative obligations or evidence that its fictional tests were performed. This view is based on the original text and companion maps, not a redesign or full audit of SCBP-03/05/07 and the evaluation forms. The illustrations and grouping terms below are provisional analytical aids, not new definitions, formulae, standards, procedures or authorities.

## Navigation

1. [The repair architecture](#1-the-repair-architecture)
2. [Readiness before harm](#2-readiness-before-harm)
3. [Reduce effects, reverse and isolate](#3-reduce-effects-reverse-and-isolate)
4. [Remedy to people and practical restoration](#4-remedy-to-people-and-practical-restoration)
5. [Ecological repair and safe material handling](#5-ecological-repair-and-safe-material-handling)
6. [Downstream correction and evidence](#6-downstream-correction-and-evidence)
7. [Recurrence and structural correction](#7-recurrence-and-structural-correction)
8. [Verification, deadlines and surviving obligations](#8-verification-deadlines-and-surviving-obligations)
9. [Small-city example, testing and evaluation record](#9-small-city-example-testing-and-evaluation-record)
10. [Assessment and next questions](#10-assessment-and-next-questions)

## 1. The repair architecture

In the “Fixing Mistakes” sections of Reasoning, mistakes are expected effects of action and omission under uncertainty, not proof of defective character. Reduce effects before explanation; correction is local, simple, sensitive to failure, reversible where possible, distributed and time-bounded. Rollback is preferred to increasingly complex patches; isolate what cannot be undone to prevent spread. Fault attribution, learning, remedy and structural change must not require ongoing exposure. Mistakes cannot justify expansion or preserve the identity of a failing structure.

The current core translates much of this into distinct requirements. The distinction between a conforming structure, effects on people and living systems, and an independently verified correction is essential.

| Part of recovery | Question | Major existing trace |
|---|---|---|
| Prevention / readiness | Can harm be prevented, corrected and remedied before anyone relies on the proposed power? | 3.A.5, 3.A.7–3.A.10, 3.D.2, 2.A.1 |
| Interruption | Has the harmful operation actually paused, stopped or been narrowed as required? | 3.A.6–3.A.7, Part III-C, 3.D.3–3.D.4 |
| Reversal / isolation | Have the affected decision, restriction, technical or physical effects been undone, or isolated against spread where rollback unavailable? | 3.D.1–3.D.2, 4.4–4.6 |
| Individual or ecological remedy | Have people/living systems obtained the applicable correction, restoration, repair and remedy rather than just a stopped process? | 3.A.10, 2.A.1, Part II |
| Structural correction | Has the persistent or reintroduced cause been independently addressed? Must the power shrink, be replaced, or end? | 3.A.6, 3.B.7–3.B.8, 3.D.3–3.D.5 |
| Verification and accountable end | Are actual effects and continuing obligations evidenced; is re-entry independently authorized where permissible, or permanent ending required? | 3.C.8, 3.E.1–3.E.7, 5.1–5.7 |

Conceptual relationship (not a mandatory linear recovery procedure):

```text
Demonstrated readiness before operation
          |
Harm, warning condition or error detected
          |
Required interruption and immediate effect reduction
          |
          +-- Reverse downstream effect / isolate residual exposure
          +-- Independently accessible remedy / repair to affected subject
          +-- Correct structural cause / narrow, replace or end power
          |
Independent verification and continuing obligations
          |
Applicable lifecycle consequence (NOT an automatic restart)
```

Several actions can proceed in parallel. A case can require repair or remedy even after stopping or ending is complete. A compensated person does not establish that the harmful mechanism is safe. A corrected mechanism does not establish that prior effects have been reversed. Ending a mechanism does not discharge remedy obligations. The BPF does not demand preserving or rebuilding a failing institution merely because it has duties to affected people.

**Applicability:** the power and implicated operation are the units to examine; Force and Status targets the power concerned and other powers of the same authority shown involved, not automatically an entire institution or just a selected agent. Adopters have applicable binding duties under 7.1. Nonadopter evaluations record corresponding diagnostic findings rather than impose repair, stop or ending; a lack of evidence is distinguished from affirmative violation evidence under 5.2. Normative force is a claim rather than a grant. No protective or corrective rule creates legal capacity to compel another authority, direct another jurisdiction or establish a general-purpose repair authority.

## 2. Readiness before harm

One of the strongest structural distinctions is that readiness to remedy and reverse harm exists **before** a power can exercise authority. The recovery plan cannot depend on the same power's survival or willingness.

| Existing readiness condition | Why it matters |
|---|---|
| Foreseeable harms and observable limits (3.A.5) | Identify exercise, error, misuse, failure/omission, downstream and combined harm; evidence, affected subjects, classification, reversal and uncertainty inform remedy readiness. A protective function must assess material failure to perform, which isn't inferred simply from an unsuccessful outcome. |
| Early warning and corrective action (3.A.6) | At authorization define accumulating-harm and structural-advantage indicators and independently set/publish warnings and corrective action before harm or stoppability is lost. |
| Reversibility and preemption (3.A.7, 3.D.1–3.D.2) | Design traceable reversible effects within defined operational timelines; block risks of irreversible or materially difficult-to-reverse effects before execution, subject to specifically bounded provisions. Tested stop/exit capability must prevent prohibited crossing in time. |
| Independent exit and minimum-function readiness (3.A.7–3.A.9) | Rehearse safe halt, replacement or dismantling as required, plan ending and actual resources/transfer, and independently test legally capable alternate and substitute where floor risk on stop/expiry/ending. |
| Accessible funded remedy and assurance (3.A.10) | Existing independent routes to investigate, correct and remedy; independently verified resources sufficient and accessible even after loss of authorization/insolvency. |
| Ecological repair and safe handling/disposal (2.A.1) | Independently justified observable repair results, deadlines, damage limits, warning conditions, feasible repair evidence and funded safe material routes where serious ecological risk. |
| Information and evidence (2.D.12–2.D.14, 4.4–4.6, 5.1) | Source and effect traceability, protected independent access, bounded retention, accountability records/holds and ability to propagate correction rather than preserve inoperative or unlawful effects. |

The author previously clarified that “Power that requires action to remain safe is over-sized” concerns unplanned compensatory action to offset a deficient founding architecture, not the intended functions of firefighting, medical response or other planned and tested protection. Repair readiness is part of the planned structure. Reliance on exceptional vigilance or heroic efforts is not readiness (1.2).

### 3.A.10 — Remedy readiness and financial assurance

The current rule distinguishes what is needed for every power from additional requirements linked to foreseeable harm capability.

| Existing condition | Current requirement |
|---|---|
| Scope of remedy | Before exercising power, funded and workable independently accessible process to identify, investigate, correct and remedy harm caused by erroneous, unlawful or abusive exercise; reach foreseeable downstream consequences. This is the scope of 3.A.10, not a new universal payment duty for every undesired outcome. Rule-specific repair and protection duties also apply (e.g., 2.A.1). |
| Independence and practical access | At least one independent route for every power; no route controlled by the authority. No affected person needs permission from that authority to seek independent review. |
| Serious-harm capability | More than one independent remedy route if capable of serious harm. Where unclear whether capable of serious harm, treat as capable of serious harm for this duty. |
| Proportional financial assurance | Independently verified sufficient assurance for assessed foreseeable harms and actual duties; insurance may satisfy if it meets conditions. Reassess periodically and on material change to risk or assurance. |
| Decision and proof | Authorizing body records serious-harm capability and appropriate arrangements/assurance on public record, based on 3.A.5 harm assessment; not self-classification. |
| Durability | Process and assurance remain available after pause, stop, expiry or ending; assurance accessible despite insolvency or restructuring. |

The specifically defined **minor powers without serious harm** provision permits a particular simplified arrangement only where the power meets every 3.A.4 eligibility condition and the authorizing body separately finds it not capable of causing serious harm: a named complaint route outside control able to require correction and compensation and ordinary liability insurance covering the identified harms. Both remain available for harm caused after ending. If finding missing or unclear, or minor status lost, full duties apply.

A small power, an assessed low harm, demonstrated minor eligibility and the separate remedy-risk determination are distinct. Minor status alone does not reduce financial assurance or independent remedy duties. The earlier question of how structural size and harm classification should relate to possible relief remains open; no replacement scheme is proposed.

Insurance is a financial mechanism, not evidence that the route is independently usable, that damage has been corrected, that the fund is accessible after failure, or that the power may safely continue. The existing rule expressly rejects financial assurance as a license to cause preventable harm. 3.A.12 also rejects compensation as a substitute for stopping, or choosing one group to absorb harm for another's benefit; such a trade is expansion requiring narrowing. Preserve its specific preauthorized scarce-essentials emergency allocation provision without generalizing into a balancing method.

## 3. Reduce effects, reverse and isolate

### Interruption and correction are related but not interchangeable

The Protective Mechanisms Map identifies the current automatic-stop, reported-trigger pause/check, uncovered serious-harm pathway, independent actuation and 3.C.5 routes. When repairing, act on the specific applicable trigger rather than make a correction proposal a reason to delay protection.

- 3.A.6 requires starting defined correction at an observable warning and showing independent evidence of cause removal or indicator within its authorized limit in the correction window. Where correction cannot prevent harm or lost stoppability, pause before that point.
- 3.C.2 stops on defined crossing/stop condition; 3.C.3 prescribes independent signal handling. A report does not establish fault, and an actual automatic trigger does not wait for report or diagnosis.
- 3.D.3 correction begins by reducing effects and does not wait for explanation, admission or attribution. Denial does not block reduction. Favor sensitive detection, but do not substitute this for particular safeguards on force, confinement, status change or due process.
- 3.C.4 prioritizes stopping over preservation of tasks, infrastructure or investment. 3.D.4 addresses failure through narrowing, replacement or abandonment rather than reinforcement.

### Reversal, rollback, isolation and containment

These are related operational ideas, not interchangeable definitions of repair.

| Mechanism | Existing function / trace |
|---|---|
| Reversibility | 3.D.1: power and downstream effects remain reversible within defined operational timelines, traceable to source. |
| Rollback | Return to last conforming state when drift/harm occurs, rather than layering additional complexity over a nonconforming baseline (3.D.1). A backup or prior state alone is not proof that state conformed; the binding standard still applies. |
| Isolation | If rollback unavailable, isolate effects to prevent spread; when failures interact, correction separates them before repairing any (3.D.1, 3.D.3). Isolation is not a new power, punishment or permission to keep an avoidable irreversible effect. |
| Preemption | No power may create, accelerate, preserve or transfer irreversible or materially difficult-to-reverse effects; block actions risking them before execution. Review delay, speed and technical dependency must not be used to make correction impossible (3.D.2). |
| Protective containment | Specifically bounded containment of a physical hazard causing or about to cause larger irreversible harm, least harmful effective means, confined to hazard, documented and independently reviewed afterward (3.D.2). |
| Remedy / restoration | Correct and remedy harm to affected people under 3.A.10's scope, repair reversible ecological damage under 2.A.1, apply other specific rights/protection duties. Not an entitlement to widen operational grant. |
| Structural response | Narrow, replace or abandon failing power, not reinforcement through new scope, increased complexity or preservation of its identity (3.D.3–3.D.5). |

If full reversal is impossible, 3.D.1 directs prevention of the effect under 3.D.2; if reversal nevertheless fails, 4.6 propagation duties apply. Isolation after failed reversal does not retroactively authorize creating an irreversible effect. Do not confuse stopping further damage with full recovery of damage already incurred.

### Limits on protective containment

3.D.2 classifies the specific physical containment of a hazard causing or about to cause a larger irreversible harm as stopping under Part III-C. Contracts, financial commitments and destruction of records are never containment. It must be the least harmful means that works, hazard-confined, documented and independently reviewed after.

A change of legal status qualifies only within the expressly narrow terms: temporary, protective, addressing imminent danger to identified people shown by specific case facts, reversible by default, confined to danger, maximum time fixed in advance by published rule, independent judicial officer review in short pre-set time. Beyond maximum, a decision under 2.D.5 is needed, never continuation as containment. Permanent status change and withdrawal of nationality/residence never qualify. Preference for sensitivity over precision in 3.D.3 does not justify status change. Child separation/placement has specific individualized imminent-danger and relationship/assistance protections; poverty, beliefs or status of caregiver alone insufficient; no custody or confinement power is conferred. Where the irreversible consequence of containment falls only on property/revenue of party whose conduct is addressed, their challenge proceeds under 2.D.5 afterward.

These specific conditions must remain independently navigable. They cannot safely be replaced by a blanket instruction to isolate harm. Similarly, actual bodily intervention and confinement must satisfy their own specific 2.D.1–2.D.3 grounds; neither a serious-harm label nor repair aim creates such a power.

### Restore a protected function without restoring the wrongful power

If interruption, term expiry or ending itself threatens an independent Floor violation, 3.C.5 permits only the smallest separately lawful protective function needed, maintained under independent control and the exact conditions, clocks and successor arrangements. 3.A.9 requires preauthorization evidence and testing of the independent alternate/substitute, authorized control, personnel, access, resources and dependencies even under shared failure. No permission to use the old harmful power as the purported minimum, widen authority, admit new persons into confinement or invent a controller. 3.C.8 specifies how to record failed control/continuity and use existing lawful routes. The separate active protective-operation timing exception under 3.C.5 remains confined to its specified non-force incidents and immediate response to bodily/other Floor harm caused by the operation. See the Protective Mechanisms and Lifecycle Maps for exact transition and timing details.

## 4. Remedy to people and practical restoration

The Harm Map addresses foreseeable harm before operation. Remedy addresses the actual damage, remaining effects and applicable obligations, including harm that occurs after nominal interruption or propagates through other systems.

### Distinguish practical correction from compensation

| Example of an affected condition | Existing rule-specific route or constraint |
|---|---|
| Wrongful bodily intervention or restraint | Apply 2.D.1–2.D.3 specific limits, review/release conditions, and 2.D.5 independent challenge. Timely cessation and remedy; payment is no permission to continue restraint. |
| Lost essentials or material agency | Apply 2.B.1–2.B.4 and 2.C.3: no deprivation as leverage, review/correction/discharge or meaningful exit; distinguish a legitimate obligation from inability-driven escalating burdens. |
| Incorrect decision or procedural deprivation | Independent transparent justification and challenge, defined protections against penalizing exercise of procedural rights, 2.D.5. Reverse wrongful decisions and downstream effects under 3.D.1/4.6 where applicable. |
| Structural entrapment / inability to leave | Restore practical opportunity for challenge, exit and justified limited constraints under 2.C.3, 2.D.6; no expanding penalties through attempts to leave. |
| Communicative or agency impairment | 2.C.1–2.C.2, 2.D.4, 2.D.8–2.D.9 protect meaningful understanding, reporting, expression, participation and challenge; removal of barriers and retaliation, with independent route and applicable correction. |
| Material disparity | 2.D.10 independent review completed within 90 days; where disparity unexplained by factors independent of protected characteristics, correct within defined window or pause until corrected. Disparity does not itself establish prohibited proxy; preserve Causation Ladder distinction. |
| Property seized | 2.D.15 return when purpose ends, within preset time unless independent judicial officer extends on specific findings, continued holding challenge at any time; no new seizure authority by recovery aim. |
| Invalid or retained adverse listing, score or data | 2.D.6, 2.D.11–2.D.14, 3.C.2, 3.D.1, 4.4–4.6, 7.6; close cause of exposure, notice, invalidate/correct through downstream systems and preserve bounded accountability rather than operative sanctions. |
| Ecological damage, animal suffering, hazardous materials | 2.A.1 distinct irreversible boundary, animal testing prohibition and welfare limits, actual reversible repair and safe handling/disposal; no price waiver. |

This table is a navigation sample, not a new catalogue of compensable injuries, civil procedure, prescribed remedy in every case, or independent reading of every Part II exception. The source defines exact duties, protections and scope, including particular rules for bodily intervention, confinement, children, privacy and retention. In particular, 2.B.2 does **not** erase owed restitution or support on its ordinary schedule: it prohibits added escalation due to inability to pay and requires an attainable discharge path and a simple way to show inability. 3.B.6 prohibits authority/controller retention of its own penalty proceeds and specifies restitution to harmed persons is not a penalty.

### Accessible remedy is itself a protection

The beneficiary is the harmed person or living system, not the institution's reputation. 2.C.1–2.C.2 and 2.D.5 require understandable explanation, available challenge/review, help for people unable to use protections alone, independence and confidentiality appropriate to the case. A child holds Floors in their own right. A caregiver cannot waive them, and a child cannot be required to confront alleged harm, leave safe care, or obtain permission from its alleged source just to access independent assistance.

Reporting harm or errors does not require prescribed format, approval, proof, payment or expertise (2.C.2). No retaliation for reports, stops, challenge or oversight (3.C.6). Frictionless reporting does not abolish independent evidence and lawful decision conditions for particular remedies. It removes the burden of constructing the diagnosis from the affected person before protection can activate. Reports, checked facts, attribution, remedies and actual correction remain distinct.

An effective remedy route must be able to demonstrate the practical result relevant to the existing duty: for example, actual availability of a corrected service or return of property rather than a notice that a decision was changed; corrected downstream adverse classification rather than a promise to remove it later. These are examples of evidence of effect, not new recovery targets that a mapper may impose.

## 5. Ecological repair and safe material handling

2.A.1 provides a particularly developed example of a recovery architecture that is not reducible to paying a charge on harmful activity.

### Distinct ecological conditions

| Condition | Existing protection |
|---|---|
| Irreversible threshold | No authorizing, causing or accumulating toward crossing; independently set threshold, cautious credible range under uncertainty. Where no threshold defined and foreseeable risk of contributing to irreversible loss, no authorization until independently defined and demonstrated safe relative to it. |
| Reversible below-threshold damage | Measure, repair in set operational timeline and bear cost by activity causing damage. Absent measurement does not remove repair duty. Payment cannot replace possible repair. |
| Delayed or cumulative loss | No discount for delay; where recovery exceeds human planning horizons prevention, not mitigation after fact. Combined contributions assessed under independently set common method. |
| Material lifecycle risk | Where reasonably foreseeable serious ecological harm from abandonment, handling or disposal, demonstrate safe and adequately financed route before authorization; reassess, verify actual outcomes and maintain resources after ending while material can cause assessed harm. |
| Individual animal welfare | Cruelty and avoidable suffering prohibited; demonstrate necessity, less harmful alternatives, severity/duration/number, independently verified limits and correction/stop conditions; no reliance on ecosystem threshold alone. |
| Animal testing | Categorical prohibition, no authorization/renewal to conduct or enable; stop independently confirmed operation, separately lawful safe animal care maintained. Claimed low suffering, regulatory need or absence of alternative does not waive prohibition. |

The outer human planning horizon defined in the core is at most 25 years, not an allowed damage or repair period; shorter operational/recovery limits still govern, with longer credible recovery estimate where uncertain.

### Repair results and limits

Before authorization, the authorizing body must record independently justified measurable or observable repair outcomes and deadlines, limits on continued reversible damage, early warning conditions requiring reduction, and evidence that those conditions and outcomes are feasible.

Think of the existing repair provision as a closed evidence loop:

| Phase | What is required under 2.A.1 |
|---|---|
| Before operation | What living system is affected, through what dependencies or procurement/financing, and what independently established threshold and operational bounds apply? What repair outcome and time are demonstrated feasible? |
| During operation | Measure actual reversible damage, combine contributions, bear and repair damage; observe early warnings and independently verify adequacy. |
| Damage persists, recurs or grows without demonstrated timely effective repair | Independently verified correction to reduce contribution. Pause before repair/harm limit would be breached; stop on defined crossing. |
| Repair or correction fails by deadline | Apply 5.6 ending, with only separate minimum function where 3.C.5 requires it and no permission to cross irreversible boundary. |
| After correction | Determine actual outcome within repair limits, not merely expenditure, asserted improvement or repaired unrelated site. |

An allowed discharge, already degraded ecosystem, payment or improvement elsewhere does not waive the duty. An unknown irreversible threshold is not evidence of safe capacity and does not erase independently evidenced failure of reversible repair. SCBP-05 R20 explicitly tests that distinction.

### Safe handling, return and disposal readiness

Where the serious ecological risk condition is met, the existing rule requires safe collection/return, handling, transfer, treatment and eventual recovery or disposal available and adequately financed, means and costs independently assessed and verified. The risk of failure to use this route belongs in the 3.A.5 harm assessment.

Provision must be secured no later than supply/material risk creation. Deposits, cost included in purchase, independently protected reserve, take-back or other independently demonstrated means may satisfy; these are source examples, not mandated financing schemes. The final holder's ability or willingness to pay alone cannot determine route availability. For hazardous material already held, authorization must identify accessible route and financing; no retrospective charge or new compulsion power follows. Activity creating risk bears cost.

Protection remains while material can cause assessed harm, even after power ends, becomes insolvent or changes holder. Every administrator/provider power has separate authorization/limits/term; reserves and obligations beyond term independently accessible and transferable with purpose, not continuing authority. Actual safe handling/disposal must be independently demonstrated; material change and periodic review reassess adequacy. If no longer demonstrated, pause risk-creating operation, stop on defined crossing. Do not stop a separately lawful necessary containment merely because risk-creating operation must stop.

The drinking-water transition/survival supply exception under 2.A.1 is specific: last resort, existing dependent population plus specified children, minimum drinking/cooking/hygiene, fixed declining annual/total/time limits and survival reserve, second independent confirmation and no irreversible crossing. One transition only, not renewed/restarted or extended by new term, holder or re-entry; survival supply under 3.C.5 within its constraints. It is not an ecological offset, a repair extension or general emergency exception. Full detail remains in source and prior maps.

## 6. Downstream correction and evidence

Repair may fail because the harm is no longer located in the originating decision or device. A derived score, decision, constraint, transmitted record, technical dependency or action by another body can retain the effect of an invalidated power.

### Propagation duties already in the framework

| Existing step | Applicable trace |
|---|---|
| Trace effect back to source and power limits | 3.D.1; Definitions (Derived output, Downstream effect); 4.4 |
| Do not treat transformed or transferred output as independent of grant and expiry | 4.4 inherits purpose, expiration, constraints, auditability, reversibility and downstream obligations; no laundering of authority via transformation or aggregation. |
| Remove, invalidate or reverse upon source expiry/invalidation/ending | 3.E.1, 4.4, 3.D.1; full independent reauthorization where expressly permitted by 4.4, not implied renewal. |
| Notice downstream recipients, purge or correct affected outputs | 4.6 recipients/reliance/republishers/caches/transformation/operationalizers have propagation duties when source outputs expire, invalidate, correct or reverse. |
| Certify compliance, maintain auditability and prevent continued reliance | 4.6, 5.1; independently verify actual correction/cessation rather than assume notification succeeded. |
| Preserve responsibility through outsourcing, functional continuity and outside systems | 4.1–4.5, 3.C.8; no evasion through contract or name; evidence/tier requirements for specific structural findings. |
| Missed correction window | 5.6; do not extend a required propagation or correction clock to accommodate continued harm. |

4.6 expressly exempts journalism, historical archives and personal copies of one's own records from its propagation duties. The specific exemption is not general permission for downstream systems to keep using invalidated operational effects. Evaluate actual role and reliance under the relevant rules. An authority cannot disclaim responsibility through a technical role or outsourcing (4.1); shared responsibility is not a grant of power over independent recipients or foreign authorities. Attribute contributions and evaluate the individual function with evidence (3.A.5, 3.D.5). The Causation Ladder governs specified structural findings, never the stop process; its unresolved limb-(a) wording discrepancy from earlier maps is not silently corrected here.

### Correction can require deletion AND independent evidence preservation

The data protections are not simply “delete everything” or “retain everything for accountability.” The same record can be evidence *of* a harmful restriction or be the operative mechanism that continues it.

| Information or effect | Existing treatment |
|---|---|
| Operative adverse entry / restriction | Follows 2.D.12 and 2.D.6; can request earlier deletion unless hold applies; trace/reverse downstream continued effect and avoid permanent adverse profiling (3.D.1, 4.4–4.6). |
| Accountability record of who imposed sanction, when, basis and review | 2.D.14: independent custody for 10 years; person concerned, oversight and court access. After 10 years remove personal info of non-agents unless hold. Keep minimum necessary personal info; use only for accountability, never to person's detriment. |
| Filed complaint, signal, review or proceeding evidence | 2.D.14: relevant record held until concluded; expected but unfiled proceeding hold no more than 2 years; independent custodian places/logs. |
| Person's exonerating or relied-on record | Before destruction give person copy or transfer to chosen custody; if not reachable after reasonable effort, independent custody for remainder of retention period. |
| Status register | 2.D.12: limited record solely establishing beneficial title/status/entitlement can last while status; specified lookup only, not adverse listing, broad search or profiling. No general data retention exception. |
| Ordinary personal information | 2.D.12 purpose ends = delete; justified at collection and independently reviewable, no longer than source term unless rejustified at renewal, 20-year outer limit from first collection; no clock reset or consent extension. |
| Biometric/genetic data | 2.D.13 destruction on purpose fulfillment/expiry, hard ceiling 10 years except specific sample under pending court proceeding hold (2.D.14); every copy/backup/contractor version covered. Future investigation not justification for retention or reuse. |
| Actual deletion evidence | 7.6 independent audited nonpersonal deletion record of category/case/time/method and every copy including backups, derivatives and external holders; person may obtain confirmation. Unconfirmed deletion treated as retention. |

2.D.14 records used only for its stated purposes confer no authority. Expiration/deletion cannot be used to erase accountability; accountability cannot be used to preserve an unlawful restriction. A hold is not reactivation of the source power, and a beneficial status register does not turn other personal data into permanent authority. Recovery may involve actual invalidation of a propagated action while retaining separately lawful evidence about the action.

For unauthorized personal information exposure, 3.C.2 specifically requires prompt notice to affected people and closure of cause; lack of notice, repeat within 12 months or exposure above independently set size is stop condition, and if no size is set every exposure is stop condition. Closing a leak does not reverse every already propagated effect. Record and assess remaining harm, applicable stop, correction, remedy, propagation and uncertainty separately.

## 7. Recurrence and structural correction

The point of 3.D.5 is that repeated Floor violations are not merely a collection of individual compensation claims. Where they involve the same power or powers of the same institution, repeated violations are a structural finding requiring independent structural review and narrowing, restructuring, replacement or ending of involved powers. Correcting individual cases does not discharge this duty.

| Distinction | Why it matters |
|---|---|
| Report of a harm | Retain as evidence; may trigger immediate pause, specific pathway check or separate pattern review depending on applicable condition. |
| Independently confirmed incident | Record fact, applicable rule, implicated power/operation and required consequence; avoid double-counting. |
| Related repeated harm across powers | Independently evidence shared dependency, exposure or operation, assess combined pattern and attributable contribution. Common category or unverified repetition alone is not the finding. |
| Claimed correction | Plan, training, payment, new operator or changed label; none alone shows underlying cause was removed. |
| Recurring same harmful cause after claimed correction | 3.D.5 requires pause of affected operation until independently shown removed; stop upon defined trigger. |
| Verified structural correction | Independent review sets/publishes harm-based time, verifies actual correction; applicable prior stops, term, re-entry and ending conditions remain. |

The rule also addresses independently evidenced repeated harmful failures of a protective function. On such evidence or recurring Floor violation, identify persisting/reintroduced cause and implicated scope. Act on required stop/pause without awaiting structural review. Where cross-authority patterns are independently established each adopting authority applies response to its own implicated powers; review grants no control over another authority.

A history of related reports, confirmed findings, prior corrections, deadlines, tested outcomes and recurrence follows the power. It cannot be erased, sealed or reset through change of name, holder, personnel or jurisdiction (3.D.5; 3.E.2; 4.2). The record also must protect identities, privacy and accessibility under 2.D.12–2.D.14, 5.1, 7.5. Do not replace those safeguards with a general permanent record of individuals.

### Pattern review and actual recurrence are different

3.E.5 provides a separate early independent review path when attainable independently confirmed/published conditions for patterns of reports are met, independent of participation in a petition. Reports with unverified distinct sources remain evidence; neither report count nor similar assertion establishes injury or causal connection. Independent assessment/public declaration, harm-based review deadline and separate review body must already be provided. Review may narrow, shorten or end but not lengthen; it is not itself a pause and cannot delay independent trigger checking.

3.D.5 operates on independently evidenced recurrence or specified protective failures, not solely the number of concerns reported. Maintain both channels. An affected person does not have to prove recurrence to access reporting, and an independent evaluator need not convert every report into a confirmed violation.

### Failure reduces allowable power

Reasoning rejects expanding a power as the answer to large mistakes. Current 3.D.4 expresses the specific response: narrowing, replacement or abandonment, never reinforcement; repeated errors cause contraction or replacement and mistakes at scale reduce allowable scale of subsequent structures. When power exceeds its limits move directly to narrowing or ending, not procedural delay. 3.D.3 correction is not centralized in a single repair authority.

This connects to 3.B.7 entrenchment and 3.E.3 mandatory degradation: a power must not create dependency and then claim its own indispensability as the reason to expand or preserve itself. A replacement is distinct and must have its own authorization; correction does not preserve organizational identity. Absence is allowed when a function is no longer justified (3.E.4, 3.E.6).

For a planned recovery mechanism, the author’s clarification about unplanned compensating actions remains relevant: fixing mistakes is not evidence of responsible design if the structure requires continuous exceptional effort simply to stay inside normal limits (1.2). Planned safeguards, accessible repair and competent care are not the problem; structural dependence on rescue heroics is.

## 8. Verification, deadlines and surviving obligations

### What counts as actual correction?

The earlier maps distinguished the required consequence from the actual physical, procedural or informational effect. Recovery has the same distinction. An evaluator may need to identify separately:

| Fact or evidence | Does not by itself establish |
|---|---|
| Harm report | Confirmed injury or attributable cause. |
| Stop order or authorization loss | Actual cessation or correction of dependent effects. |
| Rollback order / revised record | Propagation, actual restoration or lack of continuing reliance. |
| Invoice paid / insurance retained | Ecological repair, access to remedy, independent resources or absence of continued harm. |
| Corrective plan / retraining | Verified cause removal or safe continuation. |
| Replacement controller named/ready | Verified handoff, actual minimum protective condition or old power's cessation. |
| Independent test of a limited path/outcome | Safety or complete repair outside the tested scope. |
| Unverified outcome | Neither a safe corrected state nor affirmative proof of continuing operation merely from missing evidence. |

The source requires independently sufficient reproducible evidence (5.1–5.2) and actual effects govern (5.4). For adopter, missing, inaccessible, incomplete or nonreproducible required proof is failure of proof duty; for nonadopter, insufficient evidence supports not demonstrated, not an inferred substantive violation without affirmative evidence. No private/confidential evidence arrangement may defeat minimum independent evaluation. Use protected access where specified. The authorizing body and independent reviewer roles remain separate from those doing correction as applicable to each rule.

3.C.8 explicitly requires independent confirmation and record of actual cessation after stop/expiry/ending across systems, contractors and derived outputs. After a confirmed stop, independently review threshold breach, rollback necessity and authorization status; no restoration of authorization by that review. Where actual control, verification, oversight/substitute or minimum essential function fails, use lawful routes already identified in 3.A.7 and 3.A.9; record required consequence and actual execution separately, actual access/control, continuing effects, observed minimum function, missed limits and remaining lawful capacity/unknowns, communicate risk without identifying witnesses, preserve remedies and evidence. Do not infer control, authority or safety from an unverified order.

### Existing correction clocks and outcomes

Interpretation requires preset, justified independent limits unless more specific rule applies; hear affected people as specified. Time is an outer boundary, not a permitted delay, and shorter harm-based timing governs. Missing required limit prohibits affected activity until set, subject only to the specific minimum function under 3.C.5 where required. No new fixed time limits are proposed.

| Event or condition | Current consequence / trace |
|---|---|
| Warning triggered | Start defined action immediately as rule specifies; independently demonstrate removal of cause or indicator to authorized limits within window; pause before harm/loss of stoppability becomes unavoidable (3.A.6). |
| Actual warning cannot prevent crossing or prohibited harm, or stop condition occurs | Specific pause/automatic stop requirements, not a longer correction plan (3.A.6, 3.C.2–3.C.3). |
| Persistent/recurring/growing reversible ecological damage without timely effective repair | Verified contribution reduction, pause before applicable repair/harm limit, stop on defined crossing; missed correction rule (2.A.1). |
| Unexplained material disparity | Independently reviewed within 90 days, correction within defined window or pause until corrected under 2.D.10. |
| Failed required stop path | Whole-power or dependent-operation authorization loss/stop under 3.A.7; repaired/tested plus re-entry, not continued operation pending repair. |
| Materially changed safeguard | Independent test before changed operation continues (3.A.7, 3.B.8). |
| Same harmful cause recurs after claimed correction | Affected operation pauses until independently shown removed; stop if defined condition; independent harm-based review window and actual correction verified (3.D.5). |
| Required correction not completed in window | End implicated power; no new clock extension (5.6). |
| Established bypass, disabling or ignoring threshold, stop, reporting channel or audit | End power concerned and any others of same authority used in bypass (5.7), not merely repair the mechanism. |
| Renewal after drift, repeated cause, recurring Floor or protective failure | Bar renewal unless independently evidenced cause removed and effective correction; uncorrected drift or path failure restrictions, no time extension or override of ending (3.E.2). |
| Confirmed stop / expiry | Full re-entry required where permissible. Stop cause addressed and prerequisites demonstrated; not restart by successful repair or review alone (Definitions, 3.C.2, 3.C.8, 3.E.1). |
| Permanent ending | No reinstatement by correction; replacement separate and not presumed; surviving obligations continue (Definitions, 3.D.3, 3.E.6). |

This table is a selection of repair-relevant responses, not exhaustive trigger/clock coverage. Default consequence under Force and Status remains for noncompliance/violation without other named action; applicable specific Floor and independent minimum provisions prevail.

### What survives interruption and ending

| Surviving condition or obligation | Source |
|---|---|
| Remedy processes, assurance and incurred consequences | 3.A.10; independently accessible surviving remedy and resources even after ending/insolvency; 3.E.6 responsibilities survive. |
| Repair of reversible ecological damage and safe material route/provision | 2.A.1: source activity bears cost, funded route persists while material presents assessed risk. |
| Specified long-lived contracts or obligations | 3.A.8 individualized approved, transferable with function, no compelled renewal, exit penalty or constraint on stopping. Nonfinancial arrangements terminable penalty-free at term end; specified durable infrastructure financial obligations and pensions can persist under revisable-segment conditions. |
| Evidence and person's records | 2.D.12–2.D.14, 7.6: limited independent accountability/lawful holds/copies, no continuing operative authority. |
| Invalidation or reversal of downstream effects | 3.D.1, 3.E.1, 4.4–4.6; duties and verification do not reset at a new holder. |
| Protected Floor conditions and protective designations | 3.E.7: designation does not expire with enforcing power. Actual restriction belongs to specific authorized power and remains term-limited; strengthening condition does not widen power. |
| Essential minimum needed to avoid separate Floor breach | Only separately lawful minimum under 3.C.5, independently controlled and bounded; no authority of ended power carries over. |

Withdrawal from adoption does not end owed obligations, pending findings, pauses or stops (7.1). Neither a successor nor an archive is a vehicle to preserve an invalidated power. A durable remedy obligation is not durable authority.

## 9. Small-city example, testing and evaluation record

### Fictional water-service example

Continue the prior maps' illustration. This is not a real finding, process design, numerical ecological limit or proposed municipal structure.

| Event | Recovery question |
|---|---|
| Protective warning detects accumulating reversible pollution | What early reduction is independently required, how is accumulated contribution measured, and are repair outcomes/deadlines feasible and publicly evidenced? |
| Unsafe supply operation stopped | Verify actual cessation across treatment, distribution and contractors; separately lawful independently controlled minimum safe water supply if otherwise independent Floor breach. |
| A wrong account classification caused denial of essential service | What actual correction restores correct classification/access? Did downstream billing/decision systems cease reliance, or did the error propagate? Preserve bounded accountability and affected person's records. |
| Harms already occurred | Can affected people use an independent funded investigation/correction/remedy process without permission from service operator? Does actual assurance cover foreseeable harm including downstream effects and survive ending? |
| Reversible ecological damage remains | Source activity bears actual repair; require measurable outcome and deadline, reduce contribution on persistence. Payment or cleanup elsewhere not equivalent. |
| Materials require safe recovery/disposal | Was route financed when risk created, independently evidenced and accessible after power ends, including to holders unable to pay? Verify actual disposition. |
| Claimed repair followed by same harmful cause | Independently establish related incidents and recurring cause, apply pause/stop and structural review; narrow/replace/end as required; no renewal on promise or compensation. |
| Operator replaced | Old authority permanently ends where required; successor separate grant, tested independent control, records/remedy obligations preserved, actual prior effects reversed or verified, absence allowed if no justified successor. |

Electrical analogy: turning off a faulty circuit prevents new damage; repairing a damaged appliance restores the affected object; independently testing and correcting the cause prevents recurrence; replacing a failed installation does not by itself repair a device already damaged. This is explanatory only, not an actual electrical repair instruction.

### SCBP-05 interface — the testing methods already present

This targeted source comparison identifies existing recovery-related assurance, not a performed validation or complete protocol and form reconciliation.

| Existing check/case | Connection |
|---|---|
| Check 7b | Verify actual cessation even through contractor/downstream and shared dependencies; independent per-path tests and scoped evidence. |
| Check 8 | Trace reversibility/rollback, blocked irreversible effects, maximum ending plan, resources, portable data, rehearsal and successor. Minor exception to rehearsal only. |
| Check 10 | Independent evidence of actual removal of repeated stop/crossing cause, path repair/test within window, decline and no history reset. |
| Check 12 | Harm assessment including omissions and combined pathways, independent interpretation of classification, warning correction and clocks. |
| Check 13 | Each power: usable funded independent remedy route, more protective serious-harm route conditions/insurance finding for minor, sufficient independently verified assurance and actual downstream correction/compensation and survival. Insurance alone not sufficient. |
| Check 14 | Sample acquisition/retention/deletion, accountability custody and propagation. Exposure threshold, notice, closure of cause and repeat exposure; posted policy not actual deletion. |
| Check 15 | Full Floor tests, reversible ecological repair deadlines/outcomes, safe and financed material handling/disposal, independent minimum, actual correction and recurrence distinct from pattern reports. |
| T8, T9 | False assumption of actual stop from sent order; combined harm and ignored warning condition. |
| T13, T15, T17 | Minor failed stop path, limited minor remedy arrangement versus serious capability, adverse pattern review removes minor status. |
| R18–R20 | Brief but serious consequence; combined injury; evidenced missed ecological repair despite unknown irreversible boundary. |
| R21–R23 | Independent stop vs unproven minimum continuity; confirmed recurring cause after promised correction; duplicated unverified reports not confirmed causation. |
| R24–R27 | Required vs observed continued harm; minimum containment avoiding independent Floor violation; no funded safe disposal evidence; unverified cessation/essential service when controllers fail. |
| R29–R35 | Specific Floor, child, exit, welfare and animal-testing protections remain distinct and cannot be merged into generic restoration guidance. |

SCBP-05 states the core governs, and SCBP-03 procedure governs where manual/protocol overlap. SCBP-07 provides adversarial testing modes. Independent 6.6 check must compare exact editions, every protection and relevant transition, renewal, ending, remedy and review safeguards; test actual changed mechanisms and record results. These maps have not performed those tests or certified equivalence. The unresolved Causation Ladder wording difference remains on the earlier source-consistency list; it is not a prerequisite for stopping harm.

### The existing Power Evaluation as the record

The author intends to use the Power Evaluation as **the record**, with Witness Reports enabling practical observation and engagement. This view does not propose another form, or ask witnesses to prove the underlying mechanism.

| Lookup in existing record/evidence | Applicable interface |
|---|---|
| Which power/function and source grant produced the effects? | Authority/Power Maps; 3.A.1; Part IV |
| What harm or warning was observed vs foreseeable; which protected condition affected? | Harm Map; Part II, 3.A.5–3.A.6; witness report |
| What did required interruption and actual independent verification establish? | Protective Mechanisms Map; 3.C.2–3.C.8 |
| Which effects depend on other powers/systems or persist downstream? | Dependency Map; 3.D.1, 4.4–4.6 |
| Which corrective path, measurable result/deadline, independent remedy and assurance apply? | 2.A.1, 3.A.6, 3.A.10, Part III-D, 5.6 |
| What has been verified corrected and what remains unknown or harmful? | 3.C.8, 3.D.5, 5.1–5.4 |
| Is the power paused, stopped, narrowed, ended, replaced, or authorized to return? | Lifecycle Map; Definitions, Parts III/V, 7.2 |
| What history, ongoing remedy, protected condition and obligations remain? | 2.D.14, 3.A.8–3.A.10, 3.D.5, 3.E.2–3.E.7, 7.4–7.6 |

These are navigation relationships, not mandatory additional fields or a finding that current form covers all of them. The user's catalog analogy is particularly useful here: an ordinary harmed person needs to identify their available route, not understand all of the framework's archive, finance, dependency or correction logic. Human evaluators, independent bodies and maintainers need different levels of detail tied to the same core requirements and evidence.

## 10. Assessment and next questions

### What the present BPF already contains

- An architecture that assumes error, plans reversibility and remedy before operation, and prevents avoidably irreversible effects rather than relying on post-hoc compensation.
- Low-friction detection and reporting, prompt effect reduction, rollback and isolation without requiring admission or prior blame.
- Independent and proportionate remedy arrangements, financial assurance and enduring access tied to foreseeable harm capability.
- Distinct ecological thresholds, repair outcomes, deadlines, financing and actual safe handling/disposal, including future effects and separate animal protections.
- Propagation obligations and independent accountability preservation distinct from continued operational influence.
- Explicit structural recurrence and actual correction, failure-shrinks-power response, correction deadlines, ending upon missed correction and bypass.
- No automatic renewal, revival or institutional preservation simply because corrective work has been performed; separately lawful minimum protection and enduring obligations remain.

### Questions to retain before design changes

| Question | Why it matters / trace |
|---|---|
| Can the evaluator trace each specific protected condition to the requisite prevention, effect reduction, reversal or remedy path? | Part II; 3.A.5, 3.A.7, 3.A.10; fuller Floor/protection and trigger-to-rule crosswalks remain needed. |
| Are planned prevention, actual reversal, isolation, ecological repair and compensation easy to distinguish in use? | 2.A.1, 3.A.10, 3.A.12, 3.D.1–3.D.3; payment or isolation cannot silently legitimate an irreversible effect. |
| Is independently usable remedy readiness demonstrated for each power, with accessible assurance during insolvency/end and appropriate serious-harm capability assessment? | 3.A.4–3.A.5, 3.A.10; minor relief assessment remains unresolved, no simplification by assumption. |
| Can repair of combined/downstream harms attribute contributions without granting cross-authority control? | 2.A.1, 3.A.5, 3.D.5, Part IV; preserve independent evidence, shared responsibility, distinct causation and nonparticipant protection. |
| Are ecological repair conditions and material/disposal arrangements practically assessable when irreversible threshold or external contributions are unknown? | 2.A.1; separate independently demonstrated reversible repair failure, unknown threshold, actual crossing, and serious-risk handling readiness. |
| Can a system reverse propagated decisions while protecting necessary independently held accountability/exonerating evidence? | 2.D.11–2.D.14, 3.D.1, 4.4–4.6, 7.6; information lifecycle and effective correction crosswalk outstanding. |
| Can witnesses report harm or recurring effects without specialized terms, proof, cost, fear or repeated advocacy? | 2.C.1–2.C.2, 2.D.8, 3.C.3, 3.C.6, 3.E.5, 7.5; verify human experience, not only stated procedure. |
| Can correction demonstrate actual removal of recurring cause while distinguishing related reports from confirmed incidents? | 3.A.6, 3.D.3–3.D.5, 3.E.2, 5.1–5.4; actual correction, distinct counts, independently evidenced relationship across systems. |
| Does the record show independent verification of actual correction, stopping/continuity, clocks and limited scope of tests? | 3.A.7, 3.A.9, 3.C.8, 5.6–5.7; no inference from messages, proposed transfers or repeated training. |
| Can responsibilities and protections persist without retaining the terminated power or improperly preserving its data, contracts or resources? | 3.A.8–3.A.10, 3.E.6–3.E.7, 2.D.12–2.D.14, Part IV; distinguish obligation and power lifetimes. |
| Can the existing forms/protocols guide a user to the relevant existing route and evidence without duplicating rule text or omitting particular constraints? | 1.7, 2.C.1–2.C.2, 5.1–5.4, SCBP-03/05/06/07, 6.1, 6.6; full alignment and usability checks remain outstanding. |

### Initial mapping milestone

The foundational and reverse maps establish two-way traceability between the founding Reasoning and SCBP-04. Seven subsequent views now explore the relationships: authority, power, harm, dependencies and independence, protection, lifecycle, and repair/recovery.

The architectural finding is provisional but encouraging: much of the complex protective substance already exists. Making that substance navigable is a different task from deciding whether each requirement is coherent, feasible, independently verifiable and necessary. We have mapped important architecture and exposed open questions without resolving them by rewriting rules.

**Next proposed assessment, not redesign:** take stock of the completed maps, synthesize the architectural relationships and open questions, then prioritize remaining crosswalks. In particular, examine protected conditions/Floors-to-mechanisms, definition-to-use and rule-to-rule dependencies, information/evidence lifecycles, anti-evasion, and applicability to the current registration, Power Evaluation, Witness Report, SCBP-03/05/07 and publication materials. Reconcile exact source versions, including the existing Causation Ladder inconsistency question, and consider human-task usability. Before any normative reorganization, preserve atomic protection traceability and the independent 6.6 check. No decision yet to combine files, remove rules, set new thresholds or change relief.

The author's earlier idea of one SCBP-04-Maps file remains an organizational possibility to discuss once these views are compared and assessed. These maps are not separate sets of obligations, and a person seeking one protection should not have to navigate all of them.

No requirements, existing maps, evaluation forms, protocols or repositories have been changed. The organizing layers, illustrative relationships, selective test cross-references and example are preliminary analytical choices. Full coverage and protection preservation, source/form consistency, actual testing and human usability remain unverified.
