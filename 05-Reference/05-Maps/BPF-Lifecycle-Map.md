# BPF Lifecycle Map — Preliminary Architectural View

**Non-binding discussion document · 2026-12-29 · No requirements or repository changes.**

## Purpose

Make visible **when a power may begin, continue, contract, interrupt, return, expire or permanently end, what evidence and review govern each transition, and what remains after the power itself is gone.**

This is the sixth architectural view following the Authority, Power, Harm, Dependency and Independence, and Protective Mechanisms Maps. It maps the lifecycle of an individual power under the existing requirements. In addition, it distinguishes that lifecycle from adoption by an institution, the lifetime of a protective designation or obligation, and the lifecycle of the framework's own editions.

Source baseline:

| Source | Identity and status |
|---|---|
| [BPF Reasoning](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/3-Understand-the-Framework/BPF-Reasoning.md) | Founding non-binding text, blob `10de486866ae8f12a868dda18f082701bcf36afa` |
| [SCBP-04 Core Requirements](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-04-Core-Requirements.md) | v1.0.2 development proposal, 2026-12-26, blob `668d93fce9d07b8bfc7d5aad74afe88f7c99faea`; not canonical, in effect or adopted per header |
| [SCBP-05 Testing Protocol](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-05-Testing-Protocol.md) | v1.0.2 proposed guidance, 2026-12-26, blob `2abd2c9f12f71b904cc9558ec16a6fb45bfe9f9a`; not adopted |

All numbered requirements below refer to that pinned SCBP-04 baseline. SCBP-05 guidance does not change the requirements. Its checks and fictional cases are references, not performed tests. Companion maps retain the fuller rationale and crosswalks. The author's humorous archaeology piece is useful context about human oversight, file sprawl and semantic drift; it is not a normative source or verified account of historical requirement identifiers.

The state labels, transition groupings, conceptual diagram and example are analytical aids only. They are not new defined terms, a new formal state machine, a replacement authorization procedure, changes to the evaluation form, or a protection-preservation certification. Exact prerequisites, authorities, triggers, timings and consequences in the source remain controlling.

## Navigation

