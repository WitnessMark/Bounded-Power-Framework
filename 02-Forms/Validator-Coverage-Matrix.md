# Validator Coverage Matrix

*For checker v1.0.3, forms v1, v1.0.1, v1.0.2 and v1.0.3, and vocabulary v1 · 2026-12-30 · Published for independent review. The notes below retain development-version references to explain compatibility with earlier records.*

**Purpose:** show which checks the automated checker makes on a record, and which only a person can make.

The checker prints three kinds of line:
- **ERROR** — the record is broken; the checker exits with an error. A record should have none.
- **WARN** — something looks incomplete. A person decides.
- **REVIEW** — a person should read this part before relying on the record.

## Split cards and permanent serials (checker v1.8)

The checker accepts a standalone registration card; an evaluation or witness statement is not required. It also checks classification codes and the call number, and matches each evaluation to its exact card version. Among registration records supplied together, different registration IDs may not have the same permanent serial; earlier versions of one record and evaluation references to its card do not allocate another serial. NNNN and worked example IDs do not allocate a serial.

The checker cannot establish that two records refer to the same real institution, establish that an assigned number belongs to a given holder, search allocation history, reserve a serial, or accept a filing. Those are the responsibilities of registry intake under the [planned operating procedure](../04-Registry/README.md). Checking a packet is not checking the whole registry.

## Registration records

