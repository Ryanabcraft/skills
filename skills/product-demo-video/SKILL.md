---
name: product-demo-video
description: "Turn real product screenshots into animated demo videos: device frames, synthetic cursor with click ripple, zoom to region, feature captions, screen transitions. Use for app/site demos and launch clips. Auto-trigger PT/EN: demo, vídeo do produto, vídeo do site, lançamento, product demo."
---

# Product Demo Video

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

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
Stills with shipped screenshots inspected: cursor target exact, ripple on click frame, captions legible at phone size, no clipped UI, safe areas clear. Near-static under 5%, loudness at the platform/user target (about -14 LUFS default for social feeds) measured, duration exact. Fake UI, invented numbers or alpha-only transitions block delivery.

## Bans
Screen recording with no choreography, cursor teleporting, zoom blur, feature list read as walls of text, stock mockups with fake data presented as the product.

Reference catalog first: grep `product-demo` in this repo's `references/` (`by-subject.md`, `sources.md`, `archived.md`) before researching; view/watch the fitting references whole, one style anchor, list take / do-not-copy, and propose a catalog entry on a miss. Catalog links are pointers, never proof of viewing and never assets to copy.

## Harness and test corrections

- Harness: motion-design is the general rendered-film harness (deterministic `seek(t)`, timing chart, contact sheet, measured gates, two-pass loudnorm, near-static method); this skill leads the subject rules and inherits those gates. If motion-design is not loaded, apply the gates named here and say so.
- Catalog location: `references/` beside this SKILL.md when installed (the installer copies it into every skill), else the repo-root `references/`, else fetch `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say the catalog was not checked and do web research; never claim a catalog check that did not happen.
- Research proportionality: tiny fix, copy tweak, or one component inside an existing system = existing DESIGN.md/brand kit plus 1 viewed reference and a one-line proof; standard page/film = 2-3 references viewed whole; flagship/new identity = 3+ watched whole with grammar. Never zero research for a new visual identity, and never a 19-video corpus for a button. Tier is named in the proof; shrinking the tier to skip work on a big job is a failed run.
- Screenshot plan B, in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt. All four failing on a standard/flagship job keeps the stop-and-report block; only the small-task tier below may proceed, with the deviation named in the proof.
- Labeled demo exception to the real-material block: only when the person asks for a demo/mock/concept, or no real material exists yet, invented data/screens may be used if labeled beside the demo itself in readable type (example data, scripted demo, concept), never presented as real product, users, or results, and swapped for real material before publishing as real. Unlabeled invented material still blocks.
- Near-static under 5% by motion-design's reproducible method (10 fps, grayscale 320px, MAD < 0.35), count/total reported; loudness two-pass loudnorm to -14 LUFS measured on the final file where the piece has audio.

- Illustration quality gate: one illustration style system per piece, subject-specific, checked at final size. Blob/corporate-flat illustration is a valid style when chosen deliberately and executed cleanly; mixed styles without intent, broken anatomy/hands, or AI mush at final size fails. If illustration cannot meet the reference bar, use real photo, type, or a clean diagram instead; a weak illustration is worse than none.
