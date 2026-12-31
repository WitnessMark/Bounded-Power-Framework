# BPF Authority Map — Preliminary Architectural View

**Non-binding discussion document · 2026-12-28 · No requirements or repository changes.**

## Purpose

Make visible **who holds or exercises authority, in what function, through which relationship, subject to what structural constraints**. This is a view of the existing framework, not a new government design or additional set of requirements. It does not prescribe the entities a community must create, classify all influence as authority, authorize new powers or certify the compliance of any actual organization.

Source baseline: [SCBP-04 Core Requirements](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-04-Core-Requirements.md), v1.0.2 draft (not in effect or adopted per header), 2026-12-26, blob `668d93fce9d07b8bfc7d5aad74afe88f7c99faea`; [BPF Reasoning](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/3-Understand-the-Framework/BPF-Reasoning.md), blob `10de486866ae8f12a868dda18f082701bcf36afa`. Companion discussion references: the foundational map, consolidated reverse map and Civilization Stack boundary review.

The first two steps were discussed with the author; steps 3 onward are a preparatory independent analysis, not author-approved architectural choices. Role groupings and example records below are analytical labels: do not use them to reinterpret binding definitions. Rule identifiers refer to SCBP-04. Full clause coverage, applicability and actual evidence remain in the source and reverse map.

## Navigation

