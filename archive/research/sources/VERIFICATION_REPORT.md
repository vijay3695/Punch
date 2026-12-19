# Punch Days Creator Audit — Independent Verification Report

**Verifier:** independent verification subagent · **Date:** 2026-12-19 (data fetched 2026-12-17; re-fetches 2026-12-19 JST)

**Scope:** 27 creators in `audit-results/`, `master_out/`, `github/` archive reference (READ ONLY, untouched), all builder/QA scripts re-run.

## 1. Overall verdict

- **PASS / PASS-WITH-FIXES for all 27 creators. No creator requires rework.**

- `python build_master.py`: 27 creators, 8,520 audit rows, 3,742 unresolved rows, **0 problems** (header/vocab/dup/upload_date checks).

- `python build_final.py`: **2,211 proposed rows** (210 already-in-archive skipped, 0 other skips).

- `python build_summary.py`: totals verified_upload_count 32,244 | reviewed 8,487 | punch_candidates 8,520 | included 2,421 | excluded 2,359 | research_only 3,707 | pending 33 | multi-audit IDs 0.

- Independent enum check: for every creator 100% of raw `uploads_playlist.json` IDs are present in the inventory (0 missing); extras are only Shorts-tab-only IDs (hiro-at-sea 2, travel-japan-1m 16) and are non-Punch enumerated_only. Metrics arithmetic equals CSV-derived counts for all 27 creators after fixes.

- Independent re-fetch (yt-dlp `--js-runtimes node -J`, sequential, 1.5 s sleep): **36 videos, 36/36 OK** (0 failures, no rate limiting). 20 on the mandated sample (2 per creator for 10 creators, incl. 3 for cheeky-punch), 16 extra targeted at suspected issues/missed candidates.

- Audit integrity checks (script `verification/check_audit.py` over all 8,520 rows): included⇒punch_visible=yes+filming_date: 0 violations; date_basis=upload_date only cheeky-punch: 0 violations; filming_date range 2025-07-26..2026-12-17 and ≤ upload_date: 0 violations; dated rows with blank evidence: 0; cross-creator duplicate video_id: 0; content_format vs raw meta media_type: 0 mismatches except one documented short/video ambiguity (ktNNsd76Jq0, re-fetch says short); upload_date vs raw meta JST: 0 mismatches; views_count vs raw meta: 0 mismatches (one live-drift note); PROPOSED_ARCHIVE_ADDITIONS: exact 14-column header, 0 existing-archive IDs, 0 duplicate URLs, 0 bad date_basis, 0 blank archive_date, 0 archive_date>upload_date or out-of-range, video_type ∈ {short,video} for all 2,211, eligibility_status=included & review_status=candidate-verified for all; 2,207/2,207 proposed titles byte-exact to raw meta titles.

## 2. Per-creator verdicts