| Responsibility | Checker | Person |
|---|---|---|
| Front matter present and valid YAML | ERROR | |
| Required fields present (record type, ID, version, supersedes, preparer, dates, institution, adoption status, powers) | ERROR | |
| Versions stated: form, Core Requirements, bundle, vocabulary | ERROR | |
| Vocabulary values come from `VOCAB.yml` | ERROR | |
| Record ID format; example IDs and the WORKED EXAMPLE banner | ERROR | |
| Dates in YYYY-MM-DD form | ERROR | |
| Institution name, legal entity, type, country, and website filled in (a value, UNKNOWN, or NONE EXISTS) | ERROR | |
| Each listed power has its own section, and all ten finding rows | ERROR | |
| Front-matter findings match the finding column of the B4 table | ERROR | |
| B6 has its own row for each of the twelve Floors of form v1 (the rows added in forms v1.2 and v1.3 are not required, so older records pass) | WARN | |
| In a current form, an UNKNOWN B6 row does not sit under a `conforming` or `not_applicable` Floors finding, and a row that says "the Floor is not met" sits under `not_conforming` | ERROR | |
| Whether each Floor answer is right, and what a bare yes or no means for the `floors` finding; the B6 questions do not all point the same way | | ✓ |
| Among the files given together, no two registrations, statements, responses or stop triggers of the same kind and version share an ID; a statement's private and shareable copies may | ERROR | |
| A minor power is claimed only in an authorization record, and never for force or confinement (3.A.4) | ERROR | |
| A version above 1 states what it supersedes and has a "What changed" section | ERROR | |
| A version above 1: `supersedes` names the same record ID and the version just before, and the heading reads "What changed from version N" for that version | ERROR | |
| Whether the earlier version exists, and whether every change was disclosed | | ✓ |
| `record_url` is NONE or a web address | ERROR | |
| An observed record has no Part E; an authorization record has one | ERROR | |
| Part C (Sources) present | ERROR | |
| Every `[S#]` tag has a row in the Sources table | ERROR | |
| Every source row has a valid kind, a link (or `first_hand`, or `BPF: <document>`), and a quote where the kind is quote | ERROR | |
| **Every number has a source tag** in the same sentence or table row (abbreviations such as "D.C." or "U.S." do not end a sentence) | ERROR | |
| `[EX]` illustrative tags used only in worked examples | ERROR | |
| B1–B10 present in each power section; B5 stop-path statement present | WARN | |
| Empty Observed cells or empty findings in B4 | WARN | |
| Source rows with no location, or never cited | WARN | |
| File name matches the record ID and version | WARN | |
| Placeholder text left unfilled | WARN | |
| Quotes seen only in a summary, not the original | REVIEW | Check against the original |
| Possible personal names near accusation words | REVIEW | Replace names with roles |
| Outside a private witness copy: a number shaped like a US Social Security number | ERROR | Remove it; other private information still needs a person to find it |
| Outside a private witness copy: an email address or US telephone number | REVIEW | Keep only an institution's published contact |
| Conduct words beside an office that one person holds (the Sheriff, the Mayor) | REVIEW | Attribute it to the office or the institution |
| A court case named ("A v. B") with no source tag | ERROR | |
| A title or rank followed by a capitalized word that is not a role word ("Officer D…", "Dr. …") | WARN | Replace names with roles |
| `checks.status` says no more than was done: `ai_reviewed` needs at least one separate AI review (not `self` or `agent`) by an assistant other than the drafting one, with no finding open in any review; `source_checked` needs a `person_check` date and no source still `unverified` | ERROR | |
| The At a glance Status line uses the wording for `checks.status` | ERROR | |
| A sentence or table row about money, a court case, a settlement, a penalty, a conviction or an allegation cites at least one `quote` source (public forms v1 dated 2026-12-23 and v1.0.1 dated 2026-12-26, and development form v1.7 and later; a warning for older records) | ERROR | Check that the quoted words say what the record says |
| `checks.right_of_reply` is NONE or {sent, deadline, response}; a source-checked record about an organization that is not a government, with no right of reply recorded | ERROR / WARN | Send it (recommended) |
| "Documented", "established" or "adjudicated" used as a claim with no source tag in the same sentence | WARN | Cite what documents it, or reword |
| Loaded or verdict words (concealment, cover-up, corrupt, compromised, captured, shielding, notorious, predatory, scandal…) outside a quotation | WARN | Describe what the source says instead |
| A date in the Status line is not one of the checks' dates; a review by the assistant that drafted the record; an AI-assisted record with no `checks` field; a banner saying the record may contain fabricated facts | WARN | |
| Whether the AI reviews really happened, were independent, and had their findings resolved honestly | | ✓ |
| **Whether each source actually says what the record claims** (an independent AI review with the [AI Record Review Bundle](../00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md) helps find errors, but a person still checks) | | ✓ |
| Whether an UNKNOWN could have been found | | ✓ |
| Whether the evidence establishes absence for each NONE EXISTS | | ✓ |
| Whether each Observed answer leads to the right finding (for example NONE EXISTS → not conforming) | | ✓ |
| Authority basis and limb (direct, operationalized, directive control, influence only) | | ✓ |
| Causation Ladder tier stated, and strong enough for the finding | | ✓ |
| Stop paths: what each can really stop, and whether its holder is independent | | ✓ |
| Floor answers and their reasons | | ✓ |
| Facts kept separate from allegations, and labelled correctly | | ✓ |
| No real person named anywhere, including where the name check cannot see | | ✓ |
| Powers missed by the record | | ✓ |
| A worked example does not resemble a real institution closely enough to be read as describing it | | ✓ |

## Witness reports and authority responses

