---
name: caption-animation
description: "Animate captions word by word: karaoke pop, active-word highlight, safe-area placement, burn-in or sidecar SRT/VTT. Use for Reels, TikTok, Shorts and narrated video. Auto-trigger PT/EN: legenda animada, karaokê, palavra por palavra, caption, subtitles."
---

# Caption Animation

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result.

Adapted in own words from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills), merged with this repo's measured motion grammar. Credit the source; never copy a reference's brand, footage or copy.

**Reference research, mandatory, first actions:** before any code, research beautiful reference videos/sites for this subject and format (official subject material plus 2-3 best-in-category when available), watch/view them whole, extract frames/contact sheets, list what is taken and what is not copied, and show that proof to the person. No visible proof means it did not happen; opening only what the user sent does not count. If offline, say so plainly and use archived examples, never claim viewing that did not occur.

## Pipeline
Transcript with word timings first (forced alignment or TTS word timestamps), then pages, then animation as pure function of frame/time. Two non-negotiables: highlighted word at frame f is the word whose interval contains f/fps, no drift; captions never cover the subject's face or the platform UI.

## Pages, not walls: one word rule per format
Pick the format first; its row is the only word-count rule that applies. Never mix rows (a 7-word karaoke chunk and a 2-word standard cue are both wrong). Whichever cap in the row hits first ends the page, and page changes land on phrase boundaries, not mid-phrase. One page on screen at a time.

| Format | Words/page | Lines | Chars/line | Min display | Max display |
|---|---|---|---|---|---|
| Karaoke / social short-form (burn-in, pop or active-word highlight) | 1-4 | 1 | 24 | 0.35 s | 2.5 s |
| Standard captions (sidecar SRT/VTT, narrated or 16:9) | up to 7 | 2 max | 42 | 0.83 s | 7.0 s |

Both formats: reading speed ≤ 20 chars/s (CPS = visible chars incl. spaces / display seconds); over cap means split the page or extend into the following gap, never shrink type to fit. Gap between pages ≥ 2 frames (67 ms at 30 fps), pages never overlap. A page that flashes past unread fails.

## Timing, frame-accurate
All timing derives from word intervals, converted once: `startFrame = floor(start_s * fps)` (never late), `endFrameExclusive = ceil(end_s * fps)`, capped at `nextStartFrame - gapFrames` (gapFrames ≥ 2) when another page follows; the page shows on frames `startFrame <= f < endFrameExclusive`. Active word at frame `f` is the word with `start_s <= f/fps < end_s`. Caption in 0-3 frames before the spoken word starts (0-100 ms at 30 fps), never after it; out at speech end, extended only into silence to meet the min display above. Example at 30 fps: word 1.200-1.533 s → startFrame 36, endFrameExclusive 46, so frame 40 highlights it and frame 46 does not.

Recipe: generate sidecar cues from the same word data (karaoke defaults shown; standard = `max_words=7, line_chars=42, max_lines=2, min_dur=0.83, max_dur=7.0`):

```python
from math import ceil, floor
from textwrap import wrap

def vtt(words, fps=30, max_words=4, line_chars=24, max_lines=1,
        min_dur=0.35, max_dur=2.5, gap=2):
    # words: [(text, start_s, end_s), ...] sorted, non-overlapping
    cues, cur = [], []
    for w in words:
        trial = cur + [w]
        text = " ".join(x[0] for x in trial)
        if cur and (len(trial) > max_words or len(text) > line_chars * max_lines
                    or w[2] - cur[0][1] > max_dur):
            cues.append(cur); cur = [w]
        else:
            cur = trial
    if cur: cues.append(cur)
    fmt = lambda t: f"{int(t//3600):02d}:{int(t%3600//60):02d}:{t%60:06.3f}"
    out = ["WEBVTT\n"]
    for i, c in enumerate(cues):
        start = floor(c[0][1] * fps) / fps
        end = max(ceil(c[-1][2] * fps) / fps, start + min_dur)
        if i + 1 < len(cues):  # never overlap: cap at next start minus gap
            end = min(end, floor(cues[i+1][0][1] * fps) / fps - gap / fps)
        assert end - start >= min_dur - 1e-9, c  # too dense: merge or split
        text = " ".join(x[0] for x in c)
        cps = len(text) / (end - start)
        assert cps <= 20, (text, round(cps, 1))  # split or extend, do not ship
        out.append(f"{fmt(start)} --> {fmt(end)}\n" + "\n".join(wrap(text, line_chars)) + "\n")
    return "\n".join(out)
```

