---
name: motion-design
description: "Professional motion graphics and motion design for video (MP4) and animated interfaces: director's brief, beat grid, storyboard, easing and springs, kinetic type, choreography, sound sync, deterministic render, and frame QA. Use when making a motion graphics video, logo animation, product film, social clip, animated explainer, or judging whether animation looks professional."
---

# Motion Design

Adapted in own words from public sources, credited at the end: Apple Human Interface Guidelines (Motion), WWDC24 "Enhance your UI animations and transitions", WWDC24 "Create custom visual effects with SwiftUI", WWDC23 "Design considerations for vision and motion", PlayPlay's motion graphics examples, and two workflow videos on programmatic motion graphics (Lukas Margerie; Felipe Borges / Fala IA!). Take the grammar, never the content, logos, characters, or text of a reference.

The core truth: quality is 10% prompt, 90% harness. A professional piece comes from a brief, real brand material, a beat grid, a critique loop, and a deterministic render, not from one clever instruction. An agent does not "render video" by magic: it writes a program (HTML/SVG/canvas, Remotion, HyperFrames, or plain code), steps it frame by frame at a fixed fps, and encodes with FFmpeg. Pick one pipeline and lock it before animating.

## 1. Director's brief, before any frame

Write the brief first, short and concrete. No brief, no animation.

- Film in one line: what the viewer must feel and remember after one watch.
- Audience, platform, format, duration. Format is a design input, not an export afterthought: 9:16 for Reels/TikTok/Shorts (under 15s), 1:1 for feeds (up to 30s), 16:9 for YouTube/presentation. Re-compose per format; never center-crop a 16:9 piece into 9:16.
- One message. If it can be said in 6 seconds, do not take 30. One visual, one idea per shot.
- Story arc: hook in the first beat (problem or question before product), product appears and assembles piece by piece, two or three feature moments shown as real actions, one proof number only if it is real and sourced (if none exists, skip it, never invent), signature ending (logo + name/domain). Before/after is the most persuasive arc: pace and color carry the turn.
- Show, do not tell: animate the real product doing the thing. A screen recording is boring; a UI redrawn from imagination is fake.
- Motion personality in one word (calm, premium, playful, energetic, trustworthy) and three constants for the whole piece: one signature easing family, three durations (quick / standard / slow), one entrance pattern. Personality comes from a few coherent repeated behaviors, not a different effect per element.

## 2. Brand material and reference deconstruction

- Gather real material before animating: logo, palette with exact hex, typefaces (display vs UI), real screenshots, real copy, real numbers. List what you found before building. Generic output is what happens when nobody supplied a brand: default palette, default type, centered title over a gradient.
- Never invent UI, numbers, testimonials, prices, or screens. Real assets or clearly labeled recreation. Do not copy protected logos/artwork into a deliverable unless the user owns or supplied them; recreate inspired shapes and gradients instead.
- Deconstruct a reference when one exists: extract frames every 0.5s, write its grammar (palette, type, shot lengths, transition types, camera movement, texture/grain, how text enters and exits), then write your shot list in that grammar. Grammar yes, content no.
- Persist consistency in files so the next video matches without re-briefing: a rules file (render contract, look bans, sound, feedback loop), a brand/spec file (colors, fonts, components), and for character work a character bible (angles, proportions, expressions).

## 3. Beat grid and timing chart

Design time on a grid before writing code. Changing a table row is cheap; re-rendering is not.

- Default grid: 120 BPM = 0.5s per beat = 30 frames per beat at 60fps. 8 bars = 32 beats = 16s. Adjust BPM to the piece, but keep a grid.
- Every state change lands on a beat or half-beat. The timing chart is a table approved before rendering: bar.beat, time in seconds, shot/container, what changes, cursor or camera action, sound cue.
- Shot economy: about 6-8 shots in 15s, each 2-4s, one moment per beat. A 10s piece is roughly 4-6 shots.
- Pacing equals comprehension. Hold each idea long enough to read and absorb. Fast reads as energy; slow reads as trust (finance, security, premium). Match pace to message weight, not to render budget. Narration and animation move in lockstep; never rush or drag.
- Feedback motion is brief and precise; duration communicates, it does not make people wait. Reduce or remove animation on actions repeated often. An effect delightful once can annoy at the fiftieth viewing: judge after repeated views, not first novelty.
- Loop discipline for social: first frame equals last frame, logo at rest, so the loop is seamless.

## 4. Easing, springs, and physical honesty

