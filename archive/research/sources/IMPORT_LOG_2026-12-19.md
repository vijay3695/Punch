# Archive import — 2026-12-19

## Imported

- Added **2,187** unique video records from `PROPOSED_ARCHIVE_ADDITIONS.csv` to the canonical index.
- The additions are within the public archive window: 2025-07-26 through 2026-12-11.
- All 2,187 IDs were checked against the 8,520-row master candidate audit: each matched a record with `decision=included` and the same filming/archive date.
- No proposal ID duplicated an existing canonical video ID.
- The additions contain 1,213 title-dated records, 913 description-dated records, and 61 approved Cheeky Punch upload-date fallbacks.
- Video formats: 1,014 regular videos and 1,173 Shorts.
- Blank view counts were retained as blank; no view counts were invented.

## Not imported into the current calendar

The remaining 24 proposals have archive dates after 2026-12-11. They remain in the proposal/research CSV and were not discarded. Of these, 22 use explicit title/description dates after the cutoff and 2 Cheeky Punch records use the approved upload-date fallback. They can be reviewed separately if the archive window is extended.

## Rebuilt outputs

- Canonical index: 3,033 unique video rows.
- Public-calendar eligible rows: 2,927 (exact website inclusion filter; includes 61 explicitly approved Cheeky Punch upload-date entries).
- Exact archive-date rows: 2,938; blank-date rows: 95.
- Public creators: 35.
- Dates with at least one public-calendar video: 232 of 504.
- These are row counts, not proof that all filming dates or creators have been found. Each record's evidence status remains governed by its row-level review fields.
- Daily coverage and daily/monthly counts were regenerated from the canonical index; existing per-day search-status notes were preserved for the 504-day window.
- Website CSV cache key was bumped and same-day creator groups are ordered by highest view count, then creator name; videos within a creator remain ordered by views.

This import validates record linkage, dates, IDs, schema, and audit decisions. It does not claim that every video was individually watched end-to-end; the creator verification report documents its sampling/re-fetch scope.


## Supplemental correction — Go, Punch, go! (2026-12-19)

- Removed seven legacy Go, Punch, go! rows that had incorrectly used upload date as filming date; their `archive_date` is now blank and they remain research_only pending exact filming-date evidence.
- Recovered the explicit November 28 filming date for `g-9BtVRuqmQ`; corrected it to included and added it to the canonical index and proposal set.
- Added `6kDxNELrEWw` as a research-only record dated November 15, 2026; visual confirmation of Punch in the footage remains pending.
- Canonical index now contains 3,033 rows, of which 2,927 are public-calendar eligible under the website filter. Go, Punch, go! now has 7 public dated entries in November and 1 in December (December 6). The remaining 216 date-review items are not yet resolved.
- Rebuilt daily/monthly counts from the corrected canonical index. Website cache key bumped to v23.


## Global filming-date policy correction — 2026-12-19

- Found 59 non-Cheeky records in the canonical index using `date_basis=upload-date`. These had been assigned upload dates as calendar dates under the old protocol.
- Quarantined all 59 from the filming-date calendar: `archive_date` cleared, `date_basis` changed to `unknown`, and records retained in `archive/research/sources/LEGACY_UPLOAD_DATE_REVIEW_QUEUE.csv` for title/description/visual date re-check. 57 had been public-included; 2 were already channel-review.
- The only remaining upload-date fallback in the public calendar is the user-approved Cheeky Punch exception. The website filter now enforces this exception and rejects upload-date records from all other creators.
- Rebuilt daily/monthly counts from the corrected index. Public-calendar eligible rows after the correction: 2927.
