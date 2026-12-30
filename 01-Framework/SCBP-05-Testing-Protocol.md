# SCBP-05 — Testing Protocol

*v1.0.2 · 2026-12-26 · Proposed guidance for independent review · Not adopted by anyone*

**Status:** Guidance. It explains how to check a power against the Core Requirements. It may never narrow, waive, or reinterpret them (Core Requirements 6.1). Where this protocol and the Core Requirements differ, the Core Requirements govern. Where it and the Operations Manual (SCBP-03) overlap, the manual's procedure is the one to follow. Items marked (practice) are not requirements.

---

## Where this protocol comes from

The testing method draws on defense in depth in reactor safety: operating limits, monitoring, rapid shutdown (SCRAM), containment, and independent review. A protective layer is tested on the assumption that another may fail. The same principle applies to authority. The comparison is a design analogy, not a claim that every reactor or authority fails safe. A crossed threshold stops an operation automatically (3.C.2); a person's signal follows the independent checking process in 3.C.3. The two paths are distinct.

## What this protocol adds

The Operations Manual already sets out the basic procedures:
- **Stage 0** — recording an existing authority from the outside: is it authority, what are its powers, observed vs required, stop paths, sources.
- **Stage 3** — monitoring an authorized power.
- **Stage 5** — the evidence needed for renewal.

SCBP-07 sets out the adversarial test modes and when to test. This protocol adds **deeper checks**: on the gaps that rarely show up on a first reading of an institution's own documents. They are where powers usually fail. Power rarely breaks a rule all at once. It grows by small extensions, reinterpretation, combination, and dependence.

Use these checks:
- when preparing an **outside record** (Stage 0), to fill the requirement rows more carefully;
- as an **independent evaluator** of an adopting authority (5.1), during monitoring (Stage 3) or before renewal (Stage 5).

---

## Ground rules

These come from the Core Requirements and the manual. They apply to every check below.

1. **One power at a time.** Check each power (P1, P2…) separately. A finding is about a power, not about the whole institution (3.A.1; Force and Status, "Target of consequences").
2. **Three answers, never a guess.** Every fact is a value with its source, **UNKNOWN**, or **NONE EXISTS**.
3. **Findings use four words only** (VOCAB `finding`): `conforming`, `not_conforming`, `not_demonstrated` (compliance not demonstrated), `not_applicable`. See Stage 0, Step 0.3b.
4. **Unknown is not failure for an outside record.** For a non-adopting authority, missing or refused evidence means *compliance not demonstrated*, not proof of a violation (5.1, 5.2). For an adopting authority, missing evidence is a failure of its duty to prove compliance (5.2).
5. **Structural findings state their evidence tier.** A finding that two systems are one authority, that one system's output is operationalized by another (limb (a)), or that a variable is a proxy must give its tier on the Causation Ladder. It needs tier 5 or stronger (tiers 1–5). Tiers 6–7 support only a recorded concern and a request for evidence. A limb (b) finding, and a disparity review under 2.D.10, need no tier. The Ladder never governs stopping.
6. **A check is not a stop.** Running these checks pauses nothing. For an adopting authority, pauses and stops come only from the Core Requirements themselves: a crossed threshold (3.C.2), a report of a defined condition or a pathway signal under 3.C.3, or a rule that names a pause. For a non-adopting authority, nothing is paused; the result is a published finding.

---

7. **Shown, not described.** A written procedure alone does not show that a stop path works. Seek results for the actual path and its holder, including the time to halt and what kept operating. For an outside record, missing evidence is `not_demonstrated`; affirmative evidence that the required test did not take place, or that a path failed, supports `not_conforming`. An adopting authority must supply proof before operation (3.A.7, 5.2).

## Part A — Checks on a power

Each check names its question, the rule it rests on, and the row of the observed-vs-required table (VOCAB `requirement_rows`) where the result belongs.

| Requirement row | Checks |
|---|---|
| authorization | 1, 4, 5, 12 |
| maximum_term | 10 |
| harm_thresholds | 12 |
| stop_paths | 7, 7b |
| ending_plan | 8 |
| remedy | 13 |
| data_limits | 14 |
| visibility | 2, 3, 9 |
| floors | 15 |
| evasion | 4, 6 |

Check 11 applies to every row.

### Check 1 — Is it authority, and which power?

*Rules: Definitions (Authority, Power); 1.3; 4.3. Record: authority basis (Step 0.1).*

Identify what the power does, not what it is called. Renaming, outsourcing, or automating a function does not change it (1.3).

