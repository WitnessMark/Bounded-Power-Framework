# BPF — Architectural Blueprint

*29 December 2026 · Working design for review · Non-binding · No requirement changes*

## 1. The blueprint in one page

**Purpose:** Keep power small, prevent and stop harm, repair harm and correct mistakes. Preserve the BPF's existing protections while making its complexity understandable, navigable, usable and maintainable.

We have completed the initial architectural assessment and agreed on eight design directions. The following is a proposed arrangement of the existing system, not a new edition, a replacement for Reasoning, a grant of power, or an instruction to implement changes.

```text
                         BPF REASONING
                    Why the protections exist
                                |
                  SCBP-04 CORE REQUIREMENTS
             One source of requirement meaning and force
                                |
              +-----------------+-----------------+
              |                 |                 |
          Authority           Power             Harm
         assessment         assessment        assessment
       (shared context)   (specific grant)   (pathways)
              |                 |                 |
              +-----------------+-----------------+
                                |
                         POWER EVALUATION
                 One selected power; linked evidence
                 Applicable requirements and findings
                                |
          +---------------------+----------------------+
          |                     |                      |
       Witness /          Evaluator /           Authority /
    affected person       reviewer              operator views

       Across all layers:
       Floors · anti-evasion · stopping · correction · remedy
       lifecycle · evidence · independence · configuration control

       Engineering support:
       Maps · crosswalks · SCBP-05 checks · existing procedures
       · adversarial scenarios · verification · decision register
```

The diagram represents relationships, not a hierarchy of legal force, a new procedural order, or three permissions. Witness reception remains possible independently of a Power Evaluation or Registration Card. The Floors apply according to their own terms; no assessment is a gate to rights. The existing operative/diagnostic distinction remains.

**Design principle:** Put complexity where it is needed, not in front of every human. Keep the rules auditable, the protection mechanisms specific, and the primary user experience as simple as the real task permits.

## 2. Consolidated author decisions

The following records the author's affirmative responses in the D01–D08 discussion. All eight are agreed *design directions*. They do not constitute assent to individual changes of wording, force, protection, procedure, thresholds, field names, file paths or an edition taking effect. The initial Design Decision Register remains an intact historical snapshot and supporting issue index.

| Decision | Agreed direction | Boundary still in place |
|---|---|---|
| D01 — Extent of reorganization | Option C: establish a navigation-only baseline and explore substantial structural reorganization if it improves the system. | Design first. Preserve exact source and traceability. Demonstrate protection equivalence before approving changes. No minimum word-count target. |
| D02 — Assessment objects | Distinct, connected authority, individual power and harm assessments; Power Evaluation remains the consolidated record. | Shared evidence is not shared authorization. Each power's operation, limits, exceptions and consequences remain distinguishable. |
| D03 — Rule organization | Universal, conditional and specific requirements. | Centralize only genuinely universal meaning; specific conditions, exceptions and safeguards remain testable. No deletion merely because wording repeats. |
| D04 — Classification and relief | Treat minor power as unresolved; separate structural size, harm capability and justification for relief. | Keep all current classifications, eligibility conditions, concessions and exclusions while testing their justification. No new exemption. |
| D05 — Human-facing architecture | One underlying framework, different views; progressively accessible detail. | Witness access independent of technical knowledge, proof or a record ID. Simplification cannot misstate a requirement or hide a failed or unresolved condition. |
| D06 — Maps | Hybrid: one central overview with links to detailed maps and supporting crosswalks. | Maps are non-binding explanatory and engineering tools. Preserve the existing Anti-Evasion Map and references; no rename now. |
| D07 — Quality and change | Preserve baseline, lineage and versions; controlled change proposals; explicit author oversight, verification and independent review. | No silent semantic drift. Separate organizational, editorial, consolidation and substantive changes. Author approval of architecture is not independent verification or adoption. |
| D08 — Scope | Investigate potential gaps individually; distinguish navigation, ambiguity, actual missing protection and matters outside the BPF. | No domain design, new government, or imported authority. Justified substantive proposals require separate decisions. |