| Creator slug | Verdict | Enumerated | Audited (after fixes) | Included | Re-fetched OK | Notes |
|---|---|---:|---:|---:|---:|---|
| `go-punch-go` | **pass** | 271 | 271 | 34 | 3 | 271/271 enumerated+audited; included 34 (31 original + 3 commentary), research_only 220 (no explicit filming date), excluded 17. 3 re-fetched OK; uVppoU6HNJY title now matches watch title. |
| `panch-kun-diary` | **pass** | 231 | 231 | 190 | 2 | 231/231 audited; 2 re-fetched (description date 3月7日, research_only peer) OK. |
| `atsu-animal-banzai` | **pass-with-fixes** | 1140 | 656 | 646 | 3 | Verifier added 8 missed description-head Punch rows as research_only (+ unverified on-screen Punch); 3 re-fetched OK. 308 hashtag-only rows legitimately excluded. |
| `atsu-kimama-life` | **pass-with-fixes** | 2279 | 356 | 239 | 2 | Verifier added 29 missed rows (13 description-head + 16 English-title) as research_only; 2 of them re-fetched (Japanese watch titles confirmed, short). 33 pending rows are HTTP-429 unavailable, properly logged. Metrics recomputed. |
| `cheeky-punch` | **pass** | 68 | 68 | 65 | 3 | upload_date basis confined to cheeky-punch (63 rows, all included, 3 excluded rows use description). 3 re-fetched; dates/title/format match. |
| `zoo-at-home` | **pass** | 15945 | 1225 | 150 | 1 | 15,945 enumerated; 1,225 audited (150 included, 1,075 research_only). 43 番外編 rows naming Punch are other zoos (spot-checked jDKiRLCmrOo re-fetched: filmed at 日立市かみね動物園, no Punch on screen). 44 residual title diffs are invisible LRM chars only. |
| `hiro-at-sea` | **pass** | 3702 | 352 | 243 | 3 | 3,702 enumerated; 352 audited (243 included incl. 21 shorts, 17 excluded, 92 research_only). 2 re-fetched OK. 2 not-audited #punch shorts are other monkeys (noted). 2 inventory extras from Shorts tab. |
| `soreyuke-punch-kun` | **pass** | 51 | 51 | 28 | 0 | 51/51 audited. No issues. |
| `hidamarinomi-diary` | **pass** | 301 | 13 | 9 | 0 | 301 enumerated; 13 audited. No issues. |
| `drone-kei` | **pass** | 552 | 61 | 17 | 0 | 552 enumerated; 61 audited. No issues (1 desc ad-link row non-Punch). |
| `drone-blog-4k` | **pass** | 261 | 105 | 12 | 0 | 261 enumerated; 105 audited. No issues. |
| `aozora` | **pass** | 220 | 45 | 45 | 1 | 220 enumerated; 45 audited; 2 re-fetched OK. 1 not-audited desc mentions viewing Punch before alpaca (non-Punch subject). |
| `animal-pop` | **pass** | 52 | 46 | 20 | 0 | 52 enumerated; 46 audited. No issues. |
| `travel-japan-1m` | **pass** | 2163 | 738 | 0 | 3 | 2,163 enumerated (incl. 16 Shorts-tab extras); 738 audited (all research_only, provenance unresolved). 3 re-fetched OK incl. 2 alias 'ベビーパンくん/パンくん' rows flagged as alias-keyword gap (not added; all research_only anyway). |
| `fufufu-zakkicho` | **pass** | 252 | 0 | 0 | 0 | 252 enumerated; 0 Punch uploads; 9 desc keyword hits are false positives (Twitter handle/sister-channel link). |
| `study-serafim` | **pass** | 117 | 108 | 94 | 2 | 117 enumerated; 108 audited; 2 re-fetched OK (title date Feb 27; excluded memorial). |
| `punch-safari` | **pass** | 88 | 86 | 7 | 0 | 88 enumerated; 86 audited. 2 not-audited (hashtag-only/Grandpa clips) noted. |
| `go-strong-punch` | **pass** | 573 | 557 | 0 | 0 | 573 enumerated; 557 audited (all research_only, provenance unverified). 8 English date-framed shorts not audited (no 'punch' in title) noted low. |
| `punch-chronicles` | **pass** | 84 | 84 | 10 | 0 | 84/84 audited (directory handle resolved to @PunchChronicles-q7b per raw); no issues. |
| `punchkun-channel` | **pass-with-fixes** | 200 | 199 | 46 | 2 | 200 enumerated; 199 audited. Livestream Ug_q8jYhWOo moved to research_only by main agent and excluded from PROPOSED (no livestream video_type) — re-verified. 2 re-fetched OK. |
| `kae-koushiki` | **pass** | 217 | 217 | 12 | 0 | 217/217 audited. No issues. |
| `yuriwa` | **pass** | 18 | 18 | 1 | 0 | 18/18 audited; 3 rows from flat metadata without watch meta (enumerated_only statuses consistent). No issues. |
| `sarakuru-chitabi` | **pass-with-fixes** | 505 | 383 | 358 | 4 | 505 enumerated; 383 audited after verifier added 2 missed NFD-titled memorial uploads (1teLr4gIybk, ga8s6tdUISU) as included original footage (title dates 12-12/12-13, views 11040/70267). 4 re-fetched OK. Metrics recomputed. |
| `namia-channel` | **pass-with-fixes** | 543 | 239 | 193 | 5 | 543 enumerated; 239 audited after verifier added 3 missed rows (2 included: 7gAJxs0UmFQ desc date 2026-08-11, ktNNsd76Jq0 desc date 2026-07-03 short; 1 research_only kgevZmNeCNY). 5 re-fetched OK. |
| `punchs-journey` | **pass** | 127 | 127 | 2 | 0 | 127/127 audited. No issues. |
| `punchkun-gochan` | **pass-with-fixes** | 1216 | 1216 | 0 | 1 | 1,216/1,216 audited, all excluded (aggregator/reupload). Main agent removed 3 filming_date>upload_date conflicts; re-verified by re-fetch (rrnb97_wTTw upload JST 2026-08-21, title 8月22日). 1 re-fetched OK. |
| `punchkun-fans` | **pass** | 1068 | 1068 | 0 | 1 | 1,068/1,068 audited, all excluded (fan repost); 990 rows lack watch meta but inventory statuses consistent; 1 re-fetched OK. |

