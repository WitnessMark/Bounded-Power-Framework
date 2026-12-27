# Crosswalk: Core Requirements to Registration Form and AI Bundle

*Maintainer resource · 2026-12-20 · Original crosswalk (2026-12-12), with targeted updates for proposed Core Requirements v1.2.3, form and bundle v1.14 · Non-binding; the historical Before column is unchanged*

**Historical baseline.** Retained as development history; see the [current implementation crosswalk](Current-Implementation-Crosswalk.md) for v1.0.2.

**Purpose.** The chain of documents runs from the historical datasets, to BPF Reasoning, to the Core Requirements, to the Registration Form, to the AI Registration Bundle. This table checks the last two links. It maps every numbered rule of the Core Requirements (101 rules), and the parts of Definitions and Interpretation that a record uses, to the place where the form and the bundle capture it.

**How to read it.**
- **Form** names the part of the registration form that captures the rule: a B4 row, a B6 Floor row, or a prompt in B1 to B10. Every B4 row cites the rules it covers in its Required cell.
- **Bundle** names the bundle step that tells an AI how to apply it. The bundle also carries the form (Appendix A) and the full Core text (Appendix C), so every rule is available to the AI; this column shows only where the bundle adds guidance.
- **Before** is the state in form and bundle v1.2: *covered*, *partial*, or *missing*. *Not a record item* means the rule governs the Core Requirements themselves, or only an adopting authority's own conduct, so an observed record has nothing to capture.
- Rules marked *missing* or *partial* were fixed in form and bundle v1.3, unless the Note says otherwise.

Both uses are served in the same place. In an **observed** record, each row gives a public finding (diagnostic force). In an **authorization** record, the same row, plus Part E, states what the adopting institution commits to (adopted force).

---

## How to read these requirements, and Definitions

| Item | Form location | Bundle location | Before | Note |
|---|---|---|---|---|
| Force and status (adopted, diagnostic, normative) | record_type; finding values; "How findings work" | Step 5; rule 4 | covered | |
| Interpretation (no authority resolves ambiguity about its own scope) | B4 Authorization; B10 "Who decides what the power covers?" | Step 5 Authorization | missing | Reasoning: "No power is allowed to define its own size." |
| Interpretation (open limits and clocks, v1.2.2) | B4 Authorization; B5; Part E | Steps 5, 6 | missing | Independently set, justified, published before operation; a deadline is an outer boundary |
| Authority, Operationalized, Material cost | B3 | Step 3 | covered | |
| Power, Institution, Operation | Part B (one section per power) | Step 2 | covered | |
| Person | B6 intro | Step 7 | covered | |
| Minor power | front matter `minor_power_claimed` | Step 5 Minor powers | covered | |
| Independent (including cooling-off) | B5 independence column; B10 overseers | Step 6 Cooling-off | partial | Cooling-off was not mentioned |
| Independent judicial officer | B6 Confinement | Step 7 Confinement timing | covered | Added in v1.2 |
| Harm | B9 harm categories | Step 7 | covered | |
| Confinement, Individualized cause | B6 Confinement | Step 7 | covered | |
| Economic extraction, Essential service | B6 Economic; B8 revenue | What to look for: police, jails | covered | |
| Causation Ladder | B3 | Step 3 | covered | |
| Irreversible ecological threshold | B6 Ecological | Step 7 Ecological Floor | covered | Added in v1.2 |
| Protective designation | B1 (via bundle) | What to look for: land, water or air | missing | |
| Derived output, Downstream effect | B7 | What to look for: credit, data brokers | missing | |
| Dependency, Functional continuity | B8 | Step 1; B8 | covered | |

## Part I — Foundations

| Rule | Form location | Bundle location | Before | Note |
|---|---|---|---|---|
| 1.1 The Three Conditions | Framing of the whole form | Framing | covered | Every row serves it; no field needed |
| 1.2 Humility and Structure | B10 "Does restraint depend on one person?" | Step 7 B7 to B10 prompts | missing | Reasoning: "avoids single points of moral decision" |
| 1.3 Function Over Form | B3; B4 Evasion | Step 3 | covered | |
| 1.4 Nothing Enlarges the Limits | "How findings work": what does not change a finding | Step 5 | missing | Opacity explicit. |
| 1.5 Uncertainty Contracts Power | B10 "Who decides what the power covers?" | Step 5 Authorization | missing | |
| 1.6 Emergencies Do Not Enlarge Power | B4 Maximum term; "How findings work": emergency powers | Step 5; What to look for: declared emergency | missing | The 90-day limit had no place in any record |
| 1.7 Simplicity Is a Limit | B4 Visibility ("without a specialist") | | partial | |

