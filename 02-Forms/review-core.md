# BPF AI Record Review Bundle

*Review bundle v1.0.2 · 2026-12-26 · Published for independent review · Not adopted · For registration cards and Power Evaluations {{SPLIT_VERSION}}, and combined records (reference: {{FORM_VERSION}}), and optional Stop Trigger Records · Contains: Core Requirements {{CORE_VERSION}}*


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
- Review bundle: {{BUNDLE_VERSION}}, {{BUNDLE_DATE}}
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

# APPENDIX A — Core Requirements {{CORE_VERSION}}
*Reference for judging the record's findings (K) and what counts as a limit on a power (L). Rule numbers like 3.A.5 refer to this text. It is not a source of facts about any institution.*

{{CORE}}

---

# APPENDIX — Stop Trigger Record

{{TRIGGER}}
