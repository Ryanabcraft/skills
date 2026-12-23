---
name: chart-animation
description: Turn datasets into animated charts and data videos: bar chart races, line reveals, counters, rankings over time, template by data batch renders. Use when numbers are the subject of a video.
---

# Chart Animation

Adapted in own words from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills), merged with this repo's measured motion grammar. Credit the source; never copy a reference's brand, footage or copy.

**Reference research, mandatory, first actions:** before any code, research beautiful reference videos/sites for this subject and format (official subject material plus 2-3 best-in-category when available), watch/view them whole, extract frames/contact sheets, list what is taken and what is not copied, and show that proof to the person. No visible proof means it did not happen; opening only what the user sent does not count. If offline, say so plainly and use archived examples, never claim viewing that did not occur.

## Core rule
Every displayed value is a pure function of frame/time (`seek(t)` or Remotion `useCurrentFrame()`), never wall-clock, CSS transitions or a chart library's internal animation. Disable third-party chart animation; use D3 only for scales/shapes. Deterministic frames or it flickers and desyncs.

## Look: the chart is the film
- Ground and one accent come from the subject, never default dark navy/black with blue/purple/neon glow.
- Subject fills the frame: hero group about 80% of frame width, labels small beside it. More empty ground than subject in a still means scale up or move camera in.
- No chrome: no step numbers, corner tags, chapter labels or progress bars. About six words on screen per beat, set large.
- Shape of data decides chart: speed-up is staircase/curve bending up, share is a whole split, race is bars changing places, headline number is hero type with the counted thing drawn beside it, never a ring gauge by default.
- Motion carries across cuts: what arrived keeps working while next enters; an element becomes the next shape instead of fading to a new layout. Overlap exit/entrance 200-500ms, holds drift.

## Data to pixels
Separate value scale (data to px), frame interpolation (frame to eased progress), display value (round + `Intl.NumberFormat`, tabular numbers). Ease the value, not only opacity: easeOutCubic for count-up/bar grow, spring for rank overtakes so weight reads. Never linear value interpolation, never show raw floats.

## Races, counters, pacing
- Bar race: camera stays near leader edge; when lead changes, slow down, name it as it happens, then release. Rank transitions are FLIP moves, labels travel with bars.
- Counters settle on exact final value, formatted for locale, with the unit beside it. A counter that overshoots the real number is a factual error.
- Pacing is reading time: each beat holds long enough to read labels at phone size; annotation names the insight, not every point.
- Animated infographic variant: design static frame first, reveal in hierarchy order, cascade stagger 80-140ms, icons pop with spring, connectors draw toward the item they explain.

## Batch
Template x data: one design, N datasets, same timing chart, per-dataset stills checked. Wrong column mapping is the classic batch bug; verify one still per dataset, not only the first.

## Gates, blocking
Frame-exact stills at start/mid/end with shipped data, inspected as images: axis/value/year/rank/unit exact, no overflow, no clipped safe area, no wrong binding. Near-static frames under 5%, overlap visible in mid-transition stills, loudness about -14 LUFS measured on final file. Any failure blocks delivery; report blocked draft with numbers instead of shipping.

## Bans
Dashboard look (glowing number, small identical bars, half frame empty), invented or rounded-away data, glow, default AI palette, sentence captioning every beat, chart library timers.
