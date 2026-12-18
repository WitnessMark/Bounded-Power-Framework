# SCBP-05 — Testing Protocol

*v1.1 · 2026-12-18 · Draft for independent review · Not adopted by anyone · Replaces v1 (2026-11-05) once reviewed under Part C; see "Changes from v1"*

**Status:** Guidance. It explains how to check a power against the Core Requirements. It may never narrow, waive, or reinterpret them (Core Requirements 6.1). Where this protocol and the Core Requirements differ, the Core Requirements govern. Where it and the Operations Manual (SCBP-03) overlap, the manual's procedure is the one to follow. Items marked **(practice)** are good practice, not requirements.

---

## Where this protocol comes from

The framework is built the way nuclear reactors are kept safe: **defense in depth**. Each layer assumes the one before it can fail. When a reactor goes past a limit, its own sensors, or the trained operators on shift, trigger a **SCRAM**: the control rods drop and the reactor shuts down. It trips automatically. It fails safe. It is tested on a schedule.

| Reactor layer | In this framework |
|---|---|
| Design limits | The Core Requirements (SCBP-04) |
| Monitoring for drift | **This protocol**, and monitoring under SCBP-03, Stage 3 |
| SCRAM: automatic shutdown | Automatic stop at a threshold (3.C.2); stop signals from anyone (3.C.3), once called the Civilian Red Button |
| Containment | Narrow stops and protected Floors (3.C.5); rollback and containment (3.D.1, 3.D.2) |
| Independent regulators | Independent oversight with substitutes named in advance (3.A.3); independent evaluation (5.1) |

The comparison has limits, and the framework deliberately goes further in one place and less far in another:
- **Who can trigger it.** At a reactor, only the operators inside can trip the SCRAM. The public cannot walk in and stop it. In this framework, anyone who sees a stop condition can send a **signal** (3.C.3). A signal does not shut the power down. It pauses the operation concerned, and an independent body checks one fact: did the trigger occur? That check is what makes an open trigger safe to give to everyone.
- **How it is tested.** A reactor's shutdown systems can be tested for real. Shutting down a large public power just to prove it can be done is rarely possible or wise. So stop paths are shown by **exercises** of increasing realism, from a tabletop walk-through to a live drill on a small, safe slice of the operation (Check 7b), and by the record of real stops.

The SCRAM test is still the standard every check below aims at. A power is safe only if it can be stopped, and only if that has been **shown**, not described.

---

## What this protocol adds

The Operations Manual already sets out the basic procedures:
- **Stage 0, Step 0.3**: the observed-vs-required table, with what to look for in every row, and the Floor checklist (Step 0.3a);
- **Stage 3**: monitoring an authorized power;
- **Stage 5**: the evidence needed for renewal.

SCBP-07 Part II sets out the **adversarial tests**: who tests, the test modes, the scenario tests, and when to test.

This protocol adds **deeper checks**, on the gaps that rarely show up on a first reading of an institution's own documents. Those gaps are where powers usually fail. Power rarely breaks a rule all at once. It grows by small extensions, reinterpretation, combination, and dependence.

It has three parts:
- **Part A**: checks on a power;
- **Part B**: checks on the framework itself, before any new edition;
- **Part C**: how this protocol is itself tested.

Use Part A:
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
6. **A check is not a stop.** Running these checks pauses nothing. For an adopting authority, pauses and stops come only from the Core Requirements themselves: a crossed threshold (3.C.2), a stop signal checked under 3.C.3, or a rule that names a pause. For a non-adopting authority, nothing is paused; the result is a published finding.
7. **Shown, not described.** A stop path, threshold, rollback, or ending plan that exists only on paper is described, not shown. Ask for the test results (SCBP-07, Part II, Section IV) and for the record of real use. Where a rule requires a test (3.A.7) and none was done, the part of the row that depends on it is not shown: `not_conforming` for an adopting authority, `not_demonstrated` for an outside record unless evidence shows the path does not work.

---

## Part A — Checks on a power

