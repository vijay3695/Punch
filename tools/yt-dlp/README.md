# Punch Days channel research with yt-dlp

This helper collects **public YouTube metadata only**. It does not download, mirror, or re-host video/audio files.

## Sources scanned

The dedicated Atsu collector checks the Videos, Shorts, Streams and Playlists tabs of both:
- あつの気ままLIFE — https://www.youtube.com/@life_is_success
- あつの動物バンザイ — https://www.youtube.com/@あつの動物バンザイ

It also enumerates playlists whose title contains パンチ or Punch. The default scan targets Punch-title matches and entries in those playlists. `--all-videos` expands discovery to every upload on both channels.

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

## Safe, resumable collection

Run from the repository root:
```sh
python tools/yt-dlp/collect_atsu_channels.py
```

Default safeguards:
- 120 detailed metadata lookups per run
- 8 failed lookups before stopping
- 20-second timeout per yt-dlp request
- 12-minute total runtime cap
- 0.4-second delay between detailed lookups
- JSONL checkpoint and failure report written after every attempted video

The output is a staging dataset at `archive/research/atsu-ytdlp-candidates.jsonl`; failures are written to `archive/research/atsu-ytdlp-candidates.failures.txt`. Existing IDs are resumed rather than fetched again. Re-run the same command to continue with candidates not yet saved. No GitHub Actions run is required for local collection.

For a small diagnostic sample:
```sh
python tools/yt-dlp/collect_atsu_channels.py --limit-per-tab 5 --max-fetch 10 --max-runtime-minutes 3
```

For wider discovery:
```sh
python tools/yt-dlp/collect_atsu_channels.py --all-videos --max-fetch 120 --max-errors 8 --max-runtime-minutes 12
```

Do not remove the caps for a routine run. The workflow, if manually dispatched, uses the same strict caps and has a 15-minute job timeout. It is manual-only; commits to the repository do not automatically consume Actions minutes.

## Date verification rules

The collector stages metadata; it does **not** decide filming dates or import records into the public index.

1. An explicit filming date in the title is strong date evidence.
2. Otherwise, use an explicit filming date in the description.
3. If neither provides a filming date, use the YouTube publication date only as a clearly labelled upload-date fallback when the archive's inclusion rules permit it.
4. If title and description disagree, hold the video for manual review.
5. If footage spans multiple dates or gives only a month, do not guess an exact date.

Keep `archive_date` (filming date) separate from `upload_date`. Keep multiple distinct video IDs for the same date. Deduplicate only by YouTube video ID.

## Important

- Respect YouTube's terms, creator rights, rate limits and zoo filming rules.
- Never treat upload date as filming date without clearly recording the fallback.
- Do not import candidates without verifying Punch is actually visible/relevant, source eligibility, original creator, and date evidence.
- Do not treat a successful channel enumeration as proof every creator has been found.
- View counts are time-sensitive; store the date checked.
- The website links to the original YouTube videos and uses public thumbnail previews; it does not host creator media.
