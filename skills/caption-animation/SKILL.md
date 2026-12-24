---
name: caption-animation
description: "Animate captions word by word: karaoke pop, active-word highlight, safe-area placement, burn-in or sidecar SRT/VTT. Use for Reels, TikTok, Shorts and narrated video. Auto-trigger PT/EN: legenda animada, karaokê, palavra por palavra, caption, subtitles."
---

# Caption Animation

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

Adapted in own words from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills), merged with this repo's measured motion grammar. Credit the source; never copy a reference's brand, footage or copy.

**Reference research, mandatory, first actions:** before any code, research beautiful reference videos/sites for this subject and format (official subject material plus 2-3 best-in-category when available), watch/view them whole, extract frames/contact sheets, list what is taken and what is not copied, and show that proof to the person. No visible proof means it did not happen; opening only what the user sent does not count. If offline, say so plainly and use archived examples, never claim viewing that did not occur.

## Pipeline
Transcript with word timings first (forced alignment or TTS word timestamps), then pages, then animation as pure function of frame/time. Two non-negotiables: highlighted word at frame f is the word whose interval contains f/fps, no drift; captions never cover the subject's face or the platform UI.

## Pages, not walls
Group words into pages of about 3-7 words, one page on screen, pop per word or active-word highlight in accent color. Page changes on phrase boundaries, not mid-phrase. Reading pace sets page duration; a page that flashes past unread fails.

## Type and safe area, 9:16 1080x1920
Bold sans, large enough at phone size, stroke plus shadow or backing so it holds over any footage. Center band placement: clear of top about 12%, bottom 20-35% (caption/CTA/audio UI) and right action rail. Hook and key subject inside center safe box for short-form.

## Sync
With voiceover, caption word lands with or just before spoken word; check sampled active-word frames against transcript intervals. Short-form retention: hook line is on-screen text in first second, strongest visual already up, pattern interrupt every few seconds, loop seam composition matches first frame when looping.

## Burn-in vs sidecar
Burn-in when platform/feed needs it or style is the point; sidecar SRT/VTT when accessibility, translation or platform captions matter; both when unsure. Sidecar timings generated from same word data, never retyped.

## Gates, blocking
Stills at start, sampled active-word frame, end, with shipped transcript/audio: highlight correct, legible, no clipping, safe area clear. Drift, wall of text, or caption over face/UI blocks delivery.

## Bans
Auto-captions shipped unchecked, tiny type, karaoke color chaos, captions covering CTA, invented transcript words.

Editor-box variant: active word inside a selection box with handles, future words dimmed, spoken words full strength, 2-4 words per pill above the platform safe area; it signals edited-by-code and must pass the same legibility/safe-area gates, never decoration over face or CTA. Credit adapted: @design.by.kawakami (video, 2026). Reference catalog: grep `caption` in this repo's `references/` first.

## Harness and test corrections

- Harness: motion-design is the general rendered-film harness (deterministic `seek(t)`, timing chart, contact sheet, measured gates, two-pass loudnorm, near-static method); this skill leads the subject rules and inherits those gates. If motion-design is not loaded, apply the gates named here and say so.
- Catalog location: `references/` beside this SKILL.md when installed (the installer copies it into every skill), else the repo-root `references/`, else fetch `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say the catalog was not checked and do web research; never claim a catalog check that did not happen.
- Research proportionality: tiny fix, copy tweak, or one component inside an existing system = existing DESIGN.md/brand kit plus 1 viewed reference and a one-line proof; standard page/film = 2-3 references viewed whole; flagship/new identity = 3+ watched whole with grammar. Never zero research for a new visual identity, and never a 19-video corpus for a button. Tier is named in the proof; shrinking the tier to skip work on a big job is a failed run.
- Screenshot plan B, in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt. All four failing on a standard/flagship job keeps the stop-and-report block; only the small-task tier below may proceed, with the deviation named in the proof.
- Labeled demo exception to the real-material block: only when the person asks for a demo/mock/concept, or no real material exists yet, invented data/screens may be used if labeled beside the demo itself in readable type (example data, scripted demo, concept), never presented as real product, users, or results, and swapped for real material before publishing as real. Unlabeled invented material still blocks.
- Near-static under 5% by motion-design's reproducible method (10 fps, grayscale 320px, MAD < 0.35), count/total reported; loudness two-pass loudnorm to -14 LUFS measured on the final file where the piece has audio.
