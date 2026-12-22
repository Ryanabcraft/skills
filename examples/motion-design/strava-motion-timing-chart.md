# Worked example: fluid overlapping choreography (18s brand film)

Reference files: `strava-motion-example.mp4` (18.0s, 1920x1080, 60fps) and
`strava-motion-contact-sheet.png` (1 frame per second).

## What to take from this example, and what not to

Take the **animation style**: cards and text in continuous fluid motion, one
thing leaving while the next is already entering, no dead gap, no hard cut,
no settle-then-next. Shared elements carry across scenes, numbers count
fluidly, a path draws itself, list rows reorder, a data grid morphs into the
logo.

Do **not** take the palette or branding. Orange is only this subject's accent
color, never a default. The full-frame color flood is an optional,
example-specific transition, not a core rule. Never reuse this brand's logo,
name, copy, or assets in a production unless the user owns the rights; rebuild
the structure with the subject's own identity, colors, and words.

## Timing chart (scene by scene, from frame extraction at 2fps)

| Time | Scene | Motion grammar |
|---|---|---|
| 0.0-1.5s | Logo mark draws on over a dark textured ground, wordmark resolves beside it | Stroke draw-on, glow settle, background texture stays continuous for the whole film |
| 1.5-3.5s | Kinetic claim lines replace each other ("Cada passo." / "Cada quilômetro." / "Cada recorde.") | Outgoing line slides/blurs out while the incoming line is already entering; accent underline/pill draws under the key word; lines never wait for each other to settle |
| 3.5-4.5s | Accent flood fills the frame, play button and "Começar" appear | Optional transition only; the button is the shared element into the next scene |
| 4.5-8.5s | GPS map: route line draws glowing, camera follows the dot, HUD counts distance/pace/time, km markers pop | Path draw-on with camera follow; every number counts fluidly from one interpolated value, never teleports; markers pop as the line reaches them |
| 8.5-10.5s | Activity card floats in over the same ground, headline above, like count 23 to 24 with heart/thumb pop, avatars stack in | Card morphs/slides in while the map scene is still leaving; social proof as a small state change, not a caption |
| 10.5-13.0s | Leaderboard card, rows reorder, hero row climbs 4th to 1st, confetti burst at the top | FLIP reorder: rows glide to new positions, hero row highlighted; celebration once, at the climax only |
| 13.0-15.5s | Contribution heatmap grid fills week by week, total counts up to 1.248 km | Grid cells stagger in, counter fluid; data as texture and proof at once |
| 15.5-16.5s | Heatmap squares gather and morph into the logo mark | Data grid becomes brand mark: shared elements, no cut |
| 16.5-18.0s | End card: logo lockup, tagline resolves under it, clean hold, gentle fade | Signature ending held readable; last beat is stillness after motion |

## Rules this example proves

- Overlap exits and entrances: the next element starts before the previous
  finishes. A scene that fully settles, pauses, then cuts to the next reads
  dead next to this.
- One accent system in the subject's own color; the accent moves between
  underline, route, highlight row, and grid cells instead of flooding every
  frame.
- Background continuity: one textured ground persists under cards and type,
  so scenes feel like one space, not slides.
- Cards float with depth (shadow, slight scale/tilt settle) and morph or
  slide from shared elements; they never pop in from nothing.
- Numbers are one interpolated value each: distance, pace, time, likes,
  totals all count fluidly, tabular, no step jumps.
- Celebration is rationed: one burst at the record moment, nowhere else.
- Audio: energetic music bed, energy peaks roughly every 0.75s from about
  3.75s (measured RMS per 0.25s), picture hits land on those peaks; the film
  still reads muted because every claim is on screen as type.

## Coverage note

Analyzed from the supplied file: 36 frames at 2fps plus 1fps contact sheet,
scene-cut detection found no hard cuts above threshold (consistent with morph
continuity), audio energy measured per 0.25s. No speech to transcribe; music
BPM not formally tracked (no librosa in the environment), peak spacing above
is measured energy, not a claimed tempo.
