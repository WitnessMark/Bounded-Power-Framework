# SCBP-06 — Enforcement System

*Version 1.0*

*Enforcement Layer*
*Subordinate to: the Structural Constitution*

---

## Purpose

This document defines the enforcement system that applies when authority is determined to be non-compliant under the Testing Protocol.

It translates diagnostic outcomes into automatic enforcement actions, including pause, contraction, rollback, suspension, and termination. It does not perform evaluation; it specifies the enforcement actions that follow once triggers are met.

**Core Principle: Detection = Action**

No discretionary gap is permitted between identifying a violation and the enforcement action it requires.

The imperative language throughout this document — "must," "must execute," "automatic" — is read through the three-status grammar defined in SCBP-04 ("Force and Status of These Rules"). For an adopted authority it is operative; for a non-adopted authority it resolves to a mandatory public finding, not an action the framework can impose, as the next section describes.

### Who executes

This document specifies what must happen when an authority is found non-compliant; it does not give the registry or the Project power to carry those actions out. Most records in the registry are produced by third parties from public sources, about authorities that have not themselves registered — and against those authorities "enforcement" resolves to a public, structured finding, the same visibility mechanism the rest of the framework relies on, not an action the framework can impose. Where an authority has filed its own record, or filed corrections to a third-party record about it, the actions below are commitments it has bound itself to, run through its own declared stop paths and independent oversight. Either way, the framework executes nothing itself; it makes non-compliance visible and hard to ignore.

---
### Consequence Mapping vs. Enforcement

The framework distinguishes between consequence mapping and enforcement.
For authorities that have not voluntarily adopted the framework, SCBP-06 produces consequence mappings and public findings only. The framework itself possesses no enforcement power and executes no actions against non-participating authorities.
For authorities that voluntarily register under the framework, identified stakeholders, governing bodies, contractual parties, or other designated actors may agree in advance to execute specified consequences when defined trigger conditions are met.
In such cases, the framework records the consequence structure and the conditions under which consequences apply. Enforcement remains the responsibility of the identified actors, not the framework itself.
Accordingly, SCBP-06 defines what consequences follow from framework findings. Whether those consequences are executed depends on the authority's registration status and the actors identified to carry them out.

---
## Section I — Enforcement Triggers

### Entry Condition

If authority cannot be identified, bounded, or audited → automatic **PAUSE**

### Trigger Conditions

| Trigger | Response |
|---|---|
| Evidence Failure | PAUSE |
| Scope Ambiguity | PAUSE |
| Drift Detection | CONTRACTION or RENEWAL |
| Stop Failure | TERMINATION PATHWAY |
| Reversibility Failure | TERMINATION |
| Expiration Breach | SUSPENSION |
| Dependency Breach | FORCED CONTRACTION |
| External Circumvention | FULL SYSTEM ENFORCEMENT |
| Irreversibility Risk | PRE-EXECUTION BLOCK |
| Metric Incompleteness | PAUSE |
| Outcome Expansion | CONTRACTION or FULL SYSTEM ENFORCEMENT |

---

## Section II — Time-Bound Enforcement

All enforcement actions must occur within fixed time windows. If exceeded, automatic escalation occurs. No indefinite review is permitted.

---

## Section III — Escalation Ladder

Enforcement escalates in strict order. No downward skipping. Upward escalation is automatic on failure.

```
PAUSE
  ↓
CONSTRAINED OPERATION
  ↓
CONTRACTION
  ↓
ROLLBACK
  ↓
SUSPENSION
  ↓
TERMINATION
```

---

## Section IV — Enforcement Actions

### Pause
- Halt expansion
- Suspend new actions
- Begin investigation

### Constrained Operation

If enforcement would interrupt a function necessary to prevent immediate harm, the system enters constrained operation rather than full suspension.

Constrained operation requires:
- removal of all non-essential functions
- reduction of authority to the minimum scope required
- restriction of spending to essential activities only
- prohibition of expansion, development, or discretionary actions

All constrained operations remain subject to continuous evaluation, active contraction toward compliance, and mandatory renewal or termination.

Failure to isolate essential function → escalation to termination pathway.

Essential designation must be explicitly defined, auditable, and continuously re-evaluated. Any expansion of "essential" scope constitutes a violation.

### Contraction
- Reduce scope
- Remove excess authority
- Reverse expansions

### Rollback
- Restore last compliant state

### Suspension
- Stop operations pending renewal

### Termination
- Dismantle authority
- Remove downstream effects
- Require reauthorization for any replacement

---

## Section V — Non-Discretion Enforcement

When trigger conditions are met, enforcement must execute. No delay, override, or negotiation is permitted. Within an adopted authority, this non-discretion binds the actors that agreed in advance to carry out consequences. For a non-adopted authority, "must execute" resolves to a mandatory public finding under SCBP-04's diagnostic force; the framework records the required consequence but executes nothing itself.

If primary enforcement pathways are obstructed or fail to execute, independent secondary enforcement pathways must activate automatically.

---

## Section VI — Burden of Proof

Authority must continuously prove compliance. Failure to demonstrate compliance constitutes a violation.

---

## Section VII — Cross-System Enforcement

If one component of an authority system fails, the entire system enters enforcement. No partial compliance is recognized.

---

## Section VIII — Enforcement Visibility

Every enforcement action must be logged with:

- trigger condition
- timestamp
- action taken
- system status following action

**Valid system states:** `ACTIVE` | `PAUSED` | `CONSTRAINED` | `NON-COMPLIANT` | `SUSPENDED` | `TERMINATED`

Enforcement logs are publicly auditable and may not be withheld on operational grounds.

---

## Section IX — Alignment with Constitution

All enforcement actions must remain consistent with reversibility, containment, expiration enforcement, and anti-expansion principles. Enforcement may never expand authority. It may only reduce, suspend, or terminate it.

---

## Civic Trigger Layer

The civic trigger mechanism — by which any party affected by a registered authority can initiate constitutional responses through public filings — is defined in full in [SCBP-08 — Civic Trigger Protocol](SCBP-08-Civic-Trigger-Protocol.md).

Civic triggers invoke the same constitutional responses defined in this Enforcement System: provisional pause (R23), time-bound response (R70), and aggregation review (R34). They may not authorize, expand, or continue authority. They are subject to good-faith protection under R33.

For the trigger classes, filing process, response clocks, stakeholder review, and abuse-handling provisions, see SCBP-08.

---

*SCBP-06 — Enforcement System — Enforcement Layer*
*All authority governed solely by the Structural Constitution (SCBP-04)*