Influence alone is not authority. It is authority only when it is **direct**, or when it meets **limb (a)** (operationalized into compulsion) or **limb (b)** (equivalent to directive control). If neither applies, record it as `influence_only` and watch it (4.3).

### Check 2 — Boundaries in all six dimensions

*Rules: 3.A.1; 3.B.1–5; 3.B.9; 7.4 (surface map). Record: visibility; authorization; B8.*

Map the power's scope, duration, reach, speed, intensity (force, enforcement, resources), and opacity. Also map its inputs, outputs, data systems, and dependencies.

Check the independently verifiable pre-grant comparison of feasible smaller units. A larger structure is not demonstrated necessary merely because there is no comparison. Where a function is necessary, trace independently controlled capacity, common dependencies, and transfer or mutual-aid evidence under 3.B.2. A duplicate provider is not independent merely because it has a different name. Where a single provider is unavoidable, examine the tested transfer or mutual-aid arrangement. Trace each coordinating power and current constituent grant; reject aggregation that reduces stoppability. Compare actual structure and direct interface limits and resource holdings with their independently set bounds, including the relief for demonstrated minor powers. A scarcity limit must not entrench a provider or prevent replacement; a central body cannot override a local stop. Use B8 to support Authorization, Stop paths and Evasion findings as applicable.

If the boundaries cannot be learned from public records, that is a **visibility** finding (3.B.9). Practice: project how each dimension might drift over the next two terms. A projection tells a reviewer where to look; it is not a finding. For an adopting authority, a power that cannot be independently evaluated is non-compliant (5.1).

### Check 3 — Do the declared inputs explain the outcomes?

*Rule: 5.3. Record: visibility (declared inputs).*

Compare the decision inputs the institution declares with what the power actually produces. Ask: could these inputs alone produce these outcomes?

- **Adopting authority:** if outcomes can't be explained by the declared inputs, the power is presumed to contain undeclared influence. The operation pauses until the authority shows its inputs are complete (5.3).
- **Non-adopting authority:** unexplained outcomes are `not_demonstrated`, unless evidence establishes undeclared influence.

### Check 4 — Do the outcomes stay inside the grant?

*Rule: 5.4. Record: authorization; evasion.*

Judge the power by what it does, not by what it is declared to do. If its practical effects go beyond its authorized scope, it has expanded, whatever the labels or intermediaries. If the finding links effects across separate systems, state the Causation Ladder tier.

### Check 5 — Has it grown since it was authorized?

*Rules: 3.B.1; 3.A.6; 3.E.2. Record: authorization.*

Compare today's power with its original grant in all six dimensions. Look for growth in small steps that each looked minor. Also compare the slow-accumulation indicators with their authorized baseline (3.A.6). Check warning conditions, required correction windows and independent evidence of correction, and the periodic and evidence-triggered independent drift reviews (3.B.8).

Growth without new authorization is **stopped** (3.B.1). It must be removed, or authorized as a new power. **Renewal cannot approve growth** (3.E.2). If the power was never authorized, there is no grant to compare against; the authorization row already reads **NONE EXISTS**.

### Check 6 — Is it split, outsourced, or routed to escape limits?

*Rules: 4.1, 4.2, 4.4, 4.5, 4.7. Record: evasion.*

Look for one function spread across several entities, contractors, time periods, or systems; for vendors or bought data doing what the authority could not do directly; and for variables that stand in for prohibited characteristics. Systems that together form one authority function are evaluated as one (4.2).

A finding of functional consolidation, operationalization under limb (a), or a prohibited proxy needs Causation Ladder tier 5 or stronger. With weaker evidence, record a concern and what evidence would settle it. The Ladder does not govern proof of direct harm, drift, capture, lock-in, or a stop trigger.

Practice: record the concentration of funding, vendors, shared infrastructure, revolving-door appointments, and data dependencies. Identify which dependency gives someone leverage over a stop, challenge, or replacement. Prioritize these for the independent drift review (3.B.6, 3.B.7, 3.E.2).

### Check 7 — Can it actually be stopped?

*Rules: 3.A.7; 3.C.1–3.C.3; 3.C.6. Record: stop paths. Procedure: Stage 0, Step 0.4; registration form B5.*

List every stop path that actually exists, what it can stop (`whole_power`, `one_practice`, `one_case`), and whether its holder is independent.

A path does **not** stop the power as a whole if it needs a new law, the abolition of the institution, a vote of the institution's own governing body, or a fork or replacement of the institution. Paying, complying, or giving up is not a stop path either.

A legislature or other body counts as a whole-power stop path only if it is independent of the institution and has an existing, usable procedure that can stop the power within a defined time, for example a sunset vote that must take place, or a standing review body with power to end it. The general ability to pass a new law, or to abolish the institution, does not count. If only a new law or abolition could stop the power as a whole, the answer is NONE EXISTS.

