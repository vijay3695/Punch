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

Latest update (2026-12-15): the index contains 296 unique video records: 269 approved for the public calendar, 26 held for creator/date/subject review, and 1 with unknown eligibility. Two videos whose titles say December 9 are now unclassified pending filming-date confirmation because the zoo reported Punch was indoors from opening on December 9. There are no duplicate YouTube video IDs. Dated entries currently span February 13 through December 11, 2026. Seventeen creator channels currently have approved entries. The period July 26, 2025 through February 12, 2026 still has no dated records, so the archive is not complete; the earliest infant period remains the highest-priority research gap.

Newly researched creators: なみあのチャンネル, with two videos added using filming dates stated in descriptions; ぴよZOO, with two videos added using filming dates stated in descriptions; and ゆるっとらべるちゃんねる, with its September 18 video added using an explicitly labelled upload-date fallback. Additional missing footage from サラクール探検千旅チャンネル / ちたびチャンネル was added for August 14, 22, 26 and 30; a publication-before-filming conflict remains held for review. ABC movies (with additional June, July, August, October, November and December footage), Panchi & Animals JP, 青空aozora, へんないきものチャンネル, and るいちゃんねる🍼 remain represented. Punch Growth Diary also had two missing Shorts added. New leads みーちゅん and ふふふの雑記帳 are in the creator review register pending footage-origin verification. A December 8 boundary audit also found further dated gechu7 uploads and ABC Movies social posts that need stable YouTube IDs before import. Videos uploaded a day after filming remain filed under the explicit filming date. Date conflicts are held for review instead of being silently corrected. The final enclosure-day check uses December 8, 2026 as the cutoff: a December 9+ upload is not treated as a new enclosure visit unless filming evidence supports it. The five December 8-dated videos from おうちで動物園 that appeared on December 9 remain assigned to December 8 because their titles explicitly state December 8. Two separate videos titled December 9 were removed from the dated calendar pending confirmation; their descriptions do not state when the footage was recorded. The redesigned site has a Punch still, searchable archive, creator filter, date calendar, and responsive video cards. GitHub Pages deployment still needs a live check.
## Required final checks

- Check every month from July 26, 2025 through December 11, 2026.
- Ensure the final month stops at December 11, 2026.
- Deduplicate by YouTube video ID.
- Keep every date in the calendar even when it has zero videos.
- Count records by month and date, and report unclassified/conflicting records separately.

## Multiple videos on one date

A date can contain any number of eligible videos. Do not limit a date to one video.

For each date, present videos grouped by creator/channel. Within each creator group, sort by view count from highest to lowest. Preserve the view count and the date/time it was checked because YouTube view counts change. If view counts are unavailable, mark them as unavailable and place those entries after entries with known counts; never invent a count.

Recommended display order:
1. Date heading.
2. Creator/channel name.
3. Videos from that creator sorted by views (descending).
4. Each entry shows original title, YouTube link, views checked, upload date, and filming-date evidence.

## Channel eligibility and news exclusion

Exclude news channels and news-media publishers from the memorial archive, even when they publish footage featuring Punch. This includes television news networks, newspaper/news websites, wire services, and channels whose primary purpose is reporting news/current affairs.

Prefer original footage creators, zoo/official sources, and individual photographers or videographers. Do not classify a channel from its name alone. Check its About page, channel description, and the nature of its uploads. If the channel type is unclear, mark it `channel-review` and keep it out of the public-ready list until reviewed.

Keep an internal exclusion log with channel name, channel URL, reason for exclusion, and review evidence. Do not silently delete evidence of a rejected candidate.

## Additional data fields

Track at least:
- `creator` — channel/creator display name.
- `creator_url` — channel URL.
- `views_count` — observed YouTube view count.
- `views_checked_at` — date the view count was checked.
- `channel_type` — individual creator, zoo/official, news/media, or unknown.
- `eligibility_status` — included, excluded-news, or channel-review.


## New creator lead: gechu7

The individual creator channel [gechu7](https://www.youtube.com/@gechu7) has been reviewed and classified as a relevant non-news creator. Its public channel index exposes at least 12 Punch-related regular uploads and 20 Shorts with filming-date labels clustered on December 1, 2, 4, 6 and 8, 2026. The title list is recorded in `research/GECHU7_REVIEW.md`; these are discovery candidates only until stable video IDs, full descriptions, upload dates and duplicate checks are collected. A malformed Shorts date is held for review rather than guessed.

## Metadata-only collection

A small `yt-dlp` collector is available under `tools/yt-dlp/`. It reads public channel Videos/Shorts pages and writes metadata JSONL (title, description, upload date, views, thumbnail URLs and video IDs) without downloading video/audio files. This avoids GitHub Actions usage. Use it channel by channel, then verify filming dates from title/description before importing records.

The Punch Days site does not embed YouTube players or insert advertising. It displays remote YouTube thumbnails and links to the original video. Ads, if any, are controlled by YouTube when the user opens the original video. A browser content blocker is separate from this archive and is not built into the site.