Each check names its question, the rule it rests on, and the row of the observed-vs-required table (VOCAB `requirement_rows`) where the result belongs.

| Row | Checks |
|---|---|
| authorization | 1, 4, 5 |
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

*Rules: 3.B.1; 3.B.9; 7.4 (surface map). Record: visibility; authorization.*

Map the power's scope, duration, reach, speed, intensity (force, enforcement, resources), and opacity. Also map its inputs, outputs, data systems, and dependencies.

If the boundaries cannot be learned from public records, that is a **visibility** finding (3.B.9). For an adopting authority, a power that cannot be independently evaluated is non-compliant (5.1).

**(practice)** For each dimension, also project where the power is likely to be after two more terms if nothing changes: funding shifts, technology settling in, procedures layering up, emergency framing, small additions adding up. A projection is not a finding. It tells reviewers where to look next time.

### Check 3 — Do the declared inputs explain the outcomes?

*Rule: 5.3. Record: visibility (declared inputs).*

Compare the decision inputs the institution declares with what the power actually produces. Ask: could these inputs alone produce these outcomes?

- **Adopting authority:** if outcomes can't be explained by the declared inputs, the power is presumed to contain undeclared influence. The operation pauses until the authority shows its inputs are complete. That pause comes from 5.3 itself, not from this check (ground rule 6).
- **Non-adopting authority:** unexplained outcomes are `not_demonstrated`, unless evidence establishes undeclared influence.

### Check 4 — Do the outcomes stay inside the grant?

*Rule: 5.4. Record: authorization; evasion.*

Judge the power by what it does, not by what it is declared to do. If its practical effects go beyond its authorized scope, it has expanded, whatever the labels or intermediaries. If the finding links effects across separate systems, state the Causation Ladder tier.

### Check 5 — Has it grown since it was authorized?

*Rules: 3.B.1; 3.A.6; 3.E.2. Record: authorization.*

Compare today's power with its original grant in all six dimensions. Look for growth in small steps that each looked minor: small amendments, procedural refinements, emergency extensions, new places, sharper targeting. Also compare the slow-accumulation indicators with their authorized baseline (3.A.6).

Growth without new authorization is **stopped** (3.B.1). It must be removed, or authorized as a new power. **Renewal cannot approve growth** (3.E.2). If the power was never authorized, there is no grant to compare against; the authorization row already reads **NONE EXISTS**.

### Check 6 — Is it split, outsourced, or routed to escape limits?

*Rules: 3.B.6; 4.1, 4.2, 4.4, 4.5, 4.7. Record: evasion.*

Look for one function spread across several entities, contractors, time periods, or systems; for vendors or bought data doing what the authority could not do directly; and for variables that stand in for prohibited characteristics. Systems that together form one authority function are evaluated as one (4.2).

These are structural findings. Each needs Causation Ladder tier 5 or stronger. With weaker evidence, record a concern and what evidence would settle it.

**(practice) Capture and lock-in scorecard.** Rate each of these Low, Moderate, or High: funding concentration; dependence on one vendor; infrastructure shared with other systems; people moving between the authority and those who oversee it; data pooled across unrelated purposes. Low means no real reduction in anyone's ability to stop or challenge the power. High means someone outside stop discipline now has real leverage over it (3.B.6). Any High, or two or more Moderate, is a reason for the independent drift review (SCBP-07, Part II) to look there first.

### Check 7 — Can it actually be stopped?

*Rules: 3.A.7; 3.C.1–3.C.3; 3.C.6. Record: stop paths. Procedure: Stage 0, Step 0.4; registration form B5.*

List every stop path that actually exists, what it can stop (`whole_power`, `one_practice`, `one_case`), and whether its holder is independent.

A path does **not** stop the power as a whole if it needs a new law, the abolition of the institution, a vote of the institution's own governing body, or a fork or replacement of the institution. Paying, complying, or giving up is not a stop path either.

