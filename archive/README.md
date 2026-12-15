# Punch Days — archive guide

**Last reconciled:** 2026-12-15  
**Archive window:** 2025-07-26 through 2026-12-11 (504 calendar dates)  
**Primary data source:** [`PUNCH_DAYS_VIDEO_INDEX.csv`](PUNCH_DAYS_VIDEO_INDEX.csv)

## Current index snapshot

These counts are calculated from the primary CSV on 2026-12-15. They are a snapshot, not permanent constants.

| Measure | Current value |
|---|---:|
| Unique YouTube video records | 313 |
| Records with an exact ISO archive date | 292 |
| Records with month-only date evidence | 11 |
| Public-calendar eligible records (`eligibility_status=included`) | 286 |
| Creators represented in public-calendar records | 20 |
| Calendar dates with at least one public-calendar record | 132 |
| Dates in the full calendar window | 504 |

There are 27 records not currently eligible for the public calendar. The CSV retains them for review; they are not public entries. Exact archive-date records can include records that are held from public display. Do not treat these figures as a claim that every filming date has been independently corroborated.

## Source of truth and file roles

- `archive/PUNCH_DAYS_VIDEO_INDEX.csv` — canonical video-level dataset. One row per unique YouTube video ID.
- `research/CREATOR_DIRECTORY.csv` — creator leads and catalogue-review status; it is not a complete list of every creator in the video index.
- `research/CREATOR_REVIEW_2026-12-15.md` and other dated research notes — research evidence and unfinished leads. Dated notes may describe partial passes; check their status before relying on them.
- `research/DAILY_COVERAGE_AUDIT.csv` — one row for every calendar date, with public eligible video count, coverage status, and search status.
- `research/DAILY_VIDEO_COUNTS_2025-07-26_to_2026-12-11.csv` — compact two-column daily count export derived from the canonical video CSV.
- `research/MONTHLY_VIDEO_COUNTS_2025-07_to_2026-12.csv` — monthly public eligible record and distinct-date totals derived from the canonical video CSV.
- `research/VIDEO_DISCOVERY_AND_CSV_PROTOCOL.md` — operational research and import rules.

**Never edit counts independently.** After changing the video index, regenerate both daily reports and the monthly report from the CSV. Preserve each date's existing `day_search_status`; update only its calculated count and coverage status unless new research actually changed the search state.

## Date meanings

- `archive_date` is the calendar date used by the website. Prefer a well-supported filming date.
- `upload_date` is the YouTube publication date and must remain separate.
- `date_basis=upload-date` means the filming date was not established and the publication date is being used as an explicitly labelled fallback.
- `month-only`, multi-day, conflicting, and unknown dates must not be converted into an invented exact day.
- A title date is not automatically a filming date. Words such as `再編集` mean “re-edited”; they do not mean “re-uploaded” and do not by themselves prove the original filming date. Seek corroboration tied to the specific video or footage.
- If title, description, thumbnail, publication timing, or creator statements conflict, hold the item for review. Never silently pick whichever date is most convenient.

## Public inclusion rules

Only records with `eligibility_status=included`, a valid `archive_date`, and an eligible known channel type appear on the public calendar. News/media publishers and unverified channels stay out of public display. A creator lead is not a verified video. A verified video is not necessarily original footage by that uploader; provenance must be represented accurately.

Multiple videos can belong to one date. Keep one row per video ID. Do not remove a duplicate-looking upload until checking whether it is a distinct edit, source, or recording.

## Archive boundaries

- Punch's timeline begins 2025-07-26. This is the birth-date anchor, not proof that a public video exists from that exact day.
- The current calendar ends 2026-12-11. Extend the range only as a deliberate product/data decision, updating the website and all reports together.
- 2026-12-08 is the last day Punch was in the enclosure. Later uploads may contain earlier footage or other official material; inspect the actual recording date and context.
- The 2026-12-15 Ichikawa City Zoological and Botanical Gardens video `ZeiBJjq3f58` is an enclosure diary about the other monkeys, not a Punch-footage entry. Keep it as a related reference, not in the daily Punch video index.

## Research status is not calendar coverage

A zero count means no currently eligible video record is indexed for that date. It does not mean no one filmed. Read `day_search_status` to understand whether the day has actually been searched, partially searched, or remains pending. Never label an unsearched day “no footage”.

## Required integrity checks after every data change

1. Parse CSV with a quote-aware parser; require exactly 13 columns per row.
2. Require unique, valid YouTube video IDs and canonical links.
3. Validate ISO dates and the archive window; do not discard valid delayed uploads.
4. Recompute daily and monthly totals from rows with `eligibility_status=included` and valid `archive_date`.
5. Ensure the daily audit contains exactly 504 dates from 2025-07-26 to 2026-12-11, in order.
6. Check that the public website filters match the documented eligibility rules.
7. Bump the CSV cache key in `index.html` whenever the CSV changes.
8. Record what was actually checked. Do not claim thumbnail, description, visual, or browser review unless it happened.
