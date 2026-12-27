# Foundational Alignment Audit

*2026-12-26. Commissioned development review by the drafting AI assistant. Examined draft Core v1.0.2 at ff7ab70987929d18d3332d4d49973ba115b729c0 (PR 8), with corrections in this changeset. Not independent under 6.6. Not an adoption, a live control test, or proof of compliance.*

## What the framework is for

A necessary service may last for generations. No particular power to provide it needs to last as long. The framework was designed with a 40–100 year implementation horizon in mind. Persistent needs are met by small, expiring powers that remain replaceable. The horizon is not a term of authorization.

The design chain begins with the [historical material](../04-Supporting-Data/README.md), then [BPF Reasoning](../../00-Reading/3-Understand-the-Framework/BPF-Reasoning.md), the [Core Requirements](../../01-Framework/SCBP-04-Core-Requirements.md), and the [Power Evaluation](../../02-Forms/05-Power-Evaluation.md). Forms, bundles, guides and tests give effect to the Core, not the other way around. Reasoning explains the design choices; the adopted Core states the binding conditions. An evaluation alone binds no authority.

This review inventories the five historical datasets and reads their supporting context and the founding Reasoning. It does not independently verify the events recorded in the spreadsheets. It compares the draft changes and the current evidence chain against that design. The founding text, historical data, earlier assessments and existing record stamps remain unchanged.

## From the design to the evidence

| Design in BPF Reasoning | Binding rule | Evidence in the revised documents |
|---|---|---|
| Surface Area; smallest capable unit, narrow scope, no self-definition of size | 3.A.1, 3.B.1–2, 3.B.5 | B4 Authorization, B8, Part E: compare smaller capable alternatives and the limits of the actual grant. |
| Tolerances and Scarcity; independent parallel capacity, conservative structural limits, narrow interfaces | 3.B.2–5, 3.B.7 | B8: test independent replacement, common dependencies and the single-provider exception. Record actual counts and independently justified ceilings. Do not entrench a provider through scarcity or consolidate capacity through coordination. |
| Aggregation; a coordination mechanism itself bears power | 3.B.3–4, 4.1–2 | B8: current separate grants, expiry of constituents, freedom to leave and independent local stops. Combined authorization does not renew a constituent. |
| Activation and Independence; local, redundant interruption | 3.A.3, 3.A.7, 3.C.1–3, 3.C.8 | B4 Stop paths, B5, Part E: demonstrate actual interruption under refusal and common failure; separate the order from verified cessation. |
| Entrenchment, Continuity and Soft Power; persistent needs do not justify permanent power | 3.A.8–9, 3.C.5, 3.E.1–6 | B4 Ending plan, B8, Part E: smallest independent readiness arrangement with lawful capacity, separate limits and terms. No standby grant to direct other powers. |
| Compounding, Reversibility and Locality; cumulative harm and early interruption | 2.A.1, 3.A.5, 3.D.5, 3.E.2 | B4a, B6a, B9a: separate contribution, common cause, combined effects, observable thresholds, actual repair and recurrence. Do not enlarge jurisdiction to assess a shared harm. |
| Foundations: Fixing Mistakes; correction and contraction before support | 3.D.3–5, 5.5–7 | B9, B9a: actual correction, narrowing or ending, with independent evidence. The cause and failure record follow the power. |

See the [current implementation crosswalk](../03-Maintainer-Resources/Current-Implementation-Crosswalk.md) for the rule-by-rule map.

## Changes made to the draft

The main gap is not a missing principle. The Core already requires the smallest capable unit, independent redundancy, scarcity and resource limits. The earlier evidence prompts did not reliably establish these conditions before the grant.

- 3.A.1 now expressly requires the existing findings of 3.B.1–5 before authorization. Both forms ask for the evidence in B8. The relief in 3.A.4 remains limited to its stated conditions. A small unit is not necessarily a low-harm one.
- 3.A.7 makes actual stopping under refusal and foreseeable shared dependency failure explicit in the existing duty to test. A test confers no enforcement authority.
- 3.A.9 explicitly applies 3.B.2–5 to the independent alternate and substitute arrangements. Existing independent capacity may serve them. Readiness creates no entitlement to continue the old power or to direct others, and each power used must have its own grant, limits and term. The essential-function gate is not a new hierarchy.
- The Operations Manual, Testing Protocol, both evaluation forms, registration and review bundle sources, generated bundles and current crosswalk carry these changes. The Glossary now includes the draft's low and serious harm definitions and the additional minor-power condition. A minor power remains a narrower category than a power capable only of low harm.

