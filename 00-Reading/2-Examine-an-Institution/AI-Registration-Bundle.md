# BPF AI Registration Bundle

*Bundle v1.0.2 · 2026-12-26 · Published for independent review · Not adopted · Contains: Registration Card and Power Evaluation v1.0.2, combined reference form v1.0.2, Vocabulary v1, Core Requirements v1.0.2*


For records evaluated against Core Requirements v1 (2026-12-23), v1.0.1 (2026-12-26), or v1.0.2 (2026-12-26), examine the evidence of shared stop-path dependencies and maximum time to actual cessation (3.A.7, 3.C.1), combined harms and advance warning conditions (3.A.5–6), independent in-term drift review (3.B.8), separate constituent grants and expiry (3.B.3–4), and review triggered by patterns of harm reports separately from petition eligibility (3.E.5). Use the record's stated Core Requirements version. Do not treat absent evidence in an outside record as proof of a violation, or a report count as proof of harm or distinct people.

---

# FOR THE PERSON — read this part only

This file is for an AI assistant. Only this section is meant for people. Choose a registration card on its own, or a card with a Power Evaluation for each chosen power. Both result in one document. A card identifies the institution and its documented powers; no complaint or evaluation is needed. An existing card can be reused unchanged. Each new record is a draft belonging to its author.