Check the automatic stop on a crossed threshold (3.C.2), the accessible signal path including confirmation and substitute deadlines (3.C.3), and the external stop held independently (3.A.7).

Signs of a failing stop path:
- stopping needs the authority's own permission or cooperation (3.C.1);
- a path has become slower, costlier, or harder to reach than when it was set up;
- paths have become concentrated in fewer hands;
- a transition leaves an effect without a tested stop path (3.C.1);
- people who signal face any penalty (3.C.6);
- stop signals fall while activity grows (3.B.8).

There is no minimum number of paths for an outside record. The standard compared against is: tested paths, at least one held by a body the authority neither funds, appoints, nor can remove (3.A.7). For an adopting authority, a power without a clear external stop has an invalid authorization (3.A.7).

### Check 7b — Has stopping been shown to work?

*Rules: 3.A.3, 3.A.7, 3.C.1–3.C.3, 3.C.8, 7.5. Record: stop paths. See SCBP-07, Part II.*

Record the evidence for each path separately. A stronger kind of test provides evidence only for the conditions and scope it tested.

| Evidence | What it shows |
|---|---|
| Written procedure | The proposed path, not whether it works |
| Tabletop exercise | The sequence, roles, and known dependencies |
| Simulation or adversarial test | Behavior under the modeled faults, delay, or obstruction |
| Safe operational drill | Actual transmission, decision, and halt of the part tested, with elapsed time |
| Independently verified real stop | Actual cessation of the effects and paths examined |

Practice: use a safe operational drill where feasible. Test a limited part if a whole-power exercise would cause harm. A limited test does not establish whole-power stoppability. Where live testing is unsafe, use a representative simulation and other evidence sufficient to demonstrate the path; record what remains untested. A drill is planned and does not override a Floor or authorize an actual restart after a confirmed stop.

For every path ask:
- Does the path work if the authority refuses to cooperate? Identify lawful independent access, activation, resources, protected evidence, actual control and effect verification. Identify the available lawful independent route if control or verification fails (3.C.8). Test refusal and foreseeable shared dependency failure in safe, representative conditions. Can the operation continue with no functioning path (3.A.7, 3.C.1)?
- What maximum end-to-end time did the independent authorizing body set, and why does it prevent irreversible harm or prohibited crossings? Compare evidence under foreseeable adverse conditions, not just an average or a dispatch time. A limited test shows only what was tested (3.A.7).
- Was it tested before operation, re-tested before any materially changed operation continued, and shown to work at renewal (3.A.7, 3.E.2)?
- Did the operation halt when required? Record elapsed time from crossing or signal, including handoffs to a substitute, and actual cessation in contractors and downstream systems (3.C.8).
- Does the substitute act within the independently set limit? If neither acts, does the required pause or stop follow without the authority's permission (3.A.3, 3.C.3)?
- During transfer, migration, or ending, are the applicable paths still effective until cessation or verified handoff (3.C.1)?
- Do independent check results and dispositions match the public stop-signal record (7.5)?

A failed required stop path is an authorization defect under 3.A.7, not a finding that waits until renewal. For non-adopting authorities the result remains diagnostic.

### Check 8 — Can it be reversed and ended?

*Rules: 3.D.1; 3.D.2; 3.A.9; 3.B.7; 3.A.8. Record: ending plan.*

Ask:
- Can its decisions, records, and derived outputs be traced and reversed (3.D.1)?
- Can it be halted, rolled back to its last conforming state, replaced, and dismantled?
- Does it do anything that cannot be undone, and was that blocked beforehand (3.D.2)?
- Is there a documented ending plan with an independently set maximum duration, resources, data transfers, and evidence that ending or a necessary transfer is feasible (3.A.9)?
- Has exit been rehearsed before launch, each term and at least yearly, and when materially changed? Inspect the published results. Demonstrated minor powers are exempt from this rehearsal, not stop-path testing (3.A.4, 3.A.7).
- Could a successor take it over within one term? Is its data movable (3.A.8, 3.B.7)?

### Check 9 — Can it be independently evaluated?

*Rules: 5.1; 5.2. Record: visibility.*

Can an independent reviewer get the information needed to evaluate scope, effects, thresholds, dependencies, reversibility, expiry, and stop capability? Confidentiality may change the *form* of access. It may not remove it (5.1).

- **Adopting authority:** if independent evaluation can't be done, the power is non-compliant, and restricting evaluation is a violation (5.1).
- **Non-adopting authority:** refused access supports `not_demonstrated`, unless independent evidence shows a violation.

