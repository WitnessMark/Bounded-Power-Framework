# Registry Charter

*Version 1.0*

This Charter defines the registry as an institution. It establishes what the registry is, what it can and cannot do, who operates it, and what binds the operator.

---

## What this document is

This Charter is not the Bounded Power Framework. The Framework — defined by [the Structural Constitution (SCBP-04)](../../01-Framework/SCBP-04-Structural-Constitution.md) and its operational documents — sets the rules that apply to all authority. This Charter governs only the operation of the registry that records Mechanism Records and Violation Reports under the Framework.

The Charter is subordinate to the Structural Constitution. Nothing in this Charter authorizes the registry to act in ways the Constitution prohibits. Where conflict exists, the Constitution governs.

---

## Section 1 — Purpose and identity

The registry is a public, append-only record-keeping infrastructure for the Bounded Power Framework.

The registry's purpose is to:

- Make declared authority visible by preserving Mechanism Records (authority self-registrations and citizen-produced structural diagnostics)
- Receive and log Violation Reports filed by affected parties
- Preserve a permanent public record of those filings and any responses
- Make absence visible when absence is the relevant fact

It is built to be reachable, to be honest about what it has and has not received, and to surface gaps as findings.

The registry does not enforce the Framework. It does not adjudicate compliance. It does not determine whether an authority should continue. It does not designate reviewers. It does not validate claims made in any filing. Its function is custody and visibility — nothing more.

---

## Section 2 — What the registry is not

The registry is explicitly **not**:

- A regulator
- A court
- A licensor or certifier
- A grant-maker or fee collector
- A reviewer of compliance
- A representative of any authority's interests
- A proxy for the Bounded Power Framework's enforcement (the Framework is not centrally enforced; it is structured to be enforced through visibility and the actions of affected parties)

An authority's appearance in this registry — whether through self-registration or through a citizen-produced structural diagnostic — does not constitute endorsement, certification, validation, or approval. The registry records what is filed.

---

## Section 3 — Custody principles

These principles define what custody means for the registry.

**Append-only.** Once a record is filed, it is not deleted. Records can be updated, but updates are logged inside the record itself and prior versions remain visible in version control history.

**No editorial discretion over content.** The registry does not edit, condense, rephrase, or selectively withhold submitted content. The registry may format submissions for publication consistency (e.g., apply a standard template) but may not alter the substance of any submission.

**Public on acceptance.** A submission becomes public when the maintainer accepts it and files it into the registry. Review is structural only — completeness and format — never an editorial or merits gate. Filing into the registry is the act of publication.

**Mechanical errors are corrected with public logs.** If the operator makes a mechanical error (typos, broken links, formatting issues, duplicate entries), the correction is logged with timestamp and reason. Substantive content is never altered, only annotated.

**Filings are not validated.** The registry does not check whether a Mechanism Record's claims are accurate, whether a Violation Report's allegations are credible, or whether a non-response is justified. The registry records what is filed and lets visibility be the mechanism.

---

## Section 4 — Operator

The registry's operator is the entity that maintains the records, processes pull requests, and handles mechanical corrections.

The Bounded Power Project is the current operator of the registry. The Project is maintained independently by one person and is not an incorporated organization. If the Project ever becomes an incorporated body, that change is itself a structural event under the Framework and will be disclosed by amendment to SCBP-REG-0001.

The operator — whoever currently performs the function — is itself subject to the Framework. SCBP-REG-0001 is the Project's Mechanism Record, filed under the same form that any other authority would use. It declares the operator's scope, dependencies, and stop paths. It is bound by the Structural Constitution like any other authority.

Operating the registry does not grant the operator special authority. The operator has no power to compel, fine, suspend, or terminate any authority. Its sole capabilities are: maintain the records, log filings, and make non-response visible when it occurs. These capabilities exist to keep the registry trustworthy. They do not constitute power over the authorities recorded in it.

---

## Section 5 — What the operator may do

The operator may:

