# Punch Days — YouTube video index

## Archive coverage

**July 26, 2025 through December 11, 2026 (inclusive).**

This is the corrected project-wide date range. The calendar must contain every date in this interval, including dates with no indexed videos.

## What belongs in the index

- YouTube video links featuring Punch-kun.
- Multiple videos may be listed for one archive date.
- Preserve each video's original title, channel and URL.
- Do not download or re-host videos.

## Date assignment rules

Use the following evidence hierarchy:

1. An explicit filming/recording date in the video title.
2. An explicit filming/recording date in the description.
3. The YouTube publication date only as a fallback, and label it as an **upload date**, not a filming date.
4. If dates conflict, preserve the conflict in the evidence field and mark the record for manual review. Do not silently choose a date.
5. If no reliable date is available, place the video in a separate unclassified queue rather than guessing.

The CSV field `archive_date` is the date used to place the link on the calendar. `date_basis` records whether it came from the title, description, or upload-date fallback.

## Current dataset status

`PUNCH_DAYS_VIDEO_INDEX.csv` is an **initial research batch**, not a complete archive. Its existing entries are mainly from 2026 and must not be mistaken for full coverage of the July 26, 2025–December 11, 2026 interval.

Research must continue month by month, including early infancy footage from July 26, 2025 onward. Search results and third-party channel indexes are discovery aids; confirm the video title, description and publication date against the YouTube video or a reliable indexed copy before marking a record verified.

## Required final checks

- Check every month from July 26, 2025 through December 11, 2026.
- Ensure the final month stops at December 11, 2026.
- Deduplicate by YouTube video ID.
- Keep every date in the calendar even when it has zero videos.
- Count records by month and date, and report unclassified/conflicting records separately.