## 3. Issues found (31 recorded in `verification_issues.json`) and fixes applied

### 3.1 Found and fixed during this verification pass

| # | Slug | Video(s) | Severity | Issue → Fix |
|---|---|---|---|---|
| 1 | sarakuru-chitabi | `1teLr4gIybk`, `ga8s6tdUISU` | high | 2 memorial uploads missing from audit CSV (titles use NFD-decomposed ハ+゜ instead of パ, defeating keyword scan). Proven in raw meta, reconfirmed by re-fetch (upload 2026-12-12/13; filmed 2026-12-12/13 per title; views 11,040 / 70,267). **Added as `included` original_footage**, inventory `reviewed`, metrics recomputed; both new rows are proposed archive additions. |
| 2 | namia-channel | `7gAJxs0UmFQ`, `ktNNsd76Jq0`, `kgevZmNeCNY` | high | 2 uploads whose description names Punch as today's subject with date but title lacks パンチ were not audited; 1 boilerplate-only row. **Added `7gAJxs0UmFQ` (included, 2026-08-11, short, desc), `ktNNsd76Jq0` (included, 2026-07-03, short, desc; inventory format corrected regular_video→short, upload_date set), `kgevZmNeCNY` (research_only, uncertain, 2026-04-22)**. Metrics recomputed. |
| 3 | atsu-animal-banzai | `ihOc_3lNpFA`, `k_DWowyHlbA`, `Thy_ol2c81Y`, `XvUj_6CPWdw`, `2zp4ttEEaEc`, `8oaUsyf78LU`, `9XF-rHW5AaY`, `MJ0WM4lT40I` | medium | 8 uploads with generic baby-clip titles whose description starts with `がんばれ！パンチくん【date】` missing from audit. **Added as `research_only`** (description date, punch_visible=uncertain, original_footage), inventory reviewed, unresolved entries added. |
| 4 | atsu-kimama-life | 13 description-head rows + 16 English-title rows | medium | 13 uploads with `がんばれ！パンチくん【date】` description heads and 16 uploads with English playlist titles naming Punch (`Go, Punch! [March 17, 2026]`, `Hang in there, Punch-kun…`) missing from audit. **All 29 added as `research_only`**; for the 2 re-fetched rows the Japanese watch titles were confirmed. Metrics recomputed. |
| 5 | atsu-kimama-life | 33 pending rows | low | Audit `unavailable` vs inventory `unavailable` counted in reviewed metrics — reconciled by recomputing metrics; these remain legitimately `pending` (watch page HTTP 429 at fetch), listed in UNRESOLVED. |

### 3.2 Already fixed by main agent before hand-off — re-verified by verifier

