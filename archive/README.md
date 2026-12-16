# Punch Days — archive guide

**Last reconciled:** 2026-12-16  
**Archive window:** 2025-07-26 through 2026-12-11 (504 calendar dates)  
**Primary data source:** [`PUNCH_DAYS_VIDEO_INDEX.csv`](PUNCH_DAYS_VIDEO_INDEX.csv)

## Current index snapshot

Counts below are calculated from the canonical video CSV on 2026-12-16.

| Measure | Current value |
|---|---:|
| Unique YouTube video records | 317 |
| Records with an exact ISO archive date | 295 |
| Records without an exact archive date | 22 |
| Public-calendar eligible records | 287 |
| Creators represented in public-calendar records | 21 |
| Calendar dates with at least one public-calendar record | 133 |
| Dates in the full calendar window | 504 |

These are index counts, not proof that all creators or all filming dates have been found. Exact archive dates can include publication-date fallbacks; distinguish filming-date evidence from upload-date evidence.

## Source of truth and file roles

- `archive/PUNCH_DAYS_VIDEO_INDEX.csv` — canonical video-level dataset; one row per unique YouTube video ID.
- `research/CREATOR_DIRECTORY.csv` — creator leads and catalogue-review status; not a complete list of creators in the index.
- `research/CREATOR_REVIEW_2026-12-15.md` and other dated research notes — research evidence and unfinished leads; check their status before relying on them.
- `research/DAILY_COVERAGE_AUDIT.csv` — one row per calendar date, public eligible video count, coverage status, and search status.
- `research/DAILY_VIDEO_COUNTS_2025-07-26_to_2026-12-11.csv` — compact two-column daily count export derived from the canonical CSV.
- `research/MONTHLY_VIDEO_COUNTS_2025-07_to_2026-12.csv` — monthly public eligible record and distinct-date totals derived from the canonical CSV.
- `research/VIDEO_DISCOVERY_AND_CSV_PROTOCOL.md` — research, date verification, eligibility, and import procedure.

Never edit counts independently. After changing the video index, regenerate all daily and monthly reports from the canonical CSV. Preserve each date's existing `day_search_status`.

## Date meanings

- `archive_date` is the calendar placement date.
- `upload_date` is the YouTube publication date.
- `date_basis=upload-date` means filming date was not established and publication date is an explicitly labelled fallback.
- Multi-day, conflicting, month-only, and unknown dates must not be forced into an invented exact day.
- `再編集` means “re-edited”, not “re-uploaded”. A short date in a re-edit title does not prove the filming date.
- If title, description, thumbnail, publication timing, or creator statements conflict, hold the record for review.

## Public inclusion

Only `eligibility_status=included` records with valid exact dates appear on the calendar. News/media publishers and unverified reposts are excluded from original-footage entries but may be used as discovery leads. A verified video is not automatically original footage by that uploader.

## Archive boundaries

- Timeline begins 2025-07-26 and currently ends 2026-12-11.
- 2026-12-08 is the last day Punch was in the enclosure. Later uploads may contain older footage; inspect the recording date.
- The 2026-12-15 zoo enclosure diary `ZeiBJjq3f58` is about the other monkeys, not a Punch-footage entry. Keep it as a related reference, not a daily Punch video.
- A zero count means no eligible video is currently indexed, not that nobody filmed.

## Integrity checks after every data change

1. Quote-aware parse; exactly 13 columns per row.
2. Unique valid YouTube IDs and canonical links.
3. Validate dates and archive window; allow delayed uploads.
4. Recompute daily and monthly totals from included records.
5. Daily audit must contain exactly 504 ordered dates.
6. Check website eligibility filters.
7. Bump the website CSV cache key whenever the CSV changes.
8. Never claim visual, thumbnail, or description review unless actually performed.
