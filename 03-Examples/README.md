# Examples

This folder shows the framework at work on **kinds** of institutions. Every example is fictional. None is a record of any real institution, place, or person.

- Names are placeholders in brackets: `[CITY] Police Department`, `[COUNTY] Jail`, `[STATE] Board of Nursing`.
- Illustrative figures are tagged `[EX]`. They show realistic sizes, not any real body's numbers.
- National laws are named only in general terms ("the federal fair credit reporting law").
- Every file carries the banner **WORKED EXAMPLE — not a record of any real institution.**

v1 of the framework publishes worked examples, not records of real institutions. If you make a record of a real institution with the [AI Registration Bundle](../00-Reading/2-Examine-an-Institution/AI-Registration-Bundle.md), that record is yours. Before relying on it, have it reviewed with the [AI Record Review Bundle](../00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md) and check its sources. Publishing it is your choice and your responsibility.

These fictional records were prepared during development. The original combined examples use the development v1 forms and **Core Requirements v1 dated 2026-11-05**. The insurance split-chain example uses development split forms and Core Requirements v1.2.3. Each retains its actual version and date. They illustrate the methods, not a new evaluation against the public v1 baseline. See the [release baseline](../05-Reference/03-Maintainer-Resources/V1-Release-Baseline.md). Every record and report here passes the checker (`../02-Forms/validate_record.py`); the classification test case and the README files are not records. Rule numbers like 2.D.3 or 3.C.5 refer to the [Core Requirements](../01-Framework/SCBP-04-Core-Requirements.md).

---

## What is in this folder

| What | How many | Files |
|---|---|---|
| Worked registration examples | 32 | `SCBP-REG-EXAMPLE-*.md` (not counting the two below) |
| Split card and single-power evaluation | 2 files | [Insurance Claim Scenario](Insurance-Claim-Scenario.md) |
| Stop trigger records | 2 | `SCBP-ST-EXAMPLE-*.md` |
| A version-2 record | 1 | `SCBP-REG-EXAMPLE-CITY-WATER-UTILITY-v2.md` |
| The bad-faith example | 1 | `SCBP-REG-EXAMPLE-BAD-FAITH-CONSULTING.md` |
| Authority responses | 3 | `SCBP-RSP-EXAMPLE-*.md` |
| How to write an example | 1 | [`Contributor-Guide.md`](Contributor-Guide.md) |
| Workflows | 2 folders | [`Challenge-Workflow/`](Challenge-Workflow/), [`Renewal-Workflow/`](Renewal-Workflow/) |
| A rule test case | 1 | [`Classification-Stability-Test-Case.md`](Classification-Stability-Test-Case.md) |
| Witness reports | 8 | [`Witness-Reports/`](Witness-Reports/): one of each report type (`incident`, `stop_signal`, `change_request`, `review_petition`), plus the challenge report in [`Challenge-Workflow/`](Challenge-Workflow/) and the insurance statements |

Each registration example records an institution and then each of its **powers** separately (P1, P2…). For each power it compares what is **observed** with what the Core Requirements **require**, and gives a finding. Each ends with short **teaching notes**.

Two examples are **authorization records**: the institution has adopted the Core Requirements and records its own limits (Town Library, Mutual-Aid Network). The rest are **observed records**: an outsider's description of an institution that has not adopted them.

---

## Start here

**[Insurance Claim Scenario](Insurance-Claim-Scenario.md).** A complete split card, single-power evaluation, two separately linked reports and a diagnostic Stop Trigger Record; a further report illustrates uncertainty about whether the health plan model decided an individual claim. See the reproducible aggregate report.

