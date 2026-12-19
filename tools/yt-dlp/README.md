# Punch Days channel research with yt-dlp

This helper collects **public video metadata only** from YouTube channel pages. It does not download video or audio files, re-host content, or alter the videos. It is intended to make channel-by-channel research repeatable without using GitHub Actions.

## What it collects

For each public video it records the video ID and URL, original title, description, upload date, view count, duration, channel/uploader fields, thumbnails, tags and other metadata returned by YouTube's extractor.

The script checks both regular uploads and Shorts when both channel URLs are supplied. Duplicate video IDs are skipped within one run.

## Install

### Android (Termux)

```sh
pkg update
pkg install python
python -m pip install -U yt-dlp
```

### Windows / macOS / Linux

Install Python 3, then:

```sh
python -m pip install -U yt-dlp
```

## Collect gechu7

Run from the repository root:

```sh
python tools/yt-dlp/collect_channel.py \
  "https://www.youtube.com/@gechu7/videos" \
  "https://www.youtube.com/@gechu7/shorts" \
  --output gechu7-research.jsonl
```

For a quick test of the first 20 entries on each page:

```sh
python tools/yt-dlp/collect_channel.py \
  "https://www.youtube.com/@gechu7/videos" \
  "https://www.youtube.com/@gechu7/shorts" \
  --limit 20 --output gechu7-test.jsonl
```

The collector makes one metadata request per video and waits 1.2 seconds between lookups by default. It appends to the output file, so use a new filename for a clean run.

## Date verification rules for Punch Days

The script deliberately does **not** decide the archive date automatically. Review each Japanese title and description:

1. An explicit filming date in the title takes priority.
2. Otherwise, use an explicit filming date in the description.
3. If neither gives a filming date, leave `archive_date` blank and mark the video for research. Never substitute upload date. The only exception is the user-approved Cheeky Punch channel; that exception must be explicitly labelled `upload-date` and must not be applied to other creators.
4. If a title and description disagree, hold the video for manual review.
5. If a video covers multiple days or only gives a month, keep it out of the dated calendar until a reliable exact date is established.

A video uploaded late at night or the following day can still belong to the prior filming date when the title or description explicitly says so. Keep the original Japanese title unchanged in the CSV.

## Thumbnails and viewing

The website uses YouTube's public thumbnail image endpoints as remote previews and links each thumbnail to the original YouTube video. It does not store or re-host the thumbnail or video. Thumbnail variants may differ in availability, so the site falls back from max-resolution to standard, high-quality and medium-quality thumbnails.

The metadata collector is not an ad blocker and does not play videos. For ad-free browsing in Firefox for Android, the official uBlock Origin add-on is available from Mozilla Add-ons; it only affects browsing inside Firefox, not the YouTube app or other apps. No ad-blocking guarantee is made for YouTube.

## Important

- Respect YouTube's terms, creator rights and rate limits.
- Do not use this tool to download, mirror or redistribute creators' videos.
- Do not treat view counts as timeless: retain the time/date when a count was checked.
- Do not infer filming dates from upload timestamps when the title or description is silent. Silence means unknown, not upload-date fallback.

## Full Atsu-channel audit

For the paired channels (main channel plus あつの動物バンザイ), use the dedicated resumable collector:

```sh
python tools/yt-dlp/collect_atsu_channels.py --all-videos
```

It checks Videos, Shorts, Streams and Playlists on both channels, discovers Punch-named playlists, and stores metadata-only results in `archive/research/atsu-ytdlp-candidates.jsonl`. See `archive/research/ATSU_CHANNEL_YTDLP_AUDIT.md` for the month-wise review procedure. This is a staging file; do not import candidates into the public CSV without subject, provenance and date verification.
