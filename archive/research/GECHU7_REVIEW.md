# Creator review: gechu7

**Channel:** [gechu](https://www.youtube.com/@gechu7)  
**Channel ID:** `UCFnZ057pte3Fhr29-pEGitA`  
**Classification:** Individual creator / personal zoo-visitor footage — not a news publisher.  
**Why it is relevant:** The channel description explicitly says the creator's hobbies include visiting Punch-kun. The public channel index currently exposes a cluster of date-labelled Punch uploads and Shorts.

## What the public channel index exposes

The currently indexed regular-video list contains 12 Punch-related entries:

| Stated footage date | Title as indexed |
|---|---|
| 2026-12-08 | 撮影 パンチくんの具合が良くなりますように... |
| 2026-12-08 | ベビたんズの成長が早い (Babies grow fast) |
| 2026-12-08 | Moe and Punch again |
| 2026-12-06 | Punch & Moe Part 2 |
| 2026-12-06 | パンチくん頑張ってる (Punch is working hard every day) |
| 2026-12-06 | Punch & Moe Part 1 |
| 2026-12-04 | 逃げてね (In this case, run away) |
| 2026-12-04 | 念入りに毛繕い (Thorough grooming) |
| 2026-12-02 | この空間 |
| 2026-12-02 | グルーミングされたら眠くなった (Punch got sleepy after being groomed) |
| 2026-12-01 | 毛繕い (Grooming) |
| 2026-12-01 | 今日のサル山 (Today's monkey mountain) |

The indexed Shorts list contains 20 entries. Most are labelled with footage dates of December 1, 2, 4, 6 or 8, 2026. Two require special handling: one has a malformed date string ("94.Dec.2026") and must not be silently corrected; another is explicitly marked as a re-upload. A December 10 travel Short appears unrelated to Punch and should be excluded. The remaining Shorts still need exact video IDs, full title/description metadata and duplicate checks before they enter the main CSV.

## Status

This is a **discovery record, not an approved video import**. The public channel page provides titles and dates, but the web index did not expose stable video URLs/IDs for each item. No IDs or view counts have been guessed. Run the metadata-only collector in `tools/yt-dlp/` against both the channel's Videos and Shorts pages, then compare IDs and descriptions against the main CSV before importing.

## Date policy

A date written in the Japanese title as a filming date takes priority even if the upload appears later that night or the next day. If the title only has a date but does not clearly mean filming date, check the description. Keep the original Japanese title intact. Conflicts and malformed dates stay in review.