1. **[HOA](SCBP-REG-EXAMPLE-HOA.md).** Short. Shows the whole shape of a record and the clearest case of a fine that grows into foreclosure.
2. **[City Police Department](SCBP-REG-EXAMPLE-CITY-PD.md).** One institution, four powers, each judged on its own.
3. **[Consumer Reporting Agency](SCBP-REG-EXAMPLE-CONSUMER-REPORTING-AGENCY.md).** Authority that works through other institutions' decisions.
4. **[Town Library](SCBP-REG-EXAMPLE-TOWN-LIBRARY.md).** What an adopting institution's own authorization record looks like.
5. **[Bad-faith example](SCBP-REG-EXAMPLE-BAD-FAITH-CONSULTING.md).** What the form does not catch when an institution fills it in strategically. Read it before trusting any self-filed record.
6. **[City Water Utility](SCBP-REG-EXAMPLE-CITY-WATER-UTILITY.md), then its [response](SCBP-RSP-EXAMPLE-CITY-WATER-UTILITY-2026-11-05.md), then [version 2](SCBP-REG-EXAMPLE-CITY-WATER-UTILITY-v2.md).** How a record changes without anything disappearing.

---

## The 32 worked examples

### Force, confinement, and removal

| Example | Powers recorded | Main teaching point |
|---|---|---|
| [City Police Department](SCBP-REG-EXAMPLE-CITY-PD.md) | Use of force; stops, arrests and short holding; plate readers and cameras; tow, impound and forfeiture | One institution, four powers. Nothing can stop force or arrest as a whole; a consent decree reaches one practice (3.A.1, 3.A.7) |
| [County Jail](SCBP-REG-EXAMPLE-COUNTY-JAIL.md) | Pretrial custody; force by staff; phone, commissary and pay-to-stay fees | Pretrial custody must meet all of 2.D.3(b); repeated Floor violations are a pattern (3.D.5) |
| [National Immigration Enforcement](SCBP-REG-EXAMPLE-NATL-IMMIG-ENF.md) | Civil detention; removal from the country; bought data and biometrics | Calling detention "civil" changes nothing (1.3, 2.D.3); removal is irreversible (3.D.2); bought data is collected data |
| [Regional Health System](SCBP-REG-EXAMPLE-REGIONAL-HEALTH-SYSTEM.md) | Involuntary psychiatric hold; restraint, seclusion and medication without consent; medical-debt collection | A private nonprofit can hold force and confinement powers (1.3, 2.D.1–2.D.3) |
| [School District](SCBP-REG-EXAMPLE-SCHOOL-DISTRICT.md) | Suspension and expulsion; restraint and seclusion; student-device monitoring | When everyone affected is a child who must attend, exit is not a check (2.C.3); a board readopting its own code is not authorization (3.A.2) |
| [State Child Protective Services](SCBP-REG-EXAMPLE-STATE-CPS.md) | Emergency removal; central abuse registry; hotline screening tool | When a temporary change of legal status counts as containment (3.D.2) |
| [County Family Court](SCBP-REG-EXAMPLE-COUNTY-FAMILY-COURT.md) | Custody and parenting-time orders; contempt jail for unpaid support | Support owed is not escalation, but added penalties are (2.B.2); civil contempt jail fits no ground in 2.D.3 |
| [County Health Department](SCBP-REG-EXAMPLE-COUNTY-HEALTH-DEPT.md) | Isolation and quarantine; food embargo and recall; emergency declaration | Containment is stopping harm (3.D.2); emergency powers expire in 90 days (1.6) |
| [Fire and EMS District](SCBP-REG-EXAMPLE-FIRE-EMS-DISTRICT.md) | Fire suppression; emergency medical response; ambulance billing | Protective operations (3.C.5); billing is not protective |

### Money, essentials, and property

