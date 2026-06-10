# Filling Out the SCBP Registration Form — Process & Methodology

*Version 1.1*

*The reusable method for completing the [Registration Form](../../02-Forms/01-Registration.md) for any authority — a real registration or a worked example. Steps run in order; later steps depend on the outputs of earlier ones.*

---

## Step 1 — Decide what you're producing

Two deliverables, with different rules:

| Deliverable | Location | Identifier / status | Register |
|---|---|---|---|
| Real registration | `04-Registry/SCBP-REG-NNNN-{SUFFIX}.md` | `SCBP-REG-NNNN`; `status: ACTIVE` (filed by the authority) or `PUBLIC_SOURCES` (filed by a third party) | Dull-truth / plain-disclosure |
| Worked example | `03-Examples/{Domain}.md` | `SCBP-REG-EXAMPLE-{DOMAIN}`; `status: EXAMPLE` | Dull-truth / plain-disclosure |

Don't mix them. The biggest single mistake is producing one document and trying to make it serve both purposes.

## Step 2 — Map the authority before drafting

Before writing anything in the form, write down (in scratch notes):

1. **What is the institution called?** Both its formal name and its informal self-description.
2. **What does it actually do?** Function in plain language — what binding decisions does it make, against whom, with what consequences?
3. **What is the authority basis?** Statute, contract, license, ordinance, bylaws, recorded covenant, or institutional custom.
4. **Who is the affected population?** Direct, indirect, non-consenting. Get the rough numbers right; the form's thresholds depend on these.
5. **What stops it?** Identify the candidate stop paths before drafting. If you can't name three independent stop paths, the authority has a structural problem the form will surface.
6. **What does it depend on?** Type 1 (extensions acting under it), Type 2 (independent authorities with relationship), Type 3 (infrastructure that, if compromised, would break stop paths against it).
7. **What's the entrenchment story?** What makes this institution hard to dismantle? Sunk infrastructure, regulatory unwinding, downstream effects that propagate beyond the institution.

If you can't answer all seven before writing, fill in the gaps first. Drafting first and then trying to retrofit the answers produces inconsistent records.


### Scope Analysis Guidance (v1.1)

Before drafting, determine whether the target is:

- A single bounded authority
- A coordinating layer
- A multi-instrument authority
- A composite authority

Document scope decisions, exclusions, and any implied sibling records.

### Evidence Basis Guidance (v1.1)

Every substantive declaration should identify an evidence basis:

- DOCUMENTED
- DERIVED
- ESTIMATED
- ASSUMPTION
- UNKNOWN

Prefer UNKNOWN over unsupported certainty.


## Step 3 — Draft the form, section by section

The v1.0 form has 13 sections. Work in this order:

1. **§1 (What is this authority?)** — Establish the institution and its functional outputs. Be specific about what the authority can do, can't do, and doesn't do.
2. **§2 (Who can it act upon?)** — Affected populations. Be honest about non-consent: ask whether members technically consenting on signup or property purchase or account creation are meaningfully consenting in the framework's sense. Usually they aren't.
3. **§3 (What can it do and not do?)** — Geographic reach, coercive ceiling, resource ceiling, explicit exclusions, indirect influence boundaries, anti-proxy declaration. The exclusions list is where you commit to the institution's outer bounds.
4. **§4 (What harms can it cause?)** — Each harm category gets a threshold. Use peer benchmarks where they exist; use absolute thresholds where they don't. The harder a number is to set, the more important it is to set one. Vagueness here makes the form unenforceable.
5. **§5 (What stops it?)** — Three stop paths with independence justification. If you can't write three, that's a finding. Document it.
6. **§6 (What does it depend on?)** — Type 1 / Type 2 / Type 3 dependencies. Capture risks. Be honest about funding concentration, customer concentration, regulatory revolving doors, and industry coordination.
7. **§7 (Metrics, signals, decision inputs)** — Declared metrics, indirect signals, algorithmic systems. R79 (metric completeness) and R67 (auditability floor) gaps go here.
8. **§8 (How is it watched?)** — Drift monitoring, capture risk monitoring, audit interfaces, adversarial exposure, structural failure modes.
9. **§9 (How does it end?)** — Dismantling timeline, process, entrenchment factors, data disposition, downstream effect reversibility, replacement feasibility, reversibility verification.
10. **§10 (Authorization, renewal, triggers)** — Authorizing body, dates, renewal interval, aggregate trigger threshold and justification.
11. **§11 (What does it publish?)** — Ledger publication, threshold change log, interpretation change log, renewal process visibility, stop event log.
12. **§12 (Honesty assertions)** — Five checkboxes. Each one is a binding commitment; don't check what you can't actually do.
13. **§13 (Submitter)** — Registry metadata, not part of the public record.

