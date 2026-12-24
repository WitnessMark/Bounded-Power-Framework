# Outstanding Considerations — Adversarial Desk Review

*2026-12-22 · Core Requirements v1.2.3, dated 2026-12-20 · Assessment by ChatGPT, an AI drafting collaborator commissioned by the maintainer. Not independent of the project, not a 6.6 independent check, and not an operational test or finding about a real authority. The [Core Requirements](../../01-Framework/SCBP-04-Core-Requirements.md) govern.*

The review examines four conditions in which the limits may appear to work for each power alone but fail when powers, people or dependencies are considered together. It distinguishes a failure of the proposed structure from a failure to implement it, and both from a question that has not been tested.

## Design horizon and scope

The framework was conceived for authority several generations into the future, originally some forty to a hundred years ahead. The aim is to build institutions whose powers can be separated, stopped and replaced without keeping a large existing structure intact at any cost. This is a design horizon, not a forecast or a time limit, and it postpones none of the requirements of an adopted edition.

Three settings must be kept separate:

| Setting | What the framework does | What remains to be shown |
|---|---|---|
| Outside examination of a present-day authority | Records what exists and compares it with the Core Requirements. Missing evidence is not evidence of a substantive violation (5.2). | The accuracy and usefulness of the record. No adoption or enforceable stop follows from an outside record. |
| Adoption and transition | Under 7.1, adoption covers every power and controlled entity. Existing powers are authorized within 12 months, or on an independently approved schedule of up to 3 years, with force and confinement powers first within 12 months. The Floors, term limits and stop paths apply during transition. | Real independent authorizing and stopping capacity, feasible changes within the schedule, and continuity of minimum essential functions. Transition is not a waiver or permission to adopt only the convenient powers. |
| Institutions designed under the Core Requirements | Each power is granted, tested, operated, renewed, replaced or ended on its own terms; necessary functions are independently redundant. | Whether that design works under load, scarcity, drift, conflict and changes in the surrounding institutions. Compliance cannot be assumed merely because an authority adopts. |

A mixed setting is likely to test the architecture most sharply: an adopter uses suppliers, data or services from authorities that have not adopted. The adopter remains responsible for its effects, inputs and stop dependencies (4.1, 4.5, 4.6); the requirements do not thereby grant it power over the non-adopter. A conflicting legal mandate is addressed in 3.C.7; recording a conflict is not a legal ruling on how it will be resolved.

The distinction is already present in the documents: the [README](../../README.md) names future design and present-day records; [What This Is and Is Not](../../00-Reading/3-Understand-the-Framework/What-This-Is-and-Is-Not.md) describes the expected benefit of the same questions across institutions and the limited claim of visibility; [SCBP-01](../../01-Framework/SCBP-01-Orientation.md) explains the difference in force; [SCBP-03](../../01-Framework/SCBP-03-Operations-Manual.md), Stage 0 and Step 1.11, and [SCBP-07](../../01-Framework/SCBP-07-Integration-and-Adversarial-Testing.md), Part I, give the separate procedures. This review develops the implications; it is not a replacement for those documents.

## Method and limits

Repository snapshot: commit 9677be407ba305a64b942fce7ba7a76330f1d745. Core blob: 3a0ab6b2add02b56432510b26bd8bb8ce9b409c4. The current tree contained 196 files; their bytes were matched to the Git tree. The relevant reading, framework, assessments, analytical standards and existing tests were examined. This is not a line-by-line independent verification of all 196 files.

Each case below is a constructed counterexample, with stipulated facts and, where used, invented numerical fixtures. None is a claim about a real institution. Counts and arithmetic illustrate a relationship; they are not proposed universal limits, thresholds or empirical results. The desk tests trace those conditions against the cited rules. A model can show a proposed arrangement failing on its own assumptions; it cannot establish that a real stop works or that a person can use a protection. See [SCBP-05](../../01-Framework/SCBP-05-Testing-Protocol.md), Check 7b, for the evidence needed.

## 1. Independent bodies with a common dependency

