# Punch Days — archive guide

**Last reconciled:** 2026-12-19
**Archive window:** 2025-07-26 through 2026-12-11 (504 calendar dates)  
**Primary data source:** [`PUNCH_DAYS_VIDEO_INDEX.csv`](PUNCH_DAYS_VIDEO_INDEX.csv)

## Current index snapshot

Counts are calculated from the canonical video CSV on 2026-12-19 using the exact website inclusion filter.

| Measure | Current value |
|---|---:|
| Unique YouTube video records | 3,033 |
| Records with an exact ISO archive date | 2,938 |
| Records without an exact archive date | 95 |
| Public-calendar eligible records | 2,927 |
| Creators represented in public-calendar records | 35 |
| Calendar dates with at least one public-calendar record | 232 |
| Dates in the full calendar window | 504 |

These are structural counts from the current CSV and the exact website inclusion filter, not a claim that every creator or filming date has been found. The 3,033 rows have unique YouTube video IDs. The 2,927 public-calendar records include the explicitly approved Cheeky Punch upload-date fallback; distinguish filming evidence from upload-date evidence. A record count is not a count of independently verified filming days.

## Source of truth and file roles

- `archive/PUNCH_DAYS_VIDEO_INDEX.csv` — canonical video-level dataset; one row per unique YouTube video ID.
- `research/CREATOR_DIRECTORY.csv` — creator leads and catalogue-review status; not a complete list of indexed creators.
- `research/CREATOR_REVIEW_2026-12-15.md` and other dated notes — research evidence and unfinished leads; check status before relying on them.
- `research/DAILY_COVERAGE_AUDIT.csv` — one row per date, eligible count, coverage status, and search status.
- `research/DAILY_VIDEO_COUNTS_2025-07-26_to_2026-12-11.csv` — compact daily count export.
- `research/MONTHLY_VIDEO_COUNTS_2025-07_to_2026-12.csv` — monthly eligible-record and distinct-date totals.
- `research/VIDEO_DISCOVERY_AND_CSV_PROTOCOL.md` — research, date verification, eligibility, and import procedure.
- `research/FEBRUARY_2026_VIDEO_RESEARCH.md` — February 2026 findings, additions, and unresolved candidates.

Never edit counts independently. Regenerate all reports from the canonical CSV after each data change, preserving each date's existing `day_search_status`.

## Date meanings

- `archive_date` is the calendar placement date; `upload_date` is YouTube publication date.
- `date_basis=upload-date` means filming date was not established and publication date is an explicitly labelled fallback.
- Multi-day, conflicting, month-only, and unknown dates must not be forced into an invented exact day.
- `再編集` means “re-edited”, not “re-uploaded”. A short date in a re-edit title does not prove filming date.
- If title, description, thumbnail, publication timing, or creator statements conflict, hold the record for review.

## Public inclusion

Only `eligibility_status=included` records with valid exact dates appear on the calendar. News/media publishers and unverified reposts are excluded from original-footage entries but may be used as discovery leads.

## Archive boundaries

- Timeline begins 2025-07-26 and currently ends 2026-12-11.
- 2026-12-08 is the last day Punch was in the enclosure. Later uploads may contain older footage; inspect recording date and context.
- The 2026-12-15 zoo enclosure diary `ZeiBJjq3f58` is about other monkeys, not a Punch-footage entry. Keep it as a related reference.
- A zero count means no eligible video is currently indexed, not that nobody filmed.

## Integrity checks after every data change

1. Quote-aware parse; exactly 13 columns per row.
2. Unique valid YouTube IDs and canonical links.
3. Validate dates and archive window; allow delayed uploads.
4. Recompute daily and monthly totals from included records.
5. Daily audit must contain exactly 504 ordered dates.
6. Check website eligibility filters.
7. Bump website CSV cache key whenever the CSV changes.
8. Never claim visual, thumbnail, or description review unless actually performed.
