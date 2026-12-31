# BPF Reverse Map — Consolidated Architectural Assessment

**Non-binding discussion reference. No changes to requirements.**  
**Date:** 2026-12-28. **Coverage:** Force and Status, Interpretation, all 42 definitions plus the Causation Ladder, all 101 numbered SCBP-04 requirements in their existing order, and the closing boundary.

## How to use this document

This is the reverse direction of the foundational map: it asks **why a current requirement exists**, what founding concepts it serves, where it adds a specific mechanism or protection, and what should be tested before changing its organization. It is not a proposed edition, a replacement for SCBP-04, an independent certification, or a verdict that every provision is perfect.

The two maps work together: BPF Reasoning → SCBP-04 (the existing foundational map) and SCBP-04 → BPF Reasoning (this document). Keep the original identifiers and source versions stable; if requirements are eventually reorganized, preserve a version-to-version crosswalk. Do not force an original concept to have exactly one destination.

This consolidation incorporates the earlier conversations, the existing foundational map and the completion-pass document. Where earlier assistant wording is no longer available verbatim in the accessible conversation, the entries have been reconstructed against the same pinned source text, the available discussion and the foundational map. Accordingly, it is a consolidated analytical reference, not a verbatim transcript of every earlier response. Questions not recoverable verbatim are not represented as the author's agreed decisions.

## Contents

