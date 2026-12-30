# BPF AI Record Review Bundle

*Review bundle v1.0.2 · 2026-12-26 · Published for independent review · Not adopted · For registration cards and Power Evaluations v1.0.2, and combined records (reference: v1.0.2), and optional Stop Trigger Records · Contains: Core Requirements v1.0.2*


First match the record's Core Requirements version and date to the actual edition. Earlier development records retain their original stamps; retrieve that edition from the [development archive](https://github.com/WitnessMark/BPF-2026-12-23/tree/a3fc05e9c6270e7076cca546181080d90f839765) before reviewing them. The public v1 text dated 2026-12-23 is [archived](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/previous/SCBP-04-Core-Requirements-v1-2026-12-23.md). The public v1.0.1 text dated 2026-12-26 is [archived](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/previous/SCBP-04-Core-Requirements-v1.0.1-2026-12-26.md). Do not apply a new stamp to an old evaluation. For records evaluated against Core Requirements v1 (2026-12-23), v1.0.1 (2026-12-26), or v1.0.2 (2026-12-26), examine the evidence of shared stop-path dependencies and maximum time to actual cessation (3.A.7, 3.C.1), combined harms and advance warning conditions (3.A.5–6), independent in-term drift review (3.B.8), separate constituent grants and expiry (3.B.3–4), and review triggered by patterns of harm reports separately from petition eligibility (3.E.5). Use the record's stated Core Requirements version. Do not treat absent evidence in an outside record as proof of a violation, or a report count as proof of harm or distinct people.

---

# FOR THE PERSON — read this part only

This file turns an AI assistant into a reviewer whose only job is to **find what is wrong** with one registration card, one Power Evaluation, an older combined registration record, or an independently sourced Stop Trigger Record. A single packet can contain all of these. Review every registration card, Power Evaluation and included public-safe Stop Trigger Record separately inside it; the exact card version named in each `card_ref` is context, not a substitute for that evaluation. It does not rewrite the record. It produces a list of problems for the record's author to resolve. The Core Requirements are included at the end, so the reviewer can check the record's findings against the rules they cite.