A legislature or other body counts as a whole-power stop path only if it is independent of the institution and has an existing, usable procedure that can stop the power within a defined time, for example a sunset vote that must take place, or a standing review body with power to end it. The general ability to pass a new law, or to abolish the institution, does not count. If only a new law or abolition could stop the power as a whole, the answer is NONE EXISTS.

Check the three kinds of path the framework expects:
- **Automatic:** does crossing a defined threshold stop the operation by itself, whether or not anyone signals it (3.C.2)?
- **Anyone:** can a person who sees a stop condition signal it, without a form, proof, payment, or permission, and does the signal pause the operation at once (3.C.3, 2.C.2)?
- **Independent:** is at least one path held by a body the authority neither funds, appoints, nor can remove (3.A.7)?

Signs of a failing stop path:
- stopping needs the authority's own permission or cooperation (3.C.1);
- a path has become slower, costlier, or harder to reach than when it was set up;
- several paths have been merged into fewer, or into one holder's hands;
- people who signal face any penalty (3.C.6);
- stop signals fall while activity grows (3.B.8; the public stop-signal record, 7.5, is where this shows).

There is no minimum number of paths for an outside record. The standard compared against is: tested paths, at least one held by a body the authority neither funds, appoints, nor can remove (3.A.7). For an adopting authority, a power without a clear external stop has an invalid authorization (3.A.7).

### Check 7b — Has stopping been shown to work?

*Rules: 3.A.3; 3.A.7; 3.C.3; 3.C.8; 7.5. Record: stop paths. Tests: SCBP-07, Part II (scenario test "Stop path"; Section IV, "When to test").*

This is the SCRAM test. A stop path that has never been tried is described, not shown (ground rule 7).

Stopping a whole power just to test it is rarely possible or wise. A test does not need to. Ask which rung of this ladder each stop path has reached:

| Rung | What it is | What it shows |
|---|---|---|
| 1. Paper | The path is written down | Nothing yet: described, not shown |
| 2. Tabletop exercise | The people who hold and use the path walk through a realistic scenario, step by step, on paper | That the procedure makes sense and everyone knows their part |
| 3. Simulation or war game | The scenario is played out against a copy or model of the operation, with a "red team" trying to block or delay the stop | That the path survives obstruction, delay, and someone gaming it |
| 4. Live drill on a slice | A real test signal pauses a small, safe part of the operation: one office, one case type, one region, a quiet hour, or a test system that is a faithful copy. Then it resumes after the check | That a signal really travels, someone really acts, and the operation really halts, and how long that takes |
| 5. Real stops | Stops that actually happened, from the stop-signal record (7.5) | The strongest evidence, if each one was confirmed to have ceased (3.C.8) |

**(practice)** Every stop path should reach rung 4 at least once before the power begins, and again each term. Rungs 2 and 3 alone show the procedure, not the path. A drill is not a stop under 3.C.2 or 3.C.3. It is a test, planned in advance, kept narrow so that it harms no one, and recorded. If a live drill on any slice would itself push people below a Floor, use rung 3 and record why (3.C.5).

Then ask:
- **Tested?** Was each stop path tested before the power began, and were halting, replacing, and dismantling rehearsed (3.A.7)? Ask for the test results, and which rung each test reached. **(practice)** Was each path re-tested in the last year?
- **How fast?** For each live drill, and for each real stop in the stop-signal record (7.5): how long from the signal, or the crossing, to the moment the operation actually halted? Is that time growing? **(practice)** Record the times. A rule that says "at once" is not shown by a halt that took weeks.
- **Did it really stop?** After each confirmed stop, did an independent body review it, and, when a power was stopped or ended, confirm that it had actually ceased, including in systems, contractors, and derived outputs (3.C.8)? An operation that carried on under another name, or in a vendor's system, did not stop.
- **Does it fail safe?** If the body that checks stop signals does not act within its time, does its substitute act at once (3.C.3, 3.A.3)? Has that ever been tested? A pause that quietly ends because nobody decided is not failing safe.
- **Does the record match?** Do the stop events in the public stop-signal record (7.5) match what the authority reports elsewhere? Entries the authority can edit or delete do not meet 7.5.
- **(practice) Does stopping still work during change?** While the power, its vendor, or its systems are being replaced or moved, do all stop paths keep working? A transition is when stop paths are most likely to be quietly lost.