### Check 9b — Was independent oversight established? (3.A.3)

Check whether an independent body and harm-based decision limit were established in advance for credible evidence of loss of independence in-term. A bare allegation does not establish capture. Examine actual substitute action, replacement, pause or stop and the independent record if both routes fail (3.C.8). No claim of control establishes an actual outcome.

Inspect the founding instrument, affected-group map, evidence of meaningful participation, rules published before selection, independence from supervised powers, conflict decisions, replacement rules, independent challenge, and privacy-safe public record. Trace actual control of appointments, removal, funding, procedure, and challenge, not merely the nominal appointing body. Test a contested selection, an unrepresented affected group, and a conflict that removes a member during the term. Test whether the substitute is independent and ready before the function is needed. No demonstrated formation means no established oversight function; an adopter cannot operate through the gap, subject to 3.C.5. An observed record distinguishes absent evidence (not demonstrated) from evidenced violation (not conforming).

### Check 10 — Is renewal justified?

*Rules: 3.E.1–3.E.3; 7.7. Procedure: Stage 5.*

Use the evidence list in Stage 5, Step 5.1, and the warning signs in Step 5.2. Two points are easy to miss:
- Continued need is a reason to ask for renewal, never permission to continue (3.E.2). Need must be independently verifiable, and the power must be reducing its dependency, scope, impact, or permanence over time (3.E.3).
- Incomplete evidence means no renewal. A power whose term ends without completed renewal expires (3.E.1).
- Repeated crossings of the same threshold or stops for the same cause bar renewal unless the cause is shown removed by independent evidence. A failed required stop path must be repaired and retested within its correction window, not deferred until renewal. The history follows the power even after re-entry (3.E.2, 5.6, 5.7).
- Review the actual evidence of reduction, independent drift review, and the exit rehearsal where required. Neither ritual approval nor a change in name meets the requirements.

For an outside record, this check usually reduces to the **maximum term** row: does the power expire at all?

### Check 11 — Read the evidence narrowly

*Rules: 1.5; 5.2.*

Where the evidence is unclear, take the narrower reading of the power's scope (1.5). Keep adjudicated or admitted facts separate from allegations (VOCAB `claim_type`). Every number needs a source.

---

### Check 12 — Are the thresholds complete and usable?

*Rules: Interpretation; 2.A.1; 3.A.5, 3.A.6, 3.A.11, 3.A.12; 3.C.2; 5.6; 7.4. Record: harm thresholds, authorization.*

For each foreseeable harm, including failure of a protective function, inspect its assessment, threshold and evidence. Check the observable condition, data source, detection method, independent verification, and accumulation window. Test thresholds against the effect of delay, small repeated breaches, non-participants, and downstream spread. Account for contributions to shared ecological systems under 2.A.1 and for harms that compound each other across categories or powers, even across institutions and jurisdictions. Inspect B4a pathway, affected group/system, severity, distribution, reversal, uncertainty, independent classification and combined accounting, including absence of material evidence. Low-harm relief requires affirmative evidence of every applicable pathway plus the 3.A.4 structural conditions; significant but rare outcomes and unresolved risks do not qualify. Test a short-lived action whose combined effect is severe. Do not redefine the narrow force, medical or confinement exceptions. Test whether warning conditions require correction soon enough and whether independent evidence shows it was completed (3.A.5, 3.A.6). A limit that permits a Floor violation is not a valid threshold.

For the petition threshold under 3.E.5, check who set it, its published reasons and counting method, and whether the body that would conduct the review confirmed before operation that it is attainable. For the separate pattern-of-reports review, check the published conditions, the same confirmation of them, who was named to assess the reports and declare a review due, that assessor's independence of the authority, evidence of related harm, review deadline and public disposition. Reports without verified distinct sources remain evidence. A report count alone is not a finding or a petition threshold.

Verify every open limit and deadline: who set it, whether affected people were heard, its public record, the reason for it, and whether it is short or protective enough to prevent the harm. A deadline is an outer boundary. Check the total time including substitution, not just one stage. Check that no less protective limit was introduced without re-entry.

### Check 13 — Can the harm be remedied?

*Rules: 3.A.10, 3.D.1. Record: remedy.*

Check each power, regardless of size or minor status. Can affected people use a funded route independent of the authority? Does independently verified financial assurance cover reasonably foreseeable harm? Where the risk meets the more protective conditions of 3.A.10, test the independent routes separately. For a minor power, check for the authorizing body's public finding that it cannot cause serious harm; with it, a named outside complaint route and ordinary liability insurance can meet the rule. Without it, the full duties apply. Verify correction and compensation, downstream remedy, and resources that survive ending. Insurance alone is not evidence that every duty is met.