- Entrances decelerate (ease-out), exits accelerate (ease-in), morphs ease at both ends (ease-in-out). Linear motion reads robotic except for loops, tickers, and constant rotation.
- Springs for anything touched or interruptible (drag, swipe, sheet, pill): a spring re-targets mid-flight and carries velocity through reversal instead of hitting a brick wall. Preserve velocity across release, interruption, and retargeting; a visible velocity reset feels like a mechanical cut.
- Overshoot and elastic are seasoning for playful brands and poison for finance/trust. Small overshoot on small physical controls only.
- Feedback originates from its cause: a ripple spreads from the touch point, a card grows from where it was tapped. Generic center-based scale feels stiff.
- At boundaries, rubber-band: resistance grows past the edge. A hard stop reads as frozen.
- Coordinate properties as one physical event: scale, opacity, blur, rotation, brightness, and offset support the same story. The classic container morph: one element changes size, corner radius, and fill while content swaps behind a short blur (old content blurs out over about 6 frames, new content blurs in from 8px to 0 starting about 5 frames later).
- Kinetic text that materializes: quick opacity ramp plus blur resolving to sharp plus a small spring rise. A tested hero-text transition took about 0.9s with supporting text fading in over 0.2s; treat as a starting point, not law. Prevent settling jitter on spring-driven text.
- Slow major brightness changes so eyes can adapt. Avoid sustained oscillation near 0.2 Hz (one cycle per 5s) at large amplitude; it provokes discomfort.

## 5. Choreography and hierarchy

- One hero action at a time. Elements enter in hierarchy order, staggered, never everything fading in together. Everything-at-once is the amateur tell.
- Stagger by distributing a fixed total duration across elements; do not let each added element extend the whole sequence. Verify each element still gets enough time to register.
- Animate the important thing more than everything around it. Emphasize the key words/object; let supporting material enter simply and stay quiet. Blur, transparency, and lower contrast push secondary material back; contrast, sharpness, and motion pull attention forward.
- Peripheral motion attracts disproportionate attention. Keep sustained important content near the center, slightly below the natural sightline. Large moving objects get more translucent and lower contrast.
- Move the composition between shots (left, right, center, scale change) so each moment feels like a new shot, not a static slide with things wiggling. Negative space and a plain background make type and illustration pop.
- Form equals meaning: the motion itself says the thing. A frame growing from small to big, a word stretching to perform its verb, a number rotating backward to go back in time. If motion only decorates, cut it.

## 6. Transitions and continuity

- Preserve identity across a transition: a selected card morphing into its destination explains where the new view came from. Continuity lets the audience track one object through transformation instead of rebuilding the scene after every cut. The "one container never cuts" morph is the workhorse.
- A transition communicates what changed and why. If movement carries no information, fade out, relocate, fade in; do not force tracking of meaningless travel. A major directional change can hide inside a quick fade instead of rotating the whole world.
- Keep directional logic coherent between entrance and exit; rotation continues in a sensible direction rather than reversing arbitrarily.
- Design every transition for interruption: start, reverse, cancel, or begin another midway without broken state. In video, that means the timing chart must still read correctly if a shot is trimmed.
- Cuts are a deliberate beat accent, not a default. Cuts where a morph would preserve identity, and morphs where a cut would give energy, are both unmotivated.

## 7. Kinetic type

- Type is a visual actor, not a caption: big, legible, few words, moving on the beat. Limit on-screen text ruthlessly; if the viewer must read a paragraph, the motion failed. Hook text: five words or fewer, huge.
- Selective emphasis beats glyph-by-glyph: animate the meaningful words individually, supporting copy enters simply. Glyph-by-glyph gets weak and repetitive when many glyphs divide the duration. Line-by-line is calm and legible but its rhythm shifts with line count and localization; test with real text lengths.
- Display face for headlines, UI face for interface text. Check legibility at final size on a phone, not only on a desktop monitor.

## 8. Composition, depth, and comfort

- Keep all depth cues in agreement: relative size, occlusion, shadow, texture density, blur, familiar size, and motion imply the same depth. Break repeating patterns that let eyes lock onto the wrong repetition.
- Provide a stationary frame of reference when surrounding movement could make viewers feel they are moving. Keep the horizon stable, focus of expansion inside the frame, camera movement slow and predictable. Avoid fast turns, pure rotation, and large objects rushing past at close range.
- Glass/translucency only on a functional layer over content, with a solid fallback. Blur is a hierarchy tool, not decoration everywhere.

## 9. Sound: three layers, one timeline

