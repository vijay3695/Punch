# PUNCH DAYS — MASTER CREATOR AUDIT SUMMARY

**Completed:** 2026-12-18 (audit data fetched 2026-12-17 JST; `views_checked_at=2026-12-17`)
**Scope:** 27 outstanding creators from `github/CREATOR_DIRECTORY.csv` (HinaLeyi Official excluded — already delivered separately; 6 user-rejected channels excluded as original-footage sources: Travel With Japan Wale Bhaiya, @heyitspunch, UCP4Lv9vN3m7zwWGlOnNBv5g, Punch and Family, Punch Tales, Punch-kun Diaries)
**Reference files (read-only, untouched):** `github/CREATOR_DIRECTORY.csv` (34 rows), `github/PUNCH_DAYS_VIDEO_INDEX.csv` (844 rows)

## 1. Headline totals

| Metric | Value |
|---|---|
| Total uploads enumerated (verified catalogue rows, unique video IDs) | 32,244 |
| Uploads individually reviewed (candidate rows + reviewed non-candidates) | 8,487 |
| Punch candidates audited | 8,520 |
| Audit decisions: included (eligible) | 2,421 |
| Audit decisions: excluded | 2,359 |
| Audit decisions: research_only | 3,707 |
| Audit decisions: pending | 33 |
| Proposed archive additions (NEW video IDs only, 14 archive columns) | 2,212 |
| Unresolved rows (`MASTER_UNRESOLVED_VIDEOS.csv`) | 3,742 |
| Audited candidate IDs already present in existing archive (any decision; included ones are not re-proposed) | 285 |
| Included rows skipped because already in archive | 210 |
| Same video ID audited under 2+ creators | 0 |

**Proposed additions by date basis:** `title` 1,226, `description` 922, `upload-date` 63. The separate title-byte-exact check in `VERIFICATION_REPORT.md` covers 2,207 rows; it is not the proposal row count.  
**Proposed additions by video type:** `short` 1,174, `video` 1,037. There are 24 rows with `archive_date` after 2026-12-11; 22 use explicit title/description dates (2026-12-12 through 2026-12-17), while 2 are Cheeky Punch upload-date fallbacks and must not be interpreted as filming dates.

**Go, Punch, go! correction:** the creator-specific catalogue was extended to 272 uploads through 2026-12-18. Seven individual-creator commentary rows previously marked `excluded` in the large master candidate CSV are authoritatively overridden to `research_only` in `archive/research/sources/CLASSIFICATION_OVERRIDES.csv`; the new Dec 18 upload `6kDxNELrEWw` is also recorded there as research_only with a description-confirmed filming date of 2026-11-15. The large `MASTER_PUNCH_CANDIDATES.csv` itself remains stale for these rows and must not be treated as authoritative for them until it is reconciled. A separate exact-date correction also changes `g-9BtVRuqmQ` from research_only to included (Nov 28); this override is recorded in `CLASSIFICATION_OVERRIDES.csv` and the creator-specific overlay, while the large candidate CSV remains stale. The headline decision totals above remain the uncorrected large-CSV totals. `*` Catalogue count includes the additional Dec 18 upload.



## 2A. Go, Punch, go! date-review reconciliation (corrected 2026-12-19)

The creator-specific 272-upload reconciliation is the authoritative source for this channel's filming-date work. The master register's `pending=0` is an **audit-decision** count, not a completed date-review count. These two dimensions must never be conflated:

| Measure | Count |
|---|---:|
| Uploads enumerated | 272 |
| Classification decisions: included / excluded / research_only / pending decision | 35 / 0 / 237 / 0 |
| Date/description review complete | 56 |
| Date/description review still pending | **216** |
| Exact filming date recorded | 35 |
| Approximate filming period only | 1 |
| Filming date unknown | 236 (216 pending + 20 reviewed without an exact date) |

The 216 records are not missing uploads: they are a date-review backlog. The channel's uploads playlist is enumerated, but the date review is not complete. A zero in the master register's `pending` field means zero unclassified decisions only. It does not mean 272 descriptions were inspected for filming dates. The row-level work queue is `audit-results/go-punch-go/DATE_REAUDIT_QUEUE.csv`.