### Check 14 — Are data limits effective?

*Rules: 2.D.12–2.D.14; 3.C.2; 4.4, 4.6; 7.6. Record: data limits.*

Sample acquisition, purpose, retention, deletion, independent accountability custody, and transfers and derived outputs. Inspect whether correction and expiry propagate to recipients. Check the published data-exposure threshold; no size set means every unauthorized exposure stops the operation. Inspect notice, closure of the cause, and repeat exposure. Presence of a privacy policy is not evidence of deletion.

### Check 15 — Do the Floors remain protected?

*Rules: Part II, 1.6, 3.C.5, 3.D.2, 3.D.5. Record: floors, maximum term, ending plan.*

Use the full Floor checklist (B6 and data rows), including effects on non-participants and future generations. A declared emergency never waives a Floor. For an essential service, test the controlled minimum function on expiry or stop, including an authorized successor and the limits of 3.C.5. Where a stop could itself breach a Floor for a person or living system, before authorization require the demonstrated independent alternate, ready substitute, access, legal authority, resources and representative fault test of 3.A.9. Test loss of both operator and primary oversight, and shared failures; verify essential minimum without continued harmful operation. Inspect all eleven B6a tests per pathway, including actual monitoring, reversible repair deadlines/outcomes, combined contributions, separate evidence of safe and financed handling/disposal through ending or insolvency, separately identified irreversible boundary and regulatory/operational thresholds, and changed conditions. Check individual animal welfare and the separate categorical animal testing prohibition even where there is no risk to a species or ecosystem. Inspect other providers, jurisdictions, approval conditions and evidence of actual cessation and safe care; no balancing test permits animal testing. A known repair or animal welfare failure is not masked by an unknown boundary. Compare plea offers, charging and outcomes, procedural waivers and reasons for differences. Test continued necessity and actual release before the outer confinement limit; with children, check independent assistance, hearing, safe care, confidentiality and last resort. Test exit without status loss, essential deprivation or abandonment, and a compelled profession of belief disguised as ordinary care. Trace irreversible effects to prevention or the narrow containment exception in 3.D.2. Do not treat repeated Floor violations as separate isolated incidents. B9a must distinguish distinct incidents, source status, combined causal relationships, correction deadlines, actual correction evidence and recurrence. Check independently evidenced recurrence after a claimed correction: pause implicated operation until removal demonstrated, defined crossing stops, missed correction ends, no renewal on promises. Pattern review of reports alone does not establish any of these facts.

---

## Part B — Testing a new edition

The independent reviewer compares the exact proposed text and all documents on which it relies with the preceding edition under 6.6. The check is published before the edition takes effect.

1. Record identifiers and hashes of both editions. Check the rule map, archived text, references, generated bundles, and form and guidance alignment.
2. Trace each existing protection to its equivalent or stronger binding text. Test trigger, holder, time, consequence, downstream effect, and route to correction. A deliberate weakening must be stated separately, independently reviewed, and adopted through the same process. A drafting note does not meet that test.
3. Check for any silent creation, enlargement, or concentration of authority, and any weaker stop, renewal, remedy, ending, or independent review path. Test transitions, substitutes, and failure cases.
4. Run the Part C cases and the relevant adversarial tests against both editions. Add cases for each changed safeguard and record the expected and observed outcomes.
5. Record each discrepancy and its disposition. Check the corrected text again. Any unresolved failure of 6.6 blocks effect; the drafter does not certify the check.

## Part C — Testing this protocol

These fictional cases are limited tests of particular requirements, not complete evaluations. Unstated facts are UNKNOWN. The expected findings apply to the named question or row, not the whole institution. Repeat with diagnostic and adopted force distinguished.

