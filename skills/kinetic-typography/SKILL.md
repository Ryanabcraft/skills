---
name: kinetic-typography
description: Animate text as the hero: word/character/line staggers, mask reveals, variable-font weight, text on a path, lyric and title cards. Use when typography carries the video or page.
---

# Kinetic Typography

Adapted in own words from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills), merged with this repo's measured motion grammar. Credit the source; never copy a reference's brand, footage or copy.

**Reference research, mandatory, first actions:** before any code, research beautiful reference videos/sites for this subject and format (official subject material plus 2-3 best-in-category when available), watch/view them whole, extract frames/contact sheets, list what is taken and what is not copied, and show that proof to the person. No visible proof means it did not happen; opening only what the user sent does not count. If offline, say so plainly and use archived examples, never claim viewing that did not occur.

## Static type first
Get the still frame right before motion: hierarchy, scale floors legible at phone size, one accent word in the accent color, generous empty space around small type or giant type cropped by the frame edge. If the still is weak, motion will not save it.

## Split granularity
Choose per meaning: character for hero words (stagger about 45ms), word for sentences at speaking pace (140ms, 80-250ms; with voiceover text lands 200-400ms before the spoken word finishes), line for editorial blocks. Split must preserve accessibility: aria-label with full text, split spans aria-hidden.

## Reveal techniques
- Mask reveal: line rises inside an overflow-hidden mask, blur 8-16px resolving, scale from 0.94 or giant blurred shrinking to rest, rotation 2-6 degrees settling. Alpha-only fade is banned as the sole transition.
- Word swap: outgoing and incoming overlap 200-500ms, anchor word survives across scenes when possible.
- Variable font: animate weight/width axes for emphasis instead of color alone; check the font actually has the axis.
- Text on a path: SVG textPath, animate startOffset as pure function of time; keep baseline readable, never decorative illegibility.
- Ghost word: oversized outlined/faint word behind hero type fills white/minimal stages.

## Timing
Entrance about 450ms, exit about 320ms, springs closed-form, no linear robotic easing outside tickers. Holds drift slightly; near-static frames under 5%. Beat-sync: word arrival is the sound hit, within 50ms.

## Gates, blocking
Stills at start/mid/end inspected: no clipped descenders in masks, no overflow at 360px, contrast holds in both themes for web, proofread hero text character by character. For video: duration exact, loudness about -14 LUFS measured. Alpha-only, dead hold, or illegible phone type blocks delivery.

## Bans
Same entrance for every element, bounce on serious type, glow, gradient text by default, splitting that breaks screen readers, invented quotes or numbers.

Reference catalog first: grep `kinetic` in this repo's `references/` (`by-subject.md`, `sources.md`, `archived.md`) before researching; view/watch the fitting references whole, one style anchor, list take / do-not-copy, and propose a catalog entry on a miss. Catalog links are pointers, never proof of viewing and never assets to copy.
