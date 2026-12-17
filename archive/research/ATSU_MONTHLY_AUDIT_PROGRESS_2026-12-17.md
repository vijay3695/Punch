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

## All-creator expansion — March and April (continued 2026-12-17)

This pass is not limited to the Atsu channels. Global Japanese/English YouTube discovery and source-credit checks were used to identify additional individual creators.

### Newly verified original-footage creator
- **ヒダマリノミ日誌 / Hidamarinomi_diary** — https://www.youtube.com/@achichi_15
- Creator's own description for the March 6 video explicitly says they visited Ichikawa City Zoo on March 6, 2026 to see Punch. The creator profile says the channel uploads its own recordings and prohibits unauthorized reuploads.
- Added: https://www.youtube.com/watch?v=dwfPq73Fw-I
  - Filming date: 2026-03-06 (description)
  - Upload date: 2026-03-09
- This is a distinct video ID from the existing March 6 Atsu upload and must remain a separate archive record.

### Additional verified video from an already known creator
- **青空aozora** — added https://www.youtube.com/watch?v=zyBoA88oLiA
  - Filming date: 2026-04-16 (full description explicitly says 撮影日:2026年4月16日)
  - Upload date: 2026-04-26
  - This is a separate video ID from the creator's other April 16 uploads.

### New creator lead — held for date conflict
- **サラクール探検千旅チャンネル / ちたびチャンネル**
- Search surfaced:
  - https://www.youtube.com/watch?v=xDNGP5qPm8k — title/description say filmed April 18, but the indexed YouTube publication date is April 17.
  - https://www.youtube.com/watch?v=BYUbhkJSqrg — title/description say filmed April 28, but the indexed publication date is April 27.
- These apparent publication-before-filming conflicts must be resolved against the original YouTube metadata/timezone or another contemporaneous source before adding. They are not in the CSV. Canonical channel URL still needs resolving.

### Other April source discovery
- 青空aozora's April 16 video description links a long list of related Punch uploads, including March and April footage. This is a high-priority channel catalogue sweep; each distinct ID must be inspected, and the same creator may have multiple separate videos per filming day.
- Existing catalogue leads remain active: パンチくんの成長日記, HIRO@sea, おうちで動物園, ドローン空撮けいちゃんねる, ドローンブログ, and others in CREATOR_DIRECTORY.csv.

### Unresolved user-supplied ID
- https://www.youtube.com/watch?v=6uXRCSn2W_Y remains unresolved in public search. No title, creator, upload date, or filming date has been inferred or added.

### CSV and calendar updates
- Added two individually verified video IDs: dwfPq73Fw-I (March 6) and zyBoA88oLiA (April 16).
- Refreshed daily coverage, daily counts, monthly counts, and the website CSV cache key.
- Current included archive totals from the rebuilt monthly file:
  - March 2026: 38 videos across 26 dates.
  - April 2026: 36 videos across 14 dates.
- These are indexed counts, not proof that the months have been exhaustively searched. March and April remain INCOMPLETE.


## Additional creator-video sweep — 2026-12-17 (continued)

### Newly indexed videos
- Added Atsu dedicated-channel video yVo6TeQ1kkY: filming date 2026-06-05 (explicit in title), upload date 2026-06-14.
- Added それゆけパンチくん as a verified original-footage creator (channel ID UCjQ8AG3iB5PfRN8jwb06GdQ; https://www.youtube.com/channel/UCjQ8AG3iB5PfRN8jwb06GdQ). Added mVgaOzzA3a0 (2026-05-24 footage; published May 26) and yKaOBNDiKOs (2026-06-14 footage; published June 19). Both descriptions state the filming date and the video features Punch.
- Added three more パンチくんの成長日記 original videos: QgviqPFaMCw (Nov 18), WQ67hmWenBI (Dec 5), and BC1SyzCzxSk (Dec 6). Titles and descriptions identify the filming dates; ranking pages provide publication dates.
- The April 18 video ZpdiPSTYdUs from パンチくんの成長日記 was already present in the CSV and was not duplicated.

### Rebuilt counts
- All daily/monthly totals and the daily coverage audit were rebuilt from rows with eligibility_status=included only.
- Duplicate included video IDs: none in this validation pass.
- These totals represent indexed records, not proof of exhaustive creator coverage. Creator catalogue reviews remain incomplete.

### Collection failure safeguards
- The previous GitHub Actions run was cancelled at the 50-minute limit after repeated yt-dlp metadata errors. Do not rerun the workflow until collector failure handling, per-request timeout, checkpointing and a hard runtime cap are implemented and tested locally. No new Actions run was launched during this pass.


### Further Punch's Growth Diary additions — 2026-12-17
- Added NNhl2y_5Nng: footage June 15, published June 16 (description explicitly confirms the filming date).
- Added EOheG0THuZw: footage March 17, published March 17 (title date).
- Added VY_IKDYQup4: footage March 28, published March 28 (title date).
- Added UpAC9mqfksI: footage March 7, published March 9 (description explicitly confirms the morning footage date).
- These are four distinct IDs, retained as separate entries. Existing IDs were checked before insertion.


### Coverage window correction — 2026-12-17
- Replaced the outdated daily-count export with a new file covering 2025-07-26 through 2026-12-17: archive/research/DAILY_VIDEO_COUNTS_2025-07-26_to_2026-12-17.csv.
- Extended DAILY_COVERAGE_AUDIT.csv through Dec 17 and updated December's calendar-day denominator to 17.
- Monthly and daily totals use included records only. The prior file ending Dec 11 is retained as a historical earlier export; the Dec 17 file is the current one.


## Current archive checkpoint — 2026-12-17

- Public index: 389 data rows; 348 marked included.
- Included video IDs checked: 348 unique IDs, 0 duplicates.
- Current daily count export: `archive/research/DAILY_VIDEO_COUNTS_2025-07-26_to_2026-12-17.csv` (510 calendar days).
- Daily coverage audit now runs through 2026-12-17.
- Rebuilt included-video totals: March 2026 = 41 videos across 26 dates; April = 36 across 14 dates; May = 16 across 11 dates; June = 35 across 15 dates; November = 36 across 18 dates; December 1–17 = 52 across 11 dates.
- July 26, 2025 through January 31, 2026 currently have no indexed dated videos. This is an unresolved discovery gap, not evidence that no footage exists. The birth-to-backyard period needs a dedicated source search; retrospective compilations must not be assigned invented filming dates.
- No GitHub Actions job was started in this continuation. The collector guardrails are proposed in PR #1 and still need a small real-world sample test before merging or any future scan.
