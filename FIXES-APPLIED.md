# Fixes Applied — Bounded Power Framework

Date: 2026-06-09. All five tools re-run clean after these changes
(validator 0/0/28, extractor 0/0/3-info, bundle verified, hashes 106/106).

## Record data fixes
- **SCBP-REG-0091 (FIDE):** `harm_categories_declared: 4` → YAML list of the four
  §4.7 "Could affect" pathways (agency_impairment, communicative_suppression,
  informational_sovereignty, bodily_harm_indirect); `entity_size` → `small`;
  `country` → `CH`; `domain` → YAML list.
  *Note for human review: FIDE §4.1 and §4.7 disagree on `bodily_harm_indirect`
  (not-applicable vs could-affect). I mirrored §4.7, which is the convention other
  records follow; the underlying contradiction is a substantive call left to you.*
- **SCBP-REG-0086 (Navajo Nation Exec):** `harm_categories_declared` comma-string →
  YAML list; `country` `United States` → `US`; `algorithmic_decision_systems_used`
  `UNKNOWN` → `unknown_or_partial`; `funding_types` prose string → controlled list
  (national_government_mandatory, federal_government_discretionary, mixed). The body
  text retains the fuller funding description.
- **SCBP-REG-0083 (Diocese) and SCBP-REG-0088 (Scouting America):**
  `algorithmic_decision_systems_used: no` → `false` (textual consistency; both
  already parsed as false).

## Tooling fixes
- **validate_registry.py:** added (a) list-type validation for
  `harm_categories_declared`, `domain`, `funding_types` (hard error if a scalar or
  string); (b) controlled-vocabulary checks for `entity_size` and
  `algorithmic_decision_systems_used` (hard error); (c) advisory WARN for `country`
  not in ISO-3166 alpha-2. These would have caught every record defect above.
- **build_bundle.py:** added `rewrite_links()` so relative links injected from
  canonical sources are recomputed for the bundle's `00-Reading/` location. Fixes
  the three broken `../../02-Forms` / `../../03-Examples` links in the generated
  bundle. SCBP-04/09 carry no relative links, so the clause byte-identity check is
  unaffected.
- **generate_hash_registry.py:** now auto-discovers and hashes **every**
  `04-Registry/SCBP-REG-*.md` record (REGISTRY RECORDS section), in addition to the
  canonical core — 106 artifacts total. Generated index/summary/README are
  deliberately left unhashed (rebuilt every change). Amendment text corrected to
  state history lives in version control (the generator overwrites in place).

## Doc fixes
- **05-Reference/01-Framework-Background/README.md:** broken link
  `06-Findability.md` → `Findability.md`.

## Tradeoff you accepted
Hashing all records means the hash registry must be re-minted on every record add
or edit, so it will change far more often than before. The benefit: silent edits to
any published record are now detectable via `--verify`.