| Responsibility | Checker | Person |
|---|---|---|
| Required fields, ID format, versions, vocabulary values, dates | ERROR | |
| Witness statement (`form: witness-statement`): the fields a statement carries (report ID, institution, dates, location, how it is signed, status); `record_id` and `power_id` optional | ERROR | |
| Witness statement: a `report_type` or `stop_signal_basis` other than NONE | WARN | The receiver sorts statements; the witness does not choose |
| Witness statement: numbers without a source tag | | ✓ (the whole statement is the witness's own account) |
| Witness report (v1): `report_type`, `record_id` and `power_id` present | ERROR | |
| Witness report: coordinates in range; withheld location has no coordinates; a stop signal states its basis | ERROR | |
| Witness report: `verification_hash` is NONE or a 64-character SHA-256 code, never the phrase itself | ERROR | |
| Witness report: `record_id` is NONE or shaped like a registration ID; `power_id` is UNKNOWN or P1, P2…; a power is not named without a record | ERROR | |
| Witness report: the named record and power actually exist | | ✓ (no place collects records in v1) |
| Witness report: numbers without a source tag outside the witness's own first-hand sections (dates, section 2, block quotes, "my own observation" rows, evidence rows that cite a link, and the list of what exists are not flagged; web addresses are never read as numbers) | WARN | |
| Witness report: a title or rank followed by a name, anywhere except the witness's own name line | WARN | Replace names with roles |
| Witness report: a town- or region-level location (`locality`, `region`) whose description names the institution | WARN | Check the place is no more exact than the witness chose |
| Witness report: an optional section answered "Not applicable" | WARN | Write UNKNOWN if it was skipped or not asked |
| Witness report: fields at the end, in a ```yaml block under "Technical details" (the current layout), or on top (the older one) | ERROR if neither | Both are read; only witness reports may keep fields at the end |
| Witness report: a private copy (the "Private copy." line) | WARN | Keep it private; share a copy without names. Name and officeholder warnings are not repeated for it |
| Witness report: a private copy whose file name does not end in `-PRIVATE`, or a `-PRIVATE` file without the line | WARN | Rename the file, or add the line |
| A value meaning "unknown" (UNKNOWN or unknown) accepted in any case | — | |
| Authority response: carries the banner saying it does not replace the record | ERROR | |
| Authority response: a correction or disagreement quotes the record point by point | WARN | |
| Authority response: `response_to` names a registration record ID and a whole-number version, and the response ID carries that record's suffix | ERROR | |
| Authority response: a `change_notice` or `adoption_notice` describes the changes in section 3 | WARN | |
| Whether the answered record and version exist | | ✓ |
| Whether the account is accurate and fairly labelled | | ✓ |

## Principle

The checker checks structure, completeness, and that every number has a source. It does not decide whether anything is true.

A person checks evidence, reasoning, and judgment.

Both are needed. A record with no ERRORs is well-formed, not correct.

## Split observed records (v1.15)

The v1.7 checker accepts registration cards without findings and one-power evaluations with the complete B4 and B6 rows. Pass the exact card version together with the evaluation. It checks the card reference, matching record ID and power ID, copied institution identity, category and short name, duplicate file identities, separate source checks and version chain syntax. B11 report links use card ID and power ID. Authority responses that name a split record in the supplied set must name a supplied exact version. The checker cannot determine that an evaluation is correct, that different authors are independent, that a card's power list is complete, or that any real stop path works. It does not implement a registry, custody, filing, or an operative stop. The combined format remains supported.

## Classified cards and record packets (v1.8 checker)

Checks v1.16 card sector against institution type, function against the vocabulary, call number against the draft or allocated serial, and former call number format. Allows an empty card power list only with A6 UNKNOWN. Reads packets in memory, checks one card first, links each evaluation to its exact card version and checks linked witness institution and power. Rejects private statements in shareable packets, malformed boundaries and duplicate record identities. This does not verify actual classification, authenticity, public sources, privacy of the prose, or registry intake.

## Stop Trigger Record (checker v1.0.2; earlier unversioned records retained)

The checker checks required fields, stable trigger ID and revision syntax, basis/check/disposition categories, body sections, and card/power links among the supplied files. It cannot establish whether a condition occurred, a body is independent, adoption exists, a pause or stop actually occurred, a time limit was met, cessation was verified, or disclosure is safe. The form is not a precondition for giving a signal.

The v1 checker accepts INS in the current vocabulary (development v1.3) and checks that a classified worked example with an EXAMPLE record ID retains an NNNN call number rather than simulating a live serial. It does not determine whether insurance coverage or payment is owed.

## Implementation audit hardening (v1.0.2)

- Duplicate YAML mapping keys and source IDs are errors. Blank or invalid verification and an empty Sources table fail source_checked; exact calendar dates are validated.
- An edition identity is a recognized version/date pair with the matching Core edition. Unknown combinations fail; if a genuine historical combination is missing from the allowlist, verify its archived forms and extend that explicit map, never restamp a historical record.
- For current public combined records and split evaluations the checker requires each B4 row and all sixteen B6 rows with real columns and permitted answer structure. Yes/no Floor answers need a source, not_applicable a reason; UNKNOWN remains valid. Historical combined records retain their earlier structural checks.
- Public authorization records require adoption metadata and nonempty Part E. The v1.0.2 form requires an explicit authorization_status and complete labelled per-power sections. A draft can retain UNKNOWN but grants nothing. A documented authorization cannot leave required fields UNKNOWN/DRAFT, and must be attributed to the authority. No status or checker result proves actual adoption, independent authorization, or operation.
- Withheld precision rejects either numeric coordinate; standalone institution-name discrepancies trigger human review (aliases may be legitimate), and packets retain the stricter identity check.
- An operative trigger contradicting a supplied exact non-adopted card is an error; an unestablished date/version or adoption remains for review. Empty sections are errors; v1.0.2 trigger_form requires labelled facts and clock rows. The pre-existing signal remains valid without any form.
- Malformed record mappings fail with a checker error rather than a traceback. Public draft status wording is fixed to prevent appended certification claims. All checks remain limited to supplied data and do not establish truth or actual cessation.

The synthetic audit-hardening and adversarial-lifecycle tests exercise these boundaries. The lifecycle model tests expected transitions, not a real system or independent check of the Core.

## Focused safeguard schedules (v1.0.2)

- B4a requires every harm category, evidence columns, valid classification, evidence tags for non-unknown classification and no explicitly unknown low-harm dimension. A source tag beside UNKNOWN does not make it evidence. A minor claim needs low or reasoned not_applicable for every category/pathway. The checker never establishes an independent classification.
- B6a requires an exact eleven-test group per pathway, including safe handling and disposal, animal welfare and animal testing, sources/reasons for determinate findings and B6/B4 consistency. Known failure outranks unknown; unresolved ecological evidence cannot certify the Floors. No scientific verification.
- B9a requires event status, source for determinate events and separate pattern/required and actual response fields; does not verify causal responsibility, occurrence, structural failure or actual correction.
- Part E requires readiness and severity/ecology/recurrence fields, but nonempty text is not proof of readiness.
- In a versioned Stop Trigger Record, a pause cannot end while the check is pending. A stop recorded after a check found no trigger is flagged for a person, because a missed time limit can require it (3.C.3).
- Versioned Stop Trigger Records require signal kind, benchmark consequence, labelled severity and recurrence, signal history and factual/clock record. Actual continued operation despite required stop is allowed and flagged; no metadata proves a breach or actual cessation.

## Foundational alignment (proposed v1.0.2)

B8 and the existing authorization and stop-path fields ask for evidence of the smallest capable unit, independent redundancy, coordination, structure and interface limits, resource caps and actual independent stoppability. These questions do not add a field to the record schema. Validation does not establish structural independence, comparative capability, adequacy of caps or actual cessation. The foundational-alignment tests exercise stipulated cases and check that the questions remain present in the forms and source bundles. A person must check the evidence against the Core Requirements.

## Failed control and lifecycle disposal evidence

The B5, B10, Part E and Stop Trigger Record prompts ask for lawful means, failed-control and succession evidence, actual effects, unresolved risk and independently recorded disposition under 3.A.3, 3.A.7, 3.A.9, 3.C.5 and 3.C.8. No field implies actual enforcement or continuity. In B6a, the distinct safe handling and disposal test must be present; negative or unknown findings affect the ecological summary. The checker cannot verify the funding's independence, adequacy, actual disposal, actual cessation or the existence of a lawful capable successor.

The child, exit, procedural-rights and continued-confinement questions in B6 require substantive independent human review. An identical filled table or passing checker does not establish a voluntary plea, child access to support, a necessary restraint or actual release. The separate animal welfare and animal testing tests are checked for presence and B6/B4 finding consistency, not for the truth of evidence; no positive welfare finding clears a testing violation.
