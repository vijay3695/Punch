# Audit count reconciliation — 2026-12-19

This note resolves conflicting totals in the creator-audit deliverables. Counts below were recalculated from the actual CSV data rows (header excluded), not copied from older report prose.

## Authoritative file counts

| File / measure | Correct count | Basis |
|---|---:|---|
| `MASTER_PUNCH_CANDIDATES.csv` | 8,520 | 8,521 lines including header |
| `MASTER_UNRESOLVED_VIDEOS.csv` | 3,742 | 3,743 lines including header |
| `PROPOSED_ARCHIVE_ADDITIONS.csv` | 2,211 | 2,212 lines including header |
| Proposed additions already in canonical archive | 0 | Cross-checked by video ID in prior independent reconciliation |
| Proposed additions after 2026-12-11 | 24 | Filtered by `archive_date > 2026-12-11` |

## Resolution of each discrepancy

1. **2,211 vs 2,207 proposed additions:** 2,211 is the actual row count in `PROPOSED_ARCHIVE_ADDITIONS.csv` and is the correct proposal count. The 2,207 figure appears in the verification report as the denominator for a separate byte-exact title check (`2,207/2,207`); it is not the number of proposal rows. The four-row difference is not a basis for deleting four records.
2. **3,742 vs 3,701 unresolved videos:** 3,742 is the actual row count in `MASTER_UNRESOLVED_VIDEOS.csv`. The summary's 3,701 figure was stale/incorrect when presented as the file row count. Separately, the master candidate decision totals include 3,707 `research_only` decisions. These are three distinct measures and must not be conflated: unresolved-file rows (3,742), research-only decisions (3,707), and the obsolete 3,701 figure.
3. **24 vs 22 after the cutoff:** 24 rows in the proposal CSV have dates later than 2026-12-11. Of these, 22 have explicit title/description date bases and are dated 2026-12-12 through 2026-12-17. The remaining 2 are Cheeky Punch rows whose `date_basis` is `upload-date`; they are not confirmed filming dates and must not be treated as evidence of footage filmed after the cutoff. Therefore, report both counts with their meanings: 24 rows carry a post-cutoff archive_date; 22 have explicit post-cutoff filming-date evidence.
4. **8,520 vs 8,476 master candidates:** 8,520 is the actual row count in `MASTER_PUNCH_CANDIDATES.csv`. The 8,476 figure in the deliverables manifest and one summary section is stale. It is superseded by the current CSV.

## Important scope warning

These reconciliations correct counts only. They do **not** certify all 2,211 proposed records as suitable for the public archive. The proposed file remains a candidate import set pending the separate content/provenance/date review, particularly the upload-date fallback rows, memorial/post-cutoff entries, and any creator-level exclusions. Do not change the canonical archive solely because these totals have been reconciled.

## Corrected totals for reporting

- Master candidate rows: **8,520**
- Unresolved CSV rows: **3,742**
- Proposed additions: **2,211**
- Rows with dates after 2026-12-11: **24**
  - Explicit title/description date basis: **22**
  - Upload-date fallback: **2**
- Separate title-byte-exact check: **2,207/2,207 checked** (not proposal count)
- Master decision totals as recorded in the report: included **2,421**, excluded **2,359**, research_only **3,707**, pending **33** (sum **8,520**).


## Published website count — exact reproduction (2026-12-19)

The website's `approved()` function in `index.html` is the authoritative display filter. Applied verbatim to `archive/PUNCH_DAYS_VIDEO_INDEX.csv`:

- Canonical CSV data rows: **3,033**.
- Rows with no `archive_date`: **95**.
- Rows rejected by `eligibility_status !== included`: **11**.
- Remaining rows filtered for `channel_type` (`news/media`, `unknown`) or unapproved `upload-date` basis: **0**.
- Rows displayed by the website: **2,927**.
- Extracted YouTube video IDs among displayed rows: **2,927 unique IDs; 0 duplicates; 0 missing IDs**.
- Displayed filming-date range: **2025-11-23 through 2026-12-11**. The archive's requested timeline starts earlier, but this does not mean every date has a video.

The previously stated **2,990** figure is not reproducible from the canonical index and must not be used. It was an unsupported count. The website's headline count is calculated at runtime from the exact `approved()` filter, not hardcoded.


## Verified live-index count check — 2026-12-19
The canonical `archive/PUNCH_DAYS_VIDEO_INDEX.csv` was fetched from `main` and parsed row by row. It contains **3,033 rows**, **3,033 distinct video URLs**, and no duplicate video URLs. Applying the exact public website predicate (`archive_date` present, `eligibility_status=included`, channel type not `news/media` or `unknown`, and upload-date entries allowed only for `Cheeky Punch`) yields **2,927 indexed records**. This is a database row count, not proof that 2,927 videos were independently watched or visually verified. The previously stated **2,990** count was unsupported and must not be repeated. The live page counter should say “Indexed records” rather than imply complete video verification.
