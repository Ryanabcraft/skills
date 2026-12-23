---
name: lower-thirds
description: Make animated lower thirds and broadcast overlays with transparent background: name straps, corner bugs, stream overlays as WebM alpha or ProRes 4444. Use for OBS, streams and video editors.
---

# Lower Thirds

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