1. [The thing that has a lifecycle](#1-the-thing-that-has-a-lifecycle)
2. [Conditions and transitions at a glance](#2-conditions-and-transitions-at-a-glance)
3. [Before a power begins](#3-before-a-power-begins)
4. [Continuing operation, change and relief](#4-continuing-operation-change-and-relief)
5. [Pause, stop, narrowing and ending](#5-pause-stop-narrowing-and-ending)
6. [Renewal, re-entry and term boundaries](#6-renewal-re-entry-and-term-boundaries)
7. [Actual ending, transfer and surviving obligations](#7-actual-ending-transfer-and-surviving-obligations)
8. [Concurrent timelines and review routes](#8-concurrent-timelines-and-review-routes)
9. [Adoption and the lifecycle of the requirements](#9-adoption-and-the-lifecycle-of-the-requirements)
10. [Example, record and SCBP-05 interface](#10-example-record-and-scbp-05-interface)
11. [Assessment and questions](#11-assessment-and-questions)

## 1. The thing that has a lifecycle

BPF Reasoning rejects continuity as a justification. Powers begin narrowly, remain interruptible and reversible, expire ordinarily, and can end without a successor. The framework's founding concern is that no authority continues by momentum, convenience, self-produced necessity, familiarity or identity.

SCBP-04's definition of Power makes the **specific function**, rather than the institution, the unit authorized, bounded, renewed, paused, stopped, narrowed and ended (Definitions; 3.A.1). A single institution may hold several distinct powers. Combination, coordination, delegation and functional continuity can require additional scrutiny or separate authorization, not automatic transfer or extension of constituent powers (3.B.3–3.B.4, Part IV).

A single lifecycle status would obscure several distinct matters:

| Dimension of current status | Question |
|---|---|
| Adoption and binding edition | Has the authority adopted BPF? Which edition applies to this authorization and which duties already apply? |
| Authorization | Is there a valid, current, specific grant? What function, limits and term does it cover? Was it paused, stopped, narrowed, expired or ended under an applicable rule? |
| Eligibility / conditions | Are required prerequisites and any minor-power relief still independently demonstrated? |
| Actual operation and effects | What can the power do now, what activities continue, and what effects remain in dependent systems? |
| Protective readiness | Do the required independent stop paths, controller/substitute arrangements and independent remedies actually work? |
| Evidence / findings | Which facts are independently supported, which are reported, and which are unknown? |
| Continuing obligations and protected conditions | What remedy, reversal, evidence, contract or protective designation persists despite termination of the grant? |

These dimensions are a way to read the source, not extra reporting requirements. In particular, under 3.C.8 the required consequence, authority to execute it, actual execution, continuing effects and independently verified state must not be conflated. Loss of authorization is not evidence of actual cessation; absence of proof of cessation is not affirmative proof that operation continues.

The framework has adopted, diagnostic and normative force (Force and Status). This map's operative transitions describe applicable requirements for an adopting authority, subject to 7.1 and actual lawful means. For nonadopters, record the corresponding finding and observed status separately, not a BPF-executed stop. The Floors and the specified other normative provisions are claims, not grants of authority. Neither a map nor an evaluator creates new lawful capacity.

## 2. Conditions and transitions at a glance

The following is a conceptual reading of the major paths. It is intentionally not an executable state-transition engine.

```text
Proposed specific power
    -> independent evidence / prerequisites / authorization decision
       -> refused or requirements not demonstrated: no valid grant
       -> authorized within its defined envelope and maximum term
            -> operation only while applicable prerequisites hold
               |-> narrowing under applicable rule
               |-> pause -> trigger resolved (if still lawfully authorized)
               |         -> confirmed trigger / specified default: stop
               |-> actual defined crossing: stop at once
               |-> term ending -> affirmative compliant renewal
               |              -> no completed renewal: expires / stops
               |-> basis ends / required ending / missed correction / bypass: end
            -> stopped or expired -> full re-entry where permissible
            -> ended -> no reinstatement; any replacement is distinct

Across all applicable paths: independent protection, actual cessation
verification, downstream effects, surviving obligations and evidence.
Where stopping would itself breach a Floor: only the separately lawful
minimum protective function under the specific conditions of 3.C.5.
```

**Do not read the diagram as permission to move from any pause back to operation, or any ending back to re-entry.** Resolution of a pause has to satisfy that rule's trigger condition and all other continuing authorization requirements. A confirmed stop or expiry requires full re-entry (Definitions); an ended power is permanently terminated and reinstatement is not presumed. Repairing a stop path is not authority to restart. The diagram does not reduce an institution's adoption to one power's status or equate a separate minimum function with its interrupted predecessor.

### Existing defined terms

| Term | Existing function in the lifecycle (Definitions) |
|---|---|
| Authorization | Affirmative recorded decision permitting a defined power to operate within specific limits and maximum term; not transferable. |
| Renewal | New decision for a power whose term is ending, on present evidence; never automatic or presumed. |
| Re-entry | Full authorization decision as though new, required to return after stop or expiry or to loosen a limit. After stop, show its cause has been addressed. |
| Pause | Immediate temporary halt of particular power/operation until the condition named by the trigger is resolved. |
| Stop | Halt after defined threshold crossing or confirmed trigger fact; return only through re-entry. |
| Narrowing | Reduction of scope, duration, reach, speed, intensity, resources, opacity, dependency or downstream impact, decided by authorizing body or required by the rules. |
| Ending | Permanent termination including removal, invalidation or reversal of downstream effects, subject to 2.D.14 and 3.E.6. |

A particular operation, term, authorization decision, institution, enduring condition, record and underlying power/function can have different lifetimes. A single field called "active" would not show these distinctions.

## 3. Before a power begins

Authorization is a decision on demonstrated conditions, not a declaration by the holder or a consequence of social need.

| Existing prerequisite | Why it matters | Major trace |
|---|---|---|
| Defined function and holder | Separate, narrow grant; no implied authority from office, institutional membership or another domain. | 3.A.1, 3.B.1 |
| Independently established decision/oversight | Actual authority to refuse/narrow/shorten, other 3.A.2 findings, affected-person hearing, independent formation and substitutes under 3.A.3. | 3.A.2–3.A.3 |
| Applicable structural constraints | Smallest demonstrated capable unit, feasible smaller alternatives, redundancy and replaceability, coordination, interfaces and resource limits. | 3.A.1, 3.B.1–3.B.5 |
| Harm assessment and limits | Applicable categories, failure to protect, combined harms, independent classification and thresholds, warning baselines, nonparticipant protections and non-trading. | Part II; 3.A.5–3.A.6, 3.A.11–3.A.12 |
| Stop paths and evidence | Define and test each required path, independent lawful means and substitutes, harm-based end-to-end maximum time, including shared failures and refusal. | 3.A.7, 3.C.1 |
| Ending and essential-function readiness | Feasible unwind/transfer plan, independently demonstrated ready lawful alternate and substitute where stopping would breach a Floor. | 3.A.8–3.A.9, 3.C.5 |
| Remedy and assurance | Workable, funded independently accessible process with proportionate verified assurance; survives termination. | 3.A.10 |
| Independent early review | Petition threshold and separate pattern-review conditions, their independently assessed attainability, reviewing body confirmation and independent pattern assessor. | 3.E.5 |
| Maximum term and other preset limits | Applicable term risk determination, time limits, evidence and edition; no undefined required limit may be treated as permission. | Interpretation; 1.6, 7.1–7.2 |
| Minor-power eligibility, if claimed | All 3.A.4 conditions independently demonstrated; only the specific stated relief, not generalized waiver. | 3.A.4, 3.A.10, 7.2 |

This table is a major-prerequisite view, not a full authorization checklist. Every applicable requirement and specific provision still governs, including the particular evidence burdens in Part II and Parts IV/V.

A refusal is not an authorization pending a more favorable decision. 3.A.2 prohibits control of authorizer selection and changing body to obtain a more favorable result. A power refused by one body may come before another only through re-entry. A proposed function with unknown required readiness cannot assume a grant, and a power without a valid current authorization must stop under 5.5, subject to exact 7.1 transition provisions and 3.C.5.

The independence requirement does not create a new, endless authorization hierarchy: 3.A.3 expressly bounds the formation and operation of the oversight functions and requires no further chain above them.

## 4. Continuing operation, change and relief

### Authorization is a continuing constraint, not a one-time pass

3.E.2 requires continuing demonstration of harm and structural compliance for a power to remain authorized and eligible for renewal. The limits, prerequisites, protections and time condition remain effective throughout its term, not only at entry or renewal.

| Change or condition during operation | Existing treatment |
|---|---|
| Drift, capture or material safeguard change | Independent monitoring/review and tests before affected changed operation continues. Do not defer credible drift evidence until renewal or delay required interruption (3.B.8). |
| Uncertainty about harm, conditions or effects increases | Reduce scope and duration; material scope ambiguity pauses under the independently determined process/clock in 1.5. |
| Growth in any of six dimensions, including cumulative increments | Requires new authorization; unauthorized growth stopped (3.B.1). |
| New function, population, territory or system | New power requiring own grant; not expansion by relabeling existing one (3.B.1). |
| Change in restrictive/removal-of-access criteria | Scope change; cannot self-expand (3.B.1). |
| Threshold change | Record justification and impact analysis; tighten on terms 3.A.5 permits, loosen only through re-entry. No threshold can allow Floor violation. |
| Raised structure/interface limit | Loosening requires re-entry of limit-setting power and each power whose authorization is loosened; combined assessment (3.B.4). |
| Resource excess | Normally automatic narrowing held resources to cap or ending (3.B.5); preserve the actual 3.A.4 exemption. |
| Entrenchment / accumulated disadvantage | Narrow, divide or make transferable as required within window (3.B.7); 3.A.6 independently verified early corrective action or timely pause. |
| Material change to harm or evidence | Revise independent classifications/limits as applicable; reassess eligibility and shorter maximum term as required (3.A.4–3.A.5, 7.2). |
| Actual founding assumptions no longer hold / function no longer active | End rather than reinterpret mandate or retain unused authority for future use (3.E.4). |

No favorable performance, urgency, agreement, seniority or expertise widens the power; 1.4–1.6 and 4.8 prohibit such routes. The 7.3 public interpretation log records scope/threshold interpretations, with independent review before widening scope or reducing occasions for stopping; read together with 1.3, 4.8 and 6.1. Clarification or review does not substitute for a required new authorization or re-entry. The exact interface remains a carry-forward question.

### Minor-power status is a condition, not permanent identity

As mapped earlier, 3.A.4 requires all its criteria: no force/confinement, effects not lasting beyond 30 days or resisting ordinary reversal, low-cost substitute or voluntary allocation of an institution-provided benefit, common annual spending limit counting powers serving one function, no confirmed stop/Floor finding/successful review petition/adverse pattern review, and independently evidenced public finding of every reasonably foreseeable harm as low (combined/downstream/failure-to-protect included).

A material change or new evidence requires reassessment. If any eligibility condition can no longer be demonstrated, status is lost automatically; the power cannot continue under the relief until independently authorized on applicable ordinary terms. Loss of status neither delays a pause or stop nor automatically proves every possible ordinary authorization condition is met. The relief is exactly that of 3.A.4: combined authorization, modified independent authorizer conditions, short harm assessment form, resource cap and exit-rehearsal relief, up to five-year term including first, and deletion by schedule. Floors, stop paths and Parts III-C, IV and V remain in full force; independent remedy readiness and assurance follow 3.A.10's separate harm-based determination.

The author previously noted that minor power predates low harm and remains unresolved. This map carries forward the current status transition without redesigning the eligibility gate, prescribing a new classification or granting new relief. If minor status is lost, consider the ordinary term conditions and evidence under 7.2 and all applicable authorization duties; do not assume a minor term or its relief survives.

## 5. Pause, stop, narrowing and ending

The Protective Mechanisms Map contains the fuller detection and independent actuation architecture. This view relates representative triggers to the current transition; no rule is replaced by the table.

| Current condition under the source | Applicable consequence |
|---|---|
| Report of a defined trigger | Immediate pause under 3.C.3 pending independent fact-check; if confirmed stop, if unfounded pause ends subject to continuing compliance. |
| Defined threshold crossed / stop condition occurs | Actual automatic stop at once whether reported or not (3.C.2). |
| Credible uncovered serious-harm pathway | Specific independent confirmation within hours that stated facts if true meet the pathway standard under 3.C.3; subsequent fact-check and default/substitute rules. Pause before irreversible/prevention point as required. |
| Checking body misses time | Substitute acts immediately within applicable remaining limit; if neither acts within applicable limits, existing pause becomes stop and pathway signal takes effect as pause (3.A.3, 3.C.3). |
| Defined early warning / accumulating advantage | Begin correction, independently show cause removed or indicator in limit by window; pause before prevention of harm/loss of stoppability no longer possible (3.A.6). |
| Required external stop paths all fail | Whole power loses authorization and stops (3.A.7). |
| External path works but another required stop path fails | Dependent operation loses authorization and stops (3.A.7). Both stop-path loss cases require re-entry, not mere repair. |
| Loss of required oversight independence / failure of checking or oversight | Predesignated substitute/replacement; dependent operation pauses or stops where applicable if neither qualifies. Record actual failure (3.A.3, 3.C.8). |
| Established metric manipulation, delayed disclosure or audit restriction | Pause affected operation pending independent review (3.B.8). |
| Recurring same harmful cause after claimed correction under 3.D.5 | Pause affected operation until cause independently shown removed; stop on defined trigger, structural action and renewal consequences remain. |
| Retaliation against signal, oversight, reporting or challenge | Narrow implicated power (3.C.6); independently established safeguard bypass has separate ending consequence. |
| Power exceeds limits, repeated or large failures | Narrow, replace or abandon; direct narrowing/ending where limits exceeded, without layers of delay (3.D.4); specific stop triggers still apply. |
| Missing valid/current authorization | Stop; re-entry only where eligible (5.5). |
| Rule labels violation or noncompliance but gives no other consequence | Default adopting-authority pause of implicated operation until corrected within 5.6 limits (Force and Status). |
| Required correction not completed by deadline | End power; do not extend correction window (5.6). |
| Safeguard bypassed, disabled or ignored | End implicated power plus others of same authority used in bypass (5.7); not just fix mechanism. |
| Founding basis no longer holds or no active function | End under 3.E.4 rather than stockpile or reinterpret power. |

The required consequence targets the implicated power and other powers of the same authority shown to be involved, never automatically the institution or only a discretionary agent. Under 3.C.5 a pause or stop addresses the implicated operation, not unrelated powers. Record which of those scopes applies; the 3.A.7 whole-power versus dependent-operation consequences exemplify why scope matters.

### Pause resolution is not renewal or re-entry

The trigger named by the applicable rule must be resolved before the pause ends. In 3.C.3, a check showing the defined reported fact did not occur ends that pause; a false alarm is neither a breach nor a grant of authority. If there is an independent reason the power is unauthorized, expired, subject to a stop, or otherwise must remain paused, the end of one pause does not cure it.

A confirmed stop and expiry differ from pause. The power has no residual authorization to restart the stopped scope; 3.C.2 and 3.E.1 require full re-entry. Review after stopping cannot restore it (3.C.8). Narrowing alone does not restart stopped activity, and the fact of independent correction does not grant new authorization.

### Narrowing is not expansion in another dimension

The source definition includes reduction of scope, duration, reach, speed, intensity, resources, opacity, dependency and downstream impact. Early review, resource excess, structural entrenchment, failure, uncertainty and retaliation can require reduction. A power cannot compensate by enlarging another dimension without proper authorization. Any continued operation under a narrowed grant must still meet all applicable stops and harm/structural limits; if changing a safeguard, retest affected protections before changed operation continues.

### Two specific protections under 3.C.5

- Where interrupting/expiring/ending would cause an independent Floor violation, the harmful operation stops and only smallest **separately lawful** minimum protective function continues under independent control. Prior evidence and testing of alternate controller and substitute required under 3.A.9; no power for the old holder to continue itself or admit new persons into confinement. Specific controller, successor, review and time limits apply.
- For an active incident in a protective operation aimed at stopping imminent bodily harm without force against persons (and not conducted with or directed by a power using force), signals/crossings are recorded and acted on incident-end or after 72 hours, whichever first, then every 72 hours; harm to body or another Floor caused by the operation itself is acted on at once. Specific incident, not declared emergency/season/campaign.

These are precise conditions, not blanket permission to extend a term or delay any unrelated safety response. The Protective Mechanisms Map includes the full relevant controller/succession clocks and failure routes; 3.C.7 records legal compulsion conflicts without granting enforcement authority.

## 6. Renewal, re-entry and term boundaries

### Three distinct authorization decisions

| Decision | When it is appropriate under current text | What it cannot do |
|---|---|---|
| New authorization | Proposed power, new function/population/territory/system, or growth requiring new grant under 3.B.1. | Retroactively legitimize unauthorized operation or take authority from another power's grant. |
| Renewal | Still-current power approaching term end, affirmative recorded independent decision on current evidence within 7.2 timing, satisfying 3.A.2 and 3.E.2–3.E.3. | Approve growth, revive expired/stopped power by name alone, omit findings or reset history. No automatic renewal. |
| Re-entry | Full authorization as if new, after stop or expiry or loosening a limit (Definitions); also 3.A.2's rule on a refused power before another body. After stop show cause addressed. | Restore by merely checking/reviewing stop or retesting a broken path, evade ending, extend missed correction or alter applicable conditions. |

The relationship between the provisions for growth requiring new authorization and specific limit-loosening provisions requiring re-entry must be read with their exact triggers, not collapsed into one generic renewal action. Where growth constitutes a new power, separating its grant does not permit the old one to expand or evade its stop.

### Term limits already exist (7.2 and 1.6)

| Applicability | Maximum or timing |
|---|---|
| General absolute maximum | 10 years. |
| Force or confinement; irreversible/hard-to-reverse capability; broad population/many jurisdictions; new or untested power; significant uncertainty | No more than 2 years; first authorization counts as new except demonstrated minor. Independent public determination addressing relevant risk conditions; if unclear, 2-year limit applies unless minor status demonstrated. |
| Other ordinary powers | No more than 5 years unless second independent body publicly confirms longer within 10-year cap carries no greater risk. |
| Minor powers | Up to 5 years, including first authorization, specific exception to 2-year limit. |
| Emergency-created or emergency-activated power | Expires within 90 days; continuation only by re-entry no more than twice, each shorter than previous; thereafter only ordinary authorization within 7.2. Standing power activatable without declared emergency is ordinary power. |
| Change in evidence affecting term risk | Reassess before operation continues. If shorter maximum applies, shorten counted from original start of current term, not reassessment date. |
| Discretion to shorten | Authorizing body may shorten any term; no extension within its course. |
| Renewal window | Begin timely enough to complete before term expires; no renewal decision more than 6 months before term end; new term starts at end of old. |

The absolute ceilings are not default durations or permission to operate until the ceiling irrespective of failures. A term clock and other rule-specific, harm-based times may run concurrently; the earlier required action governs. Interpretation treats every specified time as outer boundary, not permitted delay.

### What renewal must demonstrate

| Current condition | Source |
|---|---|
| Continued necessity, proportionate scope, structural reversibility, harm limits and compliance independently demonstrated | 3.E.2–3.E.3 |
| Comparison with original grant in each growth dimension, working tested stop paths, warning indicators, independently tested drift review | 3.E.2, 3.A.6, 3.B.8 |
| Evidence of reduction in dependency, scope, impact or permanence; mandatory degradation unless independent validated conditions narrowly justify continuation | 3.E.3 |
| Original basis remains valid; no reliance on past existence, self-created necessity or zero-risk impossibility | 3.E.3–3.E.4 |
| Public findings on every 3.E.2 and 3.E.3 requirement and proper independent authorizer | 3.A.2; invalid renewal without findings is void, treated as expiry. |
| No body decides more than two consecutive renewals; predesignated different independent body next; panels from same process counted together | 3.A.2 |
| Warning signs trigger expanded independent review before decision | 7.7: falling signals while activity grows, faster approvals without more evidence, fewer external auditors, concentrated interpretation, growing nonparticipant exposure. |

Renewal cannot approve growth. Uncorrected drift bars renewal. Repeated threshold crossings, confirmed stops for same cause, repeated independently established harmful protective failures or recurring Floor violations bar renewal unless independent evidence shows cause removed and actual correction. Failed required stop path bars renewal unless repaired and tested within applicable correction window; that does not permit operation while path defective, extend correction, replace re-entry or override ending (3.A.7, 3.E.2, 5.6–5.7).

**Necessity decay is central.** The question is not simply whether a power still exists for a useful purpose, but whether continued authority remains necessary, with evidence of actual reduction in scope, opacity, intensity, persistence, dependency or downstream impact unless independently justified otherwise. Reducing a dimension the power never used is not evidence of real degradation. Increased need shown by its service data requires independent audit confirmation as specified (3.E.3).

No completed renewal at expiry means automatic expiration and stop, not interim operation during review. Expired power needs re-entry (3.E.1), and practical cessation verified (3.C.8).

## 7. Actual ending, transfer and surviving obligations

A lifecycle map is incomplete if it ends at an authorization decision. Effects can persist after legal authority ends, and protection or remedy can survive without granting old operational capacity.

| Object or action | Existing treatment |
|---|---|
| Current grant / operation | Expiry without affirmative renewal stops the power; permanent ending terminates it. No transition allowance to continue after ending except the separately lawful minimum under 3.C.5 (3.E.1, 3.E.6). |
| Actual effects and derived outputs | Independent cessation check after stop, expiry or ending, including systems, contractors and derived outputs. Trace, remove, invalidate or reverse effects and preserve bounded audit evidence (3.C.8, 3.D.1, 4.4–4.6). |
| Necessary function transfer | Independently authorized successor, demonstrated resources, records, access and dependencies, independent minimum protective arrangement where Floor risk. Old grant nontransferable; successor readiness alone does not show old power ceased (Definitions, 3.A.9, 3.C.1). |
| Stops during migration and ending | Applicable stop paths and conditions remain effective; no retiring path while effect can continue unless authorized successor controls it with independently verified tested equal/greater protection (3.C.1). |
| Preplanned ending | Independently set feasible maximum times, resources, dependency unwind, delegation/derived effects, records transfer or retirement. Wind-down within active limits, never extends term (3.A.9, 3.E.6). |
| Long-lived obligations | Individually identified and approved debt, contract, easement, exclusivity and data/dependency outlasting term under 3.A.8; pass with function to successor, preserve exit/stops/no compelled renewal, no automatic renewal or data lock-in. |
| Financial assurance and remedy | Independently accessible after pause, stop, expiry, ending or restructuring/insolvency; not a license to continue creating harm (3.A.10). |
| Materials and ecological obligations | Specified safe handling/disposal and repair duties, including independently accessible funding as necessary after power ends or changes holder (2.A.1). |
| Evidence and records | 2.D.12–2.D.14 retention/deletion, accountability and evidence-hold distinctions; 7.6 independently audited deletion record covers copies/backups/derivatives/contractors, and unconfirmed deletion is treated as retention. Evidence about a power is not continuing authority or permission to repurpose records against a person. |
| Protective designations | Protected Floor condition persists; restrictions placed on persons belong to specific enforcing power with ordinary limits, term and revision points (3.E.7). |

For 3.A.8, non-financial arrangements are terminable without penalty at the end of each term; durable infrastructure financial obligations and worker pensions specifically may outlast a term if conditions met and divided into revisable segments per 2.D.7. Replacement must remain feasible within one term. A nonconforming arrangement is an irreversible effect under 3.D.2.

A protective designation can be strengthened by body that made it or any independent authorizing body; loosened only through re-entry on independent evidence that protected condition is no longer at risk. Strengthening designation alone does not restrict a person. Genuine long-term protective conditions can persist even as powers change; property values, neighborhood character and other owner preferences are not conditions a Floor protects (3.E.7).

### Functional continuity of scrutiny, not of permission

Changing name, owner, arrangement, contractor, jurisdiction, system or form does not reset the power's record or permit an equivalent function to evade its expiry, re-entry or limits (1.3, 3.E.2, 4.1–4.2). The applicable Causation Ladder governs specified structural findings; it is not a prerequisite for stopping. A new lawful successor needs its own authorization, and related historical harms, failures and corrections remain relevant. The already identified SCBP-04/SCBP-05 minimum-tier wording issue concerning limb (a) remains outstanding.

3.C.8 requires record of actual control, access, effects, minimum protection, missed limits and available lawful routes if transfer/cessation or independent control cannot be verified. Missing proof is not affirmative proof of ongoing operation; no claim of safe transition without evidence. Ending is not guaranteed by an order or declaration. As 3.E.6 says, the absence of an ended power need not be filled. Responsibility for consequences survives its ending; existence of a surviving obligation does not reinstate its authority.

## 8. Concurrent timelines and review routes

A power's maximum term is one clock among many. An error in a lifecycle implementation would be to let the term clock dominate an earlier required interruption or restart a shorter deadline when responsibility shifts to a substitute.

| Time-sensitive condition | Source and relation to lifecycle |
|---|---|
| Actual defined condition occurs | At-once automatic stop, 3.C.2, regardless of term. |
| Signal reporting defined trigger | Immediate pause then short independent check, 3.C.3. |
| Uncovered serious-harm pathway signal | Confirmation standard within hours; pause in time to prevent unpreventable/irreversible harm; primary and substitute timing/defaults, 3.C.3. |
| Maximum end-to-end verified cessation | Set and publish before operation, harm-based, includes dependent effects, 3.A.7. Not permission to postpone activation. |
| Oversight substitute | Acts immediately on applicable failure, cannot reset overall clock; 3.A.3, 3.C.3. |
| Independent checks for loss of independence | Designated independent decision body and harm-based limit; immediate referral on credible evidence, substitute where proof no longer established, 3.A.3. |
| Scope ambiguity | Pre-set independent decision time; material finding or missed time triggers pause, 1.5. |
| Monitoring and drift | At least annually under default Interpretation, sooner when risk/conditions require, and independent before changed operation as specified. Falling signals with growing activity reviewed within 30 days; if suppression found pause (3.B.8). |
| Material disparity | Independent review completed within 90 days; unexplained disparity corrected within specified window or affected operation pauses (2.D.10). |
| Recall / correction / invalidation / propagation | Short defined deadlines, earlier action where necessary; missed correction ends (5.6). |
| Safe exit rehearsal | Before launch where required, at least each term, periodic at least yearly, affected material changes; 3.A.7 and Interpretation; exception for qualifying minor exit rehearsal only. |
| Essential minimum under 3.C.5 | Immediate readiness; name controller in 7 days, review every 90 days, necessary successor authorized within 12 months; distinct structural finding and different independent body if required successor not authorized within deadline. No authority invented. |
| Active qualifying protective incident | Incident-end or 72 hours, whichever earlier, then every 72 hours; immediate response to bodily/Floor harm caused by operation itself (3.C.5). |
| Petition on substantially same grounds | Declined within 12 months of decision absent new facts (3.E.5); not restriction on reports or stop signals. |
| Expiry, renewal and emergency terms | Separate outer dates under 7.2 and 1.6; no pending-review extension or term reset. |

This is a navigation sample, not a complete clock register for every particular Floor/procedure. The source has additional individualized limits for confinement, review and record lifecycles, safe handling, ecological repair and other protections. Interpretation governs time limits where not otherwise specified; shorter harm-based times prevail. Unknown or unset required limit does not authorize affected activity, with only the specific minimum essential function where applicable.

### Review is not a single universal lifecycle state

| Review route | Relationship to operation |
|---|---|
| Authorization, renewal, re-entry | Decision on power's grant; requirements for each decision remain distinct. |
| Independent checking of signal | Fact of trigger only; immediate pause/stop/default under exact 3.C.3 conditions; not a fresh authorization or benefit assessment. |
| Drift review and safeguard testing | Independent detection and verification; never delays required interruption or correction. |
| Early petition | Under 3.E.5, confirmed attainable independent threshold; distinct people subject to power, properly joined and counted once with privacy; commercial-interest party may give evidence but not trigger review. Different independent body, can narrow/shorten/end but not extend. |
| Pattern-of-reports review | Separate attainable confirmed conditions and independent assessor/declaration; does not need petition participation. Reports not discarded for unverified distinctness; count alone not proof of harm. Same review outcome limits; not automatic pause; no delay to a stop. |
| Independent post-stop review and verification | Evaluate breach, rollback necessity, authorization status and actual cessation; no restoration by review (3.C.8). |
| Structural recurrence review | Independently evidenced recurrence and shared causes, act on required pause/stop before structural review; actual removal of harmful cause and effective correction, not a promise (3.D.5). |

The Protective Mechanisms Map details accessible reporting, protection from retaliation, independent checking and early review. Review status may overlap with an operational, paused, expired, stopped or ended power. A pending review in itself is not a permission to continue, a finding of culpability, a universal halt or a reset of time.

## 9. Adoption and the lifecycle of the requirements

The project has accumulated versions, and the author joked about the difficulty of finding R47 in the archive. That is an organizational problem worth examining with the same discipline the BPF applies to drifting or retaining powers. But a file, edition, adoption, specific grant and observed operation have different lifecycles.

### Adoption / withdrawal (7.1)

| Event | Current requirement |
|---|---|
| Adoption | Covers all powers of adopting authority and entities it controls; adoption is of latest edition in effect under 6.6, named by version. |
| Existing powers at adoption | Authorize within 12 months. Where more powers than can be authorized then, independently approved schedule no more than 3 years; all force/confinement powers within first 12 months, other highest-risk powers next. Until authorized, applicable 7.2 term limits, all stop paths and Floors; missing schedule expires power. |
| Moving a power | Transfer to nonadopting entity does not remove power from adopted requirements. |
| Withdrawal | Publicly recorded, takes effect 12 months after notice. Does not remove pending pause, stop, finding or obligations owed. |
| New edition takes effect | Does not by itself switch every adoption/grant's procedural duties. Subsequent authorization, renewal or re-entry uses latest effective edition on decision date. |
| Duties without single-power attribution | Part VII records, oversight functions, stop paths and people's path follow latest edition under which any power has been authorized. |
| Timing avoidance | No moving renewal timing or seeking longer term to avoid new edition. Renewal after later edition published for 6.6 check but before it takes effect cannot run longer than 2 years from latter edition's effective date. |
| Added/strengthened Floors | Apply from later edition's effective date to adopters as to all authorities; adopted procedures/obligations for the new protection wait for next authorization as specified. |

The current draft's header states it is not an effective or adopted edition. This map does not claim an actual institution has adopted the proposed text, that any listed clock is currently running, or that a repository upload creates an edition or binding power.

### Framework edition lifecycle (Part VI)

The source itself has rules for its evolution and continued legitimacy. These are distinct from operational term limits in 7.2.

| Lifecycle question | Existing constraint |
|---|---|
| Which normative text is in effect? | Definitions (Edition); 6.5 official public cryptographic hash registry, modified artifact published with new version identifier/hash and updated registry entry, every superseded version archived, no silent replacement; distinguish working drafts, interpretations and guidance from edition in effect. |
| Can another relied-on document or form silently change protection? | 6.1, 6.6: guidance/forms cannot create authority or weaken a requirement; relied-on documents/references must be consistent. |
| Does the framework persist without revisiting its own justification? | 6.4 periodic re-entry review under its own principles at least every ten years; effectiveness of consequence for missed review remains a question identified in reverse map. |
| Can a new edition silently lose protections through reorganization? | 6.6 independent check before effect: every prior protection equal or stronger unless deliberately changed, separately stated, reasoned, independently reviewed and adopted through same process. |
| What does the check cover? | References, no hidden power/resource/discretion changes, stop/stop-path protection including transition, renewal, ending, remedy and independent review. |
| Who certifies and when? | Independent reviewer, not drafter, publishes check before edition takes effect. Failed check blocks effect. |

SCBP-05 Part B builds on 6.6 by comparing exact edition identifiers and hashes, mapping prior protections and testing trigger, holder, time, consequence, downstream effect and correction path, including failure cases and transition. No independent check has been conducted by making these maps.

This is an important benefit of the reverse engineering: the author can eventually see where an old protection resides in a later version without relying on memory or scattered conversation. The current baseline's forward/reverse maps give present-day traceability, not a historical lineage audit from the earliest WordPad drafts or an independently certified replacement. The archaeology piece illustrates the need, not the evidence that such a reconstruction has been completed.

## 10. Example, record and SCBP-05 interface

### Small-city water-service example

Continue the fictional example. No actual unsafe condition, city design or quantitative rule is being proposed.

| Event | Lifecycle question |
|---|---|
| Proposal for water treatment power | Is the function distinct from billing/allocation/oversight; can independent bodies demonstrate smallest capable unit, harm limits, tested stops and independently lawful alternate supply before granting it? |
| Independent grant | What is actual scope, term, evidence of readiness and current holder? What are the separate grants, conditions and remaining term of connected powers? |
| Operation | Are treatment, effect limits, stop paths and transferability still evidenced? A material safeguard change needs independent test before changed operation continues. |
| Concern reported | A defined-trigger report pauses; an actual crossing already stops. Independent check is not a new authorization decision. |
| Affected operation stopped | Required halt, actual control, time and effects recorded; independently verify cessation including dependent operations. Only separately lawful minimum safe supply if necessary to prevent independent Floor violation. |
| Defective control repaired | Repair/test alone not permission to restart a stopped operation. If re-entry otherwise possible, full decision as new and show stop cause addressed; an ending under 5.6/5.7 is not undone by repair. |
| Term end without completed renewal | Expiry/stop even if renewal pending; re-entry if otherwise eligible. Actual cessation and effects verified. |
| Authorized successor | Separately grant successor; transfer lawful functions/records/obligations with required controls, keep paths effective until cessation or verified handoff. Old authorization nontransferable. |
| Long-term protected water source | Its independently evidenced designation and applicable Floor protection continue as specified; old enforcing power, remedy and record lifetimes remain distinct. |

The electrical analogy: a breaker resetting, an independent permission to re-energize and observed absence of voltage are three different things. In BPF, a repaired stop path, re-entry decision and actual protective readiness/verified effects are likewise distinct. This is illustrative, not a physical operating instruction.

### Existing SCBP-05 checks

| Protocol reference | Lifecycle connection |
|---|---|
| Check 2, 4, 5, 6 | Authorization envelope, observable effects, unauthorized growth, functional continuity. |
| Checks 7/7b and 9b | Required paths clear/tested/working, independence, substitute, actual end-to-end cessation, handoff, failed-path authorization defect. |
| Check 8 | Trace reversal, dismantling, maximum ending plan, readiness, portable data and successor within one term; rehearsal and minor exception. |
| Check 10 | Continued necessity and reduction, evidence and warning flags, missed renewal expires; same cause/failed path, correction-window and history restrictions. |
| Checks 12, 13, 14, 15 | Thresholds/deadlines, separate early review, remedial readiness, data lifetimes, Floors and minimum independent continuity. |
| Part B | Independent new-edition protection check, including transition, review, renewal, ending and remedy. |
| Part C T4, T10, T11, T13, T17 | Migration failure, drift deferred to renewal, renewed coordinator but expired constituent, minor failed stop test and adverse pattern review losing minor status. |
| Recovered safeguards R21, R22, R24, R25, R27 | Independent minimum readiness, recurrence, observed vs required stop, essential ecological containment, failed control or unverified succession. |

The protocol gives guidance on observed evidence and expected findings, not actual enforcement. This is selected lifecycle cross-reference, not complete testing or an audit of SCBP-03, SCBP-05, SCBP-07, forms or all scenario coverage. No scenario has been executed by this map.

### Power Evaluation as the record

The author wants the Power Evaluation to remain the record, with Witness Reports supporting outreach and human evaluation. The architectural question is whether an ordinary person and independent evaluator can find the relevant current condition, applicable grant, source rule and evidence history without assembling it from every conversation and document. These are conceptual lookup relationships, not new mandatory fields.

| Lookup | Existing source |
|---|---|
| Which specific power, holder and adoption/edition? | Authority Map, 3.A.1, 7.1 |
| Which grant, term, limits and eligibility are current? | Power Map, 3.A.1–3.A.4, 7.2 |
| What signal, trigger, harm or evidence changed its condition? | Harm and Protective Mechanisms Maps, 3.A.5–3.A.7, 3.C.2–3.C.3, 7.5 |
| Is pause, stop, narrowing, ending, renewal or re-entry required? | Applicable source rule, Force and Status, Definitions, Parts III/V |
| Who can act independently and within what clock? | Authority and Dependency Maps, 3.A.3, 3.A.7, 3.C.1–3.C.8 |
| What actually occurred and was independently verified? | 3.C.8, 5.1–5.4, 7.4–7.5 |
| What time remains, which evidence makes continued authorization possible, and why is renewal or re-entry distinct? | 3.E.1–3.E.5, 7.2, SCBP-05 Check 10 |
| Which other effects, records, duties and protections survive the transition? | 3.A.8–3.A.10, 3.C.8, 3.D.1, 3.E.6–3.E.7, 4.4–4.6, 7.6 |

Preserve report, independently established trigger, required consequence, actual execution, continuing effects and remaining unknowns. The record follows the function, not merely today's organizational names or edition label. A witness need not assign any of these statuses to report harm. A catalog can have elaborate metadata while the person needing protection uses only the relevant lookup.

## 11. Assessment and questions

### What appears architecturally present

- Specific, expiring, nontransferable authorization, not institutional permission that persists indefinitely.
- Continuing compliance, independently tested stoppability, uncertainty contraction and mandatory degradation.
- Distinct pause, stop, narrowing, ending, renewal and full re-entry rather than a binary on/off state.
- Protective eligibility and risk reassessment when material conditions change, not permanent low-risk labels.
- No extension by pending review, urgency, need, repaired hardware, renamed holder, continued dependency or automatic contract renewal.
- Independent cessation, enduring remedies, output invalidation, protective conditions distinct from enforcing powers and separately lawful minimum functions.
- Adoption/withdrawal and edition transition rules, including explicit independent protection preservation before new edition takes effect.

### Questions to retain before redesign

| Question | Why it matters / trace |
|---|---|
| Can evaluation records distinguish current grant, adoption, actual operation, required action, protective readiness, and verified effects without contradiction? | 3.C.8, 5.2, 7.1; unknown is not verified cessation or automatic substantive violation. |
| Can multiple simultaneous conditions be handled without one pause resolution or later renewal erasing another active stop/expiry/ending? | 3.C.2–3.C.3, 3.C.8, 3.E.1–3.E.2, 5.5–5.7; model applicable triggers and scope separately, don't invent precedence exceptions. |
| Is growth requiring new authorization distinguishable from loosening of existing limits that requires re-entry and from continued renewal within grant? | 3.B.1–3.B.4, 3.A.5, 3.E.2, Definitions; prevent expansion through the name of a decision. |
| How does loss of minor status affect proof, ordinary readiness, authorization and term when a grant already exists? | 3.A.4, 3.A.10, 7.2; preserve the existing gate and stop tests, examine separately before proposing design changes. |
| Do time limits remain intact through substitution, migration, shortening, transfer, re-entry and actual verified cessation? | Interpretation, 3.A.3, 3.A.7–3.A.9, 3.C.1–3.C.8, 5.6, 7.2. |
| Can the distinct minimum essential function continue without old authority or a missed lawful succession being disguised as continuity? | 3.A.9, 3.C.5–3.C.8, 3.E.6; exact conditions and actual capacity must be traceable. |
| Is independent renewal evidence sufficient to demonstrate reduction, not just ritual recommitment or changed name? | 3.E.2–3.E.4, 3.B.7–3.B.8, 7.7; possible tension between continued necessary function and mandatory degradation should be examined without new blanket exceptions. |
| Can actual ending, surviving obligations, protected designations and information lifetimes be represented independently? | 3.A.8–3.A.10, 3.E.6–3.E.7, 2.D.12–2.D.14, 4.4–4.6; avoid retaining power via records or deleting evidence needed for remedy. |
| Are edition applicability, transition, stronger Floors, and 6.4 periodic re-entry consequences consistently navigable? | 6.1–6.6, 7.1, 2.1; retain outstanding 6.4 review-missed question. Version control of documents is not authorization. |
| Can the current form and protocols communicate actual status, required consequences, evidence and history in a consistent way? | SCBP-03/05/06/07, evaluation forms, 3.C.8, 7.4–7.6; separate complete alignment review and test coverage remain necessary. |

### Working conclusion

The lifecycle makes a substantial design principle visible: **the authorization expires, the consequences do not automatically disappear.** Neither continued need nor a successful protective intervention creates the next authorization. A power is bounded throughout its lifetime; ending is normal, replacement is distinct, and the next decision must satisfy the applicable protection.

The foundational and reverse maps gave us traceability. The Authority, Power, Harm, Dependency, Protective Mechanisms and Lifecycle Maps are now six complementary views of that same current architecture, not six new sets of rules. The author's library-catalog analogy remains apt: the detail supporting reliable evaluation need not be imposed on each person at the point of use.

**Next analytical step:** the Repair and Recovery Map — reducing effects, independent access, rollback, isolation, ecological repair, compensation/assurance, downstream correction, continuing obligations, recurrence and evidence of actual restoration. Follow with outstanding protected-condition/information/evidence and anti-evasion crosswalks and the targeted form/guidance alignment assessment. The eventual organization of the map collection remains an author decision.

No source requirements, existing maps, attached archaeology text, evaluation forms, protocols or repositories have been changed. The lifecycle representation and all analytical groupings are provisional, not a verified executable model. Full transition-by-transition coverage, protection-preservation review and tests of human usability are outstanding.
