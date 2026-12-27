# Clean v1 release gate

*Development-only. Keep this document, the preflight script beside it, and their outputs in the dated development archive. Do not copy any of them into the release repository.*

The new repository starts with the finished framework, not with a second copy of its development record. The dated development repository preserves the work and its provenance. Do not rename repositories, delete records, rewrite history, or publish the final v1 until the maintainer has reviewed the completed development and authorized the move.

## What stays in the archive

- All Git history, branches, tags, pull requests, issues, development discussion and release migration records. Create a new repository from a clean staging directory, not a fork or clone with retained history.
- Earlier editions and forms in `01-Framework/previous/` and `02-Forms/previous/`.
- Every change statement, reconciliation note, release baseline, dated implementation or adversarial audit, development decision record, review and development-only file. This includes the current Ethical Questions for Further Development document. If an unresolved question is still needed, write a short current-only statement of the question, not the history of its consideration.
- Historical crosswalks that describe earlier gaps, versions, or why changes were made. Replace useful traceability with a single current Core–form–bundle reference only if necessary.
- Old compiled site files, bundle outputs, hashes, registry data, examples and test artifacts that still contain historical edition identities or text. Regenerate them from the reviewed v1 source. Keep the originals in the development archive.
- Any remaining material identified by the file-by-file inspection as describing an earlier development decision, revision, rationale for a particular change, earlier draft, review, correction, audit result or link to one.

The original Reasoning and the supporting historical datasets are not development history. Retain their substantive explanation and evidence unless the maintainer directs otherwise. References to events studied in the historical datasets are distinct from references to revisions of the framework. Preserve the substantive current Core, current guidance, present-tense rule justifications, forms, functional tests, license, attribution, and future-facing requirements for versioning, oversight and record continuity. Do not change the meaning of an operative rule to remove a link or date.

## Prepare a release candidate

1. Freeze an exact reviewed development commit. Retain it in the dated archive. Inventory every file tracked by that commit, including hidden workflow and issue files, site source and generated files, data files, test fixtures, assets and license files. Read every retained text file and inspect retained binary/encoded content. Classify every source path as archive-only, current material to retain after review, or material to rewrite/regenerate. The source inventory remains in the archive.
2. Copy only the approved current material into a new empty staging directory. No `.git`, archive folder, development files, old compiled assets or hidden caches. Do not copy first and delete known files afterward.
3. Rewrite current documents to describe the finished v1 in the present tense, without historical change notes, earlier identifiers, dates or links to the archive. Remove historical navigation and old schema references that exist only for pre-release history. Preserve prospective requirements (6.5–6.6) for canonical text and future editions, and prospective records' version/review rules. Resolve open references without making retrospective changes to the archived originals.
4. Choose a single actual release date and use v1 consistently in the Core, forms, vocabulary, checker, guidance, headers, templates, metadata, examples, site and bundles. Re-evaluate every example and the project's own record against the finished text; issue new worked records when required. Do not silently restamp a prior finding or claim a prior review applies to v1. Prefer fresh synthetic test fixtures for the release schema, retaining every relevant safeguard test and discarding legacy-only schema compatibility material that exists solely for development history.
5. Rebuild every AI bundle, the public site (if included in the release), the aggregate example report and the canonical fingerprint registry from current sources. Build no old site files into the release. Inspect generated text and encoded assets as well as source files. All links must resolve without depending on historical development material. Preserve copyright/license notices and contributor credits without carrying a changelog.
6. Run the full current checker, bundle and safeguard tests, validate each current record, verify hashes, inspect the final site and links, and confirm there are exactly 101 current Core rules and four Floors unless the maintainer has approved a change. Verify all required files and that no protection has been lost. No real-world adoption, independent certification, or operative edition is implied by a clean release.
7. Run the archive-only [preflight script](DEVELOPMENT-ONLY-release-preflight.py) on the complete candidate. The automated path and text check is deliberately conservative; it reports possible residual references for correction. Review every final file (including binaries) individually and keep an external file-by-file approved SHA-256 manifest. Run the gate with that manifest. No file may be added after review; a changed hash requires review again. This script is a backstop, not proof of semantic completeness. The human review must also catch contextual references the scan cannot detect.
8. Show the maintainer the final file inventory and concise verification result. Only then, with approval, rename the current repository to the dated archive and create a fresh repository with the current name. Initialize its history with only the reviewed candidate. Verify the tree of the newly published repository matches the candidate; verify the initial history, metadata, site if present, workflow settings and links. Keep the preflight report and the source/disposition inventory in the dated archive, not the new repository.

## Gate usage

From the complete development checkout use:

```sh
python 05-Reference/03-Maintainer-Resources/DEVELOPMENT-ONLY-release-preflight.py inventory /path/to/development-checkout
python 05-Reference/03-Maintainer-Resources/DEVELOPMENT-ONLY-release-preflight.py inventory /path/to/clean-candidate
python 05-Reference/03-Maintainer-Resources/DEVELOPMENT-ONLY-release-preflight.py check /path/to/clean-candidate --approved /path/outside/candidate/approved-files.json
```

The inventory prints each relative path, SHA-256, classification and flagged historical wording. A clean candidate's approved-files JSON is an object mapping each individually reviewed relative path to its SHA-256, stored outside the candidate. Do not generate approval merely by hashing the candidate. Review every file, then record approval. The check fails on unreviewed, missing, changed, archive-only, hidden history, symlink or flagged files. It has no removal, migration or publication function.

This gate does not apply to ordinary revisions of the working development repository.