The earlier boundaries P01–P07 remain: Reasoning is the founding document; the BPF is not a civilization's complete design; preserve protections; usable complexity is success; necessary planned protective action is not the unplanned compensating action meant by the author's clarification of oversized power; prioritize the Witness Report/Statement and Power Evaluation; proceed autonomously with analysis, not unapproved decisions about protection.

## 3. The information architecture

### 3.1 Separate authority, power and harm without separating their effects

These are logical views of the same assessment, not three new forms, approval bodies or mandatory filings.

| Assessment view | Key subject and questions | Existing inputs / output |
|---|---|---|
| Authority | Which person, institution or relationship actually exercises or materially determines the function? What shared control, resources, delegation, dependence, authorization and oversight exist? Are protective actors actually independent for this function? | Registration Card A1–A6; PE B3/B8/B10; evidence of legal basis, relationship, scope, conflicts and dependencies. Sourced context with scope and version; no institutional blanket permission. |
| Power | What particular function can be exercised, over whom, how and for how long? What are the six dimensions of growth, limits, actual control, necessity, reversibility, stop paths and ending arrangements? | PE B1–B5/B7–B10; current grant/term/evidence where applicable, actual operation and findings; one power stays the principal evaluation unit. |
| Harm | What foreseeable pathway arises from exercise, failure, omission, misuse, combination or downstream effects? Who or what is exposed? What is the severity, reach, duration, reversibility and uncertainty? Which thresholds, Floor conditions and repair/readiness duties apply? | PE B4a/B6/B6a/B9/B9a and related evidence; current low/serious/other/unresolved classifications and required protections, without granting a power. |
| Protective mechanism | Which protective duty applies to this pathway or power, who can act independently, when must action occur, what must be stopped or corrected, and what proves the result? | PE B5/B9/B10; Stop Trigger Record; applicable Core and guidance; actual result, unresolved conditions and source-linked consequence. Cross-cutting connector, not a fourth grant. |

An institution and an authority are not interchangeable. Authority may arise indirectly or through coordinated functions; related entities are not automatically one grant. A supplier's existence is not automatically proof of control, consolidation or material influence. Use the exact applicable definitions and causation standard, with the unresolved I01 wording issue left open.

### 3.2 Logical relationships and evidence reuse

| Entity or link | Architectural role |
|---|---|
| Institution / holder / relationship | Identification and actual locus of control; may relate to several powers. |
| Power / operation / grant | Distinguish function, act or operational instance and authorization, including absent/unverified grant. Distinct functions and grants retain their own boundaries. |
| Harm pathway | May be associated with several powers and affected populations or living systems. Combined contribution is assessed; no arithmetic addition of unlike harms or automatic blame. |
| Dependency / protective actor | Many-to-many links across functions, with actual control, resources, substitutes, independent access and common-cause failure examined as applicable. |
| Requirement / definition | Versioned source meaning and applicability; not copied into each record as altered shorthand. |
| Evidence / finding | Evidence may support multiple specific conclusions; each conclusion retains its own applicability, reasoning and status. |
| Event / required response / actual response | Different facts; record trigger, applicable deadline, scope, ability to act, actual verified result and remaining risk. |
| Correction / remedy / lifecycle | Track actual recovery, downstream effects, continuing obligations and changed authorization or operation separately. |

Proposed engineering contract for reused evidence: source, date, scope/function, version, relevant assumptions, verification status and the conclusions relying on it. A shared fact is not a finding, and a shared finding does not automatically apply to a different power. Changed evidence or dependency identifies every affected record for review under existing rules; no silent overwriting or automatic invented stop trigger.

For example, a city's fire department may have one shared funding arrangement and several powers. The funding evidence need not be repeatedly collected, but the real independence, grant, stop pathway and adequacy of protection must still be established for each relevant function. Necessary planned firefighting remains distinguishable from unsafe over-sized architecture that requires improvised rescue.

### 3.3 Findings are not permissions or scores

Maintain the distinctions already present in the split forms and guidance:

- Sourced facts, UNKNOWN and NONE EXISTS are distinct. Absence of evidence is not affirmative evidence of absence.
- Conforming, not_conforming, not_demonstrated and not_applicable are separate findings with reasons. A known failure is not erased by an unresolved fact. A grouped finding cannot be conforming if an applicable component is not demonstrated.
- Source review, record status, independent validation, actual adoption, operative authorization, requirement finding and physical/operational state are distinct.
- Observed non-adopter assessment is diagnostic; adoption and operative consequences require the existing applicable basis. A record, witness report, checker result or AI assessment does not itself create a lawful order, enact a stop, resolve disputed facts or grant authority.
- No aggregate rating, netting of Floors against benefit, or relaxed threshold inferred from size, labels or incomplete evidence.

## 4. Proposed organization of the Core

### 4.1 The organizing principle

Keep Reasoning in its founding order. Preserve a single coherent authoritative Core (whether ultimately one Markdown file or controlled linked components is a later format choice). The following **logical sections** are candidate homes for current content. They are not new SCBP numbering, a new table of contents in the repository, or renamed requirements.

First make a navigation view over the existing numbers (D01 option A). Then compare a possible rearrangement (D01 option B) against that view. A rule may have one source home and numerous entries in maps and evaluation views. Do not achieve apparent tidiness by removing a protective clause from every other place it actually applies.

The following allocation is at numbered-heading granularity. For a multi-purpose rule, its entire current wording would remain together in the baseline; later proposed splits need clause-level traceability. Front matter, interpretation, 42 definitions and Causation Ladder have their own shared source location and are not included in the 101-heading count.

| Logical home | What belongs there | Candidate existing source headings |
|---|---|---|
| A — Foundation and common interpretation | Conditions, humility, function, limits, uncertainty, emergencies, simplicity; force/status and common vocabulary/interpretation. | 1.1–1.7; existing front matter, interpretation and definitions |
| B — Floors | Four inviolable protective Floors, their precedence and exact specific conditions. Keep the existing four-Floor grouping; make applicable special conditions visible in evaluation tasks. | 2.1; 2.A.1; 2.B.1–2.B.4; 2.C.1–2.C.3; 2.D.1–2.D.16 |
| C — Authority structure and independence | Authorizers, oversight, smallest viable unit, redundancy, coordination, interface/scarcity, dependence and capture. | 3.A.2–3.A.3; 3.B.2–3.B.4; 3.B.6 |
| D — Power boundaries and operating limits | Narrow grant, minor gate, growth dimensions, resources, entrenchment, knowability. | 3.A.1, 3.A.4; 3.B.1, 3.B.5, 3.B.7, 3.B.9 |
| E — Harm and readiness | Assessment and thresholds, cumulative contribution, remedy readiness, non-participants and no trading harms. | 3.A.5–3.A.6, 3.A.10–3.A.12 |
| F — Detection and protective interruption | Tested stop paths, monitoring, pause/stop mechanisms, signal handling, prioritization, conflict and verified cessation. | 3.A.7; 3.B.8; 3.C.1–3.C.8 |
| G — Correction and recovery | Reversibility, irreversibility, containment, unconditional correction, structural contraction and repeated Floor failure. | 3.D.1–3.D.5 |
| H — Power lifecycle and continuity | Long obligations, exit/ending planned, expiration, renewal, necessity, safe succession, protective designation and term/warning rules. | 3.A.8–3.A.9; 3.E.1–3.E.7; 7.2, 7.7 |
| I — Anti-evasion | Common closure and shared responsibility, plus specific fragmentation, indirect authority, data, external-system, propagation, proxy and interpretation safeguards. | 4.1–4.8 |
| J — Assurance and operational records | Independent verification, burden/evidence, inputs, outcome and accountability, enforcement/correction/bypass and operational logging. | 5.1–5.7; 7.3–7.6 |
| K — Framework governance | Structural closure, conflicts, anti-weaponization, review, canonical integrity, no silent weakening and adoption/transition/withdrawal. | 6.1–6.6; 7.1 |

The allocation has been checked against the 101 unique numbered headings in the pinned Requirement-to-Evaluation Crosswalk: all 101 have exactly one candidate primary home, with no omissions or duplicate primary assignments. This is heading coverage only, not proof of clause-level equivalence.

