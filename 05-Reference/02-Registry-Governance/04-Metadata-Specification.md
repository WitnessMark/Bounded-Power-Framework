# Mechanism Record Metadata Specification

Mechanism Records use YAML frontmatter so the registry can be read by humans and machines.

## Current status

The current YAML schema is sufficient for v1 registry operation. It supports:

- identity;
- filing status;
- lifecycle dates;
- authority classification;
- domain and jurisdiction;
- population estimates;
- harm categories;
- trigger thresholds;
- dependency counts;
- capture-risk flags;
- publication and honesty assertions.

## Design principle

Do not add metadata fields merely because they are interesting. Add fields only when they unlock registry functionality, validation, aggregation, or lifecycle clarity.

## Candidate future fields

These fields are not required in v1, but may be considered after testing.

```yaml
record_scope: single_authority
```

Possible values:

- `single_authority`
- `coordinating_layer`
- `departmental_mechanism`
- `multi_record_family`
- `example`
- `framework_self_record`

Purpose: prevents bad aggregation by distinguishing one mechanism from a coordinating layer or record family.

```yaml
evidence_confidence: medium
```

Possible values:

- `low`
- `medium`
- `high`

Purpose: communicates the strength of public-source evidence without pretending public-source records are authority-confirmed.

```yaml
source_basis:
  - public_sources
  - authority_documents
  - legal_filings
  - media_reporting
  - government_data
```

Purpose: supports evidence-quality filtering and aggregate analysis.

```yaml
related_records:
  parent: UNKNOWN
  children: []
  peers: []
```

Purpose: supports decomposition of whole-government or multi-mechanism authorities.

```yaml
aggregation_flags:
  high_capture_risk: false
  high_nonconsenting_population: false
  algorithmic_or_biometric_system: false
  weak_stop_path_visibility: false
  high_dependency_load: false
```

Purpose: supports dashboards without turning the registry into a rating system.

## v1 recommendation

Do not add these fields to the form yet. First validate the current schema, index generation, and submission workflow. Add new fields only after repeated registry use shows a real need.
