# Agent instructions — Punch Days

## Mission and collaboration

Punch Days is an ongoing, evidence-led archive and website. Work collaboratively with the project owner and other agents; this is **not a handover**. The current ChatGPT project lead remains an active researcher, implementer, reviewer, and coordinator. Do not describe another agent as the new owner or assume responsibility has been transferred.

Before starting, read `README.md`, `DESIGN.md`, `archive/README.md`, and the relevant section of `archive/research/VIDEO_DISCOVERY_AND_CSV_PROTOCOL.md`. The canonical dataset is `archive/PUNCH_DAYS_VIDEO_INDEX.csv`; all reports must derive from it.

## Shared-work safety

- Work on a clearly scoped task. Tell the coordinator which files you intend to edit before editing them.
- Do not have two agents edit the same file at the same time. Assign exclusive file ownership for the duration of a task.
- Prefer a separate branch/PR for independent agent work. Do not push competing changes directly to `main`.
- Before every edit, fetch the latest file and its current SHA. Never overwrite a newer version with a stale copy.
- The primary CSV, daily reports, monthly report, and website data loader are coordinated files. Only the designated data integrator should merge changes to these files.
- Research agents should return candidate records and evidence in a separate task note or clearly scoped file. Do not independently rewrite the main CSV or aggregate reports.
- If another agent changes a file you need, stop and coordinate; do not force-push, revert, or silently overwrite.
- Make small, reviewable commits with factual commit messages. Report commit hashes and exact changed paths.

## Research integrity

- Search in Japanese and English. Inspect the full title, full description, upload/publication date, thumbnail when accessible, channel identity, and the actual video subject.
- Include Shorts, long-form videos, and relevant livestream recordings. Do not impose a duration cutoff; give longer original recordings appropriate prominence in presentation.
- Prefer original visitor footage and official zoo/keeper material. Exclude news/media publishers and repost/compilation channels from the original-footage calendar, but use them as leads to locate credited original creators.
- Never invent video IDs, titles, dates, creators, view counts, channel URLs, filming claims, or evidence.
- Keep filming date and upload date separate. Do not assign a filming date from a title alone when it could be a re-edit, re-upload, compilation, episode label, or ambiguous date. `再編集` means re-edited, not re-uploaded. Corroborate ambiguous dates with source descriptions, creator statements, contemporaneous posts, or footage-specific evidence.
- If evidence conflicts, mark for review. If a video spans multiple dates or only identifies a month, do not force it into one calendar day.
- Never claim a thumbnail or description was inspected unless it was actually accessible and reviewed.
- Do not download or re-host YouTube videos. Keep links to originals.
- An empty date means no verified eligible video is currently indexed, not that nobody filmed.

## CSV and report rules

- Preserve the exact 13-column schema in `archive/PUNCH_DAYS_VIDEO_INDEX.csv`.
- Use a quote-aware CSV parser. Never split CSV rows naively on commas.
- One row per unique YouTube video ID. Check duplicates before import.
- Keep `archive_date` as the calendar placement date and `upload_date` as the publication date.
- Only `eligibility_status=included` records with a valid exact date appear publicly.
- After a CSV change, the data integrator must regenerate `DAILY_COVERAGE_AUDIT.csv`, `DAILY_VIDEO_COUNTS_2025-07-26_to_2026-12-11.csv`, and `MONTHLY_VIDEO_COUNTS_2025-07_to_2026-12.csv` from the canonical CSV, preserve search-status notes, validate totals, and bump the cache key in `index.html`.
- Read `archive/README.md` for the current snapshot and exact integrity checks. Do not hardcode counts in code or documentation when they can be computed from the CSV.

## Website and design work

- The ongoing visual workflow is **DURING mode**: apply the anti-AI-slop filter while designing and coding. Do not stop to ask the user to choose DURING or AFTER.
- Read `DESIGN.md` before any UI/UX/frontend change.
- Read `.codex/skills/antislop/SKILL.md` first, then load relevant focused skills from `.codex/skills/` (UI, layout, mobile, imagery, accessibility, navigation, authenticity, design system, copy). Use the master skill for a full audit.
- Keep the product a quiet, human-edited natural-history archive, not a generic SaaS dashboard. Use real source-backed imagery only; preserve Japanese titles; prioritize mobile readability, calendar usability, accessibility, and honest empty/loading/error states.
- Do not claim browser tests, responsive screenshots, accessibility audits, or visual checks unless actually performed. Report actual checks and limitations.

## Tooling and operational constraints

- Do not use GitHub Actions for builds, research, or validation unless the project owner explicitly confirms the quota is available. The project's Actions quota has been exhausted.
- Do not introduce a dependency on paid services or require the owner to run CLI commands for routine work when the connected repository tools can do the job.
- Keep the static GitHub Pages deployment model unless the owner explicitly changes it.
- Do not add tracking, fake counters, fabricated testimonials, or unsupported claims.

## Completion report

For each task, report only:
1. What changed (paths and commit SHA).
2. What was verified (specific checks actually run).
3. What remains unresolved (specific blockers).
4. Next concrete task.

Do not pad the report with generic process narration. Do not claim completion of a whole creator catalogue or archive period after a partial search.


## Source independence — mandatory
- Do not use, link to, reproduce, credit, or imply any affiliation with `thankyou-punch.pages.dev` or the project branded “Thank You, Punch”. The Punch Days project is independent and must use only independently verified, permission-cleared source material.
- Do not add a “Shared by the community” section or import photos/content from that site.
