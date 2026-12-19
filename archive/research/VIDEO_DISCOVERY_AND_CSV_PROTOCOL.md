# Punch Days — Video Discovery & CSV Curation Protocol

**Purpose:** Give every research agent a repeatable, evidence-led method for finding public Punch-kun videos and adding them safely to the archive. This is an operational checklist, not permission to guess missing days.

**Primary index:** `archive/PUNCH_DAYS_VIDEO_INDEX.csv`  
**Creator register:** `archive/research/CREATOR_DISCOVERY_2026-12-14.md`  
**Archive window:** July 26, 2025 through December 11, 2026.  
**Last enclosure day:** December 8, 2026. Treat this as a confirmed boundary for enclosure footage, not as a rule that all videos uploaded later are invalid.

---

## 1. The core research rule

The archive is a **video archive**, not a calendar that must be filled with invented entries.

The zoo being open on a particular day makes a visitor recording plausible; it does **not** prove that a Punch video exists, was published, or can still be found. Search thoroughly before calling a date empty. If a search produces no verifiable video, leave that date with no video record and log the date as searched in the research log.

The archive must distinguish three different dates:

1. **Filming date** — when the camera footage was recorded. This is the preferred calendar date.
2. **Upload/publication date** — when the creator published the YouTube video. Keep this separately in `upload_date`.
3. **Archive date** — the date used to place the video in the calendar. Use only a verified filming date for the daily calendar. **Never use upload/publication date as a filming-date fallback.** The sole exception is the separately user-approved Cheeky Punch channel, whose entries must still be visibly labelled `upload-date`; this exception must never be copied to other creators.

A video uploaded on February 14 may show footage filmed February 13. It belongs on February 13 if the title or description confirms that. A retrospective published in September that contains footage from many months is not a single-day recording; keep it out of the daily footage index unless an exact footage date can be established.

**Never manufacture a daily video, video ID, creator, filming date, view count, or channel URL.**

## 2. What to search for

Search for all public videos that genuinely feature Punch-kun, including:

- Visitor recordings from the enclosure.
- Videos from the backyard / keeper-care period when Punch was a baby.
- Official Ichikawa City Zoo and keeper videos.
- Long videos, Shorts, livestream replays, and multi-part uploads.
- Clips uploaded the same evening or one or more days after filming.
- Older videos discovered months later, including videos whose title only says “baby Punch” or gives a month rather than an exact day.
- Retrospectives and compilations, but label them accurately and do not pretend they represent one filming day.

Punch was born on **July 26, 2025**. That is the beginning of the life timeline, not proof that a public video exists on that exact date. The first photograph/early-care footage may be revealed in later official videos. Record the original footage date only when the source identifies it; otherwise describe it as early-life footage with an unknown exact day.

### Search Japanese as well as English

Japanese-language titles and descriptions are essential. Do not rely on English-only searches.

Useful subject terms (combine several, rotate them, and search both exact phrases and broader combinations):

- `パンチくん`
- `パンチ君`
- `パンチ` (broad; manually reject unrelated Punch results)
- `市川市動植物園`
- `市川市動植物園 ニホンザル`
- `がんばれパンチ`
- `パンチくん 赤ちゃん`
- `パンチくん バックヤード`
- `パンチくん 飼育員`
- `パンチくん オランママ`
- `パンチくん 今日`
- `今日のパンチくん`
- `パンチくん 成長`
- `パンチくん まとめ` (retrospective/compilation search)
- `パンチくん Shorts`

Useful filming/date words:

- `撮影` / `撮影日` — filmed / filming date
- `〇月〇日` — month/day
- `午前` — morning
- `午後` — afternoon
- `朝` — morning
- `夕方` — evening
- `閉園前` — before closing
- `今日` — today (relative wording; verify the publication date and time zone)
- `昨日` — yesterday (relative wording; verify carefully)
- `未公開映像` — unpublished footage
- `バックヤード` — backstage / behind-the-scenes area
- `成長日記` — growth diary

### Date formats to try

For each target date, search multiple formats. Example for August 14, 2026:

- `パンチくん 2026年8月14日`
- `パンチくん 8月14日`
- `パンチくん 8/14`
- `パンチくん 2026.08.14`
- `パンチくん 2026-08-14`
- `市川市動植物園 パンチ 8月14日`
- `パンチくん 8月14日 午前`
- `パンチくん 8月14日 午後`

Repeat with the Japanese full-width numerals/punctuation that creators sometimes use, e.g. `８月１４日`, and with year omitted. A title may include only `8/14` or `14日`; inspect the description and publication date before assigning the year.

## 3. YouTube search workflow

Use YouTube itself as the primary discovery surface. Search results are leads, not final evidence.

### A. Search one day at a time

For every day in the target interval:

1. Search the subject terms plus the full Japanese date.
2. Repeat using month/day, slash date, dotted date, and hyphenated date.
3. Add zoo name and filming words.
4. Search morning, afternoon, and evening variants.
5. Repeat without the date to catch creators who omit dates in titles.
6. Check results beyond the first screen/page. Search ranking and personalization can hide relevant uploads.
7. Record every plausible result in a temporary candidate list before deciding whether it belongs in the CSV.

Do not assume one search query covers a day. Creators often publish several separate clips from one visit, and several creators may film on the same day.

### B. Use YouTube filters deliberately

After searching on YouTube:

- Open **Filters**.
- Search by **Upload date** windows (today, this week, this month, this year) to discover recently published videos.
- Use **Type: Video** and separately inspect **Shorts** where the interface offers it.
- Sort by **Upload date** to inspect late uploads and older channel posts.
- Also try relevance/default ordering because older popular videos may be buried in upload-date order.

Upload-date filters find when something was published, not when it was filmed. A late upload may belong to an earlier archive day.

### C. Search channel pages, not just global results

For every known creator in the creator register:

1. Open the creator's channel.
2. Check the **Videos** tab.
3. Check the **Shorts** tab separately.
4. Check **Live** where available; a livestream replay may contain Punch footage.
5. Search within the channel for `パンチ`, `パンチくん`, `市川`, and date strings.
6. Inspect all relevant results around the target period, not only the latest uploads.
7. Open each candidate and inspect its full description, publication date, channel identity, and actual content.

Known creator channels are discovery starting points, not an allowlist that limits the research. Find new creators from video search, related videos, descriptions, playlists, and links, then assess them using the channel checks in section 6.

### D. Search the same day across multiple creators

For each date, do not stop after finding one video. Search all known creator channels and repeat global searches. Make a date coverage checklist with these states:

- `not-started`
- `searched-no-candidate`
- `candidate-found`
- `verified-video-added`
- `candidate-held-for-review`
- `recheck-needed`

Only use `searched-no-candidate` after the full query and channel sweep has been completed. It means no verifiable public candidate was found in this pass, not that no one filmed Punch that day.

## 4. Search engines and secondary discovery

Use secondary indexes to discover videos YouTube search misses. Examples include search-engine queries restricted to YouTube pages:

- `site:youtube.com/watch "パンチくん" "2026年8月14日"`
- `site:youtube.com/shorts "パンチくん" "8月14日"`
- `site:youtube.com "市川市動植物園" "パンチくん" "撮影"`
- `site:youtube.com/@CHANNEL_HANDLE パンチくん`

Try alternate spellings, creator names, and date variants. Search the creator's social profile if it links to a YouTube upload or gives a filming-date clue, but do not invent a YouTube URL from an X/Instagram username.

Third-party channel indexes and analytics sites can reveal missing titles, video IDs, or upload dates. Treat them as **discovery aids**. Confirm the stable YouTube video ID and inspect YouTube's own page or another reliable indexed copy before importing.

### Metadata-only channel collection

The repository includes a metadata-only collector:

`tools/yt-dlp/collect_channel.py`

It collects public metadata (IDs, titles, descriptions, upload dates, view counts and thumbnail URLs) without downloading video/audio media. Use it for a creator's Videos and Shorts pages when manually paging is inefficient. Follow `tools/yt-dlp/README.md` for the exact command and dependencies.

Do not use it as a substitute for date verification. Review its output, check the description and classify the channel before adding anything. Never download or re-host the videos.

## 5. Open and verify every candidate

For every candidate video, inspect:

1. **Stable video ID** from the canonical YouTube URL.
2. **Exact title**, including Japanese date strings and punctuation.
3. **Full description**, not just the search-result snippet.
4. **YouTube publication date**.
5. **Channel name and canonical channel URL**.
6. **Actual video subject**: confirm Punch is visibly/clearly the subject or that the official video is specifically about him. A title/thumbnail alone may be misleading.
7. **Footage origin**: is it the uploader's own visitor footage, official zoo footage, or a repost/compilation of somebody else's recording?
8. **Filming date evidence**: quote the exact date phrase in the evidence field.
9. **Duplicate check**: search the video ID in the CSV before adding it.
10. **Enclosure boundary**: if the claimed footage date is after December 8, 2026, check whether it is old footage, indoor/backstage footage, a retrospective, or an incorrect title/date. Do not silently assign it as a new enclosure visit.

### Date evidence and ambiguity rules

Do not treat this as a simple title-first ranking. Assess the source and wording together:

1. A creator's direct confirmation, or a contemporaneous post that explicitly identifies the specific video/footage and filming date.
2. An explicit filming-date statement in the full description.
3. An unambiguous title that clearly labels the recording date (not merely an episode number, event date, re-edit label, compilation range, or publication date).
4. YouTube publication date is **not** filming-date evidence. Do not use it as `archive_date`. The only exception is the user-approved Cheeky Punch source, and it must remain labelled `upload-date`; no other creator inherits this exception.

An explicit date in a title can be valid evidence, but **a date-shaped string alone is not proof of filming date**. Inspect the complete title and description and check for labels such as `再編集` (re-edited), `再投稿` (reposted), `総集編` (compilation), episode/series numbers, multiple dates, and later publication dates. “Re-edited” does not mean “re-uploaded”, and neither label alone proves when the underlying footage was recorded.

If title and description conflict, or if the title could be an episode label or a re-edit of older footage, preserve the competing claims in `evidence` and hold for review until corroborated. Do not automatically prefer the title or description when the sources disagree. A contemporaneous third-party post can corroborate a date only when it clearly connects that date to the specific creator/video/footage; record its URL and the exact wording.

For ambiguous short dates such as `2/13`, establish the year and meaning independently. Do not infer the year from the upload date alone. If the evidence cannot distinguish a filming date from an episode/date label, leave `archive_date` blank and mark the record for review.

If the title says “today” or “yesterday”, resolve it only if the publication date/time and local time context make the meaning unambiguous. Otherwise leave it unclassified.

If a video covers several days, do not arbitrarily choose one date. Keep it out of the single-day calendar or hold it for a future date-span representation.

If the video only says “October 2025”, do not invent a day. Keep it in the review queue with `archive_date` blank and explain the month-only evidence.

## 6. Creator and footage eligibility

The archive should prioritize:

- Individual visitors/photographers who recorded their own footage.
- Original animal/zoo creators.
- Official zoo and municipal accounts.
- Keeper-created official records.

Exclude news publishers and news channels from the public creator archive. Do not classify a channel by its name alone. Review its About page, description, external links, and the pattern of its uploads.

For each new creator:

- Confirm the canonical YouTube channel URL from the channel itself.
- Read the About description.
- Inspect a sample of other uploads.
- Determine whether the channel primarily publishes original recordings, news/current-affairs reports, compilations, or reposts.
- Check whether the candidate video appears to be original footage.
- If ownership/origin is unclear, keep it in `channel-review`.
- Do not infer a channel URL from a matching social handle.
- Do not import a repost simply because it contains Punch.

A video may be relevant but not eligible for the public calendar. Preserve the lead in the research register and record why it is held.

## 7. CSV schema — exact current columns

The current CSV header is:

```csv
archive_date,date_basis,upload_date,title,video_url,channel,evidence,review_status,creator_url,views_count,views_checked_at,channel_type,eligibility_status
```

Use exactly these 13 columns, in this order. Do not rename, reorder, or add columns without updating the website parser and archive documentation in the same change. The live index contains 313 unique video IDs in the 2026-12-15 snapshot; use the generated reports and archive README for current counts rather than copying this number elsewhere.