| Example | Powers recorded | Main teaching point |
|---|---|---|
| [HOA](SCBP-REG-EXAMPLE-HOA.md) | Fines; liens and foreclosure; architectural rules; regular and special assessments | A small fine that grows to foreclosure (2.B.2, 2.B.4); creating a debt and enforcing it are separate powers |
| [City Water Utility](SCBP-REG-EXAMPLE-CITY-WATER-UTILITY.md) | Rates; shutoff for non-payment; liens for unpaid bills | A single provider of an essential; stopping a power must never cut off water (2.B.1, 2.B.3, 3.C.5) |
| [County Tax Collector](SCBP-REG-EXAMPLE-COUNTY-TAX-COLLECTOR.md) | Penalties and interest; tax-deed sale and keeping surplus equity | Keeping equity above the debt is irreversible (3.D.2, 2.B.4) |
| [Community Land Trust](SCBP-REG-EXAMPLE-COMMUNITY-LAND-TRUST.md) | Resale-price formula; ground-lease enforcement | Obligations that outlast the term (3.A.8) |
| [State Benefits Agency](SCBP-REG-EXAMPLE-STATE-BENEFITS-AGENCY.md) | Benefit eligibility; automated fraud flags; overpayment recovery | A pattern finding outside force (3.D.5); automated decisions |
| [Health Plan Claims](SCBP-REG-EXAMPLE-HEALTH-PLAN-CLAIMS.md) | Prior authorization; automated claim-denial model; continued-stay and ongoing-treatment coverage decisions | An insurer denying its own coverage acts directly, not indirectly; stopping payment mid-treatment is its own power |
| [Central Bank Rate Committee](SCBP-REG-EXAMPLE-CENTRAL-BANK-MPC.md) | Policy interest rate; emergency lending facility | The emergency clock is mechanical: 90 days, at most two shorter continuations (1.6) |
| [Groundwater District](SCBP-REG-EXAMPLE-GROUNDWATER-DISTRICT.md) | Pumping permits; protected recharge zone; over-pumping penalties | An irreversible ecological threshold (2.A.1); a protective designation does not expire (3.E.7) |

### Data, scores, and platforms

| Example | Powers recorded | Main teaching point |
|---|---|---|
| [Consumer Reporting Agency](SCBP-REG-EXAMPLE-CONSUMER-REPORTING-AGENCY.md) | Credit file and score; tenant-screening report; compiling and keeping files | Indirect authority needs a named reliant party and a Causation Ladder tier (4.3) |
| [Pretrial Risk Tool](SCBP-REG-EXAMPLE-PRETRIAL-RISK-TOOL.md) | Pretrial risk score and release matrix | A prediction never alone justifies confinement (2.D.3) |
| [Data Broker](SCBP-REG-EXAMPLE-DATA-BROKER.md) | People-search dossiers; location lookups sold to police | Buying and inferring are collecting (2.D.12, 4.4) |
| [Social Platform](SCBP-REG-EXAMPLE-SOCIAL-PLATFORM.md) | Account bans; feed ranking and reach limits; age and ID checks | What the platform directly controls comes first; scale alone does not make ranking directive control |
| [Card Network](SCBP-REG-EXAMPLE-CARD-NETWORK.md) | Banned merchant categories; interchange and network rules | Private rules that cut off lawful businesses |
| [Gig Delivery Platform](SCBP-REG-EXAMPLE-GIG-DELIVERY-PLATFORM.md) | Algorithmic deactivation; pay setting; GPS, identity checks and ratings | Discipline by software is still discipline (1.3) |
| [Product Ratings Nonprofit](SCBP-REG-EXAMPLE-PRODUCT-RATINGS-NONPROFIT.md) | Published grades; a do-not-use advisory a retailer wrote into its rules | When influence becomes authority: by someone else's use |
| [International Refugee Operation](SCBP-REG-EXAMPLE-INTL-REFUGEE-OPERATION.md) | Refugee status decisions; biometric registration; food rations | Legal immunity removes the usual stop paths; good work does not enlarge limits (1.4) |

### Licences, membership, and self-governing bodies

| Example | Powers recorded | Main teaching point |
|---|---|---|
| [State Board of Nursing](SCBP-REG-EXAMPLE-STATE-NURSING-BOARD.md) | Licence grant and denial; discipline; suspension for unrelated debt; permanent discipline record | A sunset review is a real whole-power stop path for powers that end with the board, though untested; the debt-suspension statutes have no sunset, so nothing outside can stop that power; leverage over a livelihood |
| [Tribal Government](SCBP-REG-EXAMPLE-TRIBAL-GOVERNMENT.md) | Enrollment and disenrollment; exclusion from lands; housing allocation | The same standard for every government; findings are diagnostic only (7.1) |
| [Congregation Council](SCBP-REG-EXAMPLE-CONGREGATION-COUNCIL.md) | Removal from membership; guidance to avoid contact | The definition of "person" decides whose Floors are in play |
| [Worker Cooperative](SCBP-REG-EXAMPLE-WORKER-COOP.md) | Expulsion of a worker-owner | One act takes job, vote and capital; democratic control is not independence (3.A.2) |
| [Open-Source Project](SCBP-REG-EXAMPLE-OPEN-SOURCE-PROJECT.md) | Merge, release and licence decisions; Code of Conduct bans | A fork replaces; it does not stop (3.B.2) |
| [Town Library](SCBP-REG-EXAMPLE-TOWN-LIBRARY.md) *(authorization)* | Meeting rooms; borrowing suspension; internet filtering; patron records | Minor powers and a lot-chosen panel (3.A.4); why filtering is not minor; anti-slicing (4.2) |
| [Mutual-Aid Network](SCBP-REG-EXAMPLE-MUTUAL-AID-NETWORK.md) *(authorization)* | Grocery and cash allocation; contact list and time-exchange ledger | A minor power must meet every condition of 3.A.4, and the institution must show it |

