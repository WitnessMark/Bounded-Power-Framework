# Progress Notes

A plain record of where the project stands, so work can resume without having to remember. Newest entry first.

---

## 2026-10-01 — Registry cleanup and source links

### Done
- **Registry reduced to government bodies.** 61 records: SCBP-REG-0001 (the project itself) plus 60 government records, renumbered 0002–0061 with no gaps. Grouped: Shaker Heights (0002–0011), Cleveland (0012–0022), Cuyahoga County and regional (0023–0039), State of Ohio (0040–0049), Federal (0050–0057), other U.S. public bodies (0058–0061).
- **Private companies and nonprofits held back.** The 25 non-government records and 6 foreign/international records are kept out of the repo until a lawyer has reviewed them.
- **Names removed.** Personal names replaced with job titles. Only building names, law names, and three people with standing convictions remain (the name checker has an allowlist for the buildings).
- **Every record (0002–0061) has a link and an exact quote for every Source(s) entry.** The checker opens each link and searches the page for the quote. Several factual errors were found and corrected along the way.
- **Authority Response / Correction form** added (`.github/ISSUE_TEMPLATE/authority-response.yml`), and a note at the top of every record pointing to it.
- **AI bundle** now requires a link and exact quote for every source (step 5.6).
- **Examples** no longer name real companies.
- **The Registry check saves its results** to `05-Reference/Tools/last-check-report.txt` after every run.

### Still open
1. **Turn on strict mode.** Once the check report shows no "no link", "dead source link", or "quote not found" warnings for 0002–0061, set `STRICT_SOURCE_LINKS = True` in `05-Reference/Tools/validate_registry.py`. Missing or wrong links then block a record.
2. **SCBP-REG-0001** (the project's own record) has no links yet. Its sources are the repo's own documents; decide whether self-registrations cite repo files (which only work once the repo is public) or are exempt.
3. **Sites that block automatic checking** (census.gov, hudoig.gov, themarshallproject.org) stay on the check-by-hand list.
4. **Quotes anchor one main claim per entry**, not every number. Specific figures in the text (budgets, staff counts) are not all individually verified.
5. **Federal group sources are thin.** Records 0050–0061 mostly cite one or two pages each (the founding statute or the agency's own "about" page). They could be strengthened with more specific sources later.
6. **Held-back records** (25 private, 6 foreign/international) — decide after legal review.
7. **Parked items** — see `Parked-Items.md` (rules review; incident-reporting idea).

### How updates have been done
Changes are prepared as a zip, copied into the local repo folder with GitHub Desktop (Pull first, then paste and Replace, then Commit and Push). Claude has read-only access to the WitnessMark organization's repos.