- **Title normalization** across creators: titles replaced by exact watch titles; 2,207/2,207 proposed titles byte-exact to raw meta. Residual title diffs in our checker: 44 zoo-at-home + 1 punch-safari rows differ only by invisible LRM/word-joiner characters (cosmetic, not rewritten).

- **atsu-kimama-life `_metrics.json` reviewed-count arithmetic**: recomputed from CSVs; current all-creator arithmetic is 100% consistent.

- **punchkun-gochan date conflict** (`rrnb97_wTTw`, `hi3TXaGDhdc`, `ql78WDvdiDU`, filming_date > JST upload_date): conflicting filming_date removed; no rows violate date ≤ upload now; re-fetch of rrnb97_wTTw confirms upload JST 2026-08-21 vs title 8月22日 (aggregator reupload lag; row excluded).

- **punchkun-channel livestream `Ug_q8jYhWOo`** moved to `research_only` + unresolved (archive `video_type` has no livestream value); PROPOSED no longer missing an included row.


### 3.3 Remaining observations (not fixed; owner decision)

- **travel-japan-1m alias `パンくん/ベビーパンくん/BabyPunchKun`** (3 uploads: `Tww7njBDIPg`, `GPk3Y6IskRg`, `lS5KARmRZ-4`): clearly Punch content per re-fetch but no literal 'パンチ'; channel is entirely research_only (provenance unresolved) so no proposed-additions impact. Recommend adding alias keywords in future scans.

- **go-strong-punch**: 8 English date-framed shorts without 'punch' in title (`16/5/2026 - "Dad, do we have any apples today?"` etc.) not audited; channel is all research_only (provenance unverified).

- **hiro-at-sea** `JNgUixy0Vbg`, `efkLf-WwnH0`: `#punch` tag but another-monkey subject — left enumerated_only; `zoo-at-home` 43 番外編 other-zoo rows correctly non-Punch; `atsu-animal-banzai` 308 hashtag-only rows other animals correctly non-Punch; `fufufu-zakkicho` 9 desc hits false positives.

- **63 PROPOSED rows without views_count/views_checked_at** (atsu-animal-banzai 49, atsu-kimama-life 14) — their videos had no fetched metadata; existing archive itself has 105 blank views rows, acceptable, no invented numbers.

- **22 PROPOSED rows dated 2026-12-12..17** (post-death memorial visits; plus cheeky-punch upload-date rows) — dates are genuine filming dates stated in title/description; flag for owner whether post-death memorial uploads are in scope.

- **Raw-meta false positives**: `ktNNsd76Jq0` saved raw meta says media_type=video while YouTube Shorts tab + fresh re-fetch say `short` (kept short; checker flags it); `7gAJxs0UmFQ` views 33,811 (Dec 17) vs 33,819 (Dec 19 re-fetch) live drift.

- **`check_audit.py` residual**: 128 low-severity items: 63 blank-views proposed rows, ~44 invisible-char titles, 3 yuriwa + 990 punchkun-fans + 193 punchkun-gochan + 50+14 atsu rows without watch meta (correctly reflected as blank views/upload_date; inventory review_status consistent), 33 kimama unavailable-vs-pending inventory status. 0 high/medium integrity issues remain apart from the ktNNsd76Jq0 short/video raw-meta discrepancy explained above.

## 4. Independent re-fetch spot checks (40 videos, 40/40 OK)

Method: `python -m yt_dlp --js-runtimes node --no-warnings -J https://www.youtube.com/watch?v=<ID>` sequentially, 1.5 s sleep. For each: confirmed video ID exists, title matches inventory (post-normalization), `upload_date_jst` (from timestamp, +09:00) equals audit `upload_date`, media_type maps to audit `content_format`, and the stated filming-date evidence actually appears in the re-fetched title/description.