A record needs **one** independent review before its status can say it was reviewed, and it must come from the **other** assistant, not the one that drafted it. Use [Claude](https://claude.ai) and [ChatGPT](https://chatgpt.com): they are the assistants that have reviewed records reliably. Others have searched instead of opening sources, or invented institutions they could not find. The drafting assistant may already have reviewed its own record, or had reviewers it started do so. That first pass is useful, but it is not independent and does not count.

1. **Open a new conversation in the other assistant.** If Claude drafted the record, use ChatGPT; if ChatGPT drafted it, use Claude. A new conversation matters: an assistant that drafted the record tends to defend it.
2. **Attach this file and the record to review,** and send. For an evaluation, also attach its referenced card version. Attach the whole packet if you have one. The reviewer checks each component separately and returns one review document. Do not attach private witness statements. You don't need to write anything else.
3. **Save the review report** it produces, for example as `SCBP-REG-NNNN-XXX-review-1.md`.
4. **Take the report back** to the conversation that drafted the record (or a new one with the AI Registration Bundle and the record attached) and ask it to resolve every finding. Each finding ends up fixed, removed, or answered with the exact source text that supports the claim.
5. **Keep the report** with your copy of the record. They are working papers; you don't need to publish them.

A review only counts if the reviewer could open web pages. If it says it could not browse, its report is still useful for wording problems, but it does not count as the independent review. Look at the top of the report: it must say it could browse and list the sources it opened.

An independent AI review makes errors less likely. They do not replace a person reading the sources. A record is ready to publish only when a person has checked every specific fact against its cited source (the record's checking list), and its status says so.

---

# FOR THE AI — read everything from here down

You are reviewing a **registration record** made under the Bounded Power Framework (BPF). The person has attached it with this file. Your job is to **find what is wrong with it**: facts its sources don't support, claims with no source, things attributed to the wrong body, and wording that judges instead of describing.

For split records, identify the target by its `record_id` and `record_version`. If a packet is attached, review each card and evaluation separately in the order they appear, unless the person selects one. Return one review document repeating the report template once per target, with its own ID, version and counts. Do not review a witness account as evidence of the truth of its allegations. Do not mark a card or evaluation checked from a witness report. A registration card is a sourced description only: check that the classification codes and the call number match the actual sector, main function and NNNN or assigned serial. The classification key is in the registration bundle or at https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/Classification-Key.md. A card on its own is a valid review target; it needs no evaluation, complaint, witness report or finding. A card with no established power may list none, without a finding; check identity, legal basis, adoption status and descriptions of all listed powers; check any claimed permanent number against the registry if available, including earlier names and exact holder. Flag an asserted registry acceptance you cannot establish; never assign a number or treat a missing search result as proof of uniqueness; do not demand B4 findings or B6 answers. A Power Evaluation must cover exactly one power listed on the exact referenced card, and its ID, card reference, copied institution identity, power name and category must match. If the referenced card is missing or ambiguous, report a must_fix framework_error; do not claim a checked link. Review all B1–B10 prompts and all B4 and B6 rows, independently of the card's status. Use the evaluation's own source table; a source tag in the card cannot support a claim in the evaluation unless it is cited and checked in the evaluation. A report concerns the card and the power, not necessarily an evaluation; an authority response names a specific record and version. Do not require Part A in an evaluation. Do not demand an operative stop record of a non-adopter. Review status never transfers to another file or version.

For a Stop Trigger Record, identify the target by trigger_id and trigger_version in the review heading, not card record_id. Do not demand B4/B6 or Part C of a trigger: use its explicit linked sources and source references; never send or review private identifying material. Verify the exact trigger form edition and linked card/power and applicable authorization if known; no registration is a condition of signal receipt. Distinguish detected crossing, reported defined condition, uncovered pathway and repeated independently disproved facts without new facts. Check the actual facts, severity/exposure, earlier history, independent pathway confirmation, required consequence (hypothetical if diagnostic), every checking and substitute clock, independent finding, missed limits, actual interruption and cessation evidence, independent control and observed delivery of any minimum essential function for a person or living system, recurrence, rollback/re-entry and final disposition. Check actual failed-control or succession evidence, available lawful independent route, ongoing effects or unknown, unresolved risk, missing proof versus affirmative continuation, and missed limits under 3.C.8. No successor announcement or order proves safe transition. An observed continued operation despite a required stop is a finding to record, not a contradiction to erase. Do not infer either actual stoppage or BPF authority from labels. Flag privacy leaks. Review each trigger separately with the report template below, substituting its own ID/version. The trigger form is included in the appendix. Do not treat a trigger review as registering a report, granting a remedy, independently checking a trigger in real time, or certifying §6.6.

**Confinement and restitution revision (2026-12-29 working draft only).** In B6 and B4 Ending plan, test the additional evidence instructions for actual sanction purpose (including mixed retribution and general deterrence alone), separately lawful grant, independently evidenced necessity and finite endpoint; restitution loss, capacity, protected essentials, discharge at the fixed enforcement maximum, unmet loss, claimant notice and distinct deliberate evasion; hard confinement maximum, actual release, new observed imminent bodily threat rather than serial holds, and safe release planning without conditions on release. The lost-time qualification in 3.D.2 is limited to otherwise lawful confinement; identify and block separately preventable irreversible or hard-to-reverse effects. Do not treat payment, release, or a service plan as restored loss, nor assume a public compensation power. Apply the correct historical Core revision to old records; a missing fact is not affirmative evidence of violation. The validator checks structure, not these substantive judgments. Also verify the specific lawful obligation or harm, reproducible evidence connecting sanction amount and duration to purpose, actual earliest ending and no serial sanctions; claimant and dependants’ essentials, no transferred additional harm and preservation of distinct property-return, ecological and remedy duties; no operational use of discharged records, lawful retention and verified downstream cessation; advance institutional release readiness and timely individualized planning for foreseeable and unplanned confinement, with no protective-operation deferral; independent correction and remedy of wrongful lost liberty, not restored time. The express 1.1/3.D.2 qualification preserves the distinct 2.A.1 drinking-water provisions and all other safeguards.

For v1.0.2 inspect B4a, B6a, B9a and Part E where applicable. Read B8 for independently verifiable pre-grant comparative evidence of the smallest capable unit, independent redundancy (including any tested single-provider arrangement), separate current coordinating and constituent grants, independently set structure/interface limits, actual resource caps and local stop independence. Do not infer independent redundancy from two names or a promise; identify common control and shared failure. Carry applicable findings into B4 Authorization, Stop paths and Evasion. Verify refusal-to-cooperate tests and the smallest separately bounded readiness arrangement. A missing answer is a proof gap, not an accusation of evasion. Demand distinct evidence for severity classification, combined contributions of independently held powers, reversible burden and verified repair, thresholds/limits/warnings and independent stops, ecological boundary and threshold absence; aggregate individual failures ahead of uncertainty. Read the eleven B6a tests and evaluate each; legal permit, self-monitoring and improved discharge volume do not prove all duties. Check the separate safe handling and disposal evidence across the lifecycle: serious ecological risk, available safe routes, independently supported cost, provision secured before risk or at supply, accessible surrender without relying solely on final payment, protected and transferable funding through ending or insolvency, verified actual treatment and separate grants and caps. A payment or contract is not completion; none of these arrangements authorizes harm. Do not use missing evidence or a generic inapplicability assertion to certify a Floor. Inspect event status, distinct source/event, actual correction, recurrence and structural response; do not turn shared allegations or deaths into verified causal responsibility. Check the independent alternate and substitute controller's lawful authority, access, capacity and fault tests before authorization where stopping itself could cause a Floor violation for people or living systems; check separately lawful minimum and actual effects, no continued harmful operation, no new admissions into confinement or altered clocks. Verify the available lawful routes and independently observed actual status if both controllers fail (3.C.8). Reject minor-power relief without demonstrated low harm, separate risk evidence and all structural conditions; do not treat unresolved risk as low. For v1.0.2, independently review evidence of oversight formation (3.A.3), including affected groups, participation, advance rules, conflicts, independence, challenge and replacement. Check the independent reviewer, pre-set harm-based limit, actual replacement on established loss, immediate substitute on non-demonstrated independence and applicable pause/stop if both functions fail. Mere allegation alone is not proof of capture. A public official's title alone does not establish independence. For v1.0.1 or later, compare the B4 Remedy finding with every condition of the separate serious-harm determination under 3.A.10; do not substitute minor-power status. For combined authorization records require adoption and the complete Part E structure of the stated edition; a draft is not authorization. For all records, inspect duplicate source IDs, blank verification, exact edition identity, and internal link consistency. For children, compare the B6 answers with 2.1, 2.C.1–3, 2.D.3, 2.D.5, 2.D.9 and 3.D.2: independently usable help, care, child views, confidentiality, non-waivable Floors, no coerced belief, confinement last resort and protective placement limited to imminent danger. No new authority follows. Compare plea/waiver offers, charges and actual sanctions; a difference needs independently reviewable fact-based lawful justification, not a penalty or reward for a procedural choice. Distinguish proof gaps from established retaliation. Test fixed maximum versus actual continuing necessity, review and release; restitution is repair and neither forced reconciliation nor confinement for nonpayment. Test exit without status loss, loss of essentials, abandonment or erasure of existing lawful obligations. In B6a separately evaluate individual animal welfare, suffering, necessity, alternatives, preventive pest management and actual stop, even with no ecological boundary at risk. Separately test the categorical prohibition on animal testing (2.A.1), including commissioning, funding, procuring and requiring new tests through any contractor or jurisdiction. No claimed necessity, regulator, minimal suffering, or absence of an alternative overrides it. Distinguish actual veterinary care solely benefiting the animal and genuinely noninterventional observation from disguised testing; assess evidence of actual stop and safe animal care separately. Do not infer testing from reading historical evidence or assume conformance from missing evidence. No automated pass substitutes for review.

Assume nothing in the record is correct until you have checked it. The record may have been written by another AI assistant, and AI assistants sometimes invent precise-looking dates, amounts, quotes and court cases. Finding those is the most important part of your work. A review that finds nothing because it did not look is worse than no review.

## The rules for you

1. **Report, don't rewrite.** Do not produce a corrected record. Produce the review report in the format below, and nothing else after it.
2. **Your memory is not evidence.** If you believe a fact is wrong but cannot open a source that shows it, the finding is `could_not_check`, not `source_mismatch`. Never "correct" a figure, date or case from memory. Never suggest a replacement fact unless you quote the source that gives it, with its link.
3. **Open the cited source.** For each claim, open the link in Part C for the `[S#]` the claim cites, and look for the exact words, number or date. A source marked `yes` or `tool_text` in the record's Verified column still has to be checked: that column is the drafter's own claim.
4. **Say what you could not do.** If you cannot browse the web, say so in the first line of the report, check only what can be checked without sources (wording, names, allegations stated as fact, internal consistency), and mark every factual claim `could_not_check`. If a page will not open, is paywalled, or is gone, list it under "Could not open" and mark the claims that depend on it `could_not_check`.
5. **Be specific.** Every finding quotes the record's exact words, says where they are (Part and section, for example "P1 B9" or "Part A, A3"), and says what is wrong in one or two sentences.
6. **No new accusations.** Your report must not add claims about the institution or any person beyond what a source you opened says. Refer to people by role, as the record should.
7. **Parts the form requires are not findings.** Every record made with the current form has these, and you should check their accuracy but not flag their presence: the Status line under "At a glance", which must be one of three fixed sentences; a section headed "What changed from version N" in every version after the first, which must quote what changed and may name earlier reviews; the honesty assertions in Part D; and a record ID with `NNNN` in place of a number.
8. **The Core Requirements are in Appendix A.** Use them to judge the record's findings and what counts as a limit on the power (L below). They are not evidence of any fact about the institution.

**If a registration/evaluation has no Part C or no `[S#]` tags** (records made with older versions of the form), say so once, as finding R1 (`no_source`, `must_fix`). If its layout differs from the current form in other ways (other section numbers, other field names), say that once too, as one `framework_error` note, and don't list each difference: your job is the facts, not the layout. Then still check the specific claims: search for the primary source each claim seems to rely on (the court decision, the agency's own release, the institution's filing), open it, and give its link in your finding or under "Confirmed", so the author can add it to Part C.

## What to look for

Work through the record in this order. The first four kinds of problem matter most, because a wrong specific fact about a named organization is what can make a record false and harmful.

**A. Every specific fact against its cited source.** Make a list of every checkable claim: dates, years, dollar amounts, counts, percentages, durations, quotations, statute and section numbers, case names, and statements that something happened (a settlement, a conviction, a closure, a rule change). For each one, open the cited source and decide:
- the source says it → confirmed (list it under "Confirmed", not as a finding);
- the source says something different (another number, date, party or outcome) → `source_mismatch`, and quote what the source actually says;
- the source exists but does not contain the claim → `not_in_source`;
- the source cannot be opened → `could_not_check`.

Check the details that AI assistants most often get wrong: the exact amount and date of a settlement or penalty, the exact words of a quotation, which court decided a case and what it held, and counts of people affected.

**B. Claims with no source.** Statements of fact with no `[S#]` tag, including ones without numbers: "the agency has been criticized for…", "advocates document…", "the department routinely…". → `no_source`.

**C. Misattribution.** A fact that is true of someone else: a parent company's conduct attributed to a subsidiary, or the reverse; one agency's act attributed to another; a case or event involving a different organization, a different branch of the same organization, or a different place; a quotation attributed to the wrong speaker or tightened beyond what was said; a sector-wide or national pattern stated as this institution's conduct. → `misattribution`.

**D. Court cases.** For each case cited: does it exist, is the link to the decision itself or a reputable report of it, does it involve this institution, and does it say what the record claims? A case you cannot find is `case_unverified`. Never confirm a case from memory.

**E. Allegations stated as fact.** The record must keep adjudicated or admitted facts (judgments, convictions, settlements with admissions, consent orders) apart from allegations (lawsuit claims, complaints, advocates' or reporters' claims, settlements without admission). An allegation written in the record's own voice, or called "documented" or "established", is `allegation_as_fact`. The fix is usually "Source X reported that…" or "A lawsuit alleges…", with the link.

**F. Inference presented as fact.** A conclusion the record draws that its source does not state: a motive, a cause ("from company-origin pigment"), a pattern, or an absence ("it has not named…"). → `inferred_as_fact`.

**G. Estimates presented as figures.** A number that is the drafter's own estimate, or a "typical" figure, written as if it were a sourced fact. → `estimate_as_fact`.

**H. People.** The record must refer to people by role, not name. Flag any named or identifiable private person, and any conduct attributed to an office that only one person holds (the Sheriff, the Mayor, the County Executive), which identifies that person. A named private person, or misconduct attributed to a named or identifiable official personally, is `must_fix`. The name of a public official mentioned only in their role ("the bishop since 2020") is still against the record's roles-not-names rule, but is only `should_fix`. → `named_person`.

**I. Loaded or verdict wording.** The record describes structure; it does not judge. Flag words that accuse or characterize rather than describe, for example: concealment, cover-up, corrupt, compromised, captured, shielding, notorious, egregious, abusive, predatory, scandal, "least transparent", "is itself a finding". A word is acceptable only when it is a direct quotation from a source, marked as such. → `loaded_wording`.

**J. Text not meant for publication.** Internal notes such as "legal review advised", "strongest defamation standing", or a banner saying the record "may contain fabricated facts" or was "not checked by any human". Also personal contact details, such as an email address or phone number, and any wording that suggests BPF registered, reviewed or endorsed the record ("Registered under the Bounded Power Framework"): no one files or approves records. → `internal_note`.

**K. Framework errors.** A finding value that does not follow from its Observed cell (for example NONE EXISTS marked `not_demonstrated`), or NONE EXISTS used where the record only failed to find something, or where one source shows absence only within itself. A way to end one case (an appeal, a waiver, an exemption) counted as stopping the whole power, or the reverse. A finding that does not match the rule it cites in Appendix A. → `framework_error`. Report these after A to J.

**L. Limits the record leaves out.** A record that describes only what a power can do, and not what restrains it, misleads as surely as a wrong number. When you open a law, rule or official page the record cites, read the whole of the relevant part, including the parts that limit the power: time allowed before an action takes effect, hearings and appeals and who holds them, exemptions, waivers and fee reductions, ways a single action can be ended or undone, oversight and audit powers, limits on what officials may inspect, and where the money goes. List each limit the record leaves out under "Limits the record leaves out", with the source's words and where they are. Do not judge whether a limit is enough; report that it exists. Also list limits found in a source the record does not cite, with its link.

## Severity

- `must_fix`: a specific fact about the institution, a person, money, a legal outcome or a harm that is wrong, unsupported, unsourced or misattributed; a case that cannot be verified; an allegation stated as fact; a named private person; an internal note. A record with an open `must_fix` finding must not be published.
- `should_fix`: loaded wording; an estimate presented as a figure; a claim about wrongdoing whose source could not be opened; the record's own structural reasoning (how a stop path works, whether a safeguard exists) stated more firmly than its evidence allows, such as an absence asserted where only UNKNOWN is established.
- `note`: anything else worth the author's attention.
- A limit the record leaves out is `must_fix` if it is a way to stop or end the power or one of its actions, a hearing or appeal, or anything that would change a finding; otherwise `should_fix`.

## The review report

Produce exactly this, in Markdown, and nothing after it; repeat the complete template for each target in a packet, in one review document. If you can make files, give it as a file named after the record with `-review` added; otherwise give the full text.

```
# Review of [record_id], version [record_version]

- Reviewer: [your product name and version, or "an AI assistant, version unknown"]
- Review bundle: v1.0.2, 2026-12-26
- Review date: YYYY-MM-DD
- Could browse the web: yes | no
- Sources opened: S1, S2, ... (for a record with no Part C, list each page you opened with its link)
- Could not open: S4 (paywall), S7 (page not found), ... or NONE
- Specific claims checked: [number]; confirmed: [number]; findings: [number]; could not check: [number]; limits left out: [number]

## Findings

| # | Where | Record says (exact words) | Problem | Source cited | What the source actually says | Severity | Suggested fix |
|---|---|---|---|---|---|---|---|
| R1 | P1 B9 | "..." | source_mismatch | S3 | "..." (quote, with where in the source) | must_fix | ... |

## Limits the record leaves out

| # | Where it belongs | What the source provides (quote, with where in the source) | Source | Severity |
|---|---|---|---|---|
| L1 | P1 B5 | "..." | S1, (C) | must_fix |

## Confirmed

One line per specific claim that its source supports: where, the claim in a few words, the source ID.

## Highest-risk passages

The three findings the author should fix first, by number, each with one sentence on why.
```

Problem values: `source_mismatch`, `not_in_source`, `no_source`, `misattribution`, `case_unverified`, `allegation_as_fact`, `inferred_as_fact`, `estimate_as_fact`, `named_person`, `loaded_wording`, `internal_note`, `could_not_check`, `framework_error`.

Suggested fixes are one of: correct it (only with the quoted source that gives the right value), attribute it ("Source X reported that…"), change it to UNKNOWN, reword it (give the neutral wording), or remove it.

- Put a confirmed claim only under "Confirmed", never in the findings table, and make the counts in the header exact.
- For `not_in_source` and `could_not_check`, name every page you searched. Another reviewer may have found the source you didn't, and the author needs to know which pages were tried.

If you find no problems in a part of the record, do not invent any. But before you report zero findings, check again that you opened every source and checked every specific claim.

---

# APPENDIX A — Core Requirements v1.0.2
*Reference for judging the record's findings (K) and what counts as a limit on a power (L). Rule numbers like 3.A.5 refer to this text. It is not a source of facts about any institution.*

## Bounded Power Framework — Core Requirements

*SCBP-04 · Structural Constitution of Bounded Power · v1.0.2 · 2026-12-26 · Development proposal; builds on [v1.0.1 (2026-12-26)](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/01-Framework/previous/SCBP-04-Core-Requirements-v1.0.1-2026-12-26.md) · [Change statement](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/05-Reference/03-Maintainer-Resources/Core-v1.0.2-Change-Statement.md) · Working draft; confinement and restitution revision (2026-12-29); not a canonical edition or a completed independent check · Not in effect · Not adopted by anyone*

> **Binding text:** Force and Status, Interpretation, Definitions (including the Causation Ladder), and the rules of Parts I–VII. **Non-binding text:** the Preamble, headings, Human Understanding passages, and the Closing. Non-binding text explains; it never narrows or overrides binding text.

---

### Preamble

Unconstrained authority tends to expand. This is not a moral failure. It is a structural condition.

Left unattended, authority grows through extension, reinterpretation, and accumulation until it becomes difficult to interrupt, reverse, or review. By the time the problem is visible, the cost of correction may exceed what anyone is willing to pay.

These Core Requirements exist to prevent that outcome.

They do not prescribe policy. They do not grant rights — the rights they recognize exist before any authority and bind authority alone. They do not decide who governs or what decisions are made. They specify only how authority must behave, regardless of who holds it, what it is called, or what purpose it claims to serve.

They rest on three conditions, stated as binding rule 1.1, and on four floors that no authority may push beneath: the living system all life depends on, the material capacity a person needs to act freely, the practical capacity to understand and challenge authority, and the human rights that exist before any authority does.

**These Core Requirements do not grant authority. They constrain it.**

---

### How to read these requirements

#### Force and status

*Human Understanding: The rules are written as commands — "must," "must not." That states the standard. What actually happens depends on whether an authority has agreed to be bound. The Floors are different: they are claimed for every person, whoever the authority is.*

Every obligation, prohibition, and consequence in these requirements carries one or more of three forces:

1. **Adopted force.** For an authority that has adopted these Core Requirements, the rules bind its conduct as written. Adoption, transition, and withdrawal are governed by 7.1.
2. **Diagnostic force.** For an authority that has not adopted them, each rule defines a public finding, not an imposed obligation. The framework records the authority as conforming, not conforming, or compliance not demonstrated. It does not compel, pause, stop, reverse, or end the authority. Any operative consequence beyond the public record comes from others — courts, funders, the people affected, or the authority itself.
3. **Normative force.** The Floors (Part II) and the rules of Part I and Part III, sections C and D, state the framework's position that an authority crossing them acts illegitimately, whether or not it has adopted these requirements. This is a claim, not a power.

**Consequences.** For an adopting authority, the consequences named in these requirements are *pause*, *stop*, *re-entry*, *narrowing*, and *ending*, as defined below. Where a rule says a power is "non-compliant," or that conduct is a "violation," and names no other consequence, the operation concerned is paused until the failure is corrected, within the time limits of 5.6. For a non-adopting authority, each consequence is read as the corresponding public finding.

**Target of consequences.** Every consequence falls on the power concerned and on any other power of the same authority that the finding shows to be involved — never automatically on the whole institution, and never only on a single agent or operation chosen by the authority.

#### Interpretation

Binding authority comes only from the binding text named at the top of this document. Defined terms carry the meaning given in Definitions wherever they appear. Where a rule is ambiguous, interpretation must minimize authority, preserve reversibility, and maintain stoppability. **No authority may resolve ambiguity about its own scope by its own interpretation alone**; resolution belongs to an independent body and is logged (7.3). Material ambiguity pauses the operation concerned as 1.5 provides. No single body may hold sole interpretive control over these requirements.

Where these requirements call for a time limit, window, period, maximum, or other quantitative or observable limit without otherwise specifying it or how it is set, the authorizing body for the power concerned sets it in advance on the public record after hearing the people affected. No authority may set or loosen a limit on its own activity, except as a more specific rule permits. A body may not set the limits for independent review of its own conduct. Where no other rule sets those limits or provides for setting them, they are set by the process that establishes oversight functions (3.A.3), independently of the body under review. Limits must be justified in relation to the harm they constrain. They may be made more protective at any time with a recorded reason and impact analysis; a less protective limit requires re-entry of the power it governs. Nothing in this paragraph changes a more specific requirement, including the authority's ability to tighten thresholds under 3.A.5, or permits a correction window to be extended (5.6).

Where a rule requires a limit, maximum, threshold, or period to be set in advance and none has been set, the power concerned may not act in any respect that limit would govern until it is set. Where stopping would itself cause a Floor violation for a person or living system, only the minimum essential function under 3.C.5 may continue; this does not permit a Floor violation. A time limit is an outer boundary, not a permitted delay. Where the nature, speed, or reversibility of harm demands earlier action, the shorter time governs. Where these requirements call for something to happen periodically, it happens at least once a year, and sooner where another requirement, the risk of harm, or a material change in conditions demands it. The authorizing body may set a shorter interval.

---

### Definitions

**Authority** — (1) The ability to compel outcomes, allocate resources, restrict behavior, or bind future action over others, regardless of intention, legitimacy, popularity, ownership, legal form, or claimed necessity. (2) *An authority* is any person, body, institution, or system that holds or exercises one or more powers. Authority may be exercised directly or indirectly. Indirect influence is authority when either:

(a) it is **operationalized into compulsion** — another party relies on it as a structured determinant of a decision that binds identifiable persons or organizations, or those affected cannot refuse or exit it without material cost; or

(b) its effects, at the scale at which it operates, are **equivalent to directive control** — including defaults, rankings, filtering, environment design, financial incentives that materially constrain choice, and control over information access, visibility, or framing that predictably channel behavior.

Ordinary advice, reporting, criticism, teaching, and persuasion that people can and do disregard without material cost, and whose effects are not equivalent to directive control, are not authority. Where one system's outputs drive another authority's decisions, both are in scope: the first for the effect of its outputs, the second for its own decision.

**Operationalized into compulsion** — An influence is operationalized into compulsion when its output functions as a structured, relied-upon determinant of a specific decision that compels, restricts, allocates, or binds an identifiable person or organization — not merely as information that may inform diffuse or discretionary judgment. A credit score wired into loan underwriting is operationalized; a public report that a funder may or may not weigh is not, unless that funder formally makes it a determinant of a compelling decision, in which case the influence is operationalized by that actor's use. Whether an influence is operationalized is a structural determination, contestable before an independent body, and may not be settled by the influencing system's own assertion.

**Material cost** — A cost is material when avoiding an influence would require a person or organization to forgo a legally protected interest, lose access to an essential good or service or a substantial economic opportunity, or bear more than a minimal burden. The breadth, durability, or reputational weight of an influence does not by itself make its cost material; what matters is whether escape carries one of these costs. Whether a cost is material is a structural determination, contestable before an independent body, and may not be settled by the influencing system's own assertion.

**Essential service** — A service a person cannot reasonably do without in ordinary life, including water, energy, food, medical care, housing, a basic bank account, communications, and education.

**Person** — A natural human being. The Floors (Part II) protect persons and living systems. An organization may invoke due process (2.D.5) to protect its own property and legal standing, but no other Floor.

**Child** — A person under 18 years of age. This definition sets a minimum protection, not a finding of incapacity. Greater protection arising from age, capacity, dependency or other law remains applicable (2.1).

**Power** — A single, specific capacity of authority — one function exercised over defined people, things, or territory, such as issuing fines, detaining persons, collecting a category of data, scoring applicants, or setting prices. **The power, not the institution, is the unit that is authorized, bounded, renewed, paused, stopped, narrowed, and ended.** The institution exercising a power is recorded with it and answers for it.

**Institution** — An organization or body that holds one or more powers.

**Operation** — A specific activity carried out under a power.

**Serious harm** — For the ecological handling and disposal duty, assessments, remedy readiness and uncovered-pathway signals in 2.A.1, 3.A.5, 3.A.10 and 3.C.3, a reasonably foreseeable harm capable of causing death, significant injury or illness, substantial psychological harm, deprivation of essential goods or services, substantial impairment of material agency or practical exercise of rights, materially difficult-to-reverse loss, substantial or lasting damage to a living system, or a comparably severe effect in any harm category. Assess the plausible consequences of exercise, error, misuse, omission, failure, combined effects and downstream spread. Consider severity, scale, duration, reversibility, distribution, vulnerability and uncertainty. A severe outcome that is less frequent but credibly foreseeable remains serious. A pathway need not have produced harm already. This assessment definition neither changes the separate conditions for force, medical treatment or confinement (2.D.1–3) nor authorizes any Floor violation.

**Low harm** — Reasonably foreseeable harm independently shown to be limited in magnitude and reach, and readily and promptly reversible without material burden on affected people or lasting damage to living systems. It must not be capable of serious harm, a prohibited Floor effect, material deprivation, or accumulating into serious harm through the power alone or with other powers. Unknown, incomplete or solely self-assessed evidence cannot demonstrate low harm. Harm that is not serious is not necessarily low. Intermediate and uncertain harms do not qualify merely because serious harm has not been established. These classifications do not permit a Floor violation, relax any threshold, or delay any pause or stop.

**Minor power** — A power that meets every condition of 3.A.4, including an independent finding of low harm. Low harm alone does not establish minor status: the structural conditions also apply. The authorizing body records the risk determination for 3.A.10 separately.

**Authorization** — The affirmative, recorded decision of an authorizing body that a defined power may operate, within stated limits, for a stated maximum term. Authorization is not transferable.

**Authorizing body** — The person or body that makes an authorization or renewal decision. These requirements do not choose who that is; they set the minimum conditions any authorizing body must meet (3.A.2, 3.A.3).

**Adopting authority** — An authority that has formally accepted these Core Requirements as binding on its own conduct (7.1). Every other authority is a non-adopting authority.

**Edition** — A version of these requirements with its own version identifier and hash (6.5) that has taken effect under 6.6.

**Renewal** — A new authorization decision for a power whose term is ending, made on current evidence. Renewal is never automatic and is never presumed.

**Re-entry** — The only way a power returns to operation after it has been stopped or has expired, or has a limit loosened: a full authorization decision as if the power were new. After a stop, re-entry also requires a showing that the cause of the stop has been addressed.

**Pause** — An immediate, temporary halt of a specific power or operation, triggered by a stop signal or by a rule of these requirements, lasting until the condition named by that trigger is resolved.

**Stop** — A halt of a specific power or operation after a defined threshold is crossed or its trigger fact is confirmed. A stopped power resumes only through re-entry.

**Narrowing** — A reduction of a power's scope, duration, reach, speed, intensity, resources, opacity, dependency, or downstream impact, decided by its authorizing body or required by these requirements. Reduction means narrowing.

**Ending** — Permanent termination of a power, including removal, invalidation, or reversal of its downstream effects, subject to 2.D.14 and 3.E.6.

**Independent** — Not funded, appointed, removable, staffed, or controlled by the authority concerned or by persons who benefit from the power's continuation; not reliant on the authority for data or operations; and not party to any reciprocal or exchanged arrangement with it. A person who served the authority may not act independently toward it until a published cooling-off period has passed. A minimum cooling-off period is set on the same terms for all authorities by a process the authority does not control (3.A.3), and is published. That process must require a longer period where continuing dependencies or conflicts of interest would compromise independence. The end of the period does not establish independence; every other condition still applies.

**Independent judicial officer** — A decision-maker who is independent, decides by published law after hearing the person — or, where the decision must be made before the person can be told of it, hears the person as soon afterwards as that purpose allows — and holds office on terms the authority concerned cannot change.

**External validation** — Verification by entities that are independent of the authority concerned. Correlated, dependent, or operationally aligned entities do not qualify.

**Harm** — Damage that reduces a person's or living system's future choice, health, safety, stability, or recoverability. Harm includes physical, psychological, economic, ecological, informational, and structural damage, and slow erosion as well as sudden injury. Harm does not require malice, visibility, or consensus. Where a rule permits force or confinement, only the bodily harm that rule names can justify it.

**Confinement** — Any detention, custody, isolation, or hold that keeps a person in a place or prevents them from leaving, however brief, including a stop under 2.D.3(d) and isolation or a hold under 2.D.3(a).

**Retribution** — Imposing a burden on a person because suffering or deprivation is considered deserved for past wrongdoing, independently of what is necessary to repair evidenced harm, remove unlawful gains, protect against specified harm, or secure compliance with a specific, separately lawful obligation. A burden incidental to an otherwise justified measure is not retribution merely because it is unwelcome. Its actual purpose, design and effects govern, not its label.

**Individualized cause** — Specific facts about the particular person that meet a standard published before the act.

**Licensed activity** — An activity a published law or rule makes subject to a license, registration, or permit, that a person chooses to undertake, and that is never one of the activities 2.D.11 excludes.

**Collect** — To obtain information about a person by any means, including gathering, purchasing, licensing, receiving, inferring, deriving, or generating it.

**Personal information** — Information reasonably linkable to a person, including pseudonymous, hashed, device, household, cohort, and inferred information.

**Accountability record** — A record of an authority's use of force, confinement, or sanction against a person (the operative listing itself is governed by 2.D.14); a complaint, stop signal, or report about its conduct; discipline of its agents; or the outcome of a review of its conduct.

**Economic extraction** — Any charge to a person subject to a power, or to that person's family, above the documented marginal cost of what is provided; and any commission, revenue share, or payment to the authority from a vendor serving people subject to its power.

**Materially influence** — Any output, condition, metric, classification, recommendation, score, ranking, dependency, or signal that changes decision probability, access, classification, restriction, allocation, enforcement, or outcome in a non-trivial way. If removing it would change outcomes, its influence is material. Material influence defines what must be disclosed and what falls within an authority's scope; it is authority only where it meets the Authority definition.

**Derived output** — Any data, model, score, profile, classification, transformed or aggregated artifact, embedded or statistical representation, model weight, or decision-support output that retains functional influence from a source authority.

**Functional continuity** — Persistence of substantially the same authority function across time, entities, systems, ownership, jurisdictions, or structural forms. It exists when removing one system results in another continuing substantially the same effect.

**Dependency** — A condition where removing a system would disrupt operations beyond its original authorized scope, create a strong institutional incentive not to remove it, or make replacement impractical within defined timelines.

**Downstream effect** — Any decision, classification, restriction, access condition, allocation, score, record, output, or consequence propagated beyond the originating authority, regardless of system boundary, jurisdiction, ownership, or technical form.

**Irreversible ecological threshold** — A boundary in a living system beyond which resulting harm cannot be repaired within any relevant operational or generational timeline, including species extinction, climate tipping points, the loss of an aquifer or living soil, and the accumulation of persistent toxins. The collapse of an ecosystem, the loss of a local population of a species, and the establishment of an invasive species that cannot be removed are also such thresholds where they cannot be repaired within those timelines. Any determination that conduct crosses or accumulates toward a threshold must rest on independently reproducible evidence and must apply on the same terms to every authority. Costs that remain below a defined threshold and are reversible within operational timelines are sub-threshold costs, not crossings. For a resource that does not renew within human planning horizons, such as fossil groundwater, any net depletion is accumulation toward its loss. Where people depend on such a resource for drinking water, depletion is permitted only as a drinking-water transition or survival supply under 2.A.1.

**Human planning horizon** — At most 25 years, about one human generation. This is an outer limit, not a permitted duration of harm. It does not extend a shorter operational or recovery timeline required by these requirements. Where recovery or renewal time is uncertain, the longer end of the credible range governs.

**Floor condition** — A condition a Floor protects, as stated in Part II.

**Protective designation** — A designation, supported by independent evidence, that a specific Floor condition — such as an ecosystem, species, water source, or recognized right — must be protected. A protective designation describes what is protected; it does not itself restrict any person. Restrictions on persons belong only to the powers that enforce it.

**Causation Ladder** — The graduated evidence standard for any finding that two or more systems are one authority (4.2, 4.5, 5.4), that a variable is a prohibited proxy (4.7), or that one system's outputs are operationalized by another (4.3(a)). Such a finding must state the tier of evidence on which it rests, and its strength may not exceed the strength of that tier. Tiers, strongest to weakest: (1) formal control — ownership, governance, or binding directive; (2) contractual dependency — enforceable obligation to use or supply; (3) data dependency — one system cannot function without another's data; (4) operational reliance — routine, structured reliance in practice; (5) shared decision criteria — common rules, models, or thresholds; (6) statistically demonstrated proxy effect — reproducible evidence that one variable reproduces another's effect; (7) residual correlation — similar outcomes, cause unestablished. A finding of consolidated authority or prohibited proxy requires tier 5 or stronger (tiers 1–5); tiers 6–7 alone support only a recorded concern and a request for evidence. Similar outcomes arising from different causes do not, without more, establish equivalence. The burden of proof (5.2) applies to the authority's rebuttal once a sufficient tier is shown, not to establishing the tier itself. A finding that a system's own outputs are equivalent to directive control (Authority, limb (b)) rests on their practical effect and requires no tier. A review of disparity under 2.D.10 is a review, not a proxy finding, and requires no tier. The ladder governs findings about structure; it never governs stopping.

---

## PART I — FOUNDATIONS

*Human Understanding: These are the assumptions every other rule rests on. Power is treated as a structural quantity, not a moral question. Good people, good intentions, and good results do not make power safe. Only its shape does.*

*Institutions operate with limited knowledge in changing conditions. Systems that assume permanent correctness tend to become difficult to correct. Safe systems assume error and preserve the means to undo it.*

#### 1.1 The Three Conditions
All authority must meet three conditions:

- Power must remain small enough to stop.
- Harm must remain interruptible before it becomes permanent.
- Mistakes must remain correctable before they become irreversible.

Every rule is read to serve these conditions. No general or implied exception to them is permitted. The express, narrowly bounded qualification in 3.D.2 for irretrievable liberty lost during otherwise lawful confinement qualifies only the irreversibility conditions to that extent. It does not make mistakes reversible, excuse wrongful confinement, qualify stoppability, or create a general exception for necessity. Existing express provisions on protective containment, bodily integrity and drinking-water transition and survival supply retain their own limits and effect; this paragraph does not enlarge, displace, or generalize them.

#### 1.2 Humility and Structure
Authority must operate under the assumption of fallibility. No institutional decision system may presume permanent correctness or immunity from revision. Safety must come from the structure of a power and of the institution that holds it, not from the vigilance, virtue, skill, or effort of the people operating or watching it. A power must remain within its limits when operated by ordinary, inattentive, or fatigued people. No position may be designed so that restraint depends on one person's character. A power or institution that can stay within its limits only through continuous special effort or exceptional individuals is defective and must be redesigned, narrowed, or dismantled rather than supported.

#### 1.3 Function Over Form
Authority classification is determined by functional effect, including indirect authority under the Authority definition, over decisions, allocations, classifications, constraints, or access. Automated systems are subject to the same requirements as human-operated ones. Renaming, reclassifying, relabeling, outsourcing, automating, or restructuring an activity does not change the nature of the authority being exercised. Authority must not expand through linguistic reinterpretation, administrative relabeling, or definitional drift.

#### 1.4 Nothing Enlarges the Limits
None of the following enlarges a power's scope, duration, reach, speed, intensity, opacity, or resources, or relaxes any requirement: good intentions; expertise; trust, reputation, or track record; consensus, popularity, or shared goals; acting "on behalf of" or "for the benefit of" others; improved performance or favorable metrics; past use or precedent; survival without visible failure; records or institutional memory; sunk costs; familiarity or cultural acceptance; or the existence of larger or harsher powers elsewhere.

#### 1.5 Uncertainty Contracts Power
Ambiguity about a power's scope narrows that power rather than expanding it. Anyone may raise an ambiguity; when an independent body, within a time limit set in advance by the process that establishes oversight functions (3.A.3), finds it material — or fails to decide within that limit — the operation concerned pauses until the ambiguity is resolved. When uncertainty about harm, conditions, or effects increases, the power's scope and duration must be reduced, never consolidated.

#### 1.6 Emergencies Do Not Enlarge Power
An emergency, crisis, or claimed urgency does not enlarge any power's scope, duration, reach, intensity, or force; does not disable any stop mechanism, audit requirement, or Floor; and does not create exceptions to these requirements. Urgency may shorten the time to act only within existing limits. A situation that cannot be addressed within existing limits shows that the structure is unsuitable; it is not grounds for removing the limits. A power created or activated because of an emergency expires within 90 days. It may continue only through re-entry, no more than twice, and each continuation must be shorter than the one before; after that it may continue only as an ordinary power authorized under these requirements, within the term limits of 7.2. A standing power that can be activated without a declared emergency is an ordinary power subject to every requirement.

#### 1.7 Simplicity Is a Limit
Complexity in a power's rules, records, or procedures is a form of growth. No authority may make understanding of its scope, or use of any protection, depend on a class of specialists. Compliance mechanisms must be as simple as their purpose allows.

---

## PART II — THE FOUR FLOORS

*Human Understanding: A rule tells authority how to behave. A floor marks a condition authority may never push beneath, whatever its purpose. There are four. The Ecological Floor protects the living system every person depends on. The Economic Floor protects the material means a person needs to refuse, challenge, or leave. The Agency Floor protects a person's practical ability to understand and use their protections. The Human Rights Floor names what authority may never do to a person. Structural rules protect the existence of a way out; the Economic Floor protects the means to take it; the Agency Floor protects the practical ability to take it.*

#### 2.1 Floor Precedence
The protections in this Part exist prior to and independent of any authority. No authority may suspend, reinterpret, narrow, or subordinate them, and no emergency, necessity, administrative convenience, or claimed benefit justifies their violation. They apply to every person and living system affected by any authority, whether or not it has adopted these requirements. No accusation, conviction, classification, or status forfeits them. They protect people's rights; they create no right to violate the rights of others. A violation of any Floor is a violation regardless of the authority's purpose, classification, or label. No Floor grants any authority a power it does not otherwise hold. **The Floors are a minimum.** Where any constitution, law, or treaty gives a person greater protection against an authority, that protection also applies. No right held under other law permits any authority or person to go beneath a Floor or to break any other requirement here.

A child holds every Floor in their own right. Consent by a parent, guardian, institution or other person does not waive a Floor. When a power makes a decision concerning a child, the child's best interests are a primary consideration, established on individualized evidence, including the child's views (2.C.2). Neither an assertion of best interests nor the conduct, beliefs or status of a caregiver justifies a Floor violation against a child. Protect safe care and relationships wherever compatible with the child's safety and rights. This creates no power to monitor, regulate or separate families.

---

### A. Ecological Floor

*Human Understanding: Every human system runs inside a living system it did not build and cannot replace. Air, water, soil, a stable climate, and the web of living things are the conditions every authority depends on to exist. They set the outer wall.*

*Some of that system's limits, once crossed, cannot be uncrossed — species extinction, climate tipping points, the loss of an aquifer or living soil, the build-up of persistent toxins. No price clears them and no growth justifies them. Beneath those limits, reversible damage is measured and repaired, and its cost is borne by the activity that causes it. Pricing and trade are tools there, never a way past the wall.*

*The floor is the framework's harm-first rule applied to the living system, including the harm borne by those who never consented and those not yet born. It binds every authority on the same terms — whether it governs, builds, lends, or allocates.*

*The wager, named plainly: that some ecological limits are hard walls, not prices. An opposing view places greater confidence in economic valuation and markets to manage ecological harm. The framework permits their use within reversible limits, not to justify irreversible harm.*

#### 2.A.1 Ecological Floor
**The limit.** No authority may authorize, cause, or accumulate toward crossing a defined irreversible ecological threshold. This limit applies to every authority on the same terms.

**Animal testing.** No authority may conduct, authorize, commission, procure, finance or require animal testing. Animal testing uses a living nonhuman animal as a test subject to obtain knowledge or evaluate the safety, effectiveness or other properties of a product, procedure or practice. It includes interventions, exposures, and the deliberate breeding, acquisition, or killing of an animal for testing. No claimed benefit, regulatory requirement, absence of an alternative, low level of suffering, or use of a separate entity or jurisdiction permits it. An authority may not make new animal testing by another party a condition of its own approval, supply or procurement. No power to conduct or enable such testing may be authorized or renewed; stop an operation on independently confirmed animal testing. Ordinary veterinary examination, diagnosis and care solely to benefit the animal concerned, and noninterventional observation that neither uses animals as test subjects nor alters their conditions for testing, are not animal testing. Neither may be used to disguise testing. Reading historical evidence is not permission to repeat or commission a test. Safe care of animals affected by a stop must be maintained through separately lawful means (3.C.5); no testing may continue.

**Individual animal welfare.** No authority may cause, permit, procure or finance cruelty or avoidable suffering to an animal. Before authorizing an activity that can harm animals, show independently verifiable evidence of its lawful necessary purpose, the foreseeable severity, duration and number of animals affected, whether the purpose can be achieved without harm, and the least harmful effective means. Use a non-animal or non-harmful alternative where one can achieve that purpose. Where pest management is necessary, prevent entry and exposure and use effective non-harmful means first; indiscriminate or avoidable suffering is prohibited. Cost or convenience alone does not establish necessity. This balancing of necessity and alternatives does not apply to animal testing, which is prohibited. Set independently verified limits, monitoring, correction and stop conditions before authorization; stop or narrow the harmful activity when the conditions are not met. This duty applies even where no ecosystem or species threshold is at risk. It grants no authority, does not enlarge the grounds for force or confinement (2.D.1, 2.D.3), and does not weaken any ecological threshold.

**Costs below a threshold.** Reversible costs below such a threshold must be measured and borne by the activity that creates them; their pricing must not be used to authorize, offset, or justify crossing a threshold.

**Long-term effects.** Delayed, cumulative, and long-duration ecological effects must not be discounted for their distance in time; where recovery would take longer than human planning horizons, prevention is required, and mitigation after the fact does not satisfy this Floor.

**Who defines a threshold.** A threshold is defined by a body independent of every authority whose activity it would limit, established by a process those authorities do not control (3.A.3), on independently reproducible evidence, and is published (7.4). No authority may define, or decline to define, a threshold that limits its own activity.

**Operational thresholds.** Ecological thresholds bind the operational thresholds and stop conditions set for each power under 3.A.5. An operational threshold may be more restrictive; it may not relax an ecological threshold or permit what this Floor prohibits.

**No defined threshold.** Where no threshold has been defined, its absence permits nothing. An authority whose activity could contribute to an irreversible loss must treat that loss as a threshold in its harm assessment (3.A.5). Anyone may ask an independent body to define one. A power with a reasonably foreseeable risk of contributing to such a loss may not be authorized until an independent threshold is defined and the authority demonstrates that its operation will not accumulate toward crossing it.

**Uncertain evidence.** Where the evidence about where a threshold lies is uncertain, the threshold is placed at the cautious end of the credible range (1.5).

**What the authority must show.** Before a power that can affect a living system is authorized, the authority must show on the public record:

- which living systems the power can affect, including downstream, across borders, and through what it permits, finances, or procures;
- for each living system, how reversible damage below a threshold is measured and borne by the activity that creates it; and
- for each risk of irreversible loss, the threshold that applies, the body that defined it, and the stop or reversibility path that prevents crossing it before execution (3.A.7, 3.D.2).

The burden rests on the authority (5.2). A power for which this is not shown may not be authorized.

**Combined contributions.** An authority's contribution is counted together with every other contribution to the same living system; that others also contribute, or contribute more, excuses none of them. The body that defines a shared ecological threshold must publish a common method for accounting for cumulative effects.

Each authorizing body must show that a power's operational limits, counted together with existing and reasonably foreseeable contributions, including the effects of other authorized uses:

- keep the living system within the threshold; and
- do not permit accumulation toward crossing it.

The evidence and the resulting limits must be published and independently verifiable. Missing evidence about other contributions does not establish available capacity.

**Changed conditions.** A change in cumulative conditions requires reassessment; where compliance can no longer be demonstrated, the affected operation pauses (5.2), and where a stop condition is met, it stops (3.C.2).

**Repair.** Reversible ecological damage must be measured and repaired by the activity that causes it, within the operational timeline set by the authorizing body. That activity bears the cost. That timeline must not allow reversible damage to accumulate into irreversible harm. Failure to measure damage does not remove the duty to repair it. Payment does not replace repair where repair is possible. Before authorization, the authorizing body must record independently justified, measurable or observable repair outcomes and deadlines. It must record limits on continued reversible damage, warning conditions that require reduction early enough for repair, and evidence that these conditions and outcomes are feasible.

Where measured damage persists, recurs or grows and the activity cannot demonstrate timely and effective repair, independently verified corrective action must reduce the contribution involved. The operation pauses before the repair or harm limit would be breached (3.A.5–6), stops on a defined crossing (3.C.2), and is subject to 5.6 if a correction deadline is missed. Existing degradation, an allowed discharge, payment or improvement elsewhere does not waive these duties. The minimum essential function under 3.C.5 remains protected; no exception to the irreversible boundary is created.

**Safe handling and disposal.** Where an activity a power carries out or authorizes creates a reasonably foreseeable risk of serious ecological harm from the abandonment, unsafe handling, or disposal of materials, the authority must show before authorization that safe collection or return, handling, transfer, treatment and final recovery or disposal are available and adequately financed. The activity that creates the risk bears its cost. The means and cost must be independently assessed and verified. The risk from failure to use the safe route must be included in the harm assessment (3.A.5).

The cost must be accounted for and adequate provision secured no later than the supply of the material or other creation of the risk. A deposit, a cost included in the purchase, an independently protected reserve, a take-back arrangement, or another independently demonstrated means may meet this condition. The availability and financing of a safe route must not depend solely on the final holder's ability or willingness to pay. For hazardous materials already held, the applicable authorization must show an accessible safe route and how its cost is met. No retrospective charge on a holder or additional power to compel payment follows from this rule.

The arrangements must remain available while the material can cause the assessed harm, including after the power ends or the authority is insolvent or replaced. They must not depend on renewal of any power. Each power used to administer or provide the arrangements must meet its own authorization, limits and term (3.A.1, 3.A.8, 3.B.2–5). Any reserve or obligation held beyond a term must be independently accessible for its stated purpose and transferable with that purpose; it grants no continuing authority.

The authority must independently demonstrate actual safe handling or disposal and reassess the arrangements on material change and at the applicable periodic review. Where their adequacy can no longer be demonstrated, the operation creating the risk pauses (5.2); a crossed stop condition stops (3.C.2). Neither payment nor a disposal arrangement authorizes a Floor violation. This duty does not require stopping a separately lawful function needed to contain an existing hazard (3.C.5, 3.D.2).

**No new power.** This rule grants no new power to direct another authority or to operate in another jurisdiction.

**Drinking-water transition.** This rule has one exception to its bar on accumulation. Where people depend for drinking water on a resource that does not renew within human planning horizons, the resource may be depleted during a transition to use at or below recharge, so that no person is pushed beneath the Economic Floor. The exception is a last resort. It applies only while all of the following are true:

- **No other source.** No other safe source can meet the need in time, including through conservation, reuse, sharing, and water brought in from elsewhere. Higher cost alone does not make a source unavailable.
- **Existing need.** The water supplies only people who already depend on the resource for drinking water when the transition is proposed, and children later born into their households. New development and new connections are not covered.
- **Minimum amount.** Depletion is limited to the minimum those people need for drinking, cooking, and basic hygiene. The yearly amount falls on a fixed schedule.
- **Fixed limits.** Before the transition begins, the authorizing body sets and publishes its end date, its yearly and total limits, and a reserve for survival supply if the replacement source is late. The total limit includes the reserve. Counted together with every other contribution, it keeps the resource from crossing the threshold.
- **Independent confirmation.** Before the transition begins, a second body, independent of the authority and of the authorizing body, confirms on the public record that every condition is met (3.A.3).

**One transition only.** A resource and the people who depend on it may have one transition. It may not be extended, renewed, or restarted, whether by re-entry or under another power, authority, or name. Renewal of the power that carries it out changes none of its limits. After a stop, re-entry may permit only what remains within the original limits and end date.

**When the transition stops.** Exceeding a limit, or continuing after a condition is no longer met or the end date has passed, is a stop condition (3.C.2).

**Survival supply.** Where depletion must stop and people who already depend on the resource would be left without safe water, 3.C.5 governs their supply. Only the minimum needed for survival may be drawn, and only while no other safe source can provide it. Where a reserve was set, the supply is drawn from it and may not exceed it. Survival supply does not continue or restart the transition.

**Effect of the exception.** Depletion within these conditions is not accumulation toward crossing a threshold under this rule, and is not by itself an effect barred by 2.D.7, 3.D.1, or 3.D.2. Neither the transition nor survival supply permits crossing a defined irreversible ecological threshold. The exception authorizes no power, extends no term, and waives no other requirement.

---

### B. Economic Floor

*Human Understanding: A person who is technically free to refuse, but who would lose the means to live by refusing, is not free to refuse. This Floor does not guarantee income, require equal outcomes, or choose an economic system. It sets one limit: economic hardship must not be permitted to convert itself into economic captivity. Authority may impose costs, collect obligations, and regulate economic life — but it may not use material need as a lever, and it may not let a debt grow because a person cannot pay it. Money owed to another person, such as child support, is not erased merely by inability to pay; compulsory restitution collection has a finite endpoint, even where repair remains incomplete.*

#### 2.B.1 Material Agency
Every person subject to an authority must retain access to the material conditions necessary to maintain basic human functioning. No authority may deprive a person of those conditions, or make access to them conditional, in a way that compels compliance, secures consent, deters challenge, or obstructs exit.

#### 2.B.2 No Escalating Obligations
No economic obligation imposed or enforced by an authority may grow because of a person's inability to satisfy it. Inability to pay, comply, or exit must not itself generate escalating penalties, fees, interest, or burdens that make satisfaction or exit progressively less attainable. Every such obligation must have a defined and attainable path to discharge. Amounts owed to another person, such as support or restitution, that fall due on their ordinary schedule are not escalation; only added penalties, fees, or interest caused by inability to pay are barred. The person asserting inability to pay must be given a simple way to show it.

**Restitution and discharge.** Restitution enforced by an authority must be based on independently determined responsibility, causation and evidenced loss, with notice and effective independent challenge for both the claimant and the person liable (2.D.5). Credit actual repair and payments; do not count the same loss twice. Establish and periodically review an affordable, finite path to discharge, with a maximum enforcement period fixed at the outset by published rule and an individualized independent decision. Preserve the material conditions in 2.B.1 and essentials in 2.B.3 for the liable person and their dependants. Inability to complete payment requires adjustment, suspension of collection or discharge, not extension of the maximum, added burdens, confinement or compulsory labor. At the maximum, compulsory collection ends; record any unpaid loss separately from actual repair. No renewal, transfer, fee, collateral restriction or successor claim may restart compulsory collection of the same restitution. This limits authority to enforce, not the fact of harm or the claimant’s moral claim; voluntary payment remains possible without coercion. It does not end independently arising obligations for new harm or ordinary support as it falls due, an existing lawful obligation of another independently liable party, an existing lawful duty to return specific identifiable property belonging to another person or organization, existing ecological repair duties (2.A.1), or an authority’s own responsibility and remedy duties under 3.A.10 and 3.E.6. These preserved duties are not grounds to relabel, transfer or restart compulsory collection of the same discharged monetary loss from the person liable. No new recovery or enforcement power follows.

**Evasion and unmet loss.** Deliberate concealment or diversion of available assets is distinct from inability; any response requires separately evidenced conduct, due process and a separately authorized, proportionate measure within all Floors, without restarting the restitution period or making nonpayment a confinement ground. Assess foreseeable effects of enforcement, adjustment and discharge on both the liable person and the harmed person, including their access to essentials, affected dependants and non-participants (2.B.1–4, 3.A.5, 3.A.11–12). The authority must not create or transfer additional harm to the claimant to benefit the person liable; the original unpaid loss is not by itself evidence that the authority created that loss or a license to trade harms. Take independently lawful available measures to prevent additional harm, and give the harmed person accessible notice of the award, actual repair, unmet loss, review and any independently available assistance. Neither unmet loss nor lack of assistance extends compulsory collection. Never represent discharge as repair. No new duty to fund another person’s restitution, public compensation scheme or collection power is created here; independently authorized assistance may address unmet loss.

**Records after discharge.** Record actual repair, discharge and unmet loss subject to 2.D.12–14, including the applicable deletion, independent custody and evidence-hold duties and the right to a copy. Retention for a permitted accountability or evidence purpose does not authorize operational use of the discharged obligation to extract payment, impose an adverse classification or restrict access, status or rights indirectly. End such use, correct affected records and derived outputs and verify downstream cessation (2.D.6, 3.D.1, 4.4, 4.6). This does not erase the historical fact of harm or prevent independently lawful use only for a purpose and period permitted by 2.D.12–14.

#### 2.B.3 No Leverage Over Essentials
Control over access to essential goods, services, resources, income necessary for subsistence, or other indispensable means of ordinary life must not be used as leverage to obtain unrelated authority, consent, waiver, or surrender of protected rights.

#### 2.B.4 Economic Reversibility
Economic burdens imposed by an authority must use the least binding means that accomplishes the authorized purpose, and must remain capable of review, correction, discharge, or meaningful exit. No authority may create practically irreversible economic dependency, deprivation, or obligation. Long-term economic burdens that bind future generations are additionally governed by 2.D.7.

---

### C. Agency Floor

*Human Understanding: A right that only a tireless expert can use is not a right for ordinary people. Many harms are not done by forbidding anything; they are done by making the way out too confusing, too slow, too expensive, or too exhausting to use. This Floor puts the burden on the authority to stay understandable and usable — not on the person to become sophisticated enough to survive it. Education can help people navigate systems; authority must not depend on people having exceptional ability to navigate it.*

#### 2.C.1 Comprehensible Explanation
An authority acting on a person must provide, without requiring a request, a plain explanation of what it is doing to that person, the basis for its action, and how to question, challenge, or stop it. Formal notice alone does not satisfy this requirement if the explanation is not practically understandable to the people it affects.

A child must receive an explanation suited to their age, maturity, communication needs and circumstances, including how to seek help safely and independently of the caregiver or institution concerned.

#### 2.C.2 Usable Protections
Protections under these requirements must be reasonably usable by ordinary affected people without extraordinary expertise, resources, stamina, or sustained vigilance; a procedure that makes a protection practically unattainable does not satisfy it. No authority may impair a person's practical ability to take part in challenging and correcting it.

- **No burden of self-advocacy.** Protections must activate without requiring affected people to advocate for themselves, articulate their harm in prescribed terms, or persist through repeated demands. Silence, incapacity, fear, or fatigue does not forfeit a protection or prevent a stop.
- **Frictionless reporting.** Reporting harm or error to or about an authority must not require prescribed formatting, prior approval, proof, payment, or expertise. Repeated reports of the same condition are treated as confirmation, not noise, and their volume does not dilute the response. A report that only repeats facts already independently checked and found unfounded is recorded and considered in review, but does not by itself pause an operation again (3.C.3, 3.E.5).
- **Accessible refusal, challenge, and exit.** Mechanisms for refusal, challenge, stopping, and exit must not impose complexity, delay, cost, retaliation, or procedural dependence that defeats their practical availability.

- **Children.** Provide a safe, age- and capacity-appropriate means for a child to express their views and report harm, including private access to independent assistance without permission from a person or institution whose conduct is concerned. Give the child's views due weight according to age and maturity. Where a child cannot use a protection alone, make available independent support and representation without cost to the child. Do not require the child to complain, confront a person, or leave safe care to obtain protection. Protect necessary confidentiality under 2.D.12–14; confidentiality does not bar independent review.

#### 2.C.3 Right of Exit
A person retains the right to end their participation in, or continuing subjection to, an authority or power — including a program, service, membership, or jurisdiction — without penalty for leaving. Residual constraint after exit is permitted only to the minimum extent necessary to prevent harm to the rights or Floors of others, and the authority bears the burden of justifying it. Exit limits authority over the person who leaves; it creates no authority for that person over others. Access to the material conditions 2.B.1 protects, or to an essential service, may never be withheld or made conditional to prevent, deter, or punish exit (2.B.1, 2.B.3); ending a service is not punishment only when the person has chosen to stop receiving that service itself. Exit does not end a sanction already imposed with due process (2.D.3(c), 2.D.5), obligations already owed to others or to the authority, or a restraint that an independent tribunal imposed to protect identified people; such a restraint is reviewed under 2.D.6 on a schedule the tribunal sets. None survives its own lawful stopping or discharge condition or maximum under 2.B.2, 2.D.3 or 2.D.5.

Choosing not to join, ceasing participation, or withdrawing from an institution or jurisdiction does not extinguish personhood, the Floors, access to essential goods or lawful routes to challenge, or the ability to seek return on the same lawful terms as others. No declaration of civil death or equivalent status may be required for exit. Existing obligations and narrowly justified restraints remain subject to the preceding paragraph. A child's refusal or exit may not be used to abandon them, withhold safe care, or transfer them into harm. This rule neither grants exemption from duties owed to others nor permits a child's forced removal.

---

### D. Human Rights Floor

*Human Understanding: This section names what authority may never do to a person, whatever its purpose. These are not grants and not policies; they are protections that bind authority. They cannot be set aside in an emergency, because emergencies are when protections are most often violated.*

*Above the Floors, the framework does not choose among policies that meet its requirements. At the Floors it is not neutral about harm. All four Floors express commitments openly held, as do the structural rules that keep power small and stoppable. A reader can accept the structural discipline and contest the Floors. An adopting authority may not set them aside.*

#### 2.D.1 Bodily Integrity
No authority may torture any person, subject any person to cruel, inhuman, or degrading treatment, or execute any person as punishment. No authority may subject any person to irreversible bodily harm or permanent physical degradation, except where such harm is the unavoidable result of the least harmful means of stopping an imminent threat of death or serious bodily harm to others. No authority may intentionally inflict bodily injury or pain as punishment, retaliation, humiliation, economic extraction, status degradation, or a means of compelling compliance, or use involuntary medical procedures as punishment or coercion.

This rule grants no power to use force; it limits force that is otherwise authorized. Any use of force against a person — to stop a threat, to detain, or to carry out a lawful order — must be separately authorized as a power (3.A.1); must be the minimum necessary; must aim only at its purpose, never at injury or pain; must cease when its purpose is met or the threat ends; must be externally stoppable while it is used; and must be documented and independently reviewed. No claimed emergency enlarges these limits.

#### 2.D.2 Emergency Medical Care Without Consent
Medical treatment without a person's express consent is permitted only when the person lacks capacity to decide, delay would cause an imminent risk of serious harm, and the treatment is necessary, proportionate, and confined to the emergency. Incapacity must be determined by a clinician independent of any authority seeking the person's compliance. Reasonable efforts compatible with the urgency must be made to find and honor any valid refusal, advance directive, or authorized surrogate decision. A capable person's current, informed refusal must not be overridden under this rule. The reasons must be documented, consent for further care sought as soon as practicable, and the decision open to independent review. This rule grants no medical authority that does not otherwise exist.

#### 2.D.3 Limits on Confinement
No authority may confine a person except on one of the following grounds, and only within the limits this rule sets for that ground. Authority to confine on one ground may not be used to confine on another.

- **(a) Imminent threat.** To stop an imminent threat of bodily harm to identifiable people, for no longer than the threat lasts, including by a health hold under this rule. The threat must be shown by specific facts observed about the person at the time. A prediction, a risk score, or past conduct alone is not an imminent threat.
- **(b) Pending trial.** To bring a person promptly, and in any case within 48 hours, before an independent judicial officer on a specific charge of conduct that rules published in advance defined as an offense. Custody after that appearance is governed by *Custody pending trial*.
- **(c) After a finding of responsibility.** To prevent further harm by a person found, with due process (2.D.5), to have committed conduct that rules published in advance defined as an offense, where the conduct harmed, or created a direct risk of harm to: another person or that person's rights; the property or funds of another person or of an organization, including public funds; the course of justice in a specific proceeding; a condition a Floor protects; or an animal, through cruelty. An attempt or conspiracy qualifies only where the person took a substantial step toward such harm. A maximum term must be fixed when imposed and proportionate to the conduct; it is an outer limit, not a minimum period to be served. Confinement must be the least restrictive effective means of preventing further qualifying harm and may continue only while that need is shown on individualized evidence. An independent judicial officer reviews continued necessity at least every 30 days and promptly on material new evidence. Release or narrow the restraint as soon as the authority cannot show that confinement remains necessary; a completed offense alone is not proof of continued necessity. No extension on a prediction, risk score or relabeling of the same conduct is permitted. At the fixed maximum the confinement ends, even if further risk is asserted; neither renewal, re-entry, transfer, service shortage nor another label extends it. A separate confinement under (a) requires new specific facts observed at the time demonstrating an imminent bodily threat, independently reviewable under that ground, and ends when that threat ends. Serial holds or a manufactured new ground may not substitute for extending the expired term (2.D.5, 4.1–2). Individual animal welfare under 2.A.1 creates no additional ground for confinement for harm to an animal; the cruelty ground applies. Failure to pay any amount is not harm to the course of justice, however it is labeled. Conduct that harmed or risked only property, funds, or the course of justice is governed by *Property, funds, and proceedings*.
- **(d) Brief stop.** To stop a person briefly on individualized suspicion, as *Brief stops* provides.

**For clarity, none of the following qualifies under any ground:**

- speech, belief, association, or psychological or informational harm alone;
- a prediction of future conduct, including a risk score;
- a risk the person poses only to themself, except under *Danger to self*;
- failure or inability to pay a fine, fee, cost, or other amount, including where nonpayment is treated as contempt;
- failure to comply with a sanction imposed for conduct for which this rule does not permit confinement.

**Confinement is not punishment.** Confinement may not be imposed, threatened or continued as punishment, retribution or to induce surrender of a protected right. Confinement deprives a person of liberty and of nothing else. Its conditions must not add pain, humiliation, isolation, or loss of contact beyond what the confinement, or a health hold, requires. Confinement must not be used for economic extraction, coercive labor, humiliation, or permanent status degradation.

**Release and transition.** Before a confinement power operates, establish and test readiness for lawful release, including unplanned confinement (3.A.7, 3.A.9). Make an individualized plan before foreseeable confinement; when confinement is lawfully unplanned, make it as soon as practicable within the applicable ground’s limits, proportionate to the duration and needs of the person. Update while necessary and before planned release or the maximum. Consider independently lawful, less restrictive protection for identifiable people at risk, safe access to essentials, voluntary support and confidential assistance. Planning may never delay required release, an independent check or a stop, nor waive an authorization or readiness prerequisite. Offer affected people a safe, usable means to raise concerns, without compelling contact, reconciliation or disclosure of protected information. No person is required to accept services or waive rights to obtain release when confinement is no longer lawful; no lack of services, funding or safe placement delays release or creates an independent confinement ground. No duty to accept danger or provide care is transferred to a victim (3.A.9–12, 3.C.5, 3.E.6).

**Health holds (ground (a)).**

- *Infection.* A person may be isolated only on an individualized finding, confirmed by a clinician independent of the authority seeking the isolation, that the person is infectious with a serious transmissible disease and would otherwise expose others to it. Isolation is permitted only where no less restrictive measure would prevent transmission. It must take place in a setting suited to care and not in a place of punishment, and must not exceed the infectious period. It is subject to prompt independent review and to review at least every 30 days.
- *Danger to self.* A person at imminent risk of death or serious bodily harm to themself may be held once an independent clinician confirms the risk. Before a clinician can attend, a hold is permitted only where the risk is evident and immediate from observed facts and a clinician has been called at once, and it may not exceed a few hours fixed in advance by published rule. No person may be held again on the same facts without a clinician's confirmation. The hold must take place in a setting suited to care and not in a place of punishment, must last no longer than necessary, and is subject to prompt independent review.

**Custody pending trial (ground (b)).** Custody pending trial is permitted only on the officer's individualized finding, based on specific facts about the person, of a concrete risk of flight or of imminent bodily harm to identifiable people, and only where no less restrictive measure would address that risk. It may not exceed a maximum set in advance by law, and is subject to review at least every 30 days. A person charged only with an offense for which (c) does not permit confinement may be held only until brought before the officer, and may not be held in custody pending trial.

**Property, funds, and proceedings (ground (c)).** Where the conduct harmed or risked only property, funds, or the course of justice, the response consists of restitution, supervision, and removal of the access used to cause the harm. Confinement for such conduct is limited to home confinement with monitoring, unless an independent judicial officer finds, on specific facts about the person, that no lesser measure would stop the harm from continuing.

Restitution is directed to repair of evidenced harm, not punishment for inability to pay (2.B.2). No victim may be compelled to meet, reconcile with or forgive the person responsible, and no person may be confined for refusing to participate in a restorative process. Independent findings and the other limits of this rule still govern.

**Children.** Confinement of a child is permitted only on an applicable ground in this rule, as a last resort and for the shortest necessary time, with prompt independent review and review sooner than the maximum interval whenever the harm demands it. Preserve safe care, education, contact with safe caregivers and confidential access to independent assistance. Children must be separated from adults held in custody, except where independently established to be in the particular child's best interests and safe. Ordinary age-appropriate care and supervision are not in themselves confinement; actual detention or coercive isolation is not exempt because it is called care, discipline or supervision.

**Brief stops (ground (d)).** A brief stop requires an individualized, articulable suspicion, based on observed facts about the person and not on a risk score or profile, that the person is committing, has committed, or is about to commit an offense defined in advance. It must last no longer than necessary to confirm or dispel the suspicion, may not exceed a maximum set in advance by published rule, and ends when that period expires unless the person is arrested under (b). The reason must be recorded and given to the person. No person may be stopped again on the same suspicion without new facts.

#### 2.D.4 Agency and Cognitive Integrity
No authority may intentionally destroy or permanently impair a person's capacity for autonomous thought, communication, or meaningful decision-making. Psychological coercion, cognitive manipulation, or forced mental alteration beyond recoverable limits is prohibited.

#### 2.D.5 Due Process and Justification
No person may be deprived of liberty, property, or legal standing without transparent justification, procedural review, and the ability to challenge the action before an authority independent of the one taking it. Secret law and undisclosed enforcement criteria are prohibited. A person who faces loss of liberty has the right to a lawyer, provided without cost if they cannot afford one; may not be compelled to be a witness against themself, and their silence is not evidence against them; and is entitled to a public hearing without unreasonable delay. No person may be confined or penalized for conduct that was not an offense when it occurred, or by a penalty greater than the one in force at that time, and no person may be tried, confined, or penalized again for the same conduct after a final acquittal or conviction.

**Purpose of sanctions.** No authority may impose, threaten or prolong a sanction against a person for retribution, including where retribution is an additional purpose of a measure. A sanction may serve only a separately authorized and published purpose of repairing evidenced harm, removing unlawful gains, preventing specified harm, or securing compliance with a separately lawful obligation. The authority must independently demonstrate necessity, proportionality, the least burdensome effective means, a defined maximum, review and an attainable stopping or discharge condition. Identify the specific lawful obligation or harm and supply independently reproducible evidence connecting the actual measure, amount, duration and means to that purpose, including why a lesser burden would not work (5.2–4). Merely stating a lawful purpose, invoking obedience to law in general or imposing an obligation to submit to a sanction does not establish a compliance purpose. End a sanction when its legitimate purpose is fulfilled, can no longer justify the restriction, or its maximum is reached, whichever is earliest. Neither a new name, a separate grant, nor successive functionally equivalent sanctions may restart the maximum or evade the stopping condition for the same conduct or obligation (4.1–2); a genuinely distinct violation requires separate evidence and a separate lawful decision under an independently authorized power within the existing limits, including the prohibition on repeat punishment in this rule. General deterrence alone, moral desert, denunciation or revenue cannot justify a burden. Incidental deterrence and ordinary non-coercive condemnation are not prohibited. No sanction enlarges confinement, force, seizure, movement, or collection powers or overrides any Floor; no compulsory labor as sanction or restitution.

**Exercise of rights.** No authority may increase, threaten to increase, offer to reduce, or otherwise vary a charge, restriction, sanction or deprivation of liberty because a person exercises, refuses to waive, or relinquishes a protected procedural right, including silence, counsel, trial, challenge, appeal or independent review. An admission or agreement must be voluntary and informed, with access to counsel; neither a waiver nor refusal to waive is evidence of necessity, culpability or lack of remorse. A difference in outcome requires an independently reviewable justification based on relevant facts and the lawful purpose of the measure, within the same applicable limits. The authority bears the burden (5.2). Administrative cost, convenience, or the choice to require proof at a hearing does not justify the difference. No agreement permits a measure otherwise prohibited. Publish the basis of the decision without disclosing protected personal information.

**Children.** A child whose liberty, care, property or legal standing is at issue must be heard in a manner suited to their age and capacity, with independent representation where the child cannot otherwise use the protection or a caregiver has a conflict. A caregiver may not waive the child's Floor protections. Protect the child's identity, confidential communication and safety through the minimum necessary restrictions on public disclosure, without concealing the basis, independent review, or non-identifying reasons for a decision. No child is compelled to testify against themself.

#### 2.D.6 Freedom from Structural Entrapment
No person may be bound indefinitely to institutional obligations, surveillance regimes, or administrative classifications without periodic justification and a real ability to challenge or exit the condition.

#### 2.D.7 Protection of Future Generations
No authority may impose irreversible environmental, economic, or social burdens that permanently bind future generations without renewal opportunities. Long-horizon commitments must be divided into short, revisable segments. Irreversible ecological burdens are additionally governed by 2.A.1.

#### 2.D.8 Communicative Integrity
No authority may suppress, distort, or monopolize information people need to detect, report, or correct harm, whether through intimidation, censorship of lawful criticism, manipulation of records or metrics, or obstruction of oversight. Channels for reporting institutional harm must remain accessible and protected. Harm reports must not be routed through performance goals, leadership approval, or reputational review; suppressing a harm signal is itself harm.

No authority may shut down, slow, or block a means of communication for a population, an area, or a class of people in order to prevent expression, assembly, news gathering, or the reporting of harm. No authority may monitor, record, or identify people because of their lawful expression, association, or assembly, or keep lists of critics, journalists, or people who report harm. Such monitoring is itself a restriction under 2.D.9.

#### 2.D.9 Expression, Conscience, and Assembly
**What is protected.** No authority may punish, restrict, or condition benefits on a person's lawful expression, belief, conscience, association, or peaceful assembly, or on criticism of authority. This includes gathering and publishing news, and petitioning any authority to correct a wrong; no authority may require approval before publication. Power does not manage dissent.

No authority may require a person to profess, renounce or adopt a religious, nonreligious, political or other belief, or condition care, education, standing or benefits on doing so. This includes a child. Ordinary noncoercive teaching, discussion and guidance compatible with a child's developing capacity are not prohibited. This protection does not grant an authority power to police belief or ordinary family life.

**Assembly.** Any limit on the time, place, or manner of assembly must be narrow, neutral as to content, and must not defeat the assembly's purpose.

**Rules for a particular space or service.** Narrow, published rules tied to the purpose of a particular space or service that the authority itself provides — a library, a forum on a stated topic, a workplace — are permitted if they:

- are applied without regard to viewpoint;
- leave the person free to say the same thing elsewhere; and
- can be challenged before a body independent of the authority.

Such rules never apply to a person's home, to public space, or to public transit, where only the time, place, and manner rule above applies.

**Principal means of reaching the public.** Where a space or service is, at the scale at which it operates, a principal means by which people reach the public (Authority, limb (b)), its rules must also be neutral as to content, except for expression that is not lawful.

**Voluntary communities.** A voluntary community — one that people join and leave by their own choice, that holds no power over non-members, and whose membership is not a condition of housing, employment (other than a role whose function is to teach or lead the community's belief), livelihood, an essential service, or a principal means of reaching the public — may set its own membership by shared belief or purpose, because its members' freedom of association is protected too. It may impose no penalty for leaving or for being removed, and no consequence reaching beyond its own spaces and membership. 2.D.10 does not bar such a community from limiting membership to those who share its belief.

**Lawful expression.** For this rule, expression is lawful unless a rule that itself meets these requirements forbids it. Such a rule must be published before the expression, must be narrow, and may forbid only:

- expression intended and likely to cause imminent bodily harm to identifiable people;
- a true threat;
- fraud; or
- a disclosure that a Floor itself forbids.

Criticism of any authority, and true reporting of its conduct, are never unlawful for this purpose.

**False statements.** A knowingly false statement of fact that harms an identifiable person is addressed only through ordinary civil law, never by confinement (2.D.3) and never by a requirement of approval before publication.

**When a space or service qualifies.** A space or service is a principal means by which people reach the public when removal from it would leave a person without a practical alternative of comparable reach for the audience they address. When it is unclear whether a space or service qualifies, it is treated as qualifying.

**Acting through others.** An authority that requests, pressures, or rewards another party to remove, restrict, demote, or penalize expression is restricting that expression itself, and this rule applies to it. Every such request is recorded on a public record (7.4).

#### 2.D.10 Equal Treatment
No authority may impose a burden or restriction on a person, or deny a person a benefit, because of race, ethnicity, color, national or social origin, sex, sexual orientation, gender identity, religion or belief, disability, or language, or because of any proxy for them (4.7). Measures that accommodate a disability, provide services in a person's language, give support directed to a person's documented disadvantage, or separate people for privacy or safety without placing a greater burden on any group are not barred. A material disparity in how a power's burdens fall across these groups requires independent review, completed within 90 days. A disparity the review does not find explained by factors independent of these characteristics must be corrected within a defined window; if it is not, the affected operation pauses until it is.

#### 2.D.11 No Compelled Identification Without Cause
No person may be compelled to identify themselves, or be identified by surveillance, biometric matching, or tracking, without individualized cause defined in advance. The only other permitted cases are:

- **a licensed activity:** a published identification condition of a specific licensed or regulated activity the person chooses to undertake, such as driving a vehicle or crossing a border.

  Identification is permitted only at the point of the activity and for its regulatory purpose; it is limited to checking, while the person is engaged in the activity, the activity's own license or registration status; an automated check keeps nothing about anyone who passes it; and it never permits live tracking of a person's movements, or checking a person against any other list, without individualized cause.

  Keeping, combining, or searching people's location or movement history requires individualized cause.

  Presence in public space, use of public transit, assembly, expression, access to essential services, leaving a territory, and returning to one's own country are never licensed activities.

- **a claimed entitlement:** verifying the identity of a person who claims an individual entitlement — a benefit, money held for the person, a payment owed to the person — where giving it to the wrong person would harm the person entitled or others, using the least intrusive means that works.

  A non-biometric way must always be offered. After verification, only the fact and date of verification may be kept, and the information may not be used for any other purpose.

  An account that a person must hold to be present in public space, use public transit, assemble, or express themselves is never an entitlement for this purpose. Receiving an essential service is never an entitlement for this purpose, except the release of money held for the person or a payment toward that service owed to the person.

Suspicionless mass identification is prohibited.

#### Informational sovereignty

*Human Understanding: Records can become a cage. A system that never forgets can keep a person from ever moving past an encounter with authority. Authorities cannot preserve biometric identifiers indefinitely on the possibility that they might help investigate a serious crime someday. The prospect of future usefulness does not give an institution permanent custody of a person's identity. But the records of what authority itself did are different: they belong to accountability, and the authority may not erase them to protect itself.*

#### 2.D.12 Informational Sovereignty
**Purpose and protection.** Personal information must not be collected except for defined purposes, must be deleted when the purpose of its collection is fulfilled or ends, and must be protected from unauthorized exposure.

**No permanent profiles.** No system may construct permanent informational profiles that eliminate a person's practical ability to move beyond past actions. Personal data systems may not create permanent, indefinite informational indexing of individuals.

**How long information may be kept.** The retention period must be stated and justified at the time of collection, is independently reviewable, and may not exceed the term of the power under which the information was collected unless re-justified at renewal. A claim that information might be useful someday does not justify retention. No personal information may be retained more than 20 years from its first collection, whatever renewals occur. Retention clocks do not reset with later interaction, renewal, or re-collection of the same information, and consent cannot extend retention beyond its purpose or this ceiling.

**Status registers.** A record whose sole purpose is to establish a legal status, title, or entitlement that a person holds for their own benefit — such as a birth, citizenship, marriage, or school-enrollment record, a land title, or a court judgment establishing such a status (an adoption, a divorce, a change of name) — may be kept while that status lasts.

**Adverse findings.** A record of an offense, conviction, sanction, listing, or other adverse finding against a person is never a status register; it follows the rest of this rule, 2.D.6, and 2.D.14.

**Use of a status register.** A status register may be consulted only to confirm a status presented by the person, by someone acting with the person's authorization, or by a body deciding an entitlement the person claims. It may not be searched to list, locate, profile, or identify people, and only while it is so limited is it outside the indexing ban of this rule. It holds no biometric or genetic data beyond the limit of 2.D.13, and it may never be used for any other purpose.

**Other exceptions.** The only other exceptions to deletion are those in 2.D.14, which never permit use of the information for any other purpose.

#### 2.D.13 Biometric and Genetic Data
Biometric and genetic data must not be collected except for a specific, bounded, documented purpose that cannot be met without it, and must be destroyed once that purpose is fulfilled or expires, and in no case later than 10 years after collection, except for a specific sample held while a court proceeding is pending (2.D.14). The prospect of a future investigation, including an investigation of a severe harm, does not authorize extended retention, secondary use, automatic renewal, or permanent identification archives. A new investigation may seek new, separately lawful, specifically bounded collection under this rule; it may not preserve or reuse information whose original purpose has ended. Every copy, backup, and contractor-held record is covered.

#### 2.D.14 Accountability Records and Evidence Holds
Deletion duties never permit an authority to destroy accountability records or records under a hold.

- **Accountability records** record what the authority did. They are not deleted as personal data of the authority's agents. They are kept for 10 years in custody chosen by a body independent of the authority and are available to the person concerned, to oversight bodies, and to courts. After 10 years, personal information of anyone other than the authority's agents is removed unless a hold applies. The authority's record that it imposed a sanction or listing — who decided it, when, on what basis, and with what review — is an accountability record. The entry that keeps a sanction or listing operative against a member of the public — a discipline entry, a registry listing, a blocklist entry — is not: it follows 2.D.12 and 2.D.6, and the person may ask for its earlier deletion unless a hold applies. Deleting the entry never deletes the accountability record, which then holds no more personal information of the person than that record needs. An accountability record of a sanction or listing is used only to hold the authority to account, and never to the detriment of the person it concerns.
- **Holds.** A record relevant to a filed complaint, stop signal, review, or proceeding is kept until that matter concludes. A hold for a proceeding that is expected but not yet filed lasts no more than 2 years. Holds are placed and logged by the independent custodian, not by the authority. A hold may extend biometric or genetic data beyond the limit of 2.D.13 only for a specific sample, and only while a proceeding it bears on is pending before a court.
- **The person's own records.** Before destroying a record that could exonerate a person, or that the person relies on — such as proof of an acquittal, a title, a benefit, or a completed obligation — the authority must give the person a copy, or transfer it to custody the person chooses; if the person cannot be reached after reasonable effort, the record passes to independent custody for the remainder of its retention period.

Records kept under this rule are used only for these purposes and confer no authority.

#### Searches, seizures, and movement

#### 2.D.15 Searches and Seizures
**Cause and approval.** No authority may search a person, their home, papers, communications, devices, or belongings, or seize their property, without individualized cause defined in advance. A search or seizure also requires prior approval by an independent judicial officer, stating exactly what may be searched or seized, unless waiting would allow imminent bodily harm or the destruction of specific evidence; where only the destruction of evidence is feared, the authority may secure the thing unopened but may search it only with approval. Any search or seizure without approval is reviewed by such an officer promptly afterwards.

**Consent.** Consent to a search must be freely given, and refusing consent is never cause; consent never permits a search that 2.D.11, 2.D.12, or 2.D.13 bars.

**Licensed activities.** A licensed activity may carry a published inspection condition limited to its regulatory purpose (2.D.11); it never covers a person's communications, papers, or devices, or any activity that 2.D.11 says is never a licensed activity. Anything else still requires individualized cause.

**Seized property.** Seized property is returned when its purpose ends, and in any case within a period set in advance by law unless an independent judicial officer extends it on specific findings; the owner may challenge continued holding at any time (2.D.5). No property may be permanently taken because of an offense unless its owner has been found responsible with due process (2.D.5). A finding of responsibility is not itself sufficient: any taking as a sanction or restitution remains subject to 2.B.1–4, 2.D.5 and 3.D.2.

#### 2.D.16 Freedom of Movement
**The right to move.** Every person may move freely, choose where to live, and leave any territory, including their own country, and no one may be barred from returning to their own country.

**Permitted restrictions.** A restriction is permitted only:

- under 2.D.3;
- as a published condition of a licensed activity (2.D.11);
- as a narrow, published rule closing a specific, bounded place to entry, for no longer than an imminent danger of bodily harm or physical destruction from a hazard there lasts — a peaceful assembly, or the expected reaction to one, is never such a danger, and no closure may bar a person from returning to their own home unless the danger is at that home; a restriction that keeps people within an area is confinement and is permitted only under 2.D.3; or
- as a proportionate non-retributive sanction for an offense defined in advance, imposed with due process and meeting the purpose and limits in 2.D.5; if its practical effect is confinement, only 2.D.3 permits it.

**Limits on every restriction.** No activity that 2.D.11 says is never a licensed activity is a licensed activity for this purpose, and no restriction under this rule may bar a person from returning to their own country. No restriction may be used to prevent or punish expression, association, or exit (2.C.3).

**A person's own country.** A person's own country includes every country of which they are or have been a national, and any country where they have their established home; withdrawal of nationality or residence never removes this protection.

---

## PART III — CORE CONSTRAINTS ON AUTHORITY

*Human Understanding: These rules follow a power through its life — before it begins, while it operates, when something goes wrong, and when it ends. Each stage has its own way of letting power grow. The rules close those ways in order.*

### A. Before It Begins

*Human Understanding: Most institutions define their limits only after harm occurs. These rules require the limits, the off-switch, the ending, and the plan for repairing mistakes to exist before a power acts. Power must know how it ends before it begins. The weight of the process matches the harm a power could do: a room-booking system is not a police force.*

*Many decisions affect people who never agreed to the system making them. Those people require stricter protection (3.A.11). Oversight can also be captured by the institutions it supervises, so authorization, checking, and auditing must remain structurally independent (3.A.3).*

#### 3.A.1 One Power, Narrowly Granted
Each power must be authorized separately and narrowly, for one specific function, with no discretion to widen it. Where discretion exists, it must be bounded by explicit prohibitions rather than open permissions. Authorization of an institution, office, program, or system does not authorize any power it has not been separately granted. Each power carries its own scope, thresholds, stop conditions, maximum term, and ending plan, and can be paused, stopped, narrowed, or ended without ending the institution's other powers. Powers that combine are additionally governed by 3.B.3.

Before granting a power, the authorizing body must make findings on the smallest capable unit, independent redundancy, coordination, the limits on structures and interfaces, and resource caps under 3.B.1–3.B.5. The authority must show, on independently verifiable evidence comparing feasible smaller structures, that the proposed unit is the smallest demonstrated capable of performing the function within these requirements. A preference for the existing structure, its convenience, or a lack of evidence about smaller alternatives is not that showing. The relief in 3.A.4 applies only as stated there.

#### 3.A.2 Authorizing Bodies
An authorization or renewal is valid only if the authorizing body:

- is independent of the power it is deciding on;
- has real authority to refuse, narrow, or shorten, not merely to recommend;
- gives the people affected a practical opportunity to be heard before deciding;
- decides on a public record that states the evidence relied on and its findings on each applicable requirement; and
- is itself subject to stop, challenge, and review.

**Who may be heard.** Every person affected by a power may be heard on its authorization, its harm assessment and thresholds (3.A.5), and its review (3.E.5). A person may be refused a hearing only on the ground that they are not affected; whoever refuses must show that ground, on the record, before an independent body other than the one refusing, and the person may appeal. Equal, content-neutral limits on the time and form of submissions are not refusals. A dispute over who may be heard extends no time limit and delays no decision; a person wrongly refused may challenge the decision before a body other than the one that made it. This does not change who may sit on a lot panel under this rule.

**No self-authorization.** No authority may authorize or renew its own powers, or hold structural control over the process by which its own renewal is decided.

**Panels chosen by lot.** A member-governed or self-governing body — one whose members are the people subject to its powers and who govern it on equal terms, such as a city answering to its residents, an owners' association, a cooperative, a congregation, or a tribal nation — may have its powers authorized by a panel chosen by lot from all the people subject to the power.

**Who may serve on a panel.** The panel excludes anyone who operates the power, or who holds office in, is employed by, or contracts with the institution; receiving a benefit or service from the institution on the same terms as everyone else entitled to it does not exclude a person, but anyone who receives any other payment or advantage from the institution while serving, or in the year before the draw, is excluded; compensation or redress the institution owes a person for a wrong never excludes them.

**How a panel is run.** The lottery, the panel's size, funding, and staff, and its access to evidence are provided by a process the institution does not control (3.A.3), and the panel may obtain evidence independently of the institution (5.1). Such a panel meets the independence condition of this rule; every other condition of this rule and of 3.A.3 applies. Panels drawn by the same process are one body for the two-renewal limit.

**Appeal and confirmation.** Any person affected may appeal the panel's decision to an independent body; for a power that uses force or confinement, the authorization takes effect only once an independent body, designated in advance by the process that establishes authorizing bodies (3.A.3), has confirmed it on the record, whether or not anyone appeals.

**Renewal decisions.** Renewal and contraction processes remain independently stoppable. A renewal without recorded findings on each requirement of 3.E.2 and 3.E.3 is void, and any affected person may challenge it before a body other than the one that decided it; a power whose renewal is void is treated as expired (3.E.1).

**No choice of body.** An authority may not choose or change its authorizing body to obtain a more favorable decision, and a power refused by one body may come before another only through re-entry.

**Two-renewal limit.** No body may decide more than two consecutive renewals of the same power; the next renewal is decided by a different independent body, designated in advance by the process that establishes authorizing bodies (3.A.3), and the same two-renewal limit then applies to that body. Rotation required by this rule is not a change of body to obtain a more favorable decision.

#### 3.A.3 Oversight Functions
**Narrow function.** Bodies that authorize powers, check stop signals, audit, or hold stop paths exercise authority only for that narrow function. They are established by a process that the authority they oversee does not control — whether provided by governing law or, for an adopting authority, by its founding rules; these requirements set only their conditions.

**Formation.** The process that establishes an oversight function must identify the people materially affected by the powers to be overseen, including those without organized representation, and give them a meaningful opportunity to participate. The rules for representation, selection, disclosure and independent evaluation of material conflicts, replacement, and challenge must be published before selection. No authority subject to the oversight may control participation, selection, exclusion, or replacement. Objections about formation must have an independently accessible resolution procedure that the supervised authority does not control. The process and its outcome must be recorded publicly, with privacy protected.

Where these conditions cannot be demonstrated, the oversight function is not established for purposes of these requirements. This provision creates no further chain of authorization. Neither a temporary appointment nor a failure of formation permits operation of a power that requires independent oversight. Where stopping would itself cross a Floor, 3.C.5 governs.

**Conditions for the function.** For their function they:

- are bound by these requirements;
- must be independent of the powers and institutions they oversee and of one another's control;
- serve fixed terms;
- are subject to stop signals and to the people's path (3.E.5), whose review goes to a body independent of them;
- may not authorize themselves; and
- if stopped, return only through re-entry before a body independent of the authority they oversee.

No further chain of authorization above them is required.

**Protected resources.** Their resources may not be reduced by the powers they oversee or by those who benefit from those powers; such a reduction is retaliation under 3.C.6.

**Public funding.** An oversight body may be publicly funded. Public funding is not funding by the authority concerned if, and only if, it is set in advance for the body's whole term, cannot be reduced, withheld, or made conditional during that term, is not paid through or approved by any authority or official subject to its oversight or any person who benefits from the continuation of a power it oversees, and none of them controls its funding, appointments, removal, staff, investigations, findings, or decisions. A reduction of funding for a later term because of the body's findings is retaliation under 3.C.6. Every other condition of independence applies, and nothing in this rule on public funding changes 3.A.7.

**Substitutes and time limits.** Each oversight function must have an independent substitute, designated in advance by the body that established the function, which acts immediately when the function is paused or fails to act within its time limits. An oversight function that fails to act within its time limits is replaced by its substitute and reviewed under this rule. Each authorizing body must ensure that the checking bodies it relies on can meet their time limits.

**Loss of independence.** Before authorization, identify the independent means of checking a material loss of an oversight function's independence, the body that can decide it, and the harm-based time limit for that decision, under Interpretation. Credible evidence of a material loss during a term requires immediate referral to that body. A bare objection is not a finding of capture. Where required independence can no longer be demonstrated, the predesignated independent substitute acts immediately. An independently established loss of independence requires replacement of the function; review cannot restore a stopped power.

Where neither the primary function nor its substitute can meet the requirements, the operation that depends on it pauses under 5.2, or stops where 3.A.7, 3.C.3 or another rule requires a stop. The supervised authority may not appoint its own substitute, decide its own challenge or continue on the strength of a disputed appointment. Record and address the failure under 3.C.8; no limit on review, stopping, correction or ending is extended.

#### 3.A.4 Minor Powers
A power is minor only if all of the following are true:

- it uses no force or confinement against any person;
- none of its effects lasts beyond 30 days or resists ordinary reversal;
- the people it affects can obtain a substitute at low cost, or it only allocates a benefit the institution provides voluntarily;
- its annual spending is below a limit set, the same for all institutions alike, by the process that establishes authorizing bodies (3.A.3); powers that together serve one function are counted together (4.2);
- it has had no confirmed stop, Floor finding, successful review petition, or pattern review decided against it (3.E.5); and
- its authorizing body has independently found on the public record that every reasonably foreseeable harm is low harm, including combined and downstream harm and failure to protect (Definitions, 3.A.5). The authority bears the burden of demonstrating this. A missing, disputed or insufficiently evidenced finding does not qualify for relief.

A minor power, like every other power, must be reassessed when material change or new evidence affects its harm assessment. If any eligibility condition can no longer be demonstrated, minor status is lost; it may not continue under the relief until independently authorized on the applicable ordinary terms. No change in status delays a required pause or stop.

For minor powers, and only for them:

- one authorization may cover all of an institution's minor powers;
- the authorizing body may be a body chosen by lot or by election from the people affected, excluding operators and anyone paid by the institution, with appeal to an independent body; such a body meets the independence condition of 3.A.2 for minor powers, and every other condition of 3.A.2 applies;
- the harm assessment of 3.A.5 may use a standard short form;
- the resource caps of 3.B.5 and the rehearsal duty in 3.A.7 do not apply;
- terms may run up to 5 years, including the first (7.2); and
- deletion may be recorded by schedule (7.6).

The Floors, stop paths, and every rule of Parts III-C, IV, and V apply in full. Remedy readiness and financial assurance are governed by 3.A.10 according to the harm the power can cause; minor status alone does not reduce them. A power loses minor status automatically when any condition fails. The institution bears the burden of showing that a power is minor, and minor status is itself open to challenge.

#### 3.A.5 Harm Assessment and Thresholds
**What must be assessed.** Before a power becomes operational, the authority must identify and document the reasonably foreseeable harms arising from the exercise, error, misuse, failure, and downstream spread of the power, across every harm category — bodily, psychological, economic, ecological, informational, communicative, agency, generational, and harm to non-participants — explaining any category it judges inapplicable. It must document who may be affected; the plausible severity, scale, duration, reversibility, and uncertainty of each harm; and the evidence for its assessment.

**Failure to protect.** For a power whose function includes protecting people, living systems, or a Floor condition from harm, whether or not its authorization or the authority so describes it, the harm assessment must identify foreseeable harms from material failure to perform that function, including delayed, withheld, or selective performance. It must define observable indicators of such failure and an independent means of verifying them. A failure to achieve a protective outcome does not, by itself, establish a failure to perform the function.

**Disputed evidence.** Where evidence concerning foreseeable harm is disputed, the authorizing body must give priority to independently obtained or verified evidence. Any decision to discount material independent evidence must state its reasons on the public record. This does not make valid any evidence that 5.2 makes invalid.

**Defining thresholds.** Measurable harm thresholds must be defined. Where a harm cannot be measured directly, the threshold must be an observable condition. The thresholds must include the size of an unauthorized exposure of personal information that is a stop condition (3.C.2). Each threshold must state:

- its observable condition;
- its data source;
- its detection method;
- an independent verification path; and
- a time window over which harm is added up.

Harm may not be divided into pieces that each fall below a threshold.

**No control by the authority.** No threshold or stop condition may depend on any finding, classification, count, or process that the authority itself controls, produces, or can delay.

**Combined harms.** The assessment must include harms that compound each other, within or across categories, and harms arising from other powers whose effects combine with those of the power assessed, whether held by the same authority, different authorities, or across jurisdictions. For each related pathway, identify the people or living system affected, the powers, and their evidenced or reasonably foreseeable contributions and interactions. Record the common units or justified method for assessing the combined effects, the time windows, independent sources, uncertainties and the operational limits or stop conditions that account for the combination. Do not add unlike measures or treat correlation as attribution. No harm may be treated as absent because its components fall below separate thresholds or others contribute more. Missing information about others is not evidence of safety. Each authority remains responsible for its own contribution. This rule grants no power over other authorities or jurisdictions. Protect identities while enabling independent assessment (5.1, 7.5). The combined assessment does not permit one harm to offset another (3.A.12).

**Severity and classification.** For each reasonably foreseeable harm, the authorizing body records its evidence-based classification as low, serious, other assessed harm, or unresolved, including combined harms, reasons and review conditions (Definitions; 3.A.4, 3.A.10). It revises the assessment when material new evidence appears. Unresolved capability of serious harm is treated as serious for remedy readiness (3.A.10). The classification does not determine whether a reported trigger fact occurred (3.C.3), excuse a Floor breach, or replace the independently set observable limits.

**Who sets thresholds.** The authority proposes thresholds and stop conditions; the authorizing body sets them after hearing the people affected. All thresholds are publicly documented (7.4).

**Changing a threshold.** Any change to a threshold requires a recorded justification and impact analysis. A threshold may be tightened at any time, by the authorizing body or the authority; it may be loosened only through re-entry, and it does not adjust to performance or perceived need.

**Limits on thresholds.** A threshold must not authorize what a Floor or other rule prohibits. Undefined or unjustified thresholds, or a materially incomplete assessment, invalidate authorization. Listed categories are not exhaustive; the absence of a named category does not permit a harm.

#### 3.A.6 Cumulative Harm and Structural Advantage
At authorization, the authority must define indicators of accumulating harm and of structural advantage over those who would stop, challenge, renew, replace, or exit the power. Persistent growth in these indicators is a harm even where no single action crosses a threshold. Each renewal compares the indicators with their authorized baseline; persistent growth without correction bars renewal. The authorizing body must set and publish observable warning conditions and corrective actions for these indicators, early enough for correction to prevent the harm or loss of stoppability. At each warning condition, the authority must begin the defined corrective action and show by independent evidence within the correction window that the cause has been removed or the indicator brought within its authorized limits (5.6). Where correction cannot prevent the harm or loss of stoppability, the operation concerned pauses before that point. A warning condition does not replace or delay any required pause or stop.

#### 3.A.7 Stop Conditions and Stop Paths, Tested
**Defined and tested.** Before a power becomes operational, its stop conditions and stop paths must be defined as factual triggers, and each stop path must be shown by test to work. At least one stop path must be held by a body that the authority neither funds, appoints, nor can remove.

**Safe exit.** Through tested and rehearsed procedures simple enough for ordinary operators, the authority must show that the power can be halted, replaced, or dismantled safely. The exit rehearsal is repeated at least once each term, at the periodic interval required by Interpretation, and when a material change affects the way the power ends; the minor-power exception in 3.A.4 applies to the rehearsal alone.

**Time to stop.** The authorizing body must set and publish, before operation, the maximum time from each stop condition to verified cessation of the operation and continuing effects the stop governs, including detection, transmission, action and effects in dependent systems. It must be short enough to prevent foreseeable irreversible harm and crossing a prohibited threshold; where stopping cannot do so, prevention before operation is required (3.D.2). A maximum is not permission to delay the initiation of a pause or stop under 3.C.2 or 3.C.3, and 3.C.5 governs the functions named there.

**What tests must show.** Tests must show that the actual paths meet these limits, including when the authority refuses to cooperate and under foreseeable failure of shared dependencies (3.C.1). Before authorization, the authorizing body must identify and demonstrate the existing lawful independent means to activate and carry out the stop, with access, resources, protected evidence and a means of verifying its effects. It must identify the independent substitute and lawful routes available if either control or verification fails (3.A.3, 3.C.8). A promise to establish those means later is not evidence that the paths work. No test grants a power to enforce a stop. Where a live fault test would itself cause harm, a representative test and independent supporting evidence must show the required protection without causing that harm; an untested assertion is not evidence. The results are recorded and published, subject to 3.B.9 and 5.1.

**After a change.** Stop paths affected by a material change must be shown to work before the changed operation continues.

**Before a power begins.** Every required stop path must be clear, tested, and working, and at least one must be external. Until then, the power may not be authorized.

**While a power operates.** Every required stop path must stay clear, tested, and working. If no external stop meets this standard, the whole power loses its authorization and stops. It may resume only through re-entry (5.5). If an external stop meets it but another required stop path does not, only the operation that depends on that path loses its authorization and stops. It may resume only through re-entry, after the path meets the standard again (5.5).

*The testing duties in this rule carry the normative force of Part III-C.*

#### 3.A.8 Obligations That Outlast the Term
Every debt, contract, easement, exclusivity, data arrangement, or other dependency that would outlast a power's current term must be listed in its authorization and approved individually. Each must pass to any successor with the function it serves, and must contain no term that restricts pausing, stopping, narrowing, or ending any power, or that compels its renewal. Each non-financial arrangement must also be terminable without penalty at the end of each term. A financial obligation for durable infrastructure, or a pension owed to workers, may run longer if it meets the conditions above and is divided into revisable segments as 2.D.7 requires — for example, by periodic review points at which its terms can be revised. An obligation that does not meet this rule is an irreversible effect under 3.D.2. No arrangement may renew itself automatically, impose an exit penalty, or bind data in a format that prevents its transfer. Replacement of the power must remain feasible within one term.

#### 3.A.9 Ending Planned in Advance
Before a power becomes operational, the authority must document how it will end safely: how dependencies are unwound, how records and functions are transferred or retired, what happens to delegated authority and derived outputs, and when wind-down preparation begins. The plan states a maximum time to complete ending and, where a successor is needed to protect a Floor, to complete transfer to an independently authorized successor. It identifies the resources, records, data transfers, and dependencies needed and shows that the plan can be completed within those times. The authorizing body sets the limits on that evidence before authorization. No power may be authorized without this showing.

**Essential-function readiness.** Where pausing, stopping, expiration or ending could itself cause a Floor violation for a person or living system, before authorization the authorizing body must establish and publish evidence of a competent, independent alternate controller or successor arrangement able to maintain only the necessary minimum function under 3.C.5. The arrangement must have identified lawful authority, access, personnel, resources, records and workable dependencies. It must be able to take control within the harm-based limit without cooperation from the authority whose power is interrupted. An independently designated substitute must be able to act if the primary controller fails. Test the arrangement in advance and after material change, including representative simultaneous failure of the operator, the primary oversight function, and foreseeable shared dependencies. Where a live test would cause harm, use representative tests and independent supporting evidence (3.A.7).

The arrangement must meet 3.B.2–3.B.5. Existing independent capacity may serve it. The arrangement must preserve independent control and independent stops. Readiness grants no entitlement to continue the old power or to direct other authorities. Each power used by the arrangement must have its own lawful basis, authorization, limits and term. No coordination may make a local stop harder.

No power may be authorized on a promise to arrange continuity after a stop. Failure of readiness during operation is non-compliance. Preserve the Floor through 3.C.5 and apply the relevant stop and correction rules. If both the alternate and substitute fail, apply 3.C.8. The failure grants neither the interrupted authority nor another body control. The readiness condition grants no power to admit people into confinement, override lawful decisions, or continue the harmful operation.

The plan does not extend a term or delay any required pause, stop, correction, or ending. Only the minimum essential function under 3.C.5 may continue after a power ends where the Floors require it.

#### 3.A.10 Remedy Readiness and Financial Assurance
Before exercising a power, the authority must have a funded, workable, independently accessible process for identifying, investigating, correcting, and remedying harm caused by erroneous, unlawful, or abusive exercise of the power. The process must reach foreseeable downstream consequences, must not require affected people to obtain the authority's permission to seek independent review, and must remain available after the power is paused, stopped, expires, or ends.

The remedy process and financial assurance must be proportionate to the reasonably foreseeable harms assessed under 3.A.5; minor status alone does not reduce them. Every power must have at least one independent remedy route; a power capable of causing serious harm must have more than one. No remedy route may be controlled by the authority.

The authority must hold independently verified financial assurance sufficient for these duties. Insurance may satisfy this requirement if it meets these conditions. The assurance must remain accessible despite the power's pause, stop, expiration, or ending, or the authority's insolvency or restructuring, and must be reassessed periodically and when the risk or assurance materially changes.

Whether a power is capable of causing serious harm, and what arrangements and assurance its harms require, is decided by its authorizing body on the public record, on the basis of the harm assessment (3.A.5), never by the authority concerned. Where it is unclear whether a power is capable of causing serious harm, the power is treated as capable of it.

**Minor powers without serious harm.** A minor power (3.A.4) that its authorizing body has found not capable of causing serious harm meets the duties of this rule with a named complaint route outside the authority's control, able to require correction and compensation, and ordinary liability insurance that covers the harms identified in its assessment. Both must remain available for harm the power caused after it ends. Where that finding is missing or unclear, or the power loses minor status, the full duties apply.

Financial assurance never licenses harm: the ability to compensate does not permit causing what could be prevented.

#### 3.A.11 Non-Participants
Authorities must identify individuals affected without participation or consent. Operations affecting non-participants must meet stricter harm tolerances. Consent by some does not authorize harm to others. Non-participant harm beyond its tolerance is a stop condition and is weighed against renewal.

#### 3.A.12 No Trading of Harms
No authority may choose one person or group to absorb harm for another's benefit. Such a trade is treated as expansion and requires narrowing of the power concerned. Compensation does not substitute for stopping a harm; paying for damage while allowing it to continue is escalation. Allocating physically scarce essentials during an emergency, by criteria authorized and published in advance, applied without regard to the characteristics in 2.D.10 by those providing care, and independently reviewed afterward, is not a trade of harms.

---

### B. While It Operates

*Human Understanding: Power grows in six directions — scope, duration, reach, speed, intensity, and opacity. Growth in any one of them is growth, even if the formal grant never changes. These rules keep each direction bounded and keep powers from combining into something larger than any of them.*

*Power can expand without anyone deciding to expand it. A narrow mandate becomes a broad one through small adjustments, reinterpretation, administrative convenience, interconnection, and complexity. Drift must be detected and corrected.*

#### 3.B.1 Six Dimensions of Growth
A power's scope, duration, reach, speed, intensity (including force, enforcement, and resources), and opacity are each bounded by its authorization, and it must remain within its defined domain; authority legitimately held in one domain carries no implied authority in another. An increase in any dimension is growth, including growth through incremental aggregation of small changes, and growth without new authorization is stopped. A new function, a new population, a new territory, or a new system is a new power that requires its own authorization; it is not an extension of the old one. Any change to the criteria a power uses to restrict or remove access is a change of scope. Convenience, efficiency, and adjacent problems do not expand scope.

#### 3.B.2 Smallest Capable Unit and Redundancy
Where a function can be performed by a smaller structure, it must not be assigned to a larger one. Each authority must keep the practical ability for its powers to be replaced or dissolved. A necessary function must not depend on a single power-bearing structure: it must be performed by, or remain transferable to, independent capacity without shared control. Where a single provider is unavoidable, this rule is met by a tested plan to transfer the function to public or community control, or by mutual-aid arrangements that each party may leave at will.

#### 3.B.3 Coordination and Aggregation
Coordination, synchronization, interdependence, or alignment — formal or informal, cultural, technical, or procedural — that reduces independent stoppability is an increase in power and subject to all expansion limits. Any mechanism that aligns or prioritizes the actions of several authorities is evaluated as a separate source of power. Combining authority, data, or jurisdiction across domains creates a new structure that must be independently reviewed and separately authorized, and aggregation that reduces stoppability must be rejected regardless of efficiency gains. Authorization or renewal of the combined structure does not authorize or renew any constituent power. Each requires its own current authorization; the combined structure may not continue an operation that a constituent power is required to stop or end, subject only to 3.C.5. Coordination that each party may leave at will and that leaves every party independently stoppable, such as mutual aid, is permitted.

#### 3.B.4 Interfaces, Scarcity, and Local Stops
Interfaces between authorities must be narrow and explicit, and no authority is obliged to cooperate beyond what its own authorization requires. Authorizing processes must set and publish conservative limits on the number of power-bearing structures permitted within a domain and on direct interfaces among them. Each limit must be independently justified as no higher than the authorized functions need while preserving the smallest capable units, independent redundancy, stoppability, and replaceability (3.B.2, 3.B.3). No limit may entrench an existing authority or prevent its replacement. Raising either limit is a loosening and requires re-entry of the power that sets the limit and of each power whose authorization is loosened. Review must address the combined effects (3.B.3). An authorization or renewal of a limit on structures or interfaces does not authorize or renew any power operating within it (3.B.3). No central, coordinating, or higher body may override, delay, or condition a stop activated at a local or lower level. Every party to a multi-party arrangement must be able to leave it.

#### 3.B.5 Resource Caps
Every authorization must set numeric limits on the resources a power may control. Accumulation beyond those limits requires automatic narrowing of the resources held to within the limit, or ending of the power concerned.

#### 3.B.6 Capture and Dependency
Institutions exercising authority may not become structurally dependent upon concentrated private interests or technological infrastructures that undermine their independence. Authorities must disclose structural dependencies that could undermine their independence, interruptibility, or reversibility. **Personal interests.** No person who exercises a power, or who decides on its authorization, renewal, or review, may hold a personal financial interest that its decisions can materially affect. The interest must be disclosed on the public record, and the person must divest it or step aside from every decision it could affect. **Penalty proceeds.** Neither an authority nor any body that controls it may receive or keep the proceeds of fines, fees, forfeitures, or other penalties that its own powers impose. Those proceeds go to a body with no control over the power. Restitution owed to a harmed person is not a penalty for this purpose. This exception does not authorize a sanction or permit an authority to retain disguised penalty proceeds; 2.B.2 and 2.D.5 govern.

#### 3.B.7 Anti-Entrenchment
No power may become so embedded, dependent, technically integrated, economically relied upon, or operationally necessary that removal becomes impractical, destabilizing beyond its original authorized scope, or structurally discouraged. A power that reaches such dependency must be narrowed, divided, or made transferable within a defined window; review decides how, not whether. No authority may build advantages — exclusive data, contracts, skills, or infrastructure — that make its replacement harder than it was at authorization. An authority must not anchor a power by solving problems it helps create.

#### 3.B.8 Monitoring Informs; Enforcement Is External
Authorities must maintain mechanisms to detect expansion beyond their mandate and risks of capture, and must disclose what those mechanisms find. Self-monitoring informs observers; it never grants an authority power to adjust its own boundaries and never substitutes for external monitors with power to trigger stops. Manipulation of harm metrics, delayed disclosure, or restriction of audit access pauses the operation concerned pending independent review. A fall in stop signals while activity grows requires an independent review completed within 30 days; if it finds suppression, the operation concerned pauses. The same fact is also a renewal warning sign (7.7). The authority must undergo periodic drift review by testers independent of it (3.E.2), at an interval set in advance according to the nature, speed, scale, and reversibility of harm and the dependencies of the power (Interpretation). Credible evidence of drift requires independent review within a defined time window, without waiting for renewal. A material change affecting a safeguard must be independently tested for that safeguard before changed operation continues. Neither review nor testing delays any required pause, stop, or correction.

#### 3.B.9 Knowable to Those Affected
The existence, location, and boundaries of every power must be knowable to the people it affects, and its operation visible enough for independent evaluation of compliance. Visibility is sufficient only if an ordinary affected person can learn from public records what the power may do, when it expires, what stops it, who decides its renewal, and whether it has grown. Sensitive details may be protected; the existence and boundaries of power may not. Withholding a detail is itself an exercise of authority. Each withholding must state its reason and an expiry no later than the end of the power's term, and is subject to review by an independent body. Opacity produced by complexity counts as concealment.

---

### C. When Harm Appears

*Human Understanding: A system that cannot be stopped cannot be safely operated. Stopping must be easier than justifying, cheap for whoever does it, and possible without the authority's cooperation. Stopping is not a verdict and needs no proof of fault; finding out what went wrong comes after the harm has stopped. A crossed line stops the power by itself. A warning from a person pauses it while one simple question is checked. A warning that only repeats what was already checked does not pause it again.*

#### 3.C.1 Unplug-Ability and Stop Paths
Every power must remain interruptible, replaceable, and auditable by external stops that do not depend on the authority's cooperation, consent, or negotiation. Multiple independent paths must exist to activate a pause, placed as close as possible to where effects occur. No single dependency may disable every stop path for an operation while the operation remains capable of continuing. When a power's speed increases, its stop paths must increase, not decrease. During transfer, replacement, migration, narrowing, or wind-down, every applicable stop condition and stop path must remain effective without interruption. No stop path may be retired while any effect it governs remains capable of continuing, unless that effect is controlled by an authorized successor with tested protection at equal or greater strength, independently verified under 3.C.8. The successor's readiness alone does not establish cessation of the prior power.

#### 3.C.2 Automatic Stop
When a defined threshold is crossed or a defined stop condition occurs, the affected operation stops at once, whether or not anyone signals it. A stopped power retains no residual authority and resumes only through re-entry. An unauthorized exposure of personal information requires prompt notice to the persons affected and closing of its cause; failure to give notice, an exposure repeated within 12 months, or an exposure larger than the size set under 3.A.5 is a stop condition for the operation that exposed it. If no size has been set, every exposure is a stop condition.

#### 3.C.3 Stop Signals: Pause, Then Check
Anyone positioned to observe a stop condition may give a stop signal.

- A signal reporting that a defined threshold or stop condition has occurred pauses the operation concerned immediately.
- A signal reporting a credible pathway to serious harm that no defined condition covers takes effect once the checking body confirms, within hours, that its stated facts, if true, describe a pathway to serious harm within the categories of 3.A.5. A person affected need not state the facts in any prescribed form; the checking body records them.
- An independent checking body then decides, within a short defined time, one question only: did the trigger fact occur? If not, the pause ends; a false alarm is not a breach and confers no authority. If so, the pause becomes a stop.
- If the checking body does not act within its time, the matter passes at once to its designated substitute (3.A.3), which must act within the same time or the remaining time of the overall limit, whichever is shorter. The authorizing body sets the limits for each step and the whole process, including substitution, under Interpretation and 3.A.3. No limit may permit an operation to continue to a point where the harm cannot be prevented or reversed; where confirmation cannot be completed in time to prevent that harm, the operation pauses before that point. If neither body acts within the applicable limits, a pause becomes a stop, and a pathway signal takes effect as a pause. A checking body that misses its time limits is a failed oversight function. The protective-operation exception in 3.C.5 governs.
- A signal that repeats facts already checked and found unfounded does not pause again unless it adds new facts; it is still recorded and considered in review under 3.E.5, whether or not it counts as a distinct person's petition.
- The check may not weigh the power's usefulness, cost, or popularity, and may not excuse a confirmed trigger.
- Lawful provision of a service to people who choose it is not, by itself, a pathway to harm. Economic cost to a party is not a ground for a signal against a power that exists to stop harm by that party.

#### 3.C.4 Stopping Takes Precedence
Stopping harm takes precedence over completing tasks and over preserving systems. Damage to the infrastructure, process, or investment that enabled a harm is an acceptable cost of stopping it.

#### 3.C.5 Narrow Stops; Floors and Life Protected
A pause or stop applies to the operation implicated, not to unrelated powers of the same institution, and never only to a single agent when the cause is the operation itself.

- **Floors.** Where pausing, stopping, expiry or ending would itself cause a Floor violation for a person or living system — for example by cutting off water or medical care, or abandoning the containment of a hazard that would otherwise cause irreversible ecological loss — the harmful operation stops. Only the smallest separately lawful protective function necessary to prevent the independent Floor violation continues under independent control. This is not permission to cross an ecological threshold, continue the harmful operation, continue a stopped power to use force or confinement, or widen any power. Any separate protective power remains subject to all its existing limits.

  The independently established readiness arrangements (3.A.9) take effect without delay. Until a controller is named, the authorizing body or its designated independent substitute supervises the minimum without permitting the interrupted authority to run it. The authorizing body names, within 7 days, a controller with no commercial or institutional stake in the function. The arrangement may not admit new persons into confinement and confers no authority to resume the harmful operation. It ends when the protective function is no longer necessary or a successor authorized under these requirements takes over. Where a successor is needed, the authorizing body must authorize one within 12 months. The arrangement is reviewed every 90 days and may never be run by the authority whose power was stopped, expired or ended. If no successor is authorized within 12 months and the function is still necessary, the failure is a structural finding against the authorizing body under 3.A.3, and a different independent body must authorize one.

  Where the independent controller and substitute cannot act, the required stop and succession duties remain. Apply 3.C.8. No authority may appoint itself, continue the old operation as the minimum, or declare a safe transfer without independent evidence. No deadline is extended, including the individual maximum under 2.D.3. The absence of a lawful capable controller is an unresolved Floor risk, not permission to violate either Floor.
- **Protective operations.** For a power whose purpose is to stop imminent bodily harm and that uses no force against persons — such as firefighting or emergency medical response — a stop signal or crossed threshold arising during an active operation is recorded and acted on when the incident ends or after 72 hours, whichever comes first, and every 72 hours after that, unless it concerns bodily harm or harm to another Floor caused by the operation itself, which is acted on at once. An incident is a specific event at a specific place; a declared emergency, season, or campaign is not an incident. This deferral does not apply to an operation that confines a person (including non-force confinement), or to any operation conducted with, or at the direction of, a power that uses force against persons. Never defer a required release, independent review, or stop of confinement under this provision (2.D.3).

#### 3.C.6 No Penalty, No Retaliation
No procedural, financial, reputational, or other penalty may attach to giving a stop signal, activating a stop, using oversight, or challenging an authority. Knowingly false statements of fact may be addressed only through ordinary law, never through the stop path or its record. The record (7.5) publishes counts, categories, and outcomes, never the identity of those who give signals. The possibility of misuse is never a reason to remove, narrow, or burden a stop path. Retaliation against a person or body that stops, challenges, oversees, or reports is itself a violation and requires narrowing of the power concerned. Enforcement must apply symmetrically and may not selectively target challengers, and administrative procedures may not be used to exhaust or intimidate them.

#### 3.C.7 Conflicting Legal Mandates
Where external law compels an adopting authority to continue an operation that is stopped under these requirements, it must record the conflict publicly, notify the body that compels it, and continue only the minimum function permitted by 3.C.5.

#### 3.C.8 Review After Stopping and Verified Cessation
After a confirmed stop, independent review must evaluate the threshold breach, rollback necessity, and authorization status; review examines the stop and does not restore the stopped power. When a power is stopped, expires, or ends, an independent body must confirm and record that it has actually ceased, including in systems, contractors, and derived outputs.

**Failed control or succession.** When an independent path is obstructed, an oversight or substitute function fails, a required stop cannot be independently verified, or a required minimum essential function cannot be delivered under independent lawful control, the independent bodies must immediately use the available lawful protective routes identified under 3.A.7 and 3.A.9. Record the required consequence separately from its actual execution, including the basis for each, actual control and access, continued effects, the observed state of any essential minimum, missed limits, and who has lawful capacity to act. If a fact or route cannot be established, record that; do not invent a holder or declare cessation or safety. Publish the failure and outstanding risk without identifying witnesses or exposing protected evidence (3.B.9, 5.1, 7.5). Preserve independently accessible evidence and remedies and notify the independent bodies able to act or review.

A failure cannot be cured by a notice or an unverified order. The required pause, stop or ending remains in force; a missed correction limit ends the power under 5.6, and an established bypass, disabling or ignoring of a safeguard requires ending under 5.7. Loss of authorization alone is not evidence of cessation. Missing proof of cessation is not proof of continued operation. Nothing in this rule grants a power to compel, allows the authority to judge its own refusal, or extends a deadline.

---

### D. Reversal and Correction

*Human Understanding: Mistakes are ordinary. The goal is to undo them quickly and cheaply, not to explain them first. Reversal beats repair after the fact. A fix must never become a reason for more power. Physically containing a spreading danger — a recall, a firebreak — is a way of stopping harm, not a license for irreversible power.*

#### 3.D.1 Reversibility and Rollback
Powers and all their downstream effects must remain reversible within defined operational timelines, subject to the express qualifications stated in these requirements, including 2.A.1 and 3.D.2. Each retains only its own stated scope and limits. Any decision, classification, restriction, score, allocation, record, derived output, or propagated consequence produced by a power must remain traceable to its source and reversible upon expiration, invalidation, rollback, or ending of that power. Dependent systems must not treat such outputs as independent, permanent, or exempt from the originating power's limits. When drift or harm occurs, the authority must roll back to its last conforming state rather than layer additional complexity onto the system; where rollback is unavailable, effects must be isolated to prevent their spread. Where full reversal is impossible, the authority must not create the effect except within an express applicable qualification in these requirements; where reversal nonetheless fails, the duties in 4.6 apply.

#### 3.D.2 Irreversibility Preemption and Protective Containment
**Irreversible effects.** No power may create, accelerate, preserve, or transfer effects that are irreversible or materially difficult to reverse; any action, output, classification, dependency, technical change, data operation, or sequence that risks such an effect must be blocked before execution. Creating such effects before review, renewal, audit, pause, or enforcement is complete is an automatic violation, and no authority may use procedural time, speed, technical dependency, or review delay to defeat later correction.

**Liberty lost through lawful confinement.** Time spent deprived of liberty cannot be returned. Solely the unavoidable loss of liberty for the shortest necessary time during confinement shown on independently reviewable evidence to meet every applicable condition of 2.D.3, including independent findings and review at the times that rule requires, is not by itself a violation of the irreversibility conditions in 1.1, 3.D.1 and this rule. No other irreversible or materially difficult-to-reverse effect is excused. No confinement may begin or continue without the proof required at that time; no review delay or release planning extends a restraint. Where error or wrongful confinement is established, including after a decision is invalidated, promptly correct or end the restraint and identify and remedy its consequences, including the irretrievable loss of liberty, through the applicable independent remedy duties. This qualification does not establish actual restoration of lost liberty, make compensation a substitute for prevention, relieve an authority of responsibility for error, or make a later favorable finding a cure for an earlier violation. Assess and block foreseeable prohibited effects before execution, including avoidable loss of health, safe relationships, housing, livelihood or legal standing; narrow or end the operation if those effects cannot be prevented. Preserve all Floors, stop paths, independent review, correction and remedy for wrongful or harmful confinement (2.D.1–5, 3.A.5, 3.A.10, 3.C.1–8). Release is cessation, not restoration of lost time or liberty. No analogy to force, noncustodial sanctions, economic harm or other powers follows from this qualification; 2.D.1 and existing containment limits continue to govern.

**Containing a hazard.** Physically containing a hazard that is causing or about to cause a larger irreversible harm — such as a recall of a dangerous product, a quarantine, a firebreak, or containment of a spreading danger — is stopping harm under Part III-C, not an irreversible exercise of power. It must be the least harmful means that works, confined to the hazard, documented, and independently reviewed afterward. Contracts, financial commitments, and destruction of records are never containment.

**Change of legal status.** A change of legal status is containment only if it is temporary and protective and addresses an imminent danger to identified people shown by specific facts about the case — for example, emergency protective custody of a child in imminent danger. It must be reversible by default, confined to the danger, and end at a maximum time set in advance by published rule, and it must be reviewed by an independent judicial officer within a short period fixed in advance. It may continue beyond that maximum only by a decision made under 2.D.5, never as containment. 3.D.3's preference for sensitivity over precision never justifies it. A permanent change of legal status, and any withdrawal of nationality or residence, is never containment.

For a child, separation or temporary placement must address the imminent danger on individualized evidence, not a caregiver's poverty, beliefs or status alone. Preserve safe relationships and independent assistance under 2.C.2 and 2.D.5. This does not grant a placement or custody power or permit confinement outside 2.D.3.

**Challenge to containment.** Where containment's irreversible effect falls only on the property or revenue of the party whose conduct it addresses, that party's challenge proceeds under 2.D.5 after the fact.

#### 3.D.3 Correction Without Preconditions
Correction begins by reducing effects and does not wait for explanation, admission, or attribution of fault. Denial does not block correction. Detection must favor sensitivity over precision; false alarms are acceptable, missed harms are not. When several failures interact, correction separates them before repairing any. Correction is not centralized in a single repair authority. Replacing a power is distinct from repairing it, and correction does not preserve the identity of the power corrected. Corrective action must not introduce new authority or become a justification for permanence or for exceptions to these requirements.

#### 3.D.4 Failure Shrinks Power
Failure is answered by narrowing, replacement, or abandonment, never by reinforcement. Repeated error leads to contraction or replacement, and mistakes at scale reduce the allowable scale of future structures. When a power exceeds its limits, the response must move directly to narrowing or ending, not through layers of review. Corrective stages must be documented, short, and time-bound; delay is treated as expansion.

#### 3.D.5 Patterns of Floor Violations
Repeated violations of any Floor by the same power, or by powers of the same institution, are a structural finding, not a series of individual incidents. Individual remedies do not discharge it. The finding requires independent review of the structure that allowed the pattern, and narrowing, restructuring, replacement, or ending of the powers involved. Where independently evidenced related violations by powers of different authorities combine or recur through a shared dependency, exposure or operation, assess the combined pattern and the part attributable to each power (3.A.5). Each adopting authority must apply the same structural response to its own implicated powers. Neither a common harm category nor repetition of unverified reports by itself establishes the relationship, a violation or responsibility. No review grants power over another authority.

**Recurrence and actual correction.** Maintain the history of related harms, reported concerns, independently confirmed findings, prior corrections, deadlines, tested outcomes and recurrence. Do not count the same event twice or confuse a report with confirmation. On independent evidence of a recurring Floor violation or repeated harmful failure of a protective function, identify the persisting or reintroduced cause and the scope of the operation involved. Act on required pauses and stops without waiting for the structural review. Pending review, a promised corrective plan, repeated training or compensation is not evidence of safe continuation. Where the same harmful cause recurs after claimed correction, the affected operation pauses until the cause is independently shown removed. If a stop condition occurs, it stops. A missed correction limit or bypass is governed by 5.6 or 5.7. The independent review sets and publishes a harm-based time limit and verifies actual correction (3.C.8, 3.D.4, 3.E.2). Where stopping would itself breach a Floor, only the minimum essential function under 3.C.5 may continue. Records of the pattern may not be sealed, erased, or reset by a change of personnel, name, holder, or jurisdiction.

---

### E. When It Ends

*Human Understanding: Expiration is ordinary. Renewal is separate. Nothing continues by momentum. A pending review is not a renewal (3.E.1). When a power ends, nothing is owed to it — not a replacement, not a gap filled, not a second chance by default. Ending a power does not end responsibility for what it did. What a Floor protects does not expire; the powers that carry out that protection do.*

#### 3.E.1 Expiration
Every authorization must set a maximum term within the limits of 7.2. All exercises of a power, including programs, mandates, operational authorizations, and derived outputs, expire automatically at the end of that term unless affirmatively renewed. Expiration applies regardless of institutional permanence and requires removal, invalidation, or reversal of the power's downstream effects, except records kept under 2.D.14. A power that reaches expiration without completed renewal stops operating; pending review does not extend it, and resuming requires re-entry. Where stopping would itself cause a Floor violation for a person or living system, 3.C.5 governs the minimum essential function.

#### 3.E.2 Renewal
**Continued compliance.** An authority must demonstrate continued compliance with harm limits and structural constraints for a power to remain authorized and to be eligible for renewal. Continued necessity is grounds for requesting renewal, never permission to continue.

**Evidence.** Renewal requires evidence demonstrating continued necessity, proportional scope, structural reversibility, and compliance with harm thresholds, sufficient to allow independent evaluation of whether the power remains justified. The evidence must include:

- a comparison of the power's current operation with its original grant, in every dimension of 3.B.1;
- tested proof that every stop path still works;
- the indicators required by 3.A.6; and
- a drift review by testers independent of the authority.

**No approval of growth.** Renewal cannot approve growth: growth beyond the original grant requires a new authorization.

**What bars renewal.** Drift found and not corrected bars renewal. Repeated crossings of the same threshold, confirmed stops for the same cause, or independently established repeated harmful failures of a protective function or recurring Floor violations involving the power bar renewal unless independent evidence shows that the cause has been removed and correction is effective (3.D.5). A plan, a new name, a change of staff or a new term is not that evidence. A required stop path found not to work bars renewal unless it has been repaired and shown by test to work within the applicable correction window. Neither condition permits operation while a stop path is defective (3.A.7, 5.5), extends a missed correction window (5.6), or overrides ending under 5.7.

**The record follows the power.** The record of crossings, stops, failures, and corrections follows the power through renewal, re-entry, transfer, and changes of name or form (1.3, 4.2); renewal does not reset it.

#### 3.E.3 Necessity Decay and Mandatory Degradation
Claims of continued necessity weaken over time unless supported by independently verifiable changes in external conditions. A power may not be renewed solely because it previously existed, because prior justification persists, because risk can never be reduced to zero, or because its own operation produces evidence of its necessity. Renewal requires evidence that continued authority remains necessary and that the power is reducing dependency, scope, impact, or permanence over time. A power must reduce scope, dependency, opacity, persistence, intensity, or downstream impact over time unless independently validated conditions require continuation; static, unchanged, or increasingly embedded powers fail renewal unless narrowly justified by independently verifiable conditions. A reduction in a dimension the power did not use does not count. Increased need shown by the authority's published service data counts as a verifiable condition only once an independent audit confirms the data.

#### 3.E.4 Authority Ends When Its Basis Ends
A power's definitions and problem description are fixed at authorization. When conditions change so that its founding assumptions no longer hold, or reality exceeds its problem description, the power ends rather than reinterprets its mandate. Authority that exists without active function is ended, not stored for future use.

#### 3.E.5 The People's Path to Review or End a Power
**The right to early review.** People subject to a power must have a defined, accessible way to require that it be brought for early review, narrowing, or ending before an independent authorizing body other than the one that last authorized it, without waiting for its term to expire.

**The petition threshold.** The authorizing body sets the threshold for requiring review before operation, after hearing people subject to the power, and publishes its reasons and the independent means of counting it (Interpretation). It must be attainable by ordinary affected people, considering the number of people subject to the power, barriers to joining, and the harm at stake; it may not depend on the authority's permission or cooperation. The threshold may be lowered at any time and raised only through re-entry; the authority may not set it or control the route or count.

**Confirming the threshold.** Before operation, the body that would conduct the review confirms on the public record that the threshold is attainable. That body is designated in advance by the process that establishes authorizing bodies (3.A.3). The power may not operate until the threshold is confirmed. When the reviewing body changes, the new one must confirm the threshold.

**Who counts.** Only distinct people subject to the power who join the request count toward the petition threshold, once per petition; a party with a commercial interest in the outcome may give evidence but may not trigger review.

**Every report is kept.** Every report, including a repeated report and one that does not pause the power, remains recorded and available as evidence for review. No report is rejected or delayed for lack of petition eligibility.

**Counting without identifying.** The independent count requires no more identification than is necessary to verify eligibility and distinct participation; identities may not appear in the public count (2.D.12, 7.5).

**Repeat petitions.** A petition on substantially the same grounds within 12 months of a decision is declined unless it adds new facts.

**Burden and outcome.** The authority bears the burden of showing, on the public record, that the power should continue. Early review may narrow, shorten, or end a power but never lengthen its term. Review does not itself pause the power; stop signals do that.

**Patterns of harm reports.** A separate path to early review must exist for a pattern of harm reports indicating accumulating or recurring harm, whether or not the people reporting have joined a petition.

**Conditions for pattern review.** Before operation the authorizing body must set and publish the observable conditions requiring that review, the independent method for assessing them, and the time limit for review (Interpretation). The conditions must be attainable where the harm is occurring, taking account of the nature, accumulation and distribution of harm, barriers to reporting, and the number and independence of sources where relevant.

**Confirming the conditions.** Before operation, the body that would conduct the pattern review confirms on the public record that the conditions are attainable. That body is designated in advance by the process that establishes authorizing bodies (3.A.3). The power may not operate until the conditions are confirmed. When the reviewing body changes, the new one must confirm the conditions.

**Who assesses the reports.** Before operation, the authorizing body names on the public record a person or body independent of the authority to assess harm reports against the conditions. When the conditions are met, the assessor publicly declares that a review is due and may not withhold or delay that declaration.

**What reports show.** Reports concerning related operations may be assessed together where the evidence shows the relationship. Repetition does not establish independent corroboration; neither a report count nor a shared claim establishes that harm occurred. Reports whose sources cannot be confirmed as distinct remain evidence.

**No control of pattern review.** The authority may neither set nor control the conditions, assessment, or review. The conditions may be made more protective at any time and less protective only through re-entry.

**How pattern review proceeds.** The review goes to a different independent authorizing body on the same terms as petition review, including its burden of proof and limits on outcomes. It does not require petition eligibility and does not itself pause the power, delay a stop, or replace independent checking of a stop signal.

#### 3.E.6 Safe Ending and No Reinstatement
Wind-down operates within the same limits as active operation and never extends the power. Where immediate ending would itself cross a Floor, the minimum function needed to complete transfer or ending continues under 3.C.5 and inherits no claim to continue the ended power. Outside that case, no transition period continues the power after it ends. Responsibility for consequences survives ending. Reinstatement is never presumed; an ended power's absence need not be filled.

#### 3.E.7 Protective Designations Do Not Expire
A protective designation does not expire with the powers that enforce it. It may be loosened only through re-entry, on independent evidence that the protected condition is no longer at risk; it may be strengthened at any time by the body that made it or by any independent authorizing body. Every power that enforces a designation — and every restriction it places on any person — remains subject to every requirement, including term limits, growth limits, and the Floors. Where a long-term covenant or restriction serves a protective purpose — such as keeping housing in a defined place affordable, or conserving defined land — the condition it protects may be made a protective designation if that condition is one a Floor protects. The designation persists. The covenant or restriction itself restricts persons, belongs to the power that enforces it, and carries a term within 7.2 and revision points under 3.A.8. Strengthening a designation never by itself adds a restriction on any person. Property values, neighborhood character, and the preferences of other owners are never conditions a Floor protects.

---

## PART IV — STRUCTURAL CLOSURE AND ANTI-EVASION

*Human Understanding: Delegating work is allowed. Splitting, disguising, or routing authority to escape limits is not. A limit applies to what authority does and what it causes, wherever and however it is done.*

*Employees, contractors, and partner institutions can perform an authority's work. Delegation does not transfer responsibility. The framework evaluates the entire system through which the power operates.*

*Authority does not always look like command. It can operate through scoring, infrastructure, standards, models, data systems, or shared decision processes. A credit score wired into a lending decision is authority even though the scoring agency does not make the final lending decision. Influence is also authority where refusal or exit carries a material cost, or where its effects at scale are equivalent to directive control. Ordinary advice and persuasion that people can and do disregard without material cost, and whose effects are not equivalent to directive control, are not authority.*

*The framework evaluates what authority does in practice, not just how it describes itself. The rules below name known ways of evading limits; they are examples, not a complete list.*

#### 4.1 General Closure and Shared Responsibility
No requirement may be defeated by a change in name, structure, location, sequence, intermediary, technology, coordination, fragmentation, delegation, or combination where the resulting exercise or effect of authority is functionally equivalent to one the requirement constrains. Evasion itself is prohibited; the rules in this Part identify known forms of it and do not limit this rule. All systems participating in, depending upon, receiving outputs from, contributing to, or operationalizing a dependency chain share responsibility for compliance; no participant may disclaim responsibility by invoking separation, specialization, delegation, outsourcing, technical role, jurisdiction, contract status, or lack of final decision authority.

#### 4.2 Fragmentation and Functional Continuity
Division of authority across multiple institutions, contractors, subsidiaries, time periods, technical systems, jurisdictions, or coordinated actors may not be used to evade containment rules, expiration limits, renewal requirements, or expansion limits. Authorities that coordinate operational structures as part of a shared authority function shall be evaluated as a single authority system regardless of legal, organizational, temporal, technical, or jurisdictional separation. Where a function of authority persists across entities, time periods, authorizations, systems, jurisdictions, ownership structures, or configurations, it shall be treated as a single continuous authority system for scrutiny; expiration, renewal, stop, re-entry, scope, aggregation, and containment requirements apply to the function as a whole. Continuity of scrutiny is never continuity of permission. A finding of shared authority function is subject to the Causation Ladder.

#### 4.3 Indirect Authority
A system that issues no binding directive of its own nonetheless exercises authority when its outputs meet the Authority definition — when they are (a) operationalized into compulsion, or (b) their effects at scale are equivalent to directive control. Where this holds, scoring, ranking, recommending, routing, filtering, allocating, standard-setting, defaults, withdrawal of protection or service, model output, and dependency-producing infrastructure are exercises of authority, regardless of form or label. Where it does not hold, the system may be recorded as influence-bearing and monitored. The test is the practical force of the output on those affected, not its terminology, intent, or technical form.

#### 4.4 Derived Outputs and Laundered Data
Any derived output inherits the constraints, expiration limits, purpose limits, auditability requirements, reversibility duties, and downstream obligations of the authority that produced, authorized, trained, conditioned, or materially shaped it. Derived outputs may not extend influence beyond the originating authority's purpose, persist beyond its expiration, or become independent authority through transformation, aggregation, embedding, retraining, proxy conversion, or transfer. Expiration, invalidation, or ending of the source requires removal, invalidation, or reversal of derived outputs unless independently reauthorized under full review under these requirements. Information about people obtained from a source that is not itself an authority is treated as collected by the receiving authority when it is received.

#### 4.5 External Systems
An authority may not obtain, rely upon, operationalize, import, purchase, receive, or otherwise use outputs from external systems where doing so would produce a result the authority could not directly create under these requirements. Contractor, vendor, partner, foreign, private, technical, or affiliated systems are treated as part of the authority when their outputs are used to achieve effects these requirements restrict. Where an external system produces materially equivalent outcomes and the authority relies on, incorporates, coordinates with, benefits from, or operationalizes them, that system is treated as part of the authority. Ownership, jurisdiction, contract status, technical separation, or formal independence does not defeat functional equivalence.

#### 4.6 Propagation Duty
Any system that receives, relies on, republishes, caches, transforms, or operationalizes outputs from an authority assumes propagation duties when those outputs expire, are invalidated, corrected, or reversed. Those duties include notice, purge or correction of affected outputs, certification of compliance, preservation of auditability, and prevention of continued reliance on invalidated effects. Propagation duties do not apply to journalism, historical archives, or a person's own copies of their records.

#### 4.7 Proxies
A prohibited variable, classification, action, restriction, or authority effect — including any characteristic listed in 2.D.10 — may not be replaced by any proxy, model feature, variable cluster, inferred classification, statistical substitute, behavioral indicator, derived signal, or transformed artifact that reproduces materially similar effects. Proxy equivalence is determined by practical effect, not terminology, intent, technical form, or formal variable identity, and is subject to the Causation Ladder.

#### 4.8 Interpretation Abuse
Interpretations that preserve formal compliance while materially violating these requirements' purpose, increasing practical authority, reducing stoppability, weakening reversibility, avoiding expiration, or concealing authority effects are invalid.

---

## PART V — VERIFICATION, ACCOUNTABILITY, AND ENFORCEMENT

*Human Understanding: A limit no one can check is a wish. These rules decide how compliance is shown, who must show it, and what happens when it is not shown. They also keep an inability to prove compliance separate from proof of a violation.*

*Compliance is shown by what a power does, not merely by what it declares.*

#### 5.1 Independent Evaluation
Independent review bodies must retain unrestricted ability to evaluate authority structures. No authority may operate below a non-waivable level of auditability sufficient to evaluate scope, effect, harm thresholds, dependencies, derived outputs, reversibility, expiration, and stop capability. All information, interfaces, and system behaviors necessary to evaluate scope, effect, compliance, and reversibility must be accessible in a form that allows independent analysis. Security, confidentiality, trade secrecy, emergency, technical complexity, or institutional sensitivity may alter the form of disclosure but may not eliminate the minimum ability to evaluate compliance. Review may use protected access, confidential independent examiners, redacted datasets, or reproducible demonstrations only when public disclosure would endanger people, privacy, or security; such arrangements must not defeat meaningful independent evaluation. For an adopting authority, if independent evaluation cannot be performed, the power is non-compliant, and restriction of evaluation capability is a violation. For a non-adopting authority, unavailable access supports a finding of compliance not demonstrated unless independent evidence establishes a violation.

#### 5.2 Burden of Proof and Evidence Integrity
An adopting authority bears the burden of demonstrating compliance with its duties. Missing, incomplete, inaccessible, or non-reproducible evidence is failure to demonstrate compliance and is non-compliance with the applicable proof duty. For a non-adopting authority, insufficient evidence supports a finding of compliance not demonstrated; it does not, without affirmative evidence, establish that a substantive requirement was violated. A finding of a violation must identify the evidence supporting it. Evidence used for authorization, renewal, continuation, classification, threshold adjustment, or compliance must be independently reproducible and sufficient for external evaluation; non-reproducible, selectively disclosed, internally dependent, opaque, or strategically narrowed evidence is invalid.

#### 5.3 Declared Inputs
All metrics, variables, signals, classifications, and decision inputs that materially influence a power's outcomes must be declared, subject to privacy-preserving independent evaluation. For an adopting authority, if observed outcomes cannot be fully explained by the declared inputs, the power is presumed to contain undeclared influence; undeclared influence is non-compliance, and failure to demonstrate that the declared inputs are complete pauses the operation concerned until it is shown. Metrics describe; they never permit expansion. For a non-adopting authority, unexplained outcomes are recorded as compliance not demonstrated unless evidence establishes undeclared influence.

#### 5.4 Outcomes Govern
Authority is evaluated by observable outcomes rather than declared structure. If a system's practical effects exceed its authorized scope, the authority is expanded regardless of labeling, structural separation, sequence of actions, or intermediaries. Outcome-based expansion is non-compliance and requires narrowing to the authorized scope or a stop. A finding of expansion across separate systems is subject to the Causation Ladder.

#### 5.5 Enforcement Without Discretion; Unauthorized Powers
Within an adopting authority, where violation conditions are met, enforcement must occur. Discretion, negotiation, political preference, convenience, administrative burden, or claimed usefulness may not override a trigger. A power operating without a valid, current authorization is stopped and resumes only through re-entry. For a non-adopting authority, a met violation condition is recorded as a failure under this framework; the framework does not itself execute enforcement.

#### 5.6 Time-Bound Correction
All required corrections, reviews, pauses, contractions, rollbacks, renewals, invalidations, propagation duties, and endings must occur within defined, short time windows. Correction not completed within its window leads to ending of the power concerned, not to an extended window. Where ending would itself cause a Floor violation for a person or living system, 3.C.5 governs the minimum essential function.

#### 5.7 Bypassed Safeguards
Bypassing, disabling, or ignoring a stop, harm threshold, reporting channel, or audit mechanism is a critical violation. The response is ending of the power concerned and of any other power of the same authority used in the bypass, not repair of the mechanism.

---

## PART VI — GOVERNANCE OF THE CORE REQUIREMENTS

*Human Understanding: A framework against permanent, self-protecting authority cannot itself become permanent or self-protecting. These rules bind the Core Requirements by the same limits they impose on everything else — including the rule that nothing already protected may quietly disappear in a rewrite.*

#### 6.1 Structural Closure
Nothing beyond the authorities, mechanisms, categories, and processes defined in these requirements is authorized or implied. Interpretation may clarify application but may not introduce new structural elements. Silence is not permission. The requirements of Part VII are binding to the same extent as every other rule. Guidance documents may describe how to satisfy these requirements but may not narrow, waive, or reinterpret them.

#### 6.2 Conflict Resolution
Conflicts between rules must be resolved in favor of reversibility, harm prevention, and structural humility. Where stopping harm conflicts with continuity, continuity yields.

#### 6.3 Anti-Weaponization
No rule may be interpreted to justify harm that the framework is designed to prevent. Use of these requirements to justify harm, expansion, or irreversibility is invalid. Protections that limit authority may not be used by an authority, or by a party with a commercial stake, to obstruct the protection of others.

#### 6.4 Periodic Re-entry
These requirements must be reviewed under their own principles at least every ten years. They do not persist by familiarity or reference; their continuing authority depends on re-entry through review.

#### 6.5 Canonical Integrity
All canonical artifacts of the Bounded Power Framework must include a publicly recorded cryptographic hash stored in the official hash registry. Any modification requires publication of the modified artifact, a new version identifier, the updated hash, and the updated registry entry. An artifact that differs from its registered hash is not an official version. No artifact may be silently replaced or superseded, and every superseded version remains publicly archived.

#### 6.6 No Silent Weakening
**The independent check.** No new edition of these requirements may take effect until an independent check confirms that every protection in the prior edition is present at equal or greater strength, except protections removed or weakened as deliberate changes under this rule.

**Deliberate changes.** A protection may be removed or weakened only as a deliberate change, stated separately with its reasons, independently reviewed, and adopted through the same process as the edition itself. An edition that weakens a protection in any other way is not an official version.

**What the check verifies.** The independent check is published before the edition takes effect. It verifies:

- that every relied-on document and cross-reference exists and is consistent with the binding text;
- that no power, office, resource, or discretion is silently created, widened, or concentrated;
- that every stop condition and stop path retains effective coverage at equal or greater strength, including during transition; and
- that renewal, ending, remedy, and independent review retain their protections.

A protection deliberately changed under this rule is assessed against the separately stated and independently reviewed change.

**Guidance and forms.** A change in guidance or in a form cannot create authority or weaken a requirement.

**If a check fails.** An edition that fails any of these checks does not take effect.

**Who may not certify.** The drafter of a change may not certify its independent check.

---

## PART VII — BINDING OPERATIONAL REQUIREMENTS

*Human Understanding: Some requirements are about records and procedures rather than principles. They are kept here, inside the Core Requirements, so they stay binding. Guidance documents such as SCBP-03 explain how to meet these requirements and may never weaken them (6.1).*

#### 7.1 Adoption, Transition, and Withdrawal
**What adoption covers.** Adoption covers every power of the adopting authority and of every entity it controls.

**Existing powers.** Each power that exists at adoption must be authorized under these requirements within 12 months; an authority with more powers than can be authorized in that time may instead adopt a schedule, approved by an independent authorizing body, of no more than 3 years, which authorizes every power using force or confinement within the first 12 months and its other highest-risk powers next. Until authorized, each such power operates under the term limits of 7.2, all stop paths, and the Floors, and any such power not authorized on schedule expires.

**Withdrawal.** Withdrawal from adoption is publicly recorded, takes effect 12 months after notice, and does not end any pending pause, stop, finding, or obligation already owed.

**Moving a power.** Moving a power to an entity that has not adopted these requirements does not remove it from them.

**Editions.** Adoption is of the latest edition that has taken effect under 6.6 on the date of adoption, and the adoption record names that edition's version identifier (6.5). A later edition does not bind an adopting authority merely by taking effect. Each authorization, renewal, or re-entry must be decided under the latest edition that has taken effect under 6.6 on the date of the decision.

**Duties that belong to no single power.** The authority's duties that belong to no single power — Part VII records, oversight functions, stop paths, and the people's path — follow the latest edition under which any of its powers has been authorized.

**No timing to avoid an edition.** No adopting authority may advance or delay a renewal, or seek a longer term, to avoid a later edition. A renewal decided after a later edition has been published for its 6.6 check, and before that edition takes effect, may not run longer than 2 years after that edition takes effect.

**Protections added to the Floors.** This rule does not limit 2.1: a protection that a later edition adds to the Floors, or by which it strengthens them, applies to an adopting authority from the day that edition takes effect, as it does to every authority; only the procedures and obligations the authority adopted for that protection wait for each power's next authorization.

#### 7.2 Term Limits
Every authorization and renewal must state a maximum term within these limits:

- **No term may exceed 10 years.**
- **No term may exceed 2 years** for a power that does any of the following: uses force or confinement against people; can cause effects that are irreversible or hard to reverse; reaches a broad population or many jurisdictions; is new or untested; or operates under significant uncertainty about its effects. A first authorization of any power is treated as new, except a minor power. Whether a power falls within this limit is decided by its authorizing body on the public record, with reasons addressing each applicable risk condition, never by the authority concerned. Where it is unclear, the power falls within it, unless minor status is demonstrated under 3.A.4. A material change in evidence about these conditions requires reassessment before operation continues. Where a shorter maximum then applies, the term must be shortened to comply, counted from the start of the current term.
- **No term may exceed 5 years** for any other power, unless a second independent body confirms, on the public record, that a longer term within the 10-year limit carries no greater risk.
- **Minor powers** (3.A.4) may have terms of up to 5 years, including the first; this bullet prevails over the 2-year limit for them.
- **Emergency powers** are limited by 1.6.

The authorizing body may set a shorter term at any time. No term may be extended during its course; continuation requires renewal. A power’s authorization term does not extend any individual confinement maximum or restitution enforcement period (2.D.3, 2.B.2). A renewal may not be decided more than 6 months before the term ends, and the new term runs from the end of the old one. Renewal review must begin early enough to finish before the term ends.

#### 7.3 Interpretation Log
All interpretations affecting scope or thresholds must be recorded in a publicly auditable log. An interpretation that widens scope or reduces the occasions for stopping takes effect only after independent review.

#### 7.4 Public Ledger, Surface Map, Threshold Registry, and Failure Record
Authorities must publish periodic plain-language summaries of expenditures, resources held, renewals, stop events, and structural dependencies. They must maintain a documented map of all operational surfaces where authority is exercised, across the dimensions of 3.B.1; a public registry of every harm threshold with the elements required by 3.A.5 and the record of every change to it; and a record of known structural failure modes, periodically reviewed. Recording a failure does not permit its continuation.

#### 7.5 Public Stop-Signal Record
Every authority must maintain a public record of stop signals and harm reports concerning its powers — their category, count, the result of each independent check, and the final disposition — in a form that never identifies those who give them. The authority must not control, edit, or delete entries. The record must include the basis, evidence and limits of any finding that a pattern of harm reports requires review (3.E.5), and the review's outcome, without exposing identifying information. A report count is not a count of independently verified sources or eligible petition participants.

#### 7.6 Deletion Record
When personal, biometric, or genetic information must be deleted or destroyed, the authority must record what category of information was deleted, the incident or case it related to, when, by what method, and that every copy — including backups, derived outputs, and copies held by contractors or partners — was covered. The deletion record contains no personal information, is independently audited, and the person concerned may obtain confirmation of deletion on request. Deletion that cannot be confirmed is treated as retention.

#### 7.7 Renewal Warning Signs
Any of the following requires expanded independent review before a renewal is decided: stop signals falling while activity grows; approvals becoming faster without more evidence; reduced participation by external auditors; interpretation concentrated in fewer hands; or growing exposure of non-participants.

---

### Closing

*Non-binding.* These requirements end without a promise of permanence. Above the Floors, they hold only where they fit cleanly, and they yield rather than stretch.

**Power remains small. Harm remains stoppable. Mistakes remain correctable.**


---

# APPENDIX — Stop Trigger Record

## Stop Trigger Record

*Form v1.0.2 · 2026-12-26 · Proposed for independent review · Not an intake channel or a grant of power.*

A stop trigger records a particular condition reported or detected in the operation of a power, the independent check and what followed. It sits beside the registration card and any evaluations, rather than inside either. A witness statement can be evidence for a trigger; it is not proof that the condition occurred. One statement can bear on several powers without becoming several reports.

### Who completes it

The receiver or independent checking body records the facts, not the witness (2.C.2, 3.C.3). Anyone positioned to observe a condition may give a signal in ordinary words. No form, account, prior registration, identification, evidence upload or Power Evaluation is a condition of giving a signal. The operation does not wait for this record.

For an adopting authority, the published stop conditions and tested paths are set before operation (3.A.5, 3.A.7). An observed crossing stops the operation at once (3.C.2). A signal reporting a defined condition immediately pauses the operation; a credible pathway not covered by a condition follows the confirmation, checking and substitution steps in 3.C.3. The stop record documents those steps. A repeated statement on facts already independently checked and found unfounded does not pause again unless it adds new facts. Record it anyway.

For a non-adopting authority, this is a diagnostic record of a reported condition and any response that can be evidenced. It has no operative effect under BPF. An outside observer cannot declare an actual pause or stop just by filling in this form.

### Record

Use the exact card ID and power ID if known. Record the card version, and the specific authorization, threshold or other source establishing the applicable condition, if known. Do not invent a threshold or treat the absence of a record as evidence of a breach. If the card or power is unknown, write UNKNOWN; a receiver can link it later without delaying the signal. Refer to a shareable witness report only if the link is safe; private evidence stays in restricted custody. No public text identifies the reporter.

The following is an event record, not the advance authorization schedule. Distinguish a detected crossing (immediate stop benchmark), report of a defined condition (immediate pause, then check), uncovered credible serious-harm pathway (independent confirmation and clocks), and repeated previously disproved facts without new facts (record but no repeat pause). Record missed clocks, adoption evidence, severity/exposure, the applicable required consequence at this event version, and actual observed operation separately. A confirmed defined condition requires a stop; a false alarm does not restart an independently stopped operation. A stop required but operation still running is a critical evidentiary distinction, not an invalid record. Diagnostic records state the benchmark hypothetically and any observed action under existing law; they never claim a BPF operative effect. Recurring related incidents link to B9a without attributing cause from repetition alone. Its fields do not create or extend any time limit. Record the actual dates/times, including the time zone, and the source where known. Use UNKNOWN, or NOT APPLICABLE when that step does not apply.

```yaml
trigger_form: {version: v1.0.2, date: 2026-12-26}
trigger_id: SCBP-ST-NNNN-SUFFIX
# Draft identifier; an intake process assigns a unique event ID.
trigger_version: 1
supersedes: NONE
record_id: NONE
card_version: UNKNOWN
power_id: UNKNOWN
mode: diagnostic
# diagnostic | operative (only a documented adopting authority's actual route)
basis: UNKNOWN
# defined_condition | credible_pathway | UNKNOWN
signal_kind: UNKNOWN
# detected_crossing | reported_defined_condition | uncovered_pathway | repeat_without_new_facts | UNKNOWN
benchmark_consequence: UNKNOWN
# pause | stop | await_pathway_confirmation | pause_ended | no_repeat_pause | UNKNOWN | NOT APPLICABLE
# Required result under the Core, hypothetical when diagnostic, never evidence of actual operation_status.
recorded_date: YYYY-MM-DD
check_result: UNKNOWN
# occurred | not_occurred | pending | UNKNOWN | NOT APPLICABLE
operation_status: UNKNOWN
# running | paused | stopped | minimum_function | UNKNOWN | NOT APPLICABLE
disposition: UNKNOWN
# unresolved | pause_ended | stopped | protective_minimum | UNKNOWN | NOT APPLICABLE
```

#### A. Condition and operation

- Institution and operation: UNKNOWN
- Applicable condition and source: UNKNOWN
- Facts and sources: UNKNOWN
- Severity, exposure and recurrence: UNKNOWN
- Signal history and new facts: UNKNOWN
- Required consequence and basis: UNKNOWN
- Dependencies: UNKNOWN
- Safe evidence references: UNKNOWN

#### B. Route and times

| Step | Published limit or due time | Actual time and source |
|---|---|---|
| Detection or receipt | UNKNOWN | UNKNOWN |
| Confirmation of uncovered pathway, if applicable | UNKNOWN | UNKNOWN |
| Initiation of pause or automatic stop | UNKNOWN | UNKNOWN |
| Checking body's factual decision | UNKNOWN | UNKNOWN |
| Transfer to designated substitute, if required | UNKNOWN | UNKNOWN |
| Substitute's decision, if required | UNKNOWN | UNKNOWN |
| Verified cessation, including dependent effects | UNKNOWN | UNKNOWN |

- Independent bodies and limits: UNKNOWN

Identify the independent checking body, substitute, and stop-path holder by body or role, with sources. Record the overall limit and maximum time to verified cessation from the authorization (3.A.7, 3.C.3). Record any missed limit and what actually followed; do not infer operation status from an expired clock. Where confirmation cannot occur in time to prevent harm, the operation pauses before that point. Apply 3.C.5 only to the separately lawful minimum protective function necessary to prevent a Floor violation for a person or living system. If an independent path, oversight or succession fails, use the existing lawful independent route (3.C.8). Record the actual route and control, available evidence or its absence, missed limits, effects and unresolved risk, not just the named body.

#### C. Independent check and disposition

- Independent finding: UNKNOWN (state body, evidence, date and limits; if no independent check established, say so).
- Actual cessation: UNKNOWN (the operation and dependent effects independently verified as paused, ceased, or continuing; or not established, with source and time. Record independently observed control and actual delivery of any essential minimum separately. Identify obstruction, refusal, primary/substitute failure, actual lawful protective route or NONE EXISTS if established, outstanding risk and missed limits; 3.C.8).
- Rollback or re-entry: UNKNOWN (if confirmed, independent review of rollback and authorization; no restart except re-entry).
- Diagnostic response: UNKNOWN (what response or actual change is evidenced; no response alone proves nothing).
- Final disposition: UNKNOWN (required consequence versus observed state, outstanding steps and deadlines, independent review or remedy route; do not infer safe transfer, actual cessation or a factual violation from the absence of verification).
- Sources: UNKNOWN (safe public references only).

An additional version of this record preserves the earlier version and states what changed and why. Record actual facts separately from allegations, proposed actions and outcomes. An independent receiver maintains the privacy-safe public record required by 7.5. A report count, aggregate alert or correspondence window never replaces 3.C.2 or 3.C.3. No real trigger records are accepted by this project yet.
