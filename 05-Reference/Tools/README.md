# Tools

Two QA tools run over the registry. They do different jobs:

- **`validate_registry.py`** — the pre-filing **gate**. Checks each record is well-formed and flags ones a human should eyeball before publishing. This is what the GitHub *Registry check* runs on every change.
- **`registry_extractor.py`** — the cross-reference **map**. Rebuilds the dependency graph between records and writes `edges.json` + `qa_report.md`.

---

## validate_registry.py — the pre-filing gate

### In plain language (read this first)

This is the thing that looks at every registry record when one is added or changed — on your laptop if you run it, and automatically in GitHub when you open a pull request. Think of it as two jobs in one:

1. **A spell-checker for structure.** Does the record have all its fields, a matching ID, in-range numbers, all 13 sections, and (for a public-sources record) the PUBLIC SOURCES banner? If not, it complains.
2. **A smoke alarm for legal risk.** It points at records that *a person should read* before they go public — because they name an individual, describe a private company, touch juvenile/child-welfare material, or use a crime word without saying whether it's proven or just alleged.

The important part: **the smoke alarm never decides anything.** It does not judge whether a claim is true, fair, or defamatory, and it never "clears" a record. It only says "a human should look at this one." That's deliberate — deciding truth would turn the registry into a judge of the institutions it documents, which the framework explicitly refuses (SCBP-09 §I: validate structure, not narrative). So the tool flags; you decide.

### The three tiers it prints

- **ERROR** — blocks the merge (the script exits with an error). Something is structurally wrong: a missing or locked field, the filename ID not matching the YAML ID, a duplicate ID, an out-of-range value, a missing section, or — the one legal hard rule — a third-party record with no `PUBLIC SOURCES ONLY` banner.
- **WARN** — advisory, does not block. E.g. a `filed_by`/`status` mismatch, or a possible duplicate of an authority already filed.
- **REVIEW** — advisory, does not block. This is the legal-discipline smoke alarm. Each REVIEW line is a record to read before publishing.

Only ERROR stops a filing. WARN and REVIEW are printed for you to act on with judgment.

### Source links and quotes

Every `Source(s):` entry in a record must end with a link and a short exact quote from that page, or say `UNKNOWN`:

`Link: https://codes.ohio.gov/ohio-revised-code/section-121.22 — "All meetings of any public body are declared to be public meetings open to the public at all times."`

- Run `python3 validate_registry.py --check-links` to open every link and search the page for its quote. You'll see:
  - **dead source link**: the page doesn't exist.
  - **quote not found on its source page**: the link works but the words aren't there. Either the quote was changed or the fact came from somewhere else.
  - **LINK_UNVERIFIED / QUOTE_UNVERIFIED** (REVIEW): the site blocked the check or the page can't be read automatically. Open it by hand.
- PDFs are read with `pypdf`. Sites that block plain downloads, or only show text after running scripts, are re-opened in a headless browser (Playwright). The GitHub check installs both. To run it on your own computer: `pip install pypdf playwright` then `python -m playwright install chromium`.
- For now these are **WARN**, so records don't fail before they're retrofitted. Once every record has links and quotes, open `validate_registry.py` and set `STRICT_SOURCE_LINKS = True`. They then become **ERROR** and block filing.
- A found quote shows the source contains those words. It doesn't prove the record's sentence fairly matches them, so spot-check by hand.

### The four REVIEW flags, in everyday terms

- **Wrongdoing with no status word.** A crime word (bribery, embezzlement, racketeering, kickback, extortion) sits in a section that never says whether the matter was *proven, admitted, alleged, charged, or settled*. Go check that the record makes that clear. (On the current registry this fires on nothing — the records already say it.)
- **A person is named near a crime word.** Naming an institution is well-protected; naming a *person* and tying them to wrongdoing is a bigger move. The flag asks you to confirm the naming is deliberate and that "convicted" vs "accused" is stated correctly. (It will flag your good records too — e.g. the ones that correctly name a convicted official — that's expected; you glance and clear them.)
- **The subject is a private company.** Private parties can sue for defamation far more easily than governments can. The flag asks for a pre-publication read, and specifically to check you've pinned conduct on the right entity (the parent company vs. its subsidiary, the way the CEI record separates FirstEnergy Corp. from Cleveland Electric Illuminating).
- **A juvenile / child-welfare / family-court subject.** These proceedings are often confidential by law. This isn't a defamation question — it's a "did any non-public case detail get in here?" question. Keep these to public, aggregate sources, and make this the one to run past a lawyer.

### Two design choices worth knowing

- **It ignores "fraud," "corruption," "scandal," and money-laundering/AML words on purpose.** In bank and justice records those are everyday function vocabulary ("fraud-scoring," "anti-money-laundering monitoring") and would set the alarm off constantly, so people would learn to ignore it. The alarm stays quiet so that when it *does* sound, it means something.
- **Subject-matched, not text-matched, for the sensitive-domain flag.** It looks at the record's *name* for "juvenile / child welfare / family court," not at stray uses of "custody" in the body (police custody, data custody) — otherwise it flagged half the registry.

### Run it
```
python3 05-Reference/Tools/validate_registry.py
```
No arguments; it finds `04-Registry/` relative to itself. Needs `pyyaml` (`pip install pyyaml`). Exit code is non-zero only if there's an ERROR, which is what makes it usable as a CI gate.

---

## registry_extractor.py

Cross-reference + QA tool for the Bounded Power Framework registry. It re-reads
every `SCBP-REG-*.md`, rebuilds a typed dependency graph from each record's
Section 6, validates each record, and writes `edges.json` + `qa_report.md`.

### Run
```
python3 registry_extractor.py [REGISTRY_DIR] [OUTPUT_DIR]
```
- `REGISTRY_DIR` — defaults to `01-Bounded-Power-Framework/04-Registry`. Pass your
  path if running from elsewhere, e.g.
  `python3 registry_extractor.py ../01-Bounded-Power-Framework/04-Registry .`
- `OUTPUT_DIR` — where `edges.json` and `qa_report.md` are written (defaults to cwd).

Re-run any time the registry changes. No arguments needed if run from inside
`04-Registry/`.

### What it reports
- **Chokepoints** — in-degree per node (how many records depend on it).
- **Cycles** — mutual (two-node) dependencies.
- **Orphans** — records nothing depends on / that depend on nothing resolved.
- **QA issues** — three severities:
  - `ERROR`: empty/ghost file, filename↔YAML id mismatch, duplicate id, fewer than 3 stop paths.
  - `WARN`: status/`filed_by` mismatch, missing PUBLIC SOURCES banner, `indirect`/`both` with §3.5 = N/A, response-window ∉ 7–90, renewal ∉ 1–10, trigger count outside its SCBP-09 §II population band.
  - `INFO`: `UNKNOWN` non-consenting population (blocks band check), citation to a REG-id with no file.

### Outputs
- `edges.json` — `[{src, dst, type}]` typed edge list (type1/type2/type3).
- `qa_report.md` — the same report in markdown. (Generated — don't hand-edit it; it's overwritten on each run.)

### Notes / limits
- Edge resolution is heuristic (matches record names/acronyms + a curated
  institution alias map near the top of the file). Counts can shift ±1 as you
  refine that map — edit the `add(...)` / curated-alias block to sharpen.
- Pure stdlib (no dependencies). Python 3.8+.