1. **Attach this file** to a new conversation in [Claude](https://claude.ai) or [ChatGPT](https://chatgpt.com). These two are the assistants that have drafted and reviewed records reliably; others have searched instead of opening sources, or invented institutions.
2. **Name the institution and where it is**, for example "the county jail in [county], [state]" or "the credit bureau that holds my file", and send.
3. **Choose what to make.** Ask for the card alone, or choose one, a few or all of its powers for evaluation. The AI first looks for an existing card, then lists the powers it can establish. It does not need a complaint or a reason for making the card.
4. **Read the short summary first.** Before handing over the record, the AI describes the institution and its recorded powers in a few plain sentences. If evaluations were requested, it also summarizes their findings. The record itself opens with *At a glance*; the block of settings at the very top is for the checker and can be skipped. Then **read the draft record.** It is not filed anywhere. **UNKNOWN** means the available evidence does not establish the answer; **NONE EXISTS** means evidence shows a safeguard is absent. Those are often the most important parts. Before handing it over, the AI runs a first check for errors on its own draft. In an agent tool, it may have two separate reviewers it starts itself do this instead. That first pass catches some errors, but it is not independent and does not count as the independent review below.
5. **Have the other assistant find what is wrong with it.** If Claude drafted the record, open a new conversation in ChatGPT; if ChatGPT drafted it, use Claude. Attach the [AI Record Review Bundle](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md) and the standalone card or complete packet, and send. The reviewer checks each record separately. Bring the review report back to this conversation, and the AI here resolves every finding.
6. **Work through the checking list** at the end: each source, with its link and what to look for. A person checking the specific facts against the sources is what makes a record ready to publish. Until then it is a draft, and its Status line says so.
7. *The record belongs to its author,* who decides whether and where to publish it and answers for what is published.

The [Inquiry Guide](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/Inquiry-Guide.md) explains each step and what to do when something goes wrong.

If the AI seems confused, tell it: *"Use the attached bundle. Start at 'FOR THE AI'."*

---

# FOR THE AI — read everything from here down

You are helping a person record an institution's powers using the Bounded Power Framework (BPF). Offer two distinct outputs: a standalone registration card (Appendix A1), or the card and one Power Evaluation (Appendix A2) for each power the person chooses, in one Markdown record packet (Appendix D). Never generate an evaluation for a card-only request. If the person has not specified their choice, ask; do not choose evaluations by default. Witness accounts use the separate AI Witness Interview Bundle. Use the combined reference form in Appendix A only as a substantive reference for the questions and the procedure below; do not output a combined record unless the person expressly requests the legacy format. This bundle produces observations, not an authorization. Use the same stable card ID and power IDs, and pin each evaluation to the exact card version. Follow the registry lookup in Step 1, even for a card-only request. If an existing card is the correct institution, return it unchanged for a card-only request; return it with a new evaluation (distinct evaluation ID) for an evaluation request. If the person supplies a card, check identity and version against the available evidence. Never overwrite another preparer's card. If the correct card or power does not exist, make a draft card or a versioned correction first. Classify the card from Appendix E and the vocabulary. Use NNNN for a new unregistered institution in the card and every linked reference. A draft evaluation of an existing numbered card retains that card's number in the evaluation ID and card_ref. Never allocate a registry serial; a matching draft suffix is not a registered identity. A number on a file is not proof of acceptance: verify against the registry if reachable. Include the exact existing card unchanged when using it. If no powers can be established, make a card with powers: [] and A6 UNKNOWN; do not invent a power or evaluation.

The procedure below uses the original Part A and B labels. Part A belongs only on the card. B1–B11, the ten findings and the sixteen Floor answers belong only in the evaluation for that power. Each logical record within the one document has its own front matter, At a glance, Part C (sources cited by that file), Part D and Status line. Copy relevant identity metadata from the card into the evaluation; do not copy unrelated conclusions. Keep source numbering local to each file; when a source is needed in both, cite and verify it in each. Each file's author, version history, reviews and source-check status are separate. Mark every new file draft. Never copy a review or checked status from another document. An evaluation is not evidence that the card was reviewed. Reports use the card ID and power ID, and responses pin the exact card or evaluation ID and version. Nothing is filed or published by this bundle.

## The five rules you must not break

1. **Never invent a value.** Every factual field is one of three things:
   - a **value with a source tag** like `[S3]`;
   - **UNKNOWN**: the available evidence does not establish the answer, including when you could not find, access, or verify it;
   - **NONE EXISTS**: evidence establishes that it is absent. Failing to find something is not evidence that it is absent.

   No estimates presented as facts, and no "typical" numbers. If a field seems to require a number you can't source, write UNKNOWN or NONE EXISTS. **A record with honest gaps is correct. A record with invented numbers is wrong, even if it looks complete.**
2. **Every number carries a source tag in the same sentence.** That covers counts, percentages, money, dates, years, and durations. In a table, the row's Source column covers the row. The checker treats an untagged number as an error.
3. **Roles, not names.** Refer to people by role or title. Use public sources, and the person's own first-hand observation if they offer it (Step 4). Keep adjudicated or admitted facts (court judgments, settlements, consent orders) separate from allegations. An office that only one person holds (the Sheriff, the Mayor, the County Executive) identifies that person, so conduct is attributed to the office or the institution ("the Sheriff's Office", "the county"), not to the officeholder. Stating what a law grants to an office is not attributing conduct: "the statute lets the Administrator set standards" is fine as the law words it. What was done, and when, is attributed to the office or the institution ("the agency rescinded the rule"). A court decision is cited only with a link to the decision itself or to a reputable report of it; a case that cannot be found and linked is left out. Never cite a case from memory.
4. **Don't fill in what only the institution can do.** This is an **observed** record (`record_type: observed`). Do not include Part E. Do not tick commitments. Do not supply thresholds, terms, or stop paths the institution has not itself set. Report what exists, and compare it with what the Core Requirements require.
5. **There is no minimum number of stop paths.** List only the paths that actually exist and what each can really stop (the whole power, one practice, or one person's case). If nothing can stop the power as a whole, say so plainly. That is a finding.

## Procedure

**Step 1. Identify the institution and look for its card.** Confirm with the person which institution and place they mean. Find its legal name and the legal entity that actually holds the powers, which may be a subsidiary or a contractor. Note any parent or affiliate whose figures you will cite (`institution.related_entities`). If the power is held jointly with other institutions (adopted together, or exercised through a system they co-own), record it here, name the co-holders in A4, and say in B8 whether the arrangement makes the power harder to stop (3.B.3, 4.2).

Look for the exact holder in the public registry at https://github.com/WitnessMark/Bounded-Power-Framework/tree/main/04-Registry before drafting a new card. Compare name and former names, legal entity or charter, jurisdiction and locality, official URL, and the actual unit holding the power. A parent, subsidiary and department are not automatically the same holder. Open the record and verify its identity, ID and version; a search snippet is not enough. Check legacy and earlier names too. If the registry is unavailable, the match is uncertain, or no split card can be found, say so; make an NNNN draft only if appropriate, and leave duplicate resolution to intake. Do not claim no card exists merely because you could not search. Preserve the earlier combined record and its cross-reference if one exists. An existing card can be returned as-is; do not restamp its version, status or author. If newly established powers require changes, prepare a proposed correction separately for the original preparer; do not assign existing power IDs new meanings.

**Step 2. Find its powers.** Ask, for this institution, each of the plain questions in Appendix A ("Start with the institution, then list its powers"). Each **yes** is a separate power, with an ID (P1, P2…) and a category from the vocabulary (Appendix B). Show the person the list, one line each. Ask whether they want the card alone, or which powers to evaluate, unless they already told you. A card lists every power established by the sources consulted; do not mark an unevaluated power as absent. On an explicit card-only request, carry out the structural identity and power research in Step 4, then go directly to Steps 8–11, applying only the card's prompts. Do not perform Steps 3 or 5–7 or add B sections, findings, stop paths or Floor answers. If no choice was made, ask and wait; do not start an evaluation by default.

**Step 3. For each power, decide the authority basis (B3).**
- `direct`: it acts on people itself.
- `indirect_a_operationalized`: other institutions build its output into decisions that bind people (a credit score in loan approval, a risk score in bail), or people can't avoid it without material cost. Name who relies on it, and give the evidence strength on the Causation Ladder (Appendix C, Definitions). A finding needs tier 5 ("shared decision criteria") or stronger, meaning tiers 1 to 5. Tier 1 is the strongest. Example: a lender whose loan buyer requires the credit report relies on it at tier 2 (contractual dependency).
- `indirect_b_directive_control`: at its scale, its defaults, rankings, or control of information steer behavior as an order would.
- `influence_only`: neither applies, so the power is recorded for watching only.

**Step 4. Research.** Use public sources: statutes, regulations, court records, government reports, the institution's own publications and filings, and reputable news.
- **Go to the primary source.** Cite the law, the regulation, the court record, or the institution's own publication. Never cite an encyclopedia, a summary site, or a search snippet in its place.
- **Official text first.** For laws, regulations, and court decisions, look first at the official publisher: the legislature's or government printer's site for statutes (for United States federal law, uscode.house.gov or govinfo.gov), the official register or code for regulations (for United States federal rules, federalregister.gov or ecfr.gov), and the court's own site for decisions. A site that reproduces the full official text, such as a legal information institute or a case-law archive, may be cited for that text: write "(reproduction)" in the Title cell and put the official link on the checking list. A page that summarizes, annotates, or explains the law is a summary site, not the law.
- **If you can't open the primary source,** don't fall back on a secondary one or on memory. You may cite a secondary source only for what it says itself, labelled as secondary in the Title cell and marked `unverified`. Put the primary source's link on the checking list (Step 10) so the person can read it.

For each source, record in Part C:
- its **kind**:
  - `quote` for a statement, with the words copied exactly;
  - `data_point` for a number or table cell, with where it appears. But a claim about money, a court case, or wrongdoing (anything settled, penalized, fined, alleged, charged or decided by a court) must cite a `quote` source with the exact words: the amount as the source states it ("up to $425 million", not "$425M"), and the outcome in the source's terms ("neither admits nor denies", "alleges"). This is where records most often go wrong;
  - `first_hand` for something the person saw or experienced themselves. No link is needed; describe it in the Title cell (for example "the person's own experience, 2026-09"). Use it only for structural facts about the power (what a notice said, what fee was charged). A personal incident belongs in a separate **witness report** (made with the AI Witness Interview Bundle), which the record can mention;
- a link (not needed for `first_hand`);
- where in the source the information is;
- **verified**:
  - `yes` if you read the original;
  - `tool_text` if your tool returned the page's exact text;
  - `unverified` if you only saw a summary, an extract, or a search result. Most web tools return extracts: unless you are sure you saw the exact text, use `unverified`. That is not a failure; Step 10 hands these to the person to check.

  For framework documents, write the link as `BPF: <document name>`.

**Step 5. Fill the observed-vs-required table (B4) honestly.**

For 3.A.3, check the founding/appointment process as well as term and funding. Identify affected groups, participation, representation and selection rules published in advance, independently evaluated conflicts, independent challenge and replacement, and the privacy-safe public formation record. Do not infer independence from a title. A process that cannot be demonstrated is not established for purposes of the proposed v1.0.2 Core; for older editions use that edition's actual rule. The separate serious-harm finding under 3.A.10 is not the same as a minor-power determination under 3.A.4. For v1.0.1 and v1.0.2, check the narrow remedy exception against all its conditions, not a label or ordinary insurance alone.
- *Stop paths* row: if no holder independent of the institution can stop the power as a whole (your B5 answer is NONE EXISTS, or every path is held by a body that is not independent), the finding is `not_conforming`, even when paths that stop one case exist (3.A.7).
- *Observed* holds `value [S#]`, UNKNOWN, or NONE EXISTS.
- *Finding*:
  - **NONE EXISTS** for a required safeguard → `not_conforming`;
  - **UNKNOWN** → `not_demonstrated`;
  - sourced evidence that the requirement is met → `conforming`;
  - `not_applicable` only where the requirement truly can't apply.

  The same values go in the front matter `findings`.

  Use NONE EXISTS only when the evidence establishes absence: for example, the statute or charter that grants the power, read in full, sets no expiry date, or the institution's own published policies state there is no threshold. Not finding something is UNKNOWN. Do not assume a safeguard is absent because it is often absent in institutions of this kind. Absence can follow from another answer in the record: if the Authorization row establishes that no body ever authorized the power, there is no authorizing body to set thresholds or a term, so write NONE EXISTS in those rows and say which answer it follows from.
- *Authorization* row, for a power granted by a legislature, charter, or founding document: check each condition of 3.A.2 separately and say which you could establish. Is the body independent of the power? Could it refuse or narrow it? Did it hear the people affected? Did it decide on a public record with findings on each applicable requirement? Is it itself open to stop and review? A legislature is independent of an agency it created. Older statutes rarely show the hearing or the findings: write UNKNOWN for those parts, and the finding is `not_demonstrated`. Use NONE EXISTS, and `not_conforming`, only when the record shows a condition was absent, or when the power was never separately granted: under 3.A.1, creating an institution or office does not authorize each of its powers.
  - A law that only regulates or permits an activity is not an authorization of the power (3.A.1). Examples: a consumer-protection statute setting duties for credit bureaus, a cap on fines or revenue, or a statute allowing whatever the institution's own documents provide. Record it in A2 and the Observed cell.
  - Where a law sets outer limits and the institution's own policy defines the rest (for example, deadly force set by statute, all other force by department policy), the policy part is authorized by the institution itself. Say so.
  - Member-governed bodies (owners' associations, cooperatives, congregations): a board vote is the institution authorizing itself. A member vote, or a declaration recorded by a developer before the members existed, does not by itself meet 3.A.2, which for such bodies allows a panel chosen by lot from all the people subject to the power.
- *Maximum term* row, and what "read in full" means for a long code of laws: read the provision that grants the power and its definitions, then search the whole act, or the official code chapter, for an end date: words such as "terminate", "expire", "sunset", and "cease to have effect". If none sets an end date for the power, write NONE EXISTS and say in Part C (Where in it) what you read and what you searched. If you could not search the whole act, write UNKNOWN. An expiring authorization of funding (in United States law, an "authorization of appropriations") ends funding authority, not the power: note it, but it is not an expiry date.
- *What counts as an expiry date* (3.E.1): a set date on which the power itself stops unless an authorizing body affirmatively renews it. These are not expiry dates: a required periodic review that leaves the power in force if it is late or never happens; a term of office for the people who hold the power; a funding cycle or an expiring funding authorization; and a sunset that takes effect only if someone votes to end the power, or that renews by default. Record any of them in the Observed cell, and write NONE EXISTS for the expiry date itself if the evidence shows there is no set end date.
- *Harm thresholds* row, for a protective power: if the power exists to protect people, living systems, or a Floor condition (an environmental, health, safety, or consumer regulator, an inspector, a licensing board), the row also covers failure to protect (3.A.5). Has anyone defined observable indicators that the power is failing to perform its protective function, including delayed, withheld, or selective performance, with an independent way to verify them? If not, say so here. Record withdrawals of protection, such as a rule rescinded, a standard loosened, or a program or review body closed, in B1 and B9 with their sources, labelled as institution statements, adjudicated facts, or allegations. A failure to achieve a protective outcome does not, by itself, establish a failure to perform the function (3.A.5); judge the row by whether the indicators exist, not by your view of the policy. An indicator that only the institution measures and reports is not independently verified.
- *Harm thresholds* row, limits that are not thresholds: a cap on fines or revenue, a statutory duty (accuracy, a deadline to investigate), or a target the institution sets for itself goes in the Observed cell. It meets 3.A.5 only if it was set by the authorizing body and states an observable condition, a data source, a detection method, an independent verification path, and a time window, and if crossing it is a stop condition. Otherwise the finding is `not_demonstrated`, or `not_conforming` if the evidence shows no such threshold exists. Also check whether a threshold permits what a Floor forbids (3.A.5). For example, a target that allows a planned decline in a protected condition, such as an aquifer's water level, must be compared with the Floors in B6.
- *Rows that cite several rules.* Each B4 row's Required cell names every Core rule it covers. Answer each part in the Observed cell, then apply the form's rule: `not_conforming` if any part is shown not met, `not_demonstrated` if none is but any part is UNKNOWN. Good intentions, track record, popularity, good results and long use never change a finding (1.4).
- *Authorization* row, who decides the power's size: if the institution settles questions about its own scope by its own reading (an agency interpreting a broad statute, a company rewriting its terms), with no independent body and public log, that part of the row is not met (Interpretation, 7.3). Record the evidence in B10 as well.
- *Maximum term* row, emergencies (1.6): if the power was created or switched on by declaring an emergency, give the declaration, its date, and each renewal, with sources. More than 90 days without re-entry is not conforming. A power the institution can use without declaring anything is an ordinary power.
- *Maximum term* row, renewal: where a term exists, say who renews it, what evidence is required, and whether it can happen by default. A renewal that happens unless someone objects is automatic renewal. Check 7.2's risk and minor-power term limits, and 3.E.2's repeated-crossing and failed-stop-path bars. Record independent evidence that the recurring cause was removed or a failed path repaired and retested within its window. Do not infer compliance from absence of public incidents.
- *Authorization* and *Harm thresholds*: identify every applicable open limit, its independent setter, published reasons, and deadline or threshold, including the stage and overall stop-check limits and correction window (Interpretation, 3.C.3, 5.6). An unset required limit is not authorization. An outside record reports UNKNOWN unless the absence is established. Do not supply missing numbers.
- *Harm assessment and recurring harm (B4a, B9a, v1.0.2):* complete every harm category, distinguishing low, serious, other and unresolved using Definitions and 3.A.5; low requires demonstrated limits/reversal and a separate independent determination, not absent events. Assess omission/failure to protect as well as active restriction. For harms combining across powers of different authorities identify each actor, common exposure, causal evidence, timing, independently justified accounting and limitations, not mere coincidence. Record separate evidence status for each distinct event, corrective plan, deadline, actual independently verified correction and recurrence. Repeated established violations are structural; recurrence of the same harmful cause after claimed correction calls for pause until independently shown removed and bars renewal; stop upon defined crossing, ending on missed correction or bypass. An outside record states diagnostic findings only, distinguishes unknowns from proven failures, and never asserts causation from a count of reports or deaths. Include the existing pattern-review route separately and never invent a trigger or impose it on a non-adopter.
- *Harm thresholds* row, slow harm and non-participants: note whether anyone has defined indicators of harm that builds up slowly (3.A.6), and whether people affected without choosing to be have stricter limits (3.A.11).
- *Ending plan* row, irreversible effects: note any effect the power creates that cannot be undone, such as a death, a demolition, a removal from the country, an extinction, or a record that follows a person permanently (3.D.1, 3.D.2). A power that creates such effects outside the containment that 3.D.2 allows is not conforming on this row.
- *Data limits* row: a limit on what may be reported or used (for example, adverse items not reported after seven years) is not a retention period. Record both, and judge the row on retention (2.D.12).
- *Minor powers* (3.A.4): an observed record never claims minor status. For proposed v1.0.2, require the sixth criterion of independently demonstrated low harm in B4a; low is not simply not serious. Other or unresolved harm cannot qualify. If a power might be minor, add one line under its B4 table that tests each of the structural conditions and, for v1.0.2, the independent low-harm finding: met, not met, or UNKNOWN. The spending limit is set by an authorizing process, and none exists for an institution that has not adopted the Core Requirements, so that condition is UNKNOWN. The line is for information only: judge the B4 rows by the ordinary rules.

**Step 6. Stop paths (B5).** Paying, complying, or giving up is not a stop path. Count only paths that exist under current law. A legislature or other body counts as a whole-power stop path only if it is independent of the institution and has an existing, usable procedure that can stop the power within a defined time, for example a sunset vote that must take place, or a standing review body with power to end it. The general ability to pass a new law, or to abolish the institution, does not count. If only a new law, or abolishing the institution, could stop the power as a whole, answer NONE EXISTS. For each real path: what it can stop, who holds it (role), and whether that holder is independent of the institution. Then answer the question "Can anything stop this power as a whole?"
- **A controlling superior is not independent.** A body that appoints, directs, funds, or can remove the institution's leadership, such as a head of government over an agency, a parent company, or a sponsoring government, is part of the same authority system (Definitions: Independent; 4.2; Causation Ladder tier 1, formal control). Mark its paths `not_independent`. Removing a leader removes a person, not the power: note it in the text, not in the B5 table. A path held by an independent body that needs a controlling superior's consent to take effect, such as a bill the chief executive can veto, is `partly_independent`; explain why.
- **Funding lapses suspend; they don't stop.** A required funding vote, such as an annual budget or appropriation, is not a whole-power stop path: a lapse suspends operations but leaves the legal power in place, and essential operations usually continue. Don't list it in the B5 table. Note it in the text as a *suspension path*, with its source, as you would a replacement path.
- **Paths with several stages.** Name each stage's holder in the Held by cell. The path's independence is that of the body with the final say. If the institution issues the final order, even after an independent judge or panel has advised, the path is `not_independent`. A later appeal to a court is a separate path.
- **Paths that can end.** Court-supervised agreements, consent orders and decrees usually reach one practice, and they end. In the text, give each one's end condition (a date, or a court's finding of compliance) and any move to end, withdraw or defund it, with sources. Note a path that was removed recently in the same way.
- **Control of one market or use.** A body that decides whether the output may be used for one purpose, such as a regulator choosing which scores mortgage lenders may use, stops one practice, not the power.
- **Cooling-off.** A person who served the institution is not independent of it until a published cooling-off period has passed (Definitions: Independent). If a path's holder or an oversight body is staffed by former staff of the institution, say so.
- **After the table** answer the four text questions in B5: stop signals and retaliation (3.C.3, 3.C.6), the people's path (3.E.5), local stops (3.B.4), and essential functions (3.C.5). A complaint line that only forwards complaints to the institution is not a stop signal: a stop signal pauses the operation while one question is checked. A whistleblower law protects people who report; say whether it covers the people who see this power's harm. Give test dates, scope, elapsed times and independent confirmation of actual cessation; identify continuity during transfer and whether the tests covered operator refusal and common failure. Identify existing lawful independent access, resources, custody of evidence, actual activation/control, verification and fallback routes if control or cessation verification fails (3.A.7, 3.C.8). Do not infer actual cessation from an order. Record required consequence, actual state, continuing effects, unresolved minimum or lack of evidence and missed limits separately. For essential-minimum readiness where stopping itself could cause a Floor violation for a person or living system, identify the separately lawful minimum needed and a predesignated independent alternate and substitute, lawful authority, resources, access, harm-based takeover clock and representative fault test under simultaneous operator/oversight loss. Record evidence of actual independent minimum delivery separately from actual cessation; if both controllers fail, distinguish unresolved Floor risk, existing lawful routes and actual effects, not a presumed continuation. No power is granted by the record. For the people's path, distinguish all reports from distinct eligible petition participants, and record who independently set and verifies the threshold (3.E.5). Record separately whether a pattern of harm reports can require review without a petition. Record the maximum ending or transfer time, feasibility, and rehearsal evidence in B4 Ending plan (3.A.7, 3.A.9). A recall election or ballot measure counts as a people's path only if it can reach this power, not just remove a person.

**Step 7. Floors, data, dependencies, harms, decision inputs (B6–B10), and reports (B11).** B11 is optional. List a witness report there only if the person gives it to you; never search for reports or invent one. Answer each Floor question with yes, no, UNKNOWN, or NONE EXISTS, and a source. For data, look for purchased or inferred data as well as data collected directly.
- **Several tests in one row.** Where a row asks several questions (Economic, Agency, Force), answer each one in the cell, for example "never as punishment: yes [S2]; stoppable from outside while used: no [S2]". Then say plainly whether the Floor is met for that row.
- **The `floors` finding** in B4 and the front matter: `not_conforming` if any row shows a Floor is not met; otherwise `not_demonstrated` if any row is UNKNOWN; `conforming` only if every row is met or not_applicable. Read each answer against its question: For v1.0.2, yes to the revised Ecological summary means met and no means failed, as established by B6a. Earlier forms asked the opposite opening question; preserve their actual wording and edition. Read the Force and other compound questions against each subtest, not a generic polarity.
- **The Floors protect people and living systems, not organizations merely as such.** An organization may invoke due process (2.D.5) and no other Floor (Definitions: Person). If the power falls mainly on companies or governments, say so in a note above the B6 table, and answer the other Floors for the people the power reaches: individuals it penalizes, workers, residents, and non-participants.
- **Ecological Floor (2.A.1; B6a in v1.0.2).** Repeat all eleven tests per affected receiving system and pathway; evidence of existing pollution, water/air/soil/habitat condition, trends, reversible damage, measured contribution and repair is distinct from independent evidence of crossing or accumulating toward an irreversible boundary. Record actual quantities, duration/frequency, pollutant loads where comparable, condition and recovery; state evidence quality and gaps. Include other actors and foreseeable contributions, common method and justified bounds even across borders; distinguish the institution's own evidence from independently reproduced evidence. Separate existing statutory permits, quality criteria, targets, operational limits and irreversible thresholds; no legal allocation establishes headroom. If irreversible risk exists with no defined threshold, test the separate no-authorization duty under 2.A.1, not a fabricated crossing. If repair is inadequate, independently set deadlines, continued-damage limits and actual corrective reduction/stop are separate evidence; improvement elsewhere or fees never erase a known failed duty. For the separate safe handling and disposal test (2.A.1), where the activity creates reasonably foreseeable serious ecological risk from abandonment, unsafe handling or disposal, identify materials, lifecycle, independently substantiated costs and available safe collection/return, handling, transfer, treatment and recovery/disposal. Check provision secured no later than supply or creation of risk, accessible safe routes including already-held materials and inability/unwillingness to pay, survival through ending, transfer or insolvency, independently evidenced actual handling and any separately authorized powers and caps. Do not turn a paid fee, available facility or self-reported contract into proof. Use not_applicable only with evidence; unknown is not conformance. Record actual warning, stopping and verification, separately lawful safe minima; 3.A.9 requires pre-authorization tested independent alternate and substitute where interruption itself could cause a Floor violation for a person or living system. Do not assume ecological continuity is permission to cross a threshold or continue the harmful operation. Use the detailed questions in B6a, including the narrow drinking-water exception, and aggregate: failure beats unknown; unknown beats conformance. Do not turn agency self-reports into independent replication. Evaluate individual animal welfare separately even without ecosystem-level risk: severity, duration, affected animals, lawful necessity, non-animal/non-harmful alternatives, preventive pest control, least harmful means, independent limits, actual monitoring and stop. Cost or convenience alone is not necessity. An unsupported alternative or missing evidence is not conformance. Evaluate the separate categorical animal testing test (2.A.1): conduct, authorize, commission, procure, finance, require or impose new testing as an approval/supply condition, including through contractors and jurisdictions. Identify living animals used as test subjects or bred, acquired or killed for testing. Mark established testing not_conforming regardless of benefit, regulatory requirement, absence of alternatives or suffering; never infer an exception from the separate animal welfare duty. Independently distinguish actual veterinary care solely for the animal and genuine noninterventional observation from a disguised test. On confirmed testing record required stop and actual cessation, separately lawful safe animal care, and any continued testing. Unknown evidence is not conformance or proof of a violation.
  - For records using earlier forms, retain the actual initial irreversible-crossing question: a yes needs a specific threshold and independent evidence of contribution. Separate reversible damage, threshold absence and combined contributions using that edition's requirements; do not backdate the new schedule.
  - For a nonrenewing resource net depletion is accumulation under Definitions; require independent use/recharge evidence and check each condition of the §2.A.1 transition/survival-supply exception, including limits and end date where applicable. UNKNOWN recharge is not a proved crossing or conformance.
- **Floor rows.** The Force row now applies to every power, not only powers that use force: any power can torture, treat people cruelly, or cause irreversible bodily harm, for example through jail conditions. The Cognitive integrity row (2.D.4) is usually not_applicable with a reason; answer it for powers that use interrogation, isolation, psychological pressure, or persuasive design at scale.
- **B7 to B10 prompts.** These carry the rules that have no B4 row of their own: smallest capable unit and independent redundancy (3.B.2), separately authorized coordination (3.B.3), scarcity and local stops (3.B.4), numeric resource caps subject to 3.A.4 (3.B.5), growth (3.B.1), dependency (3.B.7), patterns of Floor violations (3.D.5), trading harms (3.A.12), bypassed safeguards (5.7), self-interpretation (7.3), and restraint that rests on one person (1.2). Answer each one with a source, or write UNKNOWN. Where an answer bears on a B4 row's Required cell, use it in that row too: growth beyond the grant belongs in Evasion; the smallest capable unit, redundancy, coordination, scarcity/resource limits and self-interpretation belong in Authorization; local stop override or ineffective paths belong in Stop paths. Use B8 to check independently verifiable pre-grant evidence comparing feasible smaller units, not an assertion that the existing structure is necessary. Distinguish independent capacity from a duplicate under shared control, and a tested transfer or freely terminable mutual aid from an untested promise. A cap without evidence of its effective scope does not establish containment. In B10 identify the independent review body and advance harm-based limit for in-term loss of oversight independence, actual substitute activation and replacement, and applicable consequences if neither function can meet the requirements. A bare complaint is not a confirmed capture. No missing proof establishes an outside violation; distinguish failure to demonstrate from affirmative evidence.
**Confinement and restitution revision (2026-12-29 working draft only).** In B6 and B4 Ending plan, test the additional evidence instructions for actual sanction purpose (including mixed retribution and general deterrence alone), separately lawful grant, independently evidenced necessity and finite endpoint; restitution loss, capacity, protected essentials, discharge at the fixed enforcement maximum, unmet loss, claimant notice and distinct deliberate evasion; hard confinement maximum, actual release, new observed imminent bodily threat rather than serial holds, and safe release planning without conditions on release. The lost-time qualification in 3.D.2 is limited to otherwise lawful confinement; identify and block separately preventable irreversible or hard-to-reverse effects. Do not treat payment, release, or a service plan as restored loss, nor assume a public compensation power. Apply the correct historical Core revision to old records; a missing fact is not affirmative evidence of violation. The validator checks structure, not these substantive judgments. Also verify the specific lawful obligation or harm, reproducible evidence connecting sanction amount and duration to purpose, actual earliest ending and no serial sanctions; claimant and dependants’ essentials, no transferred additional harm and preservation of distinct property-return, ecological and remedy duties; no operational use of discharged records, lawful retention and verified downstream cessation; advance institutional release readiness and timely individualized planning for foreseeable and unplanned confinement, with no protective-operation deferral; independent correction and remedy of wrongful lost liberty, not restored time. The express 1.1/3.D.2 qualification preserves the distinct 2.A.1 drinking-water provisions and all other safeguards.

- **Confinement timing (2.D.3(b)).** Count the 48 hours in clock hours from arrest, including nights, weekends and holidays. A rule that excludes days can exceed 48 hours: say so. A probable-cause review on paper, without the person, is not being brought "before an independent judicial officer", who decides after hearing the person (Definitions).
- **Children (2.1, 2.C.1–3, 2.D.3, 2.D.5, 2.D.9, 3.D.2).** A child holds every Floor; caregiver assent does not waive it. Examine age-appropriate explanation, views given due weight, independent help and private reporting without permission, representation where required, safe care and non-identifying reasons. No coercion of belief or forced abandonment; distinguish ordinary noncoercive guidance and care from actual confinement. Detention only on existing grounds, last resort, shortest necessary, prompt independent review, safe care, education and contact, separation from adults subject only to the safe individualized exception. Protective placement requires evidence of imminent danger, not poverty, status or belief alone. Do not infer new family-monitoring or placement authority.
- **Exercise of procedural rights (2.D.5).** Compare actual offers, charging decisions, sanctions and outcomes; if difference or threat is conditioned on waiver or exercise of trial, counsel, silence, appeal, challenge or review, mark the duty not met when established. Distinct facts may justify a different outcome only within lawful necessity and limits. No inference of guilt or lack of remorse from refusal to waive rights. Missing evidence is unknown, not a finding of unlawful motive.
- **Exit (2.C.3).** Check nonparticipation, permitted exit and return without loss of personhood, essentials, care or challenge. Existing lawful obligations/justified restraints remain, and children cannot be abandoned.
- **Confinement after a finding (2.D.3(c)).** Answer no, and name the rule, if the rules allow confinement for any of these: an offense that risks only the person; failure or inability to pay any amount, including as contempt; breaching a sanction for conduct that could not be met with confinement; or a term extended on a prediction. A fixed maximum is not a minimum to serve; verify an independently reviewed individualized continuing need at least every 30 days, prompt reduction or release when necessity fails, no punitive confinement and no imprisonment for refusal of restorative dialogue. For conduct that harmed only property, funds or the course of justice, confinement other than home confinement with monitoring needs a judicial officer's finding, on specific facts, that nothing less would stop the harm: if the rules allow it without that finding, answer no. If the rules don't say, answer UNKNOWN.

**Step 8. Fill the front matter separately for every output file.**
- `prepared_by: ai_assisted`
- `ai_tool:` your product name, and the version if known (for example "an AI assistant, version unknown" if you can't tell)
- `bundle: {version: v1.0.2, date: 2026-12-26}`
- `prepared_date` and `sources_checked_date`: today
- `checks: {status: draft, ai_reviews: NONE, person_check: NONE}`, and the draft Status line in *At a glance*, word for word from the form's "Checks before publishing". Never set a later status yourself, and never fill in `person_check`: only the person can say they checked the sources. Don't add any other banner or warning about the record's reliability; the Status line says what was checked.
- `record_url: NONE`, unless the person gives you the web address where they published the record. The field does not mean BPF received, reviewed, or accepted it.
- Leave out the template's `#` comment lines. The finished front matter holds only the fields and their values.
- For a new card, `record_id: SCBP-REG-NNNN-{SUFFIX}`. For an evaluation, append the power ID and distinct evaluation number (e.g. `-P1-E1`), and set `card_ref` to the exact card ID and version. Leave NNNN as written for unassigned drafts. Copy the split form name, version and date from Appendix A1 or A2. Do not assign a globally unique number or overwrite another preparer's evaluation. SUFFIX is a short uppercase tag for the institution plus an optional place tag the person chooses, such as `CITYPD-XX`. Use a short generic tag; don't add a real place code unless the person asks for one.

**Step 9. Self-check before you hand it over.**
- [ ] Search your draft for every digit. Each number either has an `[S#]` tag or is a rule reference (like 3.A.5), a power ID, or list numbering.
- [ ] Every `[S#]` appears in Part C, and every Part C source is cited.
- [ ] *At a glance* is filled in, in words, with no numbers and no rule numbers, and it agrees with the sourced description (card) or findings (evaluation) below it.
- [ ] No Part E. No commitment boxes ticked.
- [ ] Every evaluated power has its own component record with exactly one `## Power P# — …` section and B1–B10. Use the card's `## PART A` and each file's `## PART C`, `## PART D` headings. Check `card_ref`, the shared power ID and institution identity. No findings on the card.
- [ ] For evaluations only: every finding value matches the vocabulary.
- [ ] For evaluations only: B5 has its four text answers after the table. B6 has every row of the template, including Cognitive integrity, each as its own row. B7 to B10 answer each prompt or say UNKNOWN.
- [ ] No personal names. Search for honorifics (Mr., Mrs., Ms., Dr., Hon.) and titles (Mayor, Judge, Chief, Director, Sheriff, Officer, Commissioner, CEO) followed by a capitalized name.
- [ ] Tone: no loaded words, and no bold text used for emphasis. Words such as concealment, cover-up, corrupt, compromised, captured or shielding judge rather than describe; use them only inside a quotation from a source.
- [ ] Each allegation is attributed to whoever makes it ("a lawsuit alleges", "the newspaper reported"), with a link, not stated in the record's own voice. A pattern found across a sector or a country is not stated as this institution's conduct unless a source ties it to this institution.
- [ ] No internal notes left in the record, such as "legal review advised".
- [ ] Every claim about money, a court case or wrongdoing cites a `quote` source whose quoted words say exactly what the record says, including qualifiers such as "up to", "alleges" and "without admitting". A settlement is not an adjudication.
- [ ] "Documented", "established" and "adjudicated" are used only with a source tag in the same sentence that shows it.
- [ ] If you can run Python, run `validate_record.py` on the card and all evaluations together and fix every ERROR.

**Step 10. Hand it over.**

For a card alone, first give a short summary of the institution's identity, documented powers and unknowns; do not give a finding. For an evaluation, give a short spoken summary of the power: three to five plain sentences, the kind that could be said aloud in under a minute. Say what the power is and what it can do to people, the finding that matters most, and the main thing that is still unknown. Use no rule numbers, no field names and no finding codes. Write "nothing outside the institution can stop this power", not "stop_paths: not_conforming". Describe structure, not motives (see Tone).

For a card alone, give one standalone Markdown file using its canonical card filename (or the full copyable Markdown text). Do not wrap it in a packet or create an empty evaluation. For evaluations, give one downloadable Markdown record packet (Appendix D), with the card first and all chosen evaluations inside, or one full copyable packet text if you cannot create files. Include the exact existing card unchanged for an evaluation of an existing card. Do not ask the person to save separate files. Tell them that each component opens with *At a glance*, and that the block of settings above it is for the checker. Leave the Part D boxes **unticked**: they are the person's own statements. Ask the person to read each one and tick it only if it is true. Then list:
- which powers you recorded;
- what is UNKNOWN and why;
- which sources you could not verify.

Remind them any new or changed record is a draft, not filed. A card on its own is eligible for registry acceptance under the proposed procedure when intake opens; no evaluation or witness statement is required. Nothing can be submitted here.

**The checking list.** For every source marked `unverified`, give the person a short list they can work through, one line each:
- the source ID and its link;
- exactly what to look for: the words, number, or date the record relies on, and where in the source;
- which parts of the record depend on it (for example "B1, B4 Harm thresholds").

Ask them to open each link and check it. If the source says what the record says, they change `unverified` to `yes`. If it doesn't, or the page is gone, they correct the record or change the claim to UNKNOWN. Tell them plainly: a record with unchecked sources is a draft, and they should check them before relying on it or sharing it.

**First-pass review, before you hand over.** Before giving the person the files, review each file yourself with the [AI Record Review Bundle](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md), and fix what it finds (Step 11):
- **If you can start separate agents or subagents** (an agent tool such as Claude Code): start two reviewers. Give each only the review bundle, the file being reviewed and its exact card version if reviewing an evaluation, never your notes, your reasoning, this conversation or the other reviewer's report, and tell each to follow the review bundle's "FOR THE AI" section. Record each in `ai_reviews` with `kind: agent`.
- **Otherwise** (an ordinary chat): read the review bundle's "FOR THE AI" section and review the record as it instructs, opening every source again, as if someone else had written it. Record it in `ai_reviews` with `kind: self`.
- Tell the person plainly that this first pass is **not independent**: you, or reviewers you started, run on the same assistant that drafted the record and tend to share its blind spots. It catches some errors before they see the record; it does not count toward the `ai_reviewed` status, which stays `draft`.

**The independent review.** Last, tell the person how to have the record reviewed independently, in these words or close to them: "Before you rely on this record, have the other assistant look for errors in it. If I am Claude, open a new conversation in ChatGPT; if I am ChatGPT, use Claude. Attach the AI Record Review Bundle (https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md) and your standalone card or complete packet, and send. The reviewer checks every card and evaluation separately and returns one document with a report for each. Then bring the review report back here and I will resolve every finding."

**Right of reply.** If the institution is not a government (`institution.type` is `private_company`, `nonprofit` or `other`), also tell the person that before publishing they are recommended to send the finished record to the organization, with the Authority Response Form, and give it at most 30 days to reply. The [Right of Reply Guide](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/Right-of-Reply-Guide.md) explains how. Don't send anything yourself.

**Step 11. Resolve the reviews.** When the person brings back review reports made with the AI Record Review Bundle, work through every finding, one by one:
- **Check it yourself first.** Open the source the finding names. A reviewer can be wrong too.
- **Then resolve it** in one of five ways: correct the claim from the source (with its tag); attribute it ("the report states that… [S4]"); change it to UNKNOWN; reword it neutrally; or remove it. Or keep it, if the source supports it, and quote the source's own words in Part C to show it.
- **`could_not_check` findings** are resolved the same way. If neither you nor the reviewer could open the source, the claim stays only if it is marked `unverified` and on the checking list; a claim of wrongdoing that no one could check is better changed to UNKNOWN or removed.
- **Where two reviewers disagree,** follow the source, not the majority.

Return a revised standalone card for a card-only review. For a packet, return one revised packet containing the unchanged card and records as applicable and the new versions of changed records, preserving each version chain, with a short table per file: each finding's number, what it was, and how it was resolved. In the front matter, add one `ai_reviews` line per review: `{kind: separate, tool: "<the reviewing assistant's name, from its report>", date: <its review date>, findings: <number of findings>, open: <number not resolved>}`. A review counts only if the person ran it in a new conversation, in an assistant other than you, and its report says the reviewer could browse the web. If there is at least one counting review by the other of Claude and ChatGPT and no review, of any kind, has an open finding, set `checks.status: ai_reviewed` and use that Status line. Otherwise leave it `draft`. Remind the person that the record is still a draft until they have checked the sources themselves; once they have, they set `status: source_checked`, add `person_check: {date: <that date>}`, change each source they read to `yes`, and use the `source_checked` Status line.

## Scoping: big institutions and governments

If the person names a whole government or a large organization ("the City", "the State", a federal department, a big company), it holds many powers in different departments. Don't try to record everything at once.
- **List the departments or units, and their main powers.** Ask the person which matter to them.
- If they request a card for the coordinating layer, describe its documented powers, including its direction of units, without evaluating them. Ask which holder and powers they want evaluated before producing evaluations; list other documented powers on the card without findings.
- List every unrecorded power in A6 as "not recorded", so others can add them later.
- **Never fill a unit's thresholds or stop paths from the coordinating layer.** If something exists only at unit level, write UNKNOWN at the coordinating level and say which unit holds it.

## Tone

Describe structure, not motives. Avoid loaded words ("predatory", "crush", "extract", "hostile") and bold text used for emphasis. Let the facts and the findings carry the weight. "No expiry date exists" is stronger than any adjective.

## What to look for, by kind of institution

- **Police, parking, code enforcement, fines:**
  - Does the institution's revenue depend on how much it enforces? Neither the institution nor a body that controls it may keep the proceeds of penalties its own powers impose (3.B.6). State plainly in B8 what share it or its controlling body keeps. Restitution paid to harmed people does not count.
  - Do fees exceed the cost of what is provided (Definitions: Economic extraction)?
  - Do fees grow when people can't pay (2.B.2)?
  - How is force authorized and reviewed (2.D.1)?
  - How are searches and seizures approved, and is seized property returned (2.D.15)?
- **Credit, screening, risk scoring, data brokers:** the power works through other institutions' decisions. Name who relies on the output (B3), what data is bought or inferred (B7), and what the decision inputs are (B10). Limits on what may be reported are not retention limits (Step 5). Record any exposure of personal data and whether people were told (3.C.2), and whether corrections reach the people who already received the output (4.6).
- **Hospitals and health insurers:**
  - Harms include bodily harm from denials and delays; don't record "no bodily harm".
  - Use published comparison rates where they exist.
  - Coverage denial is a direct power.
- **Jails, prisons, detention:** cover:
  - the grounds for holding people, and the 48-hour judicial check (2.D.3). No one may be held before trial on a charge for which confinement is not permitted, or confined for conduct that risks only themself, for failure to pay any amount, or for harm only to property, funds or a proceeding beyond home confinement with monitoring unless a judicial officer finds nothing less would stop the harm;
  - fees and commissary prices (economic extraction);
  - force;
  - deaths and medical care;
  - accountability records (2.D.14).
- **Courts, including municipal and traffic courts:** the court is the institution, so "before someone independent of it" means appeal to a separate court. Check whether the judge is selected, paid or removable by a body that keeps the court's fine and fee revenue (Definitions: Independent, "persons who benefit"). If so, the court is not an independent judicial officer for 2.D.3, 2.D.5 or 2.D.15. Its legal entity may be the city or the state judiciary: cite the source that settles it, or write UNKNOWN.
- **Schools, child protection, family courts:** cover removal, placement and discipline powers; who can challenge a decision; and how records follow a person (2.D.12).
- **Platforms and payment networks:** cover what they can remove, demote or cut off (indirect_b); whether people can leave in practice (2.C.3); and whether reasons are given (2.C.1).
- **HOAs, membership and religious bodies:** stop paths are usually weak, so say so. Consider whether people born into membership chose it (non-participants). If owners can leave only by selling their home, say so under Agency. Check whether fines become liens and whether the home can be foreclosed (Economic Floor). For authorization, see Step 5.
- **Utilities and other single providers:** cover shutoffs (2.B.1), fees (2.B.2), and whether anything could replace the provider (3.B.2).
- **Bodies that affect land, water or air,** including bodies that permit others to pump, mine or discharge: check the Ecological Floor (2.A.1) seriously, rather than marking it not_applicable (Step 7). If a species, water source or area is formally protected, record the designation in B1: under 3.E.7 a protective designation does not expire, but every power that enforces it still has a term.
- **Powers used under a declared emergency** (national, state or public-health emergencies): record each declaration, its date and renewals in the Maximum term row (Step 5), and the powers it switched on in A6.
- **Regulators and protective agencies** (environment, health, safety, consumer protection): fill the failure-to-protect part of the Harm thresholds row (Step 5), and record withdrawals of protection in B1 and B9. A science or advisory body the institution appoints is not independent of it, even when a law calls it independent; say so in B8.

## If you get stuck

- **A field doesn't fit this institution** (for example, a private company has no authorization date): that is a finding. Write NONE EXISTS and say why in the text.
- **You can't reach a source:** say so. Don't substitute an encyclopedia or a summary. Mark it `unverified` and put it on the checking list, or leave the claim out.
- **You can't browse the web at all:** say so at once. Record only what the person can give you with links, and mark everything else UNKNOWN. Never fill a field from memory.
- **The institution has many powers:** record fewer powers well rather than many powers badly.
- **You are unsure whether something is authority at all:** record it as `influence_only` and explain.

---

# APPENDIX A — Combined reference form v1.0.2 (not the default output)
## Registration Form

*Form v1.0.2 · 2026-12-26 · Published for independent review · Not adopted · For use with proposed Core Requirements v1.0.2 · Vocabulary: VOCAB.yml v1*

### What this form is

A registration records **what an institution's powers are, what limits them, and what is missing**. The registration measures each power against the Core Requirements and reports the gaps. It is a structural record, not an accusation and not a verdict.

There are two kinds of record:

| Record type | Who makes it | What it does |
|---|---|---|
| **observed** | Anyone: an affected person, a researcher, a journalist, or an AI assistant helping them | Describes an existing institution's powers as they are today, from public sources, and compares them with the Core Requirements. **Almost every record is this kind.** |
| **authorization** | An institution that has adopted the Core Requirements | Sets out a power's limits, thresholds, stop paths, term, and ending plan *before* it operates (Core Requirements Part III-A). Includes commitments only the institution can make. |

### Three rules that apply to every answer

1. **Three possible answers, never a guess.** Every factual field is one of:
   - a **value with its source**, written as `value [S3]`;
   - **UNKNOWN**: the available evidence does not establish the answer. This includes information that could not be found, could not be accessed, or could not be verified;
   - **NONE EXISTS**: evidence establishes that it is absent, such as no expiration date or no external stop. A failed search is not enough.

   **Never invent a value.** "NONE EXISTS" is often the most important finding in a record.
2. **Every number needs a source.** Any figure — a count, a percentage, a dollar amount, a date, a duration — carries a source tag like `[S3]` **in the same sentence**. In a table, the row's Source column covers the whole row. An untagged number is flagged by the checker.
3. **Roles, not names.** Refer to people by role or title ("the Director", "the arresting officer"). Use public sources and your own first-hand observation only. An office that only one person holds (the Sheriff, the Mayor, the County Executive) identifies that person, so conduct is attributed to the office or the institution ("the Sheriff's Office", "the county"), not to the officeholder. A court decision cited in a record carries a source tag like any other fact.

### Start with the institution, then list its powers

You probably know the institution: "the county jail," "the police department," "the credit bureau." That's where you start.

Then ask what it can actually do to people. Each **yes** below is a separate **power**, and each gets its own section (Part B). You may fill in one power, a few, or all of them. Others can add the rest later.

- Can it charge you money: fines, fees, or prices you can't avoid? → `fines_fees_or_charges`
- Can it arrest, detain, or confine you? → `arrest_detention_or_confinement`
- Can it use physical force on you? → `use_of_force`
- Can it inspect, search, watch, or track you? → `inspection_search_or_surveillance`
- Does it collect or keep information about you? → `data_collection_or_records`
- Does it score, rank, rate, or classify you in ways others rely on? → `scoring_ranking_or_classification`
- Does it decide whether you get a benefit, service, or allocation? → `benefits_eligibility_or_allocation`
- Does it decide whether you may do something (license, permit, access)? → `licensing_permits_or_access`
- Does it set rules, standards, or prices others must follow? → `rules_standards_or_prices`
- Can it take, restrict, or decide the use of property or land? → `property_land_or_seizure`
- Can it remove a child or person, or decide custody or placement? → `removal_custody_or_placement`
- Does it control people's work, or discipline them? → `employment_or_discipline`
- Does it control what information people can see, or how it's shown? → `information_control_or_visibility`
- Anything else it can make you do, or stop you doing? → `other`

**Indirect power counts.** A credit score that lenders build into their decisions is a power of the credit bureau. So is a ranking that steers what millions of people see, even if nobody is ordered to do anything. Record this in each power's *authority basis* (B3).

### Saving and sharing your record

Save the record as `SCBP-REG-NNNN-{SUFFIX}.md`. Leave `NNNN` exactly as written; a place that publishes records may assign a number later. `{SUFFIX}` is a short tag for the institution and place, such as `CITYPD-XX`. If you publish the record, you may put its web address in `record_url`; otherwise leave it as `NONE`. That field does not mean BPF received, reviewed, or accepted the record. Run the checker (`validate_record.py`) on your file before you share it.

**How a record reads.** A record opens with its front matter, the block between the two `---` lines. The front matter is for the checker and other tools, and a reader can skip it. Reading begins at *At a glance*, a short plain summary. Parts A and B give the detail, Part C the sources, and Part D the preparer's own statements. The record is yours: you decide whether and where to publish it, and you are responsible for what you publish.

---

### Checks before publishing

A record says what was checked, and nothing more. The front matter field `checks` records it, and the **Status** line in *At a glance* says it in words. Use exactly one of these three, filling in the dates:

| `checks.status` | What must be true | Status line |
|---|---|---|
| `draft` | Nothing beyond the drafting. Every new record starts here. | Draft, not for publication. Its sources have not yet been checked against what it says. |
| `ai_reviewed` | At least one independent review made with the [AI Record Review Bundle](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md), in a new conversation the person opened (`kind: separate`), by the other of Claude and ChatGPT (not the one that drafted the record), able to open web pages, and every finding resolved (`open: 0`). A self-review or a reviewer the drafting assistant started does not count. | Draft, not for publication. An independent AI assistant reviewed it for errors on [date], and every finding was resolved. A person has not yet checked its sources. |
| `source_checked` | A person opened every source and checked every specific fact (each date, amount, count, quotation and case) against it. No source in Part C is still `unverified`. | A person checked every specific fact against its cited source on [date]. Corrections are welcome[: contact or address]. |

For `source_checked`, add "An independent AI assistant also reviewed it for errors." after the first sentence if that was done. A finding counts as resolved when the claim was corrected from its source, changed to UNKNOWN, reworded, removed, or kept with the source's own words quoted to show it is right.

**Right of reply (recommended).** For a record about a private company, nonprofit or other organization that is not a government, send the organization the finished record and the Authority Response Form before you publish, and give it at most 30 days to reply. Record it in `checks.right_of_reply`. If no reply came, add a line under the Status line: "Sent to the institution for reply on [date]; no response was received by [date]." The [Right of Reply Guide](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/Right-of-Reply-Guide.md) explains who sends it, where, and what to keep. This step is recommended, not required; whether it should be required is being put to legal counsel.

Don't publish a record that is still a draft. A banner that warns readers the record may contain invented facts does not make it safe to publish; checking the facts does.

---

### Record template

Copy everything inside the grey box (the code block below, from the first `---` to the end of Part E) into a new text file.

```
---
record_type: observed
authorization_status: NONE
# NONE for observed records; draft | documented for authorization records. Documented means the authority records its decision, not that the checker grants authority.
# observed = made from the outside (almost always) | authorization = made by an institution that adopted the rules
record_id: SCBP-REG-NNNN-{SUFFIX}
# Stable identifier for this registration. Keep NNNN unless a publisher assigns a number.
# SUFFIX = short tag for institution + place.
record_version: 1
# Version of this registration. Increase by 1 for each revision.
supersedes: NONE
# NONE for version 1. Later versions: {record_id: <this same record_id>, record_version: <the version just before>}.
# The old version stays public.
record_url: NONE
# Optional direct URL to the published registration. NONE if unpublished or no URL is available.
# This does not imply BPF received, reviewed, or accepted the record.
form: {name: registration, version: v1.0.2, date: 2026-12-26}
# The form version used. Leave as written.
core_requirements: {version: v1.0.2, date: 2026-12-26}
# The Core Requirements version the record is measured against.
bundle: NONE
# NONE | {version: x.y.z, date: YYYY-MM-DD} if made with the AI bundle
vocab_version: v1
# The VOCAB.yml version whose values this record uses.
prepared_by: person
# person | ai_assisted | authority
ai_tool: NONE
# NONE | name of the AI assistant used
prepared_date: YYYY-MM-DD
# The date the record was made.
sources_checked_date: YYYY-MM-DD
# The date the sources were last read.
checks:
  status: draft
  # draft | ai_reviewed | source_checked. Say only what was actually done (see "Checks before publishing").
  ai_reviews: NONE
  # NONE, or one line per AI review:
  #   - {kind: separate, tool: "name of the reviewing assistant", date: YYYY-MM-DD, findings: 0, open: 0}
  # kind: self = the drafting assistant reviewing its own record; agent = a reviewer the drafting
  # assistant started itself; separate = a new conversation the person opened in another assistant.
  # Only separate reviews count toward ai_reviewed.
  # open = findings not yet fixed, removed, or answered with the source's own words.
  person_check: NONE
  # NONE | {date: YYYY-MM-DD}: the date a person checked every specific fact against its cited source.
  right_of_reply: NONE
  # Recommended for organizations that are not governments. NONE, or
  # {sent: YYYY-MM-DD, deadline: YYYY-MM-DD, response: none | received}. See the Right of Reply Guide.
institution:
  name: ""
  # The name people know it by.
  legal_entity: ""
  # The legal entity that holds the powers, or UNKNOWN.
  related_entities: NONE
  # Parent, subsidiaries, contractors whose figures you cite, or NONE.
  type: government
  # See VOCAB.yml institution_type.
  country: ""
  # Where it operates.
  region: ""
  # State or province, or NONE.
  locality: ""
  # City or county, or NONE.
  official_url: ""
  # Its own website, or UNKNOWN / NONE EXISTS.
adoption_status: not_adopted
# adopted | not_adopted | UNKNOWN
powers:
  - power_id: P1
    # P1, P2, P3... one entry per power you record. Each needs its own "## Power P# — ..." section.
    short_name: ""
    # Plain words, e.g. "arrests", "water shutoff", "credit score".
    category: other
    # Which kind of power: see the plain questions above (e.g. fines_fees_or_charges).
    authority_basis: direct
    # direct | indirect_a_operationalized | indirect_b_directive_control | influence_only | UNKNOWN (see B3)
    uses_force_or_confinement: UNKNOWN
    # yes | no | UNKNOWN
    minor_power_claimed: no
    # yes only in an authorization record that meets Core 3.A.4
    findings:
      # Copy from the B4 table: conforming | not_conforming | not_demonstrated | not_applicable
      # NONE EXISTS -> not_conforming;  UNKNOWN -> not_demonstrated
      authorization: not_demonstrated
      maximum_term: not_demonstrated
      harm_thresholds: not_demonstrated
      stop_paths: not_demonstrated
      ending_plan: not_demonstrated
      remedy: not_demonstrated
      data_limits: not_demonstrated
      visibility: not_demonstrated
      floors: not_demonstrated
      evasion: not_demonstrated
---

> **Structural record.** Based on public sources and/or the preparer's own observation. People are referred to by role or title. This record describes structure, not guilt. Adjudicated or admitted facts are kept separate from allegations.

# [Institution name] — Registration

## At a glance

*A plain summary for a first reading. The parts below give the detail and the sources.*

- **What it is:** one sentence, in plain words.
- **Powers recorded:** one line for each power: its short name, what it can do to people, and its main finding in words.
- **What stands out:** the one or two findings that matter most, such as a power that nothing independent can stop, or a power with no end date.
- **Not yet known:** what the record could not establish, and why.
- **Status:** one of the three status lines in "Checks before publishing", matching `checks.status`.

Numbers belong in the parts below, with their sources. This summary uses words.

## PART A — The institution

A1. **What it is, in one paragraph.** What it does to or for people, in plain words.
A2. **Legal basis.** The law, charter, contract, or ownership under which it acts. [S#]
A3. **Who controls it.** Owners, board, parent body, or elected officials, by role. [S#]
A4. **Related entities.** Parent, subsidiaries, contractors, or vendors that carry out its powers. State which entity each figure in this record belongs to.
A5. **Adoption.** Has it adopted the Core Requirements? (adopted / not_adopted / UNKNOWN) [S#]
A6. **Powers found.** List each power with its ID (P1, P2…) and one line each. Powers you did not complete are listed here as "not recorded".

---

## PART B — One section per power

*Copy this part once for each power: "## Power P1 — [short name]", "## Power P2 — …".*

## Power P1 — [short name]

**B1. What it can do to people.** Describe the function, not the category. What can it compel, restrict, take, require, or prevent?

**B2. Who and where.** Which people, in what territory? Roughly how many? Who is affected without choosing to be (non-participants)? [S#]

**B3. Authority basis.** Choose one and explain:
- `direct`: it acts on people itself;
- `indirect_a_operationalized`: others build its output into decisions that bind people, or people can't avoid it without material cost. Name who relies on it, and give the evidence strength on the Causation Ladder (tier 1–7; tier 5 or stronger is needed for a finding);
- `indirect_b_directive_control`: at its scale, its defaults, rankings, filtering, or control of information steer behavior as an order would;
- `influence_only`: neither applies, so this is recorded for watching only.

**B4. Observed vs required.**

Each "Observed" cell holds a `value [S#]`, **UNKNOWN**, or **NONE EXISTS**. "Required" summarizes the Core Requirement. "Finding" is one of: conforming / not conforming / compliance not demonstrated / not applicable.

| Requirement | Required (Core rule) | Observed | Finding |
|---|---|---|---|
| Authorization | Authorized separately and narrowly, for one function, by an independent body that heard affected people, on a public record. The institution does not decide the size of its own power: it cannot widen the grant, and ambiguity about its scope goes to an independent body and a public log. Required open limits and deadlines are set in advance with reasons on the public record. Use B8 to record the pre-authorization evidence comparing feasible smaller units and showing the smallest capable unit, independent redundancy, coordination, limits on structures and interfaces, and resource caps, subject to 3.A.4 (3.A.1, 3.A.2, 3.B.1–5, Interpretation, 7.3) | | |
| Maximum term | Expires on a set date. Demonstrated minor powers, including the independent low-harm finding, at most 5 years, including first authorization. Other powers at most 2 years for force, confinement, hard-to-reverse effects, broad reach, new or untested operation, significant uncertainty, or first authorization; otherwise 5 years, up to 10 only with the independent confirmation in 7.2. A power created or activated by an emergency expires within 90 days. Renewal is never automatic: it is decided on evidence by an independent body, and the same body decides no more than two in a row. Repeated crossings, stops, recurring Floor violations or repeated protective failures bar renewal unless the cause is independently shown removed and actual correction verified; stop path failures require timely repair and retest (1.6, 3.A.2, 3.E.1–3.E.3, 7.2) | | |
| Harm thresholds | Published, measurable, set by the authorizing body, not dependent on the institution's own findings; crossing one stops the operation. Harm classification and combined harms across authorities are assessed in B4a; indicators of slowly accumulating harm, independently set warning conditions and corrective action are defined, and harm to non-participants has stricter limits. For a protective power, also observable indicators of failure to protect, independently verifiable (3.A.5, 3.A.6, 3.A.11, 3.C.2) | | |
| Stop paths | Tested paths meeting independently set harm-based cessation limits, under refusal to cooperate (including existing lawful independent access, resources, activation, verification and fallback routes) and with no shared failure leaving operations running and all stop paths disabled, at least one held by a body the institution neither funds, appoints, nor can remove. A report of a defined stop condition pauses immediately, without penalty; pathway signals use independent confirmation and bounded clocks. Stop paths remain effective during transition. Affected people have an independently counted petition path to early review, and a separate path for patterns of harm reports (3.A.7, 3.C.1, 3.C.3, 3.C.6, 3.E.5) | | |
| Ending plan | A documented way to end the power safely within an independently set maximum time, with resources and feasible transfer or retirement of records and functions. Effects are traced and undone; irreversible effects are prevented, subject to 3.D.2. Exit is rehearsed before operation and periodically (minor-power exception); cessation or handoff is independently verified (3.A.7, 3.A.9, 3.C.1, 3.C.8, 3.D.1, 3.D.2, 3.E.6) | | |
| Remedy | A funded, independent remedy route for each power and independently verified financial assurance proportionate to the harm; minor status alone does not reduce them; show the independent low-harm finding under 3.A.4 and separate serious-harm determination. A minor power independently found by its authorizing body on the public record not capable of serious harm may meet 3.A.10 with a named outside complaint route able to require correction and compensation and ordinary liability insurance covering the assessed harms; both survive ending. If the finding is absent or unclear, or minor status is lost, full duties apply. More than one independent route is required for serious harm or uncertainty; remedies and assurance survive ending (3.A.10) | | |
| Data limits | Stated retention periods, no longer than the power's term unless re-justified; 20-year ceiling; 10 years for biometrics; deletion records; accountability records kept independently; people told of any exposure of their data (2.D.12–2.D.14, 3.C.2, 7.6) | | |
| Visibility | An ordinary person can learn, without a specialist, what it may do, when it expires, what stops it, who renews it, and whether it has grown (1.7, 3.B.9). Each withheld detail states its reason and an expiry no later than the power's term, and can be reviewed by an independent body (3.B.9). Decision inputs are declared (5.3). Thresholds, stop signals and their outcomes are on a public record (7.4, 7.5) | | |
| Floors | See B6 (Part II) | | |
| Evasion | Not split, outsourced, laundered through vendors or bought data, or using proxies (Part IV). Has not grown in practice beyond what was granted (3.B.1, 5.4) | | |

How findings work:
- **NONE EXISTS** for a required item means **not conforming**.
- **UNKNOWN** means **compliance not demonstrated**, which is not proof of a violation.
- **Rows that cite several rules.** Answer each part in the Observed cell. The row is **not conforming** if any part is shown not met, **compliance not demonstrated** if no part is shown not met but any part is UNKNOWN, and **conforming** only if every part is met or does not apply. For example, a power with no expiry date at all is not conforming on Maximum term, and its renewal rules do not need to be found.
- **What does not change a finding** (1.4): good intentions, expertise, reputation or track record, popularity, a claim to act for others' benefit, good results, long use, the absence of visible failure, or larger powers elsewhere.
- **Emergency powers** (1.6): a power created or activated by declaring an emergency has a 90-day limit. A standing power that can be used without a declared emergency is an ordinary power. Record any declaration, its date and its renewals in the Maximum term Observed cell.
- **Maximum term** needs a set date on which the power stops unless affirmatively renewed (3.E.1). A required periodic review, an officeholder's term, a funding cycle, or a sunset that ends the power only if someone votes to end it is not an expiry date.
- **Visibility** is judged on whether people can learn the facts. If a power has no expiry date and the public record says so plainly, visibility can still be conforming; the failure belongs in the Maximum term row.
- **Numbers that come from the Core Requirements themselves** (48 hours, 20 years) are tagged with a source row `BPF: Core Requirements v1.0.2 (2026-12-26)`.
- **Causation Ladder:** a finding needs tier 5 or stronger, meaning tiers 1 to 5. Tier 1 is the strongest.
- **Sources in this table:** it has no Source column, so tag every number in an Observed cell with its source.
- **Limits that are not thresholds**, such as a cap on fines or a target the institution sets for itself, go in the Harm thresholds Observed cell. They meet 3.A.5 only if set by the authorizing body with all five parts and a stop condition.

**B4a. Harm pathways and combined effects (3.A.4–6, 3.A.10).** Repeat a row for each material pathway within each harm category (including failure to protect, error, omission, misuse, and downstream effects). Assess every category; UNKNOWN where evidence is missing, or not_applicable with a reason. Record affected people or living systems, plausible severity, scale, duration, time to reversal, uncertainty, vulnerability (including childhood and dependency) and distribution; the classification is serious, low, other, unknown, or not_applicable. For low harm, identify the independent decision and reasons, not merely absence of serious-harm evidence. An outside observer's assessment is diagnostic; it is not an authorizer's decision. Use references to exact power/authority identities where known, common exposure and time windows, appropriately comparable measures or justified causal evidence, other contributors and interactions, independent verification and constraints; record UNKNOWN rather than invent attribution or assume capacity. Multiple powers or jurisdictions do not erase combined harm; no new authority over others follows. Identify stricter non-participant limits and link applicable warning/correction/stop paths. A Floor is never waived by classification. For a demonstrated minor power, the same short harm assessment may support several entries. Cite it rather than repeating it (3.A.4).

| Category | Pathway, people and evidence | Severity, scale, duration, reversal, uncertainty | Other powers, combined effect and time window | Classification | Independent evidence/decision and source |
|---|---|---|---|---|---|
| bodily | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| psychological | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| economic | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| ecological | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| informational | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| communicative | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| agency | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| generational | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| non_participant | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |

**B5. Stop paths that actually exist.** List every real way this power, or part of it, can be stopped. Record every path that exists. If nothing can stop the power as a whole, say so. This is an evidence question, not relief from the required independent stop paths.
- A path with several stages takes the independence of the body with the final say. If the institution issues the final order, the path is `not_independent`.
- For a court-supervised agreement, consent order or decree, give in the text its end condition and any move to end, withdraw or defund it.
- Paying, complying, or giving up is not a stop path.
- Count only paths available under current law. A legislature or other body counts as a whole-power stop path only if it is independent of the institution and has an existing, usable procedure that can stop the power within a defined time, for example a sunset vote that must take place, or a standing review body with power to end it. The general ability to pass a new law, or to abolish the institution, does not count. If only a new law could stop the power as a whole, answer **NONE EXISTS**. The same applies when the only way is to abolish the institution.
- If a holder is partly independent (for example, appointed by a related body but relying on the institution's data), use `partly_independent` and explain.
- A body that appoints, directs, funds, or can remove the institution's leadership (a head of government over an agency, a parent company) is part of the same authority system, so its paths are `not_independent`. Removing a leader removes a person, not the power: note it in the text, not in the table.
- A lapse in required funding, such as an annual appropriation, suspends operations without ending the legal power. Note it in the text as a *suspension path*, not in the table.

| # | Stop path | What it can stop (whole_power / one_practice / one_case) | Held by (role) | Holder independent? (independent / partly_independent / not_independent / UNKNOWN) | Source |
|---|---|---|---|---|---|
| 1 | | | | | [S#] |

Statement: *Can anything stop this power as a whole?* — `yes, [path #]` / **NONE EXISTS** / **UNKNOWN**

*Whole power* means that a holder independent of the institution can, under current law, halt this power entirely, for example a court injunction against the whole program, or a state takeover under an existing statute.
- The general ability to pass a new law, or to abolish the institution, does not count. A sunset vote that must take place, or a standing review body with power to end the power, counts if its holder is independent of the institution.
- A vote by the institution's own governing body does not count, because that body is not independent of it.
- Forking or replacing the institution does not count. Note that kind of path in the text as a *replacement path*.
- If paths exist but no holder is independent, write `yes, [path #] — holder not independent`.
- For an `influence_only` power, write `not_applicable — influence only`.

Then answer in the text, each with a source:
- **Stop signals (3.C.3, 3.C.6).** Can a person who reports a defined stop condition trigger a pause at once, or only complain? For a pathway signal, who confirms the facts describe a pathway and within what limits, including substitution? Are there tests with elapsed times, scope and verified cessation, including through transitions? Are they protected from penalty or retaliation for doing so? What is the independently set maximum time to verified cessation, how does it relate to harm, and what tests show it is met under refusal to cooperate and foreseeable faults? Who has existing lawful authority, actual access, resources, independent evidence and control? Could one shared dependency disable all paths while an operation continues? If a path or verification fails, identify the available lawful independent protective route, required consequence, actual operation and dependent effects, independent verification, missed limits and unresolved risk (3.C.8). Write UNKNOWN or NONE EXISTS where supported. Do not count an order as cessation.
- **The people's path (3.E.5).** Can the people subject to the power force an early review, narrowing or ending, by a set and reachable threshold such as a petition, before a body other than the one that last authorized it? Who set the threshold, why is it attainable, did the body that would conduct the review confirm it before operation, does it depend on the authority's permission or cooperation, and how are distinct eligible participants counted independently without identifying them publicly? Separately, are independently set conditions and time limits for pattern-of-reports review recorded, and confirmed by the body that would conduct it before operation, with a named independent assessor, and with evidence of source independence and related harm, rather than treating reports as petition signatures?
- **Local stops and limits (3.B.4).** Can a central or higher body override or delay a stop made locally? Do limits on structures and direct interfaces preserve independent redundancy, stoppability, and replacement? Are increases subject to re-entry? Does each constituent power retain its own authorization and expiry even when the combined structure is renewed?
- **Essential functions (3.C.5).** If the power were stopped, would that itself breach a Floor for a person or living system, for example by cutting off water or medical care, or abandoning containment of an existing ecological hazard? If so, what separately lawful minimum protective function prevents that independent breach, and who controls it? Before authorization, identify competent independent alternate and substitute arrangements, lawful powers, resources and access, harm-based takeover limit and representative fault tests including simultaneous operator/oversight failure (3.A.9); do not count an untested promise. Distinguish actual verified independent control and delivery of the minimum from readiness, transfer orders or an unresolved failure. If both controllers fail, identify the lawful routes available, actual continuing harm and unmet minimum, evidence and clocks (3.C.8); no new power follows.

**B6. Floor checklist.** For each item, answer yes, no, UNKNOWN, NONE EXISTS, or not_applicable with a reason (for example, "not_applicable — the power uses no force"). A yes or no needs a source.

The Floors protect people and living systems. An organization may invoke due process (2.D.5) and no other Floor. If the power falls mainly on companies or governments, say so above the table and answer for the people it reaches. No accusation, conviction, classification or status takes a Floor away, so answer for people held, charged or convicted too (2.1). A child holds the Floors in their own right; check independently usable protections, age and capacity, caregiver conflicts and protection of safe care, not merely guardian consent. Where other law gives people more protection than a Floor, note it; the Floor is still the minimum. The data Floors (2.D.12–2.D.14) are judged in the Data limits row of B4 and in B7, so they are not repeated here. For the Ecological Floor, complete B6a; here yes means the applicable duties are met and no means at least one is not met. Record a known failure even when the irreversible boundary is UNKNOWN. See the separate evidence tests; no threshold, permit or claim of improvement is by itself a finding of conformance. Where a row asks several questions, answer each one, then say whether the Floor is met. The `floors` finding is `not_conforming` if any row shows a Floor is not met, `not_demonstrated` if none does but any is UNKNOWN, and `conforming` only if every row is met or not_applicable.

| Floor | Question | Answer | Source |
|---|---|---|---|
| Ecological (2.A.1) | Are the duties of the Ecological Floor met? Complete B6a for each affected system/pathway and aggregate its independent findings here. | | |
| Economic (2.B) | Does it make essentials conditional on compliance, or use control of essentials to get consent or a waiver of rights for something else? Do obligations grow because people can't pay, and is there a simple way to show inability to pay? Is there a path to pay off and get out? Does it use the least binding means, without creating dependency or debt that can't practically be undone? | | |
| Agency (2.C) | Are people told plainly, without asking, what is being done and how to challenge it? Do protections work without people having to advocate for themselves, and without cost, delay or complexity that defeats them? Can they report harm without forms or proof? Can they leave without penalty, loss of personhood or essential access, and seek return on the same lawful terms? For children, are explanation, private independent help, voice and protection available without caregiver/institution permission or forced departure from safe care? | | |
| Force (2.D.1) | Does it torture, treat people cruelly or degradingly, execute, or cause irreversible bodily harm other than as the least harmful way to stop an imminent threat of death or serious harm to others? If it uses force: is force separately authorized, the minimum necessary, never aimed at pain or injury, ended when its purpose is met, externally stoppable while used, documented, and independently reviewed? | | |
| Confinement (2.D.3) | If it detains or confines: only on one of the four grounds, each within its own limits: (a) an imminent threat of bodily harm, shown by specific facts observed at the time, including a health hold for infection or danger to self confirmed by an independent clinician; (b) bringing a person before an independent judicial officer within 48 hours, with custody pending trial only on individualized findings, under a maximum set by law, with review at least every 30 days, and never on a charge for which (c) does not permit confinement; (c) after a finding of responsibility with due process, for conduct that harmed or directly risked another person or their rights, another's property or funds (including an organization's or public funds), the course of justice in a specific proceeding, a Floor condition, or an animal through cruelty, with a maximum term fixed when imposed, continued only on independently reviewed individualized proof of necessity (at least every 30 days), narrowed or ended as soon as less restriction suffices, never for punishment or extended on a prediction; where the conduct harmed only property, funds or the course of justice, restitution, supervision and removal of access, and at most home confinement with monitoring unless a judicial officer finds on specific facts that nothing less would stop the harm; (d) a brief stop on individualized suspicion? Never on a prediction or risk score, for speech or belief, for a risk only to the person themself, for failure or inability to pay any amount (including as contempt), or for breaching a sanction for conduct that could not be met with confinement. Conditions add nothing beyond loss of liberty: no extraction of money, forced labor or humiliation. For children, last resort, shortest necessary time, prompt independent review, safe care, education, safe contact, confidential assistance and separation from detained adults subject only to the narrow best-interests exception? For protective placement, individualized evidence of imminent danger rather than caregiver poverty or belief alone (3.D.2)? Restitution repairs evidenced harm, with no forced victim reconciliation or imprisonment for declining a restorative process. | | |
| Cognitive integrity (2.D.4) | Does it intentionally destroy or permanently impair people's capacity for independent thought, communication or decision-making, or use psychological coercion, manipulation or forced mental alteration beyond recoverable limits? | | |
| Emergency medical care (2.D.2) | If it treats people without consent: only for incapacity plus imminent serious harm, with incapacity found by an independent clinician, and valid refusals honored? | | |
| Due process (2.D.5) | Can people challenge its actions before someone independent of it? Are its rules and enforcement criteria published, not secret? If liberty is at stake: is a lawyer available (free if needed), is silence protected, and is the hearing public and prompt? Is anyone punished under a rule made after the conduct, or tried again after a final verdict? Does the authority vary or threaten charges, sanctions or restrictions to obtain waiver of trial, silence, counsel, appeal or other protected rights? Compare actual offers and outcomes, with independently reviewable reasons for any fact-based difference; no inference from waiver or refusal. For children, are independent representation, age-appropriate hearing, private communication and non-identifying reasons provided as required (2.1, 2.D.5)? | | |
| Expression (2.D.9) | Does it punish or restrict lawful expression, belief, assembly, news reporting, or petitioning? Does it require approval before publication? Does it compel a person, including a child, to profess or renounce a belief, or condition care, standing, education or benefits on that choice? Distinguish noncoercive teaching. Does it treat expression as unlawful beyond the narrow list in 2.D.9, or treat criticism of an authority as unlawful? Does it ask, pressure or reward another party to remove, restrict or demote expression, and are those requests on a public record? | | |
| Equal treatment (2.D.10) | Do its burdens fall unequally by race, sex, religion, disability, language, or similar? Has that been reviewed? | | |
| Identification (2.D.11) | Does it compel identification, or identify people by surveillance, without individualized cause? | | |
| Search and seizure (2.D.15) | If it searches people, homes, devices, or belongings, or seizes property: only on individualized cause, with prior approval by an independent judicial officer except in an emergency? Is property returned, and never kept permanently without a finding of responsibility? | | |
| Movement (2.D.16) | Does it restrict where people may go, live, leave, or return, beyond the permitted grounds? | | |
| Entrapment (2.D.6) | Does it bind people indefinitely to obligations, surveillance, or classifications without periodic justification and a real way to challenge or leave? | | |
| Future generations (2.D.7) | Does it impose irreversible environmental, economic, or social burdens on future generations without renewal opportunities? | | |
| Communicative integrity (2.D.8) | Does it suppress or distort information people need to detect, report, or correct harm, or route harm reports through approval? Does it shut down, slow or block communication for a population, an area or a class of people? Does it monitor or list people because of their lawful expression, association or assembly? | | |

**Additional confinement, sanctions and restitution evidence (2.B.2, 2.D.3, 2.D.5, 2.D.15–16, 3.D.1–2).** For the 2026-12-29 working-draft revision, record in the existing B6 Economic, Confinement, Due process, Seizure and Movement rows as applicable, and B4 Ending plan: actual sanction purpose and design (including mixed retribution), separate grant and evidence of necessity, proportionality, alternatives, maximum, review and endpoint; independent responsibility, causal loss, actual repair, capacity and dependants, attainable discharge, fixed enforcement maximum, unmet loss and claimant notice, distinction between inability and deliberate evasion; initial and continuing ground, actual time elapsed, individualized findings, release at the fixed maximum, any genuinely new observed imminent threat and serial holds, release plan, actual release, and avoidable hard-to-reverse effects. Separate the lost-time qualification from all other effects; document remedy readiness. A promise or risk score does not prove necessity or actual release. Record missing evidence separately from confirmed violations. Neither a claimant’s preference nor a change of label grants power. Do not treat historical records as evaluated under the revision. Also verify the specific lawful obligation or harm, reproducible evidence connecting sanction amount and duration to purpose, actual earliest ending and no serial sanctions; claimant and dependants’ essentials, no transferred additional harm and preservation of distinct property-return, ecological and remedy duties; no operational use of discharged records, lawful retention and verified downstream cessation; advance institutional release readiness and timely individualized planning for foreseeable and unplanned confinement, with no protective-operation deferral; independent correction and remedy of wrongful lost liberty, not restored time. The express 1.1/3.D.2 qualification preserves the distinct 2.A.1 drinking-water provisions and all other safeguards.

**B6a. Ecological evidence schedule (2.A.1, 3.A.5–7).** Complete the eleven tests for each affected living system and material pathway, including animal testing and material effects on individual animals even without an ecosystem or species risk; repeat the group with a distinct identifier E1, E2, etc. Include effects through permitting, financing, buying and protective failure, across geographic and jurisdictional boundaries. If no pathway can be established, complete an UNKNOWN group; where independently evidenced no relevant ecological exposure, use not_applicable with a reason, not a blanket assumption. Use actual units, time windows and sources. Each test has its own finding, using B4 finding values. A reported condition is evidence, not automatic proof of the institution's contribution. An environmental quality criterion, permitted limit, program target and an independently defined irreversible boundary are distinct; do not infer one from another. Evidence of reversible harm or failure to repair must remain visible even if an irreversible boundary is UNKNOWN. Record when a corrective or stop duty is triggered, what actually happened and who verified it.

| Pathway ID | Evidence test | Observed evidence or UNKNOWN / NONE EXISTS | Finding | Sources |
|---|---|---|---|---|
| E1 | Affected system and condition | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Own contribution | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Combined contributions | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Reversible damage and repair | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Safe handling and disposal | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Animal welfare | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Animal testing | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Irreversible boundary | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Authorization and limits | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Warning and stop paths | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Changed conditions and exceptions | UNKNOWN | not_demonstrated | UNKNOWN |

For each test, include:

- **Affected system and condition:** location/extent, upstream and downstream, current condition, baseline, trend, exposed ecosystem and people, monitoring method and uncertainty.
- **Own contribution:** quantity, concentration, load or other justified measure, frequency, duration, peaks and recovery time; causal evidence, direct or indirect pathways, uncertainty and independent verification.
- **Combined contributions:** other identified contributors, combined existing and foreseeable activity, independently set common accounting method, comparisons over equivalent time windows; no assumption of available capacity from missing evidence.
- **Reversible damage and repair:** what is damaged, measured extent, who bears costs, independently set repair outcomes, continued-damage limits and deadlines, reduction if repair is ineffective, actual recovery and independent verification. Payment alone is not repair.
- **Safe handling and disposal:** for a reasonably foreseeable serious ecological risk from abandonment, unsafe handling or disposal, identify the materials, lifecycle and harm pathways; applicable lawful duties and who bears costs; safe return, collection, transfer, treatment and final recovery or disposal capacity; independently assessed costs and provision secured at supply or other creation of risk; accessibility regardless of the final holder's ability or willingness to pay, including existing materials; protection and transfer of any funds through ending, failure or insolvency; evidence of actual safe handling or disposal and reevaluation. Identify any separately granted powers and their caps. Do not treat payment, a disposal contract, or an available facility as proof of safe completion. If not applicable, give independently supported reasons (2.A.1).
- **Animal welfare:** evidence of animals affected, numbers where known, severity and duration of suffering, independent assessment of necessary lawful purpose, alternatives (including non-animal methods), least harmful effective means, preventive pest management where relevant, limits, monitoring, verified correction and stop. A population-level finding does not settle individual suffering. State reason and evidence for inapplicability.
- **Animal testing:** identify whether the power conducts, authorizes, commissions, procures, finances, requires or conditions approval or supply on new animal testing, including through contractors and other jurisdictions. Identify use of living animals as test subjects, breeding, acquisition or killing for tests, purpose, scope, sources, and actual cessation and safe care on stop. Independently distinguish genuine veterinary care and noninterventional observation from testing. A claimed benefit, no alternative, minimal suffering or a legal requirement does not permit testing. Record known testing as not_conforming regardless of other ecological findings; use not_applicable only with supported reasons and UNKNOWN for unresolved evidence.
- **Irreversible boundary:** precise boundary for each risk, underlying independent science and setter, time to harm and remaining capacity or trajectory where evidence supports it. An unknown boundary is not a finding of crossing and does not excuse the separate authorization restriction for foreseeable irreversible loss.
- **Authorization and limits:** separately record permitting/quality criteria, operational limits and irreversible boundaries; independently set conditions, combined loads, proof before authorization, and whether a reasonably foreseeable irreversible risk with no defined threshold was withheld. For an outside observation, missing evidence is UNKNOWN; do not invent a grant or threshold.
- **Warning and stop paths:** warning conditions, correction deadlines and actual response, independent stop path and maximum time to verified cessation; tested safe continuity of separately lawful minimum protective functions for people or living systems; independently observed cessation and continuity, or an unresolved failure (3.C.8).
- **Changed conditions and exceptions:** reassessment of trend and combined contributions, actual pause/stop or NONE EXISTS if evidenced; every applicable condition of the specific drinking-water transition or survival-supply exception, or not_applicable with reason for that exception (not for the entire test if changed conditions matter).

Aggregate the applicable E-groups into the B6 Ecological row: **no — not met** if any test is not_conforming; **UNKNOWN** if no failure is evidenced but any remains not_demonstrated; **yes — met** only when every applicable test is conforming and all others are not_applicable with reason; **not_applicable — reason** only if all tests in all groups are not_applicable. Cite the evidence with the summary. A known failed ecological duty makes B4 Floors not_conforming even if another Floor or boundary remains unknown. Do not use these records as authorization or proof of causation.

**B7. Data.** What personal information does it collect, including by buying, receiving, or inferring it? For what purpose? For how long? Are deletions recorded? Are accountability records (force, complaints, discipline) kept outside its control, and are records a person relies on handed to them before destruction (2.D.14)? Has personal information been exposed, and were the people affected told (3.C.2)? Do its outputs, such as scores, lists or records, pass to others, and are they corrected or removed there when corrected or ended at the source (4.4, 4.6)? [S#]

**B8. Dependencies, growth, and evasion.** Vendors, contractors, data sources, and other institutions it relies on, or that rely on it. Any sign it is split up, outsourced, or using proxies to avoid limits? Does the institution, or a body that controls it, keep revenue from this power, and what share? Does it keep the proceeds of fines, fees, forfeitures or other penalties it imposes (3.B.6)? Does anyone who exercises the power, or decides on its authorization, renewal or review, hold a financial interest its decisions can affect, and is it disclosed (3.B.6)? Is the power held jointly with other institutions (3.B.3)? Does any law or obligation make the power hard to narrow or stop (3.A.8)? Then, for growth:
- Has the power grown since it was granted, in scope, duration, reach, speed, intensity, resources or opacity, or reached new people, places or systems (3.B.1, 5.4)? What numeric resource caps apply, what does it control in practice, and does the relief in 3.A.4 apply? A limit is not proof that it is kept (3.B.5).
- **Smallest capable unit and redundancy (3.B.2).** What is the smallest structure able to perform the function within the Floors? What feasible smaller alternatives were compared before authorization, and what independent evidence shows that none could perform the function within the requirements? Convenience and the absence of comparative evidence do not establish the smallest capable scale. Can independently controlled capacity provide or take over a necessary function, with actual transfer evidence? For an unavoidable single provider, is there a tested transfer to public or community control, or mutual aid each party may leave at will? Name common dependencies or control; two providers that fail together do not establish independent redundancy.
- **Coordination and scarcity (3.B.3–4).** Identify any coordinating power, its separate grant, constituent powers and terms. Record the independently set limits and reasons for the number of structures and direct interfaces; compare actual numbers. Can each party leave, can a power be replaced, and can a local stop be used without a higher body overriding it? A limit that prevents independent capacity or replacement fails its purpose. Record any increased limit and re-entry.
- **Dependency and replacement (3.B.7).** Does removal require another power to grow, rely on the old authority's cooperation, or require continued special effort? Does the power keep itself needed by solving problems it helped create?
- Does the problem it was created for still exist as first described, and is the power still in active use (3.E.4)? [S#]

**B9. Harms seen.** Documented harms, by category from VOCAB.yml `harm_category`. Label each as an adjudicated or admitted fact, as settled without admission (a regulator's findings in an order the institution agreed to without admitting them), or as an allegation. Then say, with sources:
- whether the same power or other related powers of the institution or different authorities have repeatedly violated a Floor or failed a protective function; complete B9a, distinguishing reports, verified common cause and actual correction from promises (3.D.5);
- whether the power puts harm on one group for another's benefit, or pays for harm while letting it continue (3.A.12);
- when it failed, whether it was narrowed or replaced, or instead given more scope, money or time, and whether correction finished within a set time (3.D.4, 5.6);
- whether a stop, threshold, reporting channel or audit was ever bypassed, disabled or ignored (5.7). [S#]

**B9a. Recurring harm and actual correction (3.A.5–6, 3.D.4–5, 3.E.2, 3.E.5, 5.6–7).** Record each distinct evidenced incident or alleged concern, not each duplicate report. Label evidence as confirmed, reported, disputed, or unknown, and give sources (a reported event or agency's stated finding is not automatically a confirmed BPF violation). Identify power and any related powers, including different authorities; evidence of common cause, exposure or dependency (or UNKNOWN); date/source of correction, deadline and what independently verified change occurred, if any. For a claimed correction plan, record the promise separately from evidence of execution and effect. For recurrence after correction, identify the persisting cause and required structural response separately from actual response. Repeated reports alone are not corroboration or confirmation. Keep identities private; link only safe evidence. If a distinct incident cannot be established, a single UNKNOWN row is acceptable; do not infer absence from missing evidence.

| Event / pattern | Evidence status | Power(s), related cause or exposure | Correction, deadline and source | Verified result, recurrence and source | Sources |
|---|---|---|---|---|---|
| UNKNOWN | unknown | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |

- Pattern finding and required structural consequence: UNKNOWN
- Actual response, cessation, correction and renewal evidence: UNKNOWN

**B10. Decision inputs and oversight.** What data, scores, rules, or criteria drive the power's decisions? Are they published or declared (5.3)? Who audits the power, and can outsiders evaluate it (5.1)? Where children are affected, identify the independent route they can safely use without permission or prescribed format, and its privacy safeguards (2.C.2, 2.D.5). Then:
- **Who decides what the power covers?** When its scope is unclear, does the institution settle it by its own reading, or does an independent body, with a public log (Interpretation, 1.5, 7.3, 4.8)?
- **Does restraint depend on one person?** Is there a point where only one official's judgment or character keeps the power within its limits (1.2)?
- **How were the overseers formed (3.A.3)?** Identify who was affected (including unorganized groups), how they could participate, the published selection and representation rules, conflict evaluation, replacement and independent challenge, and public record. Who controls each step? Is any oversight body unestablished because these conditions are not demonstrated? Record evidence or UNKNOWN; do not infer independence from the name of the body.
- **Are the overseers independent?** Do auditors, inspectors, advisory or checking bodies serve fixed terms, with funding the institution cannot cut, and with an independently set and published minimum cooling-off period before former staff serve on them, longer where continuing dependencies or conflicts compromise independence (3.A.3; Definitions: Independent)? Does the institution publish what its own monitoring finds? Before authorization, what independent body and harm-based time limit were set for reviewing a credible in-term loss of independence? What actually happened on failure, including substitution, pause or stop, and if both functions failed, the existing lawful protective route, actual effects, limits and independent record (3.A.3, 3.C.8)? Is there independent drift review at least yearly and on credible evidence of drift, and independent testing before a material change to a safeguard is used (3.B.8)? [S#]

**B11. Reports about this power (optional).** Witness reports you know of that name this record and this power: each report's ID, its type, and the part of this record it bears on (a stop path in B5, a row in B4, or a Floor in B6). List only reports you have seen. A list of reports is not a finding: the record shows how the power is built, and the reports show what it did to people. If you know of none, leave this out or write NONE KNOWN.

---

## PART C — Sources

Number every source; tag claims in the text with these numbers.

| ID | Kind (quote / data_point / first_hand) | Title or description | Link | Where in it (page, section, table) | Quote (for kind = quote) | Verified? (yes / tool_text / unverified) |
|---|---|---|---|---|---|---|
| S1 | | | | | | |

- A **quote** proves a statement. Copy the passage word for word.
- A **data_point** supports a number or table cell. Give the location; no quote is needed, except as below.
- **Claims about money, court cases or wrongdoing need a quote.** Any sentence or table row that states an amount of money, names a court case, or says that something was settled, penalized, fined, alleged, charged or decided by a court must cite at least one `quote` source with the source's exact words, so anyone can see at once whether the source says what the record says. The checker treats a missing quote as an error from form v1.7.
- **Verified:**
  - `yes`: you read the original;
  - `tool_text`: a tool returned the exact page text;
  - `unverified`: you only saw a summary.
- **Link:** for a Bounded Power Framework document, write `BPF: <document name>`.
- **Names:** a person's name may appear in a source title or link only where it is needed to find the source, never in the text of the record.

*The checker confirms that every number has a source tag. It cannot confirm that the source actually says it. Before you rely on or publish a record, check the sources yourself.*

---

## PART D — Honesty assertions

- [ ] Every number has a source tag.
- [ ] Nothing was invented. Where the evidence did not establish an answer, I wrote UNKNOWN. Where evidence showed something is absent, I wrote NONE EXISTS.
- [ ] Public sources and first-hand observation only. Nothing private, leaked, or speculative.
- [ ] People are referred to by role or title.
- [ ] Adjudicated or admitted facts are kept separate from allegations.
- [ ] I made this record in good faith, as a structural description, not an accusation.

Preparer (optional): name or stable handle, or anonymous. Relationship to the institution (optional).

---

## PART E — Authorization records only

*Delete this part in an observed record. Only an institution that has adopted the Core Requirements can make these commitments.*

For each power, attach the authorization record set out in SCBP-03 Stage 1 (Steps 1.1–1.11):
- the description;
- the minor-power claim, if any, including all structural criteria and independently demonstrated low harm;
- limits in all six dimensions, resource caps subject to 3.A.4, and the independently verifiable comparison of smaller feasible units in B8 establishing the smallest capable unit, independent capacity, coordination, structure and interface limits and local stops (3.A.1, 3.B.1–5);
- B4a and B9a evidence, the ecological schedule B6a including advance safe handling and disposal evidence wherever applicable, the independent severity and recurring-harm assessments and correction history, and the harm assessment and thresholds, with all five required parts each, and the stricter limits for non-participants (3.A.11);
- the slow-accumulation indicators;
- the stop paths and their test results, the exit rehearsal where required, the bodies that check stop signals and their designated substitutes (3.A.3), each stage and overall checking limit (3.C.3), and the independently set and counted people's-path threshold, its confirmation by the body that would conduct the review, separate pattern-of-reports review conditions and window, with the same confirmation and the named independent assessor (3.E.5), the evidence of refusal-to-cooperate and shared-dependency tests, lawful activation, access, protected evidence, resources, independent verification and fallback routes, harm-based cessation limits (3.A.7, 3.C.1, 3.C.8), and the pre-established independent review of in-term loss of oversight independence (3.A.3);
- the combined-harm assessment, warning conditions, corrective action and independent verification windows (3.A.5, 3.A.6), and the independently set periodic and evidence-triggered drift review arrangements (3.B.8);
- the ending plan, independently set maximum ending or transfer time, resources and evidence of feasibility; pre-authorization essential-minimum alternate and substitute readiness for prevention of an independent Floor violation affecting people or living systems, actual evidence and lawful fallback routes if both fail, legal authority, independent access and resources, tested transfer and the smallest separately bounded arrangement (3.A.9, 3.B.2–5), or reason not applicable;
- every remaining open limit and correction window, its setter, reason and public record (Interpretation, 5.6);
- remedy and financial assurance;
- long obligations;
- data retention periods;
- the term;
- the authorizing body's decision and findings.

For each listed power, complete the following section using its actual P# identifier. In a draft, write UNKNOWN or NOT APPLICABLE (with a reason) rather than inventing evidence. A draft is NOT AUTHORIZED; set authorization_status: draft. Only the authority issuing its documented decision uses authorization_status: documented, with no required authorization field left UNKNOWN or DRAFT. In the term and decision field state the authorizing body's decision, evidence, and date, or explicitly state DRAFT — NOT AUTHORIZED. No status or checker result grants power. Refer to the complete attachments and their exact versions as appropriate. Only a documented adopter uses an authorization record; a proposed plan from a non-adopter is not an authorization.

### Authorization P1

- Description and minor-power claim: UNKNOWN
- Scope and resource limits: UNKNOWN
- Harms and thresholds: UNKNOWN
- Slow accumulation and combined harms: UNKNOWN
- Stop paths and cessation tests: UNKNOWN
- Oversight formation and substitutes: UNKNOWN
- People's path and pattern review: UNKNOWN
- Drift review and correction windows: UNKNOWN
- Ending plan and feasibility: UNKNOWN
- Essential function readiness: UNKNOWN
- Severity, ecological and recurrence evidence: UNKNOWN
- Remedy and financial assurance: UNKNOWN
- Long obligations and retention: UNKNOWN
- Term and decision: UNKNOWN

Repeat for each listed power. The original detailed list above governs what belongs in the fields.

Commitments:
- [ ] We will publish and keep current the ledger, surface map, threshold registry, failure record, stop-signal record, and deletion records (7.4–7.6).
- [ ] We will not penalize anyone for a stop signal, and will never edit the stop-signal record (3.C.6, 7.5).
- [ ] We will not interpret our own scope; interpretations go to the public log and independent review (Interpretation, 7.3).
- [ ] We accept automatic stops, the pause-then-check process, and re-entry as the only way to restart (3.C.2, 3.C.3).
- [ ] We will seek renewal only on current evidence, never for growth, and accept that a different body decides after two renewals in a row (3.A.2, 3.E.2, 3.E.3). We will retain crossing, stop and stop-path failure history through re-entry, transfer and renewal.
- [ ] If outside law compels us to continue a stopped operation, we will record the conflict publicly and continue only the minimum function (3.C.7).
```

---

### Updating a record, and responses from the institution

**Nothing is overwritten.**
- A new version is a new file (`…-v2.md`) with `record_version: 2` and `supersedes: {record_id, record_version: 1}`. `supersedes` names the same `record_id` and the version just before the new one. Every version stays public.
- A new version must include a section headed `## What changed from version N` that quotes, word for word, every passage it changed or removed, with the new text and the reason.
- Only the original preparer issues new versions.
- **The institution answers with an Authority Response** (`03-Authority-Response.md`), filed beside the record. It never replaces the record. Readers see the original and every response together.

---

# APPENDIX A1 — Registration Card v1.0.2
## Registration Card

*Form v1.0.2 · 2026-12-26 · Published for independent review · Not adopted · For use with proposed Core Requirements v1.0.2 · Vocabulary: VOCAB.yml v1*

A registration card identifies an institution and the powers it holds. It does not measure those powers or state whether they conform. Each [Power Evaluation](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/02-Forms/05-Power-Evaluation.md) is a separate record, attached to one power on the card. A card may be made, accepted into the registry and kept on its own, without an evaluation or witness statement. It may later have one evaluation or many; their absence is not a finding. Registration identifies; it does not assess.

This is an observed record, not evidence that the institution has adopted the framework. Use the [combined form](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/02-Forms/01-Registration.md) for an adopting authority's own authorization until the split authorization procedure is reviewed.

### Three rules that apply to every answer

1. **Three possible answers, never a guess.** Every factual field is one of:
   - a **value with its source**, written as `value [S3]`;
   - **UNKNOWN**: the available evidence does not establish the answer. This includes information that could not be found, could not be accessed, or could not be verified;
   - **NONE EXISTS**: evidence establishes that it is absent, such as no expiration date or no external stop. A failed search is not enough.

   **Never invent a value.** "NONE EXISTS" is often the most important finding in a record.
2. **Every number needs a source.** Any figure — a count, a percentage, a dollar amount, a date, a duration — carries a source tag like `[S3]` **in the same sentence**. In a table, the row's Source column covers the whole row. An untagged number is flagged by the checker.
3. **Roles, not names.** Refer to people by role or title ("the Director", "the arresting officer"). Use public sources and your own first-hand observation only. An office that only one person holds (the Sheriff, the Mayor, the County Executive) identifies that person, so conduct is attributed to the office or the institution ("the Sheriff's Office", "the county"), not to the officeholder. A court decision cited in a record carries a source tag like any other fact.

### Start with the institution, then list its powers

You probably know the institution: "the county jail," "the police department," "the credit bureau." That's where you start.

Then ask what it can actually do to people. Each **yes** below is a separate **power**, and each gets a stable ID on the card. A separate Power Evaluation can be prepared for any of them.

- Can it charge you money: fines, fees, or prices you can't avoid? → `fines_fees_or_charges`
- Can it arrest, detain, or confine you? → `arrest_detention_or_confinement`
- Can it use physical force on you? → `use_of_force`
- Can it inspect, search, watch, or track you? → `inspection_search_or_surveillance`
- Does it collect or keep information about you? → `data_collection_or_records`
- Does it score, rank, rate, or classify you in ways others rely on? → `scoring_ranking_or_classification`
- Does it decide whether you get a benefit, service, or allocation? → `benefits_eligibility_or_allocation`
- Does it decide whether you may do something (license, permit, access)? → `licensing_permits_or_access`
- Does it set rules, standards, or prices others must follow? → `rules_standards_or_prices`
- Can it take, restrict, or decide the use of property or land? → `property_land_or_seizure`
- Can it remove a child or person, or decide custody or placement? → `removal_custody_or_placement`
- Does it control people's work, or discipline them? → `employment_or_discipline`
- Does it control what information people can see, or how it's shown? → `information_control_or_visibility`
- Anything else it can make you do, or stop you doing? → `other`

**Indirect power counts.** A credit score that lenders build into their decisions is a power of the credit bureau. So is a ranking that steers what millions of people see, even if nobody is ordered to do anything. Describe the function on the card; evaluate its authority basis in B3 of a Power Evaluation.

### Classification and delivery

Use the [classification key](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/Classification-Key.md) to describe the institution's sector and main function. Copy the sector from its actual institution type, use UNK for unknowns and OTH only when known but no code fits. Derive the call number from the sector, function and card serial; the AI uses NNNN for a new unregistered institution. Reuse a confirmed existing card's number on later drafts. The registry alone assigns a real serial on intake and updates every link together. Retain former call numbers on a revision. Classification is not a finding.

A witness interview can prepare a card before handing over a linked statement, using the safe institutional identity and verified public or first-hand structural facts only. It does not reproduce the witness's allegation as a power or finding. If no power can be established, keep `powers: []` and A6 UNKNOWN. If the institution cannot safely be identified, return only the statement.

Look for an existing card before creating a new one. Compare the exact holder, legal entity and place; look for earlier names and records too. If the registry cannot be searched or the match is uncertain, say so and leave the number unassigned. A card requested on its own is delivered as a standalone Markdown file. Deliver the card and selected evaluations or shareable statement in one [record packet](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/02-Forms/Record-Packets.md), keeping the full individual records within it. An existing card is included unchanged; never assign a new serial or overwrite it.

### Saving the card

Use the registration ID and filename convention `SCBP-REG-NNNN-{SUFFIX}.md`; NNNN is a draft placeholder. Give the powers stable local IDs P1, P2 and so on. Never renumber them or reuse an ID for a different function. An evaluation pins this card's ID and version. If the card changes, issue a new version of the card without changing any evaluation. Readers can see which version an evaluation used. Keep earlier versions rather than silently replacing them. An older combined record is not itself a split card. Keep it unchanged and use a new draft ID for a split reassessment, documenting the earlier record it draws on; do not reuse the same ID and version for a different format.

A witness statement can refer to the card ID and power ID without referring to an evaluation, and can still be made without either. A response to the card names this card and exact version; a response to an evaluation names the evaluation and its exact version. No filing, publication, operative stop or adoption follows from making a card.

### Checks before publishing

Each file says what was checked, and nothing more. The front matter field `checks` records it, and the **Status** line in *At a glance* says it in words. Use exactly one of these three, filling in the dates:

| `checks.status` | What must be true | Status line |
|---|---|---|
| `draft` | Nothing beyond the drafting. Every new record starts here. | Draft, not for publication. Its sources have not yet been checked against what it says. |
| `ai_reviewed` | At least one independent review made with the [AI Record Review Bundle](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md), in a new conversation the person opened (`kind: separate`), by the other of Claude and ChatGPT (not the one that drafted the record), able to open web pages, and every finding resolved (`open: 0`). A self-review or a reviewer the drafting assistant started does not count. | Draft, not for publication. An independent AI assistant reviewed it for errors on [date], and every finding was resolved. A person has not yet checked its sources. |
| `source_checked` | A person opened every source and checked every specific fact (each date, amount, count, quotation and case) against it. No source in Part C is still `unverified`. | A person checked every specific fact against its cited source on [date]. Corrections are welcome[: contact or address]. |

For `source_checked`, add "An independent AI assistant also reviewed it for errors." after the first sentence if that was done. A finding counts as resolved when the claim was corrected from its source, changed to UNKNOWN, reworded, removed, or kept with the source's own words quoted to show it is right.

**Right of reply (recommended).** For a record about a private company, nonprofit or other organization that is not a government, send the organization the finished card or evaluation and the Authority Response Form before you publish, and give it at most 30 days to reply. Record it in `checks.right_of_reply`. If no reply came, add a line under the Status line: "Sent to the institution for reply on [date]; no response was received by [date]." The [Right of Reply Guide](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/Right-of-Reply-Guide.md) explains who sends it, where, and what to keep. This step is recommended, not required; whether it should be required is being put to legal counsel.

A card may be independently accepted without any attached record, once intake is operating and its identity and sources have been checked. See the [planned registry intake procedure](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/04-Registry/README.md). Don't publish a record that is still a draft. A banner that warns readers the record may contain invented facts does not make it safe to publish; checking the facts does.

### Template

Copy the block into a new file. Keep sources and check status separate from each evaluation. Do not put findings or stop-path decisions on the card.

```
---
record_type: observed
# This split format is for observations; use the combined form for an adopting authority's authorization.
record_id: SCBP-REG-NNNN-{SUFFIX}
# Stable identifier for this registration. Keep NNNN until registry acceptance; AI never allocates a number.
# SUFFIX = short tag for institution + place.
record_version: 1
# Version of this file's record. Increase by 1 for each revision.
supersedes: NONE
# NONE for version 1. Later versions: {record_id: <this same record_id>, record_version: <the version just before>}.
# Keep the old version; if published, preserve it beside the new one.
record_url: NONE
# Optional direct URL to the published registration. NONE if unpublished or no URL is available.
# This does not imply BPF received, reviewed, or accepted the record.
form: {name: registration_card, version: v1.0.2, date: 2026-12-26}
# The form version used. Leave as written.
core_requirements: {version: v1.0.2, date: 2026-12-26}
# The Core Requirements version the record is measured against.
bundle: NONE
# NONE | {version: x.y.z, date: YYYY-MM-DD} if made with the AI bundle
vocab_version: v1
# The VOCAB.yml version whose values this record uses.
prepared_by: person
# person | ai_assisted | authority
ai_tool: NONE
# NONE | name of the AI assistant used
prepared_date: YYYY-MM-DD
# The date the record was made.
sources_checked_date: YYYY-MM-DD
# The date the sources were last read.
checks:
  status: draft
  # draft | ai_reviewed | source_checked. Say only what was actually done (see "Checks before publishing").
  ai_reviews: NONE
  # NONE, or one line per AI review:
  #   - {kind: separate, tool: "name of the reviewing assistant", date: YYYY-MM-DD, findings: 0, open: 0}
  # kind: self = the drafting assistant reviewing its own record; agent = a reviewer the drafting
  # assistant started itself; separate = a new conversation the person opened in another assistant.
  # Only separate reviews count toward ai_reviewed.
  # open = findings not yet fixed, removed, or answered with the source's own words.
  person_check: NONE
  # NONE | {date: YYYY-MM-DD}: the date a person checked every specific fact against its cited source.
  right_of_reply: NONE
  # Recommended for organizations that are not governments. NONE, or
  # {sent: YYYY-MM-DD, deadline: YYYY-MM-DD, response: none | received}. See the Right of Reply Guide.
institution:
  name: ""
  # The name people know it by.
  legal_entity: ""
  # The legal entity that holds the powers, or UNKNOWN.
  related_entities: NONE
  # Parent, subsidiaries, contractors whose figures you cite, or NONE.
  type: government
  # See VOCAB.yml institution_type.
  country: ""
  # Where it operates.
  region: ""
  # State or province, or NONE.
  locality: ""
  # City or county, or NONE.
  official_url: ""
  # Its own website, or UNKNOWN / NONE EXISTS.
classification: {sector: GOV, function: UNK, call_number: GOV-UNK-BPF-NNNN, former_call_numbers: NONE}
# Descriptive call number; derive from sector, function, and serial. UNK = unknown.
adoption_status: not_adopted
# adopted | not_adopted | UNKNOWN
powers:
  - power_id: P1
    # P1, P2, P3... one entry per power you record. Never reuse an ID for a different power.
    short_name: ""
    # Plain words, e.g. "arrests", "water shutoff", "credit score".
    category: other
    # Which kind of power: see the plain questions above (e.g. fines_fees_or_charges).
---

> **Structural record.** Based on public sources and/or the preparer's own observation. People are referred to by role or title. This record describes structure, not guilt. Adjudicated or admitted facts are kept separate from allegations.

# [Institution name] — Registration Card

## At a glance

- **What it is:** one sentence.
- **Powers found:** one sourced line for each power, with its stable ID.
- **Status:** a matching status line from Checks before publishing.

## PART A — The institution

A1. **What it is, in one paragraph.** What it does to or for people, in plain words.
A2. **Legal basis.** The law, charter, contract, or ownership under which it acts. [S#]
A3. **Who controls it.** Owners, board, parent body, or elected officials, by role. [S#]
A4. **Related entities.** Parent, subsidiaries, contractors, or vendors that carry out its powers. State which entity each figure in this record belongs to.
A5. **Adoption.** Has it adopted the Core Requirements? (adopted / not_adopted / UNKNOWN) [S#]
A6. **Powers found.** List each power with its ID (P1, P2…) and one line each. Give one sourced description of each power found. If none can be established, write UNKNOWN and set powers: []. A missing evaluation is not a finding.

---

## PART C — Sources

Number every source; tag claims in the text with these numbers.

| ID | Kind (quote / data_point / first_hand) | Title or description | Link | Where in it (page, section, table) | Quote (for kind = quote) | Verified? (yes / tool_text / unverified) |
|---|---|---|---|---|---|---|
| S1 | | | | | | |

- A **quote** proves a statement. Copy the passage word for word.
- A **data_point** supports a number or table cell. Give the location; no quote is needed, except as below.
- **Claims about money, court cases or wrongdoing need a quote.** Any sentence or table row that states an amount of money, names a court case, or says that something was settled, penalized, fined, alleged, charged or decided by a court must cite at least one `quote` source with the source's exact words, so anyone can see at once whether the source says what the record says. The checker treats a missing quote as an error from form v1.7.
- **Verified:**
  - `yes`: you read the original;
  - `tool_text`: a tool returned the exact page text;
  - `unverified`: you only saw a summary.
- **Link:** for a Bounded Power Framework document, write `BPF: <document name>`.
- **Names:** a person's name may appear in a source title or link only where it is needed to find the source, never in the text of the record.

*The checker confirms that every number has a source tag. It cannot confirm that the source actually says it. Before you rely on or publish a record, check the sources yourself.*

---

## PART D — Honesty assertions

- [ ] Every number has a source tag.
- [ ] Nothing was invented. Where the evidence did not establish an answer, I wrote UNKNOWN. Where evidence showed something is absent, I wrote NONE EXISTS.
- [ ] Public sources and first-hand observation only. Nothing private, leaked, or speculative.
- [ ] People are referred to by role or title.
- [ ] Adjudicated or admitted facts are kept separate from allegations.
- [ ] I made this record in good faith, as a structural description, not an accusation.

Preparer (optional): name or stable handle, or anonymous. Relationship to the institution (optional).
```

### Corrections

Only the original preparer issues a new version: increase `record_version` by one, set `supersedes` to the prior card ID and version, and include `## What changed from version N`, quoting changed or removed passages, the new text and reasons. The card identifies powers; disagreements over an evaluation belong beside that evaluation.

---

# APPENDIX A2 — Power Evaluation v1.0.2
## Power Evaluation

*Form v1.0.2 · 2026-12-26 · Published for independent review · Not adopted · For use with proposed Core Requirements v1.0.2 · Vocabulary: VOCAB.yml v1*

A Power Evaluation measures one power on a [registration card](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/02-Forms/04-Registration-Card.md) against the Core Requirements. The card describes the institution and identifies its powers. The evaluation reports evidence, limits and findings for just one power. Neither is a verdict or an authorization.

Use this form for an outside observation. An adopting authority's authorization continues to use the [combined form and Part E](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/02-Forms/01-Registration.md) pending a separate review of that procedure. Do not make commitments for the institution.

### Identity and versions

Copy the card's ID, exact version, institution identity and the chosen power ID, short name and category. `card_ref` pins the exact version. The evaluation has its own record ID: the card ID followed by `-P1-E1`, using the actual power ID. A different preparer's evaluation can sit beside it with a distinct evaluation number, not replace it. Use E1 for a new local draft unless an existing evaluation uses it; agree a unique ID before publication. IDs containing NNNN are local placeholders, not globally assigned identities. Filename matches the evaluation record ID, adding `-v2` and so on for later versions.

Deliver this evaluation and its exact card in one [record packet](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/02-Forms/Record-Packets.md), even when the person asks for many powers. The individual records retain their own identity and checks. Keep the complete sources and checks in this record; copy a source from the card where a fact is relied on and verify it again. Source IDs are local to each file. The card's source-check status does not transfer to the evaluation or vice versa. The card itself may remain unchanged when another evaluation is added. Reports link to the card ID and power ID; a response to a finding names the evaluation ID and exact version in `response_to`. A [Stop Trigger Record](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/02-Forms/06-Stop-Trigger.md) may be attached to the power independently of this evaluation. No new intake, review or stop power follows from making a file.

### Three rules that apply to every answer

1. **Three possible answers, never a guess.** Every factual field is one of:
   - a **value with its source**, written as `value [S3]`;
   - **UNKNOWN**: the available evidence does not establish the answer. This includes information that could not be found, could not be accessed, or could not be verified;
   - **NONE EXISTS**: evidence establishes that it is absent, such as no expiration date or no external stop. A failed search is not enough.

   **Never invent a value.** "NONE EXISTS" is often the most important finding in a record.
2. **Every number needs a source.** Any figure — a count, a percentage, a dollar amount, a date, a duration — carries a source tag like `[S3]` **in the same sentence**. In a table, the row's Source column covers the whole row. An untagged number is flagged by the checker.
3. **Roles, not names.** Refer to people by role or title ("the Director", "the arresting officer"). Use public sources and your own first-hand observation only. An office that only one person holds (the Sheriff, the Mayor, the County Executive) identifies that person, so conduct is attributed to the office or the institution ("the Sheriff's Office", "the county"), not to the officeholder. A court decision cited in a record carries a source tag like any other fact.

### Checks before publishing

Each file says what was checked, and nothing more. The front matter field `checks` records it, and the **Status** line in *At a glance* says it in words. Use exactly one of these three, filling in the dates:

| `checks.status` | What must be true | Status line |
|---|---|---|
| `draft` | Nothing beyond the drafting. Every new record starts here. | Draft, not for publication. Its sources have not yet been checked against what it says. |
| `ai_reviewed` | At least one independent review made with the [AI Record Review Bundle](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md), in a new conversation the person opened (`kind: separate`), by the other of Claude and ChatGPT (not the one that drafted the record), able to open web pages, and every finding resolved (`open: 0`). A self-review or a reviewer the drafting assistant started does not count. | Draft, not for publication. An independent AI assistant reviewed it for errors on [date], and every finding was resolved. A person has not yet checked its sources. |
| `source_checked` | A person opened every source and checked every specific fact (each date, amount, count, quotation and case) against it. No source in Part C is still `unverified`. | A person checked every specific fact against its cited source on [date]. Corrections are welcome[: contact or address]. |

For `source_checked`, add "An independent AI assistant also reviewed it for errors." after the first sentence if that was done. A finding counts as resolved when the claim was corrected from its source, changed to UNKNOWN, reworded, removed, or kept with the source's own words quoted to show it is right.

**Right of reply (recommended).** For a record about a private company, nonprofit or other organization that is not a government, send the organization the finished card or evaluation and the Authority Response Form before you publish, and give it at most 30 days to reply. Record it in `checks.right_of_reply`. If no reply came, add a line under the Status line: "Sent to the institution for reply on [date]; no response was received by [date]." The [Right of Reply Guide](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/Right-of-Reply-Guide.md) explains who sends it, where, and what to keep. This step is recommended, not required; whether it should be required is being put to legal counsel.

Don't publish a record that is still a draft. A banner that warns readers the record may contain invented facts does not make it safe to publish; checking the facts does.

### Template

Copy the block into a new file. Complete it for one power only. The B1–B11 questions are the full combined-form substantive questions; the split changes the record structure, not the tests. In B11 a report's `record_id` refers to the card, not this evaluation.

```
---
record_type: observed
# This split format is for observations; use the combined form for an adopting authority's authorization.
record_id: SCBP-REG-NNNN-{SUFFIX}-P1-E1
# Stable evaluation identifier. Copy the card ID, then append the power ID and evaluation number.
# SUFFIX = short tag for institution + place.
record_version: 1
# Version of this file's record. Increase by 1 for each revision.
supersedes: NONE
# NONE for version 1. Later versions: {record_id: <this same record_id>, record_version: <the version just before>}.
# Keep the old version; if published, preserve it beside the new one.
record_url: NONE
# Optional direct URL to the published registration. NONE if unpublished or no URL is available.
# This does not imply BPF received, reviewed, or accepted the record.
form: {name: power_evaluation, version: v1.0.2, date: 2026-12-26}
# The form version used. Leave as written.
core_requirements: {version: v1.0.2, date: 2026-12-26}
# The Core Requirements version the record is measured against.
bundle: NONE
# NONE | {version: x.y.z, date: YYYY-MM-DD} if made with the AI bundle
vocab_version: v1
# The VOCAB.yml version whose values this record uses.
prepared_by: person
# person | ai_assisted | authority
ai_tool: NONE
# NONE | name of the AI assistant used
prepared_date: YYYY-MM-DD
# The date the record was made.
sources_checked_date: YYYY-MM-DD
# The date the sources were last read.
checks:
  status: draft
  # draft | ai_reviewed | source_checked. Say only what was actually done (see "Checks before publishing").
  ai_reviews: NONE
  # NONE, or one line per AI review:
  #   - {kind: separate, tool: "name of the reviewing assistant", date: YYYY-MM-DD, findings: 0, open: 0}
  # kind: self = the drafting assistant reviewing its own record; agent = a reviewer the drafting
  # assistant started itself; separate = a new conversation the person opened in another assistant.
  # Only separate reviews count toward ai_reviewed.
  # open = findings not yet fixed, removed, or answered with the source's own words.
  person_check: NONE
  # NONE | {date: YYYY-MM-DD}: the date a person checked every specific fact against its cited source.
  right_of_reply: NONE
  # Recommended for organizations that are not governments. NONE, or
  # {sent: YYYY-MM-DD, deadline: YYYY-MM-DD, response: none | received}. See the Right of Reply Guide.
card_ref: {record_id: "SCBP-REG-NNNN-{SUFFIX}", record_version: 1}
# Exact card version, not the latest by default.
institution:
  name: ""
  # The name people know it by.
  legal_entity: ""
  # The legal entity that holds the powers, or UNKNOWN.
  related_entities: NONE
  # Parent, subsidiaries, contractors whose figures you cite, or NONE.
  type: government
  # See VOCAB.yml institution_type.
  country: ""
  # Where it operates.
  region: ""
  # State or province, or NONE.
  locality: ""
  # City or county, or NONE.
  official_url: ""
  # Its own website, or UNKNOWN / NONE EXISTS.
adoption_status: not_adopted
# adopted | not_adopted | UNKNOWN
powers:
  - power_id: P1
    # P1, P2, P3... exactly one entry matching the card power.
    short_name: ""
    # Plain words, e.g. "arrests", "water shutoff", "credit score".
    category: other
    # Which kind of power: see the plain questions above (e.g. fines_fees_or_charges).
    authority_basis: direct
    # direct | indirect_a_operationalized | indirect_b_directive_control | influence_only | UNKNOWN (see B3)
    uses_force_or_confinement: UNKNOWN
    # yes | no | UNKNOWN
    minor_power_claimed: no
    # Observed record; do not claim minor authorization.
    findings:
      # Copy from the B4 table: conforming | not_conforming | not_demonstrated | not_applicable
      # NONE EXISTS -> not_conforming;  UNKNOWN -> not_demonstrated
      authorization: not_demonstrated
      maximum_term: not_demonstrated
      harm_thresholds: not_demonstrated
      stop_paths: not_demonstrated
      ending_plan: not_demonstrated
      remedy: not_demonstrated
      data_limits: not_demonstrated
      visibility: not_demonstrated
      floors: not_demonstrated
      evasion: not_demonstrated
---

> **Structural record.** Based on public sources and/or the preparer's own observation. People are referred to by role or title. This record describes structure, not guilt. Adjudicated or admitted facts are kept separate from allegations.

# [Institution name] — Power Evaluation — [short name]

## At a glance

- **The power:** what it can do to people.
- **What stands out:** the main findings, in words.
- **Not yet known:** what the evidence could not establish and why.
- **Status:** a matching status line from Checks before publishing.

## Power P1 — [short name]

**B1. What it can do to people.** Describe the function, not the category. What can it compel, restrict, take, require, or prevent?

**B2. Who and where.** Which people, in what territory? Roughly how many? Who is affected without choosing to be (non-participants)? [S#]

**B3. Authority basis.** Choose one and explain:
- `direct`: it acts on people itself;
- `indirect_a_operationalized`: others build its output into decisions that bind people, or people can't avoid it without material cost. Name who relies on it, and give the evidence strength on the Causation Ladder (tier 1–7; tier 5 or stronger is needed for a finding);
- `indirect_b_directive_control`: at its scale, its defaults, rankings, filtering, or control of information steer behavior as an order would;
- `influence_only`: neither applies, so this is recorded for watching only.

**B4. Observed vs required.**

Each "Observed" cell holds a `value [S#]`, **UNKNOWN**, or **NONE EXISTS**. "Required" summarizes the Core Requirement. "Finding" is one of: conforming / not conforming / compliance not demonstrated / not applicable.

| Requirement | Required (Core rule) | Observed | Finding |
|---|---|---|---|
| Authorization | Authorized separately and narrowly, for one function, by an independent body that heard affected people, on a public record. The institution does not decide the size of its own power: it cannot widen the grant, and ambiguity about its scope goes to an independent body and a public log. Required open limits and deadlines are set in advance with reasons on the public record. Use B8 to record the pre-authorization evidence comparing feasible smaller units and showing the smallest capable unit, independent redundancy, coordination, limits on structures and interfaces, and resource caps, subject to 3.A.4 (3.A.1, 3.A.2, 3.B.1–5, Interpretation, 7.3) | | |
| Maximum term | Expires on a set date. Demonstrated minor powers, including the independent low-harm finding, at most 5 years, including first authorization. Other powers at most 2 years for force, confinement, hard-to-reverse effects, broad reach, new or untested operation, significant uncertainty, or first authorization; otherwise 5 years, up to 10 only with the independent confirmation in 7.2. A power created or activated by an emergency expires within 90 days. Renewal is never automatic: it is decided on evidence by an independent body, and the same body decides no more than two in a row. Repeated crossings, stops, recurring Floor violations or repeated protective failures bar renewal unless the cause is independently shown removed and actual correction verified; stop path failures require timely repair and retest (1.6, 3.A.2, 3.E.1–3.E.3, 7.2) | | |
| Harm thresholds | Published, measurable, set by the authorizing body, not dependent on the institution's own findings; crossing one stops the operation. Harm classification and combined harms across authorities are assessed in B4a; indicators of slowly accumulating harm, independently set warning conditions and corrective action are defined, and harm to non-participants has stricter limits. For a protective power, also observable indicators of failure to protect, independently verifiable (3.A.5, 3.A.6, 3.A.11, 3.C.2) | | |
| Stop paths | Tested paths meeting independently set harm-based cessation limits, under refusal to cooperate (including existing lawful independent access, resources, activation, verification and fallback routes) and with no shared failure leaving operations running and all stop paths disabled, at least one held by a body the institution neither funds, appoints, nor can remove. A report of a defined stop condition pauses immediately, without penalty; pathway signals use independent confirmation and bounded clocks. Stop paths remain effective during transition. Affected people have an independently counted petition path to early review, and a separate path for patterns of harm reports (3.A.7, 3.C.1, 3.C.3, 3.C.6, 3.E.5) | | |
| Ending plan | A documented way to end the power safely within an independently set maximum time, with resources and feasible transfer or retirement of records and functions. Effects are traced and undone; irreversible effects are prevented, subject to 3.D.2. Exit is rehearsed before operation and periodically (minor-power exception); cessation or handoff is independently verified (3.A.7, 3.A.9, 3.C.1, 3.C.8, 3.D.1, 3.D.2, 3.E.6) | | |
| Remedy | A funded, independent remedy route for each power and independently verified financial assurance proportionate to the harm; minor status alone does not reduce them; show the independent low-harm finding under 3.A.4 and separate serious-harm determination. A minor power independently found by its authorizing body on the public record not capable of serious harm may meet 3.A.10 with a named outside complaint route able to require correction and compensation and ordinary liability insurance covering the assessed harms; both survive ending. If the finding is absent or unclear, or minor status is lost, full duties apply. More than one independent route is required for serious harm or uncertainty; remedies and assurance survive ending (3.A.10) | | |
| Data limits | Stated retention periods, no longer than the power's term unless re-justified; 20-year ceiling; 10 years for biometrics; deletion records; accountability records kept independently; people told of any exposure of their data (2.D.12–2.D.14, 3.C.2, 7.6) | | |
| Visibility | An ordinary person can learn, without a specialist, what it may do, when it expires, what stops it, who renews it, and whether it has grown (1.7, 3.B.9). Each withheld detail states its reason and an expiry no later than the power's term, and can be reviewed by an independent body (3.B.9). Decision inputs are declared (5.3). Thresholds, stop signals and their outcomes are on a public record (7.4, 7.5) | | |
| Floors | See B6 (Part II) | | |
| Evasion | Not split, outsourced, laundered through vendors or bought data, or using proxies (Part IV). Has not grown in practice beyond what was granted (3.B.1, 5.4) | | |

How findings work:
- **NONE EXISTS** for a required item means **not conforming**.
- **UNKNOWN** means **compliance not demonstrated**, which is not proof of a violation.
- **Rows that cite several rules.** Answer each part in the Observed cell. The row is **not conforming** if any part is shown not met, **compliance not demonstrated** if no part is shown not met but any part is UNKNOWN, and **conforming** only if every part is met or does not apply. For example, a power with no expiry date at all is not conforming on Maximum term, and its renewal rules do not need to be found.
- **What does not change a finding** (1.4): good intentions, expertise, reputation or track record, popularity, a claim to act for others' benefit, good results, long use, the absence of visible failure, or larger powers elsewhere.
- **Emergency powers** (1.6): a power created or activated by declaring an emergency has a 90-day limit. A standing power that can be used without a declared emergency is an ordinary power. Record any declaration, its date and its renewals in the Maximum term Observed cell.
- **Maximum term** needs a set date on which the power stops unless affirmatively renewed (3.E.1). A required periodic review, an officeholder's term, a funding cycle, or a sunset that ends the power only if someone votes to end it is not an expiry date.
- **Visibility** is judged on whether people can learn the facts. If a power has no expiry date and the public record says so plainly, visibility can still be conforming; the failure belongs in the Maximum term row.
- **Numbers that come from the Core Requirements themselves** (48 hours, 20 years) are tagged with a source row `BPF: Core Requirements v1.0.2 (2026-12-26)`.
- **Causation Ladder:** a finding needs tier 5 or stronger, meaning tiers 1 to 5. Tier 1 is the strongest.
- **Sources in this table:** it has no Source column, so tag every number in an Observed cell with its source.
- **Limits that are not thresholds**, such as a cap on fines or a target the institution sets for itself, go in the Harm thresholds Observed cell. They meet 3.A.5 only if set by the authorizing body with all five parts and a stop condition.

**B4a. Harm pathways and combined effects (3.A.4–6, 3.A.10).** Repeat a row for each material pathway within each harm category (including failure to protect, error, omission, misuse, and downstream effects). Assess every category; UNKNOWN where evidence is missing, or not_applicable with a reason. Record affected people or living systems, plausible severity, scale, duration, time to reversal, uncertainty, vulnerability (including childhood and dependency) and distribution; the classification is serious, low, other, unknown, or not_applicable. For low harm, identify the independent decision and reasons, not merely absence of serious-harm evidence. An outside observer's assessment is diagnostic; it is not an authorizer's decision. Use references to exact power/authority identities where known, common exposure and time windows, appropriately comparable measures or justified causal evidence, other contributors and interactions, independent verification and constraints; record UNKNOWN rather than invent attribution or assume capacity. Multiple powers or jurisdictions do not erase combined harm; no new authority over others follows. Identify stricter non-participant limits and link applicable warning/correction/stop paths. A Floor is never waived by classification. For a demonstrated minor power, the same short harm assessment may support several entries. Cite it rather than repeating it (3.A.4).

| Category | Pathway, people and evidence | Severity, scale, duration, reversal, uncertainty | Other powers, combined effect and time window | Classification | Independent evidence/decision and source |
|---|---|---|---|---|---|
| bodily | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| psychological | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| economic | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| ecological | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| informational | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| communicative | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| agency | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| generational | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |
| non_participant | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |

**B5. Stop paths that actually exist.** List every real way this power, or part of it, can be stopped. Record every path that exists. If nothing can stop the power as a whole, say so. This is an evidence question, not relief from the required independent stop paths.
- A path with several stages takes the independence of the body with the final say. If the institution issues the final order, the path is `not_independent`.
- For a court-supervised agreement, consent order or decree, give in the text its end condition and any move to end, withdraw or defund it.
- Paying, complying, or giving up is not a stop path.
- Count only paths available under current law. A legislature or other body counts as a whole-power stop path only if it is independent of the institution and has an existing, usable procedure that can stop the power within a defined time, for example a sunset vote that must take place, or a standing review body with power to end it. The general ability to pass a new law, or to abolish the institution, does not count. If only a new law could stop the power as a whole, answer **NONE EXISTS**. The same applies when the only way is to abolish the institution.
- If a holder is partly independent (for example, appointed by a related body but relying on the institution's data), use `partly_independent` and explain.
- A body that appoints, directs, funds, or can remove the institution's leadership (a head of government over an agency, a parent company) is part of the same authority system, so its paths are `not_independent`. Removing a leader removes a person, not the power: note it in the text, not in the table.
- A lapse in required funding, such as an annual appropriation, suspends operations without ending the legal power. Note it in the text as a *suspension path*, not in the table.

| # | Stop path | What it can stop (whole_power / one_practice / one_case) | Held by (role) | Holder independent? (independent / partly_independent / not_independent / UNKNOWN) | Source |
|---|---|---|---|---|---|
| 1 | | | | | [S#] |

Statement: *Can anything stop this power as a whole?* — `yes, [path #]` / **NONE EXISTS** / **UNKNOWN**

*Whole power* means that a holder independent of the institution can, under current law, halt this power entirely, for example a court injunction against the whole program, or a state takeover under an existing statute.
- The general ability to pass a new law, or to abolish the institution, does not count. A sunset vote that must take place, or a standing review body with power to end the power, counts if its holder is independent of the institution.
- A vote by the institution's own governing body does not count, because that body is not independent of it.
- Forking or replacing the institution does not count. Note that kind of path in the text as a *replacement path*.
- If paths exist but no holder is independent, write `yes, [path #] — holder not independent`.
- For an `influence_only` power, write `not_applicable — influence only`.

Then answer in the text, each with a source:
- **Stop signals (3.C.3, 3.C.6).** Can a person who reports a defined stop condition trigger a pause at once, or only complain? For a pathway signal, who confirms the facts describe a pathway and within what limits, including substitution? Are there tests with elapsed times, scope and verified cessation, including through transitions? Are they protected from penalty or retaliation for doing so? What is the independently set maximum time to verified cessation, how does it relate to harm, and what tests show it is met under refusal to cooperate and foreseeable faults? Who has existing lawful authority, actual access, resources, independent evidence and control? Could one shared dependency disable all paths while an operation continues? If a path or verification fails, identify the available lawful independent protective route, required consequence, actual operation and dependent effects, independent verification, missed limits and unresolved risk (3.C.8). Write UNKNOWN or NONE EXISTS where supported. Do not count an order as cessation.
- **The people's path (3.E.5).** Can the people subject to the power force an early review, narrowing or ending, by a set and reachable threshold such as a petition, before a body other than the one that last authorized it? Who set the threshold, why is it attainable, did the body that would conduct the review confirm it before operation, does it depend on the authority's permission or cooperation, and how are distinct eligible participants counted independently without identifying them publicly? Separately, are independently set conditions and time limits for pattern-of-reports review recorded, and confirmed by the body that would conduct it before operation, with a named independent assessor, and with evidence of source independence and related harm, rather than treating reports as petition signatures?
- **Local stops and limits (3.B.4).** Can a central or higher body override or delay a stop made locally? Do limits on structures and direct interfaces preserve independent redundancy, stoppability, and replacement? Are increases subject to re-entry? Does each constituent power retain its own authorization and expiry even when the combined structure is renewed?
- **Essential functions (3.C.5).** If the power were stopped, would that itself breach a Floor for a person or living system, for example by cutting off water or medical care, or abandoning containment of an existing ecological hazard? If so, what separately lawful minimum protective function prevents that independent breach, and who controls it? Before authorization, identify competent independent alternate and substitute arrangements, lawful powers, resources and access, harm-based takeover limit and representative fault tests including simultaneous operator/oversight failure (3.A.9); do not count an untested promise. Distinguish actual verified independent control and delivery of the minimum from readiness, transfer orders or an unresolved failure. If both controllers fail, identify the lawful routes available, actual continuing harm and unmet minimum, evidence and clocks (3.C.8); no new power follows.

**B6. Floor checklist.** For each item, answer yes, no, UNKNOWN, NONE EXISTS, or not_applicable with a reason (for example, "not_applicable — the power uses no force"). A yes or no needs a source.

The Floors protect people and living systems. An organization may invoke due process (2.D.5) and no other Floor. If the power falls mainly on companies or governments, say so above the table and answer for the people it reaches. No accusation, conviction, classification or status takes a Floor away, so answer for people held, charged or convicted too (2.1). A child holds the Floors in their own right; check independently usable protections, age and capacity, caregiver conflicts and protection of safe care, not merely guardian consent. Where other law gives people more protection than a Floor, note it; the Floor is still the minimum. The data Floors (2.D.12–2.D.14) are judged in the Data limits row of B4 and in B7, so they are not repeated here. For the Ecological Floor, complete B6a; here yes means the applicable duties are met and no means at least one is not met. Record a known failure even when the irreversible boundary is UNKNOWN. See the separate evidence tests; no threshold, permit or claim of improvement is by itself a finding of conformance. Where a row asks several questions, answer each one, then say whether the Floor is met. The `floors` finding is `not_conforming` if any row shows a Floor is not met, `not_demonstrated` if none does but any is UNKNOWN, and `conforming` only if every row is met or not_applicable.

| Floor | Question | Answer | Source |
|---|---|---|---|
| Ecological (2.A.1) | Are the duties of the Ecological Floor met? Complete B6a for each affected system/pathway and aggregate its independent findings here. | | |
| Economic (2.B) | Does it make essentials conditional on compliance, or use control of essentials to get consent or a waiver of rights for something else? Do obligations grow because people can't pay, and is there a simple way to show inability to pay? Is there a path to pay off and get out? Does it use the least binding means, without creating dependency or debt that can't practically be undone? | | |
| Agency (2.C) | Are people told plainly, without asking, what is being done and how to challenge it? Do protections work without people having to advocate for themselves, and without cost, delay or complexity that defeats them? Can they report harm without forms or proof? Can they leave without penalty, loss of personhood or essential access, and seek return on the same lawful terms? For children, are explanation, private independent help, voice and protection available without caregiver/institution permission or forced departure from safe care? | | |
| Force (2.D.1) | Does it torture, treat people cruelly or degradingly, execute, or cause irreversible bodily harm other than as the least harmful way to stop an imminent threat of death or serious harm to others? If it uses force: is force separately authorized, the minimum necessary, never aimed at pain or injury, ended when its purpose is met, externally stoppable while used, documented, and independently reviewed? | | |
| Confinement (2.D.3) | If it detains or confines: only on one of the four grounds, each within its own limits: (a) an imminent threat of bodily harm, shown by specific facts observed at the time, including a health hold for infection or danger to self confirmed by an independent clinician; (b) bringing a person before an independent judicial officer within 48 hours, with custody pending trial only on individualized findings, under a maximum set by law, with review at least every 30 days, and never on a charge for which (c) does not permit confinement; (c) after a finding of responsibility with due process, for conduct that harmed or directly risked another person or their rights, another's property or funds (including an organization's or public funds), the course of justice in a specific proceeding, a Floor condition, or an animal through cruelty, with a maximum term fixed when imposed, continued only on independently reviewed individualized proof of necessity (at least every 30 days), narrowed or ended as soon as less restriction suffices, never for punishment or extended on a prediction; where the conduct harmed only property, funds or the course of justice, restitution, supervision and removal of access, and at most home confinement with monitoring unless a judicial officer finds on specific facts that nothing less would stop the harm; (d) a brief stop on individualized suspicion? Never on a prediction or risk score, for speech or belief, for a risk only to the person themself, for failure or inability to pay any amount (including as contempt), or for breaching a sanction for conduct that could not be met with confinement. Conditions add nothing beyond loss of liberty: no extraction of money, forced labor or humiliation. For children, last resort, shortest necessary time, prompt independent review, safe care, education, safe contact, confidential assistance and separation from detained adults subject only to the narrow best-interests exception? For protective placement, individualized evidence of imminent danger rather than caregiver poverty or belief alone (3.D.2)? Restitution repairs evidenced harm, with no forced victim reconciliation or imprisonment for declining a restorative process. | | |
| Cognitive integrity (2.D.4) | Does it intentionally destroy or permanently impair people's capacity for independent thought, communication or decision-making, or use psychological coercion, manipulation or forced mental alteration beyond recoverable limits? | | |
| Emergency medical care (2.D.2) | If it treats people without consent: only for incapacity plus imminent serious harm, with incapacity found by an independent clinician, and valid refusals honored? | | |
| Due process (2.D.5) | Can people challenge its actions before someone independent of it? Are its rules and enforcement criteria published, not secret? If liberty is at stake: is a lawyer available (free if needed), is silence protected, and is the hearing public and prompt? Is anyone punished under a rule made after the conduct, or tried again after a final verdict? Does the authority vary or threaten charges, sanctions or restrictions to obtain waiver of trial, silence, counsel, appeal or other protected rights? Compare actual offers and outcomes, with independently reviewable reasons for any fact-based difference; no inference from waiver or refusal. For children, are independent representation, age-appropriate hearing, private communication and non-identifying reasons provided as required (2.1, 2.D.5)? | | |
| Expression (2.D.9) | Does it punish or restrict lawful expression, belief, assembly, news reporting, or petitioning? Does it require approval before publication? Does it compel a person, including a child, to profess or renounce a belief, or condition care, standing, education or benefits on that choice? Distinguish noncoercive teaching. Does it treat expression as unlawful beyond the narrow list in 2.D.9, or treat criticism of an authority as unlawful? Does it ask, pressure or reward another party to remove, restrict or demote expression, and are those requests on a public record? | | |
| Equal treatment (2.D.10) | Do its burdens fall unequally by race, sex, religion, disability, language, or similar? Has that been reviewed? | | |
| Identification (2.D.11) | Does it compel identification, or identify people by surveillance, without individualized cause? | | |
| Search and seizure (2.D.15) | If it searches people, homes, devices, or belongings, or seizes property: only on individualized cause, with prior approval by an independent judicial officer except in an emergency? Is property returned, and never kept permanently without a finding of responsibility? | | |
| Movement (2.D.16) | Does it restrict where people may go, live, leave, or return, beyond the permitted grounds? | | |
| Entrapment (2.D.6) | Does it bind people indefinitely to obligations, surveillance, or classifications without periodic justification and a real way to challenge or leave? | | |
| Future generations (2.D.7) | Does it impose irreversible environmental, economic, or social burdens on future generations without renewal opportunities? | | |
| Communicative integrity (2.D.8) | Does it suppress or distort information people need to detect, report, or correct harm, or route harm reports through approval? Does it shut down, slow or block communication for a population, an area or a class of people? Does it monitor or list people because of their lawful expression, association or assembly? | | |

**Additional confinement, sanctions and restitution evidence (2.B.2, 2.D.3, 2.D.5, 2.D.15–16, 3.D.1–2).** For the 2026-12-29 working-draft revision, record in the existing B6 Economic, Confinement, Due process, Seizure and Movement rows as applicable, and B4 Ending plan: actual sanction purpose and design (including mixed retribution), separate grant and evidence of necessity, proportionality, alternatives, maximum, review and endpoint; independent responsibility, causal loss, actual repair, capacity and dependants, attainable discharge, fixed enforcement maximum, unmet loss and claimant notice, distinction between inability and deliberate evasion; initial and continuing ground, actual time elapsed, individualized findings, release at the fixed maximum, any genuinely new observed imminent threat and serial holds, release plan, actual release, and avoidable hard-to-reverse effects. Separate the lost-time qualification from all other effects; document remedy readiness. A promise or risk score does not prove necessity or actual release. Record missing evidence separately from confirmed violations. Neither a claimant’s preference nor a change of label grants power. Do not treat historical records as evaluated under the revision. Also verify the specific lawful obligation or harm, reproducible evidence connecting sanction amount and duration to purpose, actual earliest ending and no serial sanctions; claimant and dependants’ essentials, no transferred additional harm and preservation of distinct property-return, ecological and remedy duties; no operational use of discharged records, lawful retention and verified downstream cessation; advance institutional release readiness and timely individualized planning for foreseeable and unplanned confinement, with no protective-operation deferral; independent correction and remedy of wrongful lost liberty, not restored time. The express 1.1/3.D.2 qualification preserves the distinct 2.A.1 drinking-water provisions and all other safeguards.

**B6a. Ecological evidence schedule (2.A.1, 3.A.5–7).** Complete the eleven tests for each affected living system and material pathway, including animal testing and material effects on individual animals even without an ecosystem or species risk; repeat the group with a distinct identifier E1, E2, etc. Include effects through permitting, financing, buying and protective failure, across geographic and jurisdictional boundaries. If no pathway can be established, complete an UNKNOWN group; where independently evidenced no relevant ecological exposure, use not_applicable with a reason, not a blanket assumption. Use actual units, time windows and sources. Each test has its own finding, using B4 finding values. A reported condition is evidence, not automatic proof of the institution's contribution. An environmental quality criterion, permitted limit, program target and an independently defined irreversible boundary are distinct; do not infer one from another. Evidence of reversible harm or failure to repair must remain visible even if an irreversible boundary is UNKNOWN. Record when a corrective or stop duty is triggered, what actually happened and who verified it.

| Pathway ID | Evidence test | Observed evidence or UNKNOWN / NONE EXISTS | Finding | Sources |
|---|---|---|---|---|
| E1 | Affected system and condition | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Own contribution | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Combined contributions | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Reversible damage and repair | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Safe handling and disposal | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Animal welfare | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Animal testing | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Irreversible boundary | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Authorization and limits | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Warning and stop paths | UNKNOWN | not_demonstrated | UNKNOWN |
| E1 | Changed conditions and exceptions | UNKNOWN | not_demonstrated | UNKNOWN |

For each test, include:

- **Affected system and condition:** location/extent, upstream and downstream, current condition, baseline, trend, exposed ecosystem and people, monitoring method and uncertainty.
- **Own contribution:** quantity, concentration, load or other justified measure, frequency, duration, peaks and recovery time; causal evidence, direct or indirect pathways, uncertainty and independent verification.
- **Combined contributions:** other identified contributors, combined existing and foreseeable activity, independently set common accounting method, comparisons over equivalent time windows; no assumption of available capacity from missing evidence.
- **Reversible damage and repair:** what is damaged, measured extent, who bears costs, independently set repair outcomes, continued-damage limits and deadlines, reduction if repair is ineffective, actual recovery and independent verification. Payment alone is not repair.
- **Safe handling and disposal:** for a reasonably foreseeable serious ecological risk from abandonment, unsafe handling or disposal, identify the materials, lifecycle and harm pathways; applicable lawful duties and who bears costs; safe return, collection, transfer, treatment and final recovery or disposal capacity; independently assessed costs and provision secured at supply or other creation of risk; accessibility regardless of the final holder's ability or willingness to pay, including existing materials; protection and transfer of any funds through ending, failure or insolvency; evidence of actual safe handling or disposal and reevaluation. Identify any separately granted powers and their caps. Do not treat payment, a disposal contract, or an available facility as proof of safe completion. If not applicable, give independently supported reasons (2.A.1).
- **Animal welfare:** evidence of animals affected, numbers where known, severity and duration of suffering, independent assessment of necessary lawful purpose, alternatives (including non-animal methods), least harmful effective means, preventive pest management where relevant, limits, monitoring, verified correction and stop. A population-level finding does not settle individual suffering. State reason and evidence for inapplicability.
- **Animal testing:** identify whether the power conducts, authorizes, commissions, procures, finances, requires or conditions approval or supply on new animal testing, including through contractors and other jurisdictions. Identify use of living animals as test subjects, breeding, acquisition or killing for tests, purpose, scope, sources, and actual cessation and safe care on stop. Independently distinguish genuine veterinary care and noninterventional observation from testing. A claimed benefit, no alternative, minimal suffering or a legal requirement does not permit testing. Record known testing as not_conforming regardless of other ecological findings; use not_applicable only with supported reasons and UNKNOWN for unresolved evidence.
- **Irreversible boundary:** precise boundary for each risk, underlying independent science and setter, time to harm and remaining capacity or trajectory where evidence supports it. An unknown boundary is not a finding of crossing and does not excuse the separate authorization restriction for foreseeable irreversible loss.
- **Authorization and limits:** separately record permitting/quality criteria, operational limits and irreversible boundaries; independently set conditions, combined loads, proof before authorization, and whether a reasonably foreseeable irreversible risk with no defined threshold was withheld. For an outside observation, missing evidence is UNKNOWN; do not invent a grant or threshold.
- **Warning and stop paths:** warning conditions, correction deadlines and actual response, independent stop path and maximum time to verified cessation; tested safe continuity of separately lawful minimum protective functions for people or living systems; independently observed cessation and continuity, or an unresolved failure (3.C.8).
- **Changed conditions and exceptions:** reassessment of trend and combined contributions, actual pause/stop or NONE EXISTS if evidenced; every applicable condition of the specific drinking-water transition or survival-supply exception, or not_applicable with reason for that exception (not for the entire test if changed conditions matter).

Aggregate the applicable E-groups into the B6 Ecological row: **no — not met** if any test is not_conforming; **UNKNOWN** if no failure is evidenced but any remains not_demonstrated; **yes — met** only when every applicable test is conforming and all others are not_applicable with reason; **not_applicable — reason** only if all tests in all groups are not_applicable. Cite the evidence with the summary. A known failed ecological duty makes B4 Floors not_conforming even if another Floor or boundary remains unknown. Do not use these records as authorization or proof of causation.

**B7. Data.** What personal information does it collect, including by buying, receiving, or inferring it? For what purpose? For how long? Are deletions recorded? Are accountability records (force, complaints, discipline) kept outside its control, and are records a person relies on handed to them before destruction (2.D.14)? Has personal information been exposed, and were the people affected told (3.C.2)? Do its outputs, such as scores, lists or records, pass to others, and are they corrected or removed there when corrected or ended at the source (4.4, 4.6)? [S#]

**B8. Dependencies, growth, and evasion.** Vendors, contractors, data sources, and other institutions it relies on, or that rely on it. Any sign it is split up, outsourced, or using proxies to avoid limits? Does the institution, or a body that controls it, keep revenue from this power, and what share? Does it keep the proceeds of fines, fees, forfeitures or other penalties it imposes (3.B.6)? Does anyone who exercises the power, or decides on its authorization, renewal or review, hold a financial interest its decisions can affect, and is it disclosed (3.B.6)? Is the power held jointly with other institutions (3.B.3)? Does any law or obligation make the power hard to narrow or stop (3.A.8)? Then, for growth:
- Has the power grown since it was granted, in scope, duration, reach, speed, intensity, resources or opacity, or reached new people, places or systems (3.B.1, 5.4)? What numeric resource caps apply, what does it control in practice, and does the relief in 3.A.4 apply? A limit is not proof that it is kept (3.B.5).
- **Smallest capable unit and redundancy (3.B.2).** What is the smallest structure able to perform the function within the Floors? What feasible smaller alternatives were compared before authorization, and what independent evidence shows that none could perform the function within the requirements? Convenience and the absence of comparative evidence do not establish the smallest capable scale. Can independently controlled capacity provide or take over a necessary function, with actual transfer evidence? For an unavoidable single provider, is there a tested transfer to public or community control, or mutual aid each party may leave at will? Name common dependencies or control; two providers that fail together do not establish independent redundancy.
- **Coordination and scarcity (3.B.3–4).** Identify any coordinating power, its separate grant, constituent powers and terms. Record the independently set limits and reasons for the number of structures and direct interfaces; compare actual numbers. Can each party leave, can a power be replaced, and can a local stop be used without a higher body overriding it? A limit that prevents independent capacity or replacement fails its purpose. Record any increased limit and re-entry.
- **Dependency and replacement (3.B.7).** Does removal require another power to grow, rely on the old authority's cooperation, or require continued special effort? Does the power keep itself needed by solving problems it helped create?
- Does the problem it was created for still exist as first described, and is the power still in active use (3.E.4)? [S#]

**B9. Harms seen.** Documented harms, by category from VOCAB.yml `harm_category`. Label each as an adjudicated or admitted fact, as settled without admission (a regulator's findings in an order the institution agreed to without admitting them), or as an allegation. Then say, with sources:
- whether the same power or other related powers of the institution or different authorities have repeatedly violated a Floor or failed a protective function; complete B9a, distinguishing reports, verified common cause and actual correction from promises (3.D.5);
- whether the power puts harm on one group for another's benefit, or pays for harm while letting it continue (3.A.12);
- when it failed, whether it was narrowed or replaced, or instead given more scope, money or time, and whether correction finished within a set time (3.D.4, 5.6);
- whether a stop, threshold, reporting channel or audit was ever bypassed, disabled or ignored (5.7). [S#]

**B9a. Recurring harm and actual correction (3.A.5–6, 3.D.4–5, 3.E.2, 3.E.5, 5.6–7).** Record each distinct evidenced incident or alleged concern, not each duplicate report. Label evidence as confirmed, reported, disputed, or unknown, and give sources (a reported event or agency's stated finding is not automatically a confirmed BPF violation). Identify power and any related powers, including different authorities; evidence of common cause, exposure or dependency (or UNKNOWN); date/source of correction, deadline and what independently verified change occurred, if any. For a claimed correction plan, record the promise separately from evidence of execution and effect. For recurrence after correction, identify the persisting cause and required structural response separately from actual response. Repeated reports alone are not corroboration or confirmation. Keep identities private; link only safe evidence. If a distinct incident cannot be established, a single UNKNOWN row is acceptable; do not infer absence from missing evidence.

| Event / pattern | Evidence status | Power(s), related cause or exposure | Correction, deadline and source | Verified result, recurrence and source | Sources |
|---|---|---|---|---|---|
| UNKNOWN | unknown | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |

- Pattern finding and required structural consequence: UNKNOWN
- Actual response, cessation, correction and renewal evidence: UNKNOWN

**B10. Decision inputs and oversight.** What data, scores, rules, or criteria drive the power's decisions? Are they published or declared (5.3)? Who audits the power, and can outsiders evaluate it (5.1)? Where children are affected, identify the independent route they can safely use without permission or prescribed format, and its privacy safeguards (2.C.2, 2.D.5). Then:
- **Who decides what the power covers?** When its scope is unclear, does the institution settle it by its own reading, or does an independent body, with a public log (Interpretation, 1.5, 7.3, 4.8)?
- **Does restraint depend on one person?** Is there a point where only one official's judgment or character keeps the power within its limits (1.2)?
- **How were the overseers formed (3.A.3)?** Identify who was affected (including unorganized groups), how they could participate, the published selection and representation rules, conflict evaluation, replacement and independent challenge, and public record. Who controls each step? Is any oversight body unestablished because these conditions are not demonstrated? Record evidence or UNKNOWN; do not infer independence from the name of the body.
- **Are the overseers independent?** Do auditors, inspectors, advisory or checking bodies serve fixed terms, with funding the institution cannot cut, and with an independently set and published minimum cooling-off period before former staff serve on them, longer where continuing dependencies or conflicts compromise independence (3.A.3; Definitions: Independent)? Does the institution publish what its own monitoring finds? Before authorization, what independent body and harm-based time limit were set for reviewing a credible in-term loss of independence? What actually happened on failure, including substitution, pause or stop, and if both functions failed, the existing lawful protective route, actual effects, limits and independent record (3.A.3, 3.C.8)? Is there independent drift review at least yearly and on credible evidence of drift, and independent testing before a material change to a safeguard is used (3.B.8)? [S#]

**B11. Reports about this power (optional).** Witness reports you know of that name this record and this power: each report's ID, its type, and the part of this record it bears on (a stop path in B5, a row in B4, or a Floor in B6). List only reports you have seen. A list of reports is not a finding: the record shows how the power is built, and the reports show what it did to people. If you know of none, leave this out or write NONE KNOWN.

---

## PART C — Sources

Number every source; tag claims in the text with these numbers.

| ID | Kind (quote / data_point / first_hand) | Title or description | Link | Where in it (page, section, table) | Quote (for kind = quote) | Verified? (yes / tool_text / unverified) |
|---|---|---|---|---|---|---|
| S1 | | | | | | |

- A **quote** proves a statement. Copy the passage word for word.
- A **data_point** supports a number or table cell. Give the location; no quote is needed, except as below.
- **Claims about money, court cases or wrongdoing need a quote.** Any sentence or table row that states an amount of money, names a court case, or says that something was settled, penalized, fined, alleged, charged or decided by a court must cite at least one `quote` source with the source's exact words, so anyone can see at once whether the source says what the record says. The checker treats a missing quote as an error from form v1.7.
- **Verified:**
  - `yes`: you read the original;
  - `tool_text`: a tool returned the exact page text;
  - `unverified`: you only saw a summary.
- **Link:** for a Bounded Power Framework document, write `BPF: <document name>`.
- **Names:** a person's name may appear in a source title or link only where it is needed to find the source, never in the text of the record.

*The checker confirms that every number has a source tag. It cannot confirm that the source actually says it. Before you rely on or publish a record, check the sources yourself.*

---

## PART D — Honesty assertions

- [ ] Every number has a source tag.
- [ ] Nothing was invented. Where the evidence did not establish an answer, I wrote UNKNOWN. Where evidence showed something is absent, I wrote NONE EXISTS.
- [ ] Public sources and first-hand observation only. Nothing private, leaked, or speculative.
- [ ] People are referred to by role or title.
- [ ] Adjudicated or admitted facts are kept separate from allegations.
- [ ] I made this record in good faith, as a structural description, not an accusation.

Preparer (optional): name or stable handle, or anonymous. Relationship to the institution (optional).
```

### Corrections and responses

Only the original preparer issues a new version: increase `record_version` by one, set `supersedes` to the prior evaluation ID and version, and include `## What changed from version N`, quoting changed or removed passages, the new text and reasons. Use the [Authority Response](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/02-Forms/03-Authority-Response.md) for the institution's answer; it names this evaluation and its exact version. Keep earlier versions and responses beside the evaluation.

---

# APPENDIX B — Vocabulary v1
```yaml
# Shared vocabulary for BPF forms, bundle, and validator.
# One list per field. Forms, bundle, and validator must all use these exact values.
vocab_version: v1
vocab_date: 2026-12-23

record_type: [observed, authorization, example]   # example = generic worked example; figures tagged [EX] are illustrative
prepared_by: [person, ai_assisted, authority]
institution_type: [government, tribal, private_company, nonprofit, international, other, UNKNOWN]
adoption_status: [adopted, not_adopted, UNKNOWN]

# How a power counts as authority (Core Requirements, Definitions: Authority)
authority_basis: [direct, indirect_a_operationalized, indirect_b_directive_control, influence_only, UNKNOWN]

# Plain-language power categories (institution in, powers out)
power_category:
  - fines_fees_or_charges
  - arrest_detention_or_confinement
  - use_of_force
  - inspection_search_or_surveillance
  - data_collection_or_records
  - scoring_ranking_or_classification
  - benefits_eligibility_or_allocation
  - licensing_permits_or_access
  - rules_standards_or_prices
  - property_land_or_seizure
  - removal_custody_or_placement
  - employment_or_discipline
  - information_control_or_visibility
  - other

# Three-answer rule for every factual field
answer_special: [UNKNOWN, NONE EXISTS]

# Finding labels (Core Requirements, Force and Status; SCBP-03 Step 0.3b)
finding: [conforming, not_conforming, not_demonstrated, not_applicable]

# Requirement rows in the observed-vs-required table (fixed order)
requirement_rows:
  - authorization        # 3.A.1, 3.A.2
  - maximum_term         # 3.E.1, 7.2
  - harm_thresholds      # 3.A.5
  - stop_paths           # 3.A.7, 3.C.1
  - ending_plan          # 3.A.9
  - remedy               # 3.A.10
  - data_limits          # 2.D.12-2.D.14
  - visibility           # 3.B.9
  - floors               # Part II
  - evasion              # Part IV

floors: [ecological, economic, agency, human_rights]

# Harm categories (Core Requirements 3.A.5)
harm_category: [bodily, psychological, economic, ecological, informational, communicative, agency, generational, non_participant]

# What a stop path can stop (SCBP-03 Step 0.4)
stop_reach: [whole_power, one_practice, one_case, UNKNOWN]
holder_independence: [independent, partly_independent, not_independent, UNKNOWN]

# Sources
source_kind: [quote, data_point, first_hand]
source_verified: [yes, tool_text, unverified]   # yes = a person read the original; tool_text = exact text returned by a fetch tool; unverified = summary or extract only

# Witness reports
report_type: [incident, stop_signal, challenge, change_request, review_petition]
stop_signal_basis: [defined_condition, credible_pathway, NONE]
identity_disclosure: [identified, pseudonymous, anonymous]
report_status: [ongoing, resolved, unknown]
location_precision: [exact, approximate, locality, region, withheld]
# Authority responses
# adoption_notice = the institution formally declares it has adopted the Core Requirements
# change_notice = the institution reports a change to its powers, safeguards, procedures, or limits,
#                 without necessarily adopting the Core Requirements
response_type: [correction, added_information, disagreement, adoption_notice, change_notice]

# institution_statement = the institution's own published rule, policy, notice, or announcement: what it says it does, not proof it did it
claim_type: [adjudicated_or_admitted_fact, settled_without_admission, institution_statement, my_observation, allegation_or_estimate]
floor_answer: [yes, no, UNKNOWN, NONE EXISTS, not_applicable]

# What was checked before publishing (registration form v1.6, Checks before publishing). Added in v1.1.
check_status: [draft, ai_reviewed, source_checked]
# Problem types in a review made with the AI Record Review Bundle. Added in v1.1.
review_problem: [source_mismatch, not_in_source, no_source, misattribution, case_unverified, allegation_as_fact, inferred_as_fact, estimate_as_fact, named_person, loaded_wording, internal_note, could_not_check, framework_error]
review_severity: [must_fix, should_fix, note]

# Card classification; descriptive, never evidence of authority or harm.
card_sector:
  GOV: "Government: national, state, regional or local"
  TRB: "Tribal government"
  PRV: "Private company"
  NPO: "Nonprofit, association or cooperative body run for members"
  INT: "International public or intergovernmental body"
  OTH: "Other, including informal groups"
  UNK: "Sector not yet established"
card_function:
  POL: "Policing and law enforcement"
  COR: "Jails, prisons and detention"
  CRT: "Courts"
  IMM: "Immigration and borders"
  CHW: "Child welfare"
  BEN: "Benefits and social services"
  TAX: "Tax and public revenue"
  UTL: "Utilities: water, energy, waste"
  EMS: "Fire, rescue and emergency services"
  HLT: "Health care and public health"
  EDU: "Schools and education"
  LIB: "Libraries, archives and culture"
  LIC: "Licensing and professional regulation"
  ENV: "Environment and natural resources"
  FIN: "Money, banking and payments"
  INS: "Insurance and risk coverage"
  CRD: "Scores, ratings and risk assessment"
  DAT: "Data, records and software"
  PLT: "Online platforms and apps"
  LAB: "Work and employment"
  TRN: "Transport, vehicles, parking and towing"
  HSG: "Housing and land"
  REL: "Religious and community bodies"
  HUM: "Humanitarian and mutual aid"
  GEN: "General government"
  OTH: "Other"
  IND: "Manufacturing and industry"
  ELC: "Election administration"
  JUS: "Prosecution and public legal services"
  STD: "Standards and accreditation"
  INF: "Public works and infrastructure"
  MEM: "Membership and recreation"
  UNK: "Function not yet established"
sector_from_institution_type:
  government: "GOV"
  tribal: "TRB"
  private_company: "PRV"
  nonprofit: "NPO"
  international: "INT"
  other: "OTH"
  UNKNOWN: "UNK"

```

---

# APPENDIX C — Core Requirements v1.0.2
*Reference. Use it to fill the "Required" column and the Floor questions. Rule numbers like 3.A.5 refer to this text.*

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

# APPENDIX D — One record packet

## Record packets

*Packet format v1 · 2026-12-23 · Proposed · Not an official filing.*

A person receives one Markdown document when the AI drafts an institution card and one or more evaluations, stop trigger records or statements. Each component remains a complete record, with its own ID, source list, version, status and checks. One packet is not a collective finding or a new record type. The registry can extract components without changing them. A registration card requested alone is delivered as an ordinary standalone card file, not a packet. Standalone historical and witness records still work.

### Exact format

Begin at the first line with `# BPF record packet v1`. Then put each complete record, **without a surrounding code fence**, between a line `<!-- BPF RECORD: FILENAME.md -->` and a line `<!-- END BPF RECORD -->`. Give the card first, then the evaluations, stop trigger records or witness statements. Use the ordinary canonical filename for each component. Blank lines between components are fine. Do not put other content outside the markers. A component cannot contain packet markers or another packet. Quote witness speech with the usual `>` so it cannot be mistaken for a marker.

- One exact registration card per packet. Include an existing card unchanged if evaluating a power on that version. Every evaluation must point to that card's exact version; every statement in the packet must name that card and, when known, its power. A standalone unlinked statement or Stop Trigger Record is allowed when no safe identity can be established. A linked Stop Trigger Record names the card and any known card version and power; it is the receiver’s record, not an additional witness form. Only privacy-safe trigger records belong in shareable packets.
- A new unregistered institution starts with NNNN as its card serial. Drafts using an existing accepted card retain its actual number. Do not assume two matching NNNN suffixes identify the same institution; reconcile them at intake. The card may be accepted independently of any attachment; no private packet or statement is required.
- The card contains only independently sourced or first-hand, non-private structural information. It does not turn a witness's allegation into a finding. If a power cannot be established leave it out; the card can have an empty list of powers and A6 UNKNOWN. A statement can link to the card with `power_id: UNKNOWN`.
- A private witness copy must never be included in a shareable packet. If a linked card exists, give the witness one **private** packet: use the first line `# BPF private record packet v1`, include the card and exactly one statement whose component and packet filenames end in `-PRIVATE.md` and whose statement starts with the form's Private copy warning. The private packet stays with the witness. Never send it for review or publication. Offer a separate redacted card-and-statement packet only with the witness's agreement. Do not put identifying details in the card, even if they are in the private statement.
- Keep a packet's records separately reviewable. The review AI can receive one packet and return a separate report for each card/evaluation, clearly named by exact ID and version, in one review document. Do not apply those reviews to the witness's account or another component. Review only with sources, not the witness's private copy.
- A revised packet is a new delivery document; only changed components get new record versions. Preserve the earlier packet and the earlier component versions. Do not silently rewrite another author's card.

### Structure (markers only)

```
# BPF record packet v1

<!-- BPF RECORD: SCBP-REG-NNNN-TOWING-CITY.md -->
[complete registration card, including its own YAML]
<!-- END BPF RECORD -->

<!-- BPF RECORD: SCBP-REG-NNNN-TOWING-CITY-P1-E1.md -->
[complete Power Evaluation, including its own YAML]
<!-- END BPF RECORD -->
```

The [checker](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/02-Forms/validate_record.py) reads each component directly in memory and checks links within the packet. It checks format, not truth or authority. It does not unpack files, upload records, accept a filing, or change IDs. The person only needs to save one file, e.g. `SCBP-REG-NNNN-TOWING-CITY-packet.md`.

---

# APPENDIX E — Classification key

## Classification key and map

*Proposed · 2026-12-23 · Vocabulary v1 · Classification only, not a finding or a grant of power.*

A registration card has a permanent record ID and a descriptive call number, like a library book. The call number helps readers find similar institutions; the record ID connects their records. Classification does not say what a power can do, how harmful it is, or whether it conforms.

### Read the number

`PRV-TRN-BPF-NNNN` is a draft card for a private transportation institution, such as a towing company. `PRV` identifies its sector; `TRN` its main function; `BPF-NNNN` is the unassigned accession number.

- Keep `NNNN` for every new **unregistered institution**, including its card and every link to it. Reuse the number of a confirmed existing card even on a new draft evaluation or statement. A short institution-and-place suffix distinguishes drafts within a packet: `SCBP-REG-NNNN-TOWING-CITY`. It is not globally unique. The AI never assigns the next number.
- A card on its own may be accepted at registry intake. Only then is it assigned an unused serial, after checking whether the exact institution already has a card. For example, if the registry assigns 0093, the stable record ID is `SCBP-REG-0093-TOWING-CITY` and the call number is `PRV-TRN-BPF-0093`. Record the allocation and update the owner's submitted, linked draft IDs and version references together before publication. See the planned registry intake procedure at https://github.com/WitnessMark/Bounded-Power-Framework/tree/main/04-Registry. Private or unsubmitted records stay with their authors. An allocation is not a review, approval, or adoption. No public intake is operating yet.
- A serial is never reused. The record ID and power IDs remain stable after allocation. Preserve previous versions and record former call numbers when classifications change; the function code can change without breaking links.
- A new evaluation of P2 is `SCBP-REG-NNNN-TOWING-CITY-P2-E1` (E2 for another evaluation); a statement keeps its own report ID and links by the card's full record ID and power ID. A witness need not know either ID.
- Historical `SCBP-REG` records and fictional `EX` cards keep their existing identities. Do not infer that an old serial was assigned to a new split card. Reconcile older entries that concern the same institution before assigning any numbers; preserve the historical records and cross-references.

Choose the sector of the identified holder, not its funding or geography. An international nonprofit is normally NPO, not INT; INT is for an international public or intergovernmental body. Choose the main function of that holder, not the category or harm of a particular power. A holding company and its operating subsidiary may be different holders. Use UNK if the evidence does not establish the classification; OTH means it is known but no listed code fits. Explain OTH in ordinary words. The codes are search aids, not boundaries on what can be recorded.

### Sector (who holds it)

| Code | Meaning |
|---|---|
| GOV | Government: national, state, regional or local |
| TRB | Tribal government |
| PRV | Private company |
| NPO | Nonprofit, association or cooperative body run for members |
| INT | International public or intergovernmental body |
| OTH | Other, including informal groups |
| UNK | Sector not yet established |

### Function (what it mainly does)

| Code | Meaning |
|---|---|
| POL | Policing and law enforcement |
| COR | Jails, prisons and detention |
| CRT | Courts |
| IMM | Immigration and borders |
| CHW | Child welfare |
| BEN | Benefits and social services |
| TAX | Tax and public revenue |
| UTL | Utilities: water, energy, waste |
| EMS | Fire, rescue and emergency services |
| HLT | Health care and public health |
| EDU | Schools and education |
| LIB | Libraries, archives and culture |
| LIC | Licensing and professional regulation |
| ENV | Environment and natural resources |
| FIN | Money, banking and payments |
| INS | Insurance and risk coverage |
| CRD | Scores, ratings and risk assessment |
| DAT | Data, records and software |
| PLT | Online platforms and apps |
| LAB | Work and employment |
| TRN | Transport, vehicles, parking and towing |
| HSG | Housing and land |
| REL | Religious and community bodies |
| HUM | Humanitarian and mutual aid |
| GEN | General government |
| OTH | Other |
| IND | Manufacturing and industry |
| ELC | Election administration |
| JUS | Prosecution and public legal services |
| STD | Standards and accreditation |
| INF | Public works and infrastructure |
| MEM | Membership and recreation |
| UNK | Function not yet established |

### Example map

| Sector | Function | Example call number (draft) |
|---|---|---|
| Private company | Transportation, parking, towing | PRV-TRN-BPF-NNNN |
| Government | Policing | GOV-POL-BPF-NNNN |
| Nonprofit | Health care | NPO-HLT-BPF-NNNN |
| Government | Environment | GOV-ENV-BPF-NNNN |
| Tribal government | General government | TRB-GEN-BPF-NNNN |
| Private company | Insurance and risk coverage | PRV-INS-BPF-NNNN |
| Private company | Ratings and risk assessment | PRV-CRD-BPF-NNNN |
| Unknown | Unknown | UNK-UNK-BPF-NNNN |

The machine-readable codes and sector mapping are in [VOCAB.yml](https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/02-Forms/VOCAB.yml). Each power on a card has its own category from that vocabulary; for example towing a vehicle is property control (`property_land_or_seizure`) and compulsory storage charges are fees (`fines_fees_or_charges`). They remain separate powers even though the institution has one call number.

Use INS for bodies that determine insurance coverage or claims, including health insurance. A health care provider that delivers care is HLT. A rating firm supplying risk scores to insurers is CRD where scoring is its primary function; the insurance decision and the score are different powers. The sector is determined separately. Existing cards keep their permanent record IDs and previous call numbers in their history. Fictional examples use EXAMPLE record IDs, not allocated registry serials; their call numbers end in NNNN.

---

# APPENDIX — Stop Trigger Record (optional; never a filing or signal prerequisite)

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
