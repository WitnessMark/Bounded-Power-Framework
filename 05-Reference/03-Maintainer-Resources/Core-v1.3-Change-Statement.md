# Core Requirements v1.3: Change Statement

*Maintainer resource · 2026-12-18 · For the 6.6 check of [Core Requirements](../../01-Framework/SCBP-04-Core-Requirements.md) v1.3 against [v1.2](../../01-Framework/previous/SCBP-04-Core-Requirements-v1.2.md) (2026-12-15)*

**Purpose.** Rule 6.6 says a new edition of the Core Requirements takes effect only after an independent check confirms that every protection in the prior edition is present at equal or greater strength. Any change must be deliberate and stated separately with its reasons. This document is that statement for v1.3. It lists each change and the reason for it.

## Status

- v1.3 is **published for its 6.6 check. It is not yet in effect.**
- v1.2 is kept unchanged at [01-Framework/previous/SCBP-04-Core-Requirements-v1.2.md](../../01-Framework/previous/SCBP-04-Core-Requirements-v1.2.md). v1.2 and v1.1 still await their own 6.6 checks; see the [v1.2](Core-v1.2-Change-Statement.md) and [v1.1](Core-v1.1-Change-Statement.md) Change Statements.
- The check must be made by someone independent of the author. The author cannot certify it.
- No protection is removed or weakened. Three phrases are made more specific, one rule is added, and five rules gain sentences that restore rules from the March 2026 drafts (C14 to C18).
- One rule is added at the end of Part I (1.8), beside 1.5 (uncertainty contracts power) and 1.7 (simplicity), because it governs how every other rule is read. Adding it at the end of Part I means no existing rule is renumbered. The Core now has 102 numbered rules.

## The changes

| # | Rule | Change | Kind |
|---|---|---|---|
| C9 | 1.8 (new) | **Open Numbers.** Every time, window, period, limit or threshold the rules require but do not fix is set before the power operates by the authorizing body (or, for an oversight function, by the process that establishes it), after hearing the people affected. The authority may propose but never sets it. It is published, may be tightened at any time, and loosened only through re-entry. A power with a required number unset is not validly authorized. | Added protection |
| C10 | 1.8 (new) | **Outer limits:** 24 hours to decide a stop signal and 12 hours to confirm a pathway signal; 72 hours for notice of a personal-data exposure; 90 days for any correction window under 5.6, 2.D.10 or 3.B.7; a cooling-off period of at least 2 years before a former insider counts as independent; a review petition threshold of no more than 1% of the people subject to the power and never more than 5,000 (half that for force, confinement or irreversible harm); "periodically" means at least once a term, and yearly for terms over 2 years. | Added protection |
| C11 | 3.C.3 | "within a short defined time" becomes "within a short time set under 1.8". | Clarified |
| C12 | 3.E.5 | The petition threshold is set in advance "by the authorizing body under 1.8". | Clarified |
| C13 | 5.6 | "within defined, short time windows" becomes "within short time windows set under 1.8". | Clarified |
| C14 | 6.6 | **The Freeze Gate.** The independent check is published before an edition takes effect and confirms at least: every relied-on document and cross-reference is present; no power, office or discretion is created or enlarged; every stop condition and stop path is covered at equal or greater strength; nothing makes renewal easier, stopping harder or review less independent; nothing is concentrated in fewer hands. Failing any part blocks the edition. | Added protection |
| C15 | 3.E.2 | **Repeated breaches.** The same threshold crossed, or a stop confirmed for the same cause, more than once in a term bars renewal unless the authorizing body finds, from independent evidence, that the cause is removed. A stop path found not working at any time in the term bars renewal unless repaired and retested within its window. | Added protection |
| C16 | 3.C.1 | **Stops during transition.** During any transfer, replacement, migration, narrowing or wind-down, every stop condition and stop path stays in force and working until the power has ended or its replacement has tested stop paths. | Added protection |
| C17 | 3.A.9 | **Replacement timeline.** The ending plan states how long replacement or ending would take, with resources and how data moves. No stated time means not validly authorized. | Added protection |
| C18 | 3.A.7 | **Exit rehearsal every term.** The rehearsal of halting, replacing or dismantling is repeated at least once each term, published, and used at renewal. | Added protection |

## Reasons

**C9. Blanks could be filled by the authority they limit.** Many rules required a time or number to be "defined", "short", "prompt" or "published" without saying what it is or who sets it. If the authority being limited fills in its own blanks, "short" can quietly become months, and a petition threshold can be set out of reach. 3.A.5 already had the right pattern for harm thresholds: the authority proposes, the independent authorizing body sets after hearing the people affected, and it tightens only. 1.8 applies that pattern to every remaining blank. Making a missing number void the authorization follows 1.5: uncertainty contracts power.

**C10. Some numbers need a ceiling.** A setter alone is not enough where speed protects people or where a high number would empty a right. The limits are starting points chosen to be workable:
- 24 hours for a stop-signal decision, because the check is one yes-or-no question about a defined fact.
- 12 hours for a pathway signal, which the rule already says is confirmed "within hours".
- 72 hours for data-exposure notice, the same as the EU General Data Protection Regulation deadline for notifying regulators.
- 90 days for corrections, matching the 90-day emergency limit in 1.6.
- 2 years cooling-off, a common length in public-ethics rules.
- 1% or 5,000 for petitions, so ordinary people can reach it even for very large powers.

Each is a ceiling or floor. An authorizing body may set something stricter.

**C14 to C18. Five March rules restored.** These five were binding in the March 2026 Structural Constitution and its companion manuals (Test Execution Protocol, Post-Stop Review, Unplug-Ability Assessment Manual). They were lost when the rules were rewritten, and survived only as practice in SCBP-05. The March wording was: "Failure in any test blocks version increment"; "Repeat threshold breaches within defined intervals invalidate renewal absent extraordinary justification"; "Verify tripwire and independent stop pathways remain operational during transition"; "Undefined timelines default to non-authorization"; and "Document periodic rehearsal testing migration, timeline, communication, and monitoring integrity". The stop-path sentence in C15 also comes from the 2026 operations documents: a renewal should fail if a stop mechanism did not work during the term. A transition is when stop paths are most likely to break, and a stop that only works when nothing is changing is not an external stop.

**C11 to C13.** These point the existing rules at 1.8 so the setter and the limits are found from the rule that uses them. Each one makes the text more specific and removes nothing.

## For the independent checker

1. Compare the two files side by side (`git diff`, or any text comparison).
2. Confirm that every change is listed in the table above. Any change not listed is not part of this edition.
3. Confirm that no protection of v1.2 was weakened. The only replaced words are the three phrases in C11 to C13.
4. Record the result, the checker, and the date on the public record. If the check passes, the edition takes effect on that date and its header is updated to say so (a new hash is then registered under 6.5).

## Documents updated with this edition

- Rule count changed from 101 to 102 in the README, Start Here, Glossary, What This Is and Is Not, and the BPF Reasoning note. The Glossary gains "Open numbers".
- AI Registration Bundle and AI Record Review Bundle: rebuilt with v1.3 in their appendices.

## Still to do (follow-ups, not part of this edition)

- SCBP-03: a Stage 1 step "Set the open numbers (1.8)".
- SCBP-05: a check that every open number was set, by whom, and within the limits; and remove the "(practice)" marks from Checks 7, 8 and 10 where C15 to C18 now make them binding.
- SCBP-08: point its petition guidance (PR 22) at 1.8.
- Registration form: a row showing the stop-signal check time and the petition number.
- Crosswalk: a 1.8 row.