---

## The version-2 record and the authority responses

A record never changes silently. An institution answers with an **authority response**, filed beside the record. Only the person who made the record can issue a new version, and the new version quotes everything it changed.

| File | What it shows |
|---|---|
| [Water utility response](SCBP-RSP-EXAMPLE-CITY-WATER-UTILITY-2026-11-05.md) | A **correction** (the medical protection was stronger than recorded) and a **disagreement** (whether the city council counts as a whole-power stop path) |
| [Water utility, version 2](SCBP-REG-EXAMPLE-CITY-WATER-UTILITY-v2.md) | The preparer accepts the correction, declines the disagreement, makes two clarifications of its own, and quotes every change. Version 1 stays public |
| [County jail response](SCBP-RSP-EXAMPLE-COUNTY-JAIL-2026-11-05.md) | A **change notice** announcing institutional improvements, including a death-in-custody review board and force thresholds. The county has not adopted the Core Requirements, and the notice does not establish compliance |
| [Data broker response](SCBP-RSP-EXAMPLE-DATA-BROKER-2026-11-05.md) | A **disagreement** with a finding. It stays beside the record; readers judge |

## The bad-faith example

[SCBP-REG-EXAMPLE-BAD-FAITH-CONSULTING.md](SCBP-REG-EXAMPLE-BAD-FAITH-CONSULTING.md) is an authorization record a firm files about itself, written to look compliant while avoiding the rules. Notes in the file show where the form holds and where it leaks. The lesson: a self-filed record is a claim, not a verdict, and an outside record of the same powers sits beside it.

---

## What you will see again and again

- **NONE EXISTS** only where the example establishes that a safeguard is absent. Where it does not, the answer is **UNKNOWN** and the finding is *compliance not demonstrated*. Absence is never inferred because it is common for a kind of institution. A finding is not an insult.
- **Nothing can stop the power as a whole** in many examples. Courts, appeals, and oversight bodies usually reach one case or one practice. These partial safeguards are real and are recorded for what they do. A legislature or other body counts as a whole-power stop path only if it is independent of the institution and has an existing, usable procedure that can stop the power within a defined time, such as a sunset vote that must take place or a standing review body with power to end it. The general ability to pass a new law, or to abolish the institution, does not count: where that is the only route, the answer is NONE EXISTS and the finding is not conforming. A vote by the institution's own governing body never counts.
- **Self-help is not a stop path.** Paying, complying, leaving, or switching a setting off does not stop a power.
- **Findings are diagnostic** for institutions that have not adopted the Core Requirements. They describe the gap; they compel nothing (Core Requirements, "Force and status").

## Gaps

The set does not yet cover everything. Known gaps: eminent domain (covered only by analogy in the Tax Collector), confinement as a criminal sentence, a public university, and a tenant union or similar member-organizing body.

---

*Worked examples. None is a record of any real institution. Draft for independent review; nothing here has been adopted by anyone.*

## Counting across records

The [aggregate example report](Aggregate-Example-Report.md) counts fictional records, powers, evaluation findings by edition, witness reports and responses without treating these as real findings. The [diagnostic stop-trigger example](SCBP-ST-EXAMPLE-WATER-SHUTOFF.md) links a reported concern to a power without claiming an operative stop.
