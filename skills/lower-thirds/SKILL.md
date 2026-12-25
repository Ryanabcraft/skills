---
name: lower-thirds
description: "Make animated lower thirds and broadcast overlays with transparent background: name straps, corner bugs, stream overlays as WebM alpha or ProRes 4444. Use for OBS, streams and video editors. Auto-trigger PT/EN: lower third, overlay, OBS, stream, tarja de nome."
---

# Lower Thirds

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

**No excuses. Do it right the first time.**

Adapted in own words from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills), merged with this repo's measured motion grammar. Credit the source; never copy a reference's brand, footage or copy.

**Reference research, mandatory, first actions:** before any code, research beautiful reference videos/sites for this subject and format (official subject material plus 2-3 best-in-category when available), watch/view them whole, extract frames/contact sheets, list what is taken and what is not copied, and show that proof to the person. No visible proof means it did not happen; opening only what the user sent does not count. If offline, say so plainly and use archived examples, never claim viewing that did not occur.

## Brief
Words exactly as they should read: names, roles, show, handle. Keep user spelling; never invent a title or surname. Each person/item is one card entry, same design, rendered to its own file. Destination decides format: OBS/stream WebM alpha; web WebM plus Safari HEVC copy; Premiere/Resolve/Final Cut ProRes 4444 .mov; editor without alpha gets MP4 on green for chroma key. Not said: WebM and .mov. Defaults: 1920x1080 30fps, lower left, silent, duration computed by the Timing rule below (never a fixed guess); list defaults chosen at delivery.

## Design for unknown footage
- Legible over any footage: text on its own backing panel/bar/band or heavy shadow. Thin light text straight on picture disappears on bright shots.
- Title-safe: every pixel at least 5% from edges; lower third in bottom third, corner bug in corner, middle stays empty for speaker.
- Small: name roughly 50-80px tall at 1080p, role about half. A strap covers a few percent of frame.
- Still while read: motion in build-in/out, hold still or one slow sheen at most. Starts and ends empty so clip never pops in edit.
- Words never cut: fit long names by shrinking to box, size wipes to widest reveal, check longest card. Fonts loaded explicitly with weights used; digits need lining numerals, check stills.

## Timing (reading speed, not invented numbers)
Compute per card from its visible text, and write the numbers in the timing chart before rendering:
- Reading rate: 15 characters/second including spaces (slower than the ~20 cps subtitle ceiling, because a name strap is glanced at, not stared at) and 2.5 words/second (150 wpm); use whichever gives the longer hold.
- `hold_s = clamp(max(chars/15, words/2.5), 2.5, 6.0)`. Example: 45 chars / 7 words -> max(3.0, 2.8) = 3.0s hold. Text needing >6s is too long: shorten the role line or split cards; never just stretch the hold.
- Build-in 0.4-0.6s, build-out 0.3-0.5s (out faster than in; both long enough to read as motion at 30fps, short enough not to steal reading time). Total = in + hold + out, typically ~3.5-7s.
- Declare the hold in the timing chart as `HOLD_DECLARED <start>-<end>s (<chars> chars, <words> words)`. That declaration is what the near-static gate respects (see Harness): a declared, measured hold is the point of a lower third, not dead time.

## Check and render
Check fonts, transparency, empty first/last frame, title-safe, timing. Stills of hold over checkerboard, dark and light footage: every word reads on both. Build-in/out sheets frame by frame: nothing jumps, no text outside revealed panel, none cut mid-hold. Verify alpha by decoding a hold frame; H.264 has no alpha, refuse MP4 without green ground. Hand over files, editable page, and two-line usage note for their tool.

### Alpha render recipe (from PNG frames with alpha, `frames/frame_%04d.png`)
Render frames with a real alpha channel first (transparent page/canvas background); no encoder below invents alpha from an opaque source.
```bash
# ProRes 4444 .mov (Premiere/Resolve/Final Cut); profile 4 = 4444
ffmpeg -framerate 30 -i frames/frame_%04d.png -c:v prores_ks -profile:v 4 -pix_fmt yuva444p10le -r 30 lower-third.mov
# VP9 WebM alpha (OBS/web); -auto-alt-ref 0 is required or alpha is dropped
ffmpeg -framerate 30 -i frames/frame_%04d.png -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 0 -crf 18 -auto-alt-ref 0 -r 30 lower-third.webm
# PNG sequence out of an alpha source (editors that take sequences)
ffmpeg -i lower-third.mov -vf fps=30 frames-out/frame_%04d.png
```
Verify alpha on the delivered file, not the source:
```bash
ffprobe -v error -c:v libvpx-vp9 -select_streams v:0 -show_entries stream=codec_name,pix_fmt -of default=noprint_wrappers=1 lower-third.webm
# expect pix_fmt=yuva420p (WebM) or yuva444p12le/yuva444p10le (.mov, probe without -c:v); plain yuv* = alpha lost, re-render.
# WebM alpha only decodes via libvpx-vp9: the native VP9 decoder hides it (false yuv420p/alpha=255), so keep -c:v libvpx-vp9 before -i in every WebM check
# Pixel sample at hold time: corner must be transparent (alpha byte 0), panel opaque (255)
ffmpeg -v error -c:v libvpx-vp9 -ss "$HOLD_T" -i lower-third.webm -frames:v 1 -vf "crop=1:1:0:0,format=rgba" -f rawvideo - | od -An -tu1
ffmpeg -v error -c:v libvpx-vp9 -ss "$HOLD_T" -i lower-third.webm -frames:v 1 -vf "crop=1:1:$PANEL_X:$PANEL_Y,format=rgba" -f rawvideo - | od -An -tu1
```
Set `HOLD_T` inside the declared hold and `PANEL_X/PANEL_Y` inside the backing panel; report both 4-byte RGBA samples. A corner alpha above 0 or panel alpha below 255 blocks delivery.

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
- Near-static under 5% by motion-design's reproducible method (10 fps, grayscale 320px, MAD < 0.35), count/total reported, **excluding the declared hold** (`HOLD_DECLARED` in the timing chart): frames inside a declared reading hold are measured and reported separately as `hold <s>s, <chars> chars`, never counted as dead time or failed as near-static, because stillness while read is the design. The exclusion is capped by the Timing rule (hold <=6s, justified by char/word count); an undeclared or over-long still stretch still counts against the 5%. Loudness two-pass loudnorm to -14 LUFS measured on the final file where the piece has audio.