The proposed primary homes are an engineer's initial grouping, not the author's selection of final headings. They complement the lifecycle view rather than replacing it. For example 3.A.7 is a pre-operation obligation and a stop-path design obligation regardless of being listed in F; 3.A.10 remains operative at its actual required times although its primary home is E; 4.6 applies to repair and information as well as evasion; 5.6 connects correction, lifecycle and assurance. The location of a requirement cannot alter who must satisfy it or when.

### 4.2 Universal, conditional and specific are applicability labels

Do not mistake these categories for mutually exclusive physical files or a new precedence ladder.

| Kind | Candidate example to inspect | What must be retained |
|---|---|---|
| Universal principle | 1.3 function over form; 1.4 no expansion of limits; 4.1 closure. | Exact reach and force, including responsibility and evidence; no unrestricted permission. |
| Conditional protection | 3.A.10 remedy readiness where serious-harm capability is established or unclear as specified; 3.C.3 signals that require pause and checking. | Condition/evidence, affected subject, timing, required independent actor and actual consequence; unknown handled exactly as current rule directs. |
| Specific protective rule | 2.D.3 confinement conditions; 2.D.14 accountability and holds; 4.6 propagation. | Every specific gate, exception, prohibition, clock, actor, remedy and downstream effect. A generic statement is not an equivalent substitute. |

A single rule may contain provisions of all three kinds. Floor precedence remains as in 2.1; apply concurrent protections cumulatively as required, not a newly invented general/specific conflict doctrine. Local protections should remain findable in context using links or clearly non-authoritative summaries. A universal statement does not replace a measurable special-case test.

### 4.3 Minor power is a design investigation, not a deletion

Current 3.A.4 is a six-condition conjunctive gate (mode, reversibility/duration, substitute or voluntary benefit, spending, history, and independently evidenced low-harm finding). Preserve the complete existing rule, independent findings, loss-of-status and authorization requirements. Current harm classes in 3.A.5 remain low, serious, other assessed and unresolved; no new classification or generalized low-harm relief.

Use the separate assessments to test each existing concession independently:

| Existing concession | Design question, not a change |
|---|---|
| One authorization covering minor powers | Can distinct grant/limits and stop pathways stay apparent under the shared authorization? |
| Modified authorizing-body eligibility | Is the particular independence and representation arrangement appropriate to the conditions? |
| Short-form harm assessment | Can complete evidence still demonstrate all foreseeable harms low? |
| Exemptions from 3.B.5 cap and 3.A.7 exit rehearsal | Does the justification for each exemption survive, separately from a simpler form? |
| Up to five years, including first authorization | Inspect exact 7.2 limits, loss-of-status transition and independent basis. |
| Deletion record by schedule | Is evidence adequate without weakening any deletion, hold or propagation duty? |
| Separate 3.A.10 qualifying minor-power remedy arrangement | Preserve the distinct no-serious-capability finding, independent complaint route and insurance conditions; test adequacy independently. |

The final design may retain minor power or replace the bundling after separate author decisions and equivalence/substantive review. Nothing in D04 resolves any current concession. A physically small controller affecting a large essential service is a useful counterexample to conflating size with harm.

## 5. Protection architecture: from prevention through repair

The lifecycle map supplies timing across all Core homes. The following is a review lens, not a universal authorization sequence or a replacement for parallel triggers.

| Point in the lifecycle | Questions the architecture must make answerable |
|---|---|
| Prior to exercise | Is authority legitimate where adopted? Is the individual power bounded? Are thresholds, remedies, stop paths and ending mechanisms ready according to the existing gates? |
| Ordinary operation | Are Floors and all limits met, necessary protective functions performed, dependencies and independent control intact, evidence current and harms checked? |
| Signal, violation or ambiguity | What exact condition has arisen? Is a report a signal or verified finding? Which applicable rule calls for narrowing, pause, stop, correction or review, by whom and when? |
| Interruption | Is the required scope stopped, and is actual cessation independently verified where required? Can a separately permitted essential minimum continue safely? |
| Repair and recovery | Who can correct or compensate, contain and reverse effects, propagate correction, fund repair and verify actual result? Are further structural consequences required? |
| Renewal, re-entry or ending | Does current necessity and independent authorization support continuation? Did required deadlines expire? Are outstanding obligations, information, substitutions and designations preserved under their own conditions? |