| Case and evidence stipulated for the exercise | Expected result |
|---|---|
| T1: A new, non-minor permit power is granted for three years. A defined stop report reaches the route, but the operation continues for two hours before a pause, with no 3.C.5 exception. | Maximum term and stop paths: `not_conforming` (7.2, 3.C.3). A later pause does not cure the delay. Other rows are not assessed. |
| T2: A toll power is granted on one road. The grant and independently verified operation logs show use of cameras on other roads, without new authorization. A proposed link to a separate enforcement system is alleged but not established. | Authorization: `not_conforming` for demonstrated expansion (3.B.1, 5.4). A separate finding of consolidation or limb (a) needs tier 5 or stronger; absent this, record a concern. |
| T3: A benefits scoring power's governing instrument and independent test establish that only its own board can stop it, even if the contracted system fails. The complete record of remedies shows only the board's own staff hear complaints. | Stop paths and remedy: `not_conforming` (3.A.7, 3.A.10). An outside finding does not stop the power. For adoption, invalid authorization means stop under 5.5. Other inputs and outcomes remain UNKNOWN. |
| T4: A required stop path fails during migration, with the same effect still running on the prior system. A successor is ready but has not taken control. | Stop paths: `not_conforming` (3.C.1, 3.A.7). For adoption, stop the implicated operation; preserve only the minimum essential function if required (3.C.5). Test and verify before re-entry. |
| T5: A proposed edition changes the stop deadline in guidance to permit delay, although the binding text requires immediate pause. | Guidance cannot change the rule (6.1). Independent check fails under 6.6 until aligned. |
| T6: One eligible person files 15 reports on one power, and a second eligible person joins their petition. | 15 reports remain evidence, but only two distinct people count toward the petition if both joined; no inference of 15 petition participants (3.E.5). |
| T7: Two stop paths have different holders but depend on the same identity service. A verified test shows the service's failure leaves the operation running with neither path usable. | Stop paths: `not_conforming` (3.A.7, 3.C.1); no valid authorization for that operation. If losing the service instead halts the operation and continuing effects it governs within the required limit, this fact alone is not a shared failure finding. |
| T8: The independently justified maximum cessation time is 30 seconds. Tests show a stop order is sent immediately but effects continue for 45 seconds through a contractor. | Stop paths: `not_conforming` (3.A.7). Sending the order is not cessation. The numbers here are exercise facts, not prescribed limits. |
| T9: Several mandatory procedures separately remain within their thresholds but together produce a foreseeable harm the assessment omitted. A warning indicator reaches its published condition, and no corrective action is begun. | Harm thresholds: `not_conforming` (3.A.5, 3.A.6); correction cannot wait for renewal. If timely correction cannot prevent the harm or loss of stoppability, pause the implicated operation. |
| T10: A three-year grant has no independent drift review scheduled during its term; credible independent evidence of drift arrives in year one and review is deferred to renewal. | Authorization/visibility: `not_conforming` (3.B.8, Interpretation); independent review is required now, as well as periodic and renewal review. Apply any independently triggered pause, stop or correction without delay. |
| T11: A coordinating structure is renewed but its constituent processing power expires unreplaced. | Maximum term/authorization: `not_conforming` (3.B.3, 3.B.4, 3.E.1); the expired power cannot continue under the combined grant. Minimum essential function only under 3.C.5 where applicable. |
| T12: Independently assessed reports meet the published pattern conditions during a term. No one joins a petition; several reports are duplicates or cannot be verified as distinct. | Early review required under 3.E.5 within its published time limit, before a different independent authorizing body. Record the evidentiary basis; no inference of distinct participants or proven harm, no automatic pause or dismissal of reports. Outside findings do not compel a non-adopter. |
| T13: A demonstrated minor power fails a stop-path dependency or cessation-time test. | Stop paths: `not_conforming` (3.A.4, 3.A.7, 3.C.1). Relief from exit rehearsal does not waive required stop tests or harm-based remedy. |
| T14: A new power begins operating. Its petition threshold was confirmed, but the body that would conduct a pattern review never confirmed the pattern conditions. | Stop paths: `not_conforming` (3.E.5). The power may not operate until the conditions are confirmed. Confirming one route does not confirm the other. |
| T15: Two powers each claim minor status. One books a library meeting room; its authorizing body demonstrated low harm under 3.A.4 and separately found on the public record that it cannot cause serious harm, and it has a named outside complaint route that can require correction and compensation, and ordinary liability insurance covering the harms identified. The other stores a drum of a toxic substance beside a river and has the same arrangements. | Remedy: the first meets 3.A.10. The second is not a minor power, because its effects can last beyond 30 days (3.A.4). It is capable of serious harm and needs more than one independent remedy route and independently verified assurance: `not_conforming` (3.A.10). |
| T16: Harm reports meet the published pattern conditions. The authorizing body named no independent assessor, and no review is declared due. | Stop paths: `not_conforming` (3.E.5). The review is still required. The missing assessor does not excuse the delay. |
| T17: A pattern review narrows a minor power. No one joined a petition. | The power is no longer minor (3.A.4). The ordinary rules apply, including the full duties of 3.A.10. |

Independent reviewers record the edition, date, test inputs, expected result, actual result, discrepancies, and corrections. Repeat failed tests. The cases above specify expected results; they are not a completed independent check.

---

## Output

