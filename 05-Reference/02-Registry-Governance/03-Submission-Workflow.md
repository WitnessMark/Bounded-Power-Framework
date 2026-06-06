# Submission Workflow

This document defines the simple public submission path for adding Mechanism Records to the Bounded Power Framework registry.

## Principle

**Numbers belong to the registry, not to the drafter.**

A person, AI assistant, researcher, journalist, or authority may draft a Mechanism Record, but the registry assigns the permanent `SCBP-REG-####` number only when the record is accepted.

Drafted records use:

```yaml
mechanism_id: SCBP-REG-NNNN
```

The filename should also keep `NNNN` until filing:

```text
SCBP-REG-NNNN-{DESCRIPTIVE-SUFFIX}.md
```

## Normal public path

1. The user generates a Mechanism Record using `00-Reading/06-AI-Registration-Bundle.md`.
2. The user opens a GitHub issue using the **Submit a Mechanism Record** issue form.
3. The user pastes the full generated record into the form.
4. The maintainer performs structural review only.
5. If accepted, the maintainer assigns the next number, replaces `NNNN`, and files the record in `04-Registry/`.
6. The registry index and README are regenerated.

## Structural review only

The maintainer checks:

- all 13 sections are present;
- YAML frontmatter is present and parseable;
- required YAML fields are present;
- `SCBP-REG-NNNN` remains unnumbered in submitted drafts;
- third-party records carry the `PUBLIC SOURCES ONLY` banner;
- numerical fields fall within SCBP-09 bounds where machine-checkable;
- the record does not obviously duplicate an existing filed authority;
- the filename uses the registry naming convention.

The maintainer does **not** certify truth, endorse the authority, or editorially approve the record's conclusions.

## Pending folder

`04-Registry/_pending/` exists as a holding area for drafts, but the preferred public path is the issue form. Files in `_pending/` are not accepted registry records.

## Accepted registry folder

Accepted records live directly inside `04-Registry/` and use permanent IDs such as:

```text
SCBP-REG-0079-CVAI.md
```

Accepted records should be included in the generated registry index.
