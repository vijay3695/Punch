# Animal Days YouTube Audit Report

## Follow-up review and import

The follow-up supersedes the original decision and import totals below. The 340 records now contain 174 eligible, 150 excluded, and 16 routed to further review. The canonical archive received 169 additions and corrections to 5 existing records.

Confirmed footage of Punch with Grandpa Atomaru is included. In particular, bvnN5MyPkzQ explicitly names both animals and was imported. The Atomaru diary 4hMDDF6z66U describes a solo profile of the troop elder. The description uses Punch to identify the relationship without documenting his appearance. Five juvenile/daycare clips moved from excluded to review because Punch may appear alongside Atomaru.

The summer compilation and a post-cutoff tribute also moved to review because earlier Punch footage could qualify. Three conflicting filming dates in the original additions moved to review rather than being silently normalized.

## Original audit snapshot

Audit date: 2026-12-19  
Repository / branch: `vijay3695/Punch`, branch `punch-paws-preview`  
Output folder: `archive/research/sources/audit-results/animal-days/`

## 1. Verified channel identity

- Creator: **動物日和Animal Days**
- Channel ID: `UCBnZS1uc3chTmTp1mrTmrbw`
- Channel URL: https://www.youtube.com/channel/UCBnZS1uc3chTmTp1mrTmrbw
- Confirmed against the uploads playlist, Videos tab, Shorts tab, and 4 channel playlists; all 340 enumerated uploads carry this channel ID. Animal POP and other similarly named channels were not included.
- Canonical archive compared read-only: `archive/PUNCH_DAYS_VIDEO_INDEX.csv` (5,092 rows; 5 existing Animal Days records). The canonical archive was not modified.

## 2. Catalogue totals (computed from ANIMAL_DAYS_CATALOGUE.csv)

- Total unique uploads enumerated: **340** (unique video IDs: 340)
- Regular videos: **154**
- Shorts: **186**
- Livestreams: **0** (platform metadata shows no live/livestream uploads)
- Decision counts: included **177**, excluded **157**, research_only **6** (sum: 340)
- Punch-related candidates (rows flagged `original-animal-days-punch-candidate` in `footage_provenance`): **225**
- Other-subject uploads screened (`original-animal-days-other-subject`): **115**
- Punch visibility by metadata: yes **178**, no **153**, unconfirmed **9** (metadata classification only; no frame-by-frame visual confirmation)

## 3. Eligible videos and archive reconciliation

- Total eligible videos (CATALOGUE decision = included): **177**
- Eligible videos already in the canonical archive: **5** (`4kVnrNsg9gQ`, `KW5q8p4QgnU`, `VDtg504m88k`, `gmc57bgLMRc`, `vkAQnvr_OoI`)
- Missing eligible videos recovered (ANIMAL_DAYS_ARCHIVE_ADDITIONS.csv rows): **172**
  - by video_type: video **106**, short **66**
  - by date_basis: title **115**, description **7**, upload-date **50**
  - by review_status: candidate-verified **122**, upload-date-fallback **50**
- Archive date range of recovered additions: 2026-03-22 to 2026-12-07 (all inside 2025-07-26 to 2026-12-11 inclusive)

## 4. Records requiring corrections (computed from ANIMAL_DAYS_ARCHIVE_CORRECTIONS.csv)

- Correction rows: **8** affecting **5** existing records (`4kVnrNsg9gQ`, `KW5q8p4QgnU`, `VDtg504m88k`, `gmc57bgLMRc`, `vkAQnvr_OoI`).
- `gmc57bgLMRc`: upload_date corrected from 2026-06-23 to 2026-06-24; filming/archive date 2026-06-23 unchanged.
- `4kVnrNsg9gQ`: date_basis `filming-date` -> `title`; review_status `creator-date-verified` -> `candidate-verified`; blank views_count filled with 37,598 and views_checked_at 2026-12-19. archive_date 2026-10-31 unchanged.
- `KW5q8p4QgnU`, `VDtg504m88k`, `vkAQnvr_OoI`: title corrected to the verbatim current Japanese YouTube title (captured 2026-12-19).

## 5. Date basis counts

Eligible videos (included rows in ANIMAL_DAYS_CATALOGUE.csv, n=177):

| date_basis | count |
|---|---:|
| title | 120 |
| description | 7 |
| upload-date | 50 |

