# Atsu channel month audit — progress snapshot (2026-12-17)

## Scope
Channels:
- Main: あつの気ままLIFE — https://www.youtube.com/@life_is_success
- Animal: あつの動物バンザイ — https://www.youtube.com/@あつの動物バンザイ

This is a progress note, not a completion certificate. The exhaustive yt-dlp collection has not yet run.

## March 2026
- Current archive index contains 41 Punch-related records with archive_date in March 2026.
- Only one of those is currently attributed to either Atsu channel:
  - 2026-03-06 — https://www.youtube.com/watch?v=bcBIuzDIDnM
  - Title: がんばれパンチくん【2026年3月6日】
  - Uploader: あつの気ままLIFE
  - Upload date: 2026-03-09
  - Description identifies Punch and Oran Mama footage from 2026-03-06.
- March remains INCOMPLETE. The channel's full Videos/Shorts/Streams/Playlists history has not been enumerated.

## April 2026
- Current archive index contains 35 Punch-related records with archive_date in April 2026.
- None is currently attributed to either Atsu channel.
- あつの動物バンザイ launched on 2026-04-02. Its profile describes it as a Punch support channel, so April must be checked from launch onward; the main channel must also be checked for continued uploads and collaborations.
- April remains INCOMPLETE. No absence conclusion can be drawn from the current CSV.

## Unresolved user-supplied seed
- Video ID: 6uXRCSn2W_Y
- URL: https://www.youtube.com/watch?v=6uXRCSn2W_Y
- Included as a seed in tools/yt-dlp/collect_atsu_channels.py.
- Title, uploader, upload date, filming date and relevance remain unverified. Do not add to the public CSV until verified.

## Discovery references checked in this pass
- YouTube result for bcBIuzDIDnM confirms title, uploader, publication date and description date: https://www.youtube.com/watch?v=bcBIuzDIDnM
- Main channel page lists the Punch playlist 「かんばれ！パンチくん」 (115 videos), plus a 362-video zoo Shorts playlist. The channel owner has stated that the second channel was created because Punch uploads exceeded the main channel's posting capacity, while main-channel Shorts would continue.
- Dedicated channel profile states it was created 2026-04-02 and describes it as a Punch support channel: https://yutura.net/channel/156373/
- No full channel export or exhaustive metadata scan was completed in this pass.

## Next required work
1. Run tools/yt-dlp/collect_atsu_channels.py --all-videos against both channels.
2. Inspect the candidate JSONL and failures log, resolving the seed ID.
3. Classify every Punch-related video, including Shorts and collaborations, by actual footage date and upload date.
4. Add verified missing IDs to archive/PUNCH_DAYS_VIDEO_INDEX.csv, preserving separate IDs even when dates match.
5. Rebuild daily and monthly coverage files only after CSV changes.
6. Mark March/April complete only after every relevant tab and Punch playlist has been checked.
