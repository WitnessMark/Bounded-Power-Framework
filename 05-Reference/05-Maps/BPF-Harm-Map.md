# BPF Harm Map — Preliminary Architectural View

**Non-binding discussion document · 2026-12-29 · No requirements or repository changes.**

## Purpose

Make visible **what can be harmed, how the harm arises and spreads, what conditions must remain protected, and how the existing requirements connect prevention, interruption and repair.**

This is the third architectural view after the Authority Map and Power Map. It maps the existing framework; it is not a new harm taxonomy, risk-scoring scheme, authorization process, or rewritten set of requirements.

Source baseline: [BPF Reasoning](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/3-Understand-the-Framework/BPF-Reasoning.md), blob `10de486866ae8f12a868dda18f082701bcf36afa`; [SCBP-04 Core Requirements](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-04-Core-Requirements.md), v1.0.2 development proposal, 2026-12-26, blob `668d93fce9d07b8bfc7d5aad74afe88f7c99faea` (not canonical, in effect or adopted per its header). Companion references: foundational, reverse, authority and power maps. All numbered clauses refer to that baseline of SCBP-04.

The groupings, pathway examples and evaluation relationships are analytical aids, not author-approved changes. The source controls exact scope, conditions, exceptions and evidence duties. This map is not an independent 6.6 protection-preservation certification or a completed evaluation of a real authority.

## Navigation