Recovered additions (ANIMAL_DAYS_ARCHIVE_ADDITIONS.csv, n=172):

| date_basis | count | review_status |
|---|---:|---|
| title | 115 | candidate-verified |
| description | 7 | candidate-verified |
| upload-date | 50 | upload-date-fallback |

All 340 catalogue rows by date_basis: title **137**, description **11**, upload-date **192**.

Notes:
- `upload-date` is a fallback archive date, not a confirmed filming date; `filming_date` is blank for those rows and the fallback is stated in evidence/date_evidence.
- Post-2026-12-11 uploads examined: **9** (`b0OLUcfan4w` 2026-12-12, `_d93SrGLk64` 2026-12-13, `AfQW-VQ2wT4` 2026-12-14, `ZeiBJjq3f58` 2026-12-15, `rVQpRJTe5dE` 2026-12-15, `HeXDz0BTh-g` 2026-12-17, `QXoF0DvKE3o` 2026-12-17, `tLK_tpE10jk` 2026-12-17, `2FZzOmxDOZw` 2026-12-18). None documented an exact eligible filming date inside the archive window; all are excluded (outcomes by reason category: Date out of range 8; Other subject (other Ichikawa monkey/animal) 1).
- Documented title/description date conflicts: `FnF_TW8wStM` and `PoxZsjLD4J4` (title 2026-05-03 vs description 2024年5月3日 — 2024 treated as year typo; title priority yields 2026-05-03) and `9ur-j9KQNEA` (description 2024年5月6日 vs upload 2026-05-07/newborn context — year established as 2026, filming date 2026-05-06). Non-filming event dates in descriptions (`IEXLQKQ8zT4` 2026-06-30 feeding-method change; `XEfhW_LNcxE` 2026-11-20 exhibition start; `b0OLUcfan4w` 2026-12-11 date of death; `Zg3URzoLemo` 2026-12-11 date of death; `8BX67UCCdjY` 2024-03-20 renovation date) were not treated as filming dates.

## 6. Excluded videos and reasons (computed from ANIMAL_DAYS_CATALOGUE.csv)

Total excluded: **157**

| Reason category | Count |
|---|---:|
| Date out of range | 8 |
| Other subject (other zoo/loss trip/lookalike) | 48 |
| Other subject (other Ichikawa monkey/animal) | 85 |
| Explicitly not Punch / lookalike note | 4 |
| Event/merch/crowd/announcement | 9 |
| Memorial/obituary | 1 |
| Punch absent/not shown | 2 |
| **Total** | **157** |