§2.3 (non-consenting population) and §4.7 (additional harm thresholds) are the most-skipped sections in poor registrations. Spend time there.


### Threshold Development Guidance (v1.1)

Thresholds should:
1. Use documented benchmarks where available.
2. Use peer benchmarks where available.
3. Use absolute limits where benchmarks do not exist.
4. State rationale.
5. State Evidence Basis.

### Stop Path Qualification Guidance (v1.1)

A stop path qualifies only when it:
- Can realistically interrupt authority action.
- Is meaningfully independent.
- Is accessible to affected parties.
- Is not purely theoretical.

### Dependency Classification Guidance (v1.1)

Type 1 — operational extensions acting under authority direction.

Type 2 — independent authorities interacting with the authority.

Type 3 — infrastructure dependencies whose compromise would weaken accountability or stop paths.

### Oversight & Auditability Guidance (v1.1)

Identify:
- Observable metrics
- Hidden metrics
- Algorithmic systems
- Audit interfaces
- Public verification opportunities

### Reversibility Guidance (v1.1)

Evaluate:
- Operational reversibility
- Financial reversibility
- Legal reversibility
- Data reversibility
- Downstream-effect reversibility

Classify outcomes as:
- Reversible
- Partially reversible
- Functionally irreversible


## Step 4 — Apply the register

After the draft has all the structural content right, do a register pass. Use the **dull-truth / plain-disclosure** register for both registrations and worked examples:

- Use institutional voice ("the authority commits," "the authority acknowledges")
- Let framework vocabulary do the analytical work — terms like "capture risk," "non-consenting population," "structural alignment," "threshold proximity" are doing the heavy lifting
- State numbers directly; don't editorialize after them
- "Acknowledges" is the institutional way of admitting a finding; use it where the finding is real

The register sits between two failures — euphemism that hides the function, and hostile framing that pre-loads a verdict:

| Register | What it sounds like | Use |
|---|---|---|
| Industry euphemism | "Funded primarily through user-generated revenue mechanisms supporting public-safety operations" | Never — this is what the register strips out |
| **Dull-truth / plain-disclosure** | "Citation revenue constitutes ~65% of operating budget. The §4.7 capture threshold sets a 75% ceiling. Revenue mix is monitored monthly." | Registrations and worked examples |
| Hostile / blunt | "The authority extracts revenue from drivers… enforcement intensity is not independent of revenue need." | Never — pre-loads judgments |

The test for any sentence: a defender and a critic of the institution would both call it factually accurate.

*Optional fact-only variant.* If you produce a separate plain-language educational version for a general audience, keep the same facts but spell out the downstream consequence chains in §1.2 and §4, and replace any industry euphemism with functional verbs ("denies," "removes," "shuts off," "imposes," "forecloses"). The same accuracy test applies, and the same prohibition on opinion-forcing adjectives ("extracts," "predatory," "regressive," "captured").

## Step 5 — Genericize, if producing a worked example

If this is a worked example, not a real registration, run the genericization pass:

1. **Authority self-references** → the domain label
2. **Geography** → `[CITY, STATE]` placeholders
3. **External bodies referenced** → `[CITY COUNCIL]`, `[MUNICIPAL COURT]`, `[STATE DEPARTMENT OF PUBLIC HEALTH]`, etc.
4. **Fictional statutes** → `[MUNICIPAL ORDINANCE]`, `[STATE] Mental Health Code`
5. **Fictional vendors** → `[BOOT VENDOR]`, `[LPR CAMERA VENDOR]`, etc.
6. **Specific dates** → `[DATE]`, `[AUTHORIZATION DATE]`, `[EXPIRATION DATE]`
7. **Real named entities that aren't universal infrastructure** → genericize ("FICO" → `[PRIMARY SCORING ALGORITHM VENDOR]`)

Preserve:
- All quantitative figures (these are the worked-example values)
- All real federal/national regulatory infrastructure (FCRA, CFPB, HIPAA, EMTALA, NCMEC, Section 230, DSA, etc.)
- All framework R-citations

## Step 6 — Verify before publishing

Before declaring any document complete:

1. **Grep for fictional name leaks.** Run a check for every fictional name used in any source material. A single leftover "Riverbend" or "Atlas" undermines the rest of the document.
2. **Grep for register violations.** Search for opinion-forcing words: `extract|predator|prey|crush|hostile|regressive`, and for bold emphasis used for editorial weight rather than framework-defined emphasis.
2.5. **Grep for personal-name leaks.** Search for honorifics (`Mr\.|Mrs\.|Ms\.|Dr\.|Hon\.`) and for any title (`Mayor|Judge|Chief|Director|Sheriff|Officer|Superintendent|Commissioner|President|CEO`) immediately followed by a capitalized proper name. Any hit is a personal name to remove — refer to the person by role or title only (Part 1, rule 5.5). The record's subject is the institution, never a person.
3. **Verify the footer and metadata.** A worked example carries the `status: EXAMPLE` line, the `SCBP-REG-EXAMPLE-{DOMAIN}` id, and the examples footer noting it is not a registration of any real authority.
4. **Confirm the `status:` field.** `EXAMPLE` for worked examples; `ACTIVE` or `PUBLIC_SOURCES` for real registrations.
5. **Confirm the `mechanism_id` field.** No real registration should have an example-pattern ID, and no example should have a real registry ID.
6. **Cross-reference R-citations.** Make sure every R-number cited is the right rule and that you haven't introduced a citation to a rule that doesn't exist.

A grep pass for these takes a minute. Skipping it is how a single real-entity name slips through and undermines an otherwise clean document.


### Additional v1.1 Verification Checks

7. Evidence Basis present where required.
8. Threshold rationale documented.
9. Stop-path qualification documented.
10. Dependency classifications justified.
11. Scope decisions documented.
12. Reversibility assessment completed.


## Step 7 — Calibration check for the specific authority type

Some domains have specific things to get right:

- **Government enforcement authorities** (police, parking, code enforcement): get the funding-source disclosure honest. If revenue depends on enforcement volume, that's the capture risk; don't hide it.
- **Data/scoring authorities** (credit reporting, risk scoring, screening): get §3.5 (indirect influence) detailed. Their authority operates through other institutions' decisions; the indirect channel is the substantive one.
- **Healthcare/hospital authorities**: get §4.1 right with peer benchmarks. "We don't cause bodily harm" is wrong; the right framing is "we operate at these specific peer-benchmark rates."
- **Religious / membership institutions**: get §2.3 (non-consenting) right. Most members technically consented at affiliation; many didn't meaningfully consent in the framework's sense due to family-of-origin membership, social/economic embedment, or exit costs.
- **Platform authorities**: get §3.4 (data exclusions) right. ToS-based authority is broad; the form's value here is in what the platform commits *not* to do.
- **HOAs and small voluntary associations**: get §5 (stop paths) honest. HOA stop paths are weaker than government stop paths; acknowledge it.
- **Voluntary advocacy / ratings**: get §4.7 (additional harm thresholds) symmetric. The harm of getting it wrong runs in both directions — to the subjects rated and to the consumers relying on the ratings.

## Step 8 — Cross-link and file

Final placement:
- Real registrations → `04-Registry/SCBP-REG-NNNN-{SUFFIX}.md`. The drafter keeps the literal `NNNN` placeholder; the registry custodian assigns the sequential number at filing.
- Worked examples → `03-Examples/{Domain}.md`, with the example README updated to list the new file.

---

*Bounded Power Framework — Registration Process & Methodology*
*Companion to the [Registration Form](../../02-Forms/01-Registration.md) and the worked examples in [03-Examples/](../../03-Examples/).*


---

# Appendix A — Evidence Basis Examples

DOCUMENTED — directly supported by public documentation.

DERIVED — calculated from documented information.

ESTIMATED — evidence-supported approximation.

ASSUMPTION — working judgment requiring future verification.

UNKNOWN — insufficient evidence.

---

# Appendix B — Threshold Examples Library

Organize examples by:
- Government
- Healthcare
- Education
- Housing
- Finance
- Technology
- Voluntary Associations

---

# Appendix C — Stop Path Examples Library

Examples:
- Judicial
- Electoral
- Regulatory
- Contractual
- Administrative

---

# Appendix D — Dependency Examples Library

Examples of Type 1, Type 2, and Type 3 dependencies.

---

# Appendix E — Reversibility Examples Library

Examples:
- Reversible actions
- Partially reversible actions
- Functionally irreversible actions