1. [The unit being mapped](#1-the-unit-being-mapped)
2. [Who and what can be harmed](#2-who-and-what-can-be-harmed)
3. [Harm categories and the four Floors](#3-harm-categories-and-the-four-floors)
4. [Pathways, accumulation and causation](#4-pathways-accumulation-and-causation)
5. [Severity, reversibility and uncertainty](#5-severity-reversibility-and-uncertainty)
6. [Floors, thresholds and observable triggers](#6-floors-thresholds-and-observable-triggers)
7. [From harm finding to protective action](#7-from-harm-finding-to-protective-action)
8. [Repair and recurrence](#8-repair-and-recurrence)
9. [A small-city example and the evaluation record](#9-a-small-city-example-and-the-evaluation-record)
10. [Assessment and questions](#10-assessment-and-questions)

## 1. The unit being mapped

BPF Reasoning treats harm as an ordinary possible outcome of systems interacting with people, environments and time. It defines harm in terms of lost future choice, health, safety, stability or recoverability, not the actor's intentions. Reasoning's sections on stopping harm and fixing mistakes emphasize compounding, early local interruption, reversibility, independent activation and correction without prior attribution.

SCBP-04 retains this definition and extends it into specific protected conditions, harm assessment, independent thresholds, tested stops and correction duties (Definitions; 1.1–1.7; Parts II and III).

The harm view follows a **pathway**: a power or combination of powers, a mechanism through which an effect reaches an affected person or living system, and the plausible damage or failure to protect. This is a modeling aid, not a new defined term or a requirement to assign pathway identifiers.

| Distinction | What it tells us | Existing trace |
|---|---|---|
| Source power | Which bounded function creates, contributes to or may fail to prevent the effect? | Definitions; 3.A.1, 3.A.5 |
| Mechanism / exposure | Through what action, decision, omission, dependency or downstream use does the effect reach its subject? | 3.A.5; Part IV |
| Affected subject | Whose future choice, health, safety, stability or recoverability is at risk? | Definitions; Part II; 3.A.5, 3.A.11 |
| Harm capability | What could reasonably foreseeably happen, including combination and failure? | 3.A.5, 3.A.10 |
| Actual effect | What has actually occurred, and what is independently evidenced or remains unknown? | 3.C.3, 3.C.8, 5.1–5.4 |
| Protected condition | What must not be violated, regardless of the actor's purpose or apparent severity? | Part II |
| Protective response and recovery | What prevents, interrupts, reverses, repairs or remedies damage, within independently verified lawful limits? | 3.A.7–3.A.10; Parts III-C/D |

The same power can have several harm pathways, and several powers can contribute to one pathway. It is not necessary for an injury to have already occurred before a serious-harm capability can be identified. A reported concern, an independently confirmed harm, a trigger fact, an attribution finding and the compliance status of a power are different things.

**Boundary of BPF:** the framework evaluates the exercise of authority. It is not a comprehensive code for all human misconduct, a general theory of morality, a new government, or a general-purpose authorization to prevent every harm. A protected condition does not itself grant power to enforce it (2.1, Definitions, 3.C.8). The Authority Map and Force and Status determine applicability. For nonadopters, distinguish diagnostic evaluation from a binding adoption and actual lawful means of action (5.2, 5.5, 7.1).

## 2. Who and what can be harmed

Harm analysis begins with the affected people and living systems, not simply the authority's customers, jurisdiction or organizational boundary.

| Affected subject | Distinct concern | Existing trace |
|---|---|---|
| Direct participants and service recipients | Consent to an activity does not waive Floors; practical inability to refuse or exit matters. | 2.1, 2.B.1–2.B.4, 2.C.3 |
| Non-participants, neighbors, third parties | Identify persons affected without consent/participation; stricter tolerances, independent of benefit to participants. Exceeding the tolerance is a stop condition. | 3.A.5, 3.A.11–3.A.12 |
| Children | Every Floor held in own right; caregiver consent cannot waive them; individualized best interests, child's views, safe relationships and independent accessible help. No grant of family control. | 2.1, 2.C.1–2.C.3, relevant Part II-D safeguards |
| People with dependency, exposure or barriers to advocacy | Vulnerability, distribution, assistance, actual exit/refusal, silence and incapacity matter. Lack of a complaint is not evidence of safety. | Definitions (Serious harm); 2.C.2; 2.D.10; 3.A.5 |
| Individual nonhuman animals | Animal testing prohibition and distinct cruelty/avoidable suffering limits, even absent an ecosystem threshold. | 2.A.1 |
| Living systems | Local and global ecological conditions; reversible damage and irreversible losses, downstream/across borders, including financed or procured activity. | Definitions; 2.A.1 |
| Future generations | Delayed environmental, economic and social burdens; reversible short segments; enduring protection is distinct from enduring enforcement authority. | 2.A.1, 2.D.7, 3.A.8, 3.E.7 |
| Organizations | Due process for their own property and legal standing, not the other Floors reserved for persons and living systems. | Definitions (Person), 2.D.5 |

An affected person may belong to several groups. The requirement to identify exposure does not grant a power to collect identities, monitor households or build profiles. Preserve informational sovereignty and protected reporting (2.D.11–2.D.14, 5.1, 7.5).

## 3. Harm categories and the four Floors

### Categories of harm — what kind of damage?

3.A.5 already requires assessment across nine named categories before operation. The list is not exhaustive; explain any category judged inapplicable. The following examples are illustrative navigation, not exhaustive or mutually exclusive definitions.

| Existing category | Illustrative damage / loss | Related major protections and requirements |
|---|---|---|
| Bodily | Injury, illness, physical restraint, exposure to danger | 2.D.1–2.D.3, 2.D.15–2.D.16; 3.A.5 |
| Psychological | Coercion, distress, substantial or lasting impairment of cognitive capacity | 2.C.2, 2.D.3–2.D.4, 2.D.6; 3.C.6 |
| Economic | Deprivation of essentials, escalating obligations, binding economic dependency, property loss | 2.B.1–2.B.4, 2.C.3, 2.D.5–2.D.7; 3.A.10 |
| Ecological | Damage to soil, water, habitat, organisms, ecosystems; accumulating or persistent harm | 2.A.1, 2.D.7; 3.D.1–3.D.2 |
| Informational | Unauthorized exposure, retained adverse profiles, misuse of linked data, continuing derived restrictions | 2.D.11–2.D.15; 3.C.2; 4.4–4.6; 7.6 |
| Communicative | Suppression of reporting, distortion, obstruction of expression or access to harm information | 2.D.8–2.D.9; 3.B.8; 3.C.6; 7.5 |
| Agency | Inability to understand, decide, refuse, challenge, use protections or exit in practice | 2.B.1–2.B.4, 2.C.1–2.C.3, 2.D.4–2.D.6, 2.D.10 |
| Generational | Intergenerational loss, persistent commitments or material/ecological burdens | 2.A.1, 2.D.7; 3.A.8, 3.E.7 |
| Non-participants | Harm reaching people outside an activity or decision, potentially in any of the categories above | 3.A.5, 3.A.11–3.A.12 |

Structural damage is expressly within the general Harm definition even though not named as a separate 3.A.5 category. It can appear through agency loss, dependency, loss of stoppability, accumulating advantage or recurring violations (3.A.6, 3.B.2–3.B.8, 3.D.5). This is a useful distinction to examine later, not an omission to fix by renaming categories now.

Generational and non-participant harm also describe when or to whom other harms occur. The current list works as a coverage check; it should not be mistaken for a set of exclusive, additive quantities.

### The Floors — which conditions are protected?

The Floors are minimum protected conditions, not harm severity levels, priorities to trade against one another, or administrative procedure categories.

| Floor | What it protects | Existing trace |
|---|---|---|
| Ecological | Living systems and irreversible boundaries; measuring, bearing and repairing reversible damage; individual animal welfare and prohibition of animal testing; protection from material lifecycle hazards. | 2.A.1 |
| Economic | Material means to refuse, challenge and exit; no leverage over essentials, escalating inability-driven burdens or practically irreversible economic entrapment. | 2.B.1–2.B.4 |
| Agency | Practical ability to understand an action, use protections, report, challenge, refuse and exit, including appropriate independent help. | 2.C.1–2.C.3 |
| Human Rights | Bodily integrity, consent, confinement limits, cognition, due process, freedom from entrapment, future generations, communication, expression, equality, identity, information, evidence, property and movement protections. | 2.D.1–2.D.16 |

For reverse navigation:

| Protected condition / specific constraint | Source |
|---|---|
| Bodily integrity, emergency care without consent, confinement and conditions of confinement | 2.D.1–2.D.3 |
| Cognitive integrity, due process and meaningful challenge, no structural entrapment | 2.D.4–2.D.6 |
| Future generations, communicative integrity, expression/conscience/assembly, equal treatment | 2.D.7–2.D.10 |
| Individualized identification and limits on personal, biometric and genetic data | 2.D.11–2.D.13 |
| Independent accountability evidence and evidence holds, preservation of a person's records | 2.D.14 |
| Searches/seizures and movement | 2.D.15–2.D.16 |

One event can implicate multiple Floors. For example, control of essentials may produce material deprivation and restrict exit; an opaque adverse classification may impede economic agency, privacy, due process and equal treatment. Do not assign each harm category exclusively to one Floor.

**Precedence:** 2.1 says the Floors cannot be waived, subordinated or suspended; they protect affected persons/living systems regardless of the authority's classification, purpose or adoption, and greater applicable protection is retained. No Floor grants authority. The particular rule's exact conditions still govern, including expressly bounded consent, medical, restraint, search, record and hazard provisions. Neither calling an effect low harm nor finding no quantified threshold crossing excuses a prohibited Floor effect.

## 4. Pathways, accumulation and causation

### Routes by which harm arises

| Route | What the current assessment must account for | Source |
|---|---|---|
| Ordinary exercise | Foreseeable effects of normal functioning even without wrongdoing | 3.A.5 |
| Error | Fallibility, incorrect decisions, ordinary operator or system errors | 1.2, 3.A.5, 3.D.1–3.D.4 |
| Misuse | Abuse, excessive scope, gaming, intentional or unintentional misuse | 1.3, 3.A.5, Part IV |
| Failure / omission | Breakdown, failure to act, delay, withheld or selective performance where the function is protective | 3.A.5, 3.D.5 |
| Indirect / downstream | Outputs, contracts, other systems, ecological contributions, cross-jurisdictional propagation | 3.A.5, 4.1–4.7 |
| Accumulation / interaction | Repetition, combined powers, shared exposures, cross-category compounding | 2.A.1, 3.A.5–3.A.6, 3.D.5 |
| Harm from interruption or ending | Independent Floor violation from loss of necessary service or hazard containment; distinguish harmful operation from a separately lawful minimum protective function | 3.A.7–3.A.9, 3.C.5, 3.C.8 |
| Harm from attempted correction | Secondary effects of repair, containment, rollback, disclosure or transfer; no new power and no compensating harm trade | 3.A.12, 3.D.1–3.D.4, 4.6 |

**Failure to protect** is an important architectural distinction. 3.A.5 applies to a power that in practice performs a protective function, regardless of label. It requires observable indicators of material failure to perform that function and an independent means of verifying them. Failure to obtain a protective outcome is not, by itself, proof of failure to perform. Protective and operational powers both have boundaries; not every unwanted result creates a new duty or justification for authority.

### Combined pathways

Two different powers can each operate below a separately defined threshold while their combined effects threaten a protected condition. The existing 3.A.5 does not permit looking at them in isolation. Its combined-harm assessment records:

- affected person(s) or living system;
- powers involved, their evidenced or reasonably foreseeable contributions and interactions;
- common units or justified method for combined effects, time windows and independent sources;
- uncertainty and operational limits or stop conditions accounting for the combination.

Count actual interaction and cumulative exposure; do not sum unlike quantities, count the same event twice, infer attribution from correlation or use greater harm elsewhere to offset a contribution. Missing evidence about others is not evidence of safety. Each power remains responsible for its own contribution; no power over another authority or jurisdiction follows.

**Ecological combination is particularly explicit:** 2.A.1 requires a common independently published accounting method for a shared ecological threshold, and evidence that each power's operational limits, counted with existing and reasonably foreseeable contributions, remain within the threshold and do not permit accumulation toward crossing it. Unknown contributions cannot be treated as unused capacity.

**Structural accumulation is distinct:** 3.A.6 sets accumulating-harm and structural-advantage indicators, authorized baselines, observable early warning conditions and specified corrective actions. Persistent growth is a harm even if a single action does not cross a threshold; uncorrected persistent growth bars renewal. Shared causes and recurrence also matter under 3.D.5.

### Attribution is not the stop mechanism

The Causation Ladder governs specified structural findings about consolidated authority, prohibited proxies and operationalized compulsion; it is not a universal harm-evidence scale, a prerequisite for stopping, or an independent proof of injury. The earlier unresolved scope/minimum-tier discrepancy between SCBP-04's wording for authority limb (a) and SCBP-05 remains on the assessment list. No rule is amended here.

Under 3.C.3, checking the trigger fact precedes diagnosis of fault; under 3.D.3 correction begins with effect reduction, not attribution. Independent review, 5.2 evidence duties and the relevant specific rules govern actual findings. A reporting pattern, disparity review (2.D.10), structural consolidation finding and verified harm are not interchangeable.

## 5. Severity, reversibility and uncertainty

### Existing assessment dimensions

3.A.5 requires evidence for plausible severity, scale, duration, reversibility and uncertainty of each harm. The Serious harm definition additionally directs attention to distribution and vulnerability. These describe the harm pathway, not the size of the source power.

| Dimension | What it reveals |
|---|---|
| Severity | What kind and magnitude of loss could occur to the subject? |
| Scale / distribution | How many or which people/living systems; concentrated or dispersed effects; exposure of vulnerable people and non-participants. |
| Duration | How long exposure and consequences persist, including delayed effects. |
| Reversibility | Can effects actually be undone promptly, without material burden, and within applicable timelines? |
| Uncertainty | What is missing, disputed, changing, or not independently verified? What consequences remain credibly foreseeable? |
| Vulnerability | How exposure, dependency, capacity and circumstance change the potential consequences to particular people or living systems. |

Plausible likelihood/frequency is relevant to evidence of reasonable foreseeability, but the source does not prescribe a numeric probability-times-severity score. A rare but credibly foreseeable severe consequence remains serious. No trade of harms, weighted aggregate rating, or offsetting a Floor breach is authorized.

### Classifications already in the current requirements

| Recorded classification under 3.A.5 | Meaning and boundary |
|---|---|
| Serious | Reasonably foreseeable capability of death, significant injury/illness, substantial psychological harm, deprivation of essentials, substantial impairment of material agency or practical rights, materially difficult-to-reverse loss, substantial/lasting damage to a living system or comparable severity. Assess exercise, misuse, error, omission, combined/downstream effects. Definition applies to the expressly specified duties in 2.A.1, 3.A.5, 3.A.10 and 3.C.3; it does not broaden grounds for force, treatment or confinement in 2.D.1–2.D.3. |
| Low | Independently shown limited magnitude/reach, readily and promptly reversible without material burden or lasting ecological damage; no capability of serious harm, prohibited Floor effect, material deprivation or accumulation into serious harm alone or combined. Unknown, incomplete or solely self-assessed evidence cannot show low harm. |
| Other assessed harm | Assessment does not establish low or serious harm; do not infer that it is harmless or exempt. The current requirements do not assign this class a separate universal numeric band. |
| Unresolved | Evidence leaves classification unresolved. Unclear serious-harm capability is treated as serious for the specific remedy-readiness duty in 3.A.10. Uncertainty narrows power (1.5); it is not an inferred safe state. |

The authorizing body records the finding, evidence, reasons and review conditions for each foreseeable harm including combined harms, revising it on material new evidence. The classifications alone do not determine the actual trigger fact, grant permission to violate a Floor, delay a pause/stop or replace thresholds.

**Connection to minor power:** 3.A.4 requires *every* existing eligibility condition, including an independently evidenced public finding of low harm for all foreseeable harms. Low harm is not the same as minor power; size and mode of exercise, effect duration, substitutability, annual spending and history also matter. The Power Map preserves the existing relief and its limits. No new classification or change to relief is proposed.

**Reversibility and time:** 3.D.1–3.D.2 require operational reversibility and preemption of irreversible or materially difficult-to-reverse effects, with specifically bounded protective containment provisions. In ecology, human planning horizon is at most 25 years, not a permissible duration of harm; shorter operational/recovery periods still govern and uncertainty uses the longer credible recovery estimate. Nonrenewable resource depletion and the expressly limited drinking-water transition/survival-supply provisions must be read in full (2.A.1). Serious harm does not become acceptable merely because financial remedy is available.

## 6. Floors, thresholds and observable triggers

This is one of the clearest architectural separations in the existing text.

| Kind of limit or information | What it means | Current trace |
|---|---|---|
| Floor or express prohibition | A condition that must not be violated; not a risk score or configurable tolerance. | Part II; 3.A.5 |
| Shared ecological threshold | An independently established boundary for a living system, including combined contributions and precautionary uncertainty; power-level limits cannot relax it. | 2.A.1; Definitions |
| Power-specific operational harm threshold | Measurable or observable independently set boundary for the particular power. | 3.A.5, 7.4 |
| Warning condition | An early observable indication requiring defined correction before accumulation, loss of stoppability or repair failure reaches prohibited limits. | 3.A.6; 2.A.1; 3.B.8 |
| Stop condition | Defined fact that requires the affected operation to stop; may be a threshold crossing, another factual condition or a specified safeguard failure. | 3.A.7, 3.C.2, 5.5–5.7 |
| Report of an uncovered credible serious-harm pathway | A route to interruption when even a reasonably designed threshold registry missed a pathway; follows the specific 3.C.3 checking procedure. | 3.C.3 |

3.A.5 requires each threshold to identify the observable condition, data source, detection method, independent verification path and cumulative time window. The authority proposes; the authorizing body sets after hearing affected people. A threshold/stop condition cannot depend on a finding, classification, count or process the authority controls, produces or can delay. Independent evidence is central, including contested evidence under 3.A.5 and 5.2.

No harm can be split into sub-threshold pieces to avoid accounting. No threshold may permit what another rule prohibits. Missing, unjustified thresholds or materially incomplete assessment invalidate authorization. Threshold changes require recorded justification and impact analysis: tightening is permitted as specified; loosening requires re-entry, not a performance adjustment.

### Ecological and other hard boundaries

2.A.1 places irreversible ecological thresholds independently of every limited authority, at the cautious end of the credible range where uncertain. If no threshold has been defined and a power foreseeably risks contributing to irreversible loss, it may not be authorized until the required independent threshold and demonstration exist. Reversible costs below a threshold must still be measured, borne and repaired within operational timelines, including feasible repair results and deadlines, warning conditions, corrective limits and verified outcomes. Paying for damage does not establish repair.

Specific current safeguards include independent confirmation of animal testing requiring stop (the prohibition does not depend on severity), separate welfare requirements for activities affecting individual animals, and safe material collection/return, handling, treatment and final disposal with financing and verification where serious ecological harm is reasonably foreseeable. See 2.A.1 in full.

The narrow drinking-water transition provision is an expressly bounded exception to accumulation, not to the irreversible ecological threshold. It has last-resort, eligible-population, minimum amount, fixed declining schedule/total/end-date, reserve and second independent confirmation conditions; no restart or extension, including re-entry; separately bounded survival supply under 3.C.5. Do not treat it as an authorization to offset one harm with another or as a general emergency waiver.

3.A.11 requires stricter tolerances for non-participants. 3.A.12 prohibits choosing one group to absorb harm for another's benefit; such a trade is expansion requiring narrowing. Its narrowly specified preauthorized, nondiscriminatory emergency allocation of physically scarce essentials with independent review afterward is not classified as a trade. These specific provisions remain intact rather than being subsumed into a generic severity model.

## 7. From harm finding to protective action

The Harm Map identifies what can happen and what must be protected. Later protective/lifecycle maps will trace how independent controls actually function. This interface is already specified:

| Condition or event | Existing mechanism |
|---|---|
| Foreseeable harm whose irreversible or materially difficult-to-reverse effects cannot be stopped in time | Preempt/block before execution; authorization tests must show protective paths work in time (3.A.7, 3.D.2). |
| Defined warning condition or increasing uncertainty | Specified early correction, narrowing and/or pause according to actual rule; pause before prevention/reversal becomes impossible (1.5, 3.A.6). |
| Defined threshold or stop condition actually occurs | Automatic stop at once; no residual authority for stopped scope; re-entry required (3.C.2). |
| Stop signal reports defined trigger occurred | Immediate pause of affected operation, independent time-bounded check of trigger fact alone (3.C.3). |
| Signal reports credible uncovered serious-harm pathway | Checking body confirms within hours that the stated facts if true describe such a pathway; then the signal takes effect and trigger fact is checked. No prescribed reporting form. Pause before irreversible point; apply timing and substitute rules (3.C.3). |
| Check finds trigger occurred / did not occur | Confirmed pause becomes stop; unfounded pause ends and false alarm is not a breach. Missed checking limits cause substitution and specified default consequences (3.C.3). Repeated facts already checked unfounded recorded and reviewed; no repeat pause absent new facts. |
| Unauthorized personal information exposure | Prompt notice and closing cause; failed notice, repeat within 12 months, or exposure above specified size triggers stop; if no size defined every exposure is stop condition (3.C.2). |
| Independent stop path obstructed, oversight failed or cessation not verifiable | Existing authorized protective routes, independent substitutes, actual access/control and verified effects; do not invent a power or infer cessation from a notice (3.A.7, 3.A.9, 3.C.8). |
| Stop or ending would itself violate a Floor | Harmful operation stops; only smallest separately lawful protective/essential function under independent control continues, subject to 3.C.5's conditions and timelines. Missing lawful capable controller is unresolved Floor risk, not permission. |
| Active eligible protective operation | 3.C.5 specifies incident-end/72-hour handling of signals/crossings for powers stopping imminent bodily harm without force against persons, with immediate action for bodily/Floor harm caused by operation itself; excludes operations conducted with or directed by powers using force against persons. Not a general emergency exemption. |

The table is not a full state machine. Distinguish the formal requirement, legal capacity, actual execution, continued effects and independent verification (3.C.8). Nothing in these procedures confers new lawful authority.

Harm signals and evidence are part of the safety system. 2.C.2 and 2.D.8 protect accessible reporting; 3.C.6 prohibits penalty/retaliation and requires narrowing on retaliation; 3.B.8 protects independent monitoring and specifies consequences for audit/metric manipulation, drift and suppression; 7.5 preserves independent nonidentifying reports, checks and dispositions. The authority cannot manage its own signal counts to establish compliance.

Reporting and checking is distinct from attribution. The person affected need not identify which provision applies, prove fault, or establish a Causation Ladder tier merely to use the stop path. 3.C.3 specifies the conditions the independent checking body must apply, and the separate review petition/pattern process remains under 3.E.5. No-stop-signal history is not safety proof.

## 8. Repair and recurrence

Stopping is not repair. Reversing an effect, repairing damage, compensating remaining loss, and correcting the structure that produced it are different tasks.

| Task | What must be preserved from the existing requirements |
|---|---|
| Immediate reduction and reversal | 3.D.1–3.D.3: return to last conforming state, trace and reverse downstream effects; isolate when rollback unavailable; preempt irreversible effects rather than create them; separate interacting failures and reduce effects before explanation. |
| Physical hazard containment | 3.D.2: least harmful effective physical containment, confined to hazard, documented and independently reviewed afterward. Specific temporary legal-status exception with predefined limits and judicial review; no new grant, no bypass of confinement/child safeguards. |
| Ecological repair | 2.A.1: measurable or observable repair outcome, deadlines, feasible timely repair, reduction on persistent harm, source activity bears cost; no payment in lieu of possible repair. |
| Independent remedy readiness | 3.A.10: funded, practicable independently accessible remedy for erroneous, unlawful or abusive exercise, including foreseeable downstream consequences; at least one independent remedy route, more than one for serious-harm capability (unclear capability treated as serious). |
| Financial assurance | Independently verified proportionate means, accessible after pause/stop/expiration/ending and despite insolvency or restructuring; reassess on change and periodically. Minor status alone does not reduce it. Only specified minor powers found not capable of serious harm may use the named independent route and qualifying insurance arrangement (3.A.10). |
| Downstream correction | 4.4–4.6: notice, purge/correct, certify, preserve auditability and prevent continued reliance on invalidated outputs, subject to 4.6's journalism, archive and person's own records exception and 2.D.14 evidence protections. |
| Structural failure and recurrence | 3.D.4–3.D.5: failure shrinks, replaces or ends power; repeated Floor violations trigger structural review and action, even if individual remedies made. Preserve related history, evidence and tests across changes of name/control; assess cross-authority combination with independent evidence. |
| Time-bounded consequences | 5.6 ends power if required correction misses its deadline, subject to separately bounded essential function under 3.C.5. 5.7 ends power concerned and others of same authority used in bypassing/disabling/ignoring a safeguard; not merely repair the safeguard. |
| Enduring obligations | 3.A.8–3.A.10, 3.E.6–3.E.7: obligations and remedy access survive term/ending, and protected conditions do not expire just because enforcement power does. No retained grant follows. |

3.D.5 specifically addresses recurring harmful causes after claimed correction: independently evidenced repeated Floor violation or repeated harmful protective-function failure requires identifying persisting/reintroduced cause and scope, with required stops/pauses not delayed for review. When the same harmful cause recurs after claimed correction, pause affected operation until independently shown removed; stop if condition occurs. Review the structure as well as individual effects. Repeat reports alone are not confirmed violations or a finding of common cause.

**What this view contributes:** remedy readiness follows foreseeable harm capability before operation, while actual remedy and verified correction follow effects. Financial assurance is not permission to cause harm, and the extent of payment is not a measure of safety. The later Repair/Recovery Map should detail responsibility, timelines, access, assurance, actual restored conditions, propagation, enduring obligations and recurrence testing.

## 9. A small-city example and the evaluation record

The Authority and Power Maps used the example of a fictional city's drinking-water service. Continue the same hypothetical example; no actual safety conclusion, proposed water system, quantitative limit or new government design is implied.

| Power / combination | Possible pathway and affected subject | Applicable architectural questions |
|---|---|---|
| Treat drinking water | Error or missed treatment affects recipients' health; delayed protective performance can extend exposure. | Bodily/ecological harm, independent detection and stop time; assess failure to protect; lawful minimum supply if needed. |
| Allocate available supply | Access criteria or delayed supply restrict essential water; burden falls unevenly on people who depend on it. | Economic/agency/bodily and non-participant effects; no leverage over essentials; justified criteria, equality and independent thresholds. |
| Supply extraction plus other users | Individually small contributions combine in a shared aquifer; future residents and living systems are affected. | Combined accounting, independent ecological threshold, irreversible preemption, actual repair where feasible, specific drinking-water transition limits where applicable. |
| Maintain customer information | Incorrect or unauthorized data used by another system leads to service denial, or persists after record correction. | Informational, economic and agency harms; notification, independent stop conditions and verified downstream reversal. |
| Independent checking/stop function | Failure or delay to identify a trigger allows the water operation to keep harming; stopping might also interrupt safe supply. | Assess protective failure indicators, backup paths, actual lawful control and minimum independent essential function; do not continue harmful operation under new label. |

Electrical analogy: the Power Map describes the circuits and their ratings; the Harm Map describes what could be damaged by a fault, where exposure occurs and how faults can compound. The Floor is a hard safety boundary, the operational threshold is the trip setting or observable condition, and the protective mechanisms are the actual independent breaker and sensing paths. An intact breaker label does not prove it can trip. The analogy is explanatory only: people, rights, ecological thresholds and uncertain effects cannot generally be modeled as a single electrical quantity.

### Interface with the Power Evaluation and Witness Report

The author's existing intention is that the Power Evaluation remains **the record**. The Witness Report is important to outreach and human evaluation. This architectural map need not become another form or recordkeeping obligation.

| Question to locate in existing evidence | Source and interface |
|---|---|
| Which power/function is implicated? Who holds it and what lawful limits apply? | Authority Map, Power Map, 3.A.1, 7.1–7.4 |
| Who/what is exposed; how; which effects are foreseeable vs observed? | 3.A.5, 3.A.11, 2.A.1, Definitions |
| Which Floors and rule-specific conditions apply? | Part II and other specific prohibitions; future Floors/Protection view |
| What evidence supports severity and classification, and what remains unresolved? | 3.A.5, 5.1–5.4; minor-power and remedy decisions |
| Which pathways combine across other powers or shared dependencies? | 3.A.5–3.A.6, 3.D.5, 4.1–4.7; future Dependency Map |
| What observable warning/stop applies, and independent actuation/verification exists? | 3.A.5–3.A.7, 3.C.1–3.C.8, 7.4–7.5; protective mechanisms view |
| What was reported, checked, confirmed, actually executed or not established? | Witness Report, 3.C.3, 3.C.8, 3.E.5, 5.1–5.4, 7.5 |
| What restoration, remedy assurance, correction deadlines, recurrence and continuing obligations apply? | 2.A.1, 3.A.8–3.A.10, Part III-D, 4.6, 5.6–5.7; recovery view |

These are lookup relationships only. They neither add mandatory fields nor audit the current Power Evaluation/Witness Report against every requirement. A witness describes an observed fact; an evaluator assesses evidence against the framework; competent independent bodies make applicable decisions and verify execution. Their roles must not be collapsed.

## 10. Assessment and questions

### What the existing framework already does well architecturally

- Distinguishes harm from misconduct, intention, public visibility and consensus; makes foreseeable error and omission explicit.
- Protects persons and living systems, including children, non-participants, vulnerable people, future generations and individual animals.
- Uses Floors as hard constraints rather than benefits/harms to optimize against each other.
- Requires a multi-category, independently evidenced assessment with explicit treatment of combined and downstream consequences, uncertainty and failure to protect.
- Separates foreseeable capability, operational thresholds, signal checking, independent evidence, stop consequences and actual correction.
- Gives repair and remedy readiness their own duties and recognizes persistent structural causes even after compensation or repeated individual correction.

### What warrants investigation before design changes

| Question | Why it matters | Trace |
|---|---|---|
| Can evaluators separate harm categories, affected subjects, time horizons and mechanisms without counting effects twice? | Current categories are coverage prompts, not mutually exclusive units; structural, generational and non-participant distinctions are particularly important. | Definitions; 3.A.5, 3.A.11, 3.D.5 |
| Are other assessed harm and unresolved harm navigable consistently? | Preserve low-harm proof and serious-harm capability; don't invent numeric bands or assume not serious means low. | Definitions; 3.A.4–3.A.5, 3.A.10, 7.2 |
| What justifies each minor-power procedural relief? | Distinguish substantiated harm capability from structural power constraints and evidence simplification. | 3.A.4, 3.A.7, 3.B.5, 3.A.10 |
| How do hard Floor conditions, risk tolerances, early warnings and stop triggers connect in practice? | A classification or allowable operational threshold must not permit a forbidden effect. Trace each protected condition to an applicable observable or other rule-specific enforcement path without changing it. | Part II; 3.A.5–3.A.7, 3.C.1–3.C.3 |
| How do evaluators account for combined effects when evidence about another authority is incomplete? | Need common exposure and contribution methods with appropriate independence, identity protection and conservative uncertainty, without granting cross-jurisdictional control. | 2.A.1, 3.A.5–3.A.6, 4.1–4.7, 5.2 |
| Can omission indicators distinguish protective-function failure from an unsuccessful outcome? | A result alone is not the finding of failure. Avoid making an authority indispensable or expanding it to achieve a guaranteed outcome. | 3.A.5, 3.B.7, 3.D.5, 3.E.3 |
| Can practical verification keep up with speed, persistence and irreversibility? | Prevention may be required instead of stopping later. Distinguish ecological horizon, operational recovery windows, and term. Carry forward the 2.D.7/3.D.1–3.D.2 wording question from reverse map. | 2.A.1, 2.D.7, 3.A.7, 3.D.1–3.D.2 |
| Can people report a pathway without mastering the assessment or attributing cause? | Preserve simple low-friction activation and privacy while distinguishing reports, false alarms, confirmed facts and verified recurrence. | 2.C.2, 2.D.8, 3.C.3, 3.C.6, 3.E.5, 7.5 |
| Are the specific 3.C.5 protections and 3.A.12 allocation provision consistently navigable alongside no-trade and non-negotiable Floor rules? | They address particular competing exposure pathways, not general benefit balancing; preserve all conditions. | 2.1, 2.A.1, 3.A.11–3.A.12, 3.C.5, 3.C.8 |
| Can actual harm reduction, ecological repair, remedy and recurrence be independently demonstrated? | A plan, payment, training or record is not actual correction; preserve evidence and independently accessible remedy after ending. | 2.A.1, 3.A.8–3.A.10, 3.D.1–3.D.5, 4.6, 5.6–5.7 |
| Can the existing evaluation record support these distinctions without duplicate analysis or added user burden? | Test with human evaluators and affected people; reuse common evidence only where specific required conditions are preserved. | 1.7, 2.C.1–2.C.2, 3.A.5, 5.1–5.4, 7.4–7.5 |

### Working conclusion

The Authority, Power and Harm Maps now show three different axes of the same evaluation. The holder and control relationships constrain the source; the specific granted function and its six dimensions constrain its capacity; foreseeable and observed pathways reveal the protected conditions, limits, intervention and repair needs.

This is not a proposal to reduce protection to three generic rules. The current specialized protections may cover distinct failure modes that a blanket principle alone would not reliably enforce. The maps expose where common assessment evidence might eventually help humans find those protections without eliminating their exact conditions.

**Next analytical step:** the Dependency and Independence Map, including shared control, funding, data, interconnections, aggregation, delegation, functional continuity, replaceability, downstream propagation and common-cause failure. Follow with protective/trigger and lifecycle views, and then compare against SCBP-05 and the actual evaluation materials. Keep the eventual question of a single SCBP-04-Maps collection open until the views have been assessed together.

No existing requirements, maps, forms, or repositories have been changed. No new requirements, thresholds, classification levels or exemptions are proposed. The headings, tables and hypothetical pathway model are preliminary analytical decisions; full clause traceability remains in the foundational and reverse maps.