- **Date out of range** (8): `2FZzOmxDOZw`, `AfQW-VQ2wT4`, `QXoF0DvKE3o`, `ZeiBJjq3f58`, `_d93SrGLk64`, `b0OLUcfan4w`, `rVQpRJTe5dE`, `tLK_tpE10jk`
- **Other subject (other zoo/loss trip/lookalike)** (48): `0CJ2a3jKCH0`, `0nLNWTXDMwA`, `3ateMbEYlhA`, `59JSXJ8Rsdo`, `5SIOpbopRv0`, `5bWvD2qRpKI`, `5whYbOBCL3c`, `8BX67UCCdjY`, `8zTcUtsqI4Y`, `AYiuvds7XHc`, `B199sQhowsk`, `Bg4kL4Q6SPY`, `GJcgRq0xOJI`, `K0zc7NKR6cs`, `Ld3ybbfHRNA`, `LpWTi6a95Vk`, `OLOLQPi0tKY`, `ObQnGQ54F6g`, `R7h2OjYrbCY`, `SrqctYSSmMQ`, `UTDmuJq3mOQ`, `V6wpzZruaIU`, `VPPLLuTB_iU`, `XVhtKUaTjGk`, `_4hHuE8Y_38`, `aw7UNs3uQr0`, `b3l4Ns3vXG8`, `btFevraadXM`, `dTaqZ1DlwVs`, `dxeUxMfn3eM`, `fARKklMx1DQ`, `gRrAqYPA9ko`, `gutPM1Vye5Q`, `iW7TU1qNJ1M`, `j6XjV6ThhPw`, `kK5b1r1nl_c`, `kZioQE4CA4A`, `kgaBgb-14Nw`, `nHb4hU9E8P0`, `oL5zVrz3mN4`, `pLlH66qbPIA`, `q6aAxcrhxZo`, `rZwTsI4pzzI`, `ruzQ7teFsP8`, `tKOnF9heMMY`, `uiu-Iuno50U`, `xgftCWNlb2A`, `y2ho6OIfOO8`
- **Other subject (other Ichikawa monkey/animal)** (85): `-89zwsqAdHA`, `08GGYzv_Y04`, `0W5LRPwLY9U`, `0WFmde3xP-s`, `1I5je_UDTyY`, `48qTLKdIwXs`, `4GZ-rZq_QTE`, `4PiFvuZrKmY`, `4dpIYloLji0`, `4hMDDF6z66U`, `5YjmK-i47Vo`, `5xLwfvVG6FU`, `6loTnBCiVWA`, `8K3t6oM7aqk`, `9hWrMx9ZHPQ`, `9oEh-0JdR10`, `Buvtf7jzu04`, `DWt30bNM8nk`, `DnUBxK7O-mU`, `Dv2CJhMLt-Q`, `DxU0OafCCtk`, `Fwkhf0sk5FM`, `HeXDz0BTh-g`, `HlBk-TDxSTg`, `HwRz-DPhufs`, `HwtWfx1SKLY`, `IrE4xCZ2C7w`, `JBLvzquyGV4`, `Jc3KUCTZhww`, `KNpDfHkB2PU`, `MODTKf2sjNg`, `NQjv6sM2IGM`, `NjbRIyFzVpA`, `OKM6QWQmFZM`, `OjF4SJewO-w`, `PdwpoMgAlNM`, `PuU8AJCqvZc`, `QTiAJ64PvwM`, `RKaEYVh41kk`, `V3z69ysJBb0`, `VSMaLo532YQ`, `WRfZGYKdnl4`, `Wi7K_eR-VsU`, `WlNgENs4m-s`, `Xbx7M-x4k3E`, `XkHt9vkeiWA`, `YjJM3wGJeBs`, `Z0-SdHgtQcA`, `Zy2Demjs_vE`, `_TXjvX2uHMU`, `a7Zl3Jc6vVw`, `cScOZIbOHME`, `clr0xHFTPBY`, `dE3HQQl_8nI`, `dKXx8EQHlsU`, `dQg7NGbXjkM`, `dTfozoNIj28`, `dkV_9nc9mGg`, `dk_g3BPLMzw`, `ekBXMCqurDI`, `gK9MN782htU`, `hf5bvAXDmq8`, `ijHU7RY0lZU`, `jRHD9Nd9rIQ`, `je87hDNz7Zc`, `jgBZ7B9Olpg`, `jx1ccFpPTNQ`, `kzhplywRJ9g`, `lUY81ZW1MZs`, `n2eJtb84w7w`, `nxbQ3GQdGSk`, `oUzMjaSK59g`, `p_mQfGtOP1o`, `qMYzCXcFw-g`, `qycDYddxhpU`, `sRT8ykWbe8M`, `sgTJ_ESlUJA`, `vrmluA8p8Ik`, `wI9UOIu2PQI`, `wZq5SVTyiMo`, `wipU0ZMDVCs`, `wmECHwZ5GTU`, `wrAszq527ys`, `xZetgdK2fiE`, `yS5MEzDbozI`
- **Explicitly not Punch / lookalike note** (4): `75wNzPt0-ho`, `PzpgFNQxfhA`, `_6p7QsRxW1s`, `pgrMpn9p7tM`
- **Event/merch/crowd/announcement** (9): `1O8aM02VLMo`, `1SRkRYwqsJM`, `6ChlU5pAhFw`, `6I8-J2IO7SM`, `D-mDnOqUaXA`, `Gypik18IxRE`, `XEfhW_LNcxE`, `m9xIykh4GLI`, `wwjri9ZC9os`
- **Memorial/obituary** (1): `Zg3URzoLemo`
- **Punch absent/not shown** (2): `MORRAhSWcZY`, `pOY0WGL56cM`

## 7. Unresolved videos (computed from ANIMAL_DAYS_UNRESOLVED.csv)

Total unresolved (decision = research_only): **6**

