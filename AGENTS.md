# Agent instructions for Punch Days

## Anti-AI-slop quality gate

This repository includes the MIT-licensed `muris11/anti-ai-slop` Agent Skills suite under `.codex/skills/` (upstream v2.1.0). For any UI, UX, visual design, copy, or frontend code task:

1. Read and apply `.codex/skills/antislop/SKILL.md` first.
2. Load relevant focused skills: `antislop-ui`, `antislop-layout`, `antislop-layoutmobile`, `antislop-mobile`, `antislop-imagery`, `antislop-human`, `antislop-nav`, `antislop-authenticity`, and `antislop-designsystem`. Use `antislop-master` for a full audit.
3. Read `DESIGN.md` before changing the website. It defines the product-specific visual direction; do not substitute a generic template.
4. State whether the work is DURING-build or AFTER-audit internally and follow the skill's corresponding workflow. For this ongoing redesign, use DURING.
5. Do not claim a skill was applied unless its instructions were actually read and used.
6. Before delivery, run the skill's delivery gate and report concrete checks, failures, and remaining limitations. Do not invent test results or screenshot validation.

Project-specific requirements in this repository take precedence over generic skill suggestions where they preserve user intent or factual integrity.

<!-- antislop:start -->
## anti-ai-slop (upstream v2.1.0, MIT)

For every UI, UX, visual design, copy, or frontend code task, apply the core filter and read `DESIGN.md` first. The suite is vendored under `.codex/skills/`.

Load relevant skill files:
- Core filter: `.codex/skills/antislop/SKILL.md`
- Full taxonomy and audit: `.codex/skills/antislop-master/SKILL.md`
- UI / visual: `.codex/skills/antislop-ui/SKILL.md`
- Layout / composition: `.codex/skills/antislop-layout/SKILL.md`
- Mobile responsive: `.codex/skills/antislop-layoutmobile/SKILL.md`
- Mobile / native: `.codex/skills/antislop-mobile/SKILL.md`
- Imagery: `.codex/skills/antislop-imagery/SKILL.md`
- Accessibility / contrast: `.codex/skills/antislop-human/SKILL.md`
- Navigation / footer: `.codex/skills/antislop-nav/SKILL.md`
- Authenticity / evidence: `.codex/skills/antislop-authenticity/SKILL.md`
- Design tokens: `.codex/skills/antislop-designsystem/SKILL.md`
- Copy: `.codex/skills/antislop-copywriting/SKILL.md`
- Data displays: `.codex/skills/antislop-dashboard/SKILL.md`
- Forms and states: `.codex/skills/antislop-forms/SKILL.md`
- Motion: `.codex/skills/antislop-motion/SKILL.md`
- Code comments: `.codex/skills/antislop-code/SKILL.md`
- Load all focused skills: `.codex/skills/slop/SKILL.md`

At the start of each design session, ask whether the user wants DURING mode (apply the filter while designing and coding) or AFTER mode (audit first, report findings, wait for approval before fixes). Do not start UI work until the mode is clear. Finish with the Delivery Gate. Do not claim visual/browser tests unless actually run. Preserve factual integrity and the project-specific requirements in `DESIGN.md`.
<!-- antislop:end -->
