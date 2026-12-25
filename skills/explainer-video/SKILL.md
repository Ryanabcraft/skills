---
name: explainer-video
description: "Make narrated explainer videos: script, storyboard, one analogy, scene build, narration and caption sync. Use for how-it-works, educational and product explanation films. Auto-trigger PT/EN: vídeo explicativo, como funciona, narrado, explainer."
---

# Explainer Video

No excuses. Do it right the first time.

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

Adapted in own words from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills), merged with this repo's measured motion grammar. Credit the source; never copy a reference's brand, footage or copy.

## Reference research: tier by stage
Name the tier in the proof; shrinking it to skip work on a bigger job is a failed run. Never claim viewing or a catalog check that did not happen; if offline or unreachable, say so plainly.

- **Pre-production (script, timing or storyboard only, no render): light.** Official subject material plus 1 relevant reference viewed (whole if short, the pertinent segment if long), or the catalog entries below; 2-3 bullets of what is taken / not copied. No contact sheet required. If the same job proceeds to production, upgrade to the production tier before building scenes.
- **Production (scene build or render): full.** 2-3 best-in-category references for this subject and format watched/viewed whole (3+ for flagship/new identity), frames or contact sheet extracted, take / not-copy list shown to the person before code. Opening only what the user sent does not count. No visible proof means it did not happen.
- **Tiny fix or copy tweak inside an existing piece:** existing system/brand kit plus 1 viewed reference or the piece's prior proof reused, one-line proof. Never zero research for a new visual identity, never a 19-video corpus for a button.

Screenshot plan B (production tier), in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt; all four failing keeps the stop-and-report block for production, while pre-production/tiny tiers may proceed with the deviation named.

**Reference catalog fallback chain, in order:** (1) `references/` beside this SKILL.md — grep `explainer`; (2) the repo-root `references/` in a checkout of this repo — same grep; (3) the raw GitHub mirror of that path, `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/` (list the folder first if the file name is unknown; do not guess a file name); (4) if none is reachable, state "catalog not checked", do web research at the tier above, and never claim a catalog check. A missing folder is a fallback trigger, not a dead end and not a pass.

## Story first
Decide structure before design: hook question, one analogy ridden through the whole piece, mechanism in beats, payoff, end card. Each beat answers one question and raises the next. Pacing per beat follows comprehension: narration and animation in lockstep, never rush or drag.

## Look: a film, not slides
One canvas, scenes as rooms, camera travels. Subject fills frame, about six words on screen per beat besides captions, one accent by default, overlap exit/entrance 200-500ms, holds drift. Slide decks with fade transitions fail this skill.

## Narration and captions
Voice route per motion-design: ElevenLabs if available and permitted, else very good local model chosen from machine config, asking before download/run; avoid flat generic AI voiceover unless the user chooses it, never cloud TTS without permission. Captions synced word by word (see caption-animation), piece reads muted, captions for all spoken words.

## Scene build
Deterministic `seek(t)` or frame-driven render, real screenshots/diagrams where the subject is real, diagram reveals progressive node by node, connectors draw toward what they explain. Static frame designed first per scene, then motion. Labeled demo exception: only when the person asks for a demo/mock/concept, or no real material exists yet, invented data/screens may be used if labeled beside the demo itself in readable type (example data, scripted demo, concept), never presented as real product, users, or results, and swapped for real material before publishing as real. Unlabeled invented material blocks.

## Gates, staged and blocking
A gate must pass before the next stage starts; a later gate never rescues an earlier failure. Report each gate's numbers, not just "ok".

1. **Script gate.** Target duration `T` stated first. Timing math per beat and total: `speech_s = words / 2.5` (150 wpm default; use the chosen voice's measured rate when known), `total_s = speech_s + holds/pauses (0.3-0.5s per beat) + end card`. Pass: `total_s <= T`, every fact sourced (invented numbers, testimonials or mechanisms banned), one analogy throughout, hook and payoff present. Fail: cut at least `ceil((total_s - T) * 2.5)` words or get approval to extend `T`, then recount — never hand an overlong script to storyboard hoping render will fix it. Worked example: 75 words, 4 beats, 1s end card, `T = 30s` → `75/2.5 = 30.0s` speech + `4 x 0.4 = 1.6s` holds + 1s end card = **32.6s > 30s, FAIL**; cut at least `ceil(2.6 x 2.5) = 7` words, then recount (68 words → 29.8s, pass). Repo/product launch variant: every on-screen fact traced to a file or official page, spine picked from real material, directed as one stage not slides.
2. **Storyboard gate.** Timing chart before code — time, narration line, visual change, caption, sound cue per beat — whose durations sum to the script gate's `total_s` (recompute, do not copy). Pass: each beat answers one question and raises the next, about six on-screen words per beat besides captions, a designed static frame per scene, analogy and accent consistent, production-tier reference proof shown. Fail: any beat with narration/visual mismatch on paper, a text wall, or a sum that no longer fits `T`.
3. **Render gate.** Pass: deterministic `seek(t)`/frame render reproduces the same frame twice; a still inside each scene inspected with narration line, caption and visual agreeing at that frame and no overflow; captions synced word by word; near-static under 5% by motion-design's method (10 fps, grayscale 320px, MAD < 0.35, count/total reported); loudness measured on the final file at the platform/user target (about -14 LUFS default for social feeds, two-pass loudnorm) and audio listened to, or the deviation named. Fail: unsynced caption, overflow, slide look, or unmeasured audio presented as measured.
4. **Final gate.** Watch the finished file whole, with sound and muted, at final size. Pass: measured file duration within 0.5s of `T` (or the approved extension), captions cover all spoken words and the piece reads muted, facts still trace to sources, one illustration style system executed cleanly at final size (blob/corporate-flat is valid when chosen deliberately; mixed styles, broken anatomy/hands or AI mush fails — if illustration cannot meet the bar, use real photo, type, or a clean diagram), reference tier and every deviation named in the report. Any invented fact, unlabeled invented material, or slide-deck look blocks delivery.

Harness: motion-design is the general rendered-film harness (deterministic `seek(t)`, timing chart, contact sheet, measured gates, two-pass loudnorm, near-static method); this skill leads the subject rules and inherits those gates. If motion-design is not loaded, apply the gates named here and say so.

## Bans
Text walls, reading the slide aloud, analogy switched mid-piece, stock footage filler, music fighting voice.

## Word-timestamp editing (2026-12-23 batch)
Real footage is edited from word-level transcript timestamps: cuts on phrase boundaries, animation synced to the spoken word, captions retimed after every cut. Credits adapted: Oswald Frame, Nate Herk herk-edit-kit.

Long narrated explainer (45-60s) may carry a numbered chapter HUD with segmented progress and one background color per chapter, keyword in italic serif, self-referential proof when true, and a rehearsed CTA in a simulated interface. This never applies to chart pieces. Credit adapted: @design.by.kawakami (video, 2026).
