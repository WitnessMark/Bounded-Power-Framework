Canonical Text Standard

All canonical framework documents are encoded as UTF-8 plain text with Unix line endings.

Trailing spaces, tabs, and non-printing characters are prohibited.

Hashes are calculated only from the canonical form of the document.

Canonical Text Standard
Encoding: UTF-8 (no BOM)
Line endings: Unix LF (\n)
Indentation: spaces only (no tabs)
Trailing spaces: none
Quotes: straight quotes only (" and ')
Dashes: ASCII hyphen-minus (-) unless a longer dash is intentional
Whitespace: single space between words
Blank lines: no more than one consecutive blank line
File end: exactly one newline at end of file
Quick checklist (human pass)

Save file as UTF-8 (no BOM).

Convert line endings to LF.

Replace tabs → spaces.

Remove trailing spaces.

Replace smart quotes → straight quotes.

Ensure one blank line max between blocks.

Ensure final newline at end of file.

Optional lightweight header (not in the constitution text)

Keep this in the repository README or build notes:

Canonical Text Format

All framework documents are stored as UTF-8 (no BOM) plain text with Unix LF line endings.
Tabs and trailing spaces are prohibited. Quotes must be straight ASCII quotes.
Hashes are calculated from this canonical representation only.

Once SCBP-01 passes this normalization, it's ready to hash and archive.
