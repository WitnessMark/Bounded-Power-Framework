# BPF Reverse Map — Completion Pass

**Discussion document, non-binding. No changes to requirements.**  
Scope: SCBP-04 §3.A.5 (including a brief recap of A) through §7.7, in original order; closing note. This is the continuation of the earlier conversational reverse map of Force and Status, Interpretation, Definitions, Causation Ladder, Parts I–II and §§3.A.1–3.A.4. It does not reproduce those earlier entries or claim to be the consolidated full reverse map.

## Baseline and method

- [SCBP-04 Core Requirements](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/SCBP-04-Core-Requirements.md), v1.0.2 development proposal, 2026-12-26, Git blob `668d93fce9d07b8bfc7d5aad74afe88f7c99faea`.
- [BPF Reasoning](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/3-Understand-the-Framework/BPF-Reasoning.md), Git blob `10de486866ae8f12a868dda18f082701bcf36afa`.
- **Direct (D):** principle expressly present in Reasoning. **Derived (R):** implementation or extension of a principle. **Additional (A):** specific mechanism, threshold, or safeguard not expressly prescribed in Reasoning. **Tension (T):** possible substantive difference requiring assessment; not a conclusion of invalidity. A single entry may have several classifications.
- The source rule governs; this commentary is not an alternative requirement or an evaluation of an actual authority. Questions are flags for discussion, not changes. This is a manual preliminary conceptual trace, not a formal independent check under 6.6; a separate clause-level protection inventory and reference check remain necessary before any rearrangement.
- Short names for Reasoning sections appear in the mapping tables: First Principles; Surface Area; Aggregation; Stopping Mechanisms; Tolerances; Drift; Authorization; Influence; Entrenchment; Stopping Harm Foundations; Compounding; Activation; Fixing Mistakes Foundations; Detection/Rollback; Identity/Time; Structural End Condition. These correspond to the source's full headings.

## Part III — Core Constraints on Authority

### A. Before It Begins

### 3.A.5 — Harm Assessment and Thresholds

#### A — Identification and failure to protect (recap)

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

## Cross-cutting assessment — what the remaining map revealed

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
11. **Protection integrity:** Inventory the atomic protections and build a reverse definition-to-use crosswalk, rule-to-rule dependency and stop/test coverage checks before moving any requirement. Use the earlier map alongside this continuation. No 6.6 independent certification has been performed.

### Where we stand

All 101 numbered requirements have now been covered across the earlier discussion (36 numbered rules), plus this continuation (65, starting with 3.A.5). The 3.A.5A recap repeats only the already discussed functional subgroup; it does not increase the count. Interpretation, definitions, Causation Ladder and the full foundational forward map were addressed in the earlier discussion. The closing material is noted separately.

My working assessment is that the main problem is insufficient visibility of the architecture, alongside genuine unresolved issues (especially classification and conditional procedural relief), rather than an established failure of protective coverage. Strong traceability to Reasoning does not itself prove correctness, completeness, practicality or consistent implementation. The next step should be to consolidate the earlier reverse map with this continuation and inspect the relationships before choosing any reorder, simplification, or redesign. No requirements have been rewritten; no repository has been changed.

