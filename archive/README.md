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

Latest update (2026-12-14): the index contains 223 candidate records: 200 approved for the public calendar, 22 held for channel/date/subject review, and 1 with unknown eligibility. The dated records currently span only March 4 through December 11, 2026. There are no dated records yet for July 26, 2025 through March 3, 2026, so the archive is not complete and early infant footage remains the highest-priority research gap. The official July 24, 2026 first-birthday exhibition video from 市川市公式チャンネル was also added using its publication date as a fallback. Three additional date-verified videos from 動物日和Animal Days were added for October 28 and December 5–6, 2026. Twenty-five more HIRO@sea records were added from October footage, including seven Shorts held back because their descriptions identify only the month rather than a precise filming day. Twenty-three additional HIRO@sea videos from July through December 2026 were added after verifying each video page; two month-only November clips remain unclassified. Thirty videos from the permitted creator channel おうちで動物園 were added for December 3–11, 2026. Two additional macaque videos remain hidden until Punch is confirmed as the subject. Three more original Punch videos from ドローン空撮けいちゃんねる were added for March 4, 17, and 27, 2026. Nineteen videos from the Punch-support channel あつの動物バンザイ were added for May and June 2026. One baby-only video remains hidden because the available metadata does not prove the subject is Punch. Four additional original videos from ドローン空撮けいちゃんねる were added for March 11, March 31, April 2, and April 9, 2026. Seventeen additional Punch videos from the animal-focused creator channel あにまる俱楽部 were added using their publication dates as labelled fallbacks, with dated view snapshots preserved. Ten additional original Punch videos from ドローン空撮けいちゃんねる covering April 16, 21, 24, and 28, 2026 were added from individually checked Yutura video pages. Six additional Punch's Growth Diary videos from May and June 2026 and two December 9 videos from the independent zoo-at-home creator were added. A month-only April compilation and a May 17–18 multi-date video remain hidden until they can be assigned without guessing. Another 19 Punch's Growth Diary videos from July 5–22, 2026 were added after checking individual Yutura video pages for filming dates or upload-date fallbacks and recording the dated view-count snapshots. A further 15 Punch's Growth Diary videos from August, September, and November 2026 were added after checking the Yutura video pages for publication dates, filming-date evidence, and dated view-count snapshots. Five verified videos from Punch's Growth Diary covering July 20, 25, and 26, 2026 were added using explicit filming dates and view-count snapshots from Yutura. Three official Ichikawa City channel videos were added using their publication dates as clearly labelled fallbacks. One March 2026 upload showing Punch in October 2025 was added to the hidden review queue because it gives only a month, not an exact filming day, and the channel still needs classification. Five additional HIRO@sea videos from November 10–13, 2026 were added after confirming their filming dates in descriptions and checking their view counts on Yutura. HIRO@sea is classified as an individual wildlife videographer/creator based on its channel description and its statement that the Punch footage is original self-shot material. View counts retain their individual check dates.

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