| Column | Required handling |
|---|---|
| `archive_date` | ISO date `YYYY-MM-DD`. Use a verified filming date only. Leave blank if date is unknown, conflicting, month-only, or multi-day and cannot be represented honestly. Cheeky Punch is the sole user-approved upload-date exception. |
| `date_basis` | Use `title` or `description` for filming-date evidence. `upload-date` is reserved only for the user-approved Cheeky Punch exception. Use an existing review-specific value only when the record is intentionally held and document why. |
| `upload_date` | YouTube publication date in `YYYY-MM-DD`. Never replace this with filming date. |
| `title` | Exact original YouTube title. Preserve Japanese text, emoji and punctuation. Do not translate or rewrite the title in this field. |
| `video_url` | Canonical URL: `https://www.youtube.com/watch?v=VIDEO_ID`. For Shorts, the canonical watch URL is also acceptable if it resolves to the same ID. |
| `channel` | Exact creator/channel display name as shown on YouTube. |
| `evidence` | Concise audit trail: where the date came from, exact date wording, upload date, footage/origin check, and any conflict. Cite the source URL if useful. |
| `review_status` | Existing workflow state. Examples already used include `candidate-verified`, `date-conflict-review`, `needs-description-check`, and `needs-exact-day-and-channel-review`. Keep the status meaningful; do not mark a record verified merely because it was found in search. |
| `creator_url` | Canonical channel URL, not a guessed handle. Leave blank until confirmed. |
| `views_count` | Observed integer view count only. Blank if unavailable. Never estimate. |
| `views_checked_at` | Date the view count was observed, `YYYY-MM-DD`. Blank if no reliable count was checked. |
| `channel_type` | Use established values such as `individual-creator`, `zoo/official`, `news/media`, or `unknown`. |
| `eligibility_status` | Use `included`, `channel-review`, `excluded-news`, or `unknown` according to the existing index convention. Only `included` appears on the public calendar. |

### CSV formatting rules

- UTF-8 text; preserve Japanese characters.
- Quote any field containing commas, quotes, or line breaks. Escape an internal quote by doubling it.
- Keep one video per row. Multiple videos from one day or one creator are separate rows.
- Use blank cells for unknown values. Do not write `N/A`, `0`, `unknown date`, or made-up values into date/view columns.
- Do not insert explanatory paragraphs or comment lines into the CSV.
- Preserve the existing header exactly.
- Do not change existing records just to make the calendar look fuller.
- Keep review candidates in the same index only with a non-public eligibility status and a clear evidence/review status, following existing conventions.

### Example row — format only

This is a structural example, not a real video record. Replace every placeholder with verified source data before importing:

```csv
2026-08-14,title,2026-08-14,"[Exact original Japanese title]","https://www.youtube.com/watch?v=REAL_VIDEO_ID","[Exact channel name]","Title explicitly says 2026年8月14日撮影; description checked; Punch appears in original footage.",candidate-verified,https://www.youtube.com/channel/REAL_CHANNEL_ID,,,individual-creator,included
```

## 8. Duplicate prevention and safe import

Before adding a row:

1. Extract the 11-character video ID from the URL.
2. Search the entire CSV for that ID.
3. If it already exists, update the existing row only when correcting or enriching evidence; do not add a duplicate.
4. Check whether the same footage was uploaded by multiple channels. These are separate video IDs, but determine whether the later copy is a repost. Prefer the original creator and hold reposts for review.
5. Check the creator URL against the channel page.
6. Check the date basis and ensure upload date is not being mistaken for filming date.
7. Check the channel eligibility.
8. Add one row with exactly 13 fields.
9. Re-parse the complete CSV after editing. Confirm every row has 13 columns and valid quoting.
10. Recount unique video IDs and compare before/after.

Never overwrite the full CSV from a partial search export. Merge reviewed candidates into the existing index so earlier verified records are not lost.

## 9. Daily coverage and creator coverage audits

A good research pass has two complementary sweeps:

### Date-first sweep

For every day in the archive range, run the date variants and subject queries in section 3. Record the result state in a separate research log. A day can have zero, one, or many videos.

### Creator-first sweep

For every approved and pending creator:

- Review the Videos tab.
- Review the Shorts tab.
- Check uploads around each date, including the following day(s).
- Inspect old uploads from the baby period.
- Search the channel for Punch-related Japanese terms.
- Capture newly found video IDs in a candidate list.
- Verify each candidate before import.