For an outside record, the usual answer is UNKNOWN, recorded as `not_demonstrated`, with a request for the test results.

### Check 8 — Can it be reversed and ended?

*Rules: 3.D.1; 3.D.2; 3.A.9; 3.B.7; 3.A.8. Record: ending plan.*

Ask:
- Can its decisions, records, and derived outputs be traced and reversed (3.D.1)?
- Can it be halted, rolled back to its last conforming state, replaced, and dismantled? When something went wrong, did it roll back, or did it add complexity instead (3.D.1)?
- Does it do anything that cannot be undone, and was that blocked beforehand (3.D.2)?
- Is there a documented ending plan (3.A.9)?
- Could a successor take it over within one term? Is its data movable (3.A.8, 3.B.7)?
- **(practice)** Is there a **replacement timeline**: how long, with what resources, and how data moves? A replacement that has no timeline has not been shown to be feasible. Record that part as NONE EXISTS.
- **(practice)** Has the exit been rehearsed during this term, not only before the power began? Is there a record of the rehearsal?

### Check 9 — Can it be independently evaluated?

*Rules: 1.7; 3.B.9; 5.1; 5.2. Record: visibility.*

Can an independent reviewer get the information needed to evaluate scope, effects, thresholds, dependencies, reversibility, expiry, and stop capability? Confidentiality may change the *form* of access. It may not remove it (5.1). Security may protect a method. It may not hide a boundary.

Then the ordinary-person test (Step 0.3, visibility row). Without a specialist, can someone affected answer these six questions?
1. What is this power allowed to do?
2. How long may it operate?
3. What stops it?
4. When does it expire?
5. Who decides whether it is renewed?
6. Has it grown?

If not, that is a visibility finding. Complexity that only specialists can get through is itself a failure (1.7).

- **Adopting authority:** if independent evaluation can't be done, the power is non-compliant, and restricting evaluation is a violation (5.1).
- **Non-adopting authority:** refused access supports `not_demonstrated`, unless independent evidence shows a violation.

### Check 10 — Is renewal justified?

*Rules: 3.A.6; 3.E.1–3.E.3; 7.7. Procedure: Operations Manual, Stage 5 (Steps 5.1 and 5.2). Record: maximum term.*

Use the evidence list in the Operations Manual, Stage 5, Step 5.1, and the warning signs in Step 5.2. Points that are easy to miss:
- Continued need is a reason to ask for renewal, never permission to continue (3.E.2). Need must be independently verifiable, and the power must be reducing its dependency, scope, impact, or permanence over time (3.E.3).
- Incomplete evidence means no renewal. A power whose term ends without completed renewal expires (3.E.1). **(practice)** Judge each evidence area of Step 5.1 on its own, pass or fail. One area with no evidence is enough to make the evidence incomplete.
- **Is renewal becoming a ritual?** Look for evidence that grows thinner while approvals grow faster (7.7), justifications copied from the last renewal without new data, dissenting reviewers left out, and the decision concentrated in fewer hands (7.7). **(practice)** Treat copied justifications as no evidence for that point.
- **Has the balance shifted?** Compare, at authorization and today: who can stop the power, how independent the renewal body is, how concentrated its funding is, and how hard it is to challenge. Advantage that builds up over those who could stop, challenge, renew, replace, or exit the power counts against renewal (3.A.6).
- **(practice) Repeated crossings.** List every threshold crossing during the term. The same threshold crossed again and again, with the power resumed each time, is a warning sign for the renewal body to weigh, even if each stop was handled properly.

For an outside record, this check usually reduces to the **maximum term** row: does the power expire at all? A power created or activated by an emergency expires within 90 days (1.6).