- [Step 1 — Boundary of authority](#step-1--boundary-of-authority)
- [Step 2 — How authority arises](#step-2--how-authority-arises)
- [Step 3 — Authority functions](#step-3--authority-functions)
- [Step 4 — Authority relationships and independence](#step-4--authority-relationships-and-independence)
- [Step 5 — Applicability and force](#step-5--applicability-and-force)
- [Step 6 — Structural constraints by function](#step-6--structural-constraints-by-function)
- [Step 7 — Failure and accountability](#step-7--failure-and-accountability)
- [Step 8 — Interface to the other maps and evaluation](#step-8--interface-to-the-other-maps-and-evaluation)
- [Questions and decisions for later assessment](#questions-and-decisions-for-later-assessment)

## Step 1 — Boundary of authority

The present Authority definition describes both a **capacity** (compelling outcomes, allocating resources, restricting behavior or binding future action over others) and **a holder** (person, body, institution or system that holds/exercises powers). The Power definition distinguishes **one specific function** over defined people, things or territory, and Operation is an activity under that power. A single holder can have many powers; an institution is one type of holder, not the unit of authorization.

| Concept | Question | SCBP-04 |
|---|---|---|
| Capacity | What outcomes can be compelled, resources allocated, behavior restricted, future action bound? | Authority definition |
| Holder | Which actual person, body, institution or system holds/exercises that capacity? | Authority, Institution |
| Power | What distinct function and subject of action? | Power; 3.A.1 |
| Operation | Which activity presently exercises it? | Operation; 3.C.2/5 |
| Affected party | Who is affected, even without participation, consent or membership? | 2.1, 3.A.5/11, 3.A.2 |
| Influence | Could an output change a decision or result in a nontrivial way? Does it also meet the separate authority test? | Materially influence; Authority; 4.3; 5.3 |
| Dependency | Would removing a system disrupt beyond scope, incentivize continuation or make replacement impractical within limits? | Dependency; 3.B.6–7 |

An influence may be material without meeting the authority test. Ordinary advice, criticism, journalism, teaching and persuasion that people freely disregard without material cost and without equivalent directive effect are not authority under the definition. Payment, prestige, title, legal form, technical automation or declared voluntary entry do not settle the question. Nor are dependence and actual authority interchangeable: investigate the practical effect and the evidence.

**Open question:** the current definition combines a capacity and holder in the same word. Keep the distinction explicit in maps, without renaming normative terms.

## Step 2 — How authority arises

| Pathway | Meaning | Assessment question | Source |
|---|---|---|---|
| Direct exercise | Holder exercises a compelling/allocating/restricting/binding function itself | What does the holder actually decide or control? | Authority; 1.3; 3.A.1 |
| Delegation | A person or system performs work/actions for a holder; may possess a distinct power if actual function meets test | Is the actor simply providing work, executing an authorized decision, or independently determining outcomes? Does original responsibility persist? | 4.1–2, 4.5 |
| Indirect authority, limb (a) | Influence operationalized into compulsion under the Authority definition, including structured determination or costly refusal/exit as stated there | What specific decision or material exit burden links the influence to a compelling effect? | Authority; Operationalized into compulsion; Material cost; 4.3(a) |
| Indirect authority, limb (b) | Effects at operating scale equivalent to directive control | What practical effects, reach or defaults make it equivalent, independent of intent or label? | Authority; 4.3(b) |
| Coordination | Aligning/prioritizing mechanism is evaluated as separate source of power; reduced independent stoppability constitutes growth | Does coordination create new control, common operation, priority or dependency? Can all parties leave and be stopped independently? | 3.B.3–4, 4.2 |
| Fragmentation and functional continuity | Apparent organizational separation may conceal shared continuing function | Does evidence support evaluating the function as a single authority system for scrutiny; are separate grants still current? | 4.1–2, Causation Ladder |
| External or derived effects | Power may persist via vendor output, inherited data/model effect or external operation | What actually depends on this output, which constraints travel with it, and can it cease/reverse? | 4.4–6, 5.4 |

These are pathways and relationships, not mutually exclusive types of authority. Formal delegation alone does not grant power. Coordination that preserves free exit and independent stoppability is permitted under 3.B.3; a mechanism aligning authorities still requires evaluation as a separate source of power. Shared functional scrutiny is never shared permission to operate.

**Evidence boundary:** the Causation Ladder applies to structural findings identified in its definition. Own-output directive-equivalence under limb (b), 2.D.10 disparity review, and stopping do not require a ladder finding. Tier 5 or stronger is expressly required for consolidated authority and prohibited proxy findings; 4.3(a) is named in the definition's scope but not expressly named in that minimum-tier sentence. Carry forward the earlier SCBP-05 comparison; do not resolve that discrepancy here. No conclusion of consolidation/proxy/operationalization should arise merely from correlated outcome. Where a sufficient tier is required, the burden of rebuttal does not substitute for establishing it.

## Step 3 — Authority functions

The important distinction: **protective authority is still authority**. SCBP-04 explicitly identifies four oversight functions in 3.A.3 (authorize, check signals, audit, hold stop paths). It also assigns specific decisions and tasks to other actors. These are function labels, not prescriptions for separate organizations in every case; legal capacity, authorizations, independence and the specific separation requirements determine who may do each. Some contributors below do not necessarily exercise authority at all.

### A. Operational and protective powers

| Function | What it actually does | Limit / boundary | Source |
|---|---|---|---|
| Ordinary operational power | Performs defined function (allocation, access decision, supply, enforcement, etc.) | Separately narrow grant, no automatic institution-wide grant; own thresholds, term, ending and stops | 3.A.1, 3.B.1 |
| Delegated operation | Performs some or all of authorized function under a relationship | Delegation not escape from limits or responsibility; identify any actual separate power | 4.1–2, 4.5 |
| Coordinating power | Aligns/prioritizes the activities of several powers | Evaluate coordination separately; cannot hinder local stops; constituent grants separate | 3.B.3–4 |
| Protective operation | Stops specified hazards/prevents harm | Separate lawful bounded power; no automatic grant from purpose; omission/failure assessed, specified incident rules in 3.C.5 | 3.A.5, 3.C.5, 3.D.2 |
| Minimum essential function controller | Maintains only separately lawful minimum necessary to prevent an independent Floor violation during interruption/expiry/ending | Independent control, not old authority, no resumed harmful operation/new confinement admission, strict succession/limits | 3.A.9, 3.C.5, 3.C.8 |
| Successor or substitute operational function | Takes over authorized functions/necessary protective capacity or fallback | Existing lawful basis/authorization, own limits, tested stops; actual handover and cessation independently verified | 3.A.9, 3.B.2, 3.C.1/8, 3.E.6 |

### B. Authorization, oversight and checking

| Function | What it does | What it does not automatically do | Source |
|---|---|---|---|
| Formation process | Establishes oversight functions, participation, selection/conflict rules and resources as specified | No new recursive chain; supervised authority cannot control it | 3.A.3; Interpretation |
| Authorizing body | Grant/refuse/narrow/shorten, renew or authorize re-entry with evidence/affected input; set applicable limits | Not operator or unrestricted governor; cannot self-authorize; two-renewal rotation | 3.A.1–3, 3.A.5, 3.E.1–5 |
| Threshold-defining body (shared ecological) | Define shared independent ecological ceiling and common cumulative method | Not a power to grant each contributing activity or disregard Floors | 2.A.1 |
| Additional confirming body | Extra independent check where required, e.g. lot-panel force/confinement, drinking-water transition, specified longer terms | Confirmation limited to defined decision, not grant of more power outside rule | 3.A.2, 2.A.1, 7.2 |
| Audit/evaluation function | Independent inspection, testing and evidence verification | Evidence/finding not by itself authorization, stop implementation or lawful enforcement | 3.A.3, 3.B.8, 5.1–4 |
| Stop-signal checking function | Check uncovered pathway stated facts if true, then independently decide relevant trigger fact, within limits | Not usefulness/cost/popularity balancing, no power expansion | 3.C.3, 3.A.3 |
| Stop-path holder | Activate external independent protection; test actual stop ability | No permission to operate target power; may not require authority cooperation | 3.A.7, 3.C.1/2, 3.A.3 |
| Independent substitute | Perform designated oversight function when primary pauses/fails/deadline expires | No new broad control or self-appointment; same narrow function and deadlines | 3.A.3, 3.C.3 |
| Independence-loss decision/check function | Independently assess material loss of required independence, refer credible evidence; substitute/replacement response | Bare objection not finding; review cannot restore a stopped power | 3.A.3 |
| Independent reviewer | Challenge, appeal, renewal, petition/pattern review, post-stop/post-correction review according to specific rule | Not all reviews are authorization, do not prolong terms or delay stops; review cannot restore stopped power | 3.A.2–3, 3.C.8, 3.D.5, 3.E.2/5 |
| Independent judicial officer | Particular due-process, confinement, search, seizure and other specifically permitted decisions | Not generic power to widen grounds; terms/independence and published law | Definition; 2.D.3/5/15, 3.D.2 |
| Independent clinician | Determine capacity, infection or imminent self-harm risk as specifically required | Clinical finding not a grant of medical/confinement power | 2.D.2–3 |

### C. Repair, information and evidence functions

| Function | What it does | Boundary | Source |
|---|---|---|---|
| Correction / rollback actor | Reduce effects, restore conforming state, isolate, narrow/stop/terminate as required | No admission precondition, no new authority or permanence; short defined correction window, actual effect verified | 3.D.1/3–5, 5.6 |
| Independent remedy route | Investigate/correct/compensate through accessible independent process | Readiness before harm; survives termination, no authority permission or money substitute for stopping | 3.A.10 |
| Financial assurance custodian/provider | Make funded assurance actually accessible through ending/insolvency; insurance may qualify | No general continuation grant; proper resource and purpose limits | 3.A.10, 2.A.1, 3.A.8 |
| Records/evidence custodian | Preserve accountability records/holds, log holds, protect access and purpose | No operative sanction or unrelated use; specific independent hold conditions and privacy | 2.D.14, 2.D.12/13 |
| Independent cessation verifier | Confirm actual cessation and downstream effects, record unresolved state and evidence | No assumption from loss of authorization, notice or successor readiness; no implied compulsion | 3.C.8 |
| Downstream receiver/propagation participant | Notice, purge/correct, certify, preserve auditability and stop reliance on invalid effects where duty applies | Responsibility attaches to function; journalistic, archive and person's own copies exceptions; not blanket authority over third parties | 4.4–6 |
| Independent edition checker | Check protection preservation and reference integrity before edition effect | Drafter cannot certify; not authority to silently weaken or impose a new edition by this map | 6.5–6.6, 7.1 |

### D. Participation, sensing and reporting — not necessarily authority holders

| Role | Function | Source and distinction |
|---|---|---|
| Affected person | Experiences effects; may be heard, challenge, refuse or exit, including rights/Floors for those without participation | 2.C.1–3, 3.A.2/5/11; being affected does not grant power over others |
| Witness / signal-giver | Anyone positioned to observe may signal, accessible reporting and protection from retaliation | 2.C.2, 3.C.3/6, 7.5; issuing a factual report is not necessarily exercising authority; pause conditions prescribed by rules |
| Petition participant | Distinct eligible person subjects a power to early review when attainable threshold reached | 3.E.5; not a stop and not an authorization decision; commercial interest may submit evidence not trigger petition review |
| Independent pattern assessor / count function | Assesses report-pattern conditions, independently counts eligible petitions or declares review due as prescribed | 3.E.5, 7.5; not authority to erase reports, invent proof from counts or grant renewal |
| Public evaluator | Records observable outcomes, evidence and findings; WitnessMark Power Evaluation is intended as public-facing record | Force and Status, 5.1–5; diagnostic evaluation of nonadopters does not compel operation or stopping. Evaluate any actual use of output under Authority definition |

**Observation:** Do not collapse monitoring, checking, declaring a finding, issuing a stop, executing it, verifying cessation, remedy and re-entry into one generic oversight function. Nor assume each label requires a new organization. For electrical protection, sensing, relay decision, interruption device, independent backup and verified isolation are functionally distinct.

## Step 4 — Authority relationships and independence

An organization chart alone cannot expose actual control. Record functional relationships, their direction, evidence, and which powers/operations they connect:

| Relationship | Examples of material control or dependency | Relevant source |
|---|---|---|
| Grant / renewal / re-entry | Who can authorize, refuse, narrow or shorten? Who selects them? | 3.A.1–3, 3.E.1–3 |
| Operation / delegation | Who determines decisions; who performs work; who retains responsibility? | 4.1–2, 4.5 |
| Coordination / combination | Shared priorities, synchronization, joint authority, cross-domain data | 3.B.3–4 |
| Financial / beneficial control | Funding, payment, budget pressure, penalty proceeds, personal financial stakes, a beneficiary able to influence oversight | Independent definition, 3.A.3, 3.B.6, 3.C.6 |
| Appoint / remove / staff | Structural control of appointment, hiring, selection, replacement or conflicts | 3.A.2–3, Independent definition |
| Information / evidence / model | Access to evidence, sole data source, structured reliance on output, inability to audit, proxy linkage | 3.A.3, 3.A.5, 4.3–7, 5.1–4 |
| Infrastructure / operational dependency | Shared supplier, staffing, access, control platform, physical system or data path; replacement infeasible | 3.B.2/6–7, 3.C.1 |
| Stop / review / substitute | Who can trigger, execute, override (prohibited where applicable), substitute, review and independently verify? | 3.A.7, 3.C.1–8 |
| Remedy / succession / output lineage | Who can deliver remedy or lawful minimum, which downstream effects need correction? | 3.A.9–10, 3.C.5/8, 4.4–6 |

Screen independence using the **Independent** definition and role-specific conditions: funding, appointment, removal, staffing, control, reliance for data/operations, reciprocal arrangements, beneficiaries, conflicts and cooling-off periods. A cooling-off interval alone is not evidence of independence. 3.A.3 has a conditional public-funding provision, not blanket exemption. 3.A.2's panels and 3.A.4 minor-power authorizers have explicitly limited provisions; do not generalize them. 3.A.7 sets its own external stop conditions. The dependency map will examine these pathways in depth; at this stage retain links rather than duplicate detailed analysis.

**Example:** The water regulator may be formally independent of the utility but if the utility hosts its only evidence system and can shut off access, that is an operational dependency requiring assessment. Two separate stop holders relying on the same unavailable control service may fail together. This is a hypothetical example, not a finding about any actual utility.

## Step 5 — Applicability and force

Classify applicability separately from function, size and harm.

| Field | Existing BPF meaning |
|---|---|
| Adoption | Adopter formally accepted the requirements; 7.1 covers its powers and controlled entities, transition, withdrawal, edition and transferred powers |
| Diagnostic | For nonadopter, rules define a public finding: conforming, not conforming or compliance not demonstrated; no framework execution of pause/stop/remedy |
| Normative | Floors, Part I, Part III-C/D state illegitimacy claim whether adopted or not; 3.A.7 testing carries III-C normative force as specified; not power to compel |
| Authority / power evidence | Distinguish declared role, actual effects, authorized range and independent verification. For nonadopters unavailable evidence alone is not proven substantive violation; adopting proof duty remains binding (5.1–2) |
| Version and grant | Applicable effective edition under 7.1, distinct power authorization term/status; Working v1.0.2 is a draft; do not mislabel it as adopted/effective |

**Observation:** Public/private/voluntary/technical/governmental, adopted/nonadopted, authority function, structural power and harm are different dimensions. A classification by sector cannot substitute for any of them. An unverified actor or lawful route remains unknown: 3.C.8 forbids inventing a holder or assuming safety. No map can grant an actual BPF enforcement power.

## Step 6 — Structural constraints by function

Use references to the current rules instead of copying their normative text into the map.

| Constraint family | Applicability / relevant function | Source pointers |
|---|---|---|
| Universal constraints and protected Floors | All in-scope authority; force as defined in Force and Status | 1.1–7, 2.1 and Part II; no expanded power from intent or protective purpose |
| Narrow grant and structural size | Each power including protective/oversight functions, as applicable | 3.A.1, 3.B.1–7, 7.2 |
| Authorization and independence | Authorizers, review and oversight functions with specific formation/rotation/substitute conditions | 3.A.2–3, Independent definition; minor relief only under 3.A.4 |
| Observable limits, evidence and harm assessments | Operational function, threshold setters, authorizer, independent checkers | 3.A.5–6, 3.A.11–12, 5.1–4 |
| Protected capacity to interrupt | Owner/holder, external path holders, checking bodies and independent substitutes | 3.A.7, 3.C.1–8 |
| Continuity without entrenchment | Powers affecting essential functions, fallback, succession, independent controller, recipients | 3.A.8–9, 3.B.2–7, 3.C.5 |
| Corrective and remedy functions | All powers have readiness, harm-conditioned additional protection; independent corrective and remedy routes | 3.A.10, 3.D.1–5, 4.6, 5.6–7 |
| Visibility, challenges and reporting | Authority, monitors, affected people, witness assessors, public evaluator | 2.C.1–2, 2.D.8–9/12–14, 3.B.8–9, 3.C.6, 3.E.5, Part V, 7.3–7 |
| Anti-evasion | Functionally equivalent exercise and traced participants, subject to evidence and adoption distinctions | 1.3, Part IV, 5.4, Causation Ladder |
| Renewal and ending | Authorizer, holder, independent reviewers, substitute/successor, cessation and remedy functions | 3.E.1–7, 3.C.8, 5.6, 7.1–2 |
| Specific function constraints | Force/confinement, emergency medical/identification/search/seizure/movement, ecological threshold and designated protection, information etc. | Part II and related Parts III–VII; no classification itself confers authority |

Do not treat this table as an applicability checklist sufficient for compliance. Different powers held by one institution may invoke different specific safeguards. Structural constraints (scope, duration, reach, speed, intensity, opacity, interfaces, resources) apply to a power, while holder-level aggregate findings and cross-system relationships have distinct conditions. Harm class is separately evidenced; serious and low harm determine some protections (3.A.5/10), not a general right to force or confinement. Minor status is a composite classification, unresolved design question, and no waiver of Floors or stop paths.

## Step 7 — Failure and accountability

| Function or relationship fails | Current-response interface | Source |
|---|---|---|
| Authorization absent/invalid/expired | Stop and re-entry as prescribed; public diagnostic finding for nonadopter | 5.5, 3.E.1, Force and Status |
| Required oversight not formed | Dependent operation cannot obtain permission via interim appointment; Floor minimum exception only under applicable rules | 3.A.3, 3.C.5 |
| Material loss of independence / overdue check | Independent referral, predesignated substitute, replacement on established loss; if neither works pause/stop as required | 3.A.3, 3.C.3, 5.2 |
| Required stop path fails | No operation before tests; during operation all external paths failed -> entire power loses grant/stops; if qualifying external path remains but another required path fails, dependent operation stops; re-entry | 3.A.7, 5.5 |
| Threshold crosses / factual signal | Automatic stop for actual crossing; signal pause/check or uncovered pathway process with time limits and substitute | 3.C.2–3 |
| Protective service would otherwise violate Floor | Only independent separately lawful essential minimum, not harmful operation; use ready alternate/substitute, report failure and unresolved risk | 3.A.9, 3.C.5/8 |
| Loss of actual control / unverified cessation | Use available lawful paths, distinguish ordered consequence from actual effects, preserve evidence/remedy, cannot invent control/permission | 3.C.8 |
| Required correction missed or bypass established | End implicated power under 5.6 or 5.7 (including same-authority powers used in bypass as applicable), not another informal extension | 5.6–7 |
| Power ends | Verify cessation and downstream effects, remedy survives, no default reinstatement | 3.C.8, 3.E.1/6, 4.6 |

**Electrical analogy:** a breaker having a valid instruction to open, a breaker actually opening, and independent verification that the affected circuit is no longer energized are different states. A backup power supply for a necessary protective function must not energize the failed harmful circuit. Record actual ability, actor and evidence of control—not just the authorized organization chart.

## Step 8 — Interface to the other maps and evaluation

The user wants the Power Evaluation to remain the principal public-facing record, alongside Witness Reports. No new forms or schemas proposed here; the following fields describe information already relevant in the map, for comparison with existing artifacts.

| Candidate information to locate or link | Why | Related map |
|---|---|---|
| Holder identity/type, actual function and available lawful basis, affected parties, supporting evidence | Identify authority rather than infer from label | Authority map |
| Individual power identifier/grant/current term and actual operation | Avoid confusing institution with one power | Power map |
| Pathway (direct/indirect, delegation, coordination), connected powers and evidence tier when applicable | Identify actual exercise and structural findings | Dependency/anti-evasion maps |
| Function-specific authorizer, checker, stop holder, reviewer, substitute, successor, remedy route (where applicable) | Identify who can perform each protective action, independently | Authority/dependency/protection maps |
| Material control pathways, evidence of independent status and lost/unverified dependency | Assess actual control, no guarantee from name | Independence/dependency map |
| Adoption/edition, applicable force, evidence strength/status, recorded finding | Distinguish diagnostic from adopted operation | Evaluation/configuration maps |
| Structural limits / harm classification / observable protection | Determine applicable safeguards using linked power and harm evidence | Power/harm/protection maps |
| Current state, required consequence, actual execution, verified cessation, remedy | Keep observed state separate from obligation | Lifecycle/repair maps |

**Illustrative small-city case, not actual evaluation:** municipal water office authorizes no power merely from name; distribution operator may allocate supply, billing platform may produce binding cutoff scores, maintenance vendor may perform delegated work or exercise an independently identified power, and independent authorizer may grant/limit each power. A watershed threshold body sets a shared limit; a checker tests a reported trigger; a stop holder executes the required protective response; a verifier checks actual cessation. Water service itself may need a separately lawful independent minimum, not renewed permission for a harmful distribution operation. Residents submit evidence and use challenge/protection routes; an evaluator records findings without implied legal control. The Power Map identifies each function's dimensions and limits; the Harm Map traces effects including combined impacts. This example exposes why one institution-level score is insufficient.

## Questions and decisions for later assessment

1. **Boundary of one power:** How can distinct capacity, function, operation, holder and coordinated system be identified consistently by ordinary evaluators, including distributed automated decisions?
2. **Indirect authority:** Reconcile exact applicability of limb (a), material cost and operationalization, and the previously flagged SCBP-04/05 minimum-tier issue. Evidence of material influence is not alone authority.
3. **Role separation vs independence:** Which functions require distinct independent bodies under exact text, and where can roles be concurrent without a control relationship? Map prohibitions before considering blanket separation or new offices. Is the endpoint of the authorization chain clear?
4. **Structural dependency checks:** Can one method for funding, personnel, evidence, shared infrastructure, and appointment/removal support multiple requirements without weakening role-specific conditions? Account for indirect control, influence, common-cause failure and hidden status/role stacking (Civilization Stack CU-10/11, TECH-11).
5. **Scope of coverage and lawful capacity:** How are unknown authority holders, nonadopters, contracted or external actors, adoption/version and enforceability handled? Do not claim legal powers the framework does not confer.
6. **Minor power and procedural relief:** Evaluate authority roles/relationships, the individual power and harm separately first. Existing minor criteria 3.A.4 combine all conditions; no change to relief or claims of sufficiency. Check 3.A.10 and 7.2 later.
7. **People's agency:** Reporting, participation, petition count, pattern review, actual stop and public evaluation are distinct. Design an accessible route for affected people, including children, nonparticipants and those unable to advocate, without treating there being no complaint as safety.
8. **Readiness and evidence:** Structural capability must be demonstrated including loss of independent protection and lawful means to execute stop, handover and remedy. Planned protective actions are part of the original architecture; do not confuse them with unplanned compensating heroics.
9. **Scope of map:** The labels, fields and views are provisional discussion tools. Should this authority map eventually join a unified SCBP-04-Maps document? Only after reviewing the other maps and usability; retain existing anti-evasion content and source references.
10. **Coverage check:** This view links major structural constraints, not all 101 rule clauses nor full role-to-rule applicability tests. The consolidated reverse map remains the fuller requirement trail. Verify with test cases and actual human evaluators before any proposed change; no independent 6.6 preservation check performed.

## Preliminary assessment

A useful Authority Map separates identity, function, actual capacity, relationships, applicable force and evidence. It neither defines a governing hierarchy nor treats "authority" as a moral accusation. SCBP-04 already covers many of these components, but their relationships are scattered. Structural independence is a central recurring constraint and deserves a shared assessment view; that does not mean replacing the specific rules.

Keep the **Power Map** as the next view of distinct powers and six growth dimensions with authorization and operational boundaries, followed by harm and dependency/protective lifecycle views. Decisions about redesign, threshold changes, new rights from other domains, and any new normative classification remain with the author after analysis. No requirements, forms, repository files, or existing maps modified.