**Case.** Three separate, independently appointed stop holders use the same authentication service. The operating system can continue when that service fails. All three stop holders lose the ability to send an effective stop.

| Single fault | Usable paths in the model | Operation can continue |
|---|---:|---|
| None | 3 | Yes |
| Loss of the shared authentication service | 0 | Yes |
| Same loss, with one genuinely separate local path | 1 | Yes, until the remaining path acts |

The last row removes the stipulated common fault but does not establish that the separate path works, meets its time limit or is held independently. A nominally separate service that relies on the same credentials, network, administrator or data source may reproduce the first fault.

**Existing safeguards.** 3.A.3 requires independent oversight and an independent substitute; 3.A.7 requires tests, a working external stop and a maximum time to actual verified cessation under foreseeable failures. 3.C.1 expressly forbids a common dependency disabling every stop path while the operation can continue. 3.B.6–7 restrict dependency and entrenchment. A demonstrated defective required path invalidates authorization for that operation (3.A.7, 5.5). The test is already in SCBP-05, Check 7b and T7–T8, and SCBP-07's shared-failure scenario. No change to the rule is indicated.

There is a second fault to test. Suppose the stop paths remain usable, but the primary checking body and its designated substitute both rely on the failed service. 3.C.3 specifies the outcome after both miss their applicable time limits: a pause becomes a stop, or a pathway signal takes effect as a pause. These outcomes cannot be contingent on the failed bodies' cooperation. The fault should be detected even where failures are intermittent or the standby has not yet been called. A failure of independent review is also covered by 5.1 and 3.B.8; an expired grant cannot continue while a renewal body is unavailable (3.E.1–2).

**Outstanding test.** Map the primary, substitute, communication, evidence and actuation dependencies together, including common administrators and upstream suppliers. Exercise the loss of each foreseeable shared dependency while the operation is capable of continuing. Verify the actual timeout result, not the existence of a written timeout. Also exercise prolonged loss of both authorizing and review capacity while stop paths remain available, before and at renewal. The substitute must be capable of acting, not merely named. If a later test shows that the duty to maintain a working substitute cannot be checked before it is needed, examine whether guidance or the existing authorization evidence needs clarification; the duty itself is already stated.

## 2. Stopping a harmful power without stopping a necessary function

**Case.** A water provider has two powers: sending service-disconnection commands and operating the supply system. They share a controller. An independently confirmed stop applies to disconnection. The only tested stop shuts the controller down, interrupting the water supply as well.

| Proposed stop action | Disconnection command halted | Unrelated water supply preserved |
|---|---|---|
| Shut shared controller | Yes | No |
| Isolate the disconnection function | Yes | Yes, on the stated model |

The second row illustrates separation, not evidence of an actual working stop. A queue of already-issued disconnection commands, a downstream contractor, or a retained credential could leave effects running after isolation. The stop must reach those effects.

**Existing safeguards.** 3.A.1 separates grants; 3.B.2 requires smallest capable units and independently transferable necessary functions; 3.B.3–4 constrain interdependence and protect local stops. 3.C.5 requires the stop to reach the implicated operation, not unrelated powers. Where stopping the implicated operation itself would breach a Floor, only its minimum essential function continues under the controller and time limits in 3.C.5. That is different from allowing the unrelated water-supply power to carry on under its own grant. 3.C.1 requires stop coverage through migration until actual cessation or a verified authorized handoff; 3.A.7 and 3.C.8 require tested, timely cessation including continuing effects. The existing SCBP-05 T4 and T11 and SCBP-07 essential-function and dependency scenarios reach these failures.

**Outstanding test.** Trace an adopting provider's essential function from its grant through a failure, isolation, independent control if needed and successor handoff. Test loss of shared hardware, software, contractors, staff and data; check the prior grant's queued and derived effects. Test restoration only by the appropriate re-entry or authorized successor, not by ordinary operators. Check both failure to protect and harm from the power's exercise (3.A.5). Where a live drill would cause harm, use a representative test with independently verifiable supporting evidence (3.A.7).

