# Supporting Data

Historical datasets behind the Bounded Power Framework. They show the kinds of failure the framework aims to prevent.

**These are history, not records.** Nothing here is a record under the framework, a finding about any institution or person, or a rule. No institution named here has been assessed against the Core Requirements.

New to the project? Don't start here. [Historical Context](../../00-Reading/3-Understand-the-Framework/Historical-Context.md) reads this data for a first-time reader and then points back to these files.

## Datasets

- `Major-US-Authority-Harms-1900-2026.csv`: 48 widely reported cases, each cited to one or two public sources (see Sources below), of an authority imposing a cost on people who had not consented, each with a short structural note.
- `Major-World-Structural-Harms-1883-2021.csv`: 12 well-documented cases from around the world, each an authority decision that caused lasting harm.
- `Present-Day-Structural-Gaps-2026.csv`: 11 present-day US mechanisms, as of December 2026, by which power lasts too long, reaches too far, or cannot be stopped. Each row names the Core Requirements rules the mechanism falls short of and whether those rules cover it.

## How the datasets differ

The two harms files are history: they record what happened when limits were missing. The gaps file is a present-day snapshot: it records where limits are missing now. It describes mechanisms, not institutions or people. A row is not a finding that any institution has failed the Core Requirements; no institution named in it has been assessed.

The gaps file's `Coverage` column says how the Core Requirements treat the mechanism, not how serious it is:

- **Covered**: a rule in the Core Requirements already prevents the mechanism.
- **Partial**: a rule reaches part of it.
- **Gap**: no rule reaches it.

`BPF_Rules` lists the rule numbers that apply, separated by "; ".

### Companion lists: when checks worked

Two companion files use the same columns as the harms lists above, but record the opposite: cases where a check on power (a court, legislature, election, the press, a whistleblower, an official who refused an order, civil society, or a regulator) stopped or prevented harm. They are a counterweight to the harms lists, not a claim that these checks work reliably.

- `Major-US-Authority-Checks-1933-2020.csv`: 31 US cases. `Authority` is the authority whose action was checked; `Structural_Note` says which check worked and how. One category, `Governance`, is added for checks between branches of government.
- `Major-World-Structural-Safeguards-1962-2024.csv`: 18 cases from around the world. The columns keep their names but are read this way:
  - `authority`: the authority whose action was checked or averted.
  - `decision_type`: the kind of check that worked.
  - `harm_category`: the harm averted, stopped or reversed.
  - `affected_population` and `estimated_people_affected`: the people protected.
  - `duration_years`: how long the harm ran before it was stopped (0 if averted outright).
  - `reversibility`: whether the check's outcome held.
  - `repair_attempted` and `repair_status`: whether the check was written into lasting rules, and which.
  - `mechanism_of_harm`: how the check worked.

Many of these checks were partial or came late, and harm had often already been done; descriptions say so where it matters.

## Limits

- **Mostly US, and selective.** The cases were chosen as widely reported examples, not as a complete or balanced sample.
- **Compressed.** Outcomes are summarized in a line or two. Some cases may still be under appeal or in litigation.
- **Assembled with AI assistance** from widely reported public events. The US list's rows were later checked against the sources they cite, but not independently verified beyond them. Check any figure against an original source before relying on it.
- **Not updated.** The harms files are a fixed snapshot, not kept current. The gaps file is dated and will go out of date as laws change; its date is in its name.

## Sources

- `Major-World-Structural-Harms-1883-2021.csv` has a `sources` column.
- The two companion lists cite one or two public sources per row in the same "Title (Publisher) <URL>" form. They were assembled with AI assistance and have not yet been checked row by row against their sources.
- `Major-US-Authority-Harms-1900-2026.csv` and `Present-Day-Structural-Gaps-2026.csv` each have a `Sources` column. Every row cites one or two public sources (mostly government or court documents, official archives, Britannica, or major news organizations), in the form "Title (Publisher) <URL>", with two sources separated by " ; ". Descriptions were checked against those sources and compressed; before quoting a figure, read the cited original. Recent cases are described in neutral terms, and some may still be in litigation.

To report an error, see [TERMS](../../TERMS.md).
