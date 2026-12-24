---
name: lower-thirds
description: "Make animated lower thirds and broadcast overlays with transparent background: name straps, corner bugs, stream overlays as WebM alpha or ProRes 4444. Use for OBS, streams and video editors. Auto-trigger PT/EN: lower third, overlay, OBS, stream, tarja de nome."
---

# Lower Thirds

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

Adapted in own words from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills), merged with this repo's measured motion grammar. Credit the source; never copy a reference's brand, footage or copy.

**Reference research, mandatory, first actions:** before any code, research beautiful reference videos/sites for this subject and format (official subject material plus 2-3 best-in-category when available), watch/view them whole, extract frames/contact sheets, list what is taken and what is not copied, and show that proof to the person. No visible proof means it did not happen; opening only what the user sent does not count. If offline, say so plainly and use archived examples, never claim viewing that did not occur.

## Brief
Words exactly as they should read: names, roles, show, handle. Keep user spelling; never invent a title or surname. Each person/item is one card entry, same design, rendered to its own file. Destination decides format: OBS/stream WebM alpha; web WebM plus Safari HEVC copy; Premiere/Resolve/Final Cut ProRes 4444 .mov; editor without alpha gets MP4 on green for chroma key. Not said: WebM and .mov. Defaults: 1920x1080 30fps, about 8s, lower left, silent; list defaults chosen at delivery.

## Design for unknown footage
- Legible over any footage: text on its own backing panel/bar/band or heavy shadow. Thin light text straight on picture disappears on bright shots.
- Title-safe: every pixel at least 5% from edges; lower third in bottom third, corner bug in corner, middle stays empty for speaker.
- Small: name roughly 50-80px tall at 1080p, role about half. A strap covers a few percent of frame.
- Still while read: motion in build-in/out, hold still or one slow sheen at most. Starts and ends empty so clip never pops in edit.
- Words never cut: fit long names by shrinking to box, size wipes to widest reveal, check longest card. Fonts loaded explicitly with weights used; digits need lining numerals, check stills.

## Check and render
Check fonts, transparency, empty first/last frame, title-safe, timing. Stills of hold over checkerboard, dark and light footage: every word reads on both. Build-in/out sheets frame by frame: nothing jumps, no text outside revealed panel, none cut mid-hold. Verify alpha by decoding a hold frame; H.264 has no alpha, refuse MP4 without green ground. Hand over files, editable page, and two-line usage note for their tool.

## Gates, blocking
Unreadable over light or dark footage, text cut by wipe, non-empty first/last frame, missing alpha, or invented title blocks delivery.

## Bans
Generic news template look unrelated to the show, covering the speaker, moving hold that pulls the eye, fallback fonts.

## Harness and test corrections

- Harness: motion-design is the general rendered-film harness (deterministic `seek(t)`, timing chart, contact sheet, measured gates, two-pass loudnorm, near-static method); this skill leads the subject rules and inherits those gates. If motion-design is not loaded, apply the gates named here and say so.
- Catalog location: `references/` beside this SKILL.md when installed (the installer copies it into every skill), else the repo-root `references/`, else fetch `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say the catalog was not checked and do web research; never claim a catalog check that did not happen.
- Research proportionality: tiny fix, copy tweak, or one component inside an existing system = existing DESIGN.md/brand kit plus 1 viewed reference and a one-line proof; standard page/film = 2-3 references viewed whole; flagship/new identity = 3+ watched whole with grammar. Never zero research for a new visual identity, and never a 19-video corpus for a button. Tier is named in the proof; shrinking the tier to skip work on a big job is a failed run.
- Screenshot plan B, in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt. All four failing on a standard/flagship job keeps the stop-and-report block; only the small-task tier below may proceed, with the deviation named in the proof.
- Labeled demo exception to the real-material block: only when the person asks for a demo/mock/concept, or no real material exists yet, invented data/screens may be used if labeled beside the demo itself in readable type (example data, scripted demo, concept), never presented as real product, users, or results, and swapped for real material before publishing as real. Unlabeled invented material still blocks.
- Near-static under 5% by motion-design's reproducible method (10 fps, grayscale 320px, MAD < 0.35), count/total reported; loudness two-pass loudnorm to -14 LUFS measured on the final file where the piece has audio.
