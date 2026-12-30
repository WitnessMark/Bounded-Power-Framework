# BPF Dependency and Independence Map — Preliminary Architectural View

**Non-binding discussion document · 2026-12-29 · No requirements or repository changes.**

## Purpose

Make visible **what connects powers, who or what controls those connections, what would fail together, and whether a power can be independently stopped, replaced or ended in practice.**

This is the fourth architectural view, following the Authority, Power and Harm Maps. It describes the architecture already contained in SCBP-04; it does not create new obligations, prohibit all interdependence, design government structures, prescribe an organizational graph, or grant authority.

Source baseline: [BPF Reasoning](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/3-Understand-the-Framework/BPF-Reasoning.md), blob `10de486866ae8f12a868dda18f082701bcf36afa`; [SCBP-04 Core Requirements](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-04-Core-Requirements.md), v1.0.2 development proposal, 2026-12-26, blob `668d93fce9d07b8bfc7d5aad74afe88f7c99faea` (not in effect, canonical or adopted per its header). Companion references: foundational and reverse maps, Authority Map, Power Map and Harm Map. Rule identifiers refer to that SCBP-04 baseline.

The author's library-catalog analogy is a useful design objective: the catalog itself may contain substantial detail, while a reader needs only the location of the particular book. This map is part of the underlying catalog. It is not a recommendation that the affected person, witness or human evaluator manually read every relationship before using a protection. All groupings, relationship labels and examples are provisional analytical aids; exact requirements and their particular exceptions remain in the source. No independent 6.6 protection-preservation certification or evaluation of a real authority has been performed.

## Navigation