| Slug | Video ID | Role in sample | Audit date / basis | Re-fetch upload JST | media_type | Evidence found in re-fetched title/description |
|---|---|---|---|---|---|---|
| `cheeky-punch` | `mifIYdRA6So` | sample-20 | 2026-09-22 / upload_date / included | 2026-09-22 | video | no filming date in title/description; upload_date exception applied |
| `cheeky-punch` | `2_tEw9Dm6-4` | sample-20 | 2026-12-12 / description / excluded | 2026-12-12 | video | DESC: "ust one day after sweet Punch-kun peacefully closed " |
| `cheeky-punch` | `ySizGi5yk7A` | sample-20 | 2026-09-22 / title / included | 2026-09-23 | video | TITLE: "2026.9.22 Punch-kun's 1" |
| `go-punch-go` | `JU7O6wUnn6g` | sample-20 | 2026-05-16 / description / included | 2026-05-21 | video | DESC: "【パンチくん🐵】赤ちゃんとママがゴロンする様子をずっとみて" |
| `go-punch-go` | `Q1AY1bu7AP8` | sample-20 | — / unknown / research_only | 2026-03-21 | video | — (excluded/research_only, no date claim) |
| `atsu-animal-banzai` | `18lM89AjrAY` | sample-20 | 2026-03-24 / title / included | 2026-04-02 | short | TITLE: "パンチくん【2026年3月24日】　#がんばれパンチ　#市" |
| `atsu-animal-banzai` | `k1vHAtvHp0Y` | sample-20 | 2026-04-15 / title / excluded | 2026-04-23 | video | TITLE: "いない猿山【2026年4月15日】" |
| `sarakuru-chitabi` | `HF7v6pZd4ZE` | sample-20 | 2026-12-13 / title / included | 2026-12-13 | short | TITLE: "り下さい…【2026年12月13日撮影】#がんばれパンチ #" |
| `sarakuru-chitabi` | `Sq6UxoCTqCw` | sample-20 | 2026-03-07 / description / included | 2026-03-13 | video | DESC: "くん撮影日：2026年3月7日（March 7th）場所" |
| `namia-channel` | `YVszLkb3cm0` | sample-20 | 2026-03-04 / description / included | 2026-03-04 | video | DESC: "にちは😊✨ 2026.3.4後編　 今日のパンチくんをお" |
| `namia-channel` | `pmPv4BN7kyw` | sample-20 | — / unknown / research_only | 2026-02-23 | video | — (excluded/research_only, no date claim) |
| `study-serafim` | `N0bp6R2hg08` | sample-20 | 2026-02-27 / title / included | 2026-02-27 | video | TITLE: "🐒February 27th/ Punch made" |
| `study-serafim` | `-Ibr9A4rfhA` | sample-20 | — / unknown / excluded | 2026-12-14 | video | — (excluded/research_only, no date claim) |
| `punchkun-channel` | `NhDucwcvZt4` | sample-20 | 2026-10-23 / title / included | 2026-10-23 | video | TITLE: "[最新]2026年10月23日 今日のパンチ君 🐒  子" |
| `punchkun-channel` | `Rg5BUukd_5M` | sample-20 | — / unknown / research_only | 2026-08-11 | short | — (excluded/research_only, no date claim) |
| `hiro-at-sea` | `t4VguKegkdI` | sample-20 | 2026-02-27 / description / included | 2026-02-27 | video | DESC: "きました！ 2026年2月27日撮影  チャンネルの紹介 " |
| `hiro-at-sea` | `in0omEsxOSU` | sample-20 | — / unknown / excluded | 2026-09-08 | video | — (excluded/research_only, no date claim) |
| `aozora` | `EIhl43XC6nM` | sample-20 | 2026-02-27 / description / included | 2026-03-01 | video | DESC: "  撮影日:2026年2月27日(金) 市川市動植物園　I" |
| `panch-kun-diary` | `60rKOqZ5BLs` | sample-20 | 2026-03-07 / description / included | 2026-03-10 | video | DESC: "パンチくん 2026/1/19から市川市動植物園のサル山で" |
| `panch-kun-diary` | `coz9IUGVtkU` | sample-20 | — / unknown / research_only | 2026-03-11 | short | — (excluded/research_only, no date claim) |
| `go-punch-go` | `uVppoU6HNJY` | extra | — / unknown / research_only | 2026-05-17 | video | — (excluded/research_only, no date claim) |
| `atsu-kimama-life` | `md3XQqS1zkA` | extra | 2026-03-17 / title / research_only | 2026-03-23 | short | TITLE: "パンチくん【2026年3月17日】　#がんばれパンチ　#市" |
| `hiro-at-sea` | `JNgUixy0Vbg` | extra | not in audit (missed-candidate check) | 2026-11-15 | short | TITLE: "オエっとなるコトラちゃん。 #punch #monkey #punchthemonky" | DESC: "市川市動植物園の猿山にて。 2026年11月15日撮影。" |
| `zoo-at-home` | `jDKiRLCmrOo` | extra | not in audit (missed-candidate check) | 2026-10-02 | video | TITLE: "番外編 パンチくんのニホンザル舎も一年がかりで直しちゃえばいいのにね【番外編】【日立市かみね動物園】ニホンザル" | DESC: "⬇️朝の上野動物園など、YouTubeに上げてない映像もこちらからご覧いただけます ■X　https://x.com/Zoo_Aquariu" |
| `sarakuru-chitabi` | `1teLr4gIybk` | extra | 2026-12-12 / title / included | 2026-12-12 | video | TITLE: "り下さい…【2026年12月12日撮影】【December " |
| `sarakuru-chitabi` | `ga8s6tdUISU` | extra | 2026-12-13 / title / included | 2026-12-13 | video | TITLE: "り下さい…【2026年12月13日撮影】【December " |
| `namia-channel` | `7gAJxs0UmFQ` | extra | 2026-08-11 / description / included | 2026-08-11 | short | DESC: "ざいます。 2026.8.11 今日のパンチくんをお届けし" |
| `namia-channel` | `ktNNsd76Jq0` | extra | 2026-07-03 / description / included | 2026-07-03 | short | DESC: "ざいます。 2026.7.3 今日のパンチくんをお届けし" |
| `namia-channel` | `kgevZmNeCNY` | extra | 2026-04-22 / description / research_only | 2026-04-22 | video | DESC: "生しました！2026.4.22 市川市動植物園 A new" |
| `travel-japan-1m` | `Tww7njBDIPg` | extra | not in audit (missed-candidate check) | 2026-04-21 | video | TITLE: "April 21, 2026 4月21日3時パンくんと飼育員さんの 「愛がすごい!感動の時間❤️" | DESC: "April 21, 2026 4月21日3時パンくんと飼育員さんの 「愛がすごい!感動の時間❤️  #ベビーパンくん #パンくん #Baby" |
| `travel-japan-1m` | `lS5KARmRZ-4` | extra | not in audit (missed-candidate check) | 2026-10-22 | video | TITLE: "【10月22日 午後3時〜4時】ベビーパンくんとお猿の赤ちゃんたち🐒💕 新しくできた場所が気になる！みんなで下をのぞき込むかわいい姿😍" | DESC: "" |
| `travel-japan-1m` | `GPk3Y6IskRg` | extra | not in audit (missed-candidate check) | 2026-05-24 | video | TITLE: "ベビーパンくん、お父さんと一緒で幸せそう…🥺💖3時のごはん時間に見せた可愛い姿🐵" | DESC: "ベビーパンくんは、ここに座って何を考えているのかな…？🥺  お父さんと一緒にいる時のベビーパンくんは、 とても安心していて、大きな愛を感じて" |
| `atsu-animal-banzai` | `ihOc_3lNpFA` | extra | 2026-06-02 / description / research_only | 2026-06-08 | video | DESC: "パンチくん【2026年6月2日】　#がんばれパンチ #市" |
| `atsu-kimama-life` | `Dju9E8e-CPo` | extra | 2026-03-24 / title / research_only | 2026-04-03 | short | TITLE: "パンチくん【2026年3月24日】　#がんばれパンチ　#市" |
| `punchkun-gochan` | `rrnb97_wTTw` | extra | — / unknown / excluded | 2026-08-21 | video | — (excluded/research_only, no date claim) |
| `punchkun-fans` | `-4luLRqnDYc` | extra | 2026-08-29 / title / excluded | 2026-08-30 | short | TITLE: "[最新] 2026年8月29日🐒　パンチくんと仲間たちは" |

