# Validator Coverage Matrix

**Purpose:** Define which review responsibilities belong to automated validation and which require Human Review under SCBP-09.

| Review Responsibility                    | Validator | Human Review |
| ---------------------------------------- | --------- | ------------ |
| Required section present                 | ✓         |              |
| Required field present                   | ✓         |              |
| Required YAML field present              | ✓         |              |
| Required Evidence Basis block present    | ✓         |              |
| Required threshold field present         | Partial   |              |
| Required stop-path field present         | ✓         |              |
| Required dependency field present        | Partial   |              |
| Required reversibility field present     | Partial   |              |
| Date formatting                          | ✓         |              |
| Registration identifier formatting       | ✓         |              |
| Cross-reference existence                | Partial   |              |
| Missing declarations                     | ✓         |              |
| Population-band calculation consistency  | Planned   |              |
| Aggregate-threshold consistency          | Planned   |              |
| Evidence Basis quality                   |           | ✓            |
| Source credibility                       |           | ✓            |
| Threshold justification quality          |           | ✓            |
| Stop-path independence credibility       |           | ✓            |
| Stop-path operational realism            |           | ✓            |
| Dependency classification correctness    |           | ✓            |
| Scope-boundary appropriateness           |           | ✓            |
| Reversibility assessment quality         |           | ✓            |
| Competing interpretations                |           | ✓            |
| Evidence disputes                        |           | ✓            |
| Challenge review                         |           | ✓            |
| Amendment review                         |           | ✓            |
| Novel authority classification questions |           | ✓            |
| Ambiguous public-source interpretation   |           | ✓            |
| Structural judgment calls                |           | ✓            |

## Principle

**Key:** ✓ = implemented in `validate_registry.py`. *Partial* = partially implemented — for cross-reference existence, filename↔ID and duplicate-ID checks are enforced but cross-references into `03-Examples/` are not yet checked; for threshold/dependency/reversibility rows, the validator enforces that the section and its Evidence Basis block are present, but does not yet check the presence of each individual field within the section (per-field presence remains a maintainer-discipline check, surfaced via the migration-safe Evidence Basis warnings). *Planned* = specified in SCBP-09 §II but not yet implemented in the validator; until then these remain maintainer-discipline checks. Stop-path floor (≥3, SCBP-09 §IV) and ISO-8601 date formatting are enforced as hard errors.

The Validator verifies completeness, structure, formatting, and the internal-consistency checks marked ✓ above.

Human Review evaluates evidence quality, reasoning quality, disputed interpretations, and judgment-dependent determinations.

The Validator does not determine truth.

Human Review does not replace validation.

Both are required components of SCBP-09 review.