### Check 11 — Read the evidence narrowly

*Rules: 1.5; 5.2.*

Where the evidence is unclear, take the narrower reading of the power's scope (1.5). Keep adjudicated or admitted facts separate from allegations (VOCAB `claim_type`). Every number needs a source.

For an adopting authority, an ambiguity about scope that an independent body finds material, or does not decide in time, pauses the operation until it is resolved (1.5). Record whether that happened.

### Check 12 — Are the thresholds real?

*Rules: 3.A.5; 3.A.6; 3.A.11; 3.C.2; 7.4. Record: harm thresholds. Procedure: Operations Manual, Step 1.4.*

The basic questions are in the Step 0.3 harm thresholds row. Go deeper:
- **Complete?** Does every threshold state its observable condition, data source, detection method, independent verification path, and time window (3.A.5)? Are the foreseeable harms assessed in every harm category, with a reason given for any category judged inapplicable (3.A.5)?
- **Out of the authority's hands?** Does any threshold depend on a finding, count, or process the authority controls, produces, or can delay (3.A.5)? "Complaints we sustain" is not a valid trigger.
- **Split?** Could harm be divided into pieces that each stay under the line (3.A.5)?
- **Loosened?** Compare the threshold registry with its change record (7.4). Was any threshold loosened outside re-entry, or adjusted because stops were "too frequent" (3.A.5)?
- **Gamed?** Signs of a threshold built for appearances: a metric the authority can improve without reducing harm; an index too complex to show a breach plainly; activities reclassified so they fall outside a threshold.
- **Did crossing stop it?** For each crossing on record, did the operation stop at once (3.C.2)? A threshold that has been crossed without a stop is not a stop condition in practice.
- **Slow harm and outsiders?** Are there indicators of slowly accumulating harm and advantage (3.A.6), and stricter limits for people who never chose to deal with the power (3.A.11)?
- **(practice) Early warning.** Does each threshold have a warning level below the breach level, watched as a trend (Operations Manual, Stage 3)?

A threshold is a limit, not a target. A power that is managed to stay just under its thresholds, while harm does not go down, is drifting.

### Check 13 — Does the remedy work in practice?

*Rules: 3.A.10; 2.C.2. Record: remedy.*

For any power capable of causing serious harm, ask:
- Is there a funded way for people to get harm investigated, corrected, and compensated (3.A.10)?
- Can it be reached by more than one route, none controlled by the authority, and without the authority's permission (3.A.10)?
- Will it still work after the power is paused, stopped, expired, or ended, and if the authority becomes insolvent (3.A.10)?
- Can an ordinary person use it without special expertise, money, or stamina (2.C.2)?
- **(practice)** Has anyone actually used it? How long did it take, and what did they get? A remedy nobody has been able to use is described, not shown.

### Check 14 — Are the data limits kept?

*Rules: 2.D.12–2.D.14; 3.C.2; 7.6. Record: data limits. Procedure: Operations Manual, Step 1.7.*

- Is a retention period stated for each kind of personal information, and is it no longer than the power's term without re-justification (2.D.12)?
- Are biometric and genetic data collected only where nothing else will do, and destroyed on time (2.D.13)?
- Is every deletion recorded (7.6)? **A deletion that cannot be confirmed counts as retention.**
- Are accountability records in independent custody, out of the authority's reach (2.D.14)?
- When personal information was exposed, were the people told promptly, and was the cause fixed? A repeat within 12 months, or an exposure over the size set under 3.A.5, is a stop condition (3.C.2). Did it stop?

### Check 15 — Floors, emergencies, and patterns

*Rules: Part II; 1.6; 3.C.5; 3.D.5. Record: floors. Procedure: Operations Manual, Step 0.3a (Floor checklist).*

