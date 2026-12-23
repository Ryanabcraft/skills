---
name: explainer-video
description: Make narrated explainer videos: script, storyboard, one analogy, scene build, narration and caption sync. Use for how-it-works, educational and product explanation films.
---

# Explainer Video

Adapted in own words from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills), merged with this repo's measured motion grammar. Credit the source; never copy a reference's brand, footage or copy.

**Reference research, mandatory, first actions:** before any code, research beautiful reference videos/sites for this subject and format (official subject material plus 2-3 best-in-category when available), watch/view them whole, extract frames/contact sheets, list what is taken and what is not copied, and show that proof to the person. No visible proof means it did not happen; opening only what the user sent does not count. If offline, say so plainly and use archived examples, never claim viewing that did not occur.

## Story first
Decide structure before design: hook question, one analogy ridden through the whole piece, mechanism in beats, payoff, end card. Each beat answers one question and raises the next. Pacing per beat follows comprehension: narration and animation in lockstep, never rush or drag.

## Script and timing math
Write the script, count words, time it: about 150 words per minute spoken, scene duration from its narration line plus hold. Timing chart before code: time, narration line, visual change, caption, sound cue. Facts sourced; invented numbers, testimonials or mechanisms are banned. Repo/product launch variant: every on-screen fact traced to a file or official page, spine picked from real material, directed as one stage not slides.

## Look: a film, not slides
One canvas, scenes as rooms, camera travels. Subject fills frame, about six words on screen per beat besides captions, one accent, overlap exit/entrance 200-500ms, holds drift. Slide decks with fade transitions fail this skill.

## Narration and captions
Voice route per motion-design: ElevenLabs if available and permitted, else very good local model chosen from machine config, asking before download/run; never flat generic AI voiceover, never cloud TTS without permission. Captions synced word by word (see caption-animation), piece reads muted, captions for all spoken words.

## Scene build
Deterministic `seek(t)` or frame-driven render, real screenshots/diagrams where the subject is real, diagram reveals progressive node by node, connectors draw toward what they explain. Static frame designed first per scene, then motion.

## Gates, blocking
Stills inside each scene hold inspected: narration line, caption and visual agree at that frame; no overflow; analogy consistent. Near-static under 5%, loudness about -14 LUFS measured, audio listened to or deviation named. Unsynced caption, invented fact or slide look blocks delivery.

## Bans
Text walls, reading the slide aloud, analogy switched mid-piece, stock footage filler, music fighting voice.

## Word-timestamp editing (2026-12-23 batch)
Real footage is edited from word-level transcript timestamps: cuts on phrase boundaries, animation synced to the spoken word, captions retimed after every cut. Credits adapted: Oswald Frame, Nate Herk herk-edit-kit.

Long narrated explainer (45-60s) may carry a numbered chapter HUD with segmented progress and one background color per chapter, keyword in italic serif, self-referential proof when true, and a rehearsed CTA in a simulated interface. This never applies to chart pieces. Credit adapted: @design.by.kawakami (video, 2026). Reference catalog: grep `explainer` in this repo's `references/` first.
