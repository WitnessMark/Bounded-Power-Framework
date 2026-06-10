# Registry Aggregation Methodology

The registry can be analyzed record-by-record and also in aggregate. Aggregate analysis looks for structural patterns across Mechanism Records.

## Purpose

Aggregate registry analysis helps identify patterns such as:

- recurring capture-risk declarations;
- common weak points in stop paths;
- concentration of algorithmic or biometric authority;
- recurring dependency structures;
- high non-consenting affected populations;
- domains where reversibility is routinely weak;
- records with high trigger thresholds or long response windows.

## Limits

Aggregate analysis does not prove systemic wrongdoing by itself.

A pattern such as “many records identify capture risk” means:

> Among filed records, capture-risk indicators appear frequently enough to warrant pattern-level review.

It does **not** automatically mean:

> The institutions are captured.

The registry aggregates structural signals. It does not issue moral grades, certifications, or final judgments.

## Required caution for public-source records

Most records are third-party public-source records. Aggregation must preserve that status. A field marked `PUBLIC_SOURCES` means the authority has not confirmed the record.

Any aggregate claim should distinguish between:

- authority-filed records;
- third-party public-source records;
- records with `UNKNOWN` values;
- records with high or low evidence confidence if that field is later added.

## Recommended aggregate outputs

The registry may publish:

- a machine-readable `registry-index.yml`;
- a human-readable registry README table;
- a QA report;
- domain summaries;
- dependency-edge summaries;
- counts by classification, domain, jurisdiction, harm category, and filing status.

## What not to publish yet

Avoid publishing:

- compliance scores;
- institutional grades;
- risk rankings that appear definitive;
- automated “good/bad” labels;
- aggregate claims that ignore `UNKNOWN` fields or public-source status.

## Interpretation rule

Aggregate findings should be phrased as pattern observations, not final determinations.

Preferred:

> “Public-source records in this domain frequently declare Type 3 dependencies that may affect auditability.”

Avoid:

> “This domain is noncompliant.”

## Relationship to BPF

Aggregation is useful only if it strengthens the framework's core commitments: boundedness, reversibility, auditability, stoppability, and structural humility.