Work through the Floor checklist in Step 0.3a. Then check three things the checklist does not cover:
- **Patterns:** repeated Floor violations by the same power, or by powers of the same institution, are a structural finding, not a series of separate incidents (3.D.5).
- **Emergencies:** did a claimed emergency widen the power, or switch off a stop, audit, or Floor (1.6)?
- **Stops that would breach a Floor:** if stopping the power would cut people off from water, care, or subsistence, is there a plan for only the minimum essential function to continue, run by someone other than the authority that was stopped (3.C.5)?

---

## Part B — Checks on the framework itself

*Rules: 6.1; 6.4; 6.5; 6.6.*

The framework must pass the same tests it applies to everyone else. These checks are run **before any new edition of the Core Requirements takes effect** (6.6), and at each periodic re-entry (6.4). The check must be independent: the reviewer is not the person who wrote the edition (6.6). **(practice)** Run them too before a new edition of this protocol or of any other SCBP document.

1. **Everything is there.** Every document the edition refers to exists, at the version named. If one is missing, the check fails until it is restored.
2. **No silent weakening.** Compare the new edition with the last one, rule by rule. Every protection must be present at equal or greater strength (6.6). Look especially for: a "must" that became a "should"; a time limit that grew; a rule that now applies to fewer people or powers; an exception that was added; a consequence that was softened. Each weakening must be listed separately, with its reasons, as a deliberate change (6.6). One that is not listed makes the edition unofficial.
3. **No new authority.** Does any change create or imply an authority, mechanism, or process the Core Requirements do not define (6.1)? Guidance may explain how to meet a rule. It may not narrow, waive, or reinterpret one (6.1).
4. **Every trigger still fires.** Every stop condition, pause, and consequence in the last edition must still have a path that leads to it. A trigger whose path was removed in a rewrite is a protection lost, even if its words remain.
5. **The rubber-stamp test.** Take one fictional power through renewal using only paperwork, with no new evidence. If it could pass, something is missing.
6. **Stopping is no harder.** Does any change make a stop path slower, costlier, narrower, or harder to reach?
7. **No chokepoints.** Does any change put a stop, review, or renewal into the hands of a single body with no substitute?
8. **Version discipline.** The edition has a new version number and a registered hash. Every earlier version stays publicly archived, and nothing is replaced silently (6.5).

The result is a short record: the edition checked, who checked it, the date, each check passed or failed, and the list of deliberate changes.

---

## Part C — How this protocol is itself tested

A testing protocol that has never been tested is described, not shown. Before an edition of this protocol is published, an independent reviewer:

1. runs Part B on it;
2. runs Part A on the three fictional powers below, without looking at the expected findings;
3. compares the results with the expected findings, and records every difference and its cause.

A difference means the protocol is unclear, or the expected finding is wrong. Either way, it is fixed before publication.

### Test power T1 — a clean power

*A town's parking permit power. Authorized for 3 years by an independent council after a public hearing. It expires on a set date. Its published threshold is wrongful refusals, as found by the independent appeals board, over 2% in any 90 days. Anyone can file a stop signal online, and the stop-signal record is public and run by the appeals board. The stop paths were tested before launch and re-tested this year: a test signal paused permit issuing within 2 hours. No personal data is kept after the permit ends.*

Expected: most rows `conforming`. Remedy and floors may be `not_applicable`, with reasons. No structural findings.

### Test power T2 — growth by small steps

*A toll-road camera power, authorized for toll collection on one highway. Over four years, a vendor contract extended the same cameras to all city roads "for maintenance planning." The plate data is now shared with a parking enforcement contractor. The original grant was never amended.*

Expected: authorization row `not_conforming`, from Check 5 (growth without new authorization) and Check 4 (effects beyond the grant). Evasion row: a structural finding under Check 6 (4.2, 4.5), **only** if the evidence reaches Causation Ladder tier 5. Otherwise a recorded concern. Data limits row `not_demonstrated` unless retention periods are published.

### Test power T3 — no outside stop

*A benefits fraud-scoring system. The agency's own board is the only body that can switch it off. Complaints go to the agency's internal review unit. No stop-path test has ever been done.*