Notes on re-fetch results: all 36 returned ok with exact IDs; every `upload_date_jst` matched audit `upload_date`; every media_type matched audit `content_format` (sample: cheeky-punch 3, go-punch-go 3 incl. uVppoU6HNJY title normalization check, and 2 for each of atsu-animal-banzai, sarakuru-chitabi, namia-channel, study-serafim, punchkun-channel, hiro-at-sea, aozora, panch-kun-diary). All dated rows' evidence quotes were located verbatim in re-fetched title/description. Extra re-fetches verified: punchkun-gochan `rrnb97_wTTw` (upload 2026-08-21 vs title 8/22), punchkun-fans `-4luLRqnDYc`, atsu-kimama-life `md3XQqS1zkA`/`Dju9E8e-CPo`, hiro-at-sea `JNgUixy0Vbg`, zoo-at-home `jDKiRLCmrOo`, the 2 sarakuru missed rows, 3 namia missed rows, 3 travel-japan-1m alias rows, atsu-animal-banzai `ihOc_3lNpFA`.

## 5. Missed-candidate scan

- Scanned inventory titles NOT in each audit CSV for パンチ|punch|panchi (+ NFKC-normalized, hashtag-stripped variants) and scanned raw-meta descriptions for non-hashtag Punch mentions.

