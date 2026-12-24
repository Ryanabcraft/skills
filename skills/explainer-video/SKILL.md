---
name: explainer-video
description: "Make narrated explainer videos: script, storyboard, one analogy, scene build, narration and caption sync. Use for how-it-works, educational and product explanation films. Auto-trigger PT/EN: vídeo explicativo, como funciona, narrado, explainer."
---

# Explainer Video

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

Adapted in own words from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills), merged with this repo's measured motion grammar. Credit the source; never copy a reference's brand, footage or copy.

**Reference research, mandatory, first actions:** before any code, research beautiful reference videos/sites for this subject and format (official subject material plus 2-3 best-in-category when available), watch/view them whole, extract frames/contact sheets, list what is taken and what is not copied, and show that proof to the person. No visible proof means it did not happen; opening only what the user sent does not count. If offline, say so plainly and use archived examples, never claim viewing that did not occur.

## Story first
Decide structure before design: hook question, one analogy ridden through the whole piece, mechanism in beats, payoff, end card. Each beat answers one question and raises the next. Pacing per beat follows comprehension: narration and animation in lockstep, never rush or drag.

## Script and timing math
Write the script, count words, time it: about 150 words per minute spoken, scene duration from its narration line plus hold. Timing chart before code: time, narration line, visual change, caption, sound cue. Facts sourced; invented numbers, testimonials or mechanisms are banned. Repo/product launch variant: every on-screen fact traced to a file or official page, spine picked from real material, directed as one stage not slides.

## Look: a film, not slides
One canvas, scenes as rooms, camera travels. Subject fills frame, about six words on screen per beat besides captions, one accent by default, overlap exit/entrance 200-500ms, holds drift. Slide decks with fade transitions fail this skill.

## Narration and captions
Voice route per motion-design: ElevenLabs if available and permitted, else very good local model chosen from machine config, asking before download/run; avoid flat generic AI voiceover unless the user chooses it, never cloud TTS without permission. Captions synced word by word (see caption-animation), piece reads muted, captions for all spoken words.

## Scene build
Deterministic `seek(t)` or frame-driven render, real screenshots/diagrams where the subject is real, diagram reveals progressive node by node, connectors draw toward what they explain. Static frame designed first per scene, then motion.

## Gates, blocking
Stills inside each scene hold inspected: narration line, caption and visual agree at that frame; no overflow; analogy consistent. Near-static under 5%, loudness at the platform/user target (about -14 LUFS default for social feeds) measured, audio listened to or deviation named. Unsynced caption, invented fact or slide look blocks delivery.

## Bans
Text walls, reading the slide aloud, analogy switched mid-piece, stock footage filler, music fighting voice.

## Word-timestamp editing (2026-12-23 batch)
Real footage is edited from word-level transcript timestamps: cuts on phrase boundaries, animation synced to the spoken word, captions retimed after every cut. Credits adapted: Oswald Frame, Nate Herk herk-edit-kit.

Long narrated explainer (45-60s) may carry a numbered chapter HUD with segmented progress and one background color per chapter, keyword in italic serif, self-referential proof when true, and a rehearsed CTA in a simulated interface. This never applies to chart pieces. Credit adapted: @design.by.kawakami (video, 2026). Reference catalog: grep `explainer` in this repo's `references/` first.

## Harness and test corrections

- Harness: motion-design is the general rendered-film harness (deterministic `seek(t)`, timing chart, contact sheet, measured gates, two-pass loudnorm, near-static method); this skill leads the subject rules and inherits those gates. If motion-design is not loaded, apply the gates named here and say so.
- Catalog location: `references/` beside this SKILL.md when installed (the installer copies it into every skill), else the repo-root `references/`, else fetch `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say the catalog was not checked and do web research; never claim a catalog check that did not happen.
- Research proportionality: tiny fix, copy tweak, or one component inside an existing system = existing DESIGN.md/brand kit plus 1 viewed reference and a one-line proof; standard page/film = 2-3 references viewed whole; flagship/new identity = 3+ watched whole with grammar. Never zero research for a new visual identity, and never a 19-video corpus for a button. Tier is named in the proof; shrinking the tier to skip work on a big job is a failed run.
- Screenshot plan B, in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt. All four failing on a standard/flagship job keeps the stop-and-report block; only the small-task tier below may proceed, with the deviation named in the proof.
- Labeled demo exception to the real-material block: only when the person asks for a demo/mock/concept, or no real material exists yet, invented data/screens may be used if labeled beside the demo itself in readable type (example data, scripted demo, concept), never presented as real product, users, or results, and swapped for real material before publishing as real. Unlabeled invented material still blocks.
- Near-static under 5% by motion-design's reproducible method (10 fps, grayscale 320px, MAD < 0.35), count/total reported; loudness two-pass loudnorm to -14 LUFS measured on the final file where the piece has audio.

- Illustration quality gate: one illustration style system per piece, subject-specific, checked at final size. Blob/corporate-flat illustration is a valid style when chosen deliberately and executed cleanly; mixed styles without intent, broken anatomy/hands, or AI mush at final size fails. If illustration cannot meet the reference bar, use real photo, type, or a clean diagram instead; a weak illustration is worse than none.
