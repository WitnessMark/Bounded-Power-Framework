# Pending Mechanism Records

This folder is for draft or submitted Mechanism Records that have **not** been accepted into the public registry.

Most users should not edit this folder directly. The normal path is:

1. Generate a record using the [AI Registration Bundle](../../00-Reading/06-AI-Registration-Bundle.md).
2. Submit it through the GitHub issue form: [**Submit a Mechanism Record**](https://github.com/WitnessMark/Bounded-Power-Framework/issues/new?template=submit-mechanism-record.yml).
3. The maintainer checks structural validity.
4. If accepted, the maintainer assigns the next registry number and moves the record into [`04-Registry/`](../README.md).

Pending records should keep the placeholder ID:

```yaml
mechanism_id: SCBP-REG-NNNN
```

Do not assign a number inside `_pending/`.
