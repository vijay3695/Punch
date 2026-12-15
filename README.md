# Punch Days

A static, evidence-led day-by-day archive of public videos featuring Punch-kun. The site is designed as a quiet natural-history journal: browse by filming date, creator, or title while preserving the original YouTube upload date and linking to the source video.

**Live project:** https://github.com/vijay3695/Punch  
**Website entry point:** [`index.html`](index.html)  
**Current archive snapshot:** see [`archive/README.md`](archive/README.md).

## Start here (agents and contributors)

1. Read [`AGENTS.md`](AGENTS.md) for collaboration, safety, and task rules.
2. Read [`DESIGN.md`](DESIGN.md) before any website or visual change.
3. Read [`archive/README.md`](archive/README.md) for the current dataset snapshot and source-of-truth rules.
4. For video research or CSV work, follow [`archive/research/VIDEO_DISCOVERY_AND_CSV_PROTOCOL.md`](archive/research/VIDEO_DISCOVERY_AND_CSV_PROTOCOL.md).

This is an active collaborative project, not a handover. The project owner, ChatGPT project lead, and additional agents may work in parallel on clearly separated tasks. Coordinate file ownership before editing shared files.

## Repository map

| Path | Purpose |
|---|---|
| `index.html` | Static responsive website, calendar, search, creator filter, video feed |
| `assets/` | Site identity and image assets |
| `archive/PUNCH_DAYS_VIDEO_INDEX.csv` | Canonical video-level index; one row per YouTube ID |
| `archive/README.md` | Current archive counts, date rules, data integrity checks |
| `archive/research/CREATOR_DIRECTORY.csv` | Creator leads and catalogue-review state |
| `archive/research/CREATOR_REVIEW_2026-12-15.md` | Creator-by-creator findings and pending leads |
| `archive/research/DAILY_COVERAGE_AUDIT.csv` | Date coverage and search-state tracker |
| `archive/research/DAILY_VIDEO_COUNTS_2025-07-26_to_2026-12-11.csv` | Derived daily count export |
| `archive/research/MONTHLY_VIDEO_COUNTS_2025-07_to_2026-12.csv` | Derived monthly count export |
| `archive/research/VIDEO_DISCOVERY_AND_CSV_PROTOCOL.md` | Research, date verification, eligibility, and import procedure |
| `model/` | Punch growth/anatomy and 3D reference notes |
| `references/` | Source photographs and reference videos; see its README |
| `.codex/skills/` | Vendored anti-AI-slop agent skill suite |
| `tools/yt-dlp/` | Metadata-only public YouTube channel collector; does not download media |

## Archive principles

- Archive window: July 26, 2025 to December 11, 2026.
- Punch's last enclosure day is December 8, 2026; later uploads may contain older footage or other material and must be assessed on evidence.
- Include Shorts, long videos, and relevant livestream recordings. No arbitrary duration cutoff.
- Multiple videos and multiple creators can appear on the same day.
- Keep filming date and upload date distinct. Do not backdate from ambiguous titles or fill gaps by guessing.
- Exclude news publishers and unverified reposts from public entries; use them as leads to original creators.
- Never download or re-host YouTube videos. Link to originals.
- A date with no eligible indexed video is not proof that no recording exists.

## Collaboration and operational constraints

- No GitHub Actions unless the owner explicitly confirms the quota is available.
- Avoid simultaneous edits to the CSV, derived reports, and website data loader. One designated integrator owns those coordinated changes.
- Research agents should submit candidate IDs with exact title, channel, upload date, evidence, source links, and unresolved questions; do not directly overwrite the canonical CSV.
- UI work uses anti-AI-slop **DURING mode**. See `AGENTS.md`.
- Keep changes small, verifiable, and documented. Never claim a test or source inspection that was not actually performed.