- [Baseline and method](#baseline-and-method)
- [Author clarifications and working decisions](#author-clarifications-and-working-decisions)
- [Force and Status](#force-and-status)
- [Interpretation](#interpretation)
- [Definitions](#definitions)
- [Causation Ladder](#causation-ladder)
- [Part I — Foundations](#part-i--foundations)
- [Part II — The Four Floors](#part-ii--the-four-floors)
- [Part III — Core Constraints on Authority](#part-iii--core-constraints-on-authority)
- [Part IV — Structural Closure and Anti-Evasion](#part-iv--structural-closure-and-anti-evasion)
- [Part V — Verification, Accountability, and Enforcement](#part-v--verification-accountability-and-enforcement)
- [Part VI — Governance of the Core Requirements](#part-vi--governance-of-the-core-requirements)
- [Part VII — Binding Operational Requirements](#part-vii--binding-operational-requirements)
- [Cross-cutting assessment](#cross-cutting-assessment--what-the-map-revealed)
- [Carry-forward questions from the foundational map](#carry-forward-questions-from-the-foundational-map)

## Baseline and method

- [SCBP-04 Core Requirements](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-04-Core-Requirements.md), v1.0.2 development proposal, 2026-12-26, Git blob `668d93fce9d07b8bfc7d5aad74afe88f7c99faea`. Draft, not canonical, not in effect or adopted according to its header.
- [BPF Reasoning](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/3-Understand-the-Framework/BPF-Reasoning.md), Git blob `10de486866ae8f12a868dda18f082701bcf36afa`. Founding, non-binding text.
- BPF-Foundational-Map.md (existing standalone forward map); BPF-Reverse-Map-Completion.md (remaining 65 numbered rules, incorporated below).
- SCBP-05, the existing anti-evasion map, historical draft and Civilization Stack materials are contextual references from the earlier discussion, not binding substitutes for the pinned text. No independent historical lineage audit, full SCBP-05 reconciliation, or live authority evaluation is performed here.
- **Direct (D):** a principle expressly present in Reasoning. **Derived (R):** implementation or application of a principle. **Additional (A):** a detailed mechanism, safeguard, normative commitment or threshold not explicitly prescribed there. **Tension (T):** possible difference or inconsistency to investigate, not a finding of invalidity. Classifications are preliminary and may be combined. Additional does not mean dispensable.
- Short names for Reasoning sections: First Principles = Definitions and First Principles; Surface Area = Surface Area: Duration, Scope, Reach, Speed, Opacity; Aggregation = Aggregation, Delegation, Automation, Expertise; Stopping Mechanisms; Tolerances = Tolerances and Scarcity; Drift = Drift and Compliance; Authorization = Authorization, Refusal, and Trust; Influence = Influence, Information, and Necessity; Entrenchment = Entrenchment, Continuity, and Soft Power; Stopping Harm Foundations = Foundations: Stopping Harm; Compounding = Compounding, Reversibility, and Locality; Activation = Activation and Independence; Fixing Mistakes Foundations = Foundations: Fixing Mistakes; Detection/Rollback = Detection, Rollback, and Isolation; Identity/Time = Identity, Time, and Distribution; Structural End Condition (with No Further Sections and Terminal Boundary where relevant).
- Each numbered entry maps the **current function**, the related founding section(s), and its relationship; observations and questions remain non-binding. This is a conceptual crosswalk, not a clause-by-clause legal equivalence certificate. The source controls. The separate protection preservation check of 6.6 remains necessary.

## Author clarifications and working decisions

| Topic | Recorded clarification or direction |
|---|---|
| Purpose | Keep power small; prevent, stop and repair harm. The framework is a constraint system, not a new form of government or an entire civilization blueprint. |
| Personal ethical summary | “The only person you have authority over is you. Keep it that way.” “Contribute to the wellbeing of the planet and it's inhabitants.” “Do not cause harm and only take what you need.” The remaining safeguards guard against deliberate abuse and ordinary fallibility. This is the author's motivation, not a new binding text. |
| Complexity | Word count is not the objective. Complexity that is necessary, understandable, navigable and operable can be success. Do not conflate redundancy, length, confusion and necessary functional complexity. |
| Assess before change | Preserve the original reasoning, existing requirements and protective coverage. Establish architecture, traceability and quality evidence before rearranging. The original forward map stays in Reasoning order; the reverse map stays in SCBP-04 order. |
| Planned protective action | The author's clarification of “Power that requires action to remain safe is over-sized” concerns unplanned responses compensating for a deficient founding architecture, NOT planned operation such as firefighting or medical care. A planned backup/interlock/stop is part of the design. This interpretation was discussed, not written into the requirements. |
| Separate views | Explore evaluating the authority for structural constraints and harm severity for protections and repair requirements, while recording powers and the six dimensions. Do not equate small power with low harm, or low harm with minor status. Classification decisions remain open. |
| Public record and workflow | Power Evaluation remains the principal proposed record and Witness Report an important route for public awareness, perceived value, deployment and human evaluator recruitment. The registration form and Power Evaluation were built from SCBP-04, which was built from the founding Reasoning. Avoid creating overlapping manual forms or redesigning the public workflow prematurely. |
| Minor power | Predates low harm and remains unresolved. Procedural relief versus relaxation of substantive constraints must be assessed, not silently normalized. |
| Dependencies | Earlier drafts had more detailed dependency requirements; the author recalls the extensive contractor/subcontractor relationships. This is a historical comparison question, not proven loss in current text. |
| Causation Ladder | Earlier discussion flagged the SCBP-04 text's inclusion of operationalized compulsion limb (a) while its minimum-tier clause expressly names consolidated authority and proxies; SCBP-05 was reported to expressly apply tier 5 to limb (a). Author considered likely inconsistency. Remains unresolved; verify exact versions before change. |
| Anti-evasion | Consider universal constraints and anti-evasion rules only without losing specific coverage, evidentiary safeguards and different consequences. Candidate renaming SCBP-04-Anti-Evasion-Map.md to SCBP-04-Maps.md to hold architectural views together; not approved for execution. |
| Engineering analogies | Electrical protection (independent circuits, circuit breakers, backfeed, interlocks and verified de-energization) and nuclear SCRAM with continuing independent cooling; chemical hazard pathways and barriers, ship subdivision, systems engineering traceability, quality management and human factors are analysis methods, not a prescription to import external rules. |
| Assessment pace | The author asked to proceed incrementally, then approved completing the mapping pass without waiting for individual prompts. Decisions about actual changes remain reserved for discussion. |

## Force and Status

| Current function | Foundational origin | Class |
|---|---|---|
| Binding versus explanatory text; adopted force binds adopting authority through 7.1 | Structural End Condition | R/A |
| Diagnostic force for nonadopters: conforming, not conforming or compliance not demonstrated; no imposed pause/stop/reversal/ending | Structural End Condition; Authorization | R/A |
| Normative claim for all authorities under Floors, Part I and III-C/D; claim, not enforcement power | First Principles; Stopping Harm Foundations; Structural End Condition | R/A |
| Named consequences pause, stop, re-entry, narrowing, ending; default violation/noncompliance pause where no other consequence stated, subject 5.6 | Stopping Mechanisms; Identity/Time | R/A |
| Consequences target implicated powers including evidenced other powers of same authority, not whole institution by default or only a selected agent | First Principles; Compounding; Aggregation | R |

**Observation:** Three forces are not three severity levels. Diagnostic conclusion, required consequence and actual lawful action are distinct. A public evaluation is not itself a power to compel; check whether its use elsewhere makes its outputs authority under the definitions.

**Questions:** Are the force distinctions and default consequence consistently represented in forms, guidance and SCBP-05? Does every consequence specify its target and evidence basis? Does the scope of normative force match each part's specific binding relationships (e.g., 3.A.7)?

## Interpretation

| Current function | Foundational origin | Class |
|---|---|---|
| Binding text/defined terms control; minimize authority, preserve reversibility/stoppability; independent resolution logged; material ambiguity pauses; no sole interpreter | Authorization; Structural End Condition | D/R |
| Unspecified time/window/quantitative limit set in advance on public record by authorizer after hearing affected; independent process sets own-review limits; no self-setting/loosening except specific permissions | Tolerances; Surface Area; Entrenchment | R/A |
| Harm-justified limits; tighten with recorded reason/impact; loosen only re-entry; specific rules prevail, no 5.6 extension | Drift; Tolerances | R |
| Unset required limits prohibit affected operation, 3.C.5 minimum only where necessary; maximum is not delay permission; earlier harm-based action governs | Stopping Mechanisms; Compounding | R |
| Periodic means at least annually and sooner where rule/risk/material change requires; authorizer can shorten | Surface Area; Identity/Time | A |

**Observation:** This is a horizontal rule for setting boundaries. It should be easy to tell which limit is already specified, which is set locally by an independent process, and which applies to checking the checker.

**Questions:** Trace the specific rule hierarchy (3.A.5 tightening, 7.3 interpretation, 5.6 deadlines), no unset limit as permission, and material ambiguity check under 1.5. Can a human discover the applicable limit promptly?

## Definitions

Each row is a reverse mapping of a definition's present meaning, not a rewritten definition. Full source definitions remain binding in the proposed edition. A future forward crosswalk from each defined term to every use in requirements should verify consistency and purpose; it is not completed here.

### Group A — Authority, operationalized compulsion, material cost

| Defined term | Present function and distinction | Origin and class |
|---|---|---|
| **Authority** | Ability to compel, allocate, restrict, bind future action over others and the person/body/system holding or exercising powers. Indirect authority via (a) compulsion operationalization or costly refusal/exit and (b) equivalent directive control at scale. Ordinary disregarded advice outside both tests excluded; producer and decision maker separately in scope when applicable. | First Principles; Influence; Aggregation — D/R |
| **Operationalized into compulsion** | Structured relied-upon determinant of a specific binding decision concerning identifiable person/organization, not merely discretionary/diffuse information. Independently contestable. Public report not inherently compulsion merely because considered. | Influence; Aggregation — R/A |
| **Material cost** | Forgo protected interest, essentials, substantial opportunity or more-than-minimal burden to escape; breadth/durability/reputation alone not proof; independently contestable. | Authorization; Influence — R/A |

**Observation:** Distinguish capacity, holder, use, effects, ordinary influence and evidenced operationalization. **Question:** Can evaluators apply both authority limbs consistently without treating all influence/reporting as power? Examine limb (a) costly-exit wording alongside operationalization definition and ladder.

### Group B — Essential service, person, child

| Defined term | Present function and distinction | Origin and class |
|---|---|---|
| **Essential service** | Cannot reasonably do without in ordinary life; water, energy, food, care, housing, basic bank account, communications, education among examples. | Influence; Compounding — A/R |
| **Person** | Natural human; Floors protect people/living systems; organization may invoke 2.D.5 for own property/legal standing but no other Floor. | Stopping Harm Foundations — A |
| **Child** | Under 18, minimum protection not automatic incapacity; greater protective conditions still applicable. | Compounding; Activation — A |

**Observation:** Protected subject differs from institutional actor. **Question:** Are essential services identified by actual dependence/alternatives rather than labels? Preserve children's own protections and distinguish individual capacity from age cutoff.

### Group C — Power, institution, operation

| Defined term | Present function and distinction | Origin and class |
|---|---|---|
| **Power** | One function/capacity over defined people/things/territory; unit of authorization, limits, renewal, pause/stop/narrow/end; holder recorded and accountable. | First Principles; Surface Area; Stopping Mechanisms — D/R |
| **Institution** | Organization or body holding one or more powers. | First Principles — R |
| **Operation** | Specific activity under a power. | Surface Area; Compounding — R |

**Observation:** Each circuit may be separately isolated without destroying the panel. **Question:** How granular is one function; what is the boundary between operation, individual power and aggregated system? Do not conflate institution-level evaluation with power-level grants.

### Group D — Serious harm, low harm, minor power

| Defined term | Present function and distinction | Origin and class |
|---|---|---|
| **Serious harm** | Foreseeable severe capability in specified assessment/remedy/pathway uses; severity, scale, duration, reversibility, distribution, vulnerability and uncertainty, including exercise, error, misuse, omission, failure, interactions and downstream. Rare but credible severe outcomes count; no actual harm prerequisite. Cannot expand force/confinement grounds or excuse Floors. | Stopping Harm Foundations; Compounding; Activation — R/A |
| **Low harm** | Independently evidenced limited magnitude/reach and prompt ordinary reversibility without material burden/lasting ecological damage; excludes serious capability, Floor breach, material deprivation and accumulating serious harm. Unknown/intermediate/nonserious not automatically low. | Compounding; Influence; Activation — R/A |
| **Minor power** | Meets ALL 3.A.4 conditions including independently low harm; structural and history conditions too; separate 3.A.10 risk finding. | Tolerances; Drift — A/R/T |

**Observation:** Hazard potential, structural size, procedural classification and realized harm are not interchangeable. **Question:** Minor power predates low harm (author clarification); reassess overlapping risk findings and substantive relief with 3.A.4, 3.A.5, 3.A.10, 7.2. Preserve unknown/other assessed classes and no Floor waiver.

### Group E — Authorization, authorizing body, adopting authority, edition

| Defined term | Present function and distinction | Origin and class |
|---|---|---|
| **Authorization** | Affirmative recorded grant of defined power within stated limits and maximum term; nontransferable. | First Principles; Authorization — D/R |
| **Authorizing body** | Actual decision maker for authorization/renewal; BPF sets conditions, not identity (3.A.2–3). | Authorization; Entrenchment — R/A |
| **Adopting authority** | Formally accepts SCBP-04 binding on own conduct; all others non-adopting. | Structural End Condition — A |
| **Edition** | Identified hash/version that has taken effect under 6.6, not any working document. | Structural End Condition — R/A |

**Observation:** Institution, grant, adjudicator and framework edition are distinct objects. **Question:** Can evaluators discover applicable edition and actual authorization without inventing an enforcement actor?

### Group F — Renewal, re-entry, pause, stop, narrowing, ending

| Defined term | Present function and distinction | Origin and class |
|---|---|---|
| **Renewal** | New decision for ending term, current evidence, never automatic/presumed. | First Principles — D |
| **Re-entry** | Full fresh authorization after stop/expiry or loosening limit; stopped power must show cause addressed. | Stopping Mechanisms; Tolerances — D/R |
| **Pause** | Immediate temporary halt of implicated operation/power until named condition resolved. | Stopping Mechanisms; Authorization — R |
| **Stop** | Halt after threshold or confirmed fact; restart only re-entry. | Stopping Mechanisms — D/R |
| **Narrowing** | Reduce scope, duration, reach, speed, intensity, resources, opacity, dependency, downstream impact by authority of rule/authorizer. | Stopping Mechanisms; Drift — D/R |
| **Ending** | Permanent termination including downstream removal/invalidation/reversal, subject 2.D.14, 3.E.6. | Entrenchment; Detection/Rollback — D/R |

**Observation:** Distinct states, not synonyms. A stop command and verified cessation are different. **Question:** Can every transition be traced to trigger, body, time, actual effect, protective minimum and permitted restoration?

### Group G — Independent, independent judicial officer, external validation

| Defined term | Present function and distinction | Origin and class |
|---|---|---|
| **Independent** | No authority/beneficiary funding, appointment, removal, staffing, control, data/operations dependence or reciprocal arrangement; common independently set cooling-off floor, longer where conflict persists, time alone never proof. | Entrenchment; Activation; Influence — R/A |
| **Independent judicial officer** | Independent decision by published law after hearing or promptly afterward where notice defeats purpose; office terms cannot be changed by authority concerned. | Authorization; Surface Area — A/R |
| **External validation** | Independent verifying entity; correlated, dependent or operationally aligned bodies do not qualify. | Activation; Entrenchment — D/R |

**Observation:** Independence is a relationship and demonstrated conditions, not a label. **Question:** Shared dependencies and correlated validation may be difficult to evaluate; trace actual funding, control, data access, appointment and reciprocal arrangements; clarify 3.A.3 public funding exception.

### Group H — Harm, confinement, individualized cause, licensed activity

| Defined term | Present function and distinction | Origin and class |
|---|---|---|
| **Harm** | Reduced future choice, health, safety, stability or recoverability of person/living system; erosion/sudden damage; independent of malice/visibility/consensus. Only bodily harms named in specific rule can justify force/confinement. | Stopping Harm Foundations; Activation — D/R |
| **Confinement** | Any detention/custody/isolation/hold preventing departure, however brief; includes specific brief stop/health hold. | Influence; Surface Area — R/A |
| **Individualized cause** | Specific person facts meeting prepublished standard. | Authorization; Tolerances — R/A |
| **Licensed activity** | Voluntary activity subject to published license/registration/permit rule, except 2.D.11 exclusions. | Authorization; Surface Area — R/A |

**Observation:** Distinguish a recognized harm category from authorization to intervene; not all harm permits coercion. **Question:** Is force-confinement eligibility consistently limited? The term licensed activity cannot be used to relabel ordinary public life.

### Group I — Collect, personal information, accountability record

| Defined term | Present function and distinction | Origin and class |
|---|---|---|
| **Collect** | Information obtained by any means, including purchased, received, inferred, derived and generated. | Influence; Aggregation — R |
| **Personal information** | Reasonably linkable to person; hashed, pseudonymous, device, household, cohort and inferred forms. | Influence; Drift — R/A |
| **Accountability record** | Records authority conduct (force/confinement/sanction, complaints/signals/reports, agent discipline and review outcomes), not operative sanction listing. | Detection/Rollback; Influence — R/A |

**Observation:** Records may hold latent capability; preserve accountability not control. **Question:** Does linkage across datasets create personal information or new power? Crosswalk retention, evidence holds and propagation/deletion duties.

### Group J — Economic extraction, materially influence, derived output, functional continuity, dependency, downstream effect

| Defined term | Present function and distinction | Origin and class |
|---|---|---|
| **Economic extraction** | Charges to subjected persons/families above documented marginal cost; vendor commission/revenue share/payments to authority included. | Influence; Entrenchment — R/A |
| **Materially influence** | Nontrivial changed outcomes/decision probability etc.; removal changes outcome; disclosure and scope relevance, not automatically authority absent authority test. | Influence — D/R |
| **Derived output** | Artifact including model weight/score/representation retaining functional influence from source authority. | Aggregation; Influence — R |
| **Functional continuity** | Substantially same authority function across holders/time/form, retained effect when one replaced. | Entrenchment — D/R |
| **Dependency** | Removal disrupts beyond original scope, strongly incentivizes preservation or replacement impractical in timelines. | Entrenchment; Tolerances — D/R |
| **Downstream effect** | Propagated decision, restriction, allocation, record/output etc. across boundaries. | Aggregation; Detection/Rollback — R |

**Observation:** These are different relationship types, not interchangeable labels. A historical concern is earlier contractor/subcontractor handling; compare editions before saying specific protections were lost. **Questions:** Can marginal cost and functional effect be independently evidenced? Does removal test distinguish material influence from ordinary advice? How do multiple source authorities' inherited limits reconcile?

### Group K — Irreversible ecological threshold, human planning horizon, Floor condition, protective designation

| Defined term | Present function and distinction | Origin and class |
|---|---|---|
| **Irreversible ecological threshold** | Loss not repairable in relevant operational/generational timelines; examples ecosystems/species/soil/aquifer/toxins; local population and invasive species if unrecoverable; reproducible same-term evidence, reversible subthreshold costs distinct; net depletion of nonrenewing resource accumulation; drinking-water exception 2.A.1 only. | Compounding; Detection/Rollback — R/A |
| **Human planning horizon** | At most 25 years, outer boundary not duration permission or extension; longer end credible recovery range governs uncertainty. | Compounding; Influence — R/A |
| **Floor condition** | What Part II protects, distinct from enforcing authority. | Stopping Harm Foundations — A/R |
| **Protective designation** | Independently evidenced specific Floor condition needing protection; no personal restriction itself; enforcement belongs to bounded power. | Compounding; Entrenchment — A/R |

**Observation:** A protected ecosystem/entitlement may persist while its enforcing power expires. **Question:** Verify distinction between designation-making power, condition, restriction, and enforcement; trace to 2.A.1, 2.D.7, 3.E.7.

### Causation Ladder

| Current evidentiary function | Foundational origin | Class |
|---|---|---|
| Graduated structural evidence: tiers 1 formal control; 2 contractual dependency; 3 data dependency; 4 operational reliance; 5 shared decision criteria; 6 reproducible statistical proxy effect; 7 residual correlation. State tier; claim no stronger than tier. | Aggregation; Influence; Entrenchment | R/A |
| Findings of consolidated authority/prohibited proxy require at least tier 5; tiers 6–7 alone concern/request evidence; similar outcomes not proof across different causes; burden of rebuttal after sufficient tier, not proof-of-tier substitution. | Aggregation; Authorization; Surface Area | R/A |
| Own output effects equivalent to directive control (limb b) by direct practical effect without ladder; disparity review not proxy finding; ladder never governs stopping. | Influence; Stopping Harm Foundations; Activation | R/A |
| Definition names 4.3(a) operationalization among ladder applications, but minimum-tier sentence expressly names consolidation and proxy. | Influence; Aggregation | T |

**Observation:** Detection and interruption are not subject to the same evidentiary burden as finding shared authority or proxy equivalence. Do not use correlation as attribution or require proof of consolidated authority before stopping a verified trigger.

**Outstanding:** Earlier SCBP-05 comparison suggested the missing explicit limb-(a) minimum-tier rule is likely inconsistency; author agreed it is likely an inconsistency. Reconcile exact versioned language later. Also build definition-to-requirement reverse use crosswalk, including cross-jurisdiction effects and nonadopter evidence status. Not corrected here.

## Part I — Foundations

### 1.1 — The Three Conditions
| Current function | Foundational origin | Class |
|---|---|---|
| Power small enough to stop, harm interruptible before permanence, mistakes correctable before irreversibility; no exceptions and all rules serve them | First Principles; Stopping Harm Foundations; Fixing Mistakes Foundations | D |

**Observation:** Three load-bearing objectives, not three alternative choices. **Question:** Can each rule's protective purpose be traced to one or more without treating absence of a literal founding sentence as defect?

### 1.2 — Humility and Structure
| Current function | Foundational origin | Class |
|---|---|---|
| Fallibility assumed; no permanent correctness; structural rather than vigilance/virtue/skill/effort safety; safe with ordinary fatigued/inattentive operators | First Principles; Authorization; Fixing Mistakes Foundations | D |
| No restraint depending on character; exceptional continuous effort indicates defective power/institution -> redesign/narrow/dismantle | Authorization; Drift; Detection/Rollback | D/R |

**Observation:** Human factors design, not criticism of people. Author's planned-action clarification applies. **Question:** What evidence demonstrates ordinary-operation safety and distinguishes designed protective action from compensating heroics?

### 1.3 — Function Over Form
| Current function | Foundational origin | Class |
|---|---|---|
| Practical effect defines authority, including indirect; automated same as human-operated; no relabel/outsourcing/structure/interpretation drift | Influence; Aggregation; Drift | D |

**Observation:** Horizontal anti-evasion anchor, independent from later named pathways. **Question:** Verify consistent scope/causation and burden of proof in all rules, not blanket assumptions about shared effects.

### 1.4 — Nothing Enlarges the Limits
| Current function | Foundational origin | Class |
|---|---|---|
| Good intentions, expertise, trust/reputation, consensus/popularity/goals, guardianship, metrics, precedent, survival, records, sunk costs, familiarity and comparison do not enlarge any dimension/resources or relax duties | Aggregation; Drift; Authorization; Influence; Entrenchment; Identity/Time | D |

**Observation:** A general exclusion of unsafe justificatory inputs, not a prohibition on evidence informing actions within limits. **Question:** Are specific future conditional relief provisions coherent with this universal constraint?

### 1.5 — Uncertainty Contracts Power
| Current function | Foundational origin | Class |
|---|---|---|
| Scope ambiguity narrows; anyone raises; material independent finding or missed predefined deadline pauses until resolved | Authorization; Surface Area | D/R |
| Increased uncertainty about harm/conditions/effects reduces scope and duration, not consolidation | Influence; Activation | D |

**Observation:** Ambiguity check, uncertainty classification and stop signal should not be conflated. **Question:** Are evidence and timing for independent materiality decisions and reduction clear under Interpretation and 3.A.3?

### 1.6 — Emergencies Do Not Enlarge Power
| Current function | Foundational origin | Class |
|---|---|---|
| No urgency widening or displacing stops/audit/Floors; time may shorten within limits; unsuitable structure not grounds for waiver | Aggregation; Compounding | D |
| Emergency-created/activated power expires ≤90 days; at most two shorter re-entries then ordinary authorization; standing powers ordinary if activatable without emergency declaration | First Principles; Surface Area | R/A |

**Observation:** Ordinary planned emergency-service action is not automatic enlargement. **Question:** Trace 3.C.5 incident response and 3.A.12 scarcity boundary versus no exception, classify actual emergency power separately from standing response powers.

### 1.7 — Simplicity Is a Limit
| Current function | Foundational origin | Class |
|---|---|---|
| Complexity in rules, records, procedures is growth; no specialist-class dependence for understanding scope or using protection; simplest mechanisms consistent with purpose | Drift; Authorization; Detection/Rollback | D/R |

**Observation:** The target is comprehension, navigation, operation and verification—not indiscriminate word-count reduction. Complexity necessary for coverage can be organized; complexity that blocks protection is consequential. **Question:** Can ordinary users perform defined tasks without specialist dependence, and are repeated mechanisms genuinely duplicated or different protective functions?

## Part II — The Four Floors

### 2.1 — Floor Precedence
| Current function | Foundational origin | Class |
|---|---|---|
| Prior independent protections for every affected person/living system, no suspension, reinterpretation, narrowing, subordination or forfeiture for status/emergency/necessity/benefit; no right to violate others; no power granted | Compounding; Activation; Structural End Condition | R/A |
| Floors minimum; stronger protections remain, not authority to breach another Floor or requirement | Compounding; Authorization | A |
| Children hold Floors themselves, no waiver by caregiver; individualized best interests incl views, preserve safe care; no new family regulatory/separation power | Activation; Structural End Condition | A/R |

**Observation:** Floors are protected conditions, not a tradeable risk score or authorization. **Question:** Map interactions without permitting one floor violation to pay for another; distinguish normative force across all authorities and adopted procedures.

### 2.A.1 — Ecological Floor

#### A — Boundaries, thresholds and reversible costs

| Current function | Foundational origin | Class |
|---|---|---|
| Same irreversible ecological boundary for all authorities; no authorize/cause/accumulate toward crossing | Compounding | D/R |
| Reversible subthreshold costs measured and borne by creating activity, never offset/price permission to cross; delayed cumulative effects not discounted, prevention where recovery exceeds horizon | Compounding | D/R |
| Threshold independent of every constrained authority, reproducible and published; operational threshold may tighten not weaken; no self-setting/refusal to set | Tolerances; Entrenchment; Activation | R |
| Missing threshold gives no permission; foreseeable irreversible contribution requires independently defined threshold and demonstration before authorization; anyone may request definition; uncertain range cautious end | Influence; Stopping Harm Foundations; Compounding | R |

**Observation:** The protected boundary and each power's operational threshold are distinct. **Question:** What observations, times and cross-authority evidence show reversible costs remain below limits without normalizing accumulation? Where many authorities share one watershed, no single operator defines the common high-water mark.

#### B — Animal testing and individual animal welfare

| Current function | Foundational origin | Class |
|---|---|---|
| No new animal testing by conducting, commissioning, procurement, funding, requirement or separate entity/jurisdiction; no benefit/alternative/cost waiver; no authorization/renewal and independent confirmed testing stops | Compounding; Aggregation; Structural End Condition | A normative protection; R anti-evasion |
| Veterinary care solely for animal's benefit and noninterventional observation without testing not testing; no disguise; historic evidence not permission to repeat; lawful safe care after stop | Compounding; Influence; Activation | A/R |
| Individual welfare beyond ecosystem/species threshold: no cruelty or avoidable suffering; independently justified lawful necessary purpose, numbers/severity/duration, alternatives and least harmful effective means; non-animal/nonharmful alternative where capable; pest prevention before harm | Compounding; First Principles | A/R |
| Limits/monitoring/correction/stops before authorization; narrow or stop when unmet; no testing balancing, new power, use-of-force/confinement grounds or weaker ecological boundary | Stopping Mechanisms; Structural End Condition | R/A |

**Observation:** Species/ecosystem protection and individual welfare are distinct protective functions. Animal testing is an explicit prohibition, unlike conditional welfare assessment of necessary activities. **Question:** Can boundary cases between care, observation and testing be independently determined without disguising a test? Trace individual welfare to 2.D.3 cruelty-specific grounds; the welfare rule creates no confinement power.

#### C — Assessment and combined contributions

| Current function | Foundational origin | Class |
|---|---|---|
| Prior public independently evidenced affected living systems including finance/procurement and downstream/cross-border; subthreshold measurement/cost, risk threshold, defining body and tested stop/reversibility before execution; absent showing no authorization | Compounding; Aggregation; Stopping Mechanisms | R |
| Count all contributions, common method published by shared threshold body, each authorizer demonstrates own operating limits with existing/foreseeable contributions stay within and do not accumulate toward crossing; missing evidence not capacity | Compounding; Influence | R |
| Changed cumulative conditions reassess; failure to show compliance pauses; crossing stops | Drift; Stopping Mechanisms | R |

**Observation:** A shared ecosystem requires aggregate harm assessment without creating shared permission or new jurisdiction. **Question:** Can heterogeneous effects be combined with a justified measure and contribution evidence? How are uncertainty and shared limits demonstrated by multiple authorities with incomplete data?

#### D — Repair, safe handling and disposal

| Current function | Foundational origin | Class |
|---|---|---|
| Measure and repair reversible damage at creating activity's cost within justified timeline, no cumulative irreversible harm, payment not substitute; observable repair outcomes/deadlines, warning and damage limits feasibility prior to operation | Fixing Mistakes Foundations; Compounding; Activation | R |
| Persistent/recurrent/growing damage lacking timely effective repair: verified reduction; pause before limits, stop crossing, end missed correction window (5.6); existing degradation/discharge/payment elsewhere no waiver; 3.C.5 minimum remains within hard boundary | Detection/Rollback; Compounding | R |
| Foreseeable serious ecological disposal risk: safe collection/return, transfer, treatment, final recovery/disposal and financing established and independently assessed before authorization, risk of nonuse assessed; funds secured by supply/risk creation, not dependent solely on final holder; existing stock safe route, no new retrospective charge/compulsion | Compounding; Influence; Fixing Mistakes Foundations | R/A |
| Route and assurance remain through risk duration including insolvency/replacement/ending; reserve transferable, independently accessible and purpose-limited; each administering power separately bounded; independently demonstrate actual disposal, periodic/material reassessment; pause if evidence inadequate, stop on trigger, separately lawful hazard containment unaffected | Entrenchment; Detection/Rollback; Activation | R/A |
| No power over another authority/jurisdiction | Structural End Condition | R |

**Observation:** Prevention (safe route), funded readiness, actual repair/disposal and post-end responsibility are different functions. **Question:** Can safe disposition and repair be evidenced rather than relying on payment or contractor promises? What continuing obligations remain without continuing authority?

#### E — Drinking-water transition and survival supply

| Current function | Foundational origin | Class |
|---|---|---|
| Last-resort depletion transition toward recharge balance only when established dependent people would otherwise violate Economic Floor, no safe timely alternative (cost alone not enough); existing dependents/children later born, not new development/connections | Compounding; Influence | A/T explicit boundary to accumulation prohibition |
| Minimum drinking/cooking/hygiene on fixed falling annual schedule, fixed end and annual/total limits including survival reserve; total with others never crosses threshold; second independent confirmation before start | Surface Area; Activation; Compounding | R/A |
| One transition, no extension/renewal/restart/name change; re-entry after stop only original remainder/time; exceeding limit/failed condition/date stop | Entrenchment; Stopping Mechanisms | R/A |
| Survival supply under 3.C.5 minimum while no other safe source, within reserve if set; not transition restart; no crossing threshold, no term extension, no new power or waiver of other rule; qualifying depletion is not accumulation toward threshold or by itself barred by 2.D.7/3.D.1/2 | Compounding; Structural End Condition | A/T |

**Observation:** Deliberate narrow treatment of competing Floor risks, not authority to preserve harmful provider. A failed water provider is not the water need itself. **Question:** Are assumptions, reserve depletion, replacement and irreversibility limits coherent under uncertainty? Verify 2.1 absolute boundary and 3.C.5 readiness, preserve the explicit exception's exact scope. No conclusion about real-world hydrology from this map.

### 2.B.1 — Material Agency
| Current function | Foundational origin | Class |
|---|---|---|
| Retain basic functioning material access; no deprivation/conditionality that compels compliance, secures consent, deters challenge/exit | Authorization; Influence | D/R |

**Observation:** Practical refusal requires material capacity, not just formal freedom. **Question:** When is an authority exercising control over essential conditions directly or through dependence? No new distribution system prescribed.

### 2.B.2 — No Escalating Obligations
| Current function | Foundational origin | Class |
|---|---|---|
| Inability to satisfy imposed/enforced obligation cannot itself grow penalties/fees/interest/burdens; defined attainable discharge path and simple way to demonstrate inability | Authorization; Influence; Entrenchment | R/A |
| Amounts newly due to others on ordinary schedule not inability-driven escalation | Influence; Compounding | A |

**Observation:** Distinguish obligation itself from compounding burden that prevents exit or discharge. **Question:** Can an ordinary person establish inability without procedural entrapment? Preserve obligations to others and actual repair.

### 2.B.3 — No Leverage Over Essentials
| Current function | Foundational origin | Class |
|---|---|---|
| No control of indispensable goods/services/resources/subsistence income used to obtain unrelated authority, consent, waiver or surrender | Influence; Authorization | D/R |

**Observation:** Control of an essential input can function as control over unrelated decisions. **Question:** Are indirect intermediaries, tied conditions and material cost evaluated, including exit?

### 2.B.4 — Economic Reversibility
| Current function | Foundational origin | Class |
|---|---|---|
| Least binding effective economic burden; review, correction, discharge or meaningful exit; no practically irreversible dependency/deprivation/obligation; future burdens 2.D.7 | Compounding; Entrenchment; Detection/Rollback | D/R |

**Observation:** Reversal/exit is practical, not nominal legal opportunity. **Question:** Compare 3.A.8 obligations outlasting terms; who demonstrates alternatives and reversibility?

### 2.C.1 — Comprehensible Explanation
| Current function | Foundational origin | Class |
|---|---|---|
| Proactive plain explanation of action, basis, how to question/challenge/stop; formal notice inadequate if not understandable | Surface Area; Authorization; Drift | R |
| Child explanation suited to age/maturity/communication/circumstances, independent safe help | Activation | A/R |

**Observation:** User interface requirement at point of effect. **Question:** How can ordinary people find/use the explanation without specialist knowledge, and can comprehension be demonstrated rather than asserted?

### 2.C.2 — Usable Protections
| Current function | Foundational origin | Class |
|---|---|---|
| Reasonably usable without extraordinary expertise/resources/stamina/vigilance; no impairment of participation | Drift; Authorization | D/R |
| No self-advocacy, prescribed harm terms or repeated demands prerequisite; silence/incapacity/fear/fatigue no waiver | Activation | D |
| Reporting frictionless, no proof/fee/prior approval; repeated reports not noise but checked unfounded repetition recorded/reviewed not automatically paused again | Identity/Time; Activation | D/R/A |
| Accessible refusal/challenge/stop/exit; no practical defeating delay/cost/complexity/retaliation | Authorization | D/R |
| Child safe age/capacity reporting and views, private independent help, support/representation no cost, no forced complaint/confrontation/exit from safe care; protected confidentiality not blocking review | Activation; Influence | A/R |

**Observation:** A protection unavailable in practice is not a functioning protection; witness reports do not require proof. **Question:** Test tasks with representative users; distinguish recurrence evidence from repeated unsupported claims under 3.C.3/3.E.5; check independent access for children and unable-to-advocate users.

### 2.C.3 — Right of Exit
| Current function | Foundational origin | Class |
|---|---|---|
| End participation/subjection without penalty; residual constraint only minimum needed to prevent harm to others' rights/Floors, authority burden; no power over others | Authorization; Compounding | D/R |
| Essentials never withheld/conditioned as exit punishment; ending service not penalty only when chosen to stop receiving service | Influence; Authorization | R/A |
| Existing due-process sanction, owed obligations or independent tribunal restraint protecting identified people survive, latter reviewed under 2.D.6 | Authorization; Compounding | A |
| Nonjoin/withdrawal no loss of personhood, Floors, essentials, challenge or return on equal lawful terms; no civil death; no child abandonment/unsafe transfer/forced removal | Influence; Entrenchment; Activation | R/A |

**Observation:** Exit from authority is not exit from all obligations or protection, and cannot confer authority over others. **Question:** Is a practical alternative available to obtain essentials? Are residual restraint and return conditions bounded and reviewable without covert penalty?

### 2.D.1 — Bodily Integrity
| Current function | Foundational origin | Class |
|---|---|---|
| No torture, cruel/degrading treatment, penal execution, punitive/coercive injury/pain/medical procedures; irreversible bodily harm only unavoidable least harmful means stopping imminent death/serious bodily harm to others | Compounding; Stopping Harm Foundations | A explicit rights protections |
| Force otherwise lawful separately authorized, minimal, purpose not injury/pain, cease at purpose/threat end, externally stoppable during use, documented/independently reviewed; no emergency enlargement | Surface Area; Stopping Mechanisms; Authorization | R |

**Observation:** Force is a separate power, not an implied part of protective purpose. **Question:** Are actionable independent stops and evidence of minimum force feasible while force is exercised? Compare 1.6, 2.D.3 and 3.A.7.

### 2.D.2 — Emergency Medical Care Without Consent
| Current function | Foundational origin | Class |
|---|---|---|
| No express consent only lack capacity, imminent serious harm from delay, necessary proportionate emergency-confined treatment; independent clinician | Authorization; Compounding | A/R |
| Reasonable urgency-compatible efforts to honor refusals/directives/surrogate decisions; capable informed current refusal protected; record reason, seek further consent ASAP, independent review, no new power | Authorization; Surface Area; Structural End Condition | R/A |

**Observation:** Emergency medical exception is bounded by patient conditions and independent assessment, not general permission through urgency. **Question:** Can capacity, refusal and urgent timing be independently evidenced without delay causing harm? This is BPF text analysis, not medical advice.

### 2.D.3 — Limits on Confinement

#### A — Grounds and exclusions
| Current function | Foundational origin | Class |
|---|---|---|
| Grounds separate, cannot swap: (a) specific observed imminent bodily threat to identifiable people while lasts; (b) bring on predefined specific offense before independent officer ≤48 hours; (c) due-process finding of qualifying harm/risk; (d) limited individualized brief stop | Authorization; Surface Area; Compounding | A/R |
| (c) listed harmed interests: persons/rights, property/funds, justice in proceeding, Floor condition, animal cruelty; substantial step for attempt/conspiracy; fixed proportional maximum not minimum; least restrictive and individualized continued necessity, review at least 30 days/new evidence, release/narrow if not shown; no score, prediction, relabel or nonpayment route | Compounding; Entrenchment; Authorization | A/R |
| No speech/belief/association, psychological/informational harm alone, prediction/risk score, danger to self except health hold, inability/failure to pay or sanction for nonconfinable conduct grounds | Influence; Authorization | A |

**Observation:** Confinement is a family of tightly separated permissions, not one blanket power. **Question:** Compare actual effects with definition and grounds; repeated relabeling cannot continue control. Severity alone does not confer authority.

#### B — Conditions and prohibition of punishment
| Current function | Foundational origin | Class |
|---|---|---|
| No punitive/retributive/right-surrender confinement; liberty only deprivation, no added pain/humiliation/isolation/loss of contact beyond required; no economic extraction/coercive labor/permanent degradation | Compounding; Influence; Authorization | A/R |

**Observation:** A lawful restraint does not authorize additional harmful powers. **Question:** Are operation conditions independently reviewable; how distinguish necessary health isolation from punishment?

#### C — Health holds
| Current function | Foundational origin | Class |
|---|---|---|
| Infection individualized independent clinician confirmed infectious serious disease/otherwise exposes others; least restrictive effective measure, care setting, duration ≤ infectious period, prompt/30-day review | Compounding; Authorization | A/R |
| Imminent death/serious bodily harm to self independent clinician confirmed; interim only evident immediate observed facts, clinician called at once, few-hours predefined limit, no repeat same facts without confirmation; care not punishment, shortest necessity, prompt review | Compounding; Activation | A/R |

**Observation:** Different activation and verification conditions for infection/threat to self; neither substitutes for punishment. **Question:** Are timing and competent independent review feasible without relying on indefinite interim response?

#### D — Custody pending trial; property, funds and proceedings
| Current function | Foundational origin | Class |
|---|---|---|
| Pending trial individualized concrete flight risk or imminent bodily harm, least restrictive, predefined maximum and 30-day review; nonconfinable offense only until initial officer appearance | Surface Area; Authorization | A/R |
| Property/funds/justice-only harm restitution, supervision and removal of implicated access; home confinement with monitoring unless independent specific showing lesser cannot stop continuing harm | Compounding; Detection/Rollback | A/R |
| Restitution repair, not inability punishment; no compelled victim reconciliation or confinement for refusal of restorative process; other limits apply | Fixing Mistakes Foundations; Authorization | R/A |

**Observation:** Removal of the harmful capability before escalation of physical restriction. **Question:** Does supervision/access removal remain least restrictive and separately authorized, and does restorative repair avoid coercion of either party?

#### E — Children and brief stops
| Current function | Foundational origin | Class |
|---|---|---|
| Child only applicable ground, last resort shortest necessity, prompt/earlier review; safe care, education, contact and confidential help; separate adults except independently established safe best interests; care/supervision label not escape | Activation; Compounding; Drift | A/R |
| Brief stop individualized articulable observed suspicion of predefined offense, no risk profile/score, end at confirm/dispel or preset maximum unless arrest (b); record/give reason, no repeat same suspicion absent new facts | Authorization; Stopping Mechanisms | A/R |

**Observation:** Temporary restraint still power; timing, scope and cause must follow it. **Question:** Can child access protections independent of caregiver and actor; distinguish ordinary supervision from coercive confinement? Does repeated brief-stop pattern remain visible in records?

### 2.D.4 — Agency and Cognitive Integrity
| Current function | Foundational origin | Class |
|---|---|---|
| No intentional destruction/permanent impairment of thought, communication or decision capacity; psychological coercion/manipulation/forced alteration beyond recoverability prohibited | Stopping Harm Foundations; Compounding; Influence | A/R |

**Observation:** Agency itself is a protected condition, not only physical safety. **Question:** How distinguish irreversible harm, recoverable harm still subject to other rules, and ordinary noncoercive persuasion; avoid implied permission from an unnamed category?

### 2.D.5 — Due Process and Justification
| Current function | Foundational origin | Class |
|---|---|---|
| Justification, review and independent challenge for liberty/property/legal standing; no secret law/criteria; counsel no cost if unable, no compelled self-witness or adverse inference from silence, timely public hearing; no retroactivity/increased retrospective penalty or repeat final adjudication | Authorization; Surface Area; Entrenchment | A/R |
| No increasing/threatening/offering reduction/varying charge or penalty for exercise, refusal to waive or relinquishment of procedural rights; voluntary informed agreement with counsel; waiver/refusal not evidence; different result independently justified relevant lawful facts, authority burden, no cost/convenience/hearing demand rationale, no prohibited agreement; privacy-protected reasons public | Authorization; Influence; Drift | R/A |
| Children heard age/capacity suited, independent representation if need/conflict, caregiver no waiver; protect identity/confidentiality without concealing review/reasons; no compelled self-testimony | Activation; Influence | A/R |

**Observation:** The author offered the example of a six-month confinement plea offer versus five years after trial; it illustrates possible leverage against exercising a right. Under this draft a difference requires independent justification within the same limits. Difference alone is not proof of a violation or a finding about the real case. **Question:** How is the baseline and reason for varying outcomes demonstrated and challenge made practically accessible?

### 2.D.6 — Freedom from Structural Entrapment
| Current function | Foundational origin | Class |
|---|---|---|
| No indefinite institutional obligation, surveillance or classification without periodic justification and real ability to challenge/exit | Entrenchment; Authorization | D/R |

**Observation:** Operational restriction differs from historical record. **Question:** Is periodic review practical rather than ceremonial, and is there a valid termination path for derived restrictions?

### 2.D.7 — Protection of Future Generations
| Current function | Foundational origin | Class |
|---|---|---|
| No irreversible environmental/economic/social burden permanently binding future generations without renewal opportunities; long commitments short revisable segments; irreversible ecology 2.A.1 | Entrenchment; Compounding | D/R/T wording |

**Observation:** The phrasing about renewal opportunities could be read differently from the stronger preemption of irreversible effects in 3.D.2. **Question:** Can a truly irreversible burden have meaningful renewal opportunities? Crosswalk 2.A.1, 3.A.8, 3.D.1–2 and 3.E.7; record tension, no wording change.

### 2.D.8 — Communicative Integrity
| Current function | Foundational origin | Class |
|---|---|---|
| No suppression, distortion or monopoly of harm-detection/reporting/correction info, intimidation, record/metric manipulation or obstruction; accessible protected channels outside performance/leadership/reputation filter; suppression itself harm | Activation; Compounding; Influence | D/R |
| No blocking communications for expression/assembly/news/harm reporting; no tracking/identifying lawful expression/association/assembly or lists of critics/journalists/reporters | Influence; Drift | A/R |

**Observation:** Harm-report communication is part of the sensor system. **Question:** Can direct and outsourced suppression be detected without treating all content moderation as prohibited? Trace 2.D.9, 4.3 and 7.5.

### 2.D.9 — Expression, Conscience, and Assembly
| Current function | Foundational origin | Class |
|---|---|---|
| No punishing/restricting/conditioning benefits on lawful expression, belief, conscience, association, peaceful assembly or criticism; news/petition, no prior publication permission; no compelled belief including children, noncoercive teaching allowed, no family policing power | Drift; Influence; Authorization | A/R |
| Assembly limits narrow content-neutral not defeat purpose; purpose-linked published space/service rules viewpoint-neutral, expression elsewhere, independent challenge; not home/public space/transit; principal reach service also content-neutral except unlawful | Surface Area; Influence | A/R |
| Voluntary community shared belief membership only genuinely free join/leave, no nonmember power, not gate to essentials/housing/employment/livelihood/principal reach (specified belief role excepted); no exit/removal penalty or beyond own spaces/membership effects; 2.D.10 exception | Authorization; Influence; Entrenchment | A/R |
| Lawful expression definition: compliant predefined narrow restriction only imminent bodily harm intended/likely, true threat, fraud, Floor-forbidden disclosure; true criticism/reporting never unlawful; knowingly false harmful fact ordinary civil law only, no confinement/prior approval | Authorization; Compounding; Drift | A/R |
| Principal means practical alternative of comparable reach for audience, uncertainty treated as qualifying; requests/pressure/reward through others same restriction, public record | Influence; Aggregation | R/A |

**Observation:** Formal private ownership, speech label or voluntary membership does not alone determine practical power. **Question:** How is principal reach and genuine exit evidenced consistently, especially at scale; how does indirect pressure relate to ladder/declared-input rules? No actual legal conclusions.

### 2.D.10 — Equal Treatment
| Current function | Foundational origin | Class |
|---|---|---|
| No burden/restriction/benefit denial because of race, ethnicity, color, national/social origin, sex, sexual orientation, gender identity, religion/belief, disability, language or proxy | Influence; Compounding; Drift | A normative protection; R anti-evasion |
| Accommodations, language access, documented disadvantage support, privacy/safety separation without greater group burden not barred; material disparity prompts independent review ≤90 days, unexplained by independent factors corrected within window or operation pauses | Activation; Detection/Rollback | A/R |

**Observation:** Disparity detection, causal finding and prohibited proxy are separate. **Question:** What independent evidence identifies material disparity and legitimate factors; do not require ladder for disparity review or declare proxy from disparity alone.

### 2.D.11 — No Compelled Identification Without Cause
| Current function | Foundational origin | Class |
|---|---|---|
| No compelled identity including surveillance/matching/tracking without predefined individualized cause; no suspicionless mass ID | Influence; Surface Area | R/A |
| Voluntary licensed activity: published purpose at point of activity, check own license/status only while engaged, automated pass keeps nothing; no live tracking/other list absent cause, keeping/searching/combining movement history requires cause; public space/transit/assembly/expression/essentials/exit/own-country return never licensed | Authorization; Influence | A/R |
| Claimed individual entitlement where wrong recipient harms rights: least intrusive, nonbiometric option; keep only fact/date verification no other use; necessary public-life accounts and essential service not entitlement except specific release/payment owed | Influence; Compounding | A/R |

**Observation:** Identification capability is power; verification purpose not permission to build a surveillance profile. **Question:** Can licensing/entitlement definitions be applied without making essential/public participation conditional on identity beyond rule? Crosswalk 2.D.12–13, 2.D.15–16.

### 2.D.12 — Informational Sovereignty
#### A — Collection, purpose, retention
| Current function | Foundational origin | Class |
|---|---|---|
| Purpose-defined collection, deletion when purpose ends, protected from unauthorized exposure | Influence; Surface Area | R |
| No permanent profiles/indefinite individual indexing preventing moving beyond past | Entrenchment; Influence | R |
| Stated justified retention at collection independently reviewable, ≤ source power term unless rejustified renewal, speculative need no basis, ceiling 20 years from first collection, no clock reset or consent extension | Surface Area; Entrenchment; Influence | R/A |

**Observation:** A retention clock follows information, not renewal or reclassification. **Question:** Verify copies/derived effects, receipt of externally sourced data and purpose endings without relying on operator assertion.

#### B — Status registers, adverse findings and exceptions
| Current function | Foundational origin | Class |
|---|---|---|
| Record solely establishing own beneficial status/title/entitlement may persist while status lasts | Influence; Entrenchment | A |
| Adverse finding never status register; 2.D.12, 2.D.6, 2.D.14 govern | Entrenchment | R |
| Consult only to confirm person-presented status or authorized representative/entitlement decider; no list/locate/profile/identify or other purpose; indexing exclusion only while bounded; biometric/genetic limit; other exceptions 2.D.14 only and purpose-limited | Authorization; Influence; Surface Area | R/A |

**Observation:** Beneficial status record versus adverse operative record versus accountability evidence. Duration of entitlement must not determine duration of power over holder; title continuity does not permit searchable population profiling. **Question:** Are these categories consistently distinguished, purpose-limited lookups verifiable, and recategorization blocked? Candidate information lifecycle map.

### 2.D.13 — Biometric and Genetic Data
| Current function | Foundational origin | Class |
|---|---|---|
| Specific bounded documented purpose cannot otherwise be met; destroy on fulfilment/expiry, max ten years except specific pending court sample per 2.D.14 | Surface Area; Influence | R/A |
| No future investigation (even severe harm) justifies extension, secondary use, automatic renewal or permanent archive; new investigation needs separately lawful, bounded collection, not reuse after purpose ends | Entrenchment; Aggregation | R |
| All copies, backups, contractor records covered | Aggregation | R |

**Observation:** Retained capability can exert power even when not active; such personal characteristics are not readily replaceable like a password. **Questions:** Derived information coverage and verified destruction across dependencies; rationale for ten-year ceiling; consistent distinction from other personal information.

### 2.D.14 — Accountability Records and Evidence Holds
#### A — Accountability records
| Current function | Foundational origin | Class |
|---|---|---|
| Deletion does not destroy accountability/held records; authority actions recorded, not erased as agent personal data; ten-year independent custody, affected person/oversight/court access | Influence; Detection/Rollback; Entrenchment | R/A |
| After ten years remove non-agent personal info unless hold; sanction history (who/when/basis/review) distinct from operative listing, follows 2.D.12/6 also earlier deletion request unless hold; retain minimal personal info needed; use sanction record only for holding authority accountable, never against person | Influence; Entrenchment | R/A |

**Observation:** Preserving evidence of power must not preserve power itself. Electrical event recorder does not re-energize breaker. **Questions:** Are custody and access independently bounded; what post-ten-year retention period for remaining data? No operative sanction through archival evidence.

#### B — Evidence holds
| Current function | Foundational origin | Class |
|---|---|---|
| Filed complaint, stop signal, review/proceeding relevant records kept until concluded; unfiled anticipated proceeding hold ≤2 years | Fixing Mistakes Foundations; Surface Area | R/A |
| Independent custodian places/logs, biometric/genetic over-limit only specific sample bearing on pending court proceeding | Entrenchment; Surface Area | R/A |
| Only stated purpose, confer no power | Influence | D |

**Observation:** Controlled exception to normal deletion, not original-use restoration. **Questions:** Successive anticipated proceedings, deliberately prolonged matter, independently verified conclusion and custodian stoppability. Lifecycle view must distinguish hold and deletion.

#### C — Person's own records
| Current function | Foundational origin | Class |
|---|---|---|
| Before destroy exonerating or relied-on record, copy to person or custody they choose; reasonable reach attempt then independent custody remainder term; no added use/authority | Fixing Mistakes Foundations; Authorization; Surface Area | R/A |

**Observation:** Deletion protection must not itself create dependency or destroy evidence that protects person. **Questions:** How accessible is transfer, who recognizes significance, and how prevent accidental loss? Information classifications include operational data, status, biometric/genetic, accountability, holds and own records.

### 2.D.15 — Searches and Seizures
| Current function | Foundational origin | Class |
|---|---|---|
| Individualized predefined cause; prior independent judicial approval specifying scope unless imminent bodily harm/evidence destruction risk; destruction-only secure thing unopened until approved; prompt independent post-review if unapproved | Surface Area; Authorization; Compounding | R/A |
| Freely given consent; refusal not cause; cannot override 2.D.11–13; licensed published purpose-limited inspection never covers papers/communications/devices or excluded activities; otherwise individualized cause | Authorization; Influence | R/A |
| Return property when purpose ends, advance time ceiling unless independent specific findings extend; challenge continued holding anytime; no permanent offense-based confiscation without due-process responsibility of owner | Surface Area; Fixing Mistakes Foundations | R/A |

**Observation:** Inspect, search, seize, retain and permanently confiscate are distinct powers. **Question:** Digital information vs physical property; emergency exception vs 1.6; check 2.D.5, 2.D.11–13 dependencies.

### 2.D.16 — Freedom of Movement
| Current function | Foundational origin | Class |
|---|---|---|
| Move, choose residence, leave territories and return to own country | Authorization; Influence | R/A |
| Only 2.D.3 confinement, licensed condition 2.D.11, narrow published bounded hazard entry closure while imminent physical danger (peaceful assembly/reaction never hazard; home barred only if danger there; keeping within area confinement), or proportionate predefined offense sanction with due process | Compounding; Surface Area; Authorization | R/A |
| No excluded licensed activity, no bar on returning own country, no preventing/punishing expression, association or exit; own country every current/former national country and established home; withdrawal nationality/residence no escape | Entrenchment; Authorization; Drift | R/A |

**Observation:** Isolate the hazard before restricting individuals. Closing a dangerous building is not permission to trap an entire neighborhood. **Question:** Distinguish entry restriction, confinement and indirect material movement restriction; preserve home/country return and all 2.C.3 obligations.

**Part II synthesis:** Four complementary boundaries, not competing weighted objectives. Detail often covers different mechanisms of abuse or distinct protected conditions. A Floors/protection map should make common rules and exceptions navigable while retaining their specific coverage.

## Part III — Core Constraints on Authority

### A. Before It Begins

### 3.A.1 — One Power, Narrowly Granted
| Current function | Foundational origin | Class |
|---|---|---|
| Each power separately narrowly authorized one function, no discretionary enlargement; discretion only bounded prohibitions; institution grant not unspecified powers | Surface Area; Authorization; First Principles | D/R |
| Each own scope, thresholds, stops, maximum term and ending plan; independently pause/stop/narrow/end; combined powers 3.B.3 | Stopping Mechanisms; Aggregation | R |
| Findings smallest capable unit, independent redundancy, coordination, structure/interfaces/resource caps (3.B.1–5); independently verifiable comparison with feasible smaller structures; existing preference/convenience/missing evidence not proof; 3.A.4 relief limited | First Principles; Tolerances; Drift | D/R |

**Observation:** Institution is electrical panel, individual powers are circuits, actual operation is what is energized, and dependencies can backfeed a circuit. Distinguish evaluation of the authority from individual grant; both may be required. **Questions:** What constitutes one function; how prove smallest capable unit and independent stoppability with shared infrastructure/personnel/information/resources? How do structural power dimensions relate to harm severity?

### 3.A.2 — Authorizing Bodies
#### A — Valid authorization and self-authorization
| Current function | Foundational origin | Class |
|---|---|---|
| Independent authorizer, real refuse/narrow/shorten power, prior practical opportunity to hear affected, public evidence/findings per applicable requirement, itself stoppable/challengeable/reviewable | Entrenchment; Authorization; Surface Area | R/A |
| No self-grant/renewal or structural control over own renewal | Surface Area; Entrenchment | D/R |

**Observation:** Authorizing is itself power; independence is relationship not personal integrity. **Question:** Are operator and authorizer separately evaluable and bounded?

#### B — Participation and right to be heard
| Current function | Foundational origin | Class |
|---|---|---|
| Affected people may be heard at authorization, harm/threshold setting, review; only not affected grounds for refusal; refusing party proves on record to different independent body, appeal | Activation; Authorization; Surface Area | R/A |
| Equal content-neutral submission time/form not refusal; dispute no deadline extension/decision delay; wrongly refused may challenge before different body; hearing eligibility not lot panel eligibility | Identity/Time; Authorization | R/A |

**Observation:** Participation, challenge, authorization and stop activation are complementary, not substitutes. **Question:** Practical access and eligibility, burdensome submission, risk while disputes unresolved, protection for unable-to-advocate.

#### C — Panels chosen by lot
| Current function | Foundational origin | Class |
|---|---|---|
| Optional member/self-governed equal-terms body lot panel from all subjected people | Entrenchment; Activation | A |
| Exclude operators, officeholders, employees, contractors; other payment/advantage during service or prior year excludes, ordinary same-term benefits and owed redress do not | Influence; Authorization | R/A |
| Independent lottery, size, staff, funding, evidence access and independent evidence gathering (3.A.3, 5.1); all remaining 3.A.2/3 rules apply; same selection process counts one body for rotation | Entrenchment; Surface Area | R/A |

**Observation:** Lottery controls just one path of influence. Shared resources, evidence and staffing may backfeed control; no new government structure prescribed. **Questions:** Informal dependencies, too few eligible people, one-year rationale, comparable safeguards for other authorizers.

#### D — Appeals and confirmation
| Current function | Foundational origin | Class |
|---|---|---|
| Any affected person can appeal panel decision to independent body | Fixing Mistakes Foundations; Entrenchment | R/A |
| Force/confinement authorization effective only after recorded confirmation by independent predesignated body even absent appeal | Authorization; Compounding | A/R |

**Observation:** Appeal is corrective; mandatory confirmation is an interlock before energization. **Questions:** Why these specific powers under this mechanism; comparable serious hazards elsewhere; independence of confirmer and avoid excess layers.

#### E — Renewal, rotation, favorable-body selection
| Current function | Foundational origin | Class |
|---|---|---|
| Renewal/contraction independently stoppable; absent recorded 3.E.2/3 findings void, expired; affected challenge different body | Stopping Mechanisms; First Principles | R |
| No favorable-body choice/change; refusal before another only re-entry | Entrenchment; Stopping Mechanisms | R |
| No more than two consecutive renewals same body; next independent body predesignated by 3.A.3, same limits, rotation not shopping | Entrenchment; Authorization | A/R |

**Observation:** Mandatory independent rotation and deliberate favorable-body selection have opposite functions despite similar form. **Questions:** Two-renewal rationale, shared dependencies, serial re-entry and availability in small institutions.

### 3.A.3 — Oversight Functions
#### A — Narrow function
| Current function | Foundational origin | Class |
|---|---|---|
| Authorizers, signal checkers, auditors and stop-path holders strictly narrow; formation not controlled by supervised power, governing law/founding process may provide; BPF only sets conditions | Surface Area; Entrenchment; Structural End Condition | D/R |

**Observation:** Distinct protective functions not interchangeable; no prescribed new governmental structure. **Question:** Which functions must remain independent, and are their own powers evaluable?

#### B — Formation and failure
| Current function | Foundational origin | Class |
|---|---|---|
| Identify materially affected incl unorganized, meaningful formation participation, prepublish representation/selection/conflict disclosure and independent assessment, replacement/challenge rules; authority no control of participation/selection/exclusion/replacement | Activation; Surface Area; Entrenchment | R/A |
| Independent accessible formation objections and public process/outcome with privacy; unmet formation conditions mean no oversight established; no further authorization chain; neither temporary appointment nor failed formation allows dependent power; 3.C.5 where Floor risk | Fixing Mistakes Foundations; Stopping Mechanisms; Compounding | R |

**Observation:** Protective readiness is prerequisite to energizing the circuit. **Questions:** Attainability and meaning of materially affected, formation dispute obstruction, protective continuity in failed formation.

#### C — Conditions and end of authorization chain
| Current function | Foundational origin | Class |
|---|---|---|
| Oversight itself bound, independent of supervised powers/institutions and one another's control, fixed terms, stop and people's path with independent review | First Principles; Entrenchment; Activation | D/R |
| No self-authorization; stopped returns via re-entry before body independent of supervised authority; no further chain above them required | Stopping Mechanisms; Structural End Condition | R/A |

**Observation:** Shallow layers of protection rather than an endless supervisory hierarchy. **Questions:** Appointment/review/control cycles, shared support, and whether the terminal boundary still allows meaningful independent check of each power.

#### D — Protected resources and public funding
| Current function | Foundational origin | Class |
|---|---|---|
| No resource reduction by supervised powers or beneficiaries; retaliation 3.C.6 | Influence; Identity/Time | R |
| Public funding independent only predetermined whole term, no withholding/change/conditions, no payment/approval/control by supervised or interested actors over funds, appointments/removal, staff, investigations, findings, decisions; later term reduction because of findings retaliation; all independence conditions and 3.A.7 remain | Influence; Entrenchment; Authorization | R/A |

**Observation:** Protecting adequate resources is distinct from unlimited resources; a breaker cannot depend on the monitored equipment to supply its only disconnect control. **Questions:** Indirect resource control, legitimate contraction vs retaliation, resource caps and funding through intermediaries.

#### E — Independent substitutes and time limits
| Current function | Foundational origin | Class |
|---|---|---|
| Predesignated independent substitute acts immediately when primary paused or overdue; deadline failure triggers substitution and review; authorizer ensures checking bodies can meet time limits | Tolerances; Activation; Identity/Time | R |

**Observation:** Planned backup protects protective function, not necessarily old operation. **Questions:** Common-cause failure, standby readiness testing, harm-related timing and scope of substitute before activation. This embodies the planned-action clarification.

#### F — Loss of independence and consequences
| Current function | Foundational origin | Class |
|---|---|---|
| Before authorization identify independent loss check/decision body/harm-based window; credible evidence immediate referral; bare objection not finding | Detection/Rollback; Activation | R/A |
| Required independence no longer demonstrated -> immediate predesignated substitute; confirmed loss -> replacement; review cannot restore stopped power | Authorization; Stopping Mechanisms | R |
| Neither qualifies -> dependent operation pauses 5.2 or stops under 3.A.7/3.C.3/other; no self-appointment/challenge decision/continued disputed appointment; record/address 3.C.8; no extension | Entrenchment; Activation; Structural End Condition | R |

**Observation:** Possible fault, credible signal, unverifiable required protection, established loss, failed primary/backup and operational consequence are distinct states. **Questions:** Material loss criteria, common dependencies, timing and pause/stop interface.

**3.A.3 synthesis:** Design → formation → bounded operation → resource protection → independent substitute → loss detection → failure response → re-entry. Much of this already resembles assurance engineering expressed in prose.

### 3.A.4 — Minor Powers
#### Eligibility and loss
| Current function | Foundational origin | Class |
|---|---|---|
| All conditions: no force/confinement; effects no longer 30 days and ordinarily reversible; affected can obtain substitute at low cost OR voluntarily allocated institutional benefit; common annual spending limit, combined same-function counted | Surface Area; Compounding; Influence; Aggregation | R/A |
| No confirmed stop/Floor finding/successful petition/adverse pattern review; authorizer public independent finding every foreseeable harm low incl combined/downstream/omission; authority burden, missing/disputed/insufficient evidence not relief | Drift; Compounding; Activation | R/A |
| Material change/new evidence reassess; loss if any eligibility not demonstrated, no continuing relief without independently authorized ordinary terms; no delay of pause/stop; challengeable | Drift; Stopping Mechanisms | R |

#### Relief and remaining requirements
| Current function | Foundational origin | Class |
|---|---|---|
| One authorization may cover all minor powers; independent lot/elected affected panel with operator/paid-person exclusions and appeal, all other 3.A.2 conditions | First Principles; Authorization | A/T |
| Standard short harm form; 3.B.5 resource caps and 3.A.7 rehearsal not applicable (testing still required); up to five-year first term; deletion record by schedule | Drift; Tolerances; Surface Area; Detection/Rollback | A/T |
| Floors, stop paths and Parts III-C/IV/V fully apply; 3.A.10 readiness/assurance based on harm, minor alone no reduction | Compounding; Stopping Mechanisms | R |

**Observation:** Minor is a composite eligibility gate, not a simple power-size class. Procedure simplification and relaxation of substantive containment are different. Small voltage does not establish safety if other exposure paths remain. The foundational aim of simple compliance supports proportional paperwork but does not by itself justify every relief from containment.

**Questions:** Which structural versus harm dimensions should determine classification and relief? Combined authorization without losing individual containment; spending as substitute for caps; rehearsal relief vs independent tested paths; justification for 30 days and five years; redundancy of separate 3.A.10 finding. This remains one of the highest-priority genuine architectural assessment topics identified by author, not simply editorial cleanup.


### 3.A.5 — Harm Assessment and Thresholds

#### A — Identification and failure to protect

| Current function | Foundational origin | Class |
|---|---|---|
| Assess reasonably foreseeable harm from exercise, error, misuse, failure and downstream spread before operation; every named category assessed or justified as inapplicable; record affected parties, severity, scale, duration, reversibility, uncertainty and evidence | Stopping Harm Foundations; Compounding; Surface Area | R |
| Assess material failures to perform protective functions (including delayed, withheld or selective performance); observable indicators and independent verification | Fixing Mistakes Foundations; Activation | R |
| Failure to achieve the protective outcome alone does not establish failure to perform the function | Fixing Mistakes Foundations; separation of fault and interruption | A |

**Observation:** The harm map must cover both harmful action and failure to perform planned protective action. A failed outcome is evidence to examine, not automatically proof of a particular omission.

#### B — Evidence, thresholds and independent verification

| Current function | Foundational origin | Class |
|---|---|---|
| Prioritize independently obtained/verified evidence in disputes; publicly justify discounting material independent evidence; 5.2 still controls validity | Activation; Entrenchment; Surface Area | R |
| Measurable thresholds or observable conditions, including unauthorized information exposure size | Stopping Harm Foundations; Influence | D/R; exposure-specific condition A |
| Each threshold has observable condition, data source, detection method, independent verification path and accumulation window | Stopping Harm Foundations; Activation; Compounding | R/A |
| No splitting harms below thresholds; no reliance on classifications, counts or processes controlled, produced or delayable by authority | Compounding; Activation | D/R |

**Observation:** This is the threshold equivalent of a protection relay specification: what is sensed, by what means, over what interval, and who independently verifies it. The threshold is not an overall risk score.

**Questions:** Can a human reproduce the observation without controlled data? Are simple/coarse triggers distinguishable from detailed harm assessment? Is a threshold whose source is operationally generated but independently measured demonstrably independent under the text's strong prohibition?

#### C — Combined harms and severity classification

| Current function | Foundational origin | Class |
|---|---|---|
| Assess interacting harms within/across categories and powers, including across authorities and jurisdictions | Compounding; Aggregation | D/R |
| Identify affected persons/systems, contributing powers and interactions, justified units/method, windows, independent data, uncertainty and limits/stops | Compounding; Activation | R |
| No adding unlike measures, treating correlation as attribution, dismissing subthreshold contributions or others' greater contributions; uncertainty is not safety | Compounding; Stopping Harm Foundations; Influence | R/A |
| Responsibility for own contribution; no jurisdiction over others; privacy with independent assessment; no trade of harms | Aggregation; Compounding; Influence | R |
| Record low, serious, other assessed or unresolved harms with evidence, reasons and review conditions; reassess material evidence; unresolved serious capability treated as serious for remedy readiness | Influence; Drift; Compounding | R/A |
| Severity class neither decides a stop-trigger fact, excuses Floor breaches nor replaces observable limits | Stopping Harm Foundations; Activation | R |

**Observation:** Harm classification, attributable contribution and stop verification are different functions. The map needs a pathway network, not a single numerical total of unlike effects. Assessing combined effects does not consolidate authority automatically.

**Questions:** How to handle partial data and shared exposure without duplicating events or assigning responsibility prematurely? How do independent evaluators distinguish other assessed harm from unresolved? How is the earlier Causation Ladder boundary applied where a combined-harm finding is not a shared-power finding?

#### D — Threshold setting, modification and limits

| Current function | Foundational origin | Class |
|---|---|---|
| Authority proposes; authorizing body sets after hearing affected people; thresholds public | Authorization; Surface Area; Activation | R/A |
| Changes recorded with justification/impact analysis; authority or authorizing body can tighten, loosening only through re-entry; performance/need not grounds for adjustment | Tolerances; Drift; Influence | D/R |
| No threshold authorizes a Floor breach or other prohibition; undefined/unjustified thresholds or material assessment gaps invalidate authorization; category list not exhaustive | Stopping Harm Foundations; Structural End Condition | R |

**Observation:** A protective boundary is not permission to inflict all effects below it. Revisions to evidence, severity classification and authorized tolerance are separate actions.

**Preliminary assessment:** Strong foundational alignment; this is a load-bearing interface linking the power, harm, threshold, evidence and protection maps. The detail is generally functional, but the rule is difficult to navigate without those distinct views.

### 3.A.6 — Cumulative Harm and Structural Advantage

| Current function | Foundational origin | Class |
|---|---|---|
| Define accumulation and structural-advantage indicators at authorization; persistent growth harmful even without a single crossing | Compounding; Entrenchment; Activation | D/R |
| Compare renewal against baseline; uncorrected persistent growth bars renewal | Drift; Entrenchment | R |
| Independent published warning conditions and corrective actions early enough to prevent harm/loss of stoppability; independent evidence in correction window | Stopping Harm Foundations; Detection/Rollback; Identity/Time | R |
| Pause before prevention becomes impossible; warning never delays required pause/stop | Stopping Mechanisms; Compounding | R |

**Observation:** A warning condition is preventive; a stop condition is an interruption command. Both differ from the severity classification. Structural advantage can be measured even when present harm is not visible.

**Question:** Are indicators stable and sensitive to shifting advantage without relying on metrics controlled by the power? How do 3.A.5 and 3.B.8 share this evidence?

### 3.A.7 — Stop Conditions and Stop Paths, Tested

#### A — Design, rehearsal, timing

| Current function | Foundational origin | Class |
|---|---|---|
| Factual triggers, all paths tested before operation; at least one held by a body not funded, appointed or removable by authority | Stopping Mechanisms; Activation; Entrenchment | D/R |
| Safe halt/replacement/dismantling through ordinary-operator procedures; term, periodic and material-change rehearsal; 3.A.4 relief only for rehearsal | Detection/Rollback; Authorization | D/R; minor carve-out A/T |
| Predefined published maximum from condition to verified cessation including detection, transmission, action and dependent effects; prevent irreversible effects in advance; maximum not a delay allowance | Surface Area; Compounding; Stopping Mechanisms | R |

#### B — Evidence and failed protection

| Current function | Foundational origin | Class |
|---|---|---|
| Test refusal/noncooperation and shared-dependency failure; existing lawful independent activation/control, access, resources, protected evidence, verification, substitute and routes | Activation; Stopping Mechanisms; Tolerances | R |
| No future promise or testing-created authority; representative tests with independent support where live tests harm; record/publish with protections | Detection/Rollback; Structural End Condition; Surface Area | R/A |
| Retest affected paths before changed operation; no authorization before every required path works; during operation loss of all qualifying external stops terminates whole power's authorization; other failed required path stops dependent operation; re-entry required | Stopping Mechanisms; Activation; Drift | R |
| Testing duties carry Part III-C normative force | Stopping Mechanisms | A (explicit binding relationship) |

**Observation:** Specifying a stop, installing it and demonstrating cessation are separate tasks. A claimed trip is not proof the circuit is de-energized.

**Questions:** What test cases demonstrate common-cause failure and downstream cessation without causing harm? Is the distinction between a minor power's rehearsal relief and unchanged stop testing unmistakable?

### 3.A.8 — Obligations That Outlast the Term

| Current function | Foundational origin | Class |
|---|---|---|
| Identify/individually approve longer debts, contracts, easements, exclusivity, data arrangements and other dependencies; follow function to successor without compelling renewal or limiting interruption | Entrenchment; Influence | R |
| Nonfinancial arrangements terminable without penalty each term; durable infrastructure finance/pensions may be longer only under safeguards and revisable segments (2.D.7) | Entrenchment | D/R; distinction A |
| Nonconforming obligation treated as irreversible; no auto-renewal, exit penalty or nontransferable data; replacement feasible within term | Entrenchment; Detection/Rollback | R |

**Observation:** An authority can end while an obligation continues; responsibility and service continuity must not preserve control.

**Question:** Can contract/debt transfer and revisions be verified without imposing hidden successor obligations or loss on affected people? This needs dependency and lifecycle maps.

### 3.A.9 — Ending Planned in Advance

#### A — Ordinary ending

| Current function | Foundational origin | Class |
|---|---|---|
| Document unwinding, transfer/retirement of records and functions, delegated powers and derived outputs, and start of wind-down | Entrenchment; Aggregation; Influence | R |
| Demonstrate time ceilings for ending and Floor-protective transfer, including resources, data and dependencies; authorizing body fixes limits before grant | Stopping Mechanisms; Identity/Time | R |

#### B — Essential-function readiness

| Current function | Foundational origin | Class |
|---|---|---|
| For interruptions that risk a Floor violation, establish lawful competent independent alternate and substitute with access, people, resources, records and dependencies; take control within harm-based limit without incumbent cooperation | Compounding; Tolerances; Activation | R |
| Test readiness before authorization and material change, including simultaneous operator, oversight and shared-dependency failures; representative tests where live test harmful | Detection/Rollback; Activation | R/A |
| Independent control/stops, 3.B.2–5 limits, independent capacity allowed; powers separately lawful and authorized; no local stop impediment | Aggregation; Tolerances; Authorization | D/R |
| No future promise; failed readiness noncompliant, 3.C.5/3.C.8 govern; no right to old operation, coercion, confinement admission or direction of others; no extension of term/deadline | Entrenchment; Compounding; Structural End Condition | R/A |

**Observation:** Separate service continuity from institutional continuity. The city's water service needs a lawful alternate before a hazardous treatment operation is stopped; not a guarantee that the existing operator survives.

**Questions:** How is lawful actual control shown, not merely nominal capacity? Can fallback and primary fail together? A separate protective-continuity model is warranted.

### 3.A.10 — Remedy Readiness and Financial Assurance

| Current function | Foundational origin | Class |
|---|---|---|
| Before operation, funded workable independent investigation/correction/remedy for erroneous, unlawful or abusive exercise, reaching downstream and surviving interruption/ending | Fixing Mistakes Foundations; Aggregation; Entrenchment | R |
| Harm-proportionate arrangements; at least one independent remedy path, several for serious capability; none controlled by authority | Activation; Compounding | R/A |
| Independent assurance sufficient and accessible even at insolvency/restructuring; insurance only if adequate; reassess periodically/material change | Identity/Time; Entrenchment | A/R |
| Independent public finding of serious capability based on assessment; unclear treated as serious; minor status alone not relief | Influence; Compounding | R |
| Minor with separately evidenced no serious capability: independent complaint route able to require correction/compensation plus adequate liability insurance, surviving end; full duties if missing/unclear or minor status lost | Fixing Mistakes Foundations | A |
| Compensation never licenses preventable harm | Activation | D |

**Observation:** Remedy requirements are harm-driven, not determined by institution name or minor classification alone. Assurance protects the person after the power ends; it is not a continuance grant.

**Questions:** Why is no-serious capability found separately where 3.A.4 already requires independently shown low harm? Are adequacy and accessibility of assurance measurable for downstream/long-tail effects? Is the line between planned correction and compensation clear?

### 3.A.11 — Non-Participants

| Current function | Foundational origin | Class |
|---|---|---|
| Identify nonparticipants; stricter limits; consent by some does not authorize others' harm | Compounding | D |
| Exceedance stops operation and weighs against renewal | Stopping Harm Foundations; Entrenchment | R |

**Observation:** Exposure—not membership—determines protection. Nonparticipants may be affected by several powers without knowing either exists.

**Question:** How are stricter tolerances and identification of indirect nonparticipants demonstrated without requiring them to advocate or surrender unnecessary information?

### 3.A.12 — No Trading of Harms

| Current function | Foundational origin | Class |
|---|---|---|
| No choosing one group to absorb harm for another's benefit; trade treated as expansion requiring narrowing | Compounding | D |
| Compensation not a substitute for interruption | Activation | D |
| Physically scarce essentials in emergency, predefined published criteria, nondiscriminatory application by caregivers and independent post-review, not a harm trade | Compounding; Authorization | A/T (defined boundary of prohibition) |

**Observation:** Comparing harms for prevention does not permit offsetting one against another. Physical scarcity allocation is a special case; it does not authorize enlarged power.

**Question:** Does the scarcity distinction hold consistently with 2.1, 2.D.10 and 1.6? What evidence distinguishes a genuine physical shortage from induced dependency?

**Section A synthesis:** The authorization stage is already a readiness architecture: scope, classification, harm assessment, independent conditions, tested interruption, downstream obligations, safe ending and funded remedy. Minor-power substantive relief, threshold attribution and essential-function readiness are the larger assessment questions. No changes proposed.

### B. While It Operates

### 3.B.1 — Six Dimensions of Growth
| Current function | Foundational origin | Class |
|---|---|---|
| Bound scope, duration, reach, speed, intensity and opacity independently; no inherited authority across domains | Surface Area; Tolerances | D for five dimensions and domains; A/R for explicit intensity |
| Incremental growth is growth; unauthorized growth stops; new function/population/territory/system requires separate grant; access criteria changes scope | Surface Area; Aggregation; Drift | D/R |
| Efficiency, convenience, adjacent problems do not expand scope | Surface Area | D |

**Observation:** Intensity is explicit in SCBP-04, not one of the five named dimensions in Reasoning (force and resources are addressed elsewhere). Do not collapse dimensions into one score. **Question:** How are intensity and reach separately measured, and how does the distinction between scope change and new power work?

### 3.B.2 — Smallest Capable Unit and Redundancy
| Current function | Foundational origin | Class |
|---|---|---|
| Smallest capable structure; practical replaceability/dissolution | First Principles; Entrenchment | D/R |
| Necessary function performed by or transferable to independent capacity without shared control | Tolerances | D/R |
| Unavoidable single-provider case: tested public/community transfer or freely exit-able mutual aid | Tolerances; Entrenchment | A |

**Observation:** Independent capacity is not merely duplicated equipment. **Question:** How is smallest capable unit evidenced (3.A.1), and what proves real transfer feasibility in a sole-provider setting without making public ownership a substitute for containment?

### 3.B.3 — Coordination and Aggregation
| Current function | Foundational origin | Class |
|---|---|---|
| Stoppability-reducing coordination/alignment/interdependence is growth; aligning/prioritizing mechanism separately evaluated | Aggregation; Tolerances | D |
| Cross-domain combined authority/data/jurisdiction separately authorized; reject aggregation that reduces stoppability despite efficiency | Aggregation | D/R |
| Constituent authorizations separately current; combined body cannot override constituent stop/end (3.C.5 only); voluntary independently stoppable cooperation allowed | Authorization; Tolerances | R |

**Observation:** A coordination bus may itself carry control. Separate combined-power scrutiny from constituent grants. **Question:** What evidences stop independence under nominally voluntary participation and common dependencies?

### 3.B.4 — Interfaces, Scarcity, and Local Stops
| Current function | Foundational origin | Class |
|---|---|---|
| Narrow explicit interfaces; no cooperation beyond authorization | Tolerances | D |
| Published conservative structure/interface counts justified with independent redundancy, replaceability and smallest capable units; no entrenchment | Tolerances; Entrenchment | D/R |
| Raise limits only by re-entry of limit-setting and loosened powers; combined effects reviewed; limit authorization not grant of constituent powers | Aggregation; Tolerances | R |
| No higher-body override/delay/condition of local stops; parties can leave | Activation; Authorization | D/R |

**Observation:** Scarcity guards proliferation but must not become a barrier to replacement. **Question:** How are domains and interface counts defined; can limits create concentration despite the safeguards?

### 3.B.5 — Resource Caps
| Current function | Foundational origin | Class |
|---|---|---|
| Numeric resource limits for each authorization; excess triggers automatic shedding or ending | Drift | D |

**Observation:** A measurable power dimension with a predetermined response; different from remedy reserves and protected oversight funding. **Question:** Which direct/indirect resource rights count, and how do caps apply to minor-power relief and pooled resources?

### 3.B.6 — Capture and Dependency
| Current function | Foundational origin | Class |
|---|---|---|
| No independence-undermining concentrated private/technical dependency; disclose dependencies threatening independence, interruptibility or reversal | Entrenchment; Influence; Surface Area | D/R |
| No material personal financial interest for power operator or authorization/renewal/review decider; disclosure and divestment or recusal | Influence; Authorization | R/A |
| No authority or controller retaining its own imposed penalty proceeds; independent destination; restitution distinguished | Influence; Entrenchment | R/A |

**Observation:** Incentive pathways count alongside formal controls. **Question:** How to trace indirect financial interests and technological concentration? Does an otherwise independent penalty recipient develop a material dependency on penalties?

### 3.B.7 — Anti-Entrenchment
| Current function | Foundational origin | Class |
|---|---|---|
| Prohibit embedding that makes removal impractical, destabilizing beyond scope or discouraged; narrow/divide/transfer within window; review decides how | Entrenchment | D/R |
| No exclusive data, contracts, skills or infrastructure advantage making replacement harder than baseline; no self-generated necessity | Entrenchment; Influence | D/R |

**Observation:** Replacement feasibility changes over time; baseline and trajectory matter. **Question:** Is the originally demonstrated replacement capability retained as evidence, and how are unavoidable dependencies distinguished from self-entrenchment?

### 3.B.8 — Monitoring Informs; Enforcement Is External
| Current function | Foundational origin | Class |
|---|---|---|
| Detect/disclose mandate growth and capture; self-monitoring not boundary control or substitute for external stops | Entrenchment; Drift | D |
| Metric manipulation, delayed disclosure or audit-access restriction pauses pending independent review; signal decline with growing activity triggers 30-day review, confirmed suppression pauses | Activation; Drift | R/A |
| Predetermined independent periodic drift review, credible drift reviewed without renewal wait, material safeguard changes tested before changed operation; no delay of stops/correction | Drift; Surface Area; Stopping Mechanisms | R |

**Observation:** Monitoring, evidence verification and enforcement are different functions. **Question:** Can activity and signal counts be compared meaningfully without treating declining signals as proof of suppression? Fixed 30-day trigger review vs harm-based deadlines deserves interface check.

### 3.B.9 — Knowable to Those Affected
| Current function | Foundational origin | Class |
|---|---|---|
| Affected ordinary people can learn existence, location, scope, expiry, stops, renewal body and growth; evaluator visibility | Surface Area; Drift | D/R |
| Sensitive details protected only with reason, expiry at/before term end and independent review; withholding is power | Influence; Surface Area | R/A |
| Complexity-induced opacity counts as concealment | Drift; Surface Area | R |

**Observation:** Direct usability requirement, not merely publication. **Question:** What practical task test establishes that ordinary people can find and understand this information? Does protected disclosure remain independently checkable?

**Section B synthesis:** Six power dimensions, resource caps, interface limits, coordination and dependencies form a structural model. Monitoring compares actual condition to authorized configuration; it cannot authorize change.

### C. When Harm Appears

### 3.C.1 — Unplug-Ability and Stop Paths
| Current function | Foundational origin | Class |
|---|---|---|
| External stops independent of cooperation; multiple local independent pause paths; interruptible, replaceable, auditable | Stopping Mechanisms; Activation | D |
| No common dependency disabling all paths while operation continues; more paths with speed growth | Activation; Surface Area | D/R |
| Continuous protection during transition; no path retired while effects continue unless authorized successor has tested equal/stronger protection verified; readiness not proof old power ceased | Entrenchment; Activation; Detection/Rollback | R/A |

**Observation:** Redundant switches sharing one vulnerable control supply may not be independent. **Question:** Can the verification show independence along actual control/data/access paths, including the handover period?

### 3.C.2 — Automatic Stop
| Current function | Foundational origin | Class |
|---|---|---|
| Factual threshold/condition crossed: immediate affected-operation stop even without signal; no residual authority; re-entry only | Stopping Mechanisms; Activation | D |
| Unauthorized information exposure: prompt notice, close cause; absent notice, repeat within 12 months or exceeds predefined size triggers stop; absent size any exposure stops | Influence; Compounding; Stopping Mechanisms | R/A |

**Observation:** Actual crossing is distinct from reporting a crossing (3.C.3). **Question:** Are notice, closure, recurrence scope and measurement defined so distributed exposure cannot be fragmented?

### 3.C.3 — Stop Signals: Pause, Then Check
#### A — Entry and verification
| Current function | Foundational origin | Class |
|---|---|---|
| Anyone positioned to observe can signal; defined trigger report immediately pauses affected operation | Activation; Stopping Harm Foundations | D/R |
| Uncovered serious-harm pathway report: independent plausibility check of stated facts if true within hours; no prescribed form for affected people | Stopping Harm Foundations; Identity/Time | R/A |
| Independent fact check only; if false pause ends, no breach/authority; confirmed fact becomes stop | Stopping Mechanisms; Detection/Rollback | R |

#### B — Failure, repeat reports and scope
| Current function | Foundational origin | Class |
|---|---|---|
| Missed check deadline -> substitute within same/remaining overall limit; harm-based maximum prevents irreversible continuation, pause earlier if necessary | Activation; Compounding; Identity/Time | R |
| Both time out: pause becomes stop, pathway signal becomes pause; failed oversight, 3.C.5 protective-operation rule governs | Activation; Influence | R/A |
| Repeated fact previously found unfounded no repeat pause absent new facts; all recorded for 3.E.5 | Activation; Detection/Rollback | A/T (balance sensitivity and abuse) |
| No usefulness/cost/popularity weighing; confirmed trigger not excused; consensual lawful service alone not pathway, economic cost to harmful party not grounds against protection | Activation; Compounding; Structural End Condition | D/R/A |

**Observation:** Distinguish signal, reported trigger, pathway plausibility confirmation, verified trigger, pause and stop. A fact checker is not a new authorizing body. **Question:** Do time windows and substitute logic cover every state, including a pathway check becoming too late? Does Foundation's repetition-as-confirmation language mean corroboration or repeated exposure (do not conflate with actual proof)?

### 3.C.4 — Stopping Takes Precedence
| Current function | Foundational origin | Class |
|---|---|---|
| Interruption overrides task completion/system preservation; damage to harm-enabling infrastructure, process or investment acceptable | Stopping Harm Foundations; Activation; Compounding | D |

**Observation:** Safety goal, not blanket justification for other harm (3.C.5). **Question:** Is the distinction from least harmful containment in 3.D.2 consistently visible?

### 3.C.5 — Narrow Stops; Floors and Life Protected
#### A — Scope and essential minimum
| Current function | Foundational origin | Class |
|---|---|---|
| Stop implicated operation, not unrelated powers or merely an agent where operation is cause | Compounding; First Principles | R |
| Harmful operation stops; where interruption/expiry/ending would violate a Floor only smallest separately lawful necessary protective function continues under independent control; no ecological breach, harmful operation, stopped force/confinement or enlargement | Compounding; Authorization; Entrenchment | R/A |
| Pretested readiness immediate; independent interim supervision; controller within 7 days without stake; no new confinement admission or resumed harm; ends on necessity ending or authorized successor | Activation; Entrenchment; Identity/Time | R/A |
| Review each 90 days, successor within 12 months if needed; failure finding against authorizer and different body to authorize; never incumbent controller | Identity/Time; Entrenchment | R/A |
| If controller/substitute cannot act, duties persist, 3.C.8; no self-appointment, false transfer, deadline extension or permission to violate either Floor | Structural End Condition; Activation | R |

#### B — Active protective operations
| Current function | Foundational origin | Class |
|---|---|---|
| Non-force imminent bodily-harm protection: during actual incident record trigger and act at end or 72 hours whichever earlier, every 72 hours thereafter; bodily/other Floor harm caused by operation acted on at once | Compounding; Stopping Harm Foundations | A/T (explicit delayed-response boundary) |
| Incident specific event/place, not declared emergency/season/campaign; excludes operations with or directed by force power | Aggregation; Authorization | R/A |

**Observation:** Preserve the necessary service, not old authority. Planned protective response is different from ad hoc extension. **Questions:** Does minimum-function control have an actual lawful route even if incumbent refuses? How are competing Floor risks handled when no lawful alternate exists? Does the specified incident delay maintain 1.6 and all urgent thresholds? Do not normalize the 72-hour, 7-day, 90-day or 12-month constants without rationale and hazard-specific checking.

### 3.C.6 — No Penalty, No Retaliation
| Current function | Foundational origin | Class |
|---|---|---|
| No procedural/financial/reputational penalties on signals, stops, oversight or challenge; knowingly false factual statements ordinary law only, not stop path/record | Authorization; Identity/Time | D/R/A |
| Anonymous public counts/categories/outcomes; misuse possibility not reason to burden protection | Activation; Influence | R |
| Retaliation narrows power; symmetrical enforcement, no selective targeting or administrative exhaustion | Identity/Time; Drift | D/R |

**Observation:** Protection against retaliation is itself a protected function. **Question:** Are indirect reprisals and claimed ordinary-law proceedings distinguishable through independent review without deterring reporting?

### 3.C.7 — Conflicting Legal Mandates
| Current function | Foundational origin | Class |
|---|---|---|
| Adopter compelled by external law to continue stopped operation: public conflict record, notify compelling body, only 3.C.5 minimum continues | Compounding; Structural End Condition | R/A |

**Observation:** Framework condition is not an enforcement grant or proof of lawful ability to comply. **Question:** How does actual lawful capacity and unresolved conflict get recorded under 3.C.8? No conclusion here about real-world law.

### 3.C.8 — Review After Stopping and Verified Cessation
| Current function | Foundational origin | Class |
|---|---|---|
| Independent post-stop review of breach, rollback, authorization; no restoration by review; independently record actual cessation across systems, contractors, derived outputs | Stopping Mechanisms; Aggregation; Detection/Rollback | D/R |
| Obstructed paths, failed oversight/substitute, unverifiable stop or undeliverable essential minimum: immediately use identified available lawful routes | Activation; Fixing Mistakes Foundations | R |
| Separately record required consequence and actual execution, basis, access/control, continuing effects, essential minimum, missed limits and lawful capacity; unknown stays unknown | Surface Area; Detection/Rollback; Structural End Condition | R/A |
| Publish remaining risk with protected identities/evidence, preserve remedies/evidence and notify lawful independent actors | Influence; Identity/Time | R |
| Notice/unverified order not cure; required consequence remains; 5.6 missed correction and 5.7 established bypass end power; lack of authorization not cessation, lack of cessation proof not proof of operation; no compulsion power/deadline extension | Stopping Mechanisms; Activation; Structural End Condition | R |

**Observation:** Critical distinction: authorization state, commanded response and actual physical/operational state. The opening command to a breaker is not proof that contacts opened or downstream energy dissipated. **Question:** Who verifies continuing distributed effects and unresolved lawful control, without creating a new actor by implication?

**Section C synthesis:** This is a protective-system state machine, not one generic stop rule. Map automatic triggers, reports, verification, substitution, timed fail-safe response, protective minimum, actual cessation and controlled re-entry separately. Conditions and exceptions need explicit traceability.

### D. Reversal and Correction

### 3.D.1 — Reversibility and Rollback
| Current function | Foundational origin | Class |
|---|---|---|
| All downstream effects traceable to source, reversible within defined timelines at expiry/invalidation/rollback/end; no independent permanent dependent output | Detection/Rollback; Aggregation; Influence | D/R |
| Last conforming state rather than complexity patches; isolate where rollback unavailable; preempt irreversible effects per 3.D.2, address failed reversal under 4.6 | Detection/Rollback; Compounding | D/R |

**Observation:** A source-to-effect lineage model is a prerequisite to rollback. **Question:** Can effects on third parties be traced and reversed without new powers or loss of their own records/rights?

### 3.D.2 — Irreversibility Preemption and Protective Containment
| Current function | Foundational origin | Class |
|---|---|---|
| Block creation, acceleration, preservation or transfer of irreversible/hard-to-reverse effects before execution; no procedural/time/technical evasion | Compounding; Detection/Rollback | D/R |
| Physical containment of hazard causing/about to cause larger irreversible harm: least harmful effective, hazard-confined, documented, independently reviewed; no contracts/financial commitments/record destruction as containment | Compounding; Activation | R/A |
| Legal-status containment only temporary protective case-specific imminent danger; reversible default, published maximum, prompt independent judicial review; beyond maximum only 2.D.5; sensitivity rule not justification; permanent status/nationality/residence withdrawal never containment | Compounding; Authorization | A |
| Child separation individualized imminent danger, not poverty/belief/status alone; safe relationships/assistance preserved; no new custody/confinement power | Compounding; Structural End Condition | A/R |
| Challenge after the fact when irreversible effect falls only on addressed party's property/revenue | Authorization; Fixing Mistakes Foundations | A |

**Observation:** Protective containment is not general permission to cause irreversible outcomes; compare hazard control, status intervention and ex post challenge distinctly. **Question:** Does the text resolve hard cases of irreversible physical containment without allowing balancing away an absolute Floor? Check 2.D.3, 2.D.5, 3.C.5 and 3.A.12 together.

### 3.D.3 — Correction Without Preconditions
| Current function | Foundational origin | Class |
|---|---|---|
| Reduce effects before admission, explanation or attribution; sensitivity over precision; separate interacting failures before repair | Fixing Mistakes Foundations; Detection/Rollback; Identity/Time | D |
| Distributed correction, replacement distinct from repair, identity not preserved; no new authority/permanence/exceptions | Identity/Time; Detection/Rollback | D |

**Observation:** Correcting exposure is not adjudicating fault. **Question:** Are high-sensitivity signals kept separate from coercive corrective actions, especially the 3.D.2 express limit?

### 3.D.4 — Failure Shrinks Power
| Current function | Foundational origin | Class |
|---|---|---|
| Narrow, replace or abandon rather than reinforce; repeated/large errors reduce scale; direct response without review layers; short documented stages | Detection/Rollback; Influence; Identity/Time; Authorization | D/R |

**Observation:** Repair restores bounds, not growth. **Question:** Are actual corrective actions separated from an independently authorized replacement that may need a different design?

### 3.D.5 — Patterns of Floor Violations
| Current function | Foundational origin | Class |
|---|---|---|
| Repeat Floor violations by power/institution structural finding, not discharged by individual remedy; independent review and narrowing/restructure/replacement/end | Detection/Rollback; Compounding | D/R |
| Related cross-authority patterns via shared dependency/exposure/operation assess attributable contributions, each adopter responds to own power; no authority over others, category/report repetition alone not proof | Aggregation; Compounding; Activation | R |
| Maintain history of reports vs findings, unique events, corrections, deadlines, tests and recurrence; identify persisting cause; no reset by identity/jurisdiction | Entrenchment; Detection/Rollback | R/A |
| Act on required pause/stop without review delay; no plans/training/compensation proof; recurring same cause after claimed fix pauses until independently removed; stop if trigger; 5.6/5.7, harm-based verification, 3.C.5 minimum | Identity/Time; Activation | R |

**Observation:** Individual correction, structural correction and recurrence evidence are distinct. **Question:** How are related event identity, causal evidence, confirmed recurrence and mere report counts kept separate without losing historical evidence?

### E. When It Ends

### 3.E.1 — Expiration
| Current function | Foundational origin | Class |
|---|---|---|
| Maximum term, automatic expiry of authorization and outputs unless completed affirmative renewal; no pending-review extension; re-entry after expiry | First Principles; Stopping Mechanisms | D |
| Removal/invalidation/reversal of downstream effects, except 2.D.14 records; Floor minimum under 3.C.5 | Detection/Rollback; Influence; Compounding | R |

**Observation:** Time expiry, actual cessation, propagation and evidence retention must be mapped separately. **Question:** Can a retained accountability record be prevented from reviving an operative restriction?

### 3.E.2 — Renewal
| Current function | Foundational origin | Class |
|---|---|---|
| Continued compliance and necessity evidence, proportional scope, reversible structure, thresholds; original-grant six-dimension comparison, tested stops, 3.A.6 metrics, independent drift tests | First Principles; Drift; Stopping Mechanisms | R |
| Renewal cannot grant growth; new authorization required | Surface Area; Aggregation | D/R |
| Uncorrected drift or repeated same threshold/stop/harmful protective failure/Floor pattern bars renewal absent independent effective correction; failed path repaired/tested within correction window, not operation permission; 5.6/5.7 prevail | Detection/Rollback; Identity/Time; Activation | R |
| History follows power across renewal/re-entry/transfer/form | Entrenchment; Drift | D/R |

**Observation:** Renewal is a decision against the original bounded configuration, not just current label. **Question:** Which baseline persists after re-entry or transfer, and how are past violations distinguished from corrected conditions without erasing them?

### 3.E.3 — Necessity Decay and Mandatory Degradation
| Current function | Foundational origin | Class |
|---|---|---|
| Continued necessity weakens absent external verified changes; no prior existence, zero-risk argument or self-created necessity | Influence; Entrenchment | D/R |
| Renewal shows shrinking dependency/scope/impact/permanence etc.; static or increasing embedding fails absent narrow independently evidenced need; unused dimension reduction not evidence | Influence; Drift; Entrenchment | R/A |
| Increased service need from authority data verified by independent audit | Activation; Entrenchment | R |

**Observation:** This is a longitudinal trajectory requirement, not a universal percentage reduction. **Question:** Can legitimate stable necessary capacity and declining dependency be independently distinguished from entrenchment? Does the mandatory degradation language remain compatible with 3.A.9 and Floors?

### 3.E.4 — Authority Ends When Its Basis Ends
| Current function | Foundational origin | Class |
|---|---|---|
| Fixed problem definition; context collapse or exceeding problem description ends power rather than reinterpretation; dormant powers end | Influence; Entrenchment; Drift | D |

**Observation:** Context is an authorization boundary. **Question:** Are founding assumptions explicit and observable enough for the evaluator to detect collapse?

### 3.E.5 — The People's Path to Review or End a Power
#### A — Petition
| Current function | Foundational origin | Class |
|---|---|---|
| Accessible early review before different independent authorizing body; attainable published independently counted threshold set after hearing, independently confirmed before operation and reconfirmed on reviewer change | Authorization; Activation; Entrenchment | R/A |
| Threshold can lower anytime, raise only re-entry; no authority control; distinct eligible persons once per petition; commercial interest evidence permitted not trigger count | Authorization; Influence | R/A |
| All reports retained without eligibility barrier; minimal ID and private count; same-ground repeat within 12 months declined unless new facts | Identity/Time; Influence | R/A |
| Authority burden; review narrows/shortens/ends, never lengthens; not a pause | Authorization; Stopping Mechanisms | R |

#### B — Pattern-of-harm reports
| Current function | Foundational origin | Class |
|---|---|---|
| Independent separate review route for recurring/accumulating reports, published attainable conditions/method/time before operation; reviewing body confirms and reconfirms | Activation; Compounding | R/A |
| Named independent assessor declares due review without withholding; assess related operations where evidenced; repetition not independent corroboration; unverified-distinct reports remain evidence | Activation; Identity/Time | R |
| Authority no control; more protective changes anytime, less via re-entry; same independent review and outcomes, no eligibility or delay/override of stop check | Authorization; Stopping Mechanisms | R |

**Observation:** Three channels: an immediate stop signal, a petition for early review, and a report-pattern review. Report count is not independent source count or petition count. **Question:** How can unorganized/nonparticipating affected people trigger protection even if petition eligibility excludes them? Confirm independent counting without persistent identification; test attainability and duplicate/new-fact logic.

### 3.E.6 — Safe Ending and No Reinstatement
| Current function | Foundational origin | Class |
|---|---|---|
| Wind-down remains bounded with no extension; only 3.C.5 minimum if ending crosses Floor; no transition continuation otherwise | Entrenchment; Compounding | D/R |
| Responsibility survives; no assumed reinstatement or replacement | Entrenchment; Fixing Mistakes Foundations | D/R |

**Observation:** Ending power does not end remedy responsibility. **Question:** Are wind-down powers, alternate functions and obligations separately visible in the lifecycle?

### 3.E.7 — Protective Designations Do Not Expire
| Current function | Foundational origin | Class |
|---|---|---|
| Protected designation persists; loosen only re-entry with independently shown risk ended; strengthen by making/independent authorizing body | Compounding; Tolerances | A/T relative to general expiry |
| Every enforcing power/restriction remains term/growth/Floor bounded; covenant/restriction has term and revisable segments, not permanent power | First Principles; Entrenchment | R |
| Strengthening designation alone adds no individual restriction; protected condition must be Floor-relevant; owner preferences/character/property values not protected conditions | Authorization; Structural End Condition | R/A |

**Observation:** The protected condition is not an enforcing power. This separation is potentially vital to long-horizon ecological and material protections. **Question:** Does designation setting itself constitute bounded power; how is durable protection kept distinct from permanent restriction? Crosswalk 2.D.7, 3.A.8, 7.2 and protective designation definition.

**Section E synthesis:** Expiry, renewal, early review, context collapse, safe ending and succession are distinct state transitions. Records and Floor conditions survive where specified without continuing the authority. No changes proposed.

## Part IV — Structural Closure and Anti-Evasion

### 4.1 — General Closure and Shared Responsibility
| Current function | Foundational origin | Class |
|---|---|---|
| Functional equivalence defeats name, structure, location, sequence, intermediary, technology, coordination, fragmentation, delegation or combination; evasion independently prohibited; examples nonexhaustive | Drift; Influence; Aggregation | D/R |
| Responsibility through participating, dependent, receiving, contributing and operationalizing chains; labels, contract, jurisdiction, technical or final-decision role no defense | Aggregation; Influence | D/R |

**Observation:** This is already a general horizontal anti-evasion rule; Part IV supplies named mechanisms. **Question:** Which participant duties arise from functional contribution rather than mere contact, and how do Interpretations/Adoption limit obligations and evaluation of nonadopters?

### 4.2 — Fragmentation and Functional Continuity
| Current function | Foundational origin | Class |
|---|---|---|
| No division across entities, contractors, systems, time or jurisdiction to evade limits; coordinated shared function scrutinized as single system | Aggregation; Entrenchment | D/R |
| Persistent function tracked as continuous for expiry, renewal, stop, re-entry, scope and containment; scrutiny not continuing permission; shared-function finding subject to Causation Ladder | Entrenchment; First Principles | D/R; ladder A |

**Observation:** Identity of scrutiny is separate from identity of authorization. **Question:** How does the evaluator distinguish genuine independent redundancy from evasive fragmentation? Keep ladder evidence and individual authorization visible.

### 4.3 — Indirect Authority
| Current function | Foundational origin | Class |
|---|---|---|
| Output operationalized into compulsion (a) or practically equivalent at scale to directive control (b) constitutes indirect authority irrespective of form; examples scoring, routing, recommendations, defaults, infrastructure | Influence; Aggregation; Entrenchment | D/R |
| If neither limb met, influence-bearing may be recorded/monitored; practical force, not label/intent, governs | Influence | R |

**Observation:** A dependency map must distinguish influence, operationalized authority and coordination. The output producer need not issue the final command. **Question:** Preserve the earlier flagged discrepancy concerning Causation Ladder tier application to operationalized compulsion under limb (a); compare SCBP-05 explicitly during separate reconciliation. Do not resolve it by reading all influence as authority.

### 4.4 — Derived Outputs and Laundered Data
| Current function | Foundational origin | Class |
|---|---|---|
| Derived output inherits source authority's purpose/expiry/constraints, auditability, reversibility and downstream duties | Influence; Aggregation; Stopping Mechanisms | R |
| No persistence or authority through transformation, embedding, aggregation, retraining, proxy or transfer; remove/invalidate/reverse on source end unless independently fully reauthorized | Entrenchment; Detection/Rollback | R |
| Receiving person information from nonauthority source counts as collection by receiving authority | Influence | A/R |

**Observation:** Source-to-output lineage is containment, not just data governance. **Question:** How does inherited constraint interact with multiple origins, lawful reauthorization, personal copies and independent preservation of accountability evidence?

### 4.5 — External Systems
| Current function | Foundational origin | Class |
|---|---|---|
| No import/purchase/use external outputs to produce results impermissible directly; systems used for restricted effects included | Aggregation; Influence | D/R |
| Material equivalence plus reliance/incorporation/coordination/benefit/operationalization treated as part of authority; formal independence/jurisdiction no escape | Aggregation; Drift | R |

**Observation:** Moving a component across a contract boundary does not necessarily break the power path. **Question:** Is benefit alone sufficiently distinguished from material/evidenced contribution, and is the Causation Ladder applicable where findings bridge separate systems (5.4)? No grant of authority over vendor/nonadopter.

### 4.6 — Propagation Duty
| Current function | Foundational origin | Class |
|---|---|---|
| Receiving/relying/republishing/caching/transforming/operationalizing outputs carries duties on source expiry, invalidation, correction, reversal | Aggregation; Detection/Rollback | R |
| Notice, purge/correct, certify, preserve auditability, prevent continued reliance; exclusions for journalism, archives, person's own copies | Detection/Rollback; Influence | R/A |

**Observation:** A stop at source may leave downstream consequences alive. Propagation is the output-side counterpart of stop-path testing. **Question:** Can completion be verified through each dependency while preserving archival evidence, personal copies, 2.D.14 and privacy? Distinguish historical use from ongoing operative reliance.

### 4.7 — Proxies
| Current function | Foundational origin | Class |
|---|---|---|
| No statistical, inferred, behavioral, derived or transformed stand-in that reproduces prohibited practical effect including protected characteristics | Drift; Influence; Aggregation | D/R |
| Effect rather than feature identity/intent/form; subject to Causation Ladder | Influence; Drift | R/A |

**Observation:** Proxy is an equivalence finding, not proof from correlation alone. **Question:** What independent causal evidence establishes equivalence at the required tier and prevents wrongly penalizing legitimate variables?

### 4.8 — Interpretation Abuse
| Current function | Foundational origin | Class |
|---|---|---|
| Formal compliance that materially defeats purpose, increases power, weakens stoppability/reversibility/expiry or conceals effects invalid | Drift; Authorization; Structural End Condition | D/R |

**Observation:** An evaluator cannot use the map itself as an escape from binding text. **Question:** How distinguish abuse from a genuine ambiguity without giving interpreters discretion to widen authority (6.1, 7.3)?

**Part IV synthesis:** The existing anti-evasion map is not redundant merely because 4.1 exists. Universal closure gives coverage; the named pathways tell evaluators what to look for. Test each specific protection and its evidence requirements before considering moving or consolidating it. No changes proposed.

## Part V — Verification, Accountability, and Enforcement

### 5.1 — Independent Evaluation
| Current function | Foundational origin | Class |
|---|---|---|
| Independent reviewers can meaningfully evaluate scope, effects, thresholds, dependencies, outputs, reversal/expiry/stops; necessary information, interfaces and behavior accessible | Surface Area; Entrenchment; Activation | D/R |
| Confidentiality/security etc. can modify disclosure form, not minimum auditability; protected access, examiners, redaction/demonstration as necessary without defeating evaluation | Surface Area; Influence | R/A |
| Adopter unavailable evaluation is noncompliance/restriction violation; nonadopter insufficient access supports compliance not demonstrated absent affirmative violation evidence | Structural End Condition; Authorization | R/A |

**Observation:** Public visibility and protected independent access are different views. **Question:** Can external evaluators reproduce a finding without exposing protected individuals or depending solely on operator-selected evidence?

### 5.2 — Burden of Proof and Evidence Integrity
| Current function | Foundational origin | Class |
|---|---|---|
| Adopter proves duties; incomplete/inaccessible/non-reproducible evidence fails proof duty; nonadopter insufficiency not substantive violation absent affirmative evidence | Authorization; Influence; Structural End Condition | R/A |
| Violation finding identifies support; evidence for authorization/renewal/continuation/classification/threshold/compliance reproducible and sufficient; selective/opaque/internal/strategically narrowed evidence invalid | Activation; Surface Area; Drift | R |

**Observation:** Three separate matters: evidence sufficiency, proof-duty compliance, substantive violation. **Question:** Are these statuses distinct throughout Power Evaluation, Witness Report and SCBP-05? How is reproducibility verified for privacy-sensitive or rare events?

### 5.3 — Declared Inputs
| Current function | Foundational origin | Class |
|---|---|---|
| Declare every materially influential decision input/metric/signal/classification under privacy-preserving independent review | Influence; Surface Area; Aggregation | R |
| Adopter unexplained outputs presume undeclared influence; undeclared influence noncompliant; incomplete-input demonstration pauses operation until shown; nonadopter unexplained outcomes compliance not demonstrated absent evidence | Drift; Authorization; Structural End Condition | R/A |
| Metrics describe, never authorize growth | Drift | D |

**Observation:** Compare declared inputs, actual behavior and output conditions; not just declared design. **Question:** What constitutes materially influential and sufficiently explained for probabilistic/machine-learning systems? Does a test method avoid unverifiable demands without weakening duties?

### 5.4 — Outcomes Govern
| Current function | Foundational origin | Class |
|---|---|---|
| Actual effects exceeding permitted scope are growth despite structures/labels/intermediaries/sequences; narrow to authorized scope or stop | Drift; Influence; Stopping Mechanisms | D/R |
| Cross-system expansion finding subject to Causation Ladder | Aggregation; Authorization | A |

**Observation:** Compare actual operational effects to authorized baseline, not aspirational outcomes. **Question:** How is causal contribution evidenced without confusing adverse outcome alone with violation of a specific power?

### 5.5 — Enforcement Without Discretion; Unauthorized Powers
| Current function | Foundational origin | Class |
|---|---|---|
| Adopter met trigger enforced, no convenience/political/usefulness/discretion override; unauthorized power stops, re-entry only | Stopping Mechanisms; Entrenchment | D/R |
| Nonadopter met violation recorded as framework failure; BPF itself executes no enforcement | Structural End Condition | A/R |

**Observation:** Evaluate normative consequence separately from actual executable lawful control (3.C.8). **Question:** Do report/evaluation tools avoid implying an enforcement capability or authority outside adoption?

### 5.6 — Time-Bound Correction
| Current function | Foundational origin | Class |
|---|---|---|
| Defined short windows for corrections, reviews, pauses, contractions, rollbacks, renewal, invalidation, propagation and ending; missed correction deadline ends power, no extension | Identity/Time; Authorization | D/R |
| 3.C.5 minimum if ending itself violates Floor | Compounding | R |

**Observation:** The correction clock cannot be reset by a new plan. **Question:** Are start, deadline, verified completion and failure consequences explicitly represented for each workflow, including 3.C.5 and 3.C.8?

### 5.7 — Bypassed Safeguards
| Current function | Foundational origin | Class |
|---|---|---|
| Bypass/disable/ignore stop, threshold, reporting or audit: critical violation; end implicated power and same authority powers used in bypass; not just repair safeguard | Activation; Aggregation | D/R |

**Observation:** A disabled protective circuit is a structural failure, not just one faulty component. **Question:** What evidence distinguishes actual bypass from a missing verification or accidental defect that triggers other stop/correction rules? Do not dilute immediate protective response pending fault attribution.

**Part V synthesis:** This part is the verification and consequence backbone. Evaluation must distinguish insufficient evidence, established violation, normative response, actual execution, and unresolved state. Avoid turning a Power Evaluation score into a substitute for these distinctions.

## Part VI — Governance of the Core Requirements

### 6.1 — Structural Closure
| Current function | Foundational origin | Class |
|---|---|---|
| No implied new authorities/mechanisms/processes; interpretation clarifies, cannot create new structure; silence not permission | Structural End Condition; Terminal Boundary | D |
| Part VII equally binding; guidance cannot narrow/waive/reinterpret | Structural End Condition | R/A |

**Observation:** Architectural maps must remain explanatory, not silently create rules or permit omitted duties. **Question:** Are all normative provisions clearly distinguished from examples and maps?

### 6.2 — Conflict Resolution
| Current function | Foundational origin | Class |
|---|---|---|
| Favor reversibility, harm prevention, structural humility; continuity yields to interruption | Compounding; Structural End Condition | D/R |

**Observation:** General rule must be read with Floor precedence and explicit protective minimum; not a generic balancing authorization. **Question:** Are collisions between protected conditions and operating limits mapped without inventing a new hierarchy?

### 6.3 — Anti-Weaponization
| Current function | Foundational origin | Class |
|---|---|---|
| No interpretation justifying protected-against harm, enlargement or irreversibility; misuse invalid | Structural End Condition | D |
| Authority or party with commercial interest cannot use restrictions to obstruct protection of others | Compounding; Influence | R/A |

**Observation:** Anti-evasion protects against power hiding behind apparent compliance, including using protections as leverage. **Question:** Is this read consistently with genuine individual challenges, stop signals and evidence protections?

### 6.4 — Periodic Re-entry
| Current function | Foundational origin | Class |
|---|---|---|
| Requirements themselves reviewed under own principles at least every ten years; no authority through familiarity/reference | Structural End Condition | D; interval A |

**Observation:** Framework self-application is intentional; periodic review isn't automatic reauthorization. **Question:** Who lawfully decides continued application, what happens if review not completed, and why ten years? Respect project's limited scope.

### 6.5 — Canonical Integrity
| Current function | Foundational origin | Class |
|---|---|---|
| Public crypto hash registry for canonical artifacts; modification means publication, version and updated registry; mismatch not official; no silent replacement, superseded versions archived | Surface Area; Influence; Structural End Condition | R/A |

**Observation:** Configuration control: helps a reader identify exactly which version underlies an evaluation. Hash integrity does not prove requirement quality. **Question:** What artifacts are canonical, where does the registry authority come from, and how does a reader check version/history without confusion?

### 6.6 — No Silent Weakening
| Current function | Foundational origin | Class |
|---|---|---|
| Independent pre-effective check of every prior protection at equal/greater strength unless deliberately changed; deliberate weakening separately described with reasons, reviewed and adopted through edition process | Structural End Condition; Drift | R/A |
| Publish check of all relied-on docs/references, no silent creation/widening/concentration, stop paths/conditions equal or stronger in transition, renewal/ending/remedy/independent review protection | Stopping Mechanisms; Activation; Entrenchment | R/A |
| Guidance/forms no authority or weakening; failed edition not effective; drafter cannot independently certify | Structural End Condition; Entrenchment | R |

**Observation:** This is the project's own configuration-change and protection-regression check. The reverse map is only preparatory; not sufficient to certify a redesign. **Question:** What evidence and atomic protection inventory establish equal-or-greater effective coverage, including combinations and transition? Who independently checks it? Preserve wording and all versions until assessment is complete.

**Part VI synthesis:** An architectural assessment must treat governance of the requirements as part of the design. The BPF already contains substantial quality-management concepts; changing document structure without a complete trace/coverage check would contradict that approach.

## Part VII — Binding Operational Requirements

### 7.1 — Adoption, Transition, and Withdrawal
#### A — Coverage and existing powers
| Current function | Foundational origin | Class |
|---|---|---|
| Adoption covers all powers and controlled entities; moving power to nonadopter does not remove obligations | Aggregation; Entrenchment | R |
| Existing powers authorized within 12 months, or independent approved schedule at most 3 years with force/confinement first 12 months, highest-risk next; Floors, stops and term limits during transition; missed schedule expires | Structural End Condition; Stopping Mechanisms | A/T (transition schedule versus ordinary prior authorization) |
| Withdrawal recorded, effective after 12 months; pending stops/findings/obligations survive | Entrenchment; Influence | R/A |

#### B — Editions and transition
| Current function | Foundational origin | Class |
|---|---|---|
| Adopt latest effective 6.6 edition with version identifier; later edition not automatically adopted as whole; each authorization/renewal/re-entry uses latest effective at decision | Structural End Condition; Surface Area | R/A |
| Duties not belonging to one power follow latest edition under which any power authorized | Aggregation; Structural End Condition | A |
| No timing/longer-term evasion; renewal after later edition submitted for check before effective date capped at 2 years after effect | Entrenchment; Drift | R/A |
| Strengthened/new Floor protections apply immediately at effectiveness under 2.1; procedures transition at next authorization | Compounding; Structural End Condition | R/A |

**Observation:** Version applicability is a state model, not simply a document version attached to an institution. **Question:** How do adoption transition, latest effective edition and per-power authorizations coexist with 5.5? Is the immediate Floor boundary distinguishable from adoption-specific enforcement and procedure? Map timing precisely before any editing.

### 7.2 — Term Limits
| Current function | Foundational origin | Class |
|---|---|---|
| Universal maximum ten years; two years for force/confinement, irreversible/hard-to-reverse effects, broad reach, new/untested or significant uncertainty (first grant new except minor) | Surface Area; Influence; Compounding | D/R; numeric ceilings and classes A |
| Independent public reasons against each condition; unclear defaults to two except demonstrated minor; reassess material evidence before operation continues, shorten from current term start | Influence; Authorization; Drift | R/A |
| Other powers five years unless second independent confirmation of longer no-greater-risk within ten; minor five including first prevails over two; emergency 1.6 | Surface Area; Tolerances | A/T |
| Shorten anytime; no extension midterm; renewal no earlier than six months before expiry, new term begins when old ends; start review early | First Principles; Entrenchment | D/R; six-month timing A |

**Observation:** Time limits are conditional on attributes, not a uniform institution term. **Question:** Align structural size, harm, uncertainty and minor relief; how is hard-to-reverse capability compatible with 3.D.2's preemption? Trace reasons for numeric limits; check overlap with 3.A.2 rotation and 7.1.

### 7.3 — Interpretation Log
| Current function | Foundational origin | Class |
|---|---|---|
| Public audit log of scope/threshold interpretations; widening scope/reducing stops only after independent review | Surface Area; Drift; Authorization | R/A |

**Observation:** Interpretation history is configuration evidence, not permission to expand. **Question:** Possible interface ambiguity: independent review alone versus requirements for new authorization/re-entry (3.B.1, 3.A.5, 6.1). Verify that no reader can treat this as a weaker alternative route.

### 7.4 — Public Ledger, Surface Map, Threshold Registry, and Failure Record
| Current function | Foundational origin | Class |
|---|---|---|
| Periodic plain-language public expenditures/resources/renewals/stops/dependencies | Surface Area; Drift | R |
| Operational surface map across 3.B.1 dimensions; threshold registry with all 3.A.5 fields/change history; known failure-mode register periodically reviewed | Surface Area; Stopping Harm Foundations; Detection/Rollback | R/A |
| Failure documentation does not permit continuation | Detection/Rollback | D |

**Observation:** The BPF already requires maps and registers *for each authority's operation*. These are not identical to a map of the BPF requirements themselves. **Question:** Are these record specifications aligned with Power Evaluation and SCBP-05 without duplicate manual entry? Can a reader traverse from one power to its limits, evidence, test results and dependencies?

### 7.5 — Public Stop-Signal Record
| Current function | Foundational origin | Class |
|---|---|---|
| Categories, counts, independent check results and disposition anonymously public; authority cannot control/edit/delete | Activation; Influence; Identity/Time | R |
| Pattern-review finding basis, evidence, limits and outcome published without identifying information | Activation; Compounding | R |
| Report count distinct from independently verified source count and eligible petition participants | Activation; Authorization | A/R |

**Observation:** Public witness evidence and private identity verification are separate. **Question:** Can source protection coexist with independent reproducibility, correction of erroneous entries, and contextual information sufficient to count related reports without overclaiming corroboration?

### 7.6 — Deletion Record
| Current function | Foundational origin | Class |
|---|---|---|
| Record category, incident/case, when, how, and all copies/backups/derived outputs/contractors/partners covered | Influence; Aggregation; Detection/Rollback | R |
| No personal info in deletion log; independent audit; confirmation on request | Influence; Surface Area | R/A |
| Unconfirmed deletion treated as retention | Influence; Authorization | R |

**Observation:** Destruction and evidence of destruction are not mutually exclusive. **Question:** Can incident linkage itself identify a person? How does 3.A.4 scheduled recording provide equivalent verification of actual deletion, especially downstream?

### 7.7 — Renewal Warning Signs
| Current function | Foundational origin | Class |
|---|---|---|
| Expanded independent renewal review for falling stop signals amid activity growth, faster approvals without more evidence, reduced auditor participation, concentrated interpretation or increased nonparticipant exposure | Drift; Activation; Compounding; Surface Area | R |

**Observation:** Warning indicators trigger scrutiny rather than automatically prove misconduct; 3.B.8 and stop conditions can require earlier action. **Question:** Baselines and definitions for comparison; distinguish genuine improvement from suppression, concentration and loss of coverage. A warning does not defer any required stop.

## Closing (non-binding)

The closing statement returns to the founding goals of small power, stoppable harm, correctable mistakes and no promise of permanence. It is a direct conceptual alignment with Reasoning's closing boundaries, not an independent permission to operate, amend or abandon binding protections.

## Cross-cutting assessment — what the map revealed

This is a **preliminary architectural assessment**, not a final design decision or claim that protections have all been independently verified.

### Candidate architectural views (not proposed new normative documents)

| View | What it lets a human see | Existing examples |
|---|---|---|
| Foundational forward/reverse trace | Why each requirement exists and where each principle is addressed | Reasoning ↔ SCBP-04; 6.6 |
| Authority/functions | Who exercises, authorizes, audits, checks, stops, reviews and remedies; their actual lawful authority | 3.A.2–3.A.3, 5.5 |
| Individual power/surface | Function and grant; six dimensions, independent stop and term | 3.A.1, 3.B.1, 7.4 |
| Dependency and independence | Control, funding, appointment, data, shared resources, cooperation, coordination, propagated effects and common-cause failure | 3.B.2–4, 3.B.6–8, 4.1–7 |
| Harm and exposure | Pathways, affected people/living systems, omission, cumulative and combined harm, uncertainty and classification | 3.A.5–6, 3.A.11–12 |
| Threshold/trigger/protection | Observable limit, data, verification, timing, automatic stop, signal, backup and fail-safe | 3.A.5, 3.A.7, 3.C.1–8, 7.4 |
| Lifecycle/state transitions | Authorization/eligibility, operation, pause, stop, expiry, correction, renewal, re-entry, actual cessation and transfer | 3.A.4, 3.A.9, Parts III-C/E and 5.6 |
| Protected conditions and continuity | What the Floors protect, hazard isolation and minimum lawful protective function distinct from original power | 2.1, 3.A.9, 3.C.5, 3.E.7 |
| Remedy and recovery | Independent remedy access, assurance, rollback, recurrence, downstream effect correction, restoration evidence | 3.A.10, Part III-D, 4.6 |
| Information classification and lifecycle | Purpose, source, access, retention/deletion, status, evidence, accountability, protected copies and derivative propagation | 2.D.12–14, 4.4–6, 7.5–6 |
| Anti-evasion | Universal closure and specific pathways or mechanisms for circumvention; evidence and applicability of Causation Ladder | Part IV, 5.4, SCBP-04-Anti-Evasion-Map |
| Evidence and evaluation | Burden, independence, valid evidence, findings, required action and verified actual state; adoption scope | 5.1–7, 3.C.8 |
| Configuration and protection coverage | Canonical versions, change rules, editions, references, transitions and equal-strength protection check | 6.1–6.6, 7.1, 7.3 |

The proposed views overlap intentionally: a specific protective condition may appear in several views, but maps should link to one unchanged binding requirement. This is not a recommendation to create thirteen files. A single navigable map collection, as previously suggested by the author, is a candidate to discuss.

### Highest-priority open assessments
1. **Classification:** Separate who holds authority, the individual power and its structural dimensions, the capability for harm, and resulting protective/administrative obligations. 3.A.4 combines several; 3.A.10 and 7.2 layer additional decisions. Do not infer low harm from small power or vice versa.
2. **Substantive relief vs simplified evidence:** Combined authorization, caps, rehearsal and term relief are more than shorter forms. Compare every one against foundational containment and the unchanged stop-test duties.
3. **Independence and dependencies:** A common assessment of material control pathways, shared infrastructure and failover could reduce repeated evaluation without suppressing rule-specific conditions.
4. **Trigger and evidence interfaces:** Severity is not trigger verification; reports are not independently confirmed facts; lack of evidence is not affirmative violation evidence for nonadopters; required cessation is not actual cessation. Preserve all distinctions.
5. **Causation Ladder:** Carry forward the earlier unresolved limb-(a) minimum-tier discrepancy; independently crosswalk SCBP-04/SCBP-05 before trusting a unified authority classification.
6. **Lifecycle conflicts:** Map 3.C.5 essential minimum and active protective incident response, 3.A.9 readiness, 3.C.8 control failures, 5.6 missed deadlines, expiry and 7.1 transition side by side. Do not treat a lack of lawful capability as permission; record unresolved Floor risks.
7. **Interpretation and growth:** Confirm 7.3 independent review is not an alternative to new authorization/re-entry; trace exact requirements before resolving any possible tension.
8. **Long-term protection:** Separate protective designation from the authorized power enforcing it and obligations/entitlements that survive. Check 2.D.7, 3.A.8, 3.E.7 and 7.2.
9. **Numerical thresholds and time windows:** Capture rationales, boundary conditions, authority setting them, interaction and failure behavior; no arbitrary adjustment.
10. **Usability and evidence:** Test whether affected persons and human evaluators can navigate requirements and records, understand protections and determine next action without specialist dependence. Reconcile form fields with binding rules; preserve simpler execution and necessary rigor.
11. **Protection integrity:** Inventory the atomic protections and build a reverse definition-to-use crosswalk, rule-to-rule dependency and stop/test coverage checks before moving any requirement. Use the companion foundational map alongside this consolidated reverse map. No 6.6 independent certification has been performed.

### Where we stand

This consolidated reference includes all 101 numbered requirements in the original order, plus Force and Status, Interpretation, 42 defined terms and the Causation Ladder, and the closing boundary. It retains the previously completed foundational map as a separate forward-direction reference. The two together support traceability; neither establishes independently certified equivalent protection for any proposed new edition.

The working assessment remains that the main problem is insufficient visibility of the architecture, alongside genuine unresolved issues (especially classification and conditional procedural relief), rather than an established failure of protective coverage. Strong traceability to Reasoning does not itself prove correctness, completeness, practicality or consistent implementation. The next step is to inspect architecture views and dependencies before choosing any reorder, simplification or redesign. No requirements have been rewritten; no repository has been changed.

## Carry-forward questions from the foundational map

These are retained from the companion forward map so that earlier questions are not lost during consolidation. Its locator references refer to the original foundational map; they are not new SCBP-04 rule numbers. These are questions to investigate, not established defects. The corresponding section locators provide the original context. They may be answered by current text, testing, the author's intent, or later design analysis. No remedy is prescribed here.

| ID | Map locator(s) | Question to carry forward |
|---|---|---|
| Q01 | 4.05 | Is the founding principle of shallow layering and avoiding systemic collapse fully and explicitly covered by redundancy, aggregation and stoppability rules? |
| Q02 | 5.02–5.05 | Can scarcity, simultaneous structures, domains and interfaces be measured consistently? Does the wording preserve the default of non-cooperation and balance scarcity against independent redundancy without entrenchment or excess administration? |
| Q03 | 5.01, 6.05 | How does the controlled process for re-entry when loosening limits relate to fixed tolerances? Is minor-power relief from numeric resource caps adequately justified and bounded? |
| Q04 | 6.02, 10.06, 14.03 | Does the practical complexity of rules, records, detection, reporting, stop activation and recovery create avoidable dependence on specialists? Are detailed engineering assessments compatible with simple, coarse and usable activation? |
| Q05 | 6.10, 9.06 | Is familiarity/normalization adequately treated as a warning sign, not merely prohibited as justification for expansion? Does absence of failure ever substitute for evidence of safety? |
| Q06 | 8.01–8.04, 9.09 | Can evaluators reliably distinguish ordinary influence from indirect authority? Is the original treatment of information asymmetry as reach sufficiently explicit? Preserve Causation Ladder distinctions and evidentiary limits. |
| Q07 | 8.07, 9.01, 9.13 | How do necessity, replaceability, self-entrenchment and dependencies fit together? Do narrowing, division and transferability preserve the original protective intent of removal? |
| Q08 | 9.07, 12.04 | Are monitoring, independent enforcement, stop holders, substitutes and shared dependencies adequately separated? Does permitted self-monitoring preserve external control? |
| Q09 | 9.08, 9.16, 15.12 | Is inaction clearly recognized as legitimate, while required protective functions remain deliverable? How do explicit relief provisions and defined protective conditions relate to non-negotiable limits? |
| Q10 | 11.01–11.03 | Can combined harms across powers and jurisdictions be evaluated without excessive administration, while local cessation remains sufficiently effective? How can common harm pathways be recorded without granting new authority? |
| Q11 | 11.05–11.08 | Are stricter non-participant and ecological protections consistently operational? What is the relationship between the original no-trading principle and the narrowly defined emergency allocation provision in §3.A.12? |
| Q12 | 12.13–12.14 | Does the distinction between repeated reports and previously checked unfounded facts preserve both accessible reporting and protection against evasion/weaponization? Are accountability and witness privacy achieved without making public persuasion a prerequisite? |
| Q13 | 13.04, 14.03 | Are local, immediate, simple, rehearsed correction paths as explicit and verifiable as tested stop and exit paths? |
| Q14 | 13.05, 14.01, 14.08 | Can downstream cessation, rollback, isolation and remedy be independently verified without disproportionate complexity? |
| Q15 | 16.01–16.06 | Is the consequence of a missed §6.4 review explicit enough? Does the current distinction between clarification and prohibited reinterpretation faithfully preserve the founding boundary, without weakening the Floors? |
| Q16 | All sections | Are similar requirements duplicated unnecessarily or legitimately providing distinct protective coverage? Trace trigger, holder, timing, consequence, downstream effects and verification before considering consolidation. |
| Q17 | All sections | Which current requirements represent direct founding concepts, derived protections, new normative commitments or operational necessities? The reverse map must establish purpose and rationale rather than automatically reject additions. |
| Q18 | All sections | How easily can affected people, witnesses, evaluators, operators and maintainers use this framework consistently? Test tasks with actual users; distinguish complexity of architecture from complexity of interaction. |

**Resolved author clarification (not an outstanding question):** section 7's planned-action distinction, recorded in Author clarifications and working decisions. Its application to concrete cases may still be checked during verification, but the author has explained the intended meaning.

## Earlier engineering-method context (from the foundational map)

- NASA systems engineering: functional decomposition, interfaces, requirements traceability and independent verification ([Logical Decomposition](https://www.nasa.gov/reference/4-3-logical-decomposition/), [Requirements Management](https://www.nasa.gov/reference/6-2-requirements-management/)).
- Nuclear safety: independent layers, common-cause failures and safe shutdown with continuing essential protective functions ([IAEA defense in depth](https://nucleus.iaea.org/sites/nss-oui/Published%20Chunks/m_daad92bb-3bb0-4445-a6ec-a287e55e9664/c_3284fa2e-9ff5-4e6e-8023-7c338ffc0850__10_0.Html)). SCBP-05 already draws explicitly on this analogy.
- Chemical process safety: harm pathways, preventive and mitigation barriers; HAZOP, fault-tree and failure-mode analysis ([HSE major hazards regulatory model](https://www.hse.gov.uk/regulating-major-hazards/assets/docs/major-hazards-regulatory-model.pdf), [OSHA process safety management](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.119)).
- Electrical protection: selective isolation and overlapping zones; a small circuit can start a major fire ([DOE electrical science handbook, vol. 4](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1011-92_VOL4.pdf)).
- Shipbuilding: subdivision, resistance to progressive flooding and damage control ([IMO explanatory notes to SOLAS subdivision and damage stability](https://wwwcdn.imo.org/localresources/en/KnowledgeCentre/IndexofIMOResolutions/MSCResolutions/MSC.429%2898%29.pdf)).
- STPA: control relationships, feedback and unsafe interactions even where components work as designed ([MIT STPA Handbook](https://psas.mit.edu/get_file1.php?name=STPA_Handbook.pdf)).
- Quality management and human factors: evidence-based processes, corrective verification, task analysis, human-system interfaces and user testing ([ISO quality management principles](https://www.iso.org/quality-management/principles), [NRC NUREG-0711 rev. 3](https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/human-factors-engineering-program-review-model-nureg-0711/r3)).

These methods are analogies and techniques for analysis, not imported regulatory standards. Trade-offs remain: redundancy can create administrative complexity; selective local interruption cannot ignore combined harm; a necessary function may need independent continuity but not the original harmful authority; a rights/Floor violation cannot be optimized away; social institutions may deliberately evade protections.

## Document status

This document is a discussion reference only. The two directional maps and the candidate views provide a basis for the next assessment. No requirement, form, repository, existing map, or canonical artifact was modified; no decision to reorganize or rename a repository file is made here.