In a mixed setting, a non-adopting supplier may have no obligation under the framework to provide an independent stop or permit transfer. The adopter cannot count an unavailable path as working. If a necessary function is not transferable and the minimum essential function cannot be controlled as 3.C.5 requires, the arrangement has not demonstrated the required structure. The answer is neither to keep the harmful operation nor to abandon the people dependent on it. The structure, transfer capacity or adoption readiness has to change. Rule 7.1's schedule does not excuse missing Floors or stop paths. This is an implementation and transition problem requiring evidence, not an established gap in the rule.

## 3. Small powers and cumulative irreversible harm

**Case.** Two small, separately authorized activities affect the same living system. An independent threshold is illustrated as 100 units. Existing combined exposure is 65. Each authority proposes an additional 20. Each local decision, based on the same old snapshot, records 85. The combined exposure would be 105. The figures are invented for the accounting exercise; they neither describe a real ecological system nor establish capacity up to a boundary.

**Existing safeguards.** 2.A.1 requires an independent threshold, a common method for cumulative accounting, and evidence that operational limits counted with existing and reasonably foreseeable contributions, including other authorized uses, keep the system within the threshold without accumulating toward crossing it. Missing knowledge about other contributions is not available capacity. Reversible damage must be repaired without accumulation into irreversible harm; 3.D.2 requires prevention where later reversal cannot work. 3.A.5 requires combined harms and an accumulation window; 3.A.6 requires warning and correction before harm or loss of stoppability. 3.A.4 gives no release from Floors, stop paths or harm-based remedy merely because a power is minor. SCBP-05 Check 12, Check 15, T9 and T13 are relevant. The modeled outcome fails 2.A.1; each separately acceptable-looking calculation cannot justify the two grants together.

The same difficulty can arise without an ecological threshold. A short denial of a benefit, repeated by independent institutions, may combine with other restrictions to remove a person's practical ability to act (2.B.1, 2.C.2, 3.A.5–6). Each delay being reversible in isolation does not establish that the combined harm is reversible. Evaluate the evidence of combination without presuming that every participating institution is one authority: consolidation is subject to the Causation Ladder (Definitions; 4.2).

**Outstanding consideration — concurrent authorization.** The ecological rule states the required combined result and evidentiary burden. It does not prescribe a protocol for two independent bodies making decisions at nearly the same time, or receiving delayed information from another jurisdiction. Test whether a common accounting method with current commitments, pending grants, uncertainties and reassessment on changes can prevent double-counting of the same remaining margin. Test concurrent decisions, late evidence, withdrawal, and a non-adopter whose contribution is unmeasured. If the demonstration depends on an accounting service, test its failure and who controls it. The method must not become a power to direct other jurisdictions or a claim to ecological capacity. No grant should be treated as justified by a stale estimate that cannot demonstrate the combined result.

For non-ecological combined harms, test who can obtain and verify the necessary evidence across powers without imposing profiling or broad collection of personal information (2.D.12, 3.A.5, 5.1–2). The question is how the current burden is satisfied in practice, especially when evidence is unavailable. The rules already reject a local-only assessment. If independently operated grant and threshold processes cannot meet that burden without a new or concentrated coordinating power, further review is needed. This is a candidate for clarification after testing, not a proven authorization loophole or a proposal for a new central allocator.

## 4. Visibility without understanding

**Case.** Every document required for a power is published. The scope is scattered across several long documents and the stop holder is described only by a technical identifier. An ordinary affected person cannot find what the power may do, when it ends, who can stop it, who renews it, or whether it has grown. The institution can truthfully say it published everything.

**Existing safeguards.** Publication alone is not compliance. 1.7 treats complexity as growth and prohibits dependence on specialists. 2.C.1 requires a practically understandable explanation when acting on a person; 2.C.2 requires protections usable without extraordinary effort. 3.B.9 names the five answers and treats opacity caused by complexity as concealment. 7.4 calls for plain-language records and maps. The [Visibility Sufficiency Standard](../01-Analytical-Standards/Visibility-Sufficiency-Standard.md) already states the test. 5.1–2 separately protect meaningful independent analysis. The modeled information dump fails even if the publication checklist passes.

