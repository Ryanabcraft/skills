---
name: caption-animation
description: Animate captions word by word: karaoke pop, active-word highlight, safe-area placement, burn-in or sidecar SRT/VTT. Use for Reels, TikTok, Shorts and narrated video.
---

# Caption Animation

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
