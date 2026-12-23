---
name: product-demo-video
description: Turn real product screenshots into animated demo videos: device frames, synthetic cursor with click ripple, zoom to region, feature captions, screen transitions. Use for app/site demos and launch clips.
---

# Product Demo Video

Adapted in own words from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills), merged with this repo's measured motion grammar. Credit the source; never copy a reference's brand, footage or copy.

**Reference research, mandatory, first actions:** before any code, research beautiful reference videos/sites for this subject and format (official subject material plus 2-3 best-in-category when available), watch/view them whole, extract frames/contact sheets, list what is taken and what is not copied, and show that proof to the person. No visible proof means it did not happen; opening only what the user sent does not count. If offline, say so plainly and use archived examples, never claim viewing that did not occur.

## Why screenshots beat recordings
A screen recording drags real time, hesitation and compression artifacts. Real screenshots choreographed in code give exact timing, clean zooms and repeatable renders. Real UI only: capture the actual product (live browser/Playwright, press kit, or user recording, in that order). A redrawn schematic is a labeled deviation, never passed off as real UI.

## Demo loop
Hook with the outcome first, then feature beats: cursor travels, clicks, UI responds, number/result changes, caption names the benefit in about six words. One feature per beat, 2-4s each, overlap exit/entrance 200-500ms, camera travels between UI rooms instead of hard cuts.

## Cursor actor
Cursor is an actor, not a pointer decoration: eased travel with slight arc, anticipation pause, press scale, click ripple at the exact target, UI state change lands on the click frame and the sound hit. Cursor that only points is dead. Hide cursor during pure type beats.

## Zoom to region
Ken Burns for UI: scale toward the region that matters, keep target inside safe area, ease with spring, never zoom so far text pixelates; capture screenshots at 2x. Callouts annotate beside the target with a connector, never covering it.

## Frames and transitions
Device frame only when it adds context; full-bleed UI usually reads bigger. Screen-to-screen: morph container, slide with parallax, or match-cut on a surviving element (pill, logo, number). Facts traced to the real product: prices, counts and claims sourced or omitted, never invented.

## Gates, blocking
Stills with shipped screenshots inspected: cursor target exact, ripple on click frame, captions legible at phone size, no clipped UI, safe areas clear. Near-static under 5%, loudness about -14 LUFS measured, duration exact. Fake UI, invented numbers or alpha-only transitions block delivery.

## Bans
Screen recording with no choreography, cursor teleporting, zoom blur, feature list read as walls of text, stock mockups with fake data presented as the product.

Reference catalog first: grep `product-demo` in this repo's `references/` (`by-subject.md`, `sources.md`, `archived.md`) before researching; view/watch the fitting references whole, one style anchor, list take / do-not-copy, and propose a catalog entry on a miss. Catalog links are pointers, never proof of viewing and never assets to copy.