These are deliberate clarifications of substance, not mere changes of voice. They require review under 6.6. The proposed independent formation process and recurring-harm duties do not create a license for a body to expand its jurisdiction. No change was made to the six dimensions of growth, the existing local stop precedence, the term limits, the minor-power exceptions, or the older assessments.

## Stress cases

The companion tabletop supplies fictional facts. Smallness is tested against capability, not number of offices. Two nominal providers under one controller are not independent capacity. An unavoidable provider must have the transfer or mutual-aid arrangement in 3.B.2. The cap on structures cannot exclude replacement. A coordinating grant cannot extend its constituents or override a local stop. Minor status cannot waive testing of stop paths. A standby arrangement cannot grant general power.

Run `python3 02-Forms/tests/test_foundational_alignment.py`. It tests the stipulated structural cases and checks that the evidence prompts appear in both forms and the bundle sources. No test decides that a real provider is independent, a smaller unit is capable, or a stop can be enforced.

## Decisions still open

### Continuity of a living system

Section 2.1 protects living systems and people. Sections 3.A.9 and 3.C.5 refer to pushing people beneath a Floor; 3.E.6 refers to Floors generally. Consider the minimum function that contains an existing ecological hazard. Ending it could cause an independently established irreversible loss in a living system without an immediate human impact. The present wording may not cover that case consistently.

A possible revision is to allow only the separately lawful, independently controlled minimum protective function necessary to prevent that independent Floor breach. The harmful operation still stops. This would not allow a breach of the ecological Floor, new admissions into confinement, continuation of a force power or an enlargement of its jurisdiction. Existing independent oversight, readiness and succession clocks must apply. Any such revision changes the reach of the exception and needs explicit review; it is not made in this changeset.

### Disposal cost and lifecycle responsibility

A person who must pay again to dispose of a hazardous product may avoid the cost by abandoning the waste. A disposal charge paid later may not fund containment when the holder cannot or will not pay. These are foreseeable risks, not proof of why an individual acted. Section 2.A.1 places the cost of reversible ecological damage on the activity that creates it, and 3.A.10 requires accessible financial assurance for harm caused by a power. Neither expressly ensures that ordinary safe disposal is available and paid for when hazardous material is first supplied.

The design question is whether an adopting authority that introduces or authorizes such a risk must show, before authorization, that foreseeable safe collection, transfer, treatment or disposal is available and financed without depending solely on a final holder's willingness to pay. Possible arrangements include a disposal cost included in the purchase, an independently protected reserve, a return deposit, or producer take-back. Choice of arrangement depends on evidence of the material, pathway, costs and lawful responsibilities. Legacy material and inability to pay require an accessible lawful route; the arrangement should not add a barrier to safe surrender.

A possible requirement would make adequate, independently verified lifecycle arrangements a condition of the relevant grant where the activity creates a foreseeable serious ecological risk. It would leave the means open. Funds must remain available through transfer or insolvency and be verified against completed safe handling. Payment would not authorize environmental harm. Any power to collect or administer money, compel a supplier, or regulate disposal would need its own narrow authorization, caps and term. Prefer independent small arrangements; no general disposal monopoly or standing power over other authorities follows. No universal point-of-sale fee, numerical amount or new duty is adopted here.

### When independent control fails

The hostile-control audit records a power that has lost authorization but continues in fact, and a succession that cannot deliver a safe minimum. More written sanctions cannot establish lawful operational capacity. The revised 3.A.7 and 3.A.9 require stronger evidence before grant. The existing duties still apply when the power is operating. Further explicit wording for in-term loss of independence, refusal of enforcement, failure of both controllers and an independently visible record of actual continuing harm deserves review. A report does not give an assessor control or create a new enforcement power. A necessary function with no demonstrable means of safe independent interruption or transfer fails the relevant gate.

## Writing and review

The [Writing Style](../03-Maintainer-Resources/Writing-Style.md) governs human-facing documents. The new passages use the founding Reasoning as the voice model, use the defined terms, keep recommendations outside the binding Core, and state conditions without claiming protection already exists. A few dense passages in the evidence guides were divided into shorter statements. Earlier dated assessments are kept as records, not rewritten to match this review. Instructions addressed to AI inside bundles are not subject to the human reading style. A further human editorial pass remains appropriate.

The proposal remains in development. The 6.6 independent comparison must check for weakening, especially where severity categories, continuity and safeguards interact. A successful build or record validation is not an independent comparison, a legal basis for intervention, or evidence that an authority has actually stopped.