The November/December gap is material: only 7 records currently have exact November filming dates, and 4 exact December dates exist in the raw reconciliation. Three of those December dates are Dec 12–13, outside the requested enclosure-footage period (last enclosure day Dec 8); the fourth is Dec 6 footage uploaded Dec 17. One additional upload says only “late November” and must remain approximate. These values are provisional until the 216 pending records and the 20 reviewed-but-undated records receive a proper evidence pass. Never assign an upload date as a filming date.

## 2. Per-creator register

| Creator | Slug | Identity | Catalogue | Enumerated | Reviewed | Punch cands | Incl. | Excl. | Research | Pend. | Proposed | Earliest filming |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Go, Punch, go! | `go-punch-go` | confirmed | complete* | 272 | 272 | 272 | 35 | 0 | 237 | 0 | 35 | 2026-04-04 |
| パンチくんの成長日記(Punch's Growth Diary) | `panch-kun-diary` | confirmed | complete | 231 | 231 | 231 | 190 | 0 | 41 | 0 | 128 | 2026-03-04 |
| あつの動物バンザイ | `atsu-animal-banzai` | confirmed | complete | 1,140 | 656 | 656 | 646 | 2 | 8 | 0 | 624 | 2026-03-01 |
| あつの気ままLIFE | `atsu-kimama-life` | confirmed | complete | 2,279 | 323 | 356 | 239 | 0 | 84 | 33 | 237 | 2026-03-01 |
| Cheeky Punch | `cheeky-punch` | confirmed | complete | 68 | 68 | 68 | 65 | 3 | 0 | 0 | 65 | 2026-09-22 |
| おうちで動物園 | `zoo-at-home` | confirmed | partial | 15,945 | 1,225 | 1,225 | 150 | 0 | 1,075 | 0 | 121 | 2026-03-11 |
| HIRO@sea | `hiro-at-sea` | confirmed | partial | 3,702 | 352 | 352 | 243 | 17 | 92 | 0 | 183 | 2026-02-27 |
| それゆけパンチくん | `soreyuke-punch-kun` | confirmed | complete | 51 | 51 | 51 | 28 | 0 | 23 | 0 | 26 | 2026-04-09 |
| ヒダマリノミ日誌 / Hidamarinomi_diary | `hidamarinomi-diary` | confirmed | partial | 301 | 13 | 13 | 9 | 4 | 0 | 0 | 7 | 2026-02-13 |
| ドローン空撮けいちゃんねる | `drone-kei` | confirmed | complete | 552 | 61 | 61 | 17 | 0 | 44 | 0 | 4 | 2026-02-27 |
| ドローンブログ【パンチくんから絶景空撮まで】 | `drone-blog-4k` | confirmed | complete | 261 | 105 | 105 | 12 | 4 | 89 | 0 | 9 | 2026-02-18 |
| 青空aozora | `aozora` | confirmed | complete | 220 | 45 | 45 | 45 | 0 | 0 | 0 | 41 | 2026-02-27 |
| アニマルポップ Animal POP | `animal-pop` | confirmed | complete | 52 | 46 | 46 | 20 | 0 | 26 | 0 | 19 | 2026-02-27 |
| Travel japan 1m | `travel-japan-1m` | confirmed | complete | 2,163 | 738 | 738 | 0 | 0 | 738 | 0 | 0 | 2026-04-23 |
| ふふふの雑記帳 | `fufufu-zakkicho` | confirmed | complete | 252 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| StudySerafim | `study-serafim` | confirmed | complete | 117 | 108 | 108 | 94 | 1 | 13 | 0 | 94 | 2026-02-27 |
| Punch Safari | `punch-safari` | confirmed | complete | 88 | 86 | 86 | 7 | 0 | 79 | 0 | 7 | 2026-07-03 |
| Go strong, Punch | `go-strong-punch` | confirmed | partial | 573 | 557 | 557 | 0 | 0 | 557 | 0 | 0 | 2026-01-04 |
| Punch Chronicles | `punch-chronicles` | confirmed | complete | 84 | 84 | 84 | 10 | 6 | 68 | 0 | 10 | 2026-02-22 |
| パンチくんChannel | `punchkun-channel` | confirmed | complete | 200 | 199 | 199 | 46 | 0 | 153 | 0 | 46 | 2026-08-13 |
| Kae / kae_koushiki | `kae-koushiki` | confirmed | complete | 217 | 217 | 217 | 12 | 0 | 205 | 0 | 12 | 2026-05-30 |
| ユリワー | `yuriwa` | confirmed | complete | 18 | 18 | 18 | 1 | 17 | 0 | 0 | 0 | 2025-11-23 |
| サラクール探検千旅チャンネル / ちたびチャンネル | `sarakuru-chitabi` | confirmed | complete | 505 | 383 | 383 | 358 | 0 | 25 | 0 | 351 | 2026-03-07 |
| なみあのチャンネル | `namia-channel` | confirmed | complete | 543 | 239 | 239 | 193 | 0 | 46 | 0 | 191 | 2026-02-22 |
| Punch's journey | `punchs-journey` | confirmed | complete | 127 | 127 | 127 | 2 | 4 | 121 | 0 | 2 | 2026-12-11 |
| Punchkun+go-chan | `punchkun-gochan` | confirmed | partial | 1,216 | 1,216 | 1,216 | 0 | 1,216 | 0 | 0 | 0 | — |
| パンチくん Punchkun_Fans | `punchkun-fans` | confirmed | partial | 1,068 | 1,068 | 1,068 | 0 | 1,068 | 0 | 0 | 0 | — |

*Note:* the register CSV (`MASTER_CREATOR_AUDIT_REGISTER.csv`) carries the same metrics keyed by creator display name.

## 3. Key findings

- **Cheeky Punch** (user-approved content): 68 uploads, 65 included with explicit `date_basis=upload_date` fallback (3 memorial/aftermath clips excluded — Punch not confirmed on screen). Footage is apparent reupload/aggregation; original footage NOT claimed.
- **Go, Punch, go!**: 272 uploads through 2026-12-18, all long-form. 35 included with explicit filming dates in descriptions; 237 research_only. One stale research_only decision (`g-9BtVRuqmQ`) was corrected to included after the November 28 date statement was recovered. All 17 commentary-format uploads are retained as creator-upload research references, not excluded as news channels; this is an individual creator channel. The Dec 10 upload says its footage is from late November; the Dec 18 upload explicitly says November 15. Neither is assigned an invented date.
- **あつの動物バンザイ** / **あつの気ままLIFE**: sister channels with same-title cross-posts. 646 + 239 included; `same_footage_as` records cross-post twin IDs. 33 kimama rows pending (watch page unavailable at fetch).
- **おうちで動物園**: 15,945 uploads enumerated (largest channel); 1,225 Punch-titled uploads with metadata audited — 150 included, 1,075 research_only (most 番外編 have no date), 179 description-only mentions flagged uncertain.
- **HIRO@sea**: 352 Punch-related candidates; 243 included, 17 excluded (news/illness-death reporting), 92 research_only.
- **サラクール**: 381 candidates; 356 included, 25 research_only. Old archive conflict on `t5KgFG3kSIc` resolved (title and description both state 2026-08-22, upload 2026-08-22).
- **なみあのチャンネル**: 236 candidates; 191 included; Feb compilation `HfKZCXC5Jtg` remains research_only; 2 hashtag-only rows uncertain.
- **Travel japan 1m**: 738 Punch uploads are research_only — 604 carry collaborative multi-channel attribution (2–4 channels) and original filming ownership is unverifiable; 134 solo rows also unverified. No additions proposed.
- **Go strong, Punch**: 557 candidates — provenance reassessed as likely translated/repost aggregation (clips dated May 2026 uploaded Dec 2026, pre-debut Oct 2025 footage, no filming claim/source credit) → all research_only; 0 proposed.
- **Punchkun+go-chan** (1,216) and **パンチくん Punchkun_Fans** (1,068): aggregator/fan repost channels → excluded as reuploads (credits/source-tracing only).
- **Punch's journey**: mixes AI animation/AI narration with own footage claims → 4 excluded (AI/livestream compilation), 121 research_only, 2 included.
- **Punch Chronicles**: handle `@PunchChronicles-q7r` in the directory returns 404; the matching live channel is `@PunchChronicles-q7b` (UC8N7oSOWKkzSlXNKmp6KQdg, 84 uploads). Audited with that identity caveat; 10 included, 68 research_only, 6 non-Punch excluded.
- **Punch Safari**, **Kae / kae_koushiki**, **Punchkun+go-chan**, **Punchkun_Fans** handles resolved to real channels (directory previously listed them as unresolved/pending).
- **ふふふの雑記帳**: 252 uploads, 0 Punch uploads (hot-spring/travel + sister channel of おうちで動物園). No candidates.
- **ユリワー**: 18 uploads, 1 Punch video (`AqYxcYBkYiU`, 2025-11-23, 1.44M views) — included.

## 4. Gaps, blockers, and caveats

- **Unwatched rows**: visual confirmation by frames was only saved for some creators (`panch-kun-diary` 82, `punchs-journey` 70, `drone-blog-4k` 66, `drone-kei` 41, `animal-pop` 27, `kae-koushiki` 17, `study-serafim` 4, `go-strong-punch` 4, `punchkun-channel` 3, `yuriwa` 1 sheet, `punchs-journey` thumbs 125). All other Punch-visibility judgements rest on title/description text.
- **Large-channel partial reviews**: おうちで動物園 (15,945 uploads), HIRO@sea (3,702), atsu-kimama-life (2,279), Travel japan 1m (2,163), あつの動物バンザイ (1,140), Punchkun+go-chan (1,216), Punchkun_Fans (1,068): all uploads enumerated from the uploads playlist; non-Punch uploads were reviewed from flat titles only (`enumerated_only`). Catalogue status is `partial` where metadata coverage of non-Punch rows is not complete.
- **Research-only mass**: 3,707 audit decisions are `research_only`; the separate `MASTER_UNRESOLVED_VIDEOS.csv` contains 3,742 rows (these are different measures); the bulk are undated 番外編 clips (おうちで動物園), undated Shorts (Go, Punch, go!), partner-attributed Travel japan 1m clips, and Go strong, Punch provenance holds.
- **Date rule applied strictly**: `upload_date` is only used for Cheeky Punch. Existing archive rows for Go, Punch, go! and おうちで動物園 that used upload-date are flagged as conflicts in the creator reports and are not re-proposed with upload-date.
- **No archive or GitHub files were modified.** No commits, no GitHub Actions.

## 5. New creator leads (see `NEW_CREATOR_LEADS.csv`)

Counts by status: pending 14, rejected 7, verified 1. The raw YouTube search scan (96 hits / 48 channels) is saved in `audit-results/_new_leads_scan.json`; news/media/story channels were rejected as non-original sources, official 市川市公式渠道 already in archive, and the remaining possible visitor channels are recorded `pending` for a future pass.

## 6. Files in this delivery

- `MASTER_CREATOR_AUDIT_REGISTER.csv` — one row per creator (metrics keys per spec)
- `MASTER_PUNCH_CANDIDATES.csv` — every audited Punch candidate (8,520 data rows, 22 audit columns + `_slug`)
- `MASTER_UNRESOLVED_VIDEOS.csv` — unresolved items (3,742 data rows)
- `PROPOSED_ARCHIVE_ADDITIONS.csv` — 2,211 new eligible rows, exact 14 archive columns (candidate set; not yet approved for canonical import)
- `NEW_CREATOR_LEADS.csv` — verified/pending/rejected lead record
- `MASTER_AUDIT_SUMMARY.md` — this file
- `audit-results/<slug>/` — 27 creator folders × 6 files (`CREATOR_CATALOGUE_INVENTORY.csv`, `CREATOR_PUNCH_VIDEO_AUDIT.csv`, `CREATOR_AUDIT_REPORT.md`, `UNRESOLVED_VIDEOS.csv`, `PLAYLIST_INVENTORY.csv`, `_metrics.json`)
