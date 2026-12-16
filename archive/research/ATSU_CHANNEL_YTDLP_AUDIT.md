# Atsu channels — exhaustive Punch video collection

This audit covers both channels operated by the same creator:

- Main: https://www.youtube.com/@life_is_success
- Animal: https://www.youtube.com/@あつの動物バンザイ

The collector at tools/yt-dlp/collect_atsu_channels.py uses yt-dlp for metadata only. It does not download or re-host video/audio.

## Install

python -m pip install -U yt-dlp

Android Termux:
pkg update
pkg install python
python -m pip install -U yt-dlp

## Full collection

Run from the repository root:

python tools/yt-dlp/collect_atsu_channels.py --all-videos

It enumerates Videos, Shorts, Streams and Playlists tabs on both channels, discovers playlists with Punch/パンチ in their names, and fetches full metadata for every discovered video ID. It also fetches the user-supplied video 6uXRCSn2W_Y.

A full scan can take a while because each individual video metadata request is rate-limited by a default 1.2-second delay. Results are checkpointed after each video. Rerunning resumes from existing JSONL records. Do not run two collectors against the same output simultaneously.

## Faster discovery pass

python tools/yt-dlp/collect_atsu_channels.py

This fetches metadata for title matches plus all items in detected Punch playlists. It is useful for a first pass but is not exhaustive: videos without Punch in their title and absent from a Punch playlist may be missed. Use --all-videos for the full channel sweep.

## Small test

python tools/yt-dlp/collect_atsu_channels.py --limit-per-tab 10 --output /tmp/atsu-test.jsonl

## Output

- archive/research/atsu-ytdlp-candidates.jsonl — one record per unique video ID, with description, upload date, views, channel identity, playlist membership and discovery sources.
- archive/research/atsu-ytdlp-candidates.failures.txt — pages/videos that yt-dlp could not inspect.

This is a staging dataset, not the public archive CSV. Review every candidate's subject, title, description, upload date, channel, footage provenance and filming-date evidence. Keep filming date separate from upload date. Multiple distinct videos from one filming date remain separate rows; identical video IDs across channels/playlists remain one record.

Review the output month by month starting March 2026. Do not mark a month complete until all tabs and detected Punch playlists have been enumerated and every candidate classified.

## Troubleshooting

Update yt-dlp first: python -m pip install -U yt-dlp
If YouTube blocks requests temporarily, stop and retry later; do not increase concurrency.
Private, deleted or unavailable videos must remain in the failures log, not be assigned invented metadata.
This workflow does not use GitHub Actions and does not download or re-host creator videos.