- Music, sound effects, and picture are scored to the same beat grid. Synthesize or license an original track at a fixed BPM, measure it, emit a beats list (BPM, beats, downbeats, hits), then retime animation to it. Do not eyeball sync.
- SFX as punctuation, subtle and on-beat: click on cursor press, whoosh on container morph, thump on logo landing, pop when text lands. The more synchronized version usually becomes more subtle, not louder.
- Voice, when used, is soft, human, well paced, aligned with animation, never fighting it. Flat generic AI voiceover kills perceived quality. Music grabs attention without distracting from the message.
- Loudness target about -14 LUFS for social delivery. Important information never depends on motion or sound alone; the piece must still read muted, because most feeds autoplay muted. Captions for any spoken words.

## 10. Production pipeline and render contract

- Deterministic frame-stepping: fixed fps (30 or 60), fixed resolution (1920x1080 for 16:9, 1080x1920 for 9:16, 1080x1080 for 1:1), seeded randomness, no wall-clock dependence. Same input, same frames, every render.
- Render contract written in the rules file: fps, resolution, codec (H.264 MP4, yuv420p for compatibility), poster frame, loudness, aspect per platform, versioned outputs (never overwrite the previous version).
- Build a scrub/debug view for complex effects: step forward/backward, adjust parameters live, review at half speed. Complex motion is inspected slowed down, not only at full speed.
- Keep frame rate consistent; check blur/shader cost before committing to an effect that drops frames on weak hardware.
- Reduced-motion and static fallbacks are part of the design for interface motion: replace travel/scale with a short crossfade, keep final state and meaning.

## 11. Critique loop and verification gate

Never present a first render. Never waste a full render before stills pass.

1. Approve the timing chart table.
2. Render stills: a contact sheet, one frame per beat/shot, plus first and last frame.
3. Score categories 1-10: hook, hierarchy, type legibility, choreography, easing feel, transitions, brand fidelity, sound sync, comfort, ending/signature.
4. Fix only the three worst problems. Repeat until every category is at least 8 (7-8 minimum for a quick social cut).
5. Full render, then extract frames from the actual MP4 (not the source) at each beat and inspect: no black or broken frames, no clipped type, no element escaping its container, settled final frame clean, loop seam invisible when looping.
6. Verify the file itself: duration matches the brief (ffprobe), resolution/fps as contracted, audio present and synced if promised, file plays start to end.
7. Watch it three times in a row and once muted, once at phone size. If an effect annoys by the third watch, tone it down.

A piece that skips the contact sheet, the scored critique, or MP4 frame extraction is not done, whatever the builder claims.

## Anti-amateur ban list

1. Centered text over a gradient with everything fading in. This is the exact failure professional work is defined against.
2. Invented UI, invented numbers, invented screens, invented testimonials.
3. Default model palette and type because no brand was supplied.
4. Over-animation: effects competing with the message. Clarity is the design principle, especially for complex or regulated topics.
5. Text walls, small type, no read-time holds.
6. Sound off the beat, or music/SFX/voice fighting each other.
7. Same entrance for every element; no stagger, no hierarchy order.
8. Unmotivated cuts or morphs; velocity resets; linear robotic easing.
9. Copying a reference's content, logos, or characters instead of its grammar.
10. Full render before the beat-grid table and contact-sheet stills pass; shipping without a scored critique round.
11. Wrong aspect for the platform; center-cropping instead of re-composing.
12. Believing "one prompt, fifteen minutes". Budget for the harness: rules, assets, reference, grid, sound, critique. That is the 90%.
13. Motion that blocks, cannot be interrupted, or punishes repetition (interface motion).
14. A different effect on every element. One personality, few repeated behaviors.

## Sources

- Apple, Motion (Human Interface Guidelines): https://developer.apple.com/design/human-interface-guidelines/motion
- Apple WWDC24, Enhance your UI animations and transitions: https://developer.apple.com/videos/play/wwdc2024/10145/
- Apple WWDC24, Create custom visual effects with SwiftUI: https://developer.apple.com/videos/play/wwdc2024/10151/
- Apple WWDC23, Design considerations for vision and motion: https://developer.apple.com/videos/play/wwdc2023/10078/
- PlayPlay, 10 Top Motion Graphics Examples to Inspire Your Brand Marketing: https://playplay.com/blog/motion-graphics-examples/
- Lukas Margerie, How to Make Insane Motion Graphics With Opus 5.5: https://www.youtube.com/watch?v=4wk7nTZler4
- Felipe Borges / Fala IA!, Como Fazer Motion Graphics INSANOS com Opus 5.5: https://www.youtube.com/watch?v=747ZnEtsRbg