### Weekly completeness report

Report:

- Date interval searched.
- Number of days searched.
- Days with at least one verified video.
- Days with no candidate after full search.
- Days with unresolved candidates.
- New unique video IDs.
- Duplicate IDs rejected.
- New creators discovered.
- Records held for date, origin, or channel review.
- Months not yet searched.

Do not report “all creators checked” unless each known creator's Videos and Shorts feeds were actually reviewed. Do not report “complete archive” while months or creators remain unchecked.

## 10. Special handling for the early baby period

The July 2025–January 2026 period is a high-priority research gap. Do not stop at the first official retrospective.

Search for:

- Keeper-care and backyard footage.
- First photograph / first days / newborn / baby monkey terms.
- Early feeding, milk, warming, sleeping, carrying, walking and plush-companion footage.
- Official zoo announcements and keeper records.
- Individual creators who visited and later uploaded old recordings.
- Videos published in 2026 whose title/description explicitly says the footage is from 2025.

Useful combinations:

- `パンチくん 赤ちゃん 市川市動植物園`
- `パンチくん 生後`
- `パンチくん ミルク`
- `パンチくん バックヤード`
- `パンチくん 初めて`
- `パンチくん 2025年`
- `パンチくん 2025年8月`
- `市川市動植物園 パンチ 2025`
- `がんばれパンチ 未公開映像`
- `パンチくん ぬいぐるみ 赤ちゃん`

Do not infer the filming day from Punch's apparent size, age, weather, clothing, enclosure appearance, or the order of clips in a compilation. Use those details only to formulate a follow-up search, not as date proof.

## 11. December 8, 2026 enclosure boundary

The user's confirmed information is that **December 8, 2026 was Punch-kun's last day in the enclosure**.

Therefore:

- Videos uploaded December 9 or later can still be December 8 footage or earlier.
- Use explicit filming-date evidence to assign those uploads.
- Do not assign a December 9+ enclosure filming date without strong independent evidence.
- A video after December 8 may show indoor/backstage care, an official update, a retrospective, or older footage; classify what it actually shows.
- Do not assume the upload date is the filming date.
- Keep unresolved December 8/9 boundary cases out of the public calendar until verified.

## 12. What agents must not do

- Do not invent a video to fill a missing calendar day.
- Do not infer filming date from upload date, even when the title/description is silent. Silence means unknown, not upload-date fallback.
- Do not assume every day the zoo is open has a Punch recording available online.
- Do not assume search-result absence means no video exists.
- Do not import news reports into the creator archive.
- Do not add reposts as original creator footage.
- Do not guess channel IDs, handles, video IDs, titles, views, or filming dates.
- Do not download or re-host YouTube videos.
- Do not silently resolve conflicting dates.
- Do not treat a retrospective spanning months as a single-day recording.
- Do not change the CSV schema or website parser independently.

## 13. Definition of done for a research batch

A date range or creator is only considered checked when:

- YouTube global searches were run in Japanese and, where useful, English.
- Date variants and relevant terms were searched.
- Videos and Shorts were checked separately.
- Known creator channels were checked for the period.
- Candidate descriptions and publication dates were inspected.
- Video IDs were deduplicated.
- Filming-date evidence was recorded.
- Channel type and original-footage status were reviewed.
- Every accepted row passes the CSV validation rules.
- Unresolved candidates are preserved in the review queue.
- A coverage report states exactly what was and was not checked.

**The goal is a genuinely comprehensive archive. Thorough searching is required; invented completeness is not.**


### Thumbnail date check (required)

For every candidate, inspect the actual current YouTube thumbnail image as well as the title and full description. Look for printed filming dates, dates in corner labels, multi-day ranges, and date overlays that may not appear in the title. Record the exact visible date text and the video ID in the review notes. A thumbnail date is secondary evidence: compare it with the title, description, creator confirmation, and publication date; do not silently let a thumbnail override stronger contradictory evidence. If the thumbnail image cannot be retrieved or read clearly, mark thumbnail review as pending and do not claim it was checked. Never infer a date from the image's visual scene alone.