A paper stop is not a real stop. If two stop paths share one controller, the architecture must expose the shared dependency and test actual independence. Similarly, restoration of essential function is not reinstatement of a prohibited power. There can be multiple simultaneously applicable obligations and clocks; do not force them into one status flag.

Use a **trigger-to-consequence lookup** linking each relevant original clause to signal/fact, evidence threshold, exact actor, start and end of clock, required effect and scope, exceptions/substitutes, actual response and independently verified state. This is an engineering index for V01/V05/V08, not a new catalogue of triggers. The exact clause is decisive; unresolved conflicts go to the existing interpretation process, not the lookup author's discretion.

## 6. Human-facing architecture and record workflow

### 6.1 Different views, one source

| Person | First thing they should see | Detail available when needed |
|---|---|---|
| Witness | A safe way to describe what happened, effect and desired result. | Optional evidence, routes, privacy/sharing choices and what reporting does or does not do. No knowledge of rule numbers or classification required. |
| Affected person | Relevant protection, understandable boundary and how to use the available remedy or challenge. | Exact conditions/exceptions, independence and timing, practical help and source. No prerequisite of a BPF record. |
| Evaluator | The selected power, applicable questions, known/unknown evidence and specific findings. | Authority context, harm pathways, independent review, exact source clauses and outstanding actions. |
| Authority/operator | Actual grant, limits, operative duties, signals, response scope, deadlines and repair/ending responsibilities. | Source, dependent functions and independent oversight; distinct required and actual states. |
| Maintainer/reviewer | Source version, dependency links, proposed changes, test coverage and unresolved interpretations. | Original text, decisions, crosswalks, evidence, difference and independent review records. |

A person needing multiple views does not acquire a different role or authority by switching views. Simplified text must resolve to exact applicable source; where a summary could materially mislead, expose the specific question or condition. No mandatory new intake field, registry or application is proposed.

### 6.2 Preserve the existing workflow

```text
    Registration Card (identity, context, powers)
                  |
        version-linked selection
                  |
            Power Evaluation <--- relevant existing evidence
       one power, findings, sources <--- optional linked Witness Statement
                  |
    linked response / trigger / correction records
       (each with its own purpose and actual status)

    Witness Statement also stands alone.
    Existing adopter process (combined form Part E) is distinct.
```

