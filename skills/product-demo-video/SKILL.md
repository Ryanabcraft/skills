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
Hook with the outcome first, then feature beats: cursor travels, clicks, UI responds, number/result changes, caption names the benefit in about six words. One feature per beat, 2-4s each, overlap exit/entrance 200-500ms, camera travels between UI rooms instead of hard cuts. Storyboard/timing chart first, before rendering: every beat's start/end, plus any intentional hold or end card declared up front with its seconds budget and reason (e.g. `hold: end-card 13.5-15.0s, 1.5s, CTA read`). A hold declared only after measuring does not count.

## Cursor actor
Cursor is an actor, not a pointer decoration: eased travel with slight arc (0.6-1.0s across a screen, 0.3-0.5s for a short hop), anticipation pause 120-200ms, press scale over 80-120ms, click ripple 350-500ms at the exact target, UI state change lands on the click frame and the sound hit. Cursor that only points is dead. Hide cursor during pure type beats.

## Zoom to region
Ken Burns for UI: scale toward the region that matters over 0.8-1.2s to 1.4-1.8x (2x hard ceiling, and only from a 2x capture), hold the zoomed beat 0.8-1.5s, ease with spring, keep target inside safe area, never zoom so far text pixelates; capture screenshots at 2x. Callouts annotate beside the target with a connector, never covering it.

## Frames and transitions
Device frame only when it adds context; full-bleed UI usually reads bigger. Screen-to-screen: morph container, slide with parallax, or match-cut on a surviving element (pill, logo, number). Facts traced to the real product: prices, counts and claims sourced or omitted, never invented.

## Execution numbers
- Small tier (one feature, social cut, <=15s): 720x1280 vertical or 1280x720 landscape, 30fps. Standard tier (launch/multi-feature): 1080x1920 or 1920x1080, 30fps default; 60fps only when cursor/zoom smoothness is the point and the platform keeps it. Square 1080x1080 when the placement demands it. Capture source screenshots at 2x the output size either way.
- Frame count is math, not a guess: `frames = duration_s * fps` (15s at 30fps = 450 frames, indexed 0-449, frame f shows t = f/fps). Render exactly that many; a short or padded count is a duration defect.
- Deterministic render, never wall-clock recording: expose `window.seek(t)` that sets every animated value from t alone, then step it frame by frame. Playwright pattern per frame: `await page.evaluate(t => window.seek(t), f / FPS)` then `await page.screenshot({ path: frames/NNNN.png })`. Assemble:
  ```bash
  FPS=30; DUR=15; FRAMES=$((FPS * DUR))   # 450; renderer writes frames/0000.png .. frames/0449.png via seek(f/FPS)
  ffmpeg -framerate "$FPS" -i frames/%04d.png -c:v libx264 -pix_fmt yuv420p -r "$FPS" -t "$DUR" out.mp4
  ```
- Audio, when present: two-pass loudnorm to -14 LUFS integrated (social default; platform/user target overrides), true peak <= -1 dBTP, measured on the final file. No audio track = loudness N/A, stated, not a failure.

## Gates, blocking
Stills with shipped screenshots inspected: cursor target exact, ripple on click frame, captions legible at phone size, no clipped UI, safe areas clear. Near-static gate: measure total near-static, then split it into pre-declared hold/end-card time (storyboard budget, capped at 2.0s and 15% of duration unless the user/platform spec declares longer) and undeclared dead time; report all three numbers. Undeclared near-static must be under 5% of the non-hold duration, and no single undeclared near-static run over 0.8s; declared hold time is exempt from the percentage but still inspected as a still (legible CTA/logo, no frozen mid-action frame), and fake micro-motion added only to game the gate fails. Loudness at target measured where audio exists, duration exact (frames = duration x fps). Fake UI, invented numbers or alpha-only transitions block delivery.

## Bans
Screen recording with no choreography, cursor teleporting, zoom blur, feature list read as walls of text, stock mockups with fake data presented as the product.

Reference catalog first: grep `product-demo` in this repo's `references/` (`by-subject.md`, `sources.md`, `archived.md`) before researching; view/watch the fitting references whole, one style anchor, list take / do-not-copy, and propose a catalog entry on a miss. Catalog links are pointers, never proof of viewing and never assets to copy.

## Harness and test corrections

- Harness: motion-design is the general rendered-film harness (deterministic `seek(t)`, timing chart, contact sheet, measured gates, two-pass loudnorm, near-static method); this skill leads the subject rules and inherits those gates. If motion-design is not loaded, apply the gates named here and say so.
- Catalog location: `references/` beside this SKILL.md when installed (the installer copies it into every skill), else the repo-root `references/`, else fetch `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say the catalog was not checked and do web research; never claim a catalog check that did not happen.
- Research proportionality: tiny fix, copy tweak, or one component inside an existing system = existing DESIGN.md/brand kit plus 1 viewed reference and a one-line proof; standard page/film = 2-3 references viewed whole; flagship/new identity = 3+ watched whole with grammar. Never zero research for a new visual identity, and never a 19-video corpus for a button. Tier is named in the proof; shrinking the tier to skip work on a big job is a failed run.
- Screenshot plan B, in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt. All four failing on a standard/flagship job keeps the stop-and-report block; only the small-task tier below may proceed, with the deviation named in the proof.
- Labeled demo exception to the real-material block: only when the person asks for a demo/mock/concept, or no real material exists yet, invented data/screens may be used if labeled beside the demo itself in readable type (example data, scripted demo, concept), never presented as real product, users, or results, and swapped for real material before publishing as real. Unlabeled invented material still blocks.
- Near-static by motion-design's reproducible method (10 fps, grayscale 320px, MAD < 0.35): report total, pre-declared hold/end-card overlap, and undeclared remainder as count/total each; the under-5% gate and the 0.8s single-run cap apply to the undeclared remainder over non-hold duration only, never to a storyboard-declared hold within its budget. Loudness two-pass loudnorm to -14 LUFS, true peak <= -1 dBTP, measured on the final file where the piece has audio.

- Illustration quality gate: one illustration style system per piece, subject-specific, checked at final size. Blob/corporate-flat illustration is a valid style when chosen deliberately and executed cleanly; mixed styles without intent, broken anatomy/hands, or AI mush at final size fails. If illustration cannot meet the reference bar, use real photo, type, or a clean diagram instead; a weak illustration is worse than none.