## Part II — The Four Floors

| Rule | Form location | Bundle location | Before | Note |
|---|---|---|---|---|
| 2.1 Floor Precedence | B6 intro (no status forfeits a Floor; greater protection elsewhere still applies) | | partial | Only the Person limit was captured |
| 2.A.1 Ecological Floor | B6 Ecological | Step 7 Ecological Floor | covered | "authorize" added in v1.2 |
| 2.B.1 Material Agency | B6 Economic | What to look for: utilities | covered | |
| 2.B.2 No Escalating Obligations | B6 Economic (now asks for a simple way to show inability to pay) | What to look for: police, fines | partial | |
| 2.B.3 No Leverage Over Essentials | B6 Economic (leverage for consent or waiver) | | partial | |
| 2.B.4 Economic Reversibility | B6 Economic (least binding means; irreversible dependency) | | partial | |
| 2.C.1 Comprehensible Explanation | B6 Agency | What to look for: platforms | covered | |
| 2.C.2 Usable Protections | B6 Agency (no self-advocacy burden; cost and delay) | | partial | Only frictionless reporting was asked |
| 2.C.3 Right of Exit | B6 Agency | What to look for: HOAs, platforms | covered | |
| 2.D.1 Bodily Integrity | B6 Force (now asked of every power: torture, cruelty, execution, irreversible harm; minimum force, ended, documented) | Step 7 Rows added in v1.3 | partial | The row only applied "if it uses force" |
| 2.D.2 Emergency Medical Care | B6 Emergency medical care | | covered | |
| 2.D.3 Limits on Confinement | B6 Confinement (now adds risk scores, speech, pretrial maximum and 30-day review, extraction and labor) | Step 7; What to look for: jails | partial | Grounds (a) to (d) were covered in v1.2. See C1 and C3 below |
| 2.D.4 Agency and Cognitive Integrity | B6 Cognitive integrity (new row) | Step 7 Rows added in v1.3 | missing | The only Human Rights Floor with no row |
| 2.D.5 Due Process | B6 Due process (now adds secret law, retroactivity, double jeopardy) | What to look for: courts | partial | |
| 2.D.6 Structural Entrapment | B6 Entrapment | | covered | Added in v1.2 |
| 2.D.7 Future Generations | B6 Future generations | | covered | Added in v1.2 |
| 2.D.8 Communicative Integrity | B6 Communicative integrity | | covered | Added in v1.2. Shutdowns and monitoring of speakers asked from form v1.8 (Core v1.2, C7) |
| 2.D.9 Expression, Conscience, Assembly | B6 Expression | | covered | Meaning of "lawful" and censorship by proxy asked from form v1.8 (Core v1.2, C5, C8) |
| 2.D.10 Equal Treatment | B6 Equal treatment | | covered | |
| 2.D.11 Compelled Identification | B6 Identification | | covered | |
| 2.D.12 Informational Sovereignty | B4 Data limits (now: retention no longer than the power's term); B7 | Step 5 Data limits | partial | B6 intro now says the data Floors are judged here |
| 2.D.13 Biometric and Genetic Data | B4 Data limits | | covered | |
| 2.D.14 Accountability Records | B4 Data limits; B7 (now: records a person relies on) | What to look for: jails | partial | |
| 2.D.15 Searches and Seizures | B6 Search and seizure | What to look for: police | covered | |
| 2.D.16 Freedom of Movement | B6 Movement | | covered | |

## Part III-A — Before it begins

| Rule | Form location | Bundle location | Before | Note |
|---|---|---|---|---|
| 3.A.1 One Power, Narrowly Granted | B4 Authorization | Step 5 Authorization | covered | |
| 3.A.2 Authorizing Bodies | B4 Authorization; B4 Maximum term (renewal rotation) | Step 5 (member-governed bodies) | partial | Two-renewal limit and self-renewal were not asked |
| 3.A.3 Oversight Functions | B10 "Are the overseers independent?"; Part E | What to look for: regulators | partial | |
| 3.A.4 Minor Powers | front matter | Step 5 Minor powers | covered | |
| 3.A.5 Harm Assessment and Thresholds | B4 Harm thresholds | Step 5 | covered | Protective-power part added in v1.1; combine harms across powers and categories |
| 3.A.6 Cumulative Harm | B4 Harm thresholds | Step 5 slow harm | missing | Only in Part E before; warning conditions, correction windows, independent verification |
| 3.A.7 Stop Conditions and Paths, Tested | B4 Stop paths and Ending plan; B5; Part E | Step 6 | covered | Test each path, repeat exit rehearsal except minor powers, retest after material changes; harm-based cessation limits and shared-failure tests |
| 3.A.8 Obligations That Outlast the Term | B8 | | covered | Added in v1.2 |
| 3.A.9 Ending Planned in Advance | B4 Ending plan; Part E | Step 6 | covered | Maximum time, resources, and evidence of feasible ending or transfer |
| 3.A.10 Remedy Readiness | B4 Remedy | | covered | |
| 3.A.11 Non-Participants | B2; B4 Harm thresholds (stricter limits); Part E | Step 5 slow harm | partial | B2 named them but no limit was asked |
| 3.A.12 No Trading of Harms | B9 | Step 7 B7 to B10 prompts | missing | |

## Part III-B — While it operates

| Rule | Form location | Bundle location | Before | Note |
|---|---|---|---|---|
| 3.B.1 Six Dimensions of Growth | B4 Evasion; B8 growth | Step 7 B7 to B10 prompts | partial | Visibility asked whether growth is knowable, not whether it happened |
| 3.B.2 Smallest Capable Unit and Redundancy | B8 growth | What to look for: utilities | partial | |
| 3.B.3 Coordination and Aggregation | B8 joint powers | Step 1 | covered | Added in v1.2 Combined authorization/renewal does not authorize/renew a constituent power. |
| 3.B.4 Interfaces and Local Stops | B5 local stops | Step 6 | missing | Limits do not authorize individual powers. |
| 3.B.5 Resource Caps | B8 growth | | missing | Only in Part E before |
| 3.B.6 Capture and Dependency | B8 revenue | What to look for: police, fines | covered | |
| 3.B.7 Anti-Entrenchment | B8 growth | Step 7 | missing | Reasoning: "Power does not benefit from being necessary." |
| 3.B.8 Monitoring Informs | B10 overseers | | partial | Periodic and credible-drift review; affected safeguards tested before change. |
| 3.B.9 Knowable to Those Affected | B4 Visibility | | covered | |

## Part III-C — When harm appears

| Rule | Form location | Bundle location | Before | Note |
|---|---|---|---|---|
| 3.C.1 Unplug-Ability and Stop Paths | B4 Stop paths; B5 | Step 6 | covered | No single dependency defeats all paths while the operation continues. |
| 3.C.2 Automatic Stop (and data exposure) | B4 Harm thresholds; B4 Data limits; B7 | What to look for: credit, data brokers | partial | Exposure notice was not asked |
| 3.C.3 Stop Signals: Pause, Then Check | B4 Stop paths; B5 text | Step 6 After the table | missing | Only in Part E before. Central to "anyone near the harm can stop it" |
| 3.C.4 Stopping Takes Precedence | Framing | | not a record item | A principle for adopting authorities; nothing to observe |
| 3.C.5 Narrow Stops; Floors Protected | B5 essential functions | Step 6 After the table | missing | Shows how essential infrastructure is kept running when stopped |
| 3.C.6 No Penalty, No Retaliation | B4 Stop paths; B5 text | Step 6 After the table | missing | Only in Part E before |
| 3.C.7 Conflicting Legal Mandates | Part E commitment | | missing | Adopting authorities only |
| 3.C.8 Review After Stopping; Verified Cessation | B4 Ending plan | | partial | |

## Part III-D — Reversal and correction

| Rule | Form location | Bundle location | Before | Note |
|---|---|---|---|---|
| 3.D.1 Reversibility and Rollback | B4 Ending plan | Step 5 irreversible effects | missing | |
| 3.D.2 Irreversibility Preemption; Containment | B4 Ending plan | Step 5 irreversible effects | missing | |
| 3.D.3 Correction Without Preconditions | Framing | | not a record item | |
| 3.D.4 Failure Shrinks Power | B9 | Step 7 | missing | |
| 3.D.5 Patterns of Floor Violations | B9 | Step 7 | missing | |

## Part III-E — When it ends

| Rule | Form location | Bundle location | Before | Note |
|---|---|---|---|---|
| 3.E.1 Expiration | B4 Maximum term | Step 5 | covered | Expiry defined in v1.1 |
| 3.E.2 Renewal | B4 Maximum term; Part E | Step 5 renewal | missing | Recurring breaches, path failures, timely corrections, persistent history |
| 3.E.3 Necessity Decay | B4 Maximum term | Step 5 renewal | missing | |
| 3.E.4 Authority Ends When Its Basis Ends | B8 growth | | missing | |
| 3.E.5 The People's Path | B4 Stop paths; B5 text; Part E | Step 6 After the table | missing | Independently set and independently counted threshold; distinct petition participants; separate conditions, their confirmation, named independent assessor, assessment and window for pattern review |
| 3.E.6 Safe Ending, No Reinstatement | B4 Ending plan | | partial | |
| 3.E.7 Protective Designations | B1 (via bundle) | What to look for: land, water or air | missing | |

## Part IV — Structural closure and anti-evasion

| Rule | Form location | Bundle location | Before | Note |
|---|---|---|---|---|
| 4.1 General Closure | B4 Evasion | | covered | |
| 4.2 Fragmentation, Functional Continuity | B4 Evasion; B8 | Step 1 | covered | |
| 4.3 Indirect Authority | B3 | Step 3 | covered | |
| 4.4 Derived Outputs | B7 | What to look for: credit | missing | |
| 4.5 External Systems | B8 vendors | | covered | |
| 4.6 Propagation Duty | B7 | What to look for: credit | missing | |
| 4.7 Proxies | B4 Evasion; B6 Equal treatment | | covered | |
| 4.8 Interpretation Abuse | B10 | | missing | |

## Part V — Verification, accountability, enforcement

| Rule | Form location | Bundle location | Before | Note |
|---|---|---|---|---|
| 5.1 Independent Evaluation | B10 | Step 5 | covered | |
| 5.2 Burden of Proof | "How findings work" (UNKNOWN means not demonstrated) | Step 5 | covered | |
| 5.3 Declared Inputs | B4 Visibility; B10 | | covered | |
| 5.4 Outcomes Govern | B4 Evasion; B8 growth | Step 7 | missing | |
| 5.5 Enforcement Without Discretion; Unauthorized Powers | B4 Authorization | Step 5 | covered | An observed finding of no authorization records this |
| 5.6 Time-Bound Correction | B9 | | missing | |
| 5.7 Bypassed Safeguards | B9 | Step 7 | missing | |

## Part VI — Governance of the Core Requirements

| Rule | Form location | Bundle location | Before | Note |
|---|---|---|---|---|
| 6.1 Structural Closure | | | not a record item | Governs guidance documents, including this form |
| 6.2 Conflict Resolution | | | not a record item | |
| 6.3 Anti-Weaponization | | | not a record item | |
| 6.4 Periodic Re-entry | | | not a record item | |
| 6.5 Canonical Integrity | front matter versions | Step 8 | covered | |
| 6.6 No Silent Weakening | | | not a record item | Independent check under SCBP-05 Part B; Core changes flagged below go through this rule |

## Part VII — Binding operational requirements

| Rule | Form location | Bundle location | Before | Note |
|---|---|---|---|---|
| 7.1 Adoption, Transition, Withdrawal | A5; `adoption_status`; `core_requirements` | | covered | |
| 7.2 Term Limits | B4 Maximum term | Step 5 | covered | |
| 7.3 Interpretation Log | B4 Authorization; B10 | Step 5 | missing | Only in Part E before |
| 7.4 Ledger, Surface Map, Threshold Registry | B4 Visibility | | partial | |
| 7.5 Public Stop-Signal Record | B4 Visibility | | missing | Only in Part E before Publish privacy-safe pattern review basis and outcome. |
| 7.6 Deletion Record | B4 Data limits | | covered | |
| 7.7 Renewal Warning Signs | | | not a record item | Applies when a renewal is decided |

---

## Totals (101 numbered rules)

| Before (v1.2) | Count |
|---|---|
| Covered | 41 |
| Partial | 21 |
| Missing | 31 |
| Not a record item | 8 |

In form and bundle v1.3, every rule that a record can capture has a place.

## Stale or misnumbered references

- Every rule number cited in the form, the bundle text, the vocabulary and the checker exists in Core Requirements v1. None is misnumbered.
- BPF Reasoning says the Core has 101 numbered rules. It does.
- **Fixed alongside:** the Operations Manual (SCBP-03, now v1.1). Its Stage 0, which the form was built from, now matches form v1.3: the ecological wording ("authorize, cause, or accumulate"), the Floor list (adding 2.D.2, 2.D.4 and 2.D.6 to 2.D.8), and the rules each row covers. Stage 1 gains 3.A.12 (no trading of harms) and 3.A.3 (oversight bodies and their substitutes).
- **Not fixed here:** comments in `VOCAB.yml` give the Data limits row as 2.D.12 to 2.D.14 and the Visibility row as 3.B.9. The form now also cites 7.6, 5.3, 7.4 and 7.5. The comments are not read by any tool; they can be updated with the next vocabulary version.

## Core against BPF Reasoning

Every principle in BPF Reasoning has a home in the Core Requirements. Two places where the Core adds a step that the Reasoning does not have:
- **Repeated reports.** Reasoning: "Repetition is treated as confirmation, not noise." Core 2.C.2 and 3.C.3 agree, but a report that only repeats facts already checked and found unfounded does not pause the operation again. This looks like a deliberate guard against stop-signal flooding.
- **Pathway signals.** Reasoning: stops "do not require approval". Core 3.C.3 pauses at once for a defined condition, but a signal about a harm no defined condition covers takes effect only once the checking body confirms, within hours, that the facts describe a pathway to serious harm. This also looks deliberate.

Neither needs a change if both are intended. They are listed so the choice is visible.

## Core changes to consider (6.6)

**Decided 2026-12-12.** All four were adopted by the author and are written into [Core Requirements v1.1](../../01-Framework/SCBP-04-Core-Requirements.md), published for its 6.6 check. The [change statement](Core-v1.1-Change-Statement.md) gives the final wording, the reasons, and where every v1 protection now sits. The text below is the proposal as it stood before the decision; the final wording in v1.1 governs. Each is written to work in both uses: a public finding about an authority today, and a binding rule for an authority that adopts the framework later.

### C1. Inability to pay is never a ground for confinement (2.D.3)

**Gap.** 2.D.3(c) bars confinement for failing to pay a fine only where the underlying conduct risked the person alone. A person fined for conduct that risked others can still be confined for being unable to pay. A Missouri court rule allows this (stress-test run on a municipal court).

**Proposed sentence, added to the closing paragraph of 2.D.3:** "Failure or inability to pay a fine, fee or cost is never a ground for confinement."

**Why it fits.** Confining a person because they cannot pay stops no harm to anyone. It also closes a path around 2.B.2 (no escalating obligations). **Effect:** an assessor can mark such a rule not_conforming today; an adopting authority is bound by it.

### C2. Net depletion of a non-renewing resource counts toward its loss (Definitions)

**Gap.** "Irreversible ecological threshold" names "the loss of an aquifer", but not when a resource that does not recharge counts as heading toward loss. In the High Plains Water District run, the Ecological Floor stayed UNKNOWN despite strong independent evidence of planned drawdown.

**Proposed sentence, added to the definition:** "For a resource that does not renew within human planning horizons, such as fossil groundwater, any net depletion is accumulation toward its loss."

**Companion rule.** "Where people depend on such a resource for drinking water, depletion is permitted only during a transition to use at or below recharge, fixed in advance and limited in time, so that no person is pushed beneath the Economic Floor." The transition's design belongs with the economic branch (ECON-05); the Core sentence only needs to say that the transition is time-limited and confined to essential drinking water.

**Effect:** an assessor can measure depletion against independent recharge data now; an adopting authority must keep use at or below recharge after the transition.

### C3. Confinement prevents harm; it is not punishment (2.D.3(c) and related wording)

**The tension.** The author's stance is that confinement exists to stop a person who hurt others from hurting others, not to punish. 2.D.3(c) permits confinement "as a sanction for past conduct", and the Core uses "punish", "punishment" or "sanction" in 2.C.3, 2.D.1, 2.D.3, 2.D.5, 2.D.9, 2.D.12, 2.D.14 and 2.D.16, and in the Accountability record definition.

**The difficulty with a simple reframe.** If (c) were rewritten as "to stop future harm", its justification would become a prediction about the person. The Core forbids that elsewhere in 2.D.3: "a prediction about future conduct is not a justification at all", and a risk score never alone justifies confinement. A purely forward-looking ground would also have no natural end, which invites indefinite detention. The past-conduct trigger and a fixed, proportionate term are what keep (c) small and stoppable.

**Recommended reframe.** Keep the trigger and the limits. Change the stated purpose, and add one line on conditions:
- (c) "To prevent further harm by a person found, with due process (2.D.5), to have committed conduct that rules published in advance defined as an offense, where the conduct harmed, or created a direct risk of harm to, [the existing list]. The term must be fixed when imposed and proportionate to the conduct, and may not be extended on the basis of a prediction of future conduct."
- "Confinement is not punishment. Confinement deprives a person of liberty and of nothing else. Its conditions must not add pain, humiliation, isolation, or loss of contact beyond what the confinement requires (2.D.1)."

**Knock-on wording.** 2.D.1 ("execute any person as punishment", "pain as punishment") and 2.D.9 ("punish ... expression") already prohibit punishment and should stay as they are. 2.D.5's guarantees against retroactive and double punishment should keep their force; "punished" there could read "confined or sanctioned". The other uses of "sanction" (2.C.3, 2.D.14, 2.D.16, the Accountability record definition) cover fines and listings as well as confinement, and can stay.

**Harm to property, funds or a proceeding (author's answer).** The list in (c) includes harm to property, to funds (including public funds), and to the course of justice in a proceeding, not only harm to people. The author's position: such conduct is answered by restitution, supervision, and removal of the access used to cause the harm. Where confinement is needed, it is home confinement with monitoring. Confinement elsewhere is permitted only where nothing short of it would stop the harm from continuing. Proposed wording, added after (c):
- "Where the conduct harmed or risked only property, funds, or the course of justice, the response consists of restitution, supervision, and removal of the access used to cause the harm. Confinement for such conduct is limited to home confinement with monitoring, unless an independent judicial officer finds, on specific facts about the person, that no lesser measure would stop the harm from continuing."

The finding rests on specific facts about the person and the continuing harm, not on a prediction, so it stays consistent with the rest of 2.D.3. For a person who cannot pay restitution, C1 and 2.B.2 still apply.

### C4. Gaps from the Present-Day Structural Gaps dataset

Conflicts of interest of the people who exercise a power, time limits and independent review for secrecy, and an authority keeping the penalties it collects were found not fully covered by the Core. Suggested rule wording is in that dataset's thread. They belong in the same 6.6 change if adopted.

## Core v1.2 (2026-12-15)

Four censorship protections were added to 2.D.8 and 2.D.9: C5 (what "lawful" means), C6 (when a platform is a principal means of reaching the public), C7 (no shutdowns, no monitoring or lists of speakers) and C8 (censorship by proxy). Registration form v1.8 asks about C5, C7 and C8 in the B6 Expression and Communicative integrity rows. C6 needs no question of its own: it decides whether the Expression row's platform test applies. The [change statement](Core-v1.2-Change-Statement.md) gives the reasons.

## Split form v1.15 (proposal, 2026-12-22)

The [Registration Card](../../02-Forms/04-Registration-Card.md) takes Part A of v1.14 and stable power identities, without findings. The [Power Evaluation](../../02-Forms/05-Power-Evaluation.md) retains B1–B11, all ten B4 rows and all sixteen B6 rows, as well as each record's source and honesty sections, status, version history and right-of-reply provisions. Each evaluation refers to the exact card version. The card is not an authorization; the observed split has no Part E. The authorization procedure continues to use the unchanged [combined form v1.14](../../02-Forms/01-Registration.md), including Part E, pending its own review. The binding Core Requirements and every previously issued record remain unchanged.

The proposed v1.16 forms and v3 witness interview add the classification key and one-document packet format without changing the requirements. Independently versioned components are retained, a witness may decline linkage, no card asserts incident allegations as facts, and registry assignment is distinct from review. The checker validates metadata and linkage only.

## Development update v1.0.2

The historical table is a starting map. Use [Current Implementation Crosswalk](Current-Implementation-Crosswalk.md) for the active development edition: B4a for 3.A.4–6/3.A.10, B6a for 2.A.1, B9a for 3.D.4–5/3.E.2, B5/Part E for 3.A.9/3.C.5 and separate Stop Trigger Record for 3.C.2–3. Historic records keep their stamps.