## Type and safe area, 9:16 1080x1920
Bold sans at 64-84 px on the 1080-wide canvas (never under 48 px), stroke 6-10 px plus shadow or backing so it holds over any footage. Center band placement: clear of top 12% (230 px), bottom 20-35% (384-672 px; caption/CTA/audio UI) and the right 180 px action rail. Hook and key subject inside center safe box for short-form.

## Sync
With voiceover, caption word lands with or just before spoken word; check sampled active-word frames against transcript intervals. Short-form retention: hook line is on-screen text in first second, strongest visual already up, pattern interrupt every few seconds, loop seam composition matches first frame when looping.

## Burn-in vs sidecar
Burn-in when platform/feed needs it or style is the point; sidecar SRT/VTT when accessibility, translation or platform captions matter; both when unsure. Sidecar timings generated from same word data, never retyped.

## Gates, blocking
Stills at start, sampled active-word frame, end, with shipped transcript/audio: highlight correct, legible, no clipping, safe area clear. Numeric check on every page before delivery: word/line/char caps for its format row, CPS ≤ 20, min/max display, gap ≥ 2 frames, zero overlaps; report the worst CPS and shortest display. Drift, wall of text, or caption over face/UI blocks delivery.

## Bans
Auto-captions shipped unchecked, tiny type, karaoke color chaos, captions covering CTA, invented transcript words.

Editor-box variant: active word inside a selection box with handles, future words dimmed, spoken words full strength, same 1-4-word karaoke chunk per pill above the platform safe area; it signals edited-by-code and must pass the same legibility/safe-area gates, never decoration over face or CTA. Credit adapted: @design.by.kawakami (video, 2026). Reference catalog: grep `caption` in this repo's `references/` first.

## Harness and test corrections

- Harness: motion-design is the general rendered-film harness (deterministic `seek(t)`, timing chart, contact sheet, measured gates, two-pass loudnorm, near-static method); this skill leads the subject rules and inherits those gates. If motion-design is not loaded, apply the gates named here and say so.
- Catalog location: `references/` beside this SKILL.md when installed (the installer copies it into every skill), else the repo-root `references/`, else fetch `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say the catalog was not checked and do web research; never claim a catalog check that did not happen.
- Research proportionality: tiny fix, copy tweak, or one component inside an existing system = existing DESIGN.md/brand kit plus 1 viewed reference and a one-line proof; standard page/film = 2-3 references viewed whole; flagship/new identity = 3+ watched whole with grammar. Never zero research for a new visual identity, and never a 19-video corpus for a button. Tier is named in the proof; shrinking the tier to skip work on a big job is a failed run.
- Screenshot plan B, in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt. All four failing on a standard/flagship job keeps the stop-and-report block; only the small-task tier below may proceed, with the deviation named in the proof.
- Labeled demo exception to the real-material block: only when the person asks for a demo/mock/concept, or no real material exists yet, invented data/screens may be used if labeled beside the demo itself in readable type (example data, scripted demo, concept), never presented as real product, users, or results, and swapped for real material before publishing as real. Unlabeled invented material still blocks.
- Near-static under 5% by motion-design's reproducible method (10 fps, grayscale 320px, MAD < 0.35), count/total reported; loudness two-pass loudnorm to -14 LUFS measured on the final file where the piece has audio.
