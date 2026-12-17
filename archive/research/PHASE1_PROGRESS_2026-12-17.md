# Phase 1 progress — regular videos only

**Checkpoint:** 2026-12-17  
**Master CSV:** unchanged. The current default-branch file still has 389 data rows and blob SHA `0917d1e83a03a706e2d7ae2bd6c4c2ce7d504e03`.  
**Collection branch:** `phase1/regular-videos-hina-atsu`  
**GitHub Actions:** not used.

## HinaLeyi — first regular-video sample

The supplied Hina research log contains 548 Punch-related upload records (440 marked verified, 11 candidate-verified, 97 held), but it does not contain duration or a Videos-tab/Shorts-tab field. Therefore, the full 548-row list cannot safely be treated as regular videos.

A public indexed HinaLeyi channel listing exposes exact durations. Matching the listing's exact titles against the supplied log identifies seven regular-video candidates longer than three minutes:

| Video ID | Upload date | Filming date from title | Duration |
|---|---|---|---:|
| qDy2QXBSZ88 | 2026-12-08 | 2026-12-08 | 19:48 |
| UerSb2Q2qBg | 2026-12-08 | 2026-12-08 | 8:04 |
| iGw-3yBH-xs | 2026-12-08 | 2026-12-08 | 10:32 |
| BmDsNgow_SI | 2026-12-08 | 2026-12-08 | 8:02 |
| c56QSzKu5Ak | 2026-12-08 | 2026-12-08 | 8:06 |
| 513ugDHd_2A | 2026-12-08 | 2026-12-08 | 16:17 |
| fqahg2Ds6Qw | 2026-12-04 | 2026-12-03 | 31:14 |

All seven IDs were checked against the current master CSV: none is already present. They are in `PHASE1_REGULAR_VIDEO_CANDIDATES.csv` as **staging only**. Their research-log date decisions are preserved, but the original YouTube descriptions still need to be rechecked before public import. HinaLeyi remains an approved creator; this review is about date evidence, not creator trust.

## Atsu — first pass findings

The main channel's own public profile separates its upload schedule into long videos at 18:00 and Shorts at 19:00, and its channel page lists separate Videos and Shorts sections. This is useful for format separation.

- A regular video titled `がんばれ！パンチくん〖2026年12月1日〗` appears in the main channel's Videos section with a duration of 21:08. Its exact video ID has not yet been resolved, so it is not staged.
- Existing master record `bcBIuzDIDnM` is a March 6 Punch upload with a description naming March 6 footage and a March 9 publication date. Its duration/format is not yet established in this pass; leave the existing row untouched.
- Dedicated-channel results `LaSPM0pkFSw` and `LdD1TeQnnxw` explicitly carry Shorts tags, so they are excluded from Phase 1 and reserved for the later Shorts pass.
- The channel's full Videos tab and the main channel's complete Punch playlist still need enumeration.

## Next

1. Continue HinaLeyi Videos-tab inventory and match every candidate to the supplied 548-row log by exact ID/title.
2. Fetch original metadata (duration, full description, upload date) for each HinaLeyi Videos-tab ID; investigate closure/holiday dates only as exceptions, using descriptions/comments rather than rejecting them from the calendar alone.
3. Enumerate Atsu main and dedicated Videos tabs; resolve the December 1 long-video ID and the format of existing records without changing them.
4. Compare IDs against the unchanged master CSV before proposing any additions.
5. Do Shorts only after Phase 1 is complete.

## Collection tooling

`tools/yt-dlp/collect_phase1_regular_videos.py` now enumerates only the three channels' Videos tabs, captures duration and full description, checkpoints to JSONL, resumes, and logs failures. It does not download media or edit the master CSV. It has been added to the collection branch but has **not been run** in this environment; no GitHub Actions job was started.