- `4039LsVVKeA` (2026-05-26, video): Commentary/analysis video about why Punch is attacked, presented with Zundamon narration; metadata does not confirm whether it contains original channel-shot Punch footage or commentary/illustration only. **Next action:** Inspect video once; if it contains original Animal Days footage featuring Punch, include with upload-date fallback 2026-05-26; if commentary-only or third-party material dominates, exclude.
- `8RRigFivayM` (2026-08-12, short): Short title describes a baby's reaction to seeing 'Punch's Oran-Mama'; description is empty, so it is unclear whether Punch himself appears or only the Oran-Mama plush/baby. **Next action:** Check Short frames once; if Punch is shown, include with upload-date fallback 2026-08-12; if only the plush/baby/another monkey appears, exclude.
- `NhZ6EiRlmZk` (2026-09-22, short): Morning greeting Short; title names only Ichikawa City Zoo and description only says the creator is going to see Punch that day, without documenting that Punch appears in the clip. **Next action:** Check Short frames once; if Punch appears, include with upload-date fallback 2026-09-22; if it only shows zoo grounds/other monkeys, exclude.
- `2T2nQrnl-6Q` (2026-09-28, short): Title includes the 【パンチくん】 tag but only describes 'なかよし💓お猿さんがかわいい！' (friendly cute monkeys); description is empty, so whether Punch is one of the monkeys shown cannot be confirmed. **Next action:** Check Short frames once; if Punch is identifiable, include with upload-date fallback 2026-09-28; otherwise exclude as other-monkey subject.
- `Z5RE-vhgGtM` (2026-11-27, video): Multi-zoo compilation of monkey-mountain feeding scenes from 11 facilities; Ichikawa City Zoo appears at 22:09, but metadata does not confirm whether Punch appears in that segment. **Next action:** Check the 22:09 Ichikawa segment once; if it contains Punch footage, include with upload-date fallback 2026-11-27 unless an exact filming date is documented; if only other monkeys/other zoos, exclude as other-subject compilation.
- `hYn8OiEedZ4` (2026-12-10, short): Get-well message Short posted 2026-12-10 while Punch was ill indoors; empty description and title do not confirm whether footage shows Punch or whether any footage is archival/earlier. **Next action:** Inspect Short frames once to confirm whether Punch appears; if original Punch footage is present, include with upload-date fallback 2026-12-10 (or documented filming date); if message-only/no Punch footage, exclude.

Missing filming dates alone were not treated as unresolved because upload-date fallback is approved for this creator.

## 8. Metadata extraction failures

- Metadata extraction failures (metadata_status != ok): **0** out of 340 uploads.
- Missing duration_seconds: **0**; missing views_count: **11** (left blank, never invented; views_checked_at is 2026-12-19 where a count exists).
- Enumeration sources: channel uploads playlist (340), Videos/Shorts tabs, 4 channel playlists; metadata cached locally; one batch pass, no paid APIs, no Actions, no video downloads, no frame-by-frame review.

## 9. Validation summary

- Every enumerated video ID has one decision: 340/340; catalogue IDs unique: 340/340.
- Additions: 172 unique video IDs; 0 already present in `archive/PUNCH_DAYS_VIDEO_INDEX.csv`; all channel `動物日和Animal Days` / individual-creator / eligibility_status included.
- All 172 addition archive dates are within 2025-07-26..2026-12-11 inclusive; all date_basis values are in {title, description, upload-date}; video/short matches platform metadata (`Shorts` metadata/tab, not duration).
- Japanese titles/descriptions preserved verbatim in UTF-8; CSV quoting verified by re-reading with Python csv (commas, quotes, newlines round-trip; rows = 340/172/8/6).
- Report totals were computed by reading the generated CSV files after writing; category sums reconcile with the catalogue decision counts.

## 10. Completeness status and limitations

- **Complete for the publicly accessible Animal Days catalogue as of 2026-12-19**: 340 uploads enumerated, 340 metadata records retrieved (0 failures), 340 decisions recorded, 172 eligible additions prepared, 6 genuinely unresolved items separated for review.
- Classification is metadata-based (verified channel, titles, descriptions, platform Shorts metadata, playlists). No frame-by-frame visual review was performed, so on-screen Punch visibility is documented as metadata-confirmed (`yes`), not shown/unconfirmed by metadata (`no`), or unresolved (`unconfirmed`); unresolved rows have concrete next actions in `ANIMAL_DAYS_UNRESOLVED.csv`.
- Only genuine unresolved content/visibility cases are `research_only`; videos lacking a filming date but otherwise eligible use the approved upload-date fallback and are included with `review_status = upload-date-fallback`.

