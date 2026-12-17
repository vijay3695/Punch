# Phase 1 — HinaLeyi and Atsu regular videos

## Scope
This pass covers only the YouTube **Videos** tab for:
- HinaLeyi Official — https://www.youtube.com/@hinaleyi
- あつの気ままLIFE — https://www.youtube.com/@life_is_success
- あつの動物バンザイ — https://www.youtube.com/channel/UCJlMM8_Ss2Fun58FQsGKzzw

The Shorts tab is intentionally not enumerated in Phase 1. Shorts will have a separate pass and separate counts. Streams are also out of scope.

## Safety rules
- `archive/PUNCH_DAYS_VIDEO_INDEX.csv` remains the master archive. Do not overwrite it from a partial collection.
- Collector output is staging metadata only; it does not add or alter archive rows.
- Keep YouTube publication date separate from filming date.
- Prefer explicit filming-date evidence in the title, then the full description, then direct creator confirmation. Use upload date only as a clearly labelled fallback when the project rules permit it.
- For HinaLeyi, treat the creator/channel as approved original-footage provenance. Review dates carefully; do not presume the creator supplied incorrect footage.
- For Atsu, inspect the exact title and full description for each candidate. Keep the two channels distinct and deduplicate identical video IDs across them.
- Multiple distinct video IDs from the same filming date are valid separate records.
- Zoo closure/holiday context is a review prompt, not automatic grounds to reject a date. Check the video description and relevant comments before deciding.
- Hold ambiguous dates; never infer a filming date from the upload date without recording that basis.
- No GitHub Actions workflow is needed or should be launched for this pass.

## Fast collection
Install/update yt-dlp, then run:
```bash
python -m pip install -U yt-dlp
python tools/yt-dlp/collect_phase1_regular_videos.py
```

Small connectivity test:
```bash
python tools/yt-dlp/collect_phase1_regular_videos.py --limit-per-channel 5 --output /tmp/punch-phase1-test.jsonl
```

The collector:
- enumerates only each channel's Videos tab;
- captures exact title, full description, upload date, duration, views, channel identity and URL;
- checkpoints after each video and resumes on rerun;
- records failures separately;
- does not download video/audio;
- does not modify the master CSV.

A video under/equal to 180 seconds is flagged for a quick tab-membership check rather than automatically reclassified as a Short. The Shorts tab remains excluded.

## Date review order
1. HinaLeyi regular Videos-tab uploads.
2. Atsu main-channel regular Videos-tab uploads.
3. Atsu dedicated-channel regular Videos-tab uploads.
4. Resolve date conflicts from title/description/comments; comments are checked only where they can materially resolve an ambiguity.
5. Compare all candidate IDs with the master CSV before proposing additions.

## Completion criteria
Do not call a channel/month complete until its full Videos tab has been enumerated, metadata failures have been resolved or explicitly listed, and every Punch-relevant candidate has a date decision. This document does not claim the collection has run or that any new archive row has been verified.
