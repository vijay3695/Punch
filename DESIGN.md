# Punch Days — Design Direction

## Product
Punch Days is a public, evidence-led visual archive of Punch-kun's recorded life and the people who filmed and shared moments. It is not a SaaS dashboard, a news portal, or a generic fan landing page.

## Design Read
- **Identity:** an independent natural-history archive of Punch-kun, combining dated original footage and keeper records.
- **Personality:** observant, affectionate, calm, documentary rather than promotional.
- **ENERGY:** 2/5. Quiet confidence; real photographs carry the emotional weight.
- **RHYTHM:** 3/5. The early-life story, archive controls, calendar, and video feed each need a distinct composition because they serve different reading tasks.
- **MOTION:** 1/5. Motion is limited to useful hover feedback and smooth navigation; reduced-motion preferences are respected.
- **Identity motif:** a restrained field-note treatment for dates and source details, paired with an editorial serif for story headings. The calendar remains the central navigation device.

## Design thesis
**A quiet, human-edited natural-history archive.** The interface should feel closer to a small museum's photographic journal or a carefully typeset field notebook than a template-driven startup website.

## Audience and priorities
- Visitors arrive to find a particular day, creator, or video quickly.
- Many browse on narrow Android phone screens.
- Japanese titles must remain readable without forced character-by-character wrapping.
- The calendar is the archive's primary navigation, not a decorative widget.
- The earliest baby footage and the February 2026 viral period both matter. Never hide the early timeline merely because fewer indexed uploads are currently available.

## Visual language
- Use a Punch-kun-inspired warm palette: deep chestnut brown for identity and navigation, soft cream/ivory for the reading surface, muted cinnamon/russet for selection, and a small amount of warm peach for date markers. The colors should echo the real macaque’s warm brown coat and peach-toned face without turning the interface into a bright orange theme.
- Maintain strong contrast. Muted text must still be readable on mobile.
- Use a display serif selectively for editorial headings and a highly legible system sans for controls, metadata, and Japanese text.
- Keep borders, shadows, radii, badges, and decorative icons restrained. Avoid stacking multiple decorative treatments on the same element.
- Use real Punch photographs and YouTube thumbnails only when their source is known. Never fabricate a Punch image, image credit, creator, or engagement metric.
- No purple/blue gradient, glassmorphism, fake counters, generic feature-card grids, oversized pill UI, stock illustrations, or hype copy unless a specific product reason justifies a deliberate exception.

## Information architecture
1. Identity and concise purpose.
2. Early-life context and official retrospective material, with filming date distinguished from upload date.
4. Find a moment: date/calendar, creator filter, title search, and clear filter state.
5. Video results grouped by creator and date, sorted by views only when a verified view snapshot exists.
6. Credits, source notes, methodology, and limitations.

## Archive integrity
- Calendar begins July 26, 2025 (birth date) and runs through December 11, 2026, with dates represented even when no verified upload is indexed.
- A date with no indexed video must say that no verified upload is currently indexed; it must not imply that no one filmed that day.
- Keep footage/filming date separate from YouTube upload date.
- Never invent daily coverage, dates, views, creators, channel URLs, credits, or photo permissions.
- December 8, 2026 is the last day Punch was in the enclosure. Later uploads can show earlier footage or official backstage material; inspect the evidence.
- Exclude news channels from the public creator list.
- Preserve exact Japanese video titles and avoid vertical wrapping.

## Interaction and responsive behavior
- Mobile is a first-class layout, not a shrunken desktop layout.
- At phone widths, stack the feed and calendar; video cards must keep a readable text column beside or below the thumbnail.
- Use stable thumbnail aspect ratios, lazy loading, visible focus, semantic buttons/links, keyboard navigation, and reduced-motion support.
- Calendar dates need clear selected, today (if applicable), has-video, and milestone states. Do not use a single color as the only distinction.
- Empty, loading, error, and no-results states must be intentional and useful.
- Controls must do what their labels promise. No dead buttons or decorative controls pretending to be interactive.

## Quality bar
- Each visual choice must have a product-specific reason.
- Prefer fewer, better-defined sections over repeated card grids.
- Test at 360px, 390px, 768px, and desktop widths.
- Check Japanese title wrapping, calendar overflow, gallery loading, contrast, focus visibility, empty states, and real link destinations.
- Do not claim browser testing or visual verification unless it was actually performed.


## Source independence
- Punch Days is not affiliated with the third-party fan gallery mentioned in earlier project notes.
- Do not link, credit, embed, reproduce, or use content from that gallery.
- Use only independently verified, permitted sources and materials supplied directly by the project owner. Record provenance for every visual reference.


## Source independence
Punch Days is an independent project. Do not use, link to, reproduce, credit, or imply affiliation with the separate `thankyou-punch.pages.dev` project. Do not include its photos or user-submitted content.
