# BPF Foundational Map
**BPF Reasoning → SCBP-04 Core Requirements**

*Working architectural reference · Preliminary forward trace · 2026-12-28 · Non-binding · No change to any requirement or repository.*

## Purpose and reading instructions

Preserve the protective capability of BPF while making it easier to understand, apply, verify and maintain. This reference follows the original order of BPF Reasoning, not the current numbering of SCBP-04. If a rule moves in a future edition, its originating concept should remain identifiable here.

This is a map of the framework, not a new constitution, evaluation form, government design, or determination of conformance. The concept summaries below are paraphrases of the founding text. Rule references identify primary or related coverage, **not proof of complete equivalence**. An explicit “check” denotes a question about the correspondence, not a finding of violation or a recommendation to weaken or add a rule. A row's map locator is only a reading aid; it is not a rule number. The map never overrides the source texts.

### Baseline

| Source | Baseline used |
|---|---|
| [BPF Reasoning — Keeping Power Small](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/3-Understand-the-Framework/BPF-Reasoning.md) | Founding text, non-binding; Git blob SHA `10de486866ae8f12a868dda18f082701bcf36afa` |
| [SCBP-04 Core Requirements](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-04-Core-Requirements.md) | v1.0.2, 2026-12-26 development proposal; Git blob SHA `668d93fce9d07b8bfc7d5aad74afe88f7c99faea`. Working draft, not in effect or adopted. |
| [SCBP-04 Anti-Evasion Map](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-04-Anti-Evasion-Map.md) | Existing non-binding reading aid; Git blob SHA `4441d9efa29326e5a8ebd16fa5ecfc15e18ba90a`. |
| [SCBP-05 Testing Protocol](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-05-Testing-Protocol.md) | v1.0.2, proposed guidance; Git blob SHA `2abd2c9f12f71b904cc9558ec16a6fb45bfe9f9a`. |
| [Authority Surface Mapping Guide](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/05-Reference/01-Analytical-Standards/Authority-Surface-Mapping-Guide.md) | Existing guidance for the per-power surface map required by SCBP-04 §7.4. |
| User-provided early master and Civilization Stack context | SCBP-00-MASTER-v1_2(1).txt (orientation and foundational theory), the Civilization Stack repository screenshot, and 03-Economy-DRAFT.md (purpose, scope and relationship to BPF). Context only; no historical revision audit performed. |

GitHub links point to the repository paths; the recorded blob SHAs identify the specific content read. This map does not certify any edition under SCBP-04 §6.6.

## Contents