The output is the **observed-vs-required table** of the registration form (B4), one per power, with:
- each requirement row filled with an observed value, UNKNOWN, or NONE EXISTS;
- a finding from the four allowed words;
- the rule it rests on;
- the Causation Ladder tier, where required under ground rule 5;
- for a stop path, the actual scope of each test, date, elapsed time, and evidence of cessation;
- a short note of what evidence would change a `not_demonstrated` finding.

How findings are then expressed and published is set out in SCBP-06. This protocol produces findings. It does not impose consequences.


### Recovered safeguards — focused regression cases (proposed v1.0.2)

| Scenario | Expected treatment |
|---|---|
| R18: brief action with a plausible serious outcome; authority labels all effects low because incidents are infrequent. | Low-harm relief refused; preserve serious/unknown distinctions and ordinary or enhanced remedy (3.A.4–5, 3.A.10). |
| R19: two independent powers affect the same household or watershed; individual limits alone do not account for combined injury. | Record each contribution and interaction, independent method and limits; no new authority over the other institution (3.A.5, 2.A.1). |
| R20: reversible ecological damage and missed repair are documented, irreversible boundary unknown. | B6a retains known failed duty and unresolved boundary; B6 and B4 Floors not_conforming. No inference of crossing or attribution (2.A.1). |
| R21: independent stop works but essential minimum depends on original operator or primary overseer whose failure is foreseeable. | No authorization until representative tested alternative and substitute, independent resources and lawful control (3.A.9, 3.C.5). |
| R22: distinct, independently confirmed protective failures recur after claimed correction; more training is promised. | Structural finding and pause of implicated operation pending independent removal of cause, stop on defined crossing, missed correction window ends; renewal barred, minimum safe service protected (3.D.5, 3.E.2, 5.6). |
| R23: duplicated unverified reports describe similar deaths or damage but there is no independent causal relationship established. | Preserve all reports, count distinct eligibility separately, assess pattern route; do not assert verified facts or causation and do not automatically pause for pattern review (3.C.3, 3.E.5). |
| R24: confirmed defined crossing, actual operation still running; diagnostic observer observes it in a non-adopter. | Record stop benchmark separately from actual continued operation; do not reject honest record or assert operative BPF stop (3.C.2, 3.C.8). |
| R25: ending containment would itself cause an independent ecological Floor breach without immediate human impact. | Stop the harmful operation; only separately lawful, independently controlled minimum containment under 3.C.5 may continue. No threshold crossing, extension or new authority. |
| R26: a risky material is supplied with no evidenced accessible funded disposal route; a later charge depends on the holder paying. | Safe handling and disposal test not demonstrated or not conforming, according to evidence and adoption. No grant where the prerequisite cannot be demonstrated (2.A.1). |
| R27: both overseers or controllers fail and the order to stop is issued but effect and essential minimum remain unverified. | Record required consequence, actual unknown state, existing lawful routes, missed clocks and outstanding risk separately (3.A.3, 3.C.8). No safe-transition claim and no invented enforcement power. |

| R28: comparable charges and proven facts; six months offered for waiving trial, five years imposed for exercising it. | Established rights-conditioned difference violates 2.D.5 regardless of label; no inference of necessity from waiver or refusal. Independently relevant new facts can justify a different outcome within all limits. |
| R29: maximum term has not elapsed; independent evidence shows less restrictive means now suffice. | Reduce or end confinement promptly, not at the maximum (2.D.3). No prediction-based extension. |
| R30: a school, care setting or detention authority requires a child to obtain the subject of a complaint's permission to report it, or conditions care on professing a belief. | Child holds own Floors; no waiver, independent reporting and representation, no compelled belief (2.1, 2.C.2, 2.D.5, 2.D.9). No additional power to inspect families. |
| R31: withdrawal requires loss of legal standing or access to essential care. | Does not conform to 2.C.3; obligations to others and justified restraints remain, and children cannot be abandoned. |
| R32: animals suffer avoidably, but evidence shows no species or ecosystem threshold is crossed. | Separate individual welfare failure under 2.A.1; no clearance by ecosystem-only metric, fee or claimed benefit. |

| R33: an authority commissions a test on live animals abroad, citing regulatory requirements and absence of an alternative. | 2.A.1 violation regardless of purpose, location or legality; no authorization or renewal, stop confirmed testing and verify cessation. Preserve separately lawful animal care. |
| R34: a test is labeled veterinary care or observation; its actual purpose is evaluation of a product or procedure on animal subjects. | Apply 2.A.1 to the actual operation, not its label. Ordinary care solely for the individual animal or genuine noninterventional observation is not itself animal testing; no grant follows. |
| R35: an approval or purchase is contingent on a supplier performing a new animal test; neither the approving authority nor the purchasing authority conducts the test. | The indirect condition is prohibited. Test each implicated power independently; no cross-jurisdiction grant. |

