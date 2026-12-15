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