**Outstanding test.** Use an independently evaluated practical task with ordinary affected people representative of those who use the protection, including people who face access, language or disability barriers. Ask participants to find the five answers and the actual route to question or stop an action, without instruction from a specialist. Record barriers, unsuccessful attempts and false or contradictory answers, not only completion time. Do not expose personal information or require participants to put themselves at risk. A document checker can test structure; it cannot establish comprehension. No universal time, reading level, or pass percentage is added here.

The expected benefit of a common set of questions, terms and procedures across adopting institutions is less repeated learning. Familiarity is not proof of accessibility. Both novice and experienced users need to be able to use the protection, including if the common software provider is unavailable. An interface may expose the same record in a short view, an expandable outline or full detail. None may change the record or hide a limit. These are practices to test, not new binding form requirements.

## 5. A cross-cutting consideration: a common standard is not shared control

Small authority and independent redundancy are deliberate design choices (3.B.2). A predictable form, portable record and familiar route to challenge may reduce the cost of participation. A common provider of identity, evidence storage, classification, stop routing or authorization may instead make otherwise independent units fail together. A common standard does not require a common operator.

Test three things before treating a system of smaller authorities as more resilient:

- Can each unit use a different implementation of the common standard, replace its provider, and perform its necessary function within its grant? Can it act on a local stop without approval of the common service (3.B.2–4, 3.B.6–7)?
- Does a cap on structures or interfaces leave a practicable path for an independently authorized replacement and safe transfer when the incumbent stops? 3.B.4 already prohibits limits that entrench or prevent replacement. Test a fully allocated domain, including simultaneous failures, and whether a proposed transfer can comply without extending expired grants or widening a limit by interpretation. Reserve capacity or a different interface arrangement is a design question, not a new entitlement to exceed a cap.
- Who can change the common standard or refuse access to its processes? Where its outputs become operationalized into compulsion, or equivalent to directive control, assess that power separately (Definitions; 4.3, 5.2). The framework's own [record](../../04-Registry/SCBP-REG-0001-BPF.md) and [Standing Positions](Standing-Positions.md), positions 1 and 7, identify the unresolved questions around the project itself, including the effect of the first adoption under 7.1. That record is a self-assessment against an earlier edition. Review it and the proposed public register's powers before a live intake or records platform is authorized. Do not assume that a publication service is harmless merely because its purpose is accountability.

## Findings and work remaining

| Case | Desk-review finding | Next evidence needed |
|---|---|---|
| Common failure of stop paths | Already prohibited; the stated model fails. | Fault tests of actual paths and oversight substitutes, including silent loss of capacity and timeout behavior. |
| Essential function during a stop | Already constrained; the broad stop in the model fails. | Tested separation, continuity, independent control and transfer, including partial adoption. |
| Cumulative harm across small powers | Already constrained; the modeled combined exposure fails. | Concurrent grant and shared-threshold accounting, cross-boundary evidence; review whether guidance or a rule clarification is needed after testing. |
| Published but unusable information | Already prohibited; access is not comprehension. | Independent practical accessibility checks under ordinary conditions. |
| Common standards and independent units | Architecture favors independent redundancy; central dependency and entrenchment are constrained. | Interoperability, replacement at capacity, first adoption and standard-maker/platform self-assessment. |

These cases do not establish a new defect in the binding text. They identify how a design can fail the text, how an apparent safeguard may fail its purpose, and what has not been shown. The concurrent-accounting and initial/continuing oversight readiness questions merit particular independent examination. If a test establishes a genuine protection gap, state the smallest proposed change separately, trace its interactions and submit it to the process in 6.6. Do not change the Core Requirements through a reference assessment or turn a chosen test method into a rule.

The work most worth doing next is not to add a stricter sentence to every rule. It is to show whether the structures described by the rules can be made to work together.