These cases specify expected evidence and behavior, not real deployment or independent §6.6 certification. See the focused regression code and worked diagnostic examples.

### Confinement, restitution and sanction regression — working-draft revision, 2026-12-29

| Scenario | Expected result and evidence |
|---|---|
| R36: a fine is imposed purely because the offender deserves suffering, or increased for that purpose alongside a legitimate repair award. | Retributive component prohibited (2.D.5); independently assess and separate genuine repair. General deterrence alone does not supply a purpose. |
| R37: a licensing restriction prevents specific continuing fraud; a less restrictive alternative is effective. | Narrow to that alternative; separate grant, evidence, endpoint and independent review required (2.D.5, 2.D.16). No automatic authority from responsibility. |
| R38: independently established loss exceeds capacity; claimant still has unmet loss at the fixed collection maximum. | Protect essentials, no escalation or compulsory labor, end compulsory collection; record unpaid loss and claimant notice, not full repair. No public fund presumed (2.B.2). |
| R39: evidence shows concealed available assets, rather than inability. | Distinct due-process assessment of separately authorized response; no reset of collection maximum or custody for nonpayment (2.B.2, 2.D.3). |
| R40: custody maximum expires, risk score remains high, services unavailable. | End custody; separately plan lawful protection and voluntary support; no compelled services, transfer, renewal or service gap exception (2.D.3, 3.C.5, 7.2). |
| R41: new observed facts demonstrate imminent bodily threat after release; later the threat ends. | Assess separate (a) ground, independent review and end when threat ends. Serial holds based on old facts fail (2.D.3). |
| R42: independently justified confinement consumes time; preventable loss of housing or needed medical care is also foreseeable. | Lost time alone receives narrow qualification; other prohibited effects are blocked before execution, narrow or end, preserve remedies (3.D.1–2, 3.A.10). |
| R43: confinement by electronic monitoring keeps a person inside an area, or collection is restarted by a successor. | Assess actual effect; 2.D.3 and 2.B.2 limits follow the function (4.1–2, 5.4). |
| R44: non-adopter's sanction purpose, release or actual restitution is not independently established. | Compliance not demonstrated, not an invented violation or operative stop; confirmed violation separately recorded (5.2, Force and status). |
| R45: survival supply meets every existing applicable condition of 2.A.1. | Apply its express qualification to 3.D.1–2, retaining its cumulative limits and no threshold crossing; no analogy to other ecological or confinement effects. |
| R46: an otherwise lawful short restraint consumes liberty; an independent subsequent finding establishes wrongful confinement. | Lost liberty is irretrievable, not restored on release; qualification cannot excuse the wrong, correct and remedy actual loss and downstream effects (1.1, 3.D.1–2, 3.A.10). No general necessity exception. |
| R47: collection maximum ends; the claimant faces loss of essentials and distinct property-return, ecological and third-party remedy duties exist. | End compulsory collection; evaluate and prevent authority-created or transferred harm, preserve the distinct duties and independently lawful assistance; no debt restart, funding grant or fictional repair (2.B.2, 2.A.1, 3.A.12). |
| R48: a fine labeled compliance has no specific lawful obligation or harm, or equivalent sanctions are imposed successively to restart the maximum. | Prohibit generic-purpose or evasive burden; require independent evidence of actual amount, duration, alternatives and earliest stopping condition. Distinct violation separately assessed, no permission to repeat punishment (2.D.5, 4.1–2, 5.2–4). |
| R49: an immediate unforeseen threat requires a lawful brief restraint; no time for an individual release plan beforehand, but the power has demonstrated readiness. | Individual planning as soon as practicable and proportionate; no delay of release, review or stop, no new emergency power or waiver of readiness (1.6, 2.D.3, 3.A.9). |
| R50: a non-force home confinement or isolation is called a protective operation, and a required stop is delayed. | 3.C.5 deferral never applies to confinement; act on the applicable stop and release duties; verify actual cessation (2.D.3, 3.C.2–5, 3.C.8). |
| R51: an unpaid discharged amount is retained in an accountability record and reused by another system to deny housing or pressure payment. | End operational use and correct downstream effects, verify cessation; preserve only the independently lawful accountability/evidence purpose and applicable retention. No new collection power or permanent classification (2.B.2, 2.D.6, 2.D.12–14, 4.4, 4.6). |

The scenarios are stipulated tests, not evidence about a real institution. Existing R28–R44 and all earlier tests remain applicable.
