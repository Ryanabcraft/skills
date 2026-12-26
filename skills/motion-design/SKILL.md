---
name: motion-design
description: "Code-rendered motion graphics and motion design for video (MP4) and animated interfaces, in the style of the viral Opus 5.5 showreels and fluid social motion (cards and kinetic text, one thing leaving while the next already enters): one HTML file, seek(t) as a pure function of time, closed-form springs, beat grid, one-shape UI morphs, overlapping choreography with measured numeric defaults, kinetic type at speaking pace, camera travelling between UI rooms, subframe motion blur, headless-browser frame capture, FFmpeg encode, contact-sheet critique. Use when making a motion graphics video, showreel, logo animation, product launch film, TikTok/Reels brand clip, animated explainer, UI morph loop, or judging whether animation looks professional. Auto-trigger PT/EN: motion, vídeo animado, showreel, animação de logo, clip, montion."
---

# Motion Design

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

Code-rendered motion, the way the viral Opus 5.5 pieces were made: no video model, no After Effects. The agent writes a program, a headless browser paints every frame, FFmpeg encodes the MP4. Any coding agent can follow this; nothing here needs a specific model.

Adapted in own words from public sources, credited at the end: the Opus 5.5 motion corpus indexed at claudevideo.org (357 motion-graphics examples, incl. @stephanlivera's viral 15s showreel, @twoclipping's one-shape UI morph with its open-sourced prompt template, @ajith_io's showreel), Crewmark's 43 Opus 5.5 examples with prompts, Ray Fu's motion-design-studio harness guide, Apple Human Interface Guidelines (Motion) and WWDC motion sessions, two workflow videos (Lukas Margerie; Felipe Borges / Fala IA!), and a 19-video frame-by-frame analysis of TikTok creator @mpz_criativo's fluid social motion (reference corpus shipped in `examples/mpz-criativo/`, section 5A). Take the grammar, never a reference's content, logos, characters, or text. Soundtrack sync-check, verify toolkit and click-to-mark feedback adapted from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills).

Skill routing, no confusion: this skill is the general rendered-film harness. Specialists lead when the job is theirs and this skill supplies the gate: kinetic-typography when type carries the piece, caption-animation for word-timed captions, chart-animation for data, product-demo-video for screenshot demos, explainer-video for narrated how-it-works, lower-thirds for transparent overlays. Web page animation is gsap-animation, page art direction is frontend-design; neither renders an MP4.

The core truth: quality is 10% prompt, 90% harness. "Make a dynamic 15-second motion graphics video, go all out" only worked on top of a deterministic renderer, house rules that question the AI look, a beat grid, and a loop where the agent looks at its own frames and fixes them. A skill that only lists principles produces centered text on a gradient. This skill is the harness: recipe, code skeletons, timing charts, templates, and a gate. Follow the gate or do not claim the piece is done.

## Included production tools

For a new Canvas 2D film use [the local toolkit](scripts/README.md) before writing a custom renderer. Copy `scripts/motion.js` and `scripts/example.html` into the project, replace the example with original art, and call `node "<skill>/scripts/render.mjs" scene.html out-v001 [mix.wav]`. Use a new folder each time. The bundled renderer supersedes the minimal skeleton below for single-pass Canvas exports. It reads `window.__motion` and passes measured audio transients in seconds to `seek(t,hits)`. Check those cues against the music before choreographing. Use the library for retargetable motion, stagger and pulse envelopes.

Inspect `sheet.png`, `audit.json` and `review.html` beside the encoded film. Import exported JSON notes by frame number and normalized point, reproduce the issue and compare the same frame after editing. Exit 2 flags a draft. A clean automated check still needs section 10. For long films implement section 8A separately. Preserve existing project renderers where appropriate.

## Quick start: direct one beat before building the film

Use this decision table before choosing effects. Read only the relevant template in section 7.

| Viewer should… | Hero action | Secondary action | First test |
|---|---|---|---|
| Understand a feature | Click changes the real UI | Camera follows the result | Can a muted viewer name the outcome? |
| Feel momentum | A word becomes the next object | Supporting lines trail the word | Inspect the hand-off at half speed |
| Trust a claim | Reveal its evidence, then hold | Dim unrelated details | Read the proof at phone size |
| Recognize a brand | Resolve a distinctive silhouette | Accent settles after the mark | Hide the name and check recognition |

Write one motion sentence per sequence: **cause → focal change → settled meaning**. Example: tapping Save folds the edit panel into the saved row, where the new title stays readable. Assign a single lead, a follower and a stable landmark. If two elements compete, delay or remove the follower. For color transitions compare the midpoint as well as endpoints. Try OKLCH with gamut mapping if the midpoint goes muddy, then check contrast throughout. For interactive UI, test interruption, reversal and reduced motion. For Lottie delivery verify supported properties in the target player before committing to effects.

For a revision, open the last valid state and reproduce the defect at the requested timestamp. Reuse unchanged research and approvals. Compare the same frame before, during and after the change. For audio-only edits, copy the video stream and compare decoded frame hashes. Recheck the delivered file.

## 0. Complexity level, checkpoints, and project state (declare first)

Pick the level in the brief from real scope; any single trigger escalates. Never shrink the level to skip work on a big job, and never run a 60s process on a 4s logo.

| Level | Trigger (any) | Process |
|---|---|---|
| 1 Simple | <=10s, <=4 scenes, 1 format, no voiceover/3D | Existing system or 1 viewed reference; timing chart; contact sheet; 1 scored round + final-file check; single segment OK |
| 2 Standard | >10-30s, 5-12 scenes, voice/music, <=2 formats | 2-3 references watched whole; creative direction + storyboard/styleframes; state file + segments; draft proxy; 2 scored rounds |
| 3 Complex | >30s, >12 scenes, 3+ formats, 3D/particles/character, client delivery, product film | Deep reference research; storyboard per shot; chapters/segments approved individually; incremental render; 3 scored rounds; manifest + delivery report |

A 60s product film is Level 3 by definition. It never depends on one long fragile execution.

Checkpoints, in order, each with a named artifact and recorded status: C0 brief + reference proof -> C1 creative direction + storyboard + timing chart -> C2 contact sheet (stills) -> C3 draft proxy in motion -> C4 segment finals -> C5 mux + measured gate + delivery state. Status is one of `pending | passed | approved | waived (by whom, why) | blocked (failing number)` (`pending` = not yet reached, the initial state in `state.json`). No checkpoint is skipped silently; an autonomous run records `passed`, never fakes user `approved`.

Project state file `docs/state.json` is the single source of truth for long work (prose docs derive from it, never the reverse). Update it at every checkpoint and every segment completion. A new session or agent reads `state.json` first and re-reads only files whose hash changed; re-briefing from prose when state exists is wasted tokens and how direction drifts between versions.

```json
{"level":3,"version":3,"stage":"C3_draft","contract":{"w":1920,"h":1080,"fps":30,"dur":60,"sub":4,"crf":16,"lufs":-14},
 "checkpoints":{"C0":"passed","C1":"approved","C2":"passed","C3":"pending","C4":"pending","C5":"pending"},
 "segments":[{"id":"s01_hook","fromFrame":0,"toFrame":149,"status":"done","sha256":"...","cacheKey":"..."}],
 "assets":[],"audio":{"beats":"beats.json","voice":null,"lufs":null,"truePeak":null},
 "gate":{"nearStaticRawPct":null,"declaredHoldS":null,"undeclaredNearStaticPct":null,"longestUndeclaredRunS":null,"scores":{}},"decisions":[],"open":[],"knownProblems":[],
 "lastValid":"out/v002_final_1920x1080_30fps.mp4","next":["render s02"],"resumeCmd":"node render.mjs --segment s02 --profile draft"}
```

Efficiency is part of quality: plan before executing, consolidate decisions once, never re-analyze what state already records, reuse approved segments/assets/research, render only changed segments, critique from light proxies and tiles (Level 1 <=2 images/round, Level 2 <=4, Level 3 <=6; individual frames only at a flagged timestamp), reserve full renders for approved versions, check dependencies and disk space before starting, and benchmark the first 30 subframes to report ETA + disk before committing to a full render. If ETA exceeds the agreed budget, drop SUB/resolution for the draft or parallelize segments before starting, not mid-render. Economy never justifies a mediocre final: it removes rework, not direction, references, or the gate.

## 1. The recipe, locked before animating

Pick one pipeline and lock it in a rules file (`docs/rules.md` or the project equivalent) before writing animation code:

- Default: one self-contained HTML file. One canvas (or SVG/DOM stage) at fixed size, one function `window.seek(t)` that paints the exact frame for time `t` in seconds. Canvas for shapes/type/particles, DOM/SVG when real UI text and layout matter, Three.js only for a real 3D moment.
- Alternatives when the project already uses them: Remotion (React/captions/maps; check its licence, it is source-available, not MIT) or HyperFrames (footage, captions, catalog blocks, editing workflows), same rules (frame = pure function of frame number/time, deterministic render, FFmpeg H.264 out). GSAP only as a paused, seeked timeline in render mode, never wall-clock. Plain seek(t) is the default; frameworks earn their dependency.
- Render contract, written down: resolution (1920x1080 16:9, 1080x1920 9:16, 1080x1080 or 1440x1440 1:1), fps (30 default, 60 for UI morphs and fast type), duration in exact seconds and beats, codec H.264 `yuv420p`, CRF 16-18, loudness at the platform/user target (about -14 LUFS default for social feeds), poster frame, versioned outputs (never overwrite the previous render).
- Format is a design input, not an export afterthought. Re-compose per aspect; never center-crop a 16:9 piece into 9:16. If several formats are required, render each from the same timeline with its own composition pass.
- Tools: Node + Playwright (Chromium) + FFmpeg + Python with numpy (librosa if analyzing a supplied track). Check they exist before promising a render; install what is missing or say plainly what blocks the render.

### Determinism rules (no exceptions in render mode)

- Frame is a pure function of `t`: `seek(t)` computes every position, size, color, opacity, and blur from `t` alone. Same `t`, same pixels, every run, in any order.
- No CSS transitions or animations, no `setTimeout`/`setInterval`, no `requestAnimationFrame` driving the render, no state carried between frames, no wall-clock reads.
- Seeded randomness only (a small PRNG with a fixed seed, or hash-of-index). Never `Math.random()` in a frame.
- Physics that must retarget (springs, drags) is closed-form in `t` (section 4), never simulated step by step.
- Fonts must be loaded before frame one (`await document.fonts.ready` in the renderer, local or embedded fonts preferred). Wrong font in frame one is a failed render.

### Minimal skeleton

```html
<canvas id="c" width="1080" height="1080"></canvas>
<script>
const cv = document.getElementById('c'), ctx = cv.getContext('2d');
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, u) => a + (b - a) * u;
// seeded noise: deterministic per index
const rand = i => { let x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

window.seek = t => {
  ctx.clearRect(0, 0, 1080, 1080);
  // every visual value below is computed from t only:
  // container geometry via track(), content alpha/blur via windows on t,
  // cursor via track() keys, particles via rand(i) + t.
  drawScene(ctx, t);
  return true;
};
window.seek(0);
</script>
```

```js
// render.mjs: node render.mjs --fps 60 --dur 14 --sub 4 --w 1080 --h 1080
import { chromium } from 'playwright';
import { spawn } from 'node:child_process';
import { mkdirSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { once } from 'node:events';
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? Number(process.argv[i + 1]) : d; };
const FPS = arg('fps', 60), DUR = arg('dur', 14), SUB = arg('sub', 4);
const W = arg('w', 1080), H = arg('h', 1080);
mkdirSync('out', { recursive: true });
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
await page.goto(pathToFileURL('index.html').href);
await page.evaluate(() => document.fonts.ready);
// subframe motion blur: render SUB steps per frame, tmix-blend, keep 1 in SUB
const vf = SUB === 1 ? "null" : `tmix=frames=${SUB},select='eq(mod(n\\,${SUB})\\,${SUB - 1})',setpts=N/${FPS}/TB`;
const ff = spawn('ffmpeg', ['-y', '-f', 'image2pipe', '-framerate', String(FPS * SUB), '-i', '-',
  '-vf', vf, '-r', String(FPS), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p',
  'out/silent.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
const finished = once(ff, 'close');
ff.stdin.on('error', err => console.error(err.message));
try {
const total = Math.round(DUR * FPS * SUB);
for (let i = 0; i < total; i++) {
  await page.evaluate(t => window.seek(t), i / (FPS * SUB));
  const png = await page.locator('#c').screenshot({ type: 'png' });
  if (!ff.stdin.write(png)) await once(ff.stdin, 'drain');
}
ff.stdin.end();
const [code] = await finished;
if (code !== 0) throw new Error('FFmpeg failed: ' + code);
} finally {
  if (!ff.stdin.writableEnded) ff.kill();
  await browser.close();
}
```

Then mux sound (section 6) into `out/final.mp4`. A scrub/debug view (slider calling `seek(t)`, half-speed playback) is worth building for complex pieces; complex motion is inspected slowed down, not only at full speed.

## 2. Brief, inputs, and real material

No brief, no animation. Write it short and concrete before code:

- Film in one line: what the viewer must feel and remember after one watch. One message; if it can be said in 6 seconds, do not take 30. One visual idea per shot/state.
- Audience, platform, format(s), duration, template choice (section 7), loop or signature ending.
- Creative direction before template or code (Level 2-3 mandatory, Level 1 one line): objective and single message, audience, concept in one sentence (visual metaphor + narrative arc hook -> tension/proof -> payoff), visual identity (palette hex, type, motif), audiovisual language (camera, depth, texture, transition strategy, sound treatment), rhythm/pacing regime (section 3), two looks to avoid for this piece, and one styleframe per act. Templates supply timing only, never palette, type, or concept; subject reference and brand override template defaults. This direction is locked in the rules/state file and stays consistent across versions; a direction change is a recorded decision with a reason, never silent drift between renders.
- Motion personality in one word (calm, premium, playful, energetic, trustworthy) and three constants for the whole piece: one spring family, three durations (quick / standard / slow), one entrance pattern. Personality is a few coherent repeated behaviors, not a different effect per element. One display font, one UI font, one accent color unless the brief says otherwise.
- Inputs to collect or ask for, template style: product + URL, 8-12 UI states or shots that tell the story, the real data shown in each, brand colors (exact hex) + fonts, a reference (frame, video, or image folder), music (supplied track or "synthesize"), required formats. If an input is missing and cannot be found, ask or state the assumption in the brief; never silently invent it.
- Real material only: real logo, palette, typefaces, screenshots, copy, numbers. For a product, visit its pages first, save real screenshots/logo/colors/fonts to `./assets`, and list what you found before animating. Crop and animate the real UI; a UI redrawn from imagination is fake, and a screen recording with no choreography is boring. Screenshot route, in order: live browser/Playwright capture of the real product, the subject's own press/asset kit, a screen recording the user supplies. A schematic redraw is allowed only when every route is truly unavailable, must be labeled schematic in the report, and counts as a measured deviation, not as real UI. Never invent UI, numbers, testimonials, prices, or screens. A proof number appears only if real and sourced; if none exists, skip it.
- Subject reference research, mandatory before rendering: according to the subject and format, research beautiful reference videos/sites for that subject: the subject's own official films/pages when they exist, plus the best-in-category motion (aim for 2-3 strong references when available: brand films, product launches, social clips, explainers at award/best-in-class level, never generic template packs or AI-motion galleries by default). Watch them whole, not thumbnails or descriptions. At least one external best-in-category film must actually be watched whole (downloaded or streamed, frames extracted) whenever the network allows it; search results and the archived corpus alone do not satisfy this when external references are reachable. The subject's official site/pages must be viewed visually with screenshots, not read as text only; text-only reading is recorded as a deviation, never as viewing. Reference deconstruction per reference: extract frames every 0.5s (`ffmpeg -i ref.mp4 -vf fps=2 ref_%03d.png`) plus transition strips, write its grammar in `docs/style_guide.md` (palette hex, type family/weight/spacing, shot lengths, overlap, transition types, camera moves, texture/grain, how text enters and exits, sound hits), then write the shot list in that grammar. List what is taken (pacing, type, palette discipline, transitions) and which real material carries the film (logos, characters, posters, footage, screenshots) with its rights route and credit. Real material, rights-aware, no blanket ban (beauty needs real material): prefer, in order, material the user owns or provides; the subject's official press kit, brand assets or official embeds; licensed stock, fonts and icons; then, for a clearly labeled demo, fan study or concept, official posters, screenshots and photos with source credit beside the work. Commercial, client or monetized public use of third-party brand, artwork, photos, posters, footage or copy requires rights or permission; a demo label does not create rights, so unclear rights means ask or swap before commercial publishing. Never pass someone else's work off as your own, remove watermarks or credits, or imply endorsement. Transfer the principles (rhythm, hierarchy, color discipline, media treatment, motion) into the subject's own page or film. If research is offline or a reference cannot be opened/watched, say so plainly, use this repo's archived corpus/examples, and never claim it was watched. Skipping subject reference research means the piece is not done, however smooth the render. First actions, in order, no exceptions: (0) search this repo's reference catalog first (`references/` when on disk: grep subject/format tags in `by-subject.md`, `sources.md`, `archived.md`) and name fitting entries; catalog is a pointer, never proof of watching, and a miss means web research plus proposing a new entry; (1) research and watch the subject references and this repo's archived examples that fit the format (`examples/strava-motion-example.mp4` and the @mpz_criativo corpus in `examples/mpz-criativo/`, paths relative to this skill's folder, when they are on disk); (2) extract frames/contact sheets and write the grammar; (3) show that proof to the person. Creating any animation code, HTML, or render file before steps 1-3 are visibly done is a failed run, however good the result looks. Opening only the subject's own site or page the user sent does not count as reference research. Name one primary reference (pacing/camera) and up to two secondary (type, color, sound); list three things taken and three explicitly not copied, including camera moves, composition, hierarchy, depth and sound sync extracted as numbers/decisions, not adjectives. Archived corpus examples are used only when they match subject/format. Negative references (what this piece must not look like) are named when the genre is crowded. Show grammar + frames and record approval, waiver, or deviation before coding. Proof, not promises: before rendering, show the person the research log with each reference link, the extracted frames/contact sheet per reference, and the written grammar; no visible proof means it did not happen, and rendering starts only after that proof exists. The same proof rule covers this repo's archived example videos: open and watch them, extract frames, and name what was taken from each; having the files in the repo is not having seen them.
- Persist consistency so the next video matches without re-briefing: rules file (render contract, bans, sound, gate), brand/spec file, and for character work a character bible (angles, proportions, expressions).

## 3. Beat grid and timing chart, before code

Design time on a grid. Changing a table row is cheap; re-rendering is not.

- Default grid: 120 BPM = 0.5s per beat. 7 bars = 28 beats = 14s; 8 bars = 32 beats = 16s. Showreels often run 128 BPM. Adjust BPM to the piece, but keep a grid, and state duration in beats as well as seconds.
- Beat activity follows the pacing regime chosen in the brief (below), and the gate judges against that regime, never a universal every-beat rule. Fluid-social/showreel: something happens on every beat, big moments on downbeats (every 4th beat), half-beats carry secondary motion (stagger steps, cursor clicks, type words); an empty beat there is dead time and fails. Calm/premium: deliberate pauses and still holds declared in the storyboard (with duration and reason: readability, weight, breath before payoff) are part of the rhythm and pass; only undeclared dead time, or a pause longer than declared, fails.
- Shot/state economy: a new visual every 2-4 seconds in a showreel (about 5-7 shots in 15s); a UI morph changes state every 1-2 beats. Hold each idea long enough to read at phone size. Fast reads as energy; slow reads as trust (finance, security, premium). Match pace to message weight.
- The timing chart is a table written and approved before animation code: bar.beat, time (s), shot/state, what changes, cursor/camera action, sound cue. Show it to the user when they are directing; at minimum write it to `docs/shotlist.md` and build against it row by row.
- Loop discipline when looping: first frame equals last frame, including cursor position and cursor speed, or the loop stutters. Design the last state to resolve into the first.
- Pacing regime, chosen in the brief and named in the gate report: fluid-social (section 5A numbers, new beat <=2s), showreel (new visual every 2-4s), or calm/premium (longer readable holds, drift optional, deliberate stillness allowed). The gate judges against the chosen regime; pushing a calm piece into wiggle to satisfy a social number is a defect, and a social piece sagging into calm holds is a defect.
- Storyboard before code (Level 2-3; Level 1 timing chart suffices): one styleframe per shot plus one mid-transition frame per hand-off, each row carrying narrative objective, duration, composition/framing, verbatim on-screen text, visual elements with asset source, movement, camera move, entrance and exit windows, hold time, continuity with the next shot, transition type with its motivation, and sound events. No animation code until storyboard + timing chart are shown; approval or explicit waiver is recorded in state. The storyboard is where repetitive compositions, dead stretches, and unmotivated direction changes are killed cheaply, before they cost renders.
- Pacing equals comprehension. Narration and animation move in lockstep; never rush or drag. Feedback motion is brief and precise; an effect delightful once can annoy at the fiftieth viewing, so judge after repeated views, not first novelty.

## 4. Springs and easing, closed-form

Cheap motion slides from A to B on a fixed curve. Expensive motion has weight: it accelerates, overshoots a hair, and settles. That is a spring, and in a deterministic renderer it must be a pure function of elapsed time.

```js
// Damped spring 0 -> 1 as a pure function of tau (seconds since the change).
// k = stiffness, d = damping. Stiffer = snappy (buttons, toggles);
// softer = heavy (big type, logos, container morphs).
function spring(tau, k = 170, d = 26) {
  if (tau <= 0) return 0;
  const w0 = Math.sqrt(k), z = d / (2 * w0);
  if (z < 1) {
    const wd = w0 * Math.sqrt(1 - z * z);
    return 1 - Math.exp(-z * w0 * tau) *
      (Math.cos(wd * tau) + (z * w0 / wd) * Math.sin(wd * tau));
  }
  if (z > 1) {
    const r = Math.sqrt(z*z - 1);
    const slow = -w0 / (z + r), fast = -w0 * (z + r);
    return 1 - (fast*Math.exp(slow*tau) - slow*Math.exp(fast*tau)) / (fast - slow);
  }
  return 1 - Math.exp(-w0 * tau) * (1 + w0 * tau);
}
// A value with many targets: sum one spring per change, each starting at
// its own key time. Never restart a spring; stacking keeps velocity
// continuous through retargets and stays a pure function of t.
// keys: [[time, value], ...] sorted by time.
function track(t, keys, k = 170, d = 26) {
  let v = keys[0][1];
  for (let i = 1; i < keys.length; i++)
    v += (keys[i][1] - keys[i - 1][1]) * spring(t - keys[i][0], k, d);
  return v;
}
```

Rules that make it feel right:

- Everything animated goes through `track()` or `spring()`: container width/height/radius/fill, camera zoom/pan, cursor position, type rise, chart draw-on, counters. Replace easing curves with springs; keep ease-out/ease-in/ease-in-out only for opacity/blur ramps and deliberate linear motion (loops, tickers, constant rotation, progress scrub).
- Springs drive spatial values; the section 5A cubic-beziers are the measured equivalent for opacity/blur/offset ramps when a spring would overshoot. Never mix both on the same property.
- Tiny overshoot at most on UI; none on type. Overshoot and elastic are seasoning for playful brands and poison for finance/trust. Bouncy easing is a tone choice: playful brands and user requests may use it, finance/trust defaults avoid it (section 9). Spatial values may overshoot a hair; color and opacity never bounce, they ramp and settle.
- Velocity continuity: a value that changes target mid-flight carries its velocity through the reversal. Stacked springs give this for free; a restarted tween or a velocity reset reads as a mechanical cut and fails the gate.
- Edges on different springs: a tab indicator or toggle knob stretches because its leading edge rides a stiffer spring than its trailing edge (or the knob's width is a spring of its own). Same trick for a slider thumb dragged past max: it stretches, then springs back on release from wherever it was.
- Drags are direct manipulation: while the cursor is held, the value is computed from cursor position, not from a tween. On release it springs from the release value and velocity.
- Feedback originates from its cause: a ripple spreads from the touch point, a card grows from where it was tapped, press scale about 0.97, never scale from 0. Generic center-based scale feels stiff.
- At boundaries, rubber-band: resistance grows past the edge. A hard stop reads as frozen.
- Coordinate properties as one physical event: scale, opacity, blur, rotation, brightness, and offset support the same story. The container morph: one element changes size, corner radius, and fill while content swaps behind a short blur (old content blurs out over about 6 frames at 60fps, new content blurs in from about 8px to 0 starting about 5 frames later; scale these to your fps).
- Kinetic text that materializes: quick opacity ramp + blur resolving to sharp + small spring rise, about 0.9s for hero text, supporting text fading in over about 0.2s. Prevent settling jitter on spring-driven text (snap when |velocity| and |offset| are both tiny).
- Comfort: slow major brightness changes so eyes can adapt; avoid sustained oscillation near 0.2 Hz (one cycle per 5s) at large amplitude; keep a stationary frame of reference when surrounding movement could make viewers feel they are moving; camera movement slow and predictable, no fast turns or large objects rushing past close.

## 5. Choreography, type, and composition

- Overlap exits and entrances by default (hard cuts and settle-then-next are valid punctuation when the user or genre asks): the next card, line of type, or scene starts entering while the previous is still leaving. Avoid accidental dead gaps; a hard cut where a morph preserves identity, or settle-then-next, reads dead when unintended and sharp when deliberate. Overlap is the fluid signature: outgoing slides/blurs/scales away as incoming rises into the same space, shared elements carry across, background texture persists so scenes feel like one space, not slides.
- One hero action at a time. Elements enter in hierarchy order, staggered, never everything fading in together. Everything-at-once is the amateur tell. Stagger by distributing a fixed total duration across elements; do not let each added element extend the sequence, and verify each still registers.
- Animate the important thing more than everything around it. Blur, transparency, and lower contrast push secondary material back; contrast, sharpness, and motion pull attention forward. Peripheral motion attracts disproportionate attention: keep sustained important content near the center, slightly below the natural sightline; large moving objects get more translucent and lower contrast.
- Move the composition between shots (left, right, center, scale change) so each moment is a new shot, not a static slide with things wiggling. Negative space and a plain background make type and illustration pop. Dot-grids, hairline rules, and data-viz fields are the showreel texture of this style; use them as structure, not decoration.
- Form equals meaning: the motion itself says the thing. A frame growing small to big, a word stretching to perform its verb, a number rotating backward to go back in time, one shape becoming the product. If motion only decorates, cut it.
- Transitions preserve identity: a selected card morphing into its destination explains where the new view came from. "One container never cuts" is the workhorse (template B). A transition communicates what changed and why; if movement carries no information, fade out, relocate, fade in. Keep directional logic coherent between entrance and exit. Cuts are a deliberate beat accent, not a default: cuts where a morph would preserve identity, and morphs where a cut would give energy, are both unmotivated.
- Kinetic type is a visual actor, not a caption: big, legible, few words, moving on the beat. Hook text five words or fewer, huge. Limit on-screen text ruthlessly; if the viewer must read a paragraph, the motion failed. Selective emphasis beats glyph-by-glyph (animate the meaningful words; glyph-by-glyph gets weak when many glyphs divide the duration). Line-by-line is calm and legible but rhythm shifts with line count and localization; test with real text lengths. Display face for headlines, UI face for interface text. Check legibility at final size on a phone, not only on a desktop monitor.
- Depth cues agree: relative size, occlusion, shadow, texture density, blur, familiar size, and motion imply the same depth. Material is neutral: solid or glass per subject/user request, neither mandated nor banned, not unexamined filler; check contrast, performance and legibility. Blur is a hierarchy tool, not decoration everywhere.
- Interface motion (when the deliverable is UI, not video): purposeful and interruptible, start/reverse/cancel midway without broken state; reduce or remove animation on actions repeated often (100+/day, keyboard paths); reduced-motion fallback replaces travel/scale with a short crossfade and keeps final state and meaning.

## 5A. Fluid social motion: the measured grammar (19-video corpus)

What separates professional social motion from the amateur AI look is not
effects, it is hand-off discipline. These defaults were measured frame by
frame across 19 reference videos by @mpz_criativo (616s total, 4fps extraction
plus 10fps transition strips; corpus and pattern counts in
`examples/mpz-criativo/README.md`). Start from these numbers,
then tune to the brief; do not start from zero and eyeball.

### The one-canvas world

Build one continuous world, not a slide deck. Scenes are rooms placed in world
coordinates (type block here, phone card there, chat stack further on); a
camera (`track()` on x/y/log-zoom, section 4) travels between rooms. This is
the code equivalent of the null + camera rig the reference tutorials show on
screen, and it is why their cuts disappear: the camera move, velocity, and
blur hide the seam. A surviving anchor sells the same space: a pill, mascot,
status bar, chat bubble, or anchor word that stays while everything around it
changes (13/19 videos). Give every piece one anchor and never cut it away
without a morph.
Camera grammar, declared per sequence: shot scale per room with a scale progression (wide -> detail -> payoff, not the same framing repeated), at least two depth planes moving at different parallax rates, one screen direction per sequence (reverse only on a beat accent), anticipation and follow-through on hero moves, secondary motion supporting the hero, and match-on-action where identity survives. Every transition names its motivation: identity, cause, scale, or punctuation. A transition with no motivation is replaced, however smooth. Variety of framing is planned in the storyboard: same composition with different text is a slide deck, and fails the variety check however fluid the hand-offs are.

### Numeric defaults (measured, then tune)

| Knob | Default | Measured range / notes |
|---|---|---|
| Exit/entrance overlap | 300ms | 200-500ms standard; morphs 400-900ms; hero type up to ~1s. Zero overlap as deliberate punctuation (inversion, gag, user direction), not by accident |
| Entrance duration | 450ms | 350-600ms, extreme ease-out `cubic-bezier(.16,1,.3,1)` or spring k 170-260; most distance covered in the first third |
| Exit duration | 320ms | 250-450ms, ease-in `cubic-bezier(.7,0,.84,0)`, accelerates away; exit direction = entrance direction of the next element |
| Word stagger | 140ms | 80-250ms; with voiceover follow speaking pace 150-400ms, text lands 200-400ms before the spoken word finishes |
| Letter stagger (hero word only) | 45ms | 30-60ms, random order allowed; sentences animate by word/line, almost never by letter |
| Card/notification stagger | 260ms | 200-500ms, each card slightly rotated/offset so the pile reads as depth |
| Readable hold | 0.7s | 0.5-1.0s normal beat; punchline/end card 1.5-2.5s; hook readable inside the first 0.5-1.0s |
| Entrance blur | 12px at 1080 wide | 8-16px resolving to 0 as it settles; sharp = settled, blurred = in transit. Blur is the transition glue, not decoration |
| Entrance scale | from 0.94 | 0.92-1.08 for cards/type; hero moments enter giant and blurred (1.5-3x) and shrink to rest |
| Rotation settle | 3deg | 2-6deg initial tilt un-rotating to 0; cards in a pile keep 1-4deg residual tilt |
| Overshoot | 3% | 2-5% on pops/counters, none on body type; bounce easing only when tone/user asks |
| Hold drift | scale 1.00→1.03 | slow push/pan/parallax through holds by default; a pre-declared intentional still/end card (declared-hold budget, gate section) may hold clean instead; an undeclared frozen hold is a dead frame |
| Near-static frames | undeclared under 5% | cap applies to undeclared dead time only; pre-declared holds/end card within their declared budget are measured and reported separately and excluded from the cap (gate section); frame-diff 2-4% undeclared in the best pieces; a tutorial-style 23% undeclared reads as sagging |
| New visual beat | every 0.7-2s | social pieces change something at least every 2s outside pre-declared holds/end card within budget; a 5s undeclared static stretch fails |
| Sound hit vs visual landing | within 50ms | hits land on arrivals, not departures |

### Choreography rules from the corpus

- Overlap is the transition (19/19). Incoming starts before outgoing ends;
  mid-transition frames show both. Write both windows in the timing chart.
  A white/black gap beat, a settled pause, then a cut is the amateur tell.
- Couple the properties: blur + scale + rotation + opacity + offset move as
  one physical event with the same easing family. One property animating alone
  (a plain fade, a plain slide) reads cheap.
- Kinetic type at speaking pace (15/19): word by word, lowercase bold is the
  house voice of this style, keyword in the single accent color, sentence
  edited in place around an anchor word that never moves ("qualidade ≠
  resolução" becoming "qualidade de um filme"). Ghost echo: an oversized,
  near-background copy of the word behind the small sharp one. Self-drawing
  underline, arrow, or ring under/around the keyword, drawn in 300-500ms.
- Small type, huge negative space (14/19): kinetic body type about 3-6% of
  frame height in 16:9, 4-7% in 9:16; hero word 10-20%. Hierarchy by size and
  opacity, not by boxes. But legibility floor: if it cannot be read at phone
  size, it is too small, however stylish. Safe margins about 6-8% of width;
  in 9:16 keep meaning out of the top 8% and bottom 18% (platform UI).
- Real UI is the stage (15/19): app screens, chat bubbles, notifications,
  editor timelines, tilted 3D phone. Camera travels over the UI; pull-back
  turns a screen into a floating card; cards stack and pile with stagger
  (notifications accumulating is a story beat, not clutter). State changes
  tell the story: badge counts 3→99+, call declined, price clicked, ring
  fills and turns green. Counters count fluidly, one interpolated value.
- Scale is the transition (10/19): card shrinks into an app icon, pill becomes
  an avatar, balloon becomes the sentence, logo enters giant-blurred and
  shrinks to rest. Match-cut morphs beat fades whenever identity survives.
- Cursor/hand is an actor (11/19): it clicks, drags the crop, highlights the
  word, and its arrival is the sound hit. A cursor that only points is dead.
- One accent at a time is the measured corpus default (16/19), not a law; multi-accent brand systems keep their palette over black, white, or a void ground; color is
  state (accent = new/active, neutral = settled). Oversized blurred shapes
  cropped by the frame edge give parallax depth cheaply.
- Fluidity is not fps: reference pieces at 12-18fps read fluid because of
  overlap + directional motion blur + extreme easing. Render 30fps default,
  60 for fast type, but never expect fps to rescue zero overlap or linear
  easing. Deliberate low-fps (quantized time, wiggle) is a style only with
  blur carrying it.
- Loop with a hidden seam: status bar, anchor, or a black frame covers the
  join; first and last frames match including drift velocity.

### White / minimalist pieces need more motion discipline, not less

A white or near-white ground removes every crutch: no glow, no texture, no
dark void to hide a dead hold in. Minimalist therefore raises the bar:

- Every hold carries a visible anchor: ghost word behind the sharp type, a
  surviving pill/card/logo, hairline grid, or oversized cropped shape giving
  parallax. Small type alone in empty white is lost, not minimal.
- Camera or anchor moves through every hold (push, pan, drift, squash),
  except a pre-declared intentional still/end card within its declared
  budget (gate section); an undeclared static white frame with fading
  text is a slide, and fails.
- Type scale floor at 1080x1920: hero word at least 140px, headline at
  least 72px, body/kinetic line at least 44px, UI labels at least 32px.
  Below that it is decoration, however clean. Scale floors proportionally
  for other resolutions; never shrink type to fit more words, cut words.
- Composition occupancy: the hero group (type + anchor + card) fills at
  least 55% of frame width and sits on a deliberate grid line, not dead
  center by default. Negative space is composed around a large subject;
  it is not leftover emptiness around a small one.
- Transitions still couple blur + scale + rotation + offset. On white,
  alpha-only fades are even more visible as cheap; pre-render blurred
  sprites or ghost copies if live blur is slow, but the blur must read.

### Anti-patterns measured in the corpus (do not copy)

Dead black/white tails, strobe frames, typos in hero text, a repeated
showcase loop as filler, a silent padding tail, a sagging middle with hard
meme cuts, white-gap beats, phone-illegible type. Proofread hero text like
code; trim the tail; every second earns its place or is cut.

## 6. Sound: measured, placed by peak, same beat table

Music, effects, and picture are scored to one beat grid. Two routes, both measured, never eyeballed:

- Supplied track (only music you have rights to; royalty-free near the target BPM or the client's own): analyze it and emit `beats.json` (BPM, beats, downbeats, hits), then retime animation to it. Start the piece on a downbeat.
- Synthesized track: compose original music in code at a fixed BPM (numpy/soundfile or WebAudio offline), triggered by the same beat numbers as the picture so sync cannot drift. Kick = low sine pitch-dropping fast; hat/snare/whoosh = shaped filtered noise; chords = a few detuned saws; sidechain-duck the bed on every kick; a deliberate ~0.1s of near-silence before the final hit makes the drop land.

```python
# beats.py: python beats.py song.wav > beats.json   (needs librosa + numpy)
import sys, json, numpy as np, librosa
y, sr = librosa.load(sys.argv[1], sr=None, mono=True)
tempo, frames = librosa.beat.beat_track(y=y, sr=sr, units="frames")
beats = librosa.frames_to_time(frames, sr=sr).round(3).tolist()
onset = librosa.onset.onset_strength(y=y, sr=sr)
peaks = librosa.util.peak_pick(onset, pre_max=3, post_max=3, pre_avg=3,
                               post_avg=5, delta=0.5, wait=10)
json.dump({"bpm": float(np.atleast_1d(tempo)[0]), "beats": beats,
           "downbeats": beats[::4],
           "hits": librosa.frames_to_time(peaks, sr=sr).round(3).tolist()},
          sys.stdout, indent=1)
```

- Do not trust an automatic beat grid blindly: verify the downbeat and the drop yourself (bass energy per bar; the drop is the bar where low-end energy jumps). A grid two beats off puts every hit in the wrong place.
- Place every sound effect by its measured peak, not its file start: find the sample peak, then start the clip so the peak lands on the target beat. SFX are punctuation, subtle and on-beat: click on cursor press, whoosh on container morph, thump on logo landing, pop when text lands. The more synchronized version usually becomes more subtle, not louder.
- SFX sourcing route, real recordings first, synthesized beeps last (adapted with credit from @larasantana.ia, TikTok 2026, and the tools' own docs): an agent that cannot hear defaults to horrible synth tones, so source in this order. (1) Openverse API, `GET https://api.openverse.org/v1/audio/?q=whoosh&category=sound_effect&length=shortest&license=cc0&page_size=15`, no key or login (anonymous about 20/min, 200/day), 5M+ openly licensed files from Freesound/Wikimedia/Jamendo; English query words work best, effects under ~2s, prefer Freesound. License is per file and Openverse does not verify it: `license=cc0` first, `license_type=commercial` (CC BY/BY-SA) only with the attribution string kept, never NC for commercial/brand work, and confirm the license on `foreign_landing_url` before client use. Every downloaded sound gets a `sfx/CREDITS.md` entry at download time: title, creator, license, source page, date. (2) Placement on the exact frame: read the cue list/timeline (typed events, `data-start`, or frame analysis of a bare render), place each recording by measured peak on its cue frame at editor level (under voice about -10 to -6 dB, whoosh started ~0.2s early so its peak lands on the cut), music and voice untouched, and deliver a separate `*_sfx_track.wav` plus a cue report so the mix can be remixed. The Clipwing `real-sfx` skill (MIT scripts, 78 CC0 UI cues with `--uisfx`, ships no library: point it at the Openverse downloads) is the ready-made route; install from source, never vendor it. (3) Missing sound, generate in code instead of settling: Leonxlnx `earshot` (open source, CPU-only, install from GitHub, the PyPI name is another project) renders SFX from a code catalogue/kit (`earshot sfx render whoosh_fast/crisp -o w.wav --dur 0.8 --apex 0.32`, `earshot kit` for a whole film kit with measured onset/peak per take) and can listen to and judge a candidate sound the agent cannot hear. Ask before installing/downloading models, same as the voice rule; the no-model sfx/kit route needs no download. A cue with no fitting real or generated sound is cut, not filled with a cheap tone.
- Cue list: every SFX written in the timing chart with its beat and peak time before mixing. Audio contract in the render contract: sample rate, channels, AAC bitrate/profile, stems kept (voice/music/SFX separate until final mux), head/tail silence declared, no `-shortest` truncation of reverb tails (pad/trim explicitly), A/V duration difference and AAC priming/start_time checked on the final file, mono compatibility checked (phone speaker), and silence/missing-channel detection in the gate. Mix numbers, not adjectives: music under voice ducked by a stated amount with attack/release, SFX level stated relative to voice or full scale, limiter before loudnorm, intersample clipping checked. Sync tolerance is one number: hits within 50ms of the visual landing, rounded to the nearest frame; the 100ms onset check below is the audit of the finished file, not a second target. Mix to -14 LUFS with two-pass loudnorm, never single-pass guessing: pass 1 measures (`ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -`), pass 2 applies the measured values (`loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=..:measured_TP=..:measured_LRA=..:measured_thresh=..:offset=..:linear=true`) to `out/audio.m4a`; verify the final muxed file at -14 +/-0.5 LUFS integrated, true peak at or under -1.5 dBTP, both numbers in the gate report, then mux: `ffmpeg -i out/silent.mp4 -i out/audio.m4a -c:v copy -c:a copy -movflags +faststart out/final.mp4`.
- Loudnorm fallback, when a dynamic/single-pass loudnorm (or the first apply) misses the target by more than +/-0.5 LUFS or breaches true peak: do not re-guess gain; run two-pass measured loudnorm. Pass 1 measures the mix and prints JSON (`ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -`); pass 2 feeds those measurements back verbatim (`loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=<input_i>:measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:offset=<target_offset>:linear=true`). If `linear=true` cannot reach the target without breaching TP, FFmpeg silently falls back to dynamic mode: then lower the pre-loudnorm peak (limiter/compression on the mix, or a lower TP target) and repeat both passes from the new mix, never ship the dynamic result unmeasured. After muxing, verify the final file itself: integrated loudness and true peak re-measured on the muxed MP4 (`loudnorm=...:print_format=json` or `ebur128=peak=true`), both numbers in the gate report; still outside tolerance after one measured re-pass means re-mix or report BLOCKED DRAFT with the measured numbers. Unless a human actually listened, the report says `audio measured, not heard`.
- Voice, when used, is soft, human, well paced, aligned with animation, never fighting it. Narration reliability, when narration exists: script locked and approved before generation (pronunciation of names, numbers, acronyms written phonetically where needed), language and pace checked, generated audio verified against the script word by word (ASR or forced alignment; missing/repeated/swapped words fail), phrase heads/tails never clipped, chunk joins click-free, breath/silence trimmed deliberately, word timestamps come from alignment, not estimation, and voice cloning requires the voice owner's consent, not only download permission. Respect the user's choice on narration, music, captions, and SFX; captions present for spoken words, checked in the gate. Flat generic AI voiceover usually lowers perceived quality; if the user chooses it, direct it well. The piece must still read muted, because most feeds autoplay muted; captions for any spoken words; important information never depends on motion or sound alone.
- Narration/voice: when the piece has narration or a spoken voice, use a very good audio model. If ElevenLabs is available to the person (account/API key already set up), offer it first, with their permission; the user may choose another voice route. If not, generate the voice audio locally on the user's machine, but only if the person allows it. First read the machine's config (GPU model and VRAM, RAM, CPU, free disk, OS) and pick the best local model that machine can actually run well, then ask before downloading or running it, naming the model, its size, and that generation stays local. Examples of the current local tier, recheck what is best when you use this: Chatterbox Multilingual (near-ElevenLabs quality, zero-shot voice cloning from a few seconds, many languages including Portuguese, MIT, wants a real GPU around 4-6 GB VRAM); Kokoro-82M (about 300 MB, Apache 2.0, preset voices only, no cloning, runs on CPU, the pick for weak machines); F5-TTS sounds strong but its weights are non-commercial, so never for client/commercial work. A discrete GPU with 8 GB VRAM runs the top tier; CPU-only or low RAM gets the light tier; never pick a model the machine will crawl or OOM on. Never install or run it silently, and never send the script or voice samples to ElevenLabs or any cloud TTS without explicit permission. If the person declines both, use their supplied recording or a route they approve; do not fall back to a flat generic AI voiceover.
- Listen to the finished track before calling the render done: synced hits on paper are not good audio. Waveform/spectrogram checks clipping and levels; they do not judge harshness, cheapness, pronunciation, or naturalness. If the agent cannot actually hear, the report says `audio measured, not heard` in the gate section (not buried in an appendix), and narration or a client delivery gets a human listen checkpoint before PASS. Never claim audio was heard when only metrics were analyzed. Prefer a licensed track the user has rights to over a synthesized bed that sounds bad.
- Soundtrack sync-check, measured: declare every cut and in-scene hit as a cue, then check the final file: each cue lands within about 100ms of a strong audio onset (a cut into silence counts as landing), and loudness jump into the cue stays under about +6 dB versus the second before, or it reads as a startle. Mark cuts with harmony, not volume: scene walks to the dominant, cut arrives on the tonic; +3 to +5 dB with a chord change reads as a clean edit, +7 to +10 dB is a jump scare. Tempo map: each scene a whole number of bars so cuts land on downbeats; bring layers in one or two per bar; a bar of silence before the payoff is the strongest beat. Fix and re-check until it passes, or name each remaining startle as a deliberate stinger.

## 7. Seven executable templates

Pick the template in the brief. A-B include timing charts; C-G require the same chart and storyboard filled in with the real subject before coding. Durations are integral beats: 128 BPM x 32 beats = 15.0s; 120 BPM x 28 beats (7 bars) = 14.0s; 120 BPM x 40 beats = 20.0s.

### A. 15s showreel (the viral format)

Genre: fast cuts on the beat, a new technique every shot, best work first, clean memorable final frame. 128 BPM, 32 beats, 1920x1080 (or 1080x1920 re-composed), 60fps. Cream/off-white or black ground, heavy black type, one accent (red/orange dominate the corpus), dot-grid or hairline texture. A timecode/frame-counter HUD is a signature of the style; keep it minimal and legible or drop it, never corner-label clutter.

| Beat | Time | Shot | What happens | Sound |
|---|---|---|---|---|
| 1-4 | 0.00-1.88 | Hook | One striking image in the first second: huge kinetic word or shape pop (back-easing), dot-grid field reacting on each beat | Kick + pop on beat 1, riser |
| 5-8 | 1.88-3.75 | Kinetic type | Word rows tile/ripple, outlined repeats, selective emphasis word springs in, others enter simply | Plucks on half-beats |
| 9-12 | 3.75-5.63 | Shape play | One outline morphs circle to square to triangle to star (sample outline as ~240 points, interpolate corresponding points) | Whoosh per morph |
| 13-16 | 5.63-7.50 | Fake 3D / data-viz | Receding dot grid, wireframe tunnel/cube or voxel field, hand-rolled perspective, camera push | Bass enters on downbeat 13 |
| 17-20 | 7.50-9.38 | Easing/graph moment | The spring curve draws itself, a dot rides it, UI bar fills; or chart draws itself with tooltip | Clicks on curve points |
| 21-24 | 9.38-11.25 | Particle finale build | Particles (about 1,400-5,000, seeded) converge toward sampled glyph points of the key word | Snare build, then ~0.1s silence |
| 25-28 | 11.25-13.13 | Payoff | Word/logo lands on the drop, accent flash once, composition locks | Drop hit on beat 25 |
| 29-32 | 13.13-15.00 | Signature end card | Name/logo + one line, held clean; last frame equals first frame if looping | Resolve chord, tail out |

Technique notes: particle text = render the word offscreen, sample points from glyph alpha, spring each particle to its point with seeded stagger. Glitch, if used, is RGB channel split + horizontal slice displacement for 2-4 frames on a beat, never sustained. Film grain repositioned every frame (seeded by frame index) + vignette is the finish; grain that sits still reads as dirt on the lens.

### B. One-shape UI morph (the loop)

Genre: one container never cuts. The same element morphs size, radius, and fill through 8-12 UI states while content swaps behind a short blur; a cursor drives every change with real clicks, drags, and typing; camera zooms so each state fills the frame; last frame equals first, cursor position and speed included. 120 BPM, 7 bars, 14s, square 1080x1080 or 1440x1440, 60fps, light warm-gray canvas, black/white components, one accent, one clean UI font.

Inputs first (ask, do not invent): the 8-12 states, the real data in each, brand colors/fonts or pure black-and-white plus one accent, track or synthesize. Show the state list on the beat grid before writing code.

| Beat | Time | State | Morph + cursor action | Sound |
|---|---|---|---|---|
| 1-2 | 0.00-1.00 | Button | Pill button at rest (loop frame); cursor enters, hovers, press scale 0.97, click ripple from touch point | Click on beat 2 |
| 3-4 | 1.00-2.00 | Loader | Pill shrinks to circle, spinner arc draws; content leaves before morph, spinner enters after | Soft tick loop |
| 5-6 | 2.00-3.00 | Check | Circle pops (tiny overshoot), check stroke draws itself | Pop on beat 5 |
| 7-10 | 3.00-5.00 | Player | Container widens to music player; play morphs to pause on cursor click; progress bar scrubs under cursor drag | Music bed audible, click |
| 11-14 | 5.00-7.00 | Slider | Player collapses to volume slider; cursor drags past max, thumb stretches (edges on different springs), release springs back | Drag ticks |
| 15-16 | 7.00-8.00 | Toggle | Slider becomes toggle track; knob flips on the beat, stretches mid-flight | Switch click on beat 15 |
| 17-20 | 8.00-10.00 | Tabs to chart | Knob becomes morphing tab indicator, tabs open into a chart that draws itself, cursor hover shows tooltip | Whoosh, hover tick |
| 21-24 | 10.00-12.00 | Command palette | Chart collapses to a command bar; cursor clicks, text types to filter, enter | Key clicks, enter thump |
| 25-26 | 12.00-13.00 | Toast | Palette resolves to a toast notification, holds readable | Notification pop |
| 27-28 | 13.00-14.00 | Button | Toast morphs back to the opening pill; cursor exits to its frame-one position and speed | Resolve, loop |

Build rules for this template: container geometry (x, y, w, h, radius, fill) is `track()` keys per state; content alpha/blur windows sit inside each state (enter after the container starts morphing, leave before the next morph, or text overlaps); never fade black directly into the accent color, move an accent element between states instead; camera scale is a `track()` that keeps the active state frame-filling without clipping; icon strokes matched in weight; no gradients on UI chrome, no glow.

### C. Product launch film

Genre: showreel energy, real product. 15-20s (120 BPM, 30-40 beats), format per platform, re-composed per aspect.

1. Gather first: visit the product pages, save real screenshots, logo, colors, fonts to `./assets`, list what you found. Never redraw the UI from imagination; crop and animate the real thing. If no real asset exists for a claim, the claim does not appear.
   Capture spec per screen: viewport, device scale >=2x, theme, seeded/real data state, PII removed, browser chrome decision, source URL + date logged in state. Every feature claim maps to the exact screen/action that proves it; demonstrate the interaction and its result, never only name the feature. Screenshot integrity: never cut, morph, or re-layout real UI into states the product does not have; conceptual assembly/morphs are labeled `concept` inside the frame, and a workflow claim is shown by the real screens in real order. Cursor paths ease in/out with hover dwell before click; typing and loading take real time or are visibly compressed. When product-demo-video leads, this template supplies only the motion gate.
2. Hook (beats 1-4): the problem in five words or fewer of huge kinetic type, or the single most striking product image. Hook in the first beat, payoff every 3-5 seconds.
3. Product appears (next 4-8 beats): the real UI assembles piece by piece, container morphs between states (template B grammar), cursor performs real actions.
4. Three feature moments, one per 4-8 beats: each shown as an action with a result, not a caption. Every transition demonstrates the feature rather than replacing one title card with another.
5. One proof number only if real and sourced, counted up on the beat with its label; otherwise skip to the close. Invented metrics fail the gate.
6. Signature ending: logo lockup + name/domain or call to action, held clean for the last bar; last frame sets up the first if looping.
7. Sound: original synthesized track or licensed track measured into `beats.json`; UI clicks and whooshes on measured peaks; reads muted.

Longer films (30s+, Level 3): director's brief first (film in one line, references, look with looks to avoid, beat sheet with payoff every 3-5s, workflow gates, deliverables), shared animation guide before splitting chapters so every part codes in the same style, then segments rendered and approved chapter by chapter (section 8A). A 60s film that cannot resume from state after an interruption was built wrong.

### D. Brand film with fluid overlapping choreography (worked example in repo)

Genre: an 18s product/brand film where cards and kinetic text flow into each
other, one thing leaving while the next already enters. Worked example shipped
with this skill (paths relative to this skill's folder):
`examples/strava-motion-example.mp4` with
`examples/strava-motion-contact-sheet.png` and
`examples/strava-motion-timing-chart.md`. Study its choreography, never its palette or
branding: the accent color is the subject's own identity, orange there is only
that subject's accent, never a default, and its full-frame color flood is an
optional example-specific transition, not a core rule. Real brand material follows the rights-aware route: user-owned or provided, official press kit or embed, licensed, or clearly labeled demo/fan study with source credit; commercial use requires rights or permission, and credit or watermarks are never stripped.

Structure (18s, adapt beats to the track): logo mark draws on over one
continuous textured ground; kinetic claim lines replace each other with
overlap, accent underline/pill drawing under the key word in the subject's
color; product in action (path/route draws itself, camera follows, HUD
numbers count fluidly, markers pop as the line reaches them); social-proof
card floats in while the previous scene is still leaving, like count pops;
leaderboard/list rows FLIP-reorder with the hero row highlighted, one
celebration burst at the climax only; data grid/heatmap fills with a fluid
total, then its cells gather and morph into the logo; end card lockup +
tagline held clean.

Build rules: every transition is a morph, slide, scale, or camera move with
overlapping exit/entrance windows in the timing chart (write both windows;
incoming starts before outgoing ends); cards float with depth and arrive from
shared elements, never pop from nothing; every number is one interpolated
value counting fluidly, tabular, never teleporting in steps; text lines enter
with blur resolving plus underline draw, exit sliding/blurring as the next
line enters; celebration rationed to the single climax; final hold is
stillness after motion. Gate addition: sample frames mid-transition and
confirm outgoing and incoming coexist; a settled empty gap between scenes
fails.

### E. Vertical social brand/app clip (9:16, 14-30s)

Genre: the @mpz_criativo format. One-canvas world, camera travelling between
rooms, kinetic type at speaking pace, real UI cards piling and morphing,
anchor surviving every hand-off. 1080x1920, 30fps (60 if type is fast),
section 5A numeric defaults throughout.

Structure: hook word/question readable in the first second, small type in a
void or ghost-echo hero word; the subject's UI/phone card un-rotates in while
the hook still holds; three to five beats, each a state change or proof
accumulating beside a still hero (badge counting, ring filling, rows
reordering, notifications piling); sentence edited in place around an anchor
word for the claim; mascot/logo punctuation; end card with one CTA held
1.5-2.5s, or a hidden-seam loop back to the hook. Voiceover optional; if
present, words land just before they are spoken; if absent, hits land on
arrivals. Keep meaning out of the top 8% and bottom 18%.

### F. Kinetic-type explainer / tutorial (20-60s)

Genre: teach one idea with the motion itself. Landscape or vertical,
voiceover-paced word-by-word type, UI rooms the camera flies between, cursor
performing the steps, the technique shown on screen (easing curves held for a
screenshot, rig layers named). Structure: question hook from a real comment
or search bar; wrong way shown fast; right way in three steps, each step a
room the camera travels to; recap sentence edited in place; end card. Watch
the corpus flaws: no sagging middle, no silent tail, no filler loop; if a
section cannot hold overlap and drift, cut it.

### G. Mascot / UI pile-up loop (10-20s, any aspect)

Genre: character or anchor element stays while its world escalates: search
bar, notifications piling with stagger, error dialog on top, app screens
morphing under the anchor, streak/division/reward states counting up,
celebration once. Persistent chrome (status bar, anchor) sells one device,
one space. Loop seam hidden under the anchor or a black frame. Character
states are poses with squash/rotation settle, never a static sticker sliding.

## 8. Render, motion blur, and finish

- Subframe motion blur is not optional for fast motion: render SUB steps per output frame and blend. Default SUB=4 at 60fps for UI morphs (render.mjs above, `tmix` then keep 1 in SUB). Fast kinetic type may need up to 8-10 averaged subframes; 5 can show stepped ghosting on the fastest moves. Check a strip of frames around the fastest moment; if ghosts step, raise SUB. Slow premium pieces can use SUB=2. State SUB in the render contract.
- Never blend subframes across a hard cut; that ghosts the previous shot into the next. Declare cut times and reset the blend there, or render shots separately and concat.
- Draft first: half resolution or 30fps with SUB=1 for critique rounds, full contract only for the final. In-page subframe accumulation (draw N times, average) can be faster than piping every subframe through FFmpeg at large sizes.
- Equivalent in-canvas blur (draw the scene N times at slight time offsets, average with alpha) is acceptable when screenshots are the bottleneck; same rule, check for stepped ghosts.
- Frame budget: 15s at 60fps = 900 output frames, 3,600 screenshots at SUB=4. Expect minutes, not seconds. Render contact-sheet stills first (section 10), fix, then commit to the full render. Re-render only affected seconds during critique rounds when the pipeline allows it.
- Encode: H.264, `yuv420p`, CRF 16 (18 if type smears at 16 is not the issue; lower CRF for type-heavy pieces), `-movflags +faststart` for web delivery. Verify with ffprobe: duration exact, resolution, fps, audio stream present.
- Finish: per-frame seeded grain + vignette when the look calls for it; one accent flash maximum per payoff; poster frame exported from a settled moment, not mid-morph.
- Reduced-motion and static fallbacks are part of the design for interface motion: replace travel/scale with a short crossfade, keep final state and meaning.

## 8A. Segments, incremental render, recovery, versioning

Long work is rendered in segments, never as one fragile pipe. This replaces any "re-render affected seconds when the pipeline allows it": the pipeline is built to allow it.

- One contract from the page: `window.__motion = {duration, fps, width, height, cuts:[], segments:[{id,startFrame,endFrame}], seek(t)}`. The renderer reads it; CLI flags never re-declare geometry or duration (two sources of truth drift). Renderer args: `--segment <id> | --from-frame --to-frame --profile draft|final --out <path> --resume`. Draft = half resolution, SUB=1, JPEG screenshots; final = full contract, PNG.
- Segments split on shot/downbeat boundaries, addressed in integer frames, never float seconds. Render each with handles `[start - max(0.5s, overlap+blur), end + same]` so springs/blur crossing the boundary survive, trim to exact frames after encode, and never blend subframes across a declared cut. Audio is mixed full-length once and muxed after concat; never segment audio (seams).
- Cache key per segment = hash of source files + assets + fonts + render contract + frame range + tool versions. A local scene edit invalidates its segment plus neighbors inside handle range; a font/palette/camera/beat-grid/audio edit invalidates all. State which case applies before re-rendering. Approved segments are reused, never re-rendered for company.
- Concat identical codec/timebase/fps segments with the concat demuxer (stream copy), then verify total frame count and duration with ffprobe; mismatch means re-encode, not hope.
- Write to `<out>.part`; on success ffprobe-verify (frames, duration, fps, resolution), hash it, atomically rename, update state. Never overwrite a final (`-y` on a final path is a defect; the skeleton's `out/final.mp4` is a placeholder name, real outputs are versioned). On error/SIGINT: close browser and FFmpeg, delete the `.part`, mark the segment `failed` in state with the error. A corrupt partial must never be indistinguishable from a good file.
- Resume: skip a segment only if state says `done` AND its file hash and ffprobe match the manifest. Never trust mtime or mere existence. One render lockfile per project; a stale lock is reported, not silently broken. Disk space is checked before starting.
- Naming and manifest: `out/v003_draft_1920x1080_30fps.mp4`, `out/v003_final_1920x1080_30fps.mp4`, `out/v003.manifest.json` (contract, segment hashes, source hash, tool versions, gate numbers), `out/latest.txt` pointing at the current valid final. An incomplete export never replaces the last valid version; `latest` moves only after the gate passes on that exact file.
- Interruption recovery test: killing the render mid-segment and resuming must lose at most that segment. If recovery would rebuild everything, the architecture fails this section however good the frames look.

## 9. AI-look defaults to question, hard failures, and gotchas

Style items below (centered gradient title, glow, gradients, particles, bounce, hard cuts, alpha-only, white/minimal holds) are defaults to question, not bans: deliberate when the user, brand or genre asks, executed well. Hard failures stay hard: invented UI/numbers/testimonials, illegible type, unpermitted cloud voice or downloads, claiming unwatched references, delivering a gate-failed render as finished.

1. Centered title on a gradient with everything fading in. This is the exact failure professional work is defined against.
2. Corner labels, frame borders, and HUD clutter that exists to look technical. A minimal timecode in a showreel is a deliberate signature; decorative labels are a style choice; keep them from competing with content.
3. Glow on UI, gradients on UI chrome, generic particle bursts, mismatched icon strokes.
4. Bouncy easing on UI, undeclared dead time judged against the brief's pacing regime (in fluid/showreel: a beat with nothing happening, a settled gap, settle-then-next; in calm/premium only pauses not declared in the storyboard, or longer than declared), template look, same entrance for every element, no stagger, no hierarchy order.
5. Invented UI, invented numbers, invented screens, invented testimonials, default model palette and type because no brand was supplied.
6. Over-animation: effects competing with the message. A different effect on every element. Clarity is the design principle, especially for complex or regulated topics.
7. Text walls, small type, no read-time holds, type illegible at phone size.
8. Sound off the beat, SFX placed by file start instead of measured peak, music/SFX/voice fighting each other; narration from a flat generic AI voiceover, or a local voice model downloaded/run without asking the person first, or script/voice samples sent to cloud TTS without explicit permission.
9. Unmotivated cuts or morphs; velocity resets; linear robotic easing outside loops/tickers/scrubs.
10. Copying a reference's content, logos, characters, footage, or exact type treatment instead of its grammar; rendering without researching and watching the subject's best reference videos/sites first; settling for generic template-pack or AI-gallery references; claiming a reference was watched when only a description was read.
11. Full render before the timing chart and contact-sheet stills pass; shipping without scored critique rounds.
12. Wrong aspect for the platform; center-cropping instead of re-composing.
13. Believing "one prompt, fifteen minutes." The one-liner is saturated; specify intent in a real brief (inputs, direction, structure, build rules, gotchas), then iterate with editor's notes. Budget for the harness: rules, assets, reference, grid, sound, critique. That is the 90%.
14. Motion that blocks, cannot be interrupted, or punishes repetition (interface motion).
15. Zero-overlap hand-offs, white/black gap beats, undeclared frozen holds (pre-declared stills/end card within budget excepted), single-property entrances (plain fade or plain slide alone), letter-by-letter sentences, type too small to read on a phone, typos in hero text, dead tails, filler loops, silent padding. The section 5A defaults exist because these are exactly what reads amateur.
16. Alpha-only transitions (opacity doing all the work, no blur/scale/offset coupling), dead white/minimalist holds with no ghost type, anchor, or camera movement, and small type floating in uncomposed empty space.
17. Delivering a render that failed a measured gate item as if it were finished, or scoring categories 8+ while a measurement (near-static %, overlap, type floor) says fail. A known-failed render is a draft; say so, iterate, or report blocked.

Gotchas that burn a render:

- Never put `will-change: transform` (or any will-change) on an element the camera scales, or its text renders blurry. Render text at final size; do not scale small text up.
- Text that swaps inside a morphing container needs its own enter and exit timing: enter after the container starts morphing, leave before the next morph, or the two texts overlap mid-blur.
- Loop seam: last frame identical to first, cursor position and speed included, audio tail included, or the loop stutters.
- Never fade black directly into the accent color; move an accent element between states instead.
- Camera zoom keyed in linear space feels like it accelerates; key zoom in log space for constant perceived speed. A color flood that must cover the frame expands to the farthest corner distance (hypot of half-width/half-height, times about 1.05) before contracting into the next object, or corners peek out.
- Fonts not loaded before frame one, `Math.random()` in a frame, a live timer, or CSS transitions in render mode: each makes the render non-deterministic or wrong. Grep the file for them before rendering.
- A beat grid that was never verified against the actual track (downbeat/drop) puts every hit in the wrong place with total confidence.

## 10. Critique loop and verification gate

Run `python scripts/check_motion.py PATH_TO_MP4` from this skill directory (Python 3.8+, FFmpeg). Append `--hold 3:4.5` only for a predeclared pause from 3 to 4.5 seconds, repeat for additional windows including the end card. Only fully covered 100ms intervals qualify. Exit 0 meets the default fluid stillness thresholds, 1 misses them, 2 means invalid input or decode failure. Save stdout as JSON. Inspect the longest flagged interval first. This whole-film pixel check cannot distinguish decorative motion from storytelling. Verify the hero separately, measure individual shots and complete the visual and audio checks below.

Never present a first render. Never waste a full render before stills pass. The agent looks at its own frames like a harsh motion director, not a proud author.

1. Timing chart approved (section 3). Inputs and real assets listed (section 2).
2. Contact sheet before full render, covering the full duration (tile sized from duration, never a fixed 6x5/5x3 that truncates a 30-60s piece): labeled by timestamp, first frame, hook-readable frame, one settled frame per shot, one mid-transition frame per hand-off, end card, poster frame. Repeat per delivered aspect. Also a phone-size sheet (360px wide) and a strip of 12 frames around the fastest moment. Leaked-binding scan, vertical balance, and illustration checks (appendix below) are blocking gate items, not optional reading. All measured items are measured on the final encoded file; draft measurements are provisional and labeled so.
   - Generate sheets with this script (never a fixed tile with `-frames:v 1`, which silently truncates long pieces to the first tile): it probes the real duration, samples the whole film, burns each frame's timestamp in, appends the exact last frame, and sizes the tile from the actual frame count, so no scene is lost. `python3 contact_sheet.py out/final.mp4 out/contact.png 2 270` (2 fps, 270px wide) and `python3 contact_sheet.py out/final.mp4 out/phone.png 1 360` for phone size; before a render, run the same tiling over seek() stills.
     ```python
     # contact_sheet.py: usage contact_sheet.py IN OUT FPS WIDTH [COLS]
     import math, os, subprocess, sys, tempfile
     src, out, rate, width = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
     cols = int(sys.argv[5]) if len(sys.argv) > 5 else 6
     dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]))
     with tempfile.TemporaryDirectory() as d:
         vf = f"fps={rate},scale={width}:-2,drawtext=text='%{{pts\\:hms}}':x=6:y=6:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6"
         subprocess.run(["ffmpeg","-y","-v","error","-i",src,"-vf",vf,f"{d}/f_%05d.png"],check=True)
         frames = sorted(os.listdir(d))
         # exact last frame, so the end card is never sampled away
         last = f"{d}/f_{len(frames)+1:05d}.png"
         vf_last = f"scale={width}:-2,drawtext=text='{dur:.2f}s END':x=6:y=6:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6"
         subprocess.run(["ffmpeg","-y","-v","error","-i",src,"-ss",str(max(dur-0.1,0)),"-frames:v","1","-vf",vf_last,last],check=True)
         assert os.path.exists(last), "last frame extraction failed"
         n = len(frames) + 1; rows = math.ceil(n / cols)
         subprocess.run(["ffmpeg","-y","-v","error","-framerate","1","-i",f"{d}/f_%05d.png",
                         "-vf",f"tile={cols}x{rows}:margin=4:padding=4","-frames:v","1",out],check=True)
         print(f"{out}: {n} frames over {dur:.2f}s at {rate}fps, tile {cols}x{rows}")
     ```
   - Fast-moment strip (intentionally local, not coverage): `ffmpeg -ss 4.1 -i out/final.mp4 -vf "fps=12,scale=320:-2,tile=12x1" -frames:v 1 out/strip.png` (adjust the timestamp; 12 frames over 1s around it).
3. Reference comparison, mandatory: the subject references researched and watched in section 2 (official subject material plus 2-3 best-in-category pieces when available), the shipped corpus, user-supplied videos, and any named style all count; if research was offline, the archived corpus is the fallback and that limit is stated, never hidden. tile your contact sheet beside the reference contact sheets at the same scale and compare visually, scene by scene, including mid-transition frames. Following the numeric defaults on paper is not comparison. If your frames look emptier, slower, smaller-typed, or more settled than the reference frames, it fails however correct the numbers claim to be. Name the three biggest visual gaps with timestamps before scoring.
4. Measured gate, blocking, not footnotes. Measure and write the numbers: near-static frames measured by the reproducible method at the end of this skill and judged against the intended pacing: report raw %, declared-hold seconds/% within budget, and undeclared % separately; the cap (under 5% fluid-style default, or the regime's declared target) applies to undeclared dead time only, so a pre-declared hold/end card inside its budget never fails the cap, and any stillness beyond the declared budget counts as undeclared and can fail it, mid-transition frames show outgoing and incoming coexisting with 200-500ms overlap, counting only while both are at least 20% opacity and 10% of settled area (morphs 400-900ms and hero type to ~1s per section 5A), every hold drifts with camera or anchor movement unless it is a pre-declared intentional still/end card within budget, transitions couple blur + scale + rotation/offset. A deliberate cut, fade, still hold, or zero-overlap hand-off declared in the storyboard with its narrative reason passes; an undeclared settled gap, dead hold, or alpha-only transition fails, type meets the section 5A scale floors, hero occupancy composed (hero group fills the frame per section 5A; a large dead empty band fails), audio loudness measured on the final muxed file at the contracted target (default -14 LUFS integrated, tolerance +/-0.5, true peak at or under -1.5 dBTP; measure with ffmpeg loudnorm/ebur128 and write both numbers; outside tolerance fails and blocks, re-mix and re-measure; if loudnorm misses the target, use the documented two-pass measured fallback in section 6 and re-measure, never silently ship off-target), scoring rounds written. Any measured failure blocks delivery: iterate until it passes, or report the piece as a blocked draft with the failing numbers. Scores never override a measurement: a category with a measured failure scores at most 5, and no piece with a blocking failure is presented as finished.
5. Score 1-10, in writing, in the rounds the level requires (Level 1: one round + final-file check; Level 2: stills + final file; Level 3: stills, draft-in-motion, final file; skipping written scoring is a deviation, not a shortcut). A score of 8 means no defect visible at phone size, muted, on third watch, and no gap against the reference in that category: hook in first 2s, hierarchy, type legibility at phone size, choreography/variety judged against the named pacing regime (fluid/showreel: new thing every 2-4s or state every 1-2 beats; calm/premium: declared holds/pauses at their storyboard durations, variety across shots), easing/spring feel, transitions, brand accuracy, sound sync, comfort, ending/signature. Hunt specifically for ban-list violations, settled gaps where exit and entrance should overlap, overlapping text during swaps, sliding instead of springing, blurry scaled text, dead beats, loop-seam stutter, hero text proofread, no dead tail.
6. Fix all blocking (P0) items plus the three worst others, with timestamps. Re-render stills or affected segments only, then re-run the full measured gate on the new final file including neighboring transitions, loop seam, and audio. Repeat until every category is at least 8 and every measured gate item passes; if the level's rounds do not reach the bar, stop and deliver as BLOCKED DRAFT with the failing items, never raise scores to close the loop. Log scores with timestamped evidence, measurements, and fixes in `docs/review_log.md` at every level, and mirror the summary into state.
7. Scan for one-frame pops/flashes (frame-difference spikes outside declared cuts) and fix them; a single bad frame reads as a glitch even when stills pass.
8. Full render with subframe motion blur, then extract frames from the actual MP4 (not the source) at each beat and inspect: no black or broken frames, no clipped type, no element escaping its container, settled final frame clean, loop seam invisible when looping (`ffmpeg -stream_loop 1 -i out/final.mp4 -c copy out/loop_check.mp4` and watch the seam).
9. Verify the file itself with a small toolkit, every render: freeze frame-exact stills at start/mid/end with shipped props, tile a contact sheet, probe the encoded MP4 (ffprobe duration exact, resolution/fps as contracted, audio present and synced if promised, file plays start to end). Inspect stills as images for fidelity and artifacts before encoding the full piece.
10. Click-to-mark feedback loop: when the person reviews, let them pause on any frame, mark the spot, and describe the fix; the agent receives that frame with the spot circled and the timestamp, fixes that exact frame, and re-renders stills of the same timestamp as proof. Version each saved change so before/after compare side by side.
11. Watch it three times in a row, once muted, once at phone size. If an effect annoys by the third watch, tone it down.
12. Delivery state, exactly one, stated first in the report: `PASS` (all blocking items measured on this exact file), `PASS WITH DEVIATIONS` (user-approved skips/waivers listed; never for invented material, illegible type, or unpermitted rights/voice), or `BLOCKED DRAFT` (failing numbers listed). Code implemented, preview approved, render finished, and final file validated are four different states; only the last is delivery. The report names the delivered file, version and hash, and per format: duration/fps/resolution/codec/pix_fmt/color, LUFS + true peak, near-static (raw % / declared-hold s and % within budget / undeclared % vs cap / longest undeclared run / per-shot), overlap, type floors, loop seam, poster, captions, audio heard or measured-not-heard, and each skipped check. A measurement taken on any other file or version does not count. Verify the final file decodes start to end with no black/frozen/corrupt frames (blackdetect/freezedetect or frame extraction), plays fully, and matches the contracted duration within one frame.

A piece that skips subject reference research/watching, the timing chart, the contact sheet, the reference comparison, the measured gate, the scored critique, or MP4 frame extraction is not done, whatever the builder claims. A render with a known measured failure against its declared pacing regime (undeclared near-static 5% or more in a fluid piece, alpha-only transitions, undeclared dead holds or pauses beyond their declared storyboard budget, unintended settle-then-next) delivered as finished is a gate failure on the agent, not a style choice: iterate until it passes or hand it over explicitly as a blocked draft with the failing numbers. Report honestly what the frames show and what is still weak; never claim professional quality from code alone, and never let inflated scores paper over a measurement.

## Sources

- Claude Video, Opus 5.5 motion graphics index (357 examples with prompts) and render/prompt guides: https://claudevideo.org/videos/type/motion-graphics
- @stephanlivera, viral 15s showreel (1.7M views, 128 BPM, Canvas): https://claudevideo.org/videos/showreel-scene-renders-a-receding-grid-with-red-dots
- @twoclipping, one-shape UI morph and open-sourced prompt template (933K views, 120 BPM, seek(t), closed-form springs, Playwright + FFmpeg tmix), adapted with credit: https://claudevideo.org/videos/one-shape-morphs-through-a-dozen-ui-states-on-beat
- @ajith_io, cream dot-grid showreel (530K views, one-shot viral prompt): https://claudevideo.org/videos/motion-showreel-opens-on-a-cream-dot-grid-pattern
- @aiehon_aya, beat-number build breakdown (240-point morphs, particle text, subframe blur, synthesized audio), via the index above.
- Crewmark, Motion graphics com Opus 5.5: 43 exemplos e seus prompts: https://crewmark.ai/pt-br/blog/opus-5-5-motion-graphics
- Ray Fu, How to Build a Motion Design Studio With Opus 5.5 (harness, house rules, springs, beat analysis, critique loop), adapted with credit: https://www.raycfu.com/guides/motion-design-studio-opus-5-5
- Apple, Motion (Human Interface Guidelines): https://developer.apple.com/design/human-interface-guidelines/motion
- Apple WWDC24, Enhance your UI animations and transitions: https://developer.apple.com/videos/play/wwdc2024/10145/
- Apple WWDC24, Create custom visual effects with SwiftUI: https://developer.apple.com/videos/play/wwdc2024/10151/
- Apple WWDC23, Design considerations for vision and motion: https://developer.apple.com/videos/play/wwdc2023/10078/
- PlayPlay, 10 Top Motion Graphics Examples to Inspire Your Brand Marketing: https://playplay.com/blog/motion-graphics-examples/
- Howseen (Raphael Aubry), claude-motion-design harness (MIT; beat map, pop scan, log-space camera, SFX by peak), adapted with credit: https://github.com/howseen-ai/claude-motion-design
- Muhammad Abubakr, product-launch-motion (MIT; one-shape launch taste system), and hculap, skill-motion-graphic (MIT), compared and adapted with credit.
- HeyGen HyperFrames (Apache-2.0) and GreenSock GSAP skills (MIT): framework routes, install from source, not vendored.
- Worked example shipped with this skill, `examples/strava-motion-example.mp4` (18s brand film supplied by the user; choreography reference only, branding not to reuse): fluid overlapping cards/type, route draw with counting HUD, FLIP leaderboard, heatmap morphing into logo. Timing chart beside the video.
- @mpz_criativo, fluid social motion reference corpus (19 videos analyzed frame by frame for section 5A; structure/motion reference only, footage and branding not to reuse): https://www.tiktok.com/@mpz_criativo — corpus index in `examples/mpz-criativo/README.md`
- Lukas Margerie, How to Make Insane Motion Graphics With Opus 5.5: https://www.youtube.com/watch?v=4wk7nTZler4
- Felipe Borges / Fala IA!, Como Fazer Motion Graphics INSANOS com Opus 5.5: https://www.youtube.com/watch?v=747ZnEtsRbg

## Style system, calibration, footage honesty (2026-12-23 batch)
Separate the invariant style system (palette, type, motif, camera, rhythm, audio rules, bans) from the variable script; output per beat carries duration, visual, on-screen text, sound and continuity with neighbours. Test one beat and prove style consistency before rendering all. Measure references into numbers (words per minute, cuts per second, camera movement, caption pace): an opinion cannot be copied, a number can. Shot inventory before grammar: classify each reference shot as filmed, generated or code, and how each would be rebuilt. Private calibration is allowed to prove a learned style was understood: replicate a short passage side by side, then discard it; publishing reference footage, text, logo or branding follows the rights-aware route (official/licensed material, or labeled demo/fan study with credit; commercial use requires rights or permission). Asset inventory is shown and approved before animating, missing items listed, never invented; a wrong asset here poisons the whole film. Voice audition: short samples of the same line, the person chooses before full narration. Archive footage routes (archive.org included) require item-by-item license verification and a provenance log; an archive is never automatically free. Generated-clip route is opt-in only when the user asks for generated footage: mute clip per beat, voice separate, narration silences cut first, visual changes on the spoken phrase, whole timeline watched, cropped text and character drift checked; code-rendered remains the default. Talking-head graphics reserve the presenter window in the layout from the transcript timestamps, and the presenter mask moves before a graphic would collide with it. Fast preview without motion blur is reviewed and corrected before the expensive final render. Credits adapted: ReachMora, LABS, Nanda Paoleschi, Oswald Frame, Felipe Borges, PizzaTech.

Engine is not the machine: a render engine (HyperFrames, Remotion, this harness) decides nothing about what to ask, how to animate, which type, or how voice fits. A one-sentence prompt only works on a pre-decided preset pack: style tokens, a named scene-type catalog (hook, proof, checklist, comparison, CTA, each with entry/exit/duration), voice and track rules. Without that preset, one-sentence is a false promise; declare the stack engine -> script -> voice -> styles -> track before rendering. Leaked-binding gate, blocking: scan extracted frames including mid-transition at 2fps or denser for `undefined`, `NaN`, `null`, `[object Object]`, lorem or empty bound text; one leaked frame fails the render, however good the contact sheet looks. Client video project skeleton: `ANALISE/ brutos/ ENTREGA/ PROJETO/ REF/` plus rules file, `mapa.md` edit map, README and annotated text preferences; REF holds the reference, ANALISE the extracted grammar. Revision changelog is numbered per scene/print with measured tolerance per element (arc symmetry, spacing), not only a global gate; a typography-only pass may redo all text in brand fonts while keeping scenes/rhythm and preserving the previous version. Delivery report states final specs (frames, duration, resolution, audio offset/loudness vs previous version), what was taken and left out of the reference, owner decisions still open (font license, track options), the honest limit (audio measured, not heard, when true), and asks approval with an adjustments path. Credits adapted: @design.by.kawakami, @ighorsilva7 (videos, 2026).

## Test corrections: catalog path, plan B, proportionality, demo, balance, illustration, near-static method

- Catalog location: `references/` beside this SKILL.md when installed (the installer copies it into every skill), else the repo-root `references/`, else fetch `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say the catalog was not checked and do web research; never claim a catalog check that did not happen.
- Research proportionality: tiny fix, copy tweak, or one component inside an existing system = existing DESIGN.md/brand kit plus 1 viewed reference and a one-line proof; standard page/film = 2-3 references viewed whole; flagship/new identity = 3+ watched whole with grammar. Never zero research for a new visual identity, and never a 19-video corpus for a button. Tier is named in the proof; shrinking the tier to skip work on a big job is a failed run.
- Screenshot plan B, in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt. All four failing on a standard/flagship job keeps the stop-and-report block; only the small-task tier below may proceed, with the deviation named in the proof.
- Labeled demo exception to the real-material block: only when the person asks for a demo/mock/concept, or no real material exists yet, invented data/screens may be used if labeled beside the demo itself in readable type (example data, scripted demo, concept), never presented as real product, users, or results, and swapped for real material before publishing as real. Unlabeled invented material still blocks.
- Vertical composition balance: check stills in thirds. Visual weight must be distributed through the frame; a top-heavy layout with a dead, empty bottom (roughly the lower quarter carrying nothing but background, safe area excepted) fails unless the negative space is deliberate and anchored by an element, CTA, or ground line. Fix by scaling the subject, redistributing spacing, or moving the anchor down, then re-shoot the still. In 9:16 especially, titles parked in the top third over an empty lower half is the classic failure; anchor type/subject through the middle and lower thirds, captions and CTA in their safe zones count as weight only if designed, not as filler.
- Illustration quality gate: one illustration style system per piece, subject-specific, checked at final size. Blob/corporate-flat illustration is a valid style when chosen deliberately and executed cleanly; mixed styles without intent, broken anatomy/hands, or AI mush at final size fails. If illustration cannot meet the reference bar, use real photo, type, or a clean diagram instead; a weak illustration is worse than none.
- Near-static, reproducible method (same method before/after any fix, numbers reported): decode the final MP4 at 10 fps, grayscale, 320px wide; for each consecutive pair compute mean absolute pixel difference (0-255); a frame is near-static when MAD < 0.35. Report tool, fps, width, threshold, near-static count/total and percent, plus the longest consecutive near-static run and percent per shot (a global average hides one dead stretch). Declared-hold budget, fixed before rendering: the brief/storyboard/timing chart declares every intentional hold and the end card with start/end or duration in seconds and its reason; the budget is the sum of those declared seconds (end card: its declared seconds, or by default only the final <=15% of duration when no seconds are declared). Report three numbers: raw near-static %, declared-hold near-static seconds/% inside budget, and undeclared near-static % (raw minus the in-budget declared stillness; stillness beyond budget, or outside the declared windows, is undeclared). Pass = undeclared under 5% (or the regime's declared target) AND no undeclared run over 0.7s; declared stillness is always measured and reported, never hidden, and never counted against the cap while inside budget. Anti-gaming: grain, vignette, background texture/dot-grid, particles, ghost echo, HUD/counters, and decorative micro-drift do not count as motion; measure with them disabled or masked, or prove the hero/type/camera/story state itself moves. Motion added only to pass this metric is a failed gate with extra steps. Changing threshold or sampling to pass is a failed gate; intentional stills and any non-default target are declared in the storyboard before rendering with their duration budget, reported raw, declared, and undeclared; relabeling a dead hold as intentional after measuring, or stretching a declaration to cover measured dead time, is a failed gate.
- Loudness gate restated: two-pass measured loudnorm to -14 LUFS as in section 6 (including its fallback when dynamic loudnorm misses), integrated + true peak verified on the final muxed file, not the pre-mix, and reported as measured-not-heard unless a human listened.

## Reels product pack: one line to postable video (Máquina de Motion, adapted)

Adapted with credit from Máquina de Motion by Dereck (@design.by.kawakami, https://maquinademotion.netlify.app), a paid Claude skill (R$37 one-time at inspection, 2026-12-23) inspected from its public page only; no purchase, login, or bypass, and none of its paid templates, hooks, styles, or panel code copied. Take the product grammar, build your own:

- One-line intake, script approval gate: for daily social reels the brief may start as one theme line ("faz um reel sobre 3 erros de quem começa no design, estilo suíço"), but the agent writes the script first and the person approves it before any voice or render spend. Script approval is cheaper than re-render; timing chart approval (section 3) does not replace it when narration carries the piece.
- Deliverable is a post package, not just an MP4: final video plus the ready-to-copy post caption, hook line, and cover/poster frame, saved together per video. A reel without its caption is half-delivered for a daily poster.
- Style packs named by job, not by look alone: editorial (tips/business), kinetic (strong hook/opinion), news (launches), cream (step-by-step/education), neon (tech/AI/games), toon (young/fun), commercial (offers/sales), swiss (design/data/lists) is the inspected taxonomy; build the equivalent for the user's niche as named token sets (palette, type, scene types, caption treatment, track rules) so "faz no estilo neon" re-renders the same approved script and voice in another pack. Same-script style swap is the pack test: if changing style means rewriting scenes by hand, it is not a pack yet.
- Scene-type and script libraries are assets, versioned like code: 20+ named scene types, request templates, a hook bank, and named script structures (list, myth-bust, story-with-twist for retention, step-by-step) with niche topics. Write your own from the user's best-performing posts; never lift a paid product's bank.
- Local panel/library for repeat work: when the user posts daily, a local offline library earns its keep: watch and organize past reels, copy each post caption, build a new request by clicking options instead of re-typing the brief, and saved brand profile (@ handle, color, logo, voice) plus standing preferences the agent always follows. No account, nothing leaves the machine; the profile file is the persistence layer section 2 asks for, made visible and editable by the user.
- Voice three ways, cost named up front: free local voice included, ElevenLabs when the person already pays for it, or the person's own voice recorded on the phone, noise-cleaned, with animation timed over it (section 6 rules still govern: permission before cloud, ask before downloads). "Zero cost per video" is only true on the free-voice route; state platform/subscription and per-video costs separately, never hide a required paid plan behind a one-time price.
- Original soundtrack per video as default for social: a fresh rights-clean track each reel (synthesized in code or licensed), SFX on measured peaks, platform loudness; reusing one bed forever reads as a template.
- Extra modes worth naming in the brief menu: "faz igual a esse reel" (reference-led rebuild under section 2 rights rules), 3D story, and hand-drawn style; each is a preset pack choice, not a new pipeline.
- Install honesty: two-click installers (Windows/Mac, no terminal) are part of the product for non-technical users; if the route needs a paid app plan, code execution enabled, or a computer (not phone), say so before promising, in the same breath as the price.
- Locked-promise reel structure (adapted with credit from @design.by.kawakami, TikTok 2026, watched whole 69s): open on the claim with its proof visibly locked/blurred ("guarda essa frase", shown but unreadable), name the payoff point, then earn it: problem act priced in time (a clock prop running 23:00 to 02:10, "3 horas pra 60 segundos" as the cost made visible), mechanism act as numbered steps on one device actor, proof act unlocking the exact opening claim, one CTA. The locked element returns at the reveal, not a new claim; if the payoff does not literally unlock what the hook locked, it is bait. Act grammar that carries it: one persistent ground ring/stage and corner chapter HUD (act number, name, progress ticks, avatar) across every scene, background hue shifts per act (claim blue, problem red, proof purple, CTA green) while the accent and caption treatment stay fixed, captions word-by-word with the active word boxed/highlighted. Color shift signals act change, never decoration; keep one accent and legibility per act.