- [Working objective and scope](#working-objective-and-scope)
- [Part One — Keeping Power Small](#part-one--keeping-power-small)
- [Part Two — Stopping Harm](#part-two--stopping-harm)
- [Part Three — Fixing Mistakes](#part-three--fixing-mistakes)
- [Closing boundaries](#closing-boundaries)
- [Architectural observations](#architectural-observations)
- [Clarifications and decisions](#clarifications-and-decisions)
- [Outstanding assessment questions](#outstanding-assessment-questions)
- [Next step — reverse map](#next-step--reverse-map)

## Working objective and scope

The three founding objectives are explicitly restated by §1.1: keep power small enough to stop; keep harm interruptible before permanent damage; keep mistakes correctable before irreversibility. The founding text is the anchor, while SCBP-04 contains the current proposed requirements.

The user's personal ethical summary, distinct from the formal requirements, is:

1. The only person you have authority over is you. Keep it that way.
2. Contribute to the wellbeing of the planet and its inhabitants.
3. Do not cause harm and only take what you need.

The extensive safeguards are intended to make those underlying aims resilient against abuse, fallibility, accumulated power and unintended harm. Complexity is not inherently a defect. The test is whether it is necessary, intelligible, maintainable and usable.

BPF is a constraint framework, not a blueprint for new government or a full civilizational design. The Civilization Stack's other domains explore systems operating within its constraints. The Economy draft, for example, explicitly hands diagnosis of existing institutions to BPF and develops economic design within those limits. BPF does not itself grant enforcement power. For a non-adopting authority, evaluations produce diagnostic findings, not compulsory stops or remedies imposed by BPF.

The present exercise is a forward map from founding concepts to the current draft. It is not exhaustive proof of coverage, a historical lineage audit, a full reverse map, a usability test, or evidence that a real authority conforms.

# Part One — Keeping Power Small

## 1. Definitions and First Principles

| Locator | Originating concept (in order) | SCBP-04 primary or related coverage |
|---|---|---|
| 1.01 | Power tends to expand; structural safety does not depend on vigilance or virtue. | 1.1, 1.2 |
| 1.02 | Identify power by its capacity to compel, allocate, restrict or bind, not identity, intentions or legitimacy. | Definitions (Authority, Power), 1.3 |
| 1.03 | Limit the surface area of power; growth in any dimension is growth. | 3.B.1 |
| 1.04 | Prefer the smallest capable unit; smaller units are easier to contain and stop. | 3.A.1, 3.B.2 |
| 1.05 | Power is temporary; expiration ordinary; continuation and renewal affirmative. | 3.E.1, 3.E.2, 3.E.4, 7.2 |

**Observation:** The original five dimensions acquired a sixth, intensity (force, enforcement and resources). Smallest-capable-unit reasoning developed into independent evidence about feasible alternatives, replacement and redundancy. A broad founding notion of power developed into distinct definitions of authority, power, institution and operation. These are developments to trace, not presumptive defects.

## 2. Surface Area: Duration, Scope, Reach, Speed, Opacity

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 2.01 | Duration is capped by default. | 3.B.1, 3.E.1, 7.2 |
| 2.02 | Scope is narrow; adjacent problems, convenience and efficiency do not enlarge it. | 3.A.1, 3.B.1 |
| 2.03 | Reach is bounded; new populations, territories and systems require new authorization. | 3.B.1 |
| 2.04 | Speed reduces opportunities to interrupt; faster power requires additional stopping points. | 3.B.1, 3.A.7, 3.C.1 |
| 2.05 | Opacity is minimized; existence, location and limits remain knowable without exposing sensitive details unnecessarily. | 3.B.9, 7.4, 2.C.1 |
| 2.06 | No power defines its own size; ambiguity favors the smaller interpretation. | 1.5, 3.A.2, 3.B.8 |

**Observation:** §3.C.1 expressly requires more stop paths when speed increases. This safeguard would be missed if the map pointed only to the general six-dimension rule. Distinguish the boundary of the power from who sets or changes that boundary. Intensity is a later addition, not one of the original five.

## 3. Aggregation, Delegation, Automation, Expertise

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 3.01 | Combining small powers can create a larger structure; reject aggregation that reduces stoppability. | 3.B.3, 4.2 |
| 3.02 | Delegation does not remove responsibility or the chain of stoppability. | 4.1, 4.5, 3.C.1, 3.C.8 |
| 3.03 | Automation does not exempt power; speed and scope remain bounded. | 1.3, 3.B.1, 3.C.1 |
| 3.04 | Expertise informs action but does not enlarge authority. | 1.4 |
| 3.05 | Past use and precedent do not justify continued or expanded authority. | 1.4, 3.E.2 |
| 3.06 | Emergency framing does not enlarge power or waive existing limits. | 1.6 |

**Observation:** Current requirements separately authorize combined and constituent powers, preserve local stops, follow responsibility through vendors and systems, set explicit emergency expiration and continuation limits, and permit independently stoppable, voluntarily terminable mutual aid. Containment of aggregation and anti-evasion overlap, but a dangerous concentration can arise without intent to evade. This supports a relationship/dependency view.

## 4. Stopping Mechanisms

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 4.01 | Build external, non-negotiable stopping mechanisms into the original design. | 3.A.7, 3.C.1 |
| 4.02 | Defined factual triggers activate stops without consensus, blame or proof of completed harm. | 3.C.2, 3.C.3 |
| 4.03 | Stopped power retains no residual authority; restart requires re-entry. | 3.C.2, 3.C.8, 3.E.6, Definitions (Re-entry) |
| 4.04 | Growth beyond bounds is malfunction; contract or terminate rather than normalize. | 3.B.1, 3.D.4 |
| 4.05 | Layer power shallowly so failure of one layer cannot produce systemic collapse. | 3.B.2, 3.B.3, 3.C.1 — related coverage; check explicit shallow-layering principle. |

**Observation:** Automatic stop on a crossed threshold (§3.C.2) and human stop signal (§3.C.3) are separate activation paths. A signal reporting a defined trigger immediately pauses; an uncovered serious-harm pathway uses an independent, time-limited check, with fallback and earlier protection when delay would make harm irreversible. Do not conflate pause, stop and re-entry, or omit §3.C.5's defined safe-shutdown arrangements. Current safeguards include tested maximum time to cessation, independent stop holders, shared-dependency failure testing, downstream cessation verification and substitute readiness. A protective system's own capability can be assessed separately from its suitability to the specific power.

## 5. Tolerances and Scarcity

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 5.01 | Predetermined tolerances do not adjust to performance or perceived necessity. | 1.4, 3.B.1, 3.A.5, 3.B.5 |
| 5.02 | Apply conservative scarcity limits to structures and direct interactions. | 3.B.4 — check simultaneous, cross-domain coverage and evaluability. |
| 5.03 | Prefer independent parallel capacity to concentration or shared control. | 3.B.2 |
| 5.04 | Coordination is itself a source of power; restrict coordination that impairs independent stoppability. | 3.B.3 |
| 5.05 | Minimize interfaces; explicit and narrow cooperation, biased toward refusal. | 3.B.4 — check original non-cooperation default. |
| 5.06 | Authority does not inherit permission across contexts. | 3.A.1, 3.B.1 |

**Observation:** Scarcity and redundancy must work together: too few structures can concentrate power, too many can proliferate it. §3.B.4 prohibits scarcity from entrenching incumbents or preventing replacement. The original fixed-tolerance principle now has formal re-entry rules for loosening limits. That evolution is not yet assessed as either strengthening or weakening. Power, authority and wider-system levels have different constraints.

## 6. Drift and Compliance

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 6.01 | Measurement and improved performance do not authorize expansion. | 1.4 |
| 6.02 | Compliance simplicity limits dependency and concealment. | 1.7, 2.C.2, 3.B.9 |
| 6.03 | Consensus, shared goals and alignment do not alter limits. | 1.4 |
| 6.04 | Power does not manage dissent. | 2.D.9 |
| 6.05 | Cap resources numerically and shed excess or end power. | 3.B.5, 3.A.4 (defined relief) |
| 6.06 | Definitions are fixed; changed assumptions end power rather than stretch its mandate. | 3.E.4 |
| 6.07 | Renaming and reinterpretation do not enlarge limits. | 1.3, 4.8 |
| 6.08 | Feedback informs but does not authorize self-adjustment of boundaries. | 3.B.8 |
| 6.09 | Ownership or legal form does not legitimize expansion. | Definitions (Authority), 1.3 |
| 6.10 | Cultural acceptance and familiarity do not establish safety. | 1.4 — check explicit familiarity-as-warning function. |
| 6.11 | Dormant authority is ended rather than stored. | 3.E.4 |
| 6.12 | Correct size must not require continual special effort. | 1.2 |
| 6.13 | A defective structure is redesigned, narrowed or dismantled, not maintained by heroic effort. | 1.2, 3.D.4 |

**Observation:** Baselines, cumulative indicators (§3.A.6), independent drift review (§3.B.8), renewal review (§3.E.2) and warning signs (§7.7) make drift observable. Containment, monitoring and enforcement have distinct functions. A circuit breaker should not rely on perpetual human observation to remain protective. The current resource-cap relief for demonstrated minor powers deserves traceability review; minor status does not waive the Floors or stop paths.

## 7. Authorization, Refusal, and Trust

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 7.01 | Good intentions are not a stabilizing factor. | 1.4 |
| 7.02 | Narrow authorization, discretion bounded by prohibitions; no self-widening. | 3.A.1, 3.A.2 |
| 7.03 | Refusal, stopping and non-action are ordinary; safe design should not depend on unplanned actions. | 2.C.2, 2.C.3, 3.B.4, 1.2 |
| 7.04 | The stopping party must not bear costs or penalties for activating protection. | 2.C.2, 3.C.6 |
| 7.05 | Short escalation paths; delay is expansion. | 3.C.3, 3.D.4, 5.6 |
| 7.06 | Ambiguity contracts power; material ambiguity can require pause. | 1.5 |
| 7.07 | Training is not a substitute for structural limits. | 1.2 |
| 7.08 | Trust, reputation and track record do not enlarge power. | 1.2, 1.4 |

**Observation:** Permission to operate is not permission to set operating limits. Distinguish operating, authorizing, evaluating and stopping functions without designing new institutions. Costless refusal developed into Economic, Agency and Human Rights Floor protections, including the practical usability of challenge and exit.

**Author's clarification:** The founding statement “Power that requires action to remain safe is oversized” refers to unplanned responses needed to compensate for a defect that should have been addressed in the original architecture. Firefighting and medical care are planned actions that constitute the nature of those functions. The previously flagged interpretive question is resolved; this is not a textual amendment.

## 8. Influence, Information, and Necessity

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 8.01 | Influence becomes authority where its practical effect is equivalent to directive control. | Definitions (Authority, Operationalized into compulsion), 4.3 |
| 8.02 | Financial incentives that materially constrain choice are power. | Definitions (Authority, Material cost), 4.3, 2.B.3 |
| 8.03 | Contracts, mandates and legal form do not override function. | Definitions, 1.3, 4.1 |
| 8.04 | Information control is power; information asymmetry is treated as reach. | Definitions (Authority), 4.3, 2.D.12–14 — check explicit link to reach. |
| 8.05 | When founding conditions collapse, the power ends rather than reinterprets. | 3.E.4 |
| 8.06 | Avoid single points of moral decision. | 1.2 |
| 8.07 | Indispensable functions require decomposition, independent capacity and replaceability. | 3.B.2, 3.B.7 |
| 8.08 | Failure is not corrected through enlargement. | 3.D.4 |
| 8.09 | Records and institutional memory do not extend authority. | 1.4 |
| 8.10 | Increasing uncertainty requires contraction, not consolidation. | 1.5 |
| 8.11 | Persistent problems do not confer permanent power. | 3.E.1–3.E.3, 7.2 |

**Observation:** Ordinary advice that can be disregarded without material cost differs from influence operationalized into compulsion or equivalent to directive control. The current distinction must remain evaluable, including the evidentiary safeguards in the Causation Ladder. A city may permanently need water, without needing one provider to hold permanent authority. Map purpose/function separately from the power and its holder; map necessity, dependency and replaceability together.

## 9. Entrenchment, Continuity, and Soft Power

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 9.01 | Power must not create its own necessity. | 3.B.7, 3.E.3 |
| 9.02 | The problem description is narrow and fixed. | 3.E.4 |
| 9.03 | Guardianship and representation do not enlarge scope or duration. | 1.4 |
| 9.04 | Persistence does not justify continuation. | 3.E.1–3.E.3 |
| 9.05 | Transition planning does not preserve authority. | 3.A.9, 3.E.6 |
| 9.06 | Survival without failure does not raise tolerance. | 1.4, 3.E.2 |
| 9.07 | Boundary enforcement is external; monitoring does not direct or enlarge power. | 3.B.8 |
| 9.08 | Limits are not negotiable. | 1.4, 5.5, 6.1 |
| 9.09 | Soft power remains subject to containment when equivalent to directive control. | Definitions, 4.3 |
| 9.10 | Termination follows structural mismatch, not persuasion or moral verdict. | 3.D.4, 3.E.4, 5.5 |
| 9.11 | Reinstatement is not presumed. | 3.E.6 |
| 9.12 | Name, personnel or identity do not preserve authority. | 1.3, 4.2 |
| 9.13 | Interdependence must not make removal impractical. | 3.B.2, 3.B.6, 3.B.7 |
| 9.14 | Long commitments are short and revisable in segments; future generations must not be irreversibly bound. | 2.D.7, 3.A.8 |
| 9.15 | Larger powers elsewhere do not justify local growth. | 1.4 |
| 9.16 | Inaction is acceptable; not every condition requires intervention. | 3.A.1, 3.E.6 — partial coverage. |
| 9.17 | Uncertainty favors early restraint and contraction. | 1.5, 3.C.3 |

**Observation:** Self-entrenchment can become a feedback loop: power creates dependencies that justify its continuation. Current wording allows narrowing, division or making a power transferable as structural responses; original wording emphasizes removal. Self-monitoring is now expressly allowed for information, not enforcement or boundary adjustment. Long-term commitments developed into rules for contracts, infrastructure, pensions and future generations.

# Part Two — Stopping Harm

## 10. Foundations: Stopping Harm

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 10.01 | Harm is an expected consequence of fallible systems, not necessarily bad intent. | 1.1, 1.2, 3.A.5 |
| 10.02 | Harm is damage to choice, health, safety, stability or recoverability, independent of malice. | Definitions (harm classifications), 3.A.5 |
| 10.03 | Interruption does not wait for certainty or completed harm. | 1.5, 3.C.3, 3.D.2 |
| 10.04 | Stopping harm takes precedence over completing tasks. | 3.C.4 |
| 10.05 | Prevention does not rely solely on forecasts; use observable points of effect. | 3.A.5, 3.A.6, 3.A.7, 3.C.1 |
| 10.06 | Simple, coarse, observable indicators activate stopping. | 3.A.5, 3.C.2 — check simplicity of actual activation. |
| 10.07 | Stopping is accessible and carries no penalty. | 2.C.2, 3.C.6 |
| 10.08 | Stopping is not delayed for attribution or diagnosis. | 3.C.3, 3.C.8 |

**Observation:** Power size and harm severity must not be collapsed into one rating. A small circuit may start a devastating fire. Assess structure separately from prospective harm, including exercise, error, misuse, failure to perform a protective function, downstream effects and combined effects. Floors remain universal constraints and cannot be treated as acceptable risk offsets. A sophisticated assessment need not create a sophisticated interface for activating protection.

## 11. Compounding, Reversibility, and Locality

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 11.01 | Small harms accumulate and interact; interrupt before accumulation becomes severe. | 3.A.5, 3.A.6 |
| 11.02 | Reversal is preferable to uncertain remediation. | 3.D.1, 3.D.2 |
| 11.03 | Stop at the smallest effective boundary first. | 3.C.1, 3.C.5 |
| 11.04 | Emergencies do not disable ordinary stopping mechanisms. | 1.6 |
| 11.05 | Non-participants require stricter tolerances; consent by others is not permission. | 3.A.11 |
| 11.06 | Long-duration and irreversible ecological harm require prevention. | 2.A.1, 2.D.7 |
| 11.07 | Performance, leadership and reputation must not suppress harm signals. | 3.B.8, 3.C.3 |
| 11.08 | One group must not absorb harm for another's benefit. | 3.A.12 |
| 11.09 | Reduce exposure before attempting solutions. | 3.C.8, 3.D.1, 3.D.3 |
| 11.10 | Preservation of a system does not trump stopping harm. | 3.C.4, 3.C.5 |

**Observation:** Assess harm broadly but interrupt narrowly. Three facilities individually below their limits can jointly harm a river. §3.A.5 requires assessment across powers, institutions and jurisdictions, including uncertainty and justified methods of combination; it grants no authority over them. §3.C.5 maintains only a separately lawful, independently controlled minimum protective function when stopping would itself breach a Floor, not the harmful operation. The current no-trading rule treats precisely defined emergency allocation of physically scarce essentials as not a trade; trace this development rather than generalize it.

## 12. Activation and Independence

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 12.01 | Activation near the point of effect minimizes delay and distortion. | 3.C.1, 3.B.4 |
| 12.02 | Broad access to activation; stopping should not be scarce. | 3.C.3 |
| 12.03 | Stops follow facts rather than discretionary approval or upward negotiation. | 3.C.2, 3.C.3, 5.5 |
| 12.04 | Multiple independent paths; no single failed mechanism defeats protection. | 3.A.7, 3.C.1 |
| 12.05 | Harm indicators and witness reports are not overridden by performance metrics. | 3.A.5, 3.B.8, 3.C.3 |
| 12.06 | Irreversibility does not justify continuing exposure. | 3.C.4, 3.D.2 |
| 12.07 | Moral evaluation is not a prerequisite for stopping. | 3.C.2, 3.C.3 |
| 12.08 | Silence or incapacity does not forfeit protection; no self-advocacy burden. | 2.C.2 |
| 12.09 | Infrastructure, process or investment enabling harm is not privileged. | 3.C.4 |
| 12.10 | Gradual degradation is harm; time does not normalize damage. | 3.A.5, 3.A.6 |
| 12.11 | Uncertainty about harm boundaries contracts action. | 1.5 |
| 12.12 | Compensation cannot substitute for stopping. | 3.A.12 |
| 12.13 | Report volume and repetition are not a reason to ignore harm. | 2.C.2, 3.C.3, 3.E.5 |
| 12.14 | Stopping does not need prior public persuasion or spectacle. | 3.C.2, 3.C.3, 7.5 |
| 12.15 | Learning and review occur after interrupted exposure. | 3.C.8 |
| 12.16 | Bypassing, disabling or ignoring protection is critical failure requiring termination. | 5.7 |

**Observation:** Activation (signal/detection), verification (trigger facts) and execution (actual cessation) are distinct functions; not necessarily three new organizations. Respect applicable independence conditions. Every report remains evidence; repetitive facts already independently checked and found unfounded do not independently trigger repeated pauses without new facts. Public accountability records must protect witness identities. Both distinctions matter to Witness Reports and Power Evaluations. Under diagnostic force BPF does not itself execute stops.

# Part Three — Fixing Mistakes

## 13. Foundations: Fixing Mistakes

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 13.01 | Mistakes are ordinary under uncertainty; design to absorb, expose and correct them. | 1.1, 1.2, 3.D.3 |
| 13.02 | Reduce effects before explanation or analysis. | 3.C.4, 3.D.1, 3.D.3 |
| 13.03 | Error is determined by outcomes outside bounds, not by intent. | 1.4, 5.4 |
| 13.04 | Correction should be immediate and local. | 3.C.1, 3.C.5, 3.D.3–4, 5.6 — check explicit localization of correction. |
| 13.05 | Correction does not require admission or cooperation. | 3.D.3, 3.A.10 |
| 13.06 | Separate correction from fault attribution. | 3.D.3, 3.C.8 |

**Observation:** Stopping prevents further damage, reversal undoes effects, remedy addresses affected people and living systems, structural correction removes causes, and verification establishes actual correction. A city billing system's software fix alone does not restore incorrectly charged residents. §3.A.10 requires remedy routes and financial assurance before operation, proportionate to foreseeable harm and available after ending; §3.D.5 distinguishes individual remedies from repeated structural failure.

## 14. Detection, Rollback, and Isolation

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 14.01 | Reversal is the primary repair strategy; partial reduction still matters. | 3.D.1, 3.D.3 |
| 14.02 | Detection favors sensitivity over precision. | 3.D.3 |
| 14.03 | Correction paths must be simple and rehearsed. | 1.7, 3.A.7 — related coverage; check explicit rehearsals for correction. |
| 14.04 | Fixes must not introduce new authority or permanence. | 3.D.3 |
| 14.05 | Repeated error leads to contraction or replacement, not growth. | 3.D.4, 3.D.5 |
| 14.06 | No corrective heroics; exceptional effort indicates design failure. | 1.2 |
| 14.07 | Rollback restores known boundaries; prefer it over layered patching. | 3.D.1 |
| 14.08 | Where rollback is unavailable, isolate effects to prevent spread. | 3.D.1, 3.D.2 |
| 14.09 | Learning must not override stopping or rollback. | 3.C.8, 3.D.3 |
| 14.10 | Mistakes at scale reduce permissible future scale. | 3.D.4 |
| 14.11 | Documentation of error does not permit continuation. | 7.4, 3.D.5 |
| 14.12 | Correction returns to tolerable bounds, not optimization beyond them. | 1.4, 3.D.1, 3.D.3 |

**Observation:** Correction must follow propagated decisions, classifications, records and outputs. §4.6 extends correction duties downstream, with its defined exclusions. If a wrong bill has already reached a collection agency, correcting only the original invoice does not resolve all effects. Repeated patching is also a relevant architectural question about BPF's own development; that does not imply that any protection should be deleted.

## 15. Identity, Time, and Distribution

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 15.01 | Mistakes must not become opportunities for growth. | 3.D.3, 3.D.4 |
| 15.02 | Correction does not preserve identity; replacement is distinct from repair. | 3.D.3, 4.2 |
| 15.03 | Short predefined correction windows; failure to correct means ending. | 5.6 |
| 15.04 | Failure does not justify special exceptions or new authority. | 3.D.3 |
| 15.05 | Sunk costs do not raise tolerance. | 1.4 |
| 15.06 | Error reporting is frictionless. | 2.C.2 |
| 15.07 | Retaliation triggers structural reduction, not mere disciplinary escalation. | 3.C.6 |
| 15.08 | Corrective effects must be observable and verified, not narrated. | 3.A.6, 3.D.5, 3.E.2 |
| 15.09 | Separate interacting failures before repair. | 3.D.3 |
| 15.10 | End structures whose mistakes cannot be corrected within existing boundaries. | 3.D.4, 5.6 |
| 15.11 | Trust is not a substitute for structural safety. | 1.2, 1.4 |
| 15.12 | After ending, absence without replacement is valid. | 3.E.6 |
| 15.13 | Correction is distributed, not centralized in one repair authority. | 3.D.3 |
| 15.14 | Future mistakes remain expected; keep them small, short, stoppable and correctable. | 1.1, 1.2, 3.D.4 |

**Observation:** Preserve affected people and necessary functions, not necessarily the current institution providing them. Distinguish remedy, structural correction, replacement and ending. Complex recovery need not imply a complex human interface. The early master draft already separated structural limits, diagnostic checks and operational responses: the architecture is being made more explicit rather than invented.

# Closing boundaries

## 16. Structural End Condition, No Further Sections, Terminal Boundary

| Locator | Originating concept | SCBP-04 primary or related coverage |
|---|---|---|
| 16.01 | The document does not persist automatically; familiarity or reference does not renew it. | 6.4 — check consequence of missed review. |
| 16.02 | Absence is not permission to amend, expand or invent structures. | 6.1 |
| 16.03 | It does not bind future structures through inheritance, or accumulate weight through use. | 6.4, 7.1, 1.4; distinguish founding text from adopted edition. |
| 16.04 | Where application requires exception or discretionary stretching, it yields rather than stretches. | 6.1, 6.2, 1.5, Closing — check the exact relation between clarification and reinterpretation; the Closing is non-binding. |
| 16.05 | Use to justify harm, expansion or irreversibility is invalid. | 6.3 |
| 16.06 | The document requires no defense, belief or maintenance; it operates only where it fits. | 6.2, 6.4, Closing — related coverage; scope/status distinction. |
| 16.07 | No further sections or residual authority are authorized by the founding text; terminal boundary. | 6.1; founding text's own completed, non-binding status. |

**Observation:** BPF's constraints apply to BPF itself. §6.4 provides for review and re-entry at least every ten years; the founding wording describes expiration without renewal. §6.5 preserves version identity and archival integrity; §6.6 prohibits silent weakening and requires independent checking before an edition takes effect. The current introduction to Reasoning identifies the founding text as complete but allows separate published versions of the framework to develop. Do not treat the terminal boundary as authority to change existing rules or as a prohibition on publishing new, independently checked editions.

# Architectural observations

The following candidate views arise from the mapping. They are **not approved new requirements, new bodies, separate mandatory forms, or a proposed redesign**. They should help us see existing relationships, with one source of truth rather than duplication.

| Candidate view | Main question | Relevance to existing BPF |
|---|---|---|
| Foundation / purpose | Which original principle and necessary function is served? | Reasoning; §1.1; authorization, necessity and ending. |
| Authority | Who holds, authorizes, monitors, can challenge and can stop a power? | Definitions; 3.A.1–3.A.3; independence. |
| Power | What does it do and what are its authorized and actual boundaries? | Six dimensions, resources, one-power unit; existing Authority Surface Mapping Guide. |
| Relationship / dependency | What combines, delegates, controls, receives outputs or shares failure dependencies? | 3.B.2–3.B.7; Part IV; downstream correction. |
| Harm | What can go wrong, whom does it affect, how severely and how does it interact or accumulate? | 3.A.5–3.A.6, 3.A.11–12; Floors; threshold registry. |
| Protection | What prevents, detects, activates, checks, interrupts and verifies cessation? | 3.A.7; Part III-C; SCBP-05. |
| Correction / remedy | How are effects reversed, isolated, remedied, corrected and verified? | 3.A.10; Part III-D; 4.6; 5.6–5.7. |
| Rights and Floors | What must remain protected irrespective of risk, purpose, size or performance? | Part II; §2.1; safe shutdown. |
| Lifecycle | What happens before operation, during drift, renewal, transfer and ending? | Part III; Part VII. |
| Assurance | What evidence shows the requirement and its protections actually work? | Part V; SCBP-05; §6.6. |
| Anti-evasion | Can form, aggregation, proxies or downstream effects defeat another requirement? | Existing anti-evasion map; §4.1; evidentiary safeguards in §5.2 and Causation Ladder. |

### Distinguish two architectures

1. **BPF itself:** foundational reasoning → binding requirements → operational procedures and tests → forms, records and findings. This includes architecture of the documents and their dependencies.
2. **The system evaluated by BPF:** purposes/functions, actual authorities, powers, relationships, affected people and environments, harms, protections, remedies, lifecycle and evidence.

The Power Evaluation can remain the principal public-facing record, while underlying views connect relevant information. Witness Reports remain a distinct and important route for people's experiences, evidence and qualifying signals. These views should not require a person to complete many overlapping evaluation forms.

### What established methods contributed to the discussion

- NASA systems engineering: functional decomposition, interfaces, requirements traceability and independent verification ([Logical Decomposition](https://www.nasa.gov/reference/4-3-logical-decomposition/), [Requirements Management](https://www.nasa.gov/reference/6-2-requirements-management/)).
- Nuclear safety: independent layers, common-cause failures and safe shutdown with continuing essential protective functions ([IAEA defense in depth](https://nucleus.iaea.org/sites/nss-oui/Published%20Chunks/m_daad92bb-3bb0-4445-a6ec-a287e55e9664/c_3284fa2e-9ff5-4e6e-8023-7c338ffc0850__10_0.Html)). SCBP-05 already draws explicitly on this analogy.
- Chemical process safety: harm pathways, preventive and mitigation barriers; HAZOP, fault-tree and failure-mode analysis ([HSE major hazards regulatory model](https://www.hse.gov.uk/regulating-major-hazards/assets/docs/major-hazards-regulatory-model.pdf), [OSHA process safety management](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.119)).
- Electrical protection: selective isolation and overlapping zones; a small circuit can start a major fire ([DOE electrical science handbook, vol. 4](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1011-92_VOL4.pdf)).
- Shipbuilding: subdivision, resistance to progressive flooding and damage control ([IMO explanatory notes to SOLAS subdivision and damage stability](https://wwwcdn.imo.org/localresources/en/KnowledgeCentre/IndexofIMOResolutions/MSCResolutions/MSC.429%2898%29.pdf)).
- STPA: control relationships, feedback and unsafe interactions even where components work as designed ([MIT STPA Handbook](https://psas.mit.edu/get_file1.php?name=STPA_Handbook.pdf)).
- Quality management and human factors: evidence-based processes, corrective verification, task analysis, human-system interfaces and user testing ([ISO quality management principles](https://www.iso.org/quality-management/principles), [NRC NUREG-0711 rev. 3](https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/human-factors-engineering-program-review-model-nureg-0711/r3)).

These methods are analogies and techniques for analysis, not imported regulatory standards. Trade-offs remain: redundancy can create administrative complexity; selective local interruption cannot ignore combined harm; a necessary function may need independent continuity but not the original harmful authority; a rights/Floor violation cannot be optimized away; social institutions may deliberately evade protections.

# Clarifications and decisions

| Topic | Agreed direction or recorded clarification |
|---|---|
| Goal | Preserve protection while improving understanding, application, verification and maintenance. Word count is not the objective. |
| Baseline | Assess the existing framework before changing it. Proceed one step at a time, discuss findings with the author, and do not silently rewrite requirements. |
| Stable navigation | Keep the foundational map in BPF Reasoning order, so rule renumbering does not destroy the original reference point. |
| Separate dimensions | Explore authority/structural constraints, power size, wider-system relationships and harm severity separately, with the Power Evaluation as the principal public-facing record. |
| Harm-based protection and repair | Consider foreseeable harm severity independently of power size; preserve universal Floors and protections. |
| Protective capability | Explore assessing the capability and independence of a protective system separately from its suitability for a power or harm pathway. |
| Anti-evasion | Universal principles are desirable only without losing specific protections. The existing map identifies function over form and seven known evasion modes; preserve the evidence burden and distinct stopping logic. |
| Scope of BPF | The author explicitly states BPF is a limited constraint framework, not a new government structure. Identify functions and their conditions, not who governs or new institutions. |
| Planned action vs defective architecture | The author clarified that “Power that requires action to remain safe is oversized” concerns unplanned responses needed to compensate for defective founding architecture, not the planned actions of a necessary protective function such as firefighting or medical care. The interpretive question from section 7 is resolved; no text changed. |
| Ethical motivation | The author's three-principle summary is recorded above as personal motivation, not new binding text. |
| Possible maps document | The author suggested renaming SCBP-04-Anti-Evasion-Map.md to SCBP-04-Maps.md and keeping all maps together. This is a prospective organizational choice, not authorized or executed here. Keep maps non-binding, preserve the existing anti-evasion content and links, and keep operational evaluation records separate. Determine practical navigation before any rename. |

# Outstanding assessment questions

These are questions to investigate, not defects established by this forward map. The corresponding section locators provide the original context. They may be answered by current text, testing, the author's intent, or later design analysis. No remedy is prescribed here.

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

**Resolved author clarification (not an outstanding question):** section 7's planned-action distinction, recorded in Clarifications and decisions. Its application to concrete cases may still be checked during verification, but the author has explained the intended meaning.

# Next step — reverse map

The preliminary forward map asks what became of each founding concept. A reverse map asks **why each current SCBP-04 requirement exists**, including requirements not directly expressed in the founding text.

For each current requirement, record its identifier and version, function, relevant founding concept(s) or separately stated rationale, protective effect, applicable dependencies and verification reference. Mark additional protections and derived requirements explicitly; the absence of a direct founding sentence is not evidence of invalidity. The detailed Floors, definitions, evidence rules, independent oversight, adoption/transition and operational records deserve special care.

The next phase should first identify the reverse relationship, then assess adequacy, redundancy, consistency, maintainability and usability with evidence. No requirement may be consolidated, removed or weakened based on this map alone. The independent preservation check required by §6.6 remains separate.

## Status of this reference

All fifteen substantive sections and all three closing boundaries of BPF Reasoning have been included, in founding order. The references are preliminary and sometimes many-to-many, not a complete equivalence matrix. No historical version-by-version reconstruction was performed, no real-world compliance was assessed, and no repository or requirement was changed. Observations and questions are retained so the author can review them without needing to remember earlier conversations or rule numbering.
