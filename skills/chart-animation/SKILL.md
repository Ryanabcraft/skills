---
name: chart-animation
description: "Turn datasets into animated charts and data videos: bar chart races, line reveals, counters, rankings over time, template by data batch renders. Use when numbers are the subject of a video. Auto-trigger PT/EN: gráfico animado, ranking, corrida de barras, chart, data video."
---

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

# Chart Animation

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

Adapted in own words from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills), merged with this repo's measured motion grammar. Credit the source; never copy a reference's brand, footage or copy.

**Reference research, mandatory, first actions:** before any code, research beautiful reference videos/sites for this subject and format (official subject material plus 2-3 best-in-category when available), watch/view them whole, extract frames/contact sheets, list what is taken and what is not copied, and show that proof to the person. No visible proof means it did not happen; opening only what the user sent does not count. If offline, say so plainly and use archived examples, never claim viewing that did not occur.

## Core rule
Every displayed value is a pure function of frame/time (`seek(t)` or Remotion `useCurrentFrame()`), never wall-clock, CSS transitions or a chart library's internal animation. Disable third-party chart animation; use D3 only for scales/shapes. Deterministic frames or it flickers and desyncs.

## Look: the chart is the film
- Ground and accent count come from the subject and user: dark navy/black with blue, purple or neon glow is a valid choice when asked or on-brand; as an unexamined default it reads generic, so name why the palette fits this subject.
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

## Unit-grid scale ladder (one object carries the film)
For "how big / where do I stand" stories, one persistent unit grid (waffle) can carry the whole piece instead of a new chart per beat (pattern adapted with credit from @luiggi.web.dev's population/AI-adoption motion, watched whole):
1. **Personal unit first:** one glowing cell named as the viewer ("this square is you"), with its exact unit value beside it (you + N people). The hero cell keeps a visible marker (pin, ring, glow) for the rest of the film so the viewer never loses themselves in the grid.
2. **Multiply to the whole:** cells cascade in until the grid is the full population/total; the counter and narration land on the same word. Unit math must be exact and shown (cells x unit value = total); if rounding makes it approximate, say "about" on screen.
3. **Recolor the same grid by segment:** shares fill the identical grid in narrative order, largest first unless the story needs otherwise, one color plus a spoken/on-screen label per segment ("never used it", "free users", "paying", "builders"). Never color alone: each segment gets its percent and name, and the shares must sum to the whole with rounding disclosed, sourced like any other number.
4. **Reframe, then identity CTA:** the conclusion restates the viewer's position against the whole ("ahead of almost N people; you are early"), and the closing question asks which segment/color the viewer is. That question is the comment hook; one CTA only.
Camera may tilt/orbit the grid in 3D for depth, but cell counts and labels stay legible at phone size in every settled frame; if the tilt hides cells, flatten before each number lands.

## Batch
Template x data: one design, N datasets, same timing chart, per-dataset stills checked. Wrong column mapping is the classic batch bug; verify one still per dataset, not only the first.

## Gates, blocking
Frame-exact stills at start/mid/end with shipped data, inspected as images: axis/value/year/rank/unit exact (unit-grid: cells x unit value = total, segment shares sum to the whole), no overflow, no clipped safe area, no wrong binding. Near-static frames under 5%, overlap visible in mid-transition stills, loudness at the platform/user target (about -14 LUFS default for social feeds) measured on final file. Any failure blocks delivery; report blocked draft with numbers instead of shipping.

## Bans
Dashboard look (glowing number, small identical bars, half frame empty), invented or rounded-away data, glow, default AI palette, sentence captioning every beat, chart library timers.

## Harness and test corrections

- Harness: motion-design is the general rendered-film harness (deterministic `seek(t)`, timing chart, contact sheet, measured gates, two-pass loudnorm, near-static method); this skill leads the subject rules and inherits those gates. If motion-design is not loaded, apply the gates named here and say so.
- Catalog location: `references/` beside this SKILL.md when installed (the installer copies it into every skill), else the repo-root `references/`, else fetch `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say the catalog was not checked and do web research; never claim a catalog check that did not happen.
- Research proportionality: tiny fix, copy tweak, or one component inside an existing system = existing DESIGN.md/brand kit plus 1 viewed reference and a one-line proof; standard page/film = 2-3 references viewed whole; flagship/new identity = 3+ watched whole with grammar. Never zero research for a new visual identity, and never a 19-video corpus for a button. Tier is named in the proof; shrinking the tier to skip work on a big job is a failed run.
- Screenshot plan B, in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt. All four failing on a standard/flagship job keeps the stop-and-report block; only the small-task tier below may proceed, with the deviation named in the proof.
- Labeled demo exception to the real-material block: only when the person asks for a demo/mock/concept, or no real material exists yet, invented data/screens may be used if labeled beside the demo itself in readable type (example data, scripted demo, concept), never presented as real product, users, or results, and swapped for real material before publishing as real. Unlabeled invented material still blocks.
- Near-static under 5% by motion-design's reproducible method (10 fps, grayscale 320px, MAD < 0.35), count/total reported; loudness two-pass loudnorm to -14 LUFS measured on the final file where the piece has audio.

- Illustration quality gate: one illustration style system per piece, subject-specific, checked at final size. Blob/corporate-flat illustration is a valid style when chosen deliberately and executed cleanly; mixed styles without intent, broken anatomy/hands, or AI mush at final size fails. If illustration cannot meet the reference bar, use real photo, type, or a clean diagram instead; a weak illustration is worse than none.