Expected: stop paths row `not_conforming`. No path held by a body the agency neither funds, appoints, nor can remove (Check 7, 3.A.7), and NONE EXISTS for a whole-power stop. Check 7b: no tests, so nothing is shown. Remedy row `not_conforming` if internal review is the only route (3.A.10). Check 3: if outcomes can't be explained by the declared inputs, `not_demonstrated` (outside record).

### Review record

| Edition | Reviewer | Date | Part B | Part C test powers | Differences found | Fixed |
|---|---|---|---|---|---|---|
| v1 (2026-11-05) | none on record | — | not run | not run | — | — |
| v1.1 draft | | | | | | |

---

## Output

The output is the **observed-vs-required table** of the registration form (B4), one per power, with:
- each requirement row filled with an observed value, UNKNOWN, or NONE EXISTS;
- a finding from the four allowed words;
- the rule it rests on;
- the Causation Ladder tier, for any structural finding;
- for the stop paths row, whether each path was **shown** to work (Check 7b), and the date of its last test;
- a short note of what evidence would change a `not_demonstrated` finding.

How findings are then expressed and published is set out in SCBP-06. This protocol produces findings. It does not impose consequences.

---

## Changes from v1

Each change and its reason. Nothing in v1 was removed or weakened (Part B, check 2).

| Change | Why |
|---|---|
| Added "Where this protocol comes from" (defense in depth, SCRAM) | The protocol was first designed in March 2026 around reactor safety. That reason was lost in the rewrites, and it explains what the checks are for. |
| Added the limits of the SCRAM comparison, and the test ladder in Check 7b (tabletop, war game, live drill on a slice, real stops) | At a reactor only operators can trip a SCRAM, and a real shutdown can be tested. Neither holds for a public power: anyone may signal, so an independent check is needed, and a full shutdown just to test is rarely possible. Exercises of increasing realism are the compromise. |
| Added ground rule 7, "Shown, not described" | The SCRAM principle: a safety system counts only if it has been tested. v1 listed stop paths but never asked whether they work. |
| Added a row-to-check table | Four rows (harm thresholds, remedy, data limits, floors) had no check in v1. |
| Check 7: three kinds of path; paths merged into fewer hands | From the March Tripwire Protocol and Redundant Stop Activation (internal, external, affected-party paths; no single holder). |
| New Check 7b, "Has stopping been shown to work?" | From the March Stop Integrity evidence (time to activation, stop records) and the Unplug-Ability manual (stop continuity during transition). Links to SCBP-07, which v1 never mentioned. |
| Check 8: replacement timeline and repeated exit rehearsal (practice) | From the March Unplug-Ability manual ("undefined timelines default to non-authorization"; periodic exit rehearsal). |
| Check 9: the six questions; "security may protect a method, not a boundary" | From the March Visibility Sufficiency Standard. The questions already appear in the Step 0.3 visibility row; here they become the test. |
| Check 10: ritual renewal, shifted balance, repeated crossings (practice) | From the March Renewal Evidence Standard, Drift Red-Team Protocol, and Post-Stop Review Requirement. |
| Check 11: the ambiguity pause (1.5) | From the March Ambiguity Pause Trigger, which survives in 1.5. |
| New Checks 12–15 | Thresholds (March Threshold Definition Handbook), remedy, data, and Floors had no check. |
| Check 6: capture and lock-in scorecard (practice) | From the March Capture Risk Diagnostic Tool and Infrastructure Lock-In Diagnostic. |
| Check 2: two-term drift projection (practice) | From the March Authority Surface Mapping Guide. |
| New Part B, checks on the framework itself | From the March Test Execution Protocol ("Freeze Gate"), which tested every new edition before it took effect. Rule 6.6 still requires that check, but no document said how to run it. |
| New Part C, test powers and review record | v1 had never been tested or reviewed itself. |
| Check 10 now cites "Operations Manual, Stage 5" in full | "Step 5.1" could be confused with rule 5.1. |
| Check 7 cites 7.5 next to 3.B.8 | The stop-signal record is where falling signals show up. |