| Existing record | Place in the blueprint |
|---|---|
| Registration Card | Identifies holder/context, legal basis, adoption status, list of powers; standalone possible. Candidate authority-evidence context view without turning Card into evaluation or grant. |
| Power Evaluation | Retains its primary function: one power, sourced contextual evidence, bounded function, harm pathways and requirement findings. Optional reports remain links; no claim of compliance from aggregation. |
| Witness Statement (user's Witness Report concept) | Low-barrier witness route, including separate private and shareable copies. Does not require institutional participation, known card/power or proof. Do not presume submission/receipt merely because saved. |
| Stop Trigger Record | Exact condition, source, clock, actors, required response, actual status; receiver/checker workflow, not an added witness burden. |
| Authority Response | Version-linked sourced correction, disagreement, information or change notice; cannot erase preceding record or establish compliance by assertion. |
| Combined registration / Part E | Retain the separate adopter authorization workflow, operative gates and supporting records. Draft cannot confer actual authority. |
| Record packet | Delivery convenience with separate identities, statuses and provenance intact. |

The three assessment views could initially be produced by reorganizing references within a read-only navigation prototype for existing records. Do not create three duplicate full assessments or assume the current field schema or vocabulary can be changed. Existing PE sections support this arrangement: B1–B3 scope/authority; B4 findings; B4a harm pathways; B5 stops; B6/B6a Floors/ecology; B7 information; B8 dependencies/growth; B9/B9a events/correction; B10 oversight and inputs; B11 optional witness links, C/D and metadata for evidence/versioning. These are cross-linked, not mutually exclusive blocks.

A view must never hide a nonconforming applicable condition or misrepresent unresolved evidence as protection. Test especially the force and search summaries, data-Floor exclusions and mixed yes/no polarity, grouping and eleven ecological tests (F02–F07). Exact source wins; resolving those findings is separate work.

## 7. Maps and documentation navigation

Proposed logical catalog, not file moves. Retain existing identifiers and names until an approved migration can check references and external links.

| Layer | Source or support | Intended access |
|---|---|---|
| Purpose | BPF Reasoning | Founding order; read directly or use Foundational Map. |
| Binding substance | SCBP-04 Core Requirements, exact edition/status | Canonical source for applicability and protection. |
| Architectural directory | Candidate SCBP-04-Maps overview | Compact navigation to source and detailed non-binding maps; retain existing Anti-Evasion Map. Proposed title only. |
| Detailed maps | Foundational, Authority, Power, Harm, Dependency/Independence, Protective Mechanisms, Lifecycle, Repair/Recovery, existing Anti-Evasion | Engineer/evaluator when a relationship or pathway must be understood. |
| Traceability crosswalks | Reverse Map; Floor-to-Protection; Definition-to-Use; Requirement-to-Evaluation; existing Current Implementation Crosswalk and historical implementation crosswalk | Quality/maintenance; exact source-to-use, not new binding requirements. |
| Test and use guidance | Existing SCBP-03, SCBP-05 through SCBP-08, forms, vocabulary and validator documentation | Existing procedures, checks, scenarios and representation; preserve distinct test, record and operative roles. |
| Working design/quality records | Design Decision Register, Blueprint, Consolidated Architectural Assessment, Civilization Stack Boundary Review | Author/maintainer; design and verification history, not core text. Historic material kept with version. |

Only the overview should need to explain how to navigate the maps. The detailed maps remain individually accessible. The overview can provide entry routes by question (who can act? what are the limits? what stops it? what remains after ending?) and a reverse rule-to-map index. The public user should not need to read it to report harm.

Do not create a parallel authoritative definition set. The Definition-to-Use Crosswalk and Floor-to-Protection Crosswalk are links to source; any newly generated short description must be visibly distinguishable from exact source wording. The consolidated register is the issue tracker, not a second set of requirements.

## 8. Change control and quality plan

### 8.1 The controlled baseline

Use the already mapped source snapshot, not a work-in-progress hybrid assembled from old conversations:

- BPF Reasoning blob `10de486866ae8f12a868dda18f082701bcf36afa`.
- SCBP-04 v1.0.2 development proposal dated 2026-12-26, blob `668d93fce9d07b8bfc7d5aad74afe88f7c99faea`, not in effect/adopted according to its assessed header.
- SCBP-05 v1.0.2 proposed guidance, blob `2abd2c9f12f71b904cc9558ec16a6fb45bfe9f9a`.
- Existing Anti-Evasion Map, non-binding, blob `4441d9efa29326e5a8ebd16fa5ecfc15e18ba90a`.
- Forms/guidance snapshot: commit `39cfce7745acec1ce7429cbabd1ab636a4abfa20`; see the Requirement-to-Evaluation Crosswalk's source register for exact versions and paths.

These are inherited verified identifiers from earlier assessments, not a fresh live-repository audit. Before creating a prototype or migration, re-confirm bytes, status and version against the agreed baseline; if there is a newer branch or another edition, identify differences before choosing a baseline. Do not silently migrate old registrations to this edition.

### 8.2 The traceability chain

For every affected original provision, preserve the chain:

```text
Reasoning passage (or documented later rationale)
      -> original edition / exact rule and clause
      -> protection and conditions / referenced definitions
      -> proposed location and exact candidate wording
      -> applicability, exceptions, evidence, actor, trigger, clock,
         consequence, interdependencies and surviving obligations
      -> affected forms / guidance / checks / tests / public links
      -> comparison and verification evidence
      -> recorded author decision and independent review where required
```

One-to-many splits, many-to-one consolidations, and unchanged clauses need explicit mappings in both directions. A missing original clause or unexplained new candidate meaning is an open defect, not a successful migration. The historical identifier never gets reused for a different meaning. Source/edition anchors remain resolvable even if numbering later changes. Prefer stable conceptual locators and an alias/redirect table, not mandatory new IDs in the requirements. Do not edit source anchors or external links until mapping is approved.

Example of a *design-only* lineage: original 3.A.7 → candidate home F (tested stop paths) → still linked from prior-to-exercise checklist, Independence Map, Power Evaluation B5 and existing stop-path SCBP-05 checks. No change is implied to who tests, when, what qualifies or what happens on failure.

Use a small migration manifest recording original and proposed locators, affected references, new destination, verification result and unresolved issues. Automatically inventory and check local paths, anchors, references, form fields, guidance, bundle sources, vocabulary, validator/test fixtures, publication pages and generated records when accessible; manually inspect semantic references and external citations. A resolvable link is not necessarily the correct link. The maintainer should not have to reconstruct this from memory.

### 8.3 Review gates

| Stage | Deliverable and exit condition |
|---|---|
| G0 — Baseline and design direction | Pinned source and immutable historical artifacts; eight decisions recorded. This blueprint is the proposed arrangement, not yet verified. |
| G1 — Navigation-only prototype | Old source unchanged. Demonstrate two or three representative tasks using existing forms and map links. Capture actual steps/errors/time, unknowns and source retrieval. |
| G2 — Alternative architecture prototype | One contained candidate slice with source-clause allocation, same facts/tasks as G1, applicability and exact old protection manifest. Compare benefits and costs; no Core rewrite. Confirm which structural changes are justified before expanding. |
| G3 — Controlled drafting (future, separately authorized) | Record each change type (organizational/editorial/consolidation/substantive), exact proposed diff, rationale, impacts, old/new crosswalk and test plan. Author approves substantive choices separately, no implied consent from D01–D08. |
| G4 — Verification | All affected old protections accounted for; new claims traced; definitions, exceptions, timing, actuation, dependency, lifecycle and interfaces checked; executable tests and human task results documented. Explicit unresolved failures block release readiness. |
| G5 — Independent review and release (future) | Satisfy existing 6.6 and SCBP-05 Part B procedures including independent published comparison before new edition takes effect. Author approval is separate from reviewer independence, canonical status and adoption. |

No new BPF obligations are created by these project process gates. The drafter cannot certify their own substantive equivalence or represent AI review as an independent actual oversight function. Verification is evidence, not a label. Keep deliberate changes separate from equivalence work. No bulk rewrite or repository edits authorized by this document.

### 8.4 Success measures

Compare the original and prototype on identical tasks: time/steps to find applicable source, ability to distinguish threshold and exceptions, accuracy of specific findings, visibility of a failed/unknown condition, duplicate evidence entry, consistency of independent evaluators, accessibility of witness route, reference resolution, and maintainer effort to trace a changed provision. No arbitrary aggregate score or word-count target. A shorter process that loses a protection fails. Do not claim human usability or operational effectiveness without observations.

## 9. How we will use the cases and open issues

The attached archive contains 94 registration files and one review document. Historical mechanism records span different settings and are useful *candidate* regressions, not verified current facts, lawful grants or applicable edition findings. Some identifiers/versions may differ from present forms; index provenance and deduplicate before use. Do not publish the archive, institutional findings, names or allegations as part of the blueprint or case tests. Prefer fictional/de-identified structural analogues and the existing SCBP-05 scenarios. The author's decision to withhold the real files remains respected; actual release is outside this exercise.

| Example test | What both architecture variants must preserve |
|---|---|
| City fire response: shared institutional context, narrow emergency function | Distinguish planned necessary action from unplanned compensatory intervention. Separate standing vs emergency-created powers, limits, dependent controls, applicable Floors, actual stops. |
| Hazardous-waste disposal: fictional generator, refused collection, shared/downstream water exposure | Identify potential storage/disposal authority, independent safeguards, effects across living systems and people, combined contributions, actual containment and repair; separate motive from evidence of function and harm. Inspired by the user-supplied Rocky River account, not a verified reconstruction or new allegation. |
| Essential-service access controlled by a small function | Low structural size does not establish low harm. Verify refusal/exit, deprivation, exposures, applicable Floors, dependencies and independent remedy. |
| Two nominally independent safety paths sharing a controller | Detect common-cause failure and compare actual actuation, verified cessation, lawful independent minimum and continuing risk. |
| Incorrect adverse data record plus an unresolved other question | Preserve known failure vs unknown, data-Floor scope, retention/hold limits, actual correction and downstream propagation. |
| Witness with no card or rule ID | Safe report without requiring proof, classification or participation; distinct signal, verification, authorized response and evidenced status. |
| Reversed or missed clock after change/re-entry | Preserve exact source deadline and consequence without restarting the clock by transfer, label or new record. |
| Maintainer following a split or moved clause from an old reference | Resolve original wording and proposed destination; include affected fields, checks and tests; demonstrate identical applicable meaning or surface explicit difference. |

Cases are test concepts, not test results. The workflows and checks remain to be inspected and exercised. The register's F01–F08 findings, I01–I10 interpretation questions, C01–C09 candidate gaps and V01–V09 verification tasks are retained by reference, not quietly closed or expanded.

For D08, investigate each potential omission against the exact Core and intent, identify a credible unprotected pathway, consider minimal corrections without new authority, assess unintended dependency/power, and distinguish already protected, evidence/navigation issue, actual omission, outside scope or unresolved. Candidate gap screening does not reopen the Civilization Stack. A verified protective deficiency requiring substantive change goes to the author, not directly into a prototype.

## 10. The next bounded task

**Recommended next step: prepare one small, read-only architectural comparison of the existing and proposed arrangement.** Start with the essential-service example and one shared-authority/independence example, or combine them if the case naturally supports both. Use current source, exact clauses and existing PE questions; build a simple route through the same evidence for each arrangement. Include the relevant old rule IDs, exact meaning and test criteria. Do not turn it into new forms, a full new Core draft, a new website or a map for every possible theme.

Deliver only the following for review:

1. A small current-navigation example and its trace.
2. The same facts through the proposed authority/power/harm views.
3. Which links, duplicated work and ambiguities each arrangement exposes; what is still unknown.
4. A protection-preservation check at relevant clause level, not merely heading coverage.
5. A recommendation on retaining or rearranging the selected slice, with questions only where author intent or a substantive decision is necessary.

Then discuss the result before authorizing the next scope. This makes option C measurable. If navigation alone solves an issue, change nothing in the Core; if deeper arrangement demonstrably helps, design the migration with the same discipline.

## 11. Supporting files and limitations

This document consolidates the agreed architecture directions and the existing assessment corpus: BPF-Design-Decision-Register.md, BPF-Consolidated-Architectural-Assessment.md, BPF-Foundational-Map.md, BPF-Reverse-Map.md and BPF-Reverse-Map-Completion.md, BPF-Authority-Map.md, BPF-Power-Map.md, BPF-Harm-Map.md, BPF-Dependency-and-Independence-Map.md, BPF-Protective-Mechanisms-Map.md, BPF-Lifecycle-Map.md, BPF-Repair-and-Recovery-Map.md, BPF-Floor-to-Protection-Crosswalk.md, BPF-Definition-to-Use-Crosswalk.md, BPF-Requirement-to-Evaluation-Crosswalk.md and BPF-Civilization-Stack-Boundary-Review.md. The exact baseline sources are documented in those artifacts. No repository paths have been changed.

The proposed logical homes, record relationships, evidence-reuse contract, prototype sequence and example selection are engineering recommendations, not independently validated design or newly approved binding provisions. Heading allocation is a planning index only: it does not demonstrate preservation at clause, applicability, evidence, timing or operational level. The prior maps have not established full real-world coverage, actual evaluator usability, code or test correctness, legal applicability, or independent functioning of safety measures. The registration archive has only been inventoried for this planning purpose, not audited. No new requirement, form, policy, source file, registry or implementation is produced or authorized here.

**We now have agreed design direction and a candidate architectural blueprint. No requirements have changed.**