1. [The unit being mapped](#1-the-unit-being-mapped)
2. [Types and direction of relationships](#2-types-and-direction-of-relationships)
3. [Small units, redundancy and coordination](#3-small-units-redundancy-and-coordination)
4. [Independence and common control](#4-independence-and-common-control)
5. [Common-cause failure and independent stops](#5-common-cause-failure-and-independent-stops)
6. [Dependencies across time, replacement and ending](#6-dependencies-across-time-replacement-and-ending)
7. [Functional continuity, downstream effects and anti-evasion](#7-functional-continuity-downstream-effects-and-anti-evasion)
8. [Evidence and consequences](#8-evidence-and-consequences)
9. [A small-city example and the evaluation record](#9-a-small-city-example-and-the-evaluation-record)
10. [Assessment and questions](#10-assessment-and-questions)

## 1. The unit being mapped

Reasoning's discussions of aggregation, delegation, redundancy, tolerances, stopping mechanisms and entrenchment are closely related. Small powers do not necessarily remain small when coupled; multiple structures do not necessarily provide independent alternatives; dependency is treated as a source of overgrowth when removal becomes impractical.

SCBP-04 defines **Dependency** as a condition where removing a system would disrupt operations beyond its original authorized scope, create a strong institutional incentive against removal, or make replacement impractical within defined timelines. It defines **Independent** with concrete conditions concerning funding, appointment, removal, staffing, control, reliance for data or operations, reciprocal arrangements, and continuing interests after past service. Do not substitute looser engineering or everyday meanings for these binding definitions.

A relationship map provides a useful way of examining those conditions. An operational connection in an ordinary sense is not necessarily a Dependency as defined, a prohibited dependency, a consolidated authority, or an independently established violation.

| What is being examined | Distinction | Existing trace |
|---|---|---|
| Individual power | One specific function, separately authorized, with its own constraints and stops. | Definitions; 3.A.1 |
| Authority or institution | Holder of capacity; formal ownership and actual practical control can differ. | Definitions; 1.3; Authority Map |
| Relationship | Connection through which an input, output, resource, coordination, decision or control flows. | 3.B.3–3.B.6; 4.1–4.7 |
| Operational dependency | Ability to continue, stop, transfer or reverse a function is affected by removing/failing another system. Apply the exact Dependency definition where making that finding. | Definitions; 3.B.2, 3.B.6–3.B.7 |
| Oversight independence | Whether a checking, authorizing, auditing, stopping or reviewing function meets the applicable independent conditions and has actual lawful capacity to act. | Definitions; 3.A.2–3.A.3, 3.A.7 |
| Common-cause failure | Analytical description of a shared dependency whose loss or control could disable several supposedly independent pathways. | 3.A.7, 3.A.9, 3.C.1 |
| Combined authority function | Finding of consolidated functional authority, subject to applicable evidence standards, not assumed from every connection. | Definitions; Causation Ladder; 4.2, 4.5, 5.4 |

A shared risk can require assessment and correction even when the evidence does not establish consolidated authority. Conversely, an apparently separate vendor, regulator or technical system can be part of a shared authority function when the binding criteria are met. Independence is a relationship relative to the power and function under review, not a permanent label that a body confers on itself.

The map examines existing legal and practical capacity. A repository document, evaluation, protective designation or failure of oversight does not confer authority. Diagnostic findings concerning nonadopters must remain distinct from actual enforcement within adoption (Force and Status; 5.2, 5.5, 7.1).

## 2. Types and direction of relationships

The following types are navigation aids, not new definitions, categories of authority or mandatory map fields.

| Relationship or shared resource | What an evaluator needs to understand | Major existing trace |
|---|---|---|
| Ownership / governance / appointment / removal | Who can direct, replace or dismiss whom, including common beneficial control? | Definitions (Independent, Causation Ladder); 3.A.2–3.A.3 |
| Funding / protected resources | Who approves, pays, withholds, conditions or changes resources? Can findings reduce future funding? | 3.A.3, 3.B.5–3.B.6, 3.C.6 |
| Staffing / expertise / past service | Who provides personnel, privileged knowledge or specialist access? What interests remain after cooling-off? | Definitions; 1.2, 1.7, 3.A.3, 3.B.7 |
| Contract / delegation / outsourcing | Who relies on whose performance, what obligations survive the grant, and can contracts prevent unwinding? | 3.A.8–3.A.9, 4.1–4.2, 4.5 |
| Data / model / decision input | Who controls evidence, criteria, outputs, access, derived artifacts and ability to revoke/invalidate reliance? | Definitions; 3.A.5, 4.3–4.7, 5.1–5.3 |
| Technical / physical infrastructure | Shared authentication, equipment, networks, energy, access, software, records, facilities or critical supply. Can one failure defeat continued independent control? | 3.A.7, 3.A.9, 3.B.6–3.B.7, 3.C.1 |
| Coordination / prioritization | Who aligns decisions, timing, resources, common standards or cross-domain actions; is coordination a separate power? | 3.B.3–3.B.4, 4.2 |
| Reciprocal / economic incentive | Exchanges, dependency-producing arrangements, personal material financial interests, penalty proceeds or return favors. | Definitions (Independent); 3.B.6 |
| Safety / audit / verification | Who detects, signals, checks, actuates stops, independently verifies effect and controls substitutes or evidence? | 3.A.3, 3.A.5, 3.A.7, 3.C.1–3.C.8 |
| Remedy / financial assurance | Who controls complaint, reversal and compensation pathways and whether access survives interruption, insolvency or ending. | 3.A.8, 3.A.10, 4.6 |
| Shared exposure | Whether effects from separate powers combine in the same people/living systems even without shared administrative control. | 2.A.1, 3.A.5, 3.D.5 |
| Reliance by affected persons | Whether lack of practical alternatives or control over essentials makes refusal or exit costly or inaccessible. | Definitions (Material cost, Essential service); 2.B.1–2.B.4, 2.C.3 |
| Succession / retained artifacts | Who can take over a necessary function, transfer records, invalidate outputs and unwind the source power within limits? | 3.A.8–3.A.9, 3.C.1, 3.C.8, 3.D.1, 3.E.6, 4.4–4.6 |

Record direction conceptually: who supplies a function, input or resource to whom; who can change or revoke it; who relies on the result; and who can independently control or verify the effect. For example, an auditor receiving information from an authority is not necessarily independent merely because the auditor works for a different institution. The definition prohibits reliance on the authority for data or operations; reproducing and accessing evidence independently is essential. The precise interface between necessary evidence about an authority and prohibited evidence dependence is an assessment question, not permission to reinterpret the definition.

The 7.4 operational surface map and ledger provide a source of evidence about structural dependencies. This architectural view is not a second operational map or a requirement to catalog every ordinary supplier in the world. The relevant scope follows actual function, control, evidence, effects and the specific source requirements.

## 3. Small units, redundancy and coordination

The current framework already contains a joint structural design test, rather than independently maximizing the number of small institutions or minimizing the number of connections.

| Existing protection | Required relationship or limit |
|---|---|
| 3.A.1 — Grant one narrow power | An independent finding before grant on feasible smallest capable unit, redundancy, coordination, interfaces and resource limits. Evidence must compare feasible smaller structures; familiarity/convenience/lack of evidence is not adequate. |
| 3.B.2 — Smallest capable unit and redundancy | Use the smaller capable structure. Necessary functions must be independently supplied or transferable without shared control; practical replacement/dissolution remains feasible. Where a single provider is unavoidable, the specific alternatives are a tested transfer plan to public/community control or mutual aid each party can leave at will. |
| 3.B.3 — Coordination and aggregation | Coordination reducing independent stoppability is growth; aggregation reducing stoppability rejected, regardless of efficiency. Alignment/prioritization mechanisms evaluated as separate power sources. Combining authority, data or jurisdiction across domains creates a new structure independently reviewed and separately authorized. |
| 3.B.4 — Interfaces, scarcity and local stops | Narrow explicit interfaces, no compulsory cooperation beyond own authorization, independently justified conservative limits on power-bearing structures and direct interfaces, preserving redundancy/replaceability and avoiding entrenchment. Raising a limit requires specified re-entry and combined review. |
| 3.B.5 — Resource caps | Normally numeric caps for each power, with automatic narrowing or ending on excess. The express 3.A.4 minor-power exemption remains; no additional exemption implied. |
| 3.B.6–3.B.7 — Capture and anti-entrenchment | No structural dependencies that undermine independence or prevent removal; disclose relevant dependencies. Where dependency reaches prohibited condition, narrow, divide or make transferable within defined window. |

Authorization of a coordination mechanism or combined structure never authorizes or renews a constituent power. A combined structure cannot continue an operation a constituent must stop or end, subject only to the specific 3.C.5 minimum protection provision. Nor does authorizing a limit on structures/interfaces authorize all individual powers within it.

**Distinguish four situations:**

- Parallel, genuinely independent capacity that can substitute for necessary service.
- Voluntary mutual aid where every party can leave at will and remains independently stoppable.
- Coordination whose mechanism aligns or prioritizes several authorities and must be evaluated separately.
- Integration or aggregation that reduces independent stoppability, which the current rule rejects.

These are analytical examples; do not treat any one label as a finding without evidence. In particular, redundancy is not merely multiple providers on paper if they share an indispensable controller or infrastructure.

### Structural trade-off already present

Independent redundancy may need extra capacity and some narrow interfaces. More interfaces may increase dependency, complexity and opportunities for expansion. Strict numerical scarcity could entrench incumbent providers or make redundancy impossible if applied incorrectly. The source requires the authorizing findings to preserve these concerns together, rather than declare one automatically decisive (3.A.1, 3.B.2–3.B.4).

The founding Reasoning calls for conservative scarcity and default non-cooperation. The current core accommodates specific necessary cooperation within grants and under the exact constraints above. How to demonstrate compatible limits consistently remains an assessment question, not a proposal to loosen any of them.

## 4. Independence and common control

### Existing conditions

The definition of Independent requires the body not to be funded, appointed, removable, staffed or controlled by the authority concerned or persons benefiting from the power's continuation; not reliant on that authority for data or operations; and not party to reciprocal/exchanged arrangements. Past service requires a published cooling-off period with an independently set common minimum and longer period where conflicts or dependencies persist. Elapsed time alone does not establish independence.

External validation similarly requires independent entities, not correlated, dependent or operationally aligned entities treated as independent validators. Apparent separation and duplicate confirmation are insufficient.

| Assessment question | Applicable protection |
|---|---|
| Can the authority select, remove or condition its authorizer or oversight body? | 3.A.2 prohibits self-authorization, choosing a favorable body and structural control over renewal. 3.A.3 requires independently established oversight and no control by supervised authorities over participation/selection/exclusion/replacement. |
| Is the authorizer empowered to refuse, narrow or shorten? | 3.A.2 requires actual authority, affected-person hearing, recorded findings, stoppability and independent challenge. A recommendation-only body is not enough. |
| Is oversight under independent control of its own function? | 3.A.3: narrow, fixed-term functions bound by the requirements, independent of supervised powers/institutions and one another's control, subject to stop/challenge and independent review. No self-authorization and no further authorization chain required. |
| Who funds and staffs evidence gathering and oversight? | Definitions; 3.A.3 protected resources and qualified public funding; 5.1 independent evaluation. |
| Can financial incentives undermine the holder or decision-maker? | 3.B.6 requires disclosure and divestment or recusal from every affected decision for relevant personal financial interest; separates penalty proceeds from the authority and controlling bodies; restitution to harmed people is not penalty proceeds. |
| Can independent testers obtain reproducible evidence without the reviewed authority controlling disclosure or verification? | 3.A.5, 3.A.7, 3.B.8, 5.1–5.3; protected access may change disclosure form but not effective independent evaluation. |
| Who can detect and verify loss of independence, replace a failed function and act on time? | 3.A.3: preidentified check/decision body, harm-based time limit, predesignated independent substitute and replacement on established loss. |

### Specifically permitted arrangements — retain their limits

- **Public funding (3.A.3):** not funding by the authority concerned only if the whole-term funding is set in advance, not reducible/withholdable/conditional in term, not paid through or approved by supervised authorities/officials or continuation beneficiaries, and none controls funding, appointments, removal, staff, investigations, findings or decisions. A subsequent funding reduction because of findings is retaliation. Every other independence condition applies; 3.A.7 remains unchanged.
- **Panels chosen by lot (3.A.2):** the specified member-governed/self-governing bodies may use a panel drawn from people subject to the power on the stated eligibility/exclusion terms. The lottery, size, funding, staff and evidence access must be independently provided; ordinary equal-term benefits/services and owed redress have the specific treatment in the rule. The panel must be able to obtain evidence independently, subject to appeal; force/confinement requires advance-designated independent confirmation. Rotation at no more than two consecutive renewals; panels from the same process count as one body for this limit.
- **Minor powers (3.A.4):** the limited lot-or-election alternative for an authorizing body excludes operators and anyone paid by the institution and preserves independent appeal and all other 3.A.2 conditions. Its eligibility gate remains intact; it is not a general relaxed independence rule.

Do not generalize these specific arrangements into broad exceptions. The framework does not require inventing another body whenever independence is difficult. The conditions for formation and independence of the specified oversight functions are the boundary of the chain (3.A.3). A failed formation is not a valid temporary substitute.

### Loss of independence during operation

Credible evidence of material loss is referred immediately to the independent decision body named under 3.A.3. A bare objection is not proof of capture. Where required independence can no longer be demonstrated, the predesignated independent substitute acts immediately. Established loss requires replacement; a stopped power is not restored by review. Where neither primary nor substitute qualifies, the dependent operation pauses under 5.2 or stops when 3.A.7, 3.C.3 or another rule requires it. The supervised authority cannot appoint itself or its own substitute, decide its own challenge, or extend limits. Record the actual failure under 3.C.8.

## 5. Common-cause failure and independent stops

A useful engineering analogy is the difference between two visible circuit breakers and two truly independent ways to interrupt an energized circuit. If a shared component can defeat both while the circuit continues to operate, the apparent redundancy is not the required protective capacity.

3.C.1 already addresses this directly: no single dependency may disable every stop path for an operation that remains capable of continuing. Multiple independent pause paths close to the point of effect, external stops that do not depend on cooperation, and a stop capability that keeps pace with speed are required.

| Dependency to examine | Existing test or protection |
|---|---|
| Operator consent, credentials or physical access | 3.A.7 requires demonstrated existing lawful independent means, access, resources, evidence and verification, including when operator refuses; at least one stop path held by a body not funded, appointed or removable by authority. |
| Shared infrastructure or administration across stops | 3.A.7 test under foreseeable shared dependency failure and check actual paths meet harm-based cessation limits; 3.C.1 prohibits single dependency defeating all stops while operation continues. |
| Primary checking/control function misses time limit | 3.A.3, 3.C.3 predesignated independent substitute, immediate action, remaining time limits and defined defaults. |
| Dependent effects can continue after source stop | 3.A.7 maximum time to verified cessation covers detection, transmission, action and dependent effects; 3.C.8 requires actual independent confirmation across systems, contractors and derived outputs. |
| Independent essential-service controller shares failed resources | 3.A.9 tests simultaneous operator, primary oversight and foreseeable shared-dependency failure, including alternate and independent substitute; 3.C.5 independent minimum function only. |
| Migration or transfer removes a working stop before risk disappears | 3.C.1 every applicable path remains effective throughout transition; retirement only when effect no longer capable of continuing or authorized successor controls it with independently verified tested equal/greater protection. |
| Faster operation or propagation | 3.C.1 stop paths increase with speed; 3.A.7 independent maximum cessation times remain short enough to prevent irreversible harm/threshold crossing; where stopping cannot protect, prevent before operation (3.D.2). |
| A live test would itself cause harm | 3.A.7 and 3.A.9 allow representative test with independent supporting evidence; not an untested assertion or an authorization to create harm. |

**Existing consequences:** Before grant every required stop path must be clear, tested and working, at least one external. During operation, if no required external stop meets the standard, the whole power loses authorization and stops; if an external stop still meets it but another required stop path fails, only the operation dependent on that path loses authorization and stops. Re-entry is required, not merely repairing the broken path (3.A.7, 5.5). Minor-power status exempts the exit rehearsal duty alone, not stop path testing (3.A.4, 3.A.7).

A common cause might be shared technical infrastructure, shared physical access, a single person or controller, a data gatekeeper, reciprocal funding or lack of actual lawful authority. Counting bodies or devices is not enough to determine functional redundancy. Some shared components may fail in a way that stops the operation safely; assess the conditional effect in 3.C.1 rather than declare every shared component prohibited.

### Essential-function continuity is not continuity of the old power

3.A.9 requires evidence *before authorization* of an independent competent alternate controller/successor and independent substitute where ending, pausing, stopping or expiry could breach a Floor. Identify existing lawful authority, access, personnel, resources, records, dependencies, times and tested control without old operator cooperation. Each power in the arrangement has its own lawful basis, grant/limits and term. A promise of later readiness is insufficient.

3.C.5 limits continuation to the smallest separately lawful protective function, under independent control, while the harmful operation stops. Its controller, time, successor, review and failure rules remain applicable; no admission into confinement or resumed harmful operation follows. The separate active protective-operation timing provision applies only under its expressly specified conditions, not to any essential service or emergency generally.

If the alternate and substitute cannot act, use 3.C.8: identify actual available lawful routes, record required and actual outcomes separately, preserve evidence and remedy, publish protected failure/risk information and notify competent independent bodies. No invented controller, continued authority, delayed deadline or unsupported assertion of safety.

## 6. Dependencies across time, replacement and ending

The question is not only whether a power is reasonably independent today. Can the function be removed or transferred without binding tomorrow's people, institutions or powers?

| Temporal dependency | Existing constraint |
|---|---|
| Debt, contract, easement, exclusivity, data arrangement or other dependency beyond current term | 3.A.8: individually listed and approved; pass with function to any successor; no restrictions on pause/stop/narrow/end or compelled renewal. Nonfinancial arrangements terminable penalty-free at term end. |
| Durable infrastructure financing and worker pensions | 3.A.8 permits longer financial obligations for these specified purposes if conditions met and segmented revisably per 2.D.7. Not automatic renewal or permanent power. |
| Locked data formats, automatic renewal and exit penalties | 3.A.8 prohibits them; replacement feasible within one term. Nonconforming obligation is an irreversible effect under 3.D.2. |
| Exclusive skills, data, contracts, technical infrastructure | 3.B.7: no advantage that makes replacement harder than at authorization; narrow, divide or make transferable when prohibited dependency reached. |
| Self-created demand / necessity | 3.B.7, 3.E.3: no anchoring a power by solving problems it helps create; continued necessity requires independent evidence and degradation/reduction, not momentum. |
| Planned end | 3.A.9: resources, access, schedules, dependency unwind, records, transfer/retirement, delegated authority and derived outputs; prove feasible in advance within specified maximums. |
| Continued remedies and protected funds | 3.A.8–3.A.10, 2.A.1: enduring obligations including financial assurance and specified safe material handling/disposal arrangements with independently accessible resources, not perpetual authority. |
| Expiry, transfer or withdrawal | 3.E.1, 3.E.6–3.E.7, 7.1: no renewal by continuity, no residual old power, responsibilities and protective conditions survive as specified; moving a power to nonadopting entity does not remove it from adopted coverage. |

A function's continuing social benefit, a legitimate obligation to workers or a surviving entitlement need not mean its current holder continues. Similarly, a protection for a living system may endure even though the power enforcing that protection must expire and be replaced or renewed under its own terms.

Author clarification carried forward: a structure needing unplanned compensating interventions to remain safe is oversized; planned medical/firefighting actions and tested safety mechanisms are part of the designed function and are not themselves the defect. Dependency analysis should distinguish workable planned protection from continuous exceptional effort or reliance on a heroic operator (1.2).

## 7. Functional continuity, downstream effects and anti-evasion

Part IV provides a substantive existing closure mechanism for power that moves through relationships. This map links to it rather than transferring, consolidating or rewriting it. Keep the existing SCBP-04-Anti-Evasion-Map intact until the broader architecture is assessed.

| Existing mechanism | Relationship it addresses |
|---|---|
| 4.1 — General closure and shared responsibility | Functionally equivalent effects cannot evade limits through changes to structure, names, sequence, intermediaries, delegation, coordination or technology. Chain participants cannot disclaim responsibility by formal separation, technical role or lack of final decision. |
| 4.2 — Fragmentation and functional continuity | Shared coordinated authority functions and functionally continuing systems assessed as whole functions, including contractors, subsidiaries, time periods, jurisdictions and ownership changes. Continuity of scrutiny is not continuity of permission. |
| 4.3 — Indirect authority | Outputs producing operationalized compulsion or directive-equivalent control at scale. Advice or ordinary influence failing the definition may be recorded as influence-bearing and monitored, not automatically classified as authority. |
| 4.4 — Derived outputs and laundered data | Inherited constraints, expiry, purpose, auditability, reversibility and downstream obligations on outputs materially shaped by authority. Transformation or transfer does not remove them; removal/invalidation/reversal unless independently reauthorized through full review. Data about people received from nonauthority source is collected by receiving authority. |
| 4.5 — External systems | No use of vendor/partner/foreign/private/technical system to produce prohibited results indirectly; functional-equivalence and reliance conditions determine treatment as part of authority. |
| 4.6 — Propagation duty | Recipients, republishers, caches, transformations, operationalizers: notice, purge/correct, certify, preserve auditability and prevent continued reliance on invalidated effects. Journalism, historical archives and person's own copies excluded from this duty. |
| 4.7 — Proxies | No substitution for prohibited variables, classifications, restrictions, actions or effects by reproducing them through model features, signals or other artifacts; Causation Ladder applies. |
| 4.8 — Interpretation abuse | Formal compliance does not validate an interpretation that materially violates purpose, increases practical authority, reduces stoppability, weakens reversibility, avoids expiration or conceals authority effects. |

Shared responsibility for compliance is not proof that every contractor or every recipient has identical control, the same harm contribution, or the same applicable obligations. Assess the particular function, adoption, actual reliance, defined authority and relevant evidence. Mere similarity of outcomes is not sufficient for a structural identity finding.

### Existing Causation Ladder

| Tier (strongest to weakest) | Evidence |
|---|---|
| 1 | Formal control |
| 2 | Contractual dependency |
| 3 | Data dependency |
| 4 | Operational reliance |
| 5 | Shared decision criteria |
| 6 | Statistically demonstrated proxy effect |
| 7 | Residual correlation |

State the tier and limit the strength of the finding to the evidence. Consolidated authority or prohibited proxy findings require tier 5 or stronger (1–5); tiers 6–7 alone support recorded concern and evidence request. Similar outcomes from different causes are not equivalence. The burden on an adopting authority to rebut begins after sufficient tier evidence, not as a substitute for establishing the tier.

The definition also identifies findings that outputs are operationalized by another under 4.3(a) as subject to the ladder. Its express minimum-tier sentence names consolidation and proxies; the earlier SCBP-04/SCBP-05 limb-(a) discrepancy identified in the reverse map remains an open consistency question. Do not silently select a new threshold or resolve it by inference.

A finding of a system's own outputs as directive-equivalent under Authority limb (b) rests on practical effect and does not require a tier. Independent disparity review under 2.D.10 does not require a tier either. The ladder governs specified structural findings, **never stopping**.

Distinguish evidence of a dependency or combined harm that must be accounted for from a finding of a shared authority function. The Harm Map covers common exposure and contributions under 3.A.5 and 3.D.5. These provisions do not grant powers over another jurisdiction or justify waiting for attribution before stopping a confirmed trigger.

## 8. Evidence and consequences

### What is already required to be visible

- 3.B.6: disclose structural dependencies that could undermine independence, interruptibility or reversibility; personal financial conflicts on public record.
- 3.B.9: existence, boundaries, operation sufficiently visible to affected people and independent evaluation; reasons and expiry for withheld details, subject to independent review.
- 5.1–5.3: reproducible evidence, unrestricted independent evaluation capability including protected access where appropriate, full declaration of inputs materially influencing outcomes. For adopters, missing proof is failure of the applicable duty; undeclared influence and failure to demonstrate input completeness have the specified pause consequence. Nonadopter insufficiency is compliance not demonstrated absent affirmative evidence of violation.
- 7.4: structural dependencies and expenditures/resource/renewal/stop summaries, operational surface map, threshold registry and structural failure-mode record; recording failure never permits continuation.
- 3.B.8, 3.E.2–3.E.3, 7.7: independent drift review, stop-path tests, current-vs-original grant comparison, necessity/decline, renewal warning signs such as reduced external auditor participation and interpretation concentrated in fewer hands.

Evidence can be protected for privacy/security without eliminating the ability to evaluate. Maintaining an architecture view does not authorize collecting personal information or exposing witnesses (2.D.11–2.D.14, 5.1, 7.5).

### Different failures have different consequences

| Independently established condition / applicable proof failure | Current consequence to trace — not a replacement trigger table |
|---|---|
| Proposed unit cannot demonstrate smallest capable structure, required redundancy, safe termination or independent stop paths | No authorization where required findings/readiness missing (3.A.1, 3.A.7, 3.A.9). |
| Coupling increases power by reducing independent stoppability | Expansion limits apply; aggregation reducing stoppability rejected (3.B.3); unauthorized growth stopped (3.B.1). |
| Prohibited entrenchment | Narrow, divide or make transferable within defined window; review determines how, not whether (3.B.7). |
| Loss of required independence or oversight failure | Independent substitute/replacement; dependent-operation pause or specified stop if neither qualifies (3.A.3, 3.A.7, 3.C.3). |
| Manipulation of metrics, delayed disclosure or restricted audit access | Affected operation pauses pending independent review. Falling stop signals while activity grows triggers review completed within 30 days; if suppression found, pause (3.B.8). |
| Required stop path fails | Whole-power or dependent-operation stop and re-entry depending on available external path, as specified (3.A.7). |
| Continued/propagated invalidated effect | Independent cessation verification and propagation correction; record actual status/failure rather than assume effect ended (3.C.8, 3.D.1, 4.4–4.6). |
| Correction not completed within its window, or safeguard bypassed/disabled/ignored | Ending under 5.6 or 5.7 respectively, including specified other powers used in a bypass; separately lawful essential protection under 3.C.5 where applicable. |
| Findings at renewal | Drift uncorrected, recurring causes without effective verified correction, or failed path not repaired and tested within correction window bar renewal. Renewal does not approve growth, reset history or override stopping/ending (3.E.2). |

For a nonadopting authority, distinguish recording a failure from executing an enforcement action. For any required intervention, distinguish legal/authorized capacity, required consequence, actual execution, continuing effects and independently verified state (3.C.8). A notice, order or intention is not a physical or procedural fact of cessation.

## 9. A small-city example and the evaluation record

Continue the prior fictional water-service example, not an actual city or proposed governance structure.

| Apparent arrangement | Dependency question | Existing protection to consult |
|---|---|---|
| Two treatment providers | Do they both depend on one controller, exclusive equipment supply or infrastructure that cannot be replaced? Is parallel operation genuinely independent? | 3.B.2, 3.B.6–3.B.7 |
| Independent monitoring and independent stop bodies | Both use the same operator-controlled credentials and measurement feed. Could access be revoked while treatment keeps running? | Definitions (Independent); 3.A.3, 3.A.5, 3.A.7, 3.C.1, 5.1 |
| Shared allocation mechanism | Does synchronization create a separate power? Can each supplier exit independently, and can the coordinator override a local stop? | 3.B.3–3.B.4 |
| Vendor billing and scoring | Do outputs compel access decisions or continue after cancellation/correction? Is a common function being fragmented by contract? | 4.1–4.7; 3.C.8 |
| Long infrastructure contract | Can it transfer to a new provider without compelled renewal, loss of records/access or penalty that prevents ending? | 3.A.8–3.A.9, 3.B.7 |
| Emergency alternate supply | Does alternate controller have actual lawful authority, resources, access, independent stop paths and substitute if operator and main oversight fail together? | 3.A.9, 3.C.5, 3.C.8 |
| Two otherwise independent providers drawing on the same living system | Independent providers' ecological impacts may combine. No evidence of shared control is necessary to assess cumulative exposure. | 2.A.1, 3.A.5, 3.D.5 |

Electrical analogy: two circuits connected to the same disabling element may appear independent until that element fails. But the wiring diagram needs to show more than cabling: permission to access the breaker, power to actuate it, independent observation of whether it operated, and the consequences of loss of the shared supply. Likewise, adverse effect in another system matters after a nominal stop.

### The evaluation record as the user's catalog

The author intends to keep the Power Evaluation as **the record**, with Witness Reports as a practical way of demonstrating value and bringing in human evaluators. This map need not become another form. It suggests lookups to investigate against existing materials:

| Practical lookup | Existing map / evidence |
|---|---|
| Who controls this specific function or decision? | Authority Map; Definitions; 3.A.2–3.A.3; 4.1–4.3 |
| What is its permitted envelope, and what other powers are linked? | Power Map; 3.A.1, 3.B.1–3.B.5, 7.4 |
| How can related powers affect the same people or living systems? | Harm Map; 2.A.1, 3.A.5 |
| Which shared inputs or controllers could undermine actual independence or stoppability? | Dependency and Independence Map; 3.A.3, 3.A.7, 3.B.6–3.B.7, 3.C.1 |
| Who can independently enact and verify a stop if ordinary systems fail? | 3.A.7, 3.A.9, 3.C.1–3.C.8; protective mechanisms view to follow |
| What persists after end, transfer or invalidation? | 3.A.8–3.A.10, 3.C.8, 3.D.1, 3.E.6, 4.4–4.6 |
| What evidence supports the finding and its scope, and what remains unproven? | 5.1–5.4 and applicable Causation Ladder; reported versus verified facts |

This is a conceptual lookup table, not a new data schema or audit that the existing Power Evaluation implements all of it. A person affected should be able to find out who holds the power, what it may do and how to use protection without building the dependency graph themselves. The evaluator may need more evidence; the maintainer needs traceability to every particular protection. Each can use the same underlying architecture, with different views rather than duplicated rules. This is the implication of the author's catalog analogy, not a decision to implement a new interface.

## 10. Assessment and questions

### What is already present

- Functional rather than organizational boundaries, including indirect and delegated authority.
- Smallest capable units, independent redundancy, conservative interfaces and separate examination of coordination.
- A concrete definition of independence addressing financial, governance, staffing, data, operational and reciprocal control.
- Protected resources, independent formation, review and predesignated substitutes; tested lawful control and verification including foreseeable common-cause failure.
- Limits on entrenchment, enduring contractual dependence and exclusive assets; ending and transfer readiness before grant.
- Closure across shared functions, vendors, proxies, derived outputs, succession and invalidated downstream effects.
- Independent, reproducible evaluation and consequences for inadequate evidence, lost protection and recurring failure.

The existing provisions are distributed but the architectural goal is clear: a power must be separable in **practice**, not just distinguished on paper.

### Questions to retain before design changes

| Question | Trace and rationale |
|---|---|
| How should one map a chain of contractors and subcontractors without mistaking mere participation for a finding of consolidated authority? | Definition of Authority/Dependency, Causation Ladder, 4.1–4.5, 5.4; preserve shared responsibility and practical function while distinguishing demonstrated tier and actual role. |
| Where does a necessary ordinary service interface become prohibited reliance or entrenchment? | 3.B.2–3.B.7; verify removal, practical alternatives, independently stoppable units and narrow interfaces. Do not create a blanket ban on suppliers or cooperation. |
| Can the existing independence definition be consistently evaluated for data, operational access and common public infrastructure? | Definitions; 3.A.3, 3.A.7, 5.1; distinguish provision of evidence about a power from controlling the means to independently obtain/verify it. No new exception. |
| How can funding, appointment, staffing, reciprocal interests and beneficiary conflicts be followed to practical control? | Definitions (Independent, External validation); 3.A.2–3.A.3, 3.B.6; preserve exact funding and minor/lot panel provisions and continuing interest checks. |
| How do we verify the balance of structural scarcity, independent redundancy, smallest units and prevention of incumbent entrenchment? | 3.A.1, 3.B.2–3.B.4; compare alternative structures and combined effects, not just the number of bodies. |
| Do the existing protective tests exercise the full path from independent detection to verified cessation through foreseeable shared failures? | 3.A.7, 3.A.9, 3.C.1, 3.C.8; actual control and actual verification, including substitutes and harm-compatible representative tests. |
| Do contracts, data portability and derived-output invalidation permit replacement within the required times? | 3.A.8–3.A.9, 3.B.7, 3.D.1, 4.4–4.6; test both handover and cessation, with evidence protected under 2.D.14. |
| Are independence loss, safeguard failure, stop-signal defaults, essential continuity, correction and ending navigable as distinct triggers? | 3.A.3, 3.A.7, 3.C.3, 3.C.5, 3.C.8, 5.6–5.7; protective/state maps should expose exact rule, time and consequence without erasing conditions. |
| Are the Causation Ladder's scope and minimum tiers consistent across SCBP-04 and SCBP-05? | Unresolved limb-(a) wording from reverse map; evaluate source consistency separately from combined-harm and stopping evidence. |
| Can users find the one applicable protection or evidence request without learning the entire architecture? | 1.7, 2.C.1–2.C.2, 3.B.9, 5.1, 7.4; test ordinary-person, evaluator and maintainer tasks. Reuse evidence and links before considering normative consolidation. |

### Working conclusion

The dependencies reveal why the Authority, Power and Harm Maps cannot be read entirely in isolation. Even a small, individually authorized power can become difficult to constrain if its control, evidence, infrastructure or replacement is shared with another power. Even without common control, separate powers can contribute to combined harm. The source recognizes these as different kinds of problems and already supplies many corresponding protections.

The organizational design opportunity is to expose those relationships without requiring readers to reconstruct them by following dozens of provisions. The map is analogous to catalog metadata, not another book the ordinary affected person must read first. The author decides later whether and how to combine the views into a single SCBP-04-Maps document.

**Next analytical step:** the Protective Mechanisms Map — protected condition, observable trigger, detection, signaling, checking, independent actuation, substitutes, timing, verified cessation and the interfaces to correction and essential continuity. Then detail the lifecycle and repair views, and compare against SCBP-05 and the existing evaluation materials. Retain partial distinctions and outstanding evidence questions; do not make a redesign decision yet.

No source requirements, existing maps, evaluation forms, or repositories have been changed. The relationship types, table organization, illustrative example and lookup view are preliminary analytical choices. The foundational and reverse maps remain the fuller traceability references; exact clause applicability and preservation of every protection remain to be verified before any normative reorganization.