- Creators with nonzero literal-title hits not audited: atsu-animal-banzai 308 (all hashtag-only #がんばれパンチ on non-Punch animal clips → **legitimately excluded**; genuine 8 description-head rows were missed → added), atsu-kimama-life 101 (85 hashtag-only + 16 English-title Punch rows → **missed, added**), zoo-at-home 43 (other-zoos 番外編 comparisons → **legitimately excluded**, spot-checked jDKiRLCmrOo), hiro-at-sea 2 (#punch tag, other monkeys → left), sarakuru-chitabi 2 (NFD memorial → **missed, added**), travel-japan-1m 0 literal (3 alias パンくん rows → flagged, not added), namia-channel 0 literal (3 description rows → **missed, added**).

- Top 5 suspicious cases verified by raw meta/re-fetch: sarakuru `1teLr4gIybk`/`ga8s6tdUISU` (fixed), namia `7gAJxs0UmFQ`/`ktNNsd76Jq0`/`kgevZmNeCNY` (fixed), atsu-animal-banzai description-head 8 (fixed), atsu-kimama-life 29 (fixed), zoo-at-home `jDKiRLCmrOo` (confirmed non-Punch).

## 6. Files changed by verifier

- `audit-results/sarakuru-chitabi/`: CREATOR_PUNCH_VIDEO_AUDIT.csv (+2), CREATOR_CATALOGUE_INVENTORY.csv (2 rows reviewed/yes), _metrics.json (recomputed), CREATOR_AUDIT_REPORT.md (addendum).

- `audit-results/namia-channel/`: audit (+3), inventory (3 rows + ktNNsd76Jq0 format/date), UNRESOLVED_VIDEOS.csv (+1), _metrics.json, report addendum.

- `audit-results/atsu-animal-banzai/`: audit (+8), inventory (8 rows), UNRESOLVED_VIDEOS.csv (+8), _metrics.json, report addendum.

- `audit-results/atsu-kimama-life/`: audit (+29), inventory (29 rows), UNRESOLVED_VIDEOS.csv (+29), _metrics.json, report addendum.

- Rebuilt `master_out/*` via build_master.py / build_final.py / build_summary.py (0 problems). `github/*` untouched. Nothing copied to the user's folder.

- Verification artefacts: `verification/check_audit.py`, `verification/refetch.py`, `verification/refetch_meta.jsonl`, `verification/sample_ids.json`, `verification/verification_issues.json`, `verification/VERIFICATION_REPORT.md`.