- Add new Mechanism Records (authority self-registrations or citizen-produced structural diagnostics) when filings are made
- Add new Violation Reports to the `04-Registry/Violations/` directory when filings are made
- Log Violation Reports, responses, and non-responses against existing Mechanism Records
- Correct mechanical errors with logged annotations
- Initiate Charter renewal and Mechanism Record renewal of SCBP-REG-0001, subject to the same independent-review requirements that apply to any authority
- Communicate publicly on behalf of the registry about registry operations

---

## Section 6 — What the operator may not do

The operator may not:

- Delete any submitted record
- Edit the substantive content of any submission
- Suppress, hide, or selectively withhold filings from public view
- Decide whether a Violation Report is credible, actionable, or sufficient
- Designate, recruit, or select reviewers for any authority's renewal review (including for SCBP-REG-0001 itself)
- Issue findings of compliance or non-compliance against any authority
- Charge fees for registration, filing, or any other registry function
- Accept payment from any authority for any reason
- Grant exemptions from the Framework or from this Charter
- Transfer the registry, its records, or operator authority to any authority recorded in it
- Communicate publicly *as* an authority — the operator speaks for the registry, not for any authority recorded in it

When the operator's individual judgment is required (e.g., classifying which template applies to a filing, deciding whether an issue is mechanical or substantive), the decision is logged with reasoning and remains subject to challenge through the same Violation Report process available to any affected party.

---

## Section 7 — Self-review and conflict of interest

When the Project itself is the subject of a Violation Report, a renewal review, or any other Framework process that would normally involve operator participation:

- The operator does not participate in the review
- The operator preserves the same evidence and procedural support that would be provided for any other authority
- Reviewers are drawn from affected parties via the civic trigger mechanism (see SCBP-08), not designated by the operator
- The operator publicly logs the recusal at the start of the review and the receipt of the review's findings at the close

The Project cannot grant itself an exemption from the Framework. SCBP-REG-0001's renewal would be conducted by parties affected by the registry — not by the Project. If no affected party convenes a review by the renewal deadline, SCBP-REG-0001 expires under R28 (Expiration Default) and the registry's Mechanism Record lapses, regardless of whether the registry continues as infrastructure.

Continued operation of the registry without a current Mechanism Record is itself a finding the Framework's logic surfaces — by R28, expired authority must enter provisional suspension. This reinforces the registry's commitment to seek genuine independent review, not to manufacture one.

An expired Mechanism Record is not deleted. It remains in the registry as historical record, with status `EXPIRED`. If the operator wishes to re-establish a registered authority covering similar function, this is done by filing a new Mechanism Record under a new sequence number (e.g., SCBP-REG-0002), not by editing or replacing the expired one. The new record is a fresh registration with its own scope, thresholds, and renewal cycle.

---

## Section 8 — Relationship to the Framework

This Charter is governed by [SCBP-04 — Structural Constitution](../../01-Framework/SCBP-04-Structural-Constitution.md). The Constitution defines the rules that apply to all authority; this Charter defines how the registry operates within those rules.

If conflict exists between this Charter and the Constitution, the Constitution governs.

If conflict exists between this Charter and a Mechanism Record (including SCBP-REG-0001), the Charter governs general registry operation; the Mechanism Record governs the specific authority. Where they are inconsistent, the inconsistency is itself a finding.

This Charter does not authorize the registry to act in ways the Constitution prohibits. It does not interpret the Constitution. It does not override Framework documents.

## Section 9 — Amendment

This Charter, the registry's operational documents (including SCBP-08 and SCBP-09), and the forms in 02-Forms/ may be amended by the operator. The Structural Constitution (SCBP-04) is not amendable through this process and is not touched by it.

An amendment is made the same way every other change to a canonical artifact is made, under SCBP-04: the operator publishes the modified document, a new version identifier, the updated hash, and the updated registry entry. No version is silently replaced. The prior version remains in the public history.

Amendments take effect prospectively. A Mechanism Record registered before an amendment is not retroactively re-validated; at its next renewal it must comply with the rules then in effect. If an amendment would have rejected a currently registered Record, that fact is logged but does not by itself invalidate the registration.

This process cannot authorize anything the Constitution prohibits, and cannot interpret or override the Constitution.

---

*Registry Charter*  
*The registry is custody, not authority. Its function is to be reachable, to be honest, and to keep the record.*
