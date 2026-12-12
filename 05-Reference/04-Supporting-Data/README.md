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

## Limits

- **Mostly US, and selective.** The cases were chosen as widely reported examples, not as a complete or balanced sample.
- **Compressed.** Outcomes are summarized in a line or two. Some cases may still be under appeal or in litigation.
- **Assembled with AI assistance** from widely reported public events. The US list's rows were later checked against the sources they cite, but not independently verified beyond them. Check any figure against an original source before relying on it.
- **Not updated.** The harms files are a fixed snapshot, not kept current. The gaps file is dated and will go out of date as laws change; its date is in its name.

## Sources

- `Major-World-Structural-Harms-1883-2021.csv` has a `sources` column.
- `Major-US-Authority-Harms-1900-2026.csv` and `Present-Day-Structural-Gaps-2026.csv` each have a `Sources` column. Every row cites one or two public sources (mostly government or court documents, official archives, Britannica, or major news organizations), in the form "Title (Publisher) <URL>", with two sources separated by " ; ". Descriptions were checked against those sources and compressed; before quoting a figure, read the cited original. Recent cases are described in neutral terms, and some may still be in litigation.

To report an error, see [TERMS](../../TERMS.md).
