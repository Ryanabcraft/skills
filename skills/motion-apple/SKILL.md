---
name: motion-apple
description: "Apple-style motion base for any subject: white/light stage, centered sentence arriving word by word with blur, calm spring morphs, constant animation never slides, overlapping scenes in place, stable camera, safe margins, nothing clipped or exiting offscreen, one hero per frame, real photos/screenshots/material of the subject, scenes and words invented fresh for each subject — never the same script, objects, or ending twice. Use for Apple-style product/brand motion, premium minimal launch clips, montion apple, estilo Apple, fundo branco letras no meio."
---

# Motion Apple

> **This skill is a base, not a script.** Fixed: light stage, centered type arriving word by word, calm springs, one hero per frame, real material of the subject, constant overlapping motion. NEVER fixed: words, scenes, objects, order, ending. Every film is written fresh for its subject. Reusing the reference film's beats, phrases, pill/card/phone/player sequence, emoji pill, or DM ending because "the template says so" is a failure, not fidelity.
>
> **No excuses. Do it right the first time.** Verify the rendered result before delivering: extract frames from the final MP4, look at them, measure composition, motion, borders, timing, loudness. A defect you could have caught by checking is your defect.
>
> **Constant animation, never slides.** Something meaningful moves in every frame. Scenes overlap in place; heroes keep travelling inside the safe zone; the camera stays stable. A frame that could be a presentation screenshot — settled, waiting, dead — is a defect unless it is a declared readable hold (section 2). If the film loses nothing as stills, it is slides; rebuild the choreography.

Grammar measured from @brandlogistics' 34.4s Apple-style film (TikTok 7710005845664255265, credited; grammar only, never its text, logos, scenes, or footage), cross-checked against Apple HIG Motion and WWDC *Designing Fluid Interfaces*. Their site brandlogistics.nl sells skill-file packages for this workflow; never copy paid packages, prompts, or text. Clone the style, never the Apple brand, logo, product shots, or SF font files (use Inter or system-ui). Hard stops: deception, inaccessible or broken results, invented facts, unsafe or unlawful instructions, passing off others' work as your own.

Routing: this skill owns the Apple-style look and choreography. `motion-design` supplies the general render harness, checkpoints, and gate for long films. When the user says Apple-style, this skill's grammar wins; the subject decides everything else.

## 0. Start from the subject, not the template

The user says what they want (any subject, product, brand, offer, announcement) and tags `motion-apple`. Before any scene list:

1. **Research the subject.** Official site, real product, real facts, real numbers. No invented features, stats, prices, or claims. Stale price/date claims are a fail; date-check every number.
2. **Gather real material first.** Real photos, screenshots, logo (user-owned or rights clear), UI captures, press-kit/official assets, licensed stock only when real material truly does not exist. A film about a real subject with only drawn fake UI while real photos/screenshots exist is a fail. Drawn UI is for what cannot be captured: detailed and honest, never placeholder bars or gibberish. Keep an **asset manifest** per asset: source URL, rights holder, license and scope (channel, commercial use, territory, term), retrieval date, original dimensions, crop box, hash. "Found on the official site" without an explicit license fails commercial use. Same for music, voice (clone consent included), and fonts (real file name + hash, never "Inter-like"). Real material covers **>=70% of hero screen-time** when it exists; claiming it does not exist requires a pre-render search log. AI/drawn material is labeled in the manifest and never counted as real. Audit screenshots for PII, notifications, third-party marks; strip EXIF.
3. **Write the film for this subject.** One message, an arc that fits (problem->answer, before->after, feature tour, announcement, comparison, story), scenes chosen because this subject needs them. If the previous film's scene list fits unchanged, rewrite it.
4. **Vary deliberately.** Sentence shapes (question, statement, fragment, number-led), heroes (photo, screenshot, device, card, chart, logo, object), compositions (centered, split, full-bleed photo on light stage, card row, single-object morph), endings (logo lockup, URL, price, date, invitation, quiet hold). Same grammar, new film every time. Max **2 consecutive scenes** with the same hero-top/caption-below anchor; per 20s at least one composition change shifting the anchor **>=12% of frame height**.

Ask only for a missing fact that changes the film. Never ask the user to re-specify style: the base below is the style.

**Storyboard before render, hashed.** Scene list with id, t0, settle time, declared holds, declared full-bleeds, sentence text, hero, accent words. Hash it into the render log. Retro-declared holds/full-bleeds after seeing measurements = fail.

Publish flow: render -> gate (section 6) on the final file -> versioned filename (`<subject>-motion-apple-vN.mp4`, never overwrite) -> publish to the named target (default: deliver MP4 + contact sheet + poster in chat) -> verify the published copy -> report path/link, material and sources, deviations.

## 1. Composition and typography (measured, not vibes)

The classic failure of this style is everything undersized and top-heavy on an empty stage. These budgets are pass/fail, measured per scene on settled frames:

- **Occupancy:** combined content bounding box **58–72% of frame height** (16:9), **62–78%** (9:16); centroid x **48–52%**, y **47–53%**; top vs bottom empty space differ by **<=8% of frame height**. Actual side margins **10–16% each** (16:9); margin >22% on any side = hero too small, fail. The safe zone is a floor, not a target.
- **Hero sizing** (replace any "60–90% of height or width" thinking):
  - 16:9 (1920x1080): screenshot/photo **68–78% width**, <=68% height; logo mark **24–30% of height** opening, **28–34%** end card; card row **76–84% width total, 34–42% height**; waveform **62–72% width, 14–20% height**; timeline/steps **72–80% width**.
  - 9:16 (1080x1920): hero **84–90% width, 38–52% height** (platform UI caps it near 880x800); logo **34–42% of width**; hero+sentence group **58–70% of height**.
  - 1:1: hero **78–86% width, 48–60% height**. 4:5: **82–88% width, 42–55% height**.
- **Gap hero<->sentence: 3.5–5% of frame height** (38–54px @1080p). Bigger gaps read as disconnected elements, not a group.
- **Stage:** flat white/light `#ffffff`–`#f5f5f7`, no gradient, grain, particles, vignette. One inverted black scene allowed when the subject earns it, never a mandatory beat; never a colored background. **Ink:** `#1d1d1f` primary, `#6e6e73` secondary (4.66:1 on `#f5f5f7` — barely passes; any opacity residue kills it).
- **Type scale** (sentence = 1x): sentence **60–72px** @1920x1080 when paired with a hero, **88–110px** for a sentence-only claim scene, **58–68px** @1080-wide formats; display/number **2.2–3.0x** (140–200px), weight 700; caption paired with hero **0.9–1.0x, never smaller**; card title **0.62–0.72x** (36–42px); card body **0.48–0.55x** (28–32px), weight 400–500 in secondary ink; URL/labels **>=24px @1920**. **Nothing readable below 24px @1920 / 22px @1080-wide.** All-semibold = no hierarchy. Tracking/leading by size: sentence -0.015 to -0.02em, line-height 1.08–1.15; body tracking 0 to +0.01em, line-height 1.35; uppercase labels +0.08em.
- **Sentence discipline:** **3–7 words, 18–42 characters, one clause, one payoff.** Over 7 words = split into two beats. Two sentences in one line only if <=5 words total. Finished sentence spans **48–72% of frame width** (16:9; claim scene 62–82%) or **72–86%** (9:16); if it spans less, shorten the sentence or raise size — never shrink below the floor to fit. 16:9: **one line only**; exceeding 72% width means cut words, not type size. 9:16: max 2 lines, 14–22 chars/line, break at a clause boundary, last line >=40% of first line's width, no orphan word under 4 chars alone on line 2. Sentence center x = **50% always**, re-centering as words arrive; left-anchored captions growing rightward are a fail.
- **Accent budget:** **1–2 words, <=25% of sentence characters, one accent element per scene**, same weight as surrounding words (color is the only signal). The logo's brand color counts as the accent — one brand color per film, not two. If the hero itself is accent-colored, the sentence is 100% ink. Never accent color **and** underline on the same phrase. Accent must pass contrast (section 6): `#f56300` on white is 3.15:1 and **fails** sentence text; darken the accent or move it to display size. Meaning is never carried by accent color alone.
- **Screenshot legibility:** smallest meaningful UI text renders **>=20px** at final 1920 width (>=11px absolute floor at 1080p delivery, verified on a full-res crop); otherwise crop/zoom **1.6–2.2x** into the named feature. A full desktop UI at 58% width puts UI text at 8–12px: decorative dark rectangle, not proof.
- **Objects:** near-black pills/cards/devices when drawn; real photos/screenshots keep real colors inside clean rounded frames (radius ~28–52 scaled) with one soft large low-opacity shadow (`0 30px 80px rgba(0,0,0,.18)`), never hard shadows, never glow. White/near-white heroes need edge separation (visible shadow/border) along >=90% of the perimeter — white-on-white disappearance is a fail.
- **End lockup:** height **38–46% of frame height**: logo 28–34% H, name **64–80px**, URL **30–36px**, gaps 20px/28px. End composed, never fade to empty, never frozen.
- **Crop/subject gate (hard):** subject head >=8% of photo height from top edge, no decapitated faces, subject >=55% of photo height, clipped highlights <=2%; remove the caption and the subject must still be identifiable, else replace the photo. Hierarchy ratios sentence:caption:card-title:card-body:end-name approx 92:64:40:30:108 @1920, adjacent levels >=1.35x. Proof is a fresh subject passing the gate at phone size; a side-by-side clone of the reference is never proof.
- **Real material treatment:** effective resolution after crop / displayed pixels **>=1.0 linear** (>=1.5 preferred); citing a 6000px original cropped to 400px fails. Aspect distortion <=0.5%, logo never stretched, clearspace respected. sRGB conversion with correct BT.709 range flagging; clipped highlights/shadows inside hero <=2% each; exposure across product shots within 0.5 EV; before/after pairs matched within 0.1 EV, same crop/scale within 2%, or the comparison is rigged. Cutout halo/fringe visible at 200% zoom = fail.

## 2. Motion grammar

- **Word-by-word sentence:** reading order, stagger **260–320ms** (quantized to whole frames: 8–10 @30fps, 16–19 @60), synced to narration word timestamps when voice exists (section 5). Each word: opacity 0->1, blur 12px->0, y +14px->0, scale 1.04->1, over **450ms**, `cubic-bezier(0.16,1,0.3,1)`. Re-centers smoothly, never jumps, never boils: pre-measure word widths after fonts load, position absolute, animate `transform: translate3d` only, snap final x to integer (section 4). Finished sentence readable **0.8–1.2s** — but readable is not frozen: it drifts (scale 1->1.015 or ~6px travel), or the next hero is already entering/morphing beneath. Text never sits pixel-static while the film waits.
- **Morphs, not cuts:** morph geometry (x, y, w, h, radius) over **700–900ms** on a spring, damping **0.9**, response **0.78s** (response 0.55 settles in ~0.48s and leaves a dead blur tail inside a 800ms morph — the numbers must agree). **Settle** is defined: first t where |u-1| < 0.002 and |velocity| < 0.01/s, precomputed in the storyboard; "before settle" without this definition is unverifiable. 4–8px blur mid-morph resolving on land; blur halo needs ~3x blur (24px) of padding inside the element or `filter` clips it into a visible rectangle on white, and the halo counts toward the safe zone. Container animates the rect; inner content animates only opacity/blur/translate <=12px; **font size never scales with the container** (reflow jitter / distorted text). Content crossfades only after the shape is ~65–90% arrived. Zero hard cuts unless the user asks.
- **Overlap is mandatory, in place, with alpha curves:** next scene starts **300–500ms before** the current settles, both centered in the same composition zone. Exit: alpha 1->0 in **280ms**, blur 0->6px, done by settle+100ms; its accent dies first (alpha 0 within 150ms) so two accents never share the frame. Enter: alpha 0->1 in **380ms** starting settle-400ms, blur 8->0, scale 0.97->1, travel <=18px. **Never both heroes above alpha 0.85 for more than 120ms**; both sentences above 35% opacity for >250ms = illegible double-text, fail. Sentence->hero is a shared-layout move (sentence shrinks/rises to caption position, hero is born beneath), not a centered text-over-photo crossfade. Dark heroes never alpha-fade over the white stage at container level: a dark screenshot at 50% opacity is a gray slab, the exact defect this grammar bans. Crossfade dark-hero scenes in <=160ms, or keep the outgoing hero opaque while the incoming hero morphs/covers over it, fading only sentence and chips. Settle-then-next is banned; nothing exits toward an edge, nothing enters from offscreen, no gray slab sweeping across.
- **Camera stable, motion inside the frame:** no ambient drift/pan/push/parallax — on a white stage it reads as the whole film shaking and pushes content to the edges. Constant animation comes from content: words, hero geometry morphing inside its fixed frame, internal zoom/scroll clipped inside the hero, waveform/count/sweep, cards bobbing a few px. A camera move only when intentional and named in the storyboard (one slow push toward a named feature). Never game motion metrics with global camera movement.
- **Safe margins, hard rule:** everything — hero, sentence, chips, cards, shadows, blur halos — inside the safe zone: at 1280x720, x 110..1170, y 70..650 (scale proportionally, ~8.5% sides, ~9% top/bottom), plus platform UI zones per format (section 5). Chips/callouts fully inside their hero frame with >=16px inset, never straddling the edge. Shadows/blur fade out before the boundary. Anything touching the frame border outside a declared full-bleed photo is a fail.
- **Hero never parks:** photos Ken Burns inside their frame (bounded, section 4), screenshots scroll/zoom toward the named feature, numbers count/sweep, cards keep slow drift/parallax offsets after landing. Between beats the hero travels toward its next state.
- **Calm regime, constant motion:** smooth springs, no bounce/spin/shake/fly-across, no particles, light sweeps, gradient text. Calm does NOT mean still. Readable holds are the only exception: declared in the storyboard with start/duration (max **1.2s**, end card **1.5s**, QR hold >=2s if a QR must scan), total holds **<=15% of runtime**, never adjacent; even then micro-drift keeps pixels alive, and micro-drift never converts a hold into "motion" for the gate. Undeclared stillness is dead time.
- **Calm ceiling:** hero scale rate <=8%/s outside morphs, no direction reversals >2 per beat, flash rate <=3/s. Constant motion is not agitation.
- **Typing** (only when the subject involves text input): **45–60ms/char**, blinking caret, exact scripted text, finished before the beat ends.
- **Chips/cards/rows:** stagger **160–180ms**, spring settle, slight rise/rotation resolving to 0, blur resolving on land; real features/numbers, max 3–4 visible.

**Scene time budgets** (including overlapped exit; sum budgets minus 0.4s per overlap boundary; over contract = cut a scene, never accelerate word stagger below 260ms):

| Scene | Budget | Basis |
|---|---|---|
| Sentence | 2.2–3.8s | (n-1)x0.29 + 0.45 + hold 0.8; max 9 words hard, 7 by discipline |
| Photo hero | 2.4–3.2s | enter 0.8 + Ken Burns >=1.2 + overlapped exit |
| Screenshot | 3.0–4.5s | enter 0.8 + zoom 0.9 + hold 0.6 + chip 0.4 |
| Number | 1.8–2.6s | count 0.9–1.4 + hold 0.8 |
| Card row | 2.6–3.4s | 3x0.17 stagger + settle 0.6 + drift |
| List | 2.4–3.6s | lines x 0.11 + 0.38 + hold |
| Logo/end | 1.2–1.5s | declared hold with micro-drift |

## 3. Scene building blocks (pick and order per subject)

Ingredients, not a sequence. Use what the subject needs, invent new ones in the same grammar when none fit:

- **Sentence scene:** centered words build the claim; accent on the payoff.
- **Photo hero:** real photo morphs in large on the light stage, caption sentence above or below.
- **Screenshot/device scene:** real UI in a device/browser frame, internal zoom toward the named feature, callout chips naming real features (chip enters after zoom settles +150ms, never chasing a moving target).
- **Number scene:** one real number counts/lands large with a small sentence; source real.
- **Comparison:** before/after or A/B as two calm cards, one accent marking the winner, matched crop/exposure.
- **Card row:** 3–4 real proof/feature cards stagger in with real captions at readable sizes.
- **List scene:** short lines arrive one by one beside a hero, each a checkable fact; block height reserved from frame 0.
- **Logo/ending scene:** real logo or name lockup at end-lockup scale, URL/date/price/CTA as the subject demands.
- **Inverted scene:** black stage, white type/object, only when contrast serves the story.

Anti-repetition check before rendering: list the scenes; if words, objects, or order match the reference film or the last film made with this skill, rewrite. The reference's specific beats (answer pill, search pill with blue links, emoji pill, DM keyword ending) appear only when the subject genuinely is about that.

### Template recipes — exact rects @1920x1080 (scale proportionally, never shrink to fit)

Weak films in this style share one root cause: everything undersized on an empty stage, type too small to read on a phone, heroes floating top-heavy. These rects are the floor. If a settled frame looks emptier than the reference contact sheet, it fails before any metric runs.

| Archetype | Sentence | Hero rect (x,y,w,h) | Notes |
|---|---|---|---|
| Display claim | 132px, max 2 lines, block 260,340,1400,260 | none; black pill 660,660,600,110 may morph beneath | opening/pivot; accent payoff only |
| Photo hero | 60px at y150 (or y794 caption-below variant) | 260,262,1400,620 r40 | Ken Burns inside clip, scale 1.06->1.12, pan <=6px/s |
| Screenshot/device | 60px at y112 | 310,224,1300,640 r36 | internal zoom 1->1.28 to named feature; chip inside hero, >=24px inset, after zoom settles +150ms |
| Number proof | label 30px caps y250; sentence 60px y572; source 28px y672 | number 190px tabular, block 360,310,1200,210 | count easeOutExpo, never spring overshoot |
| Card row | 60px at y200 | cards x192/720/1248, y320, 480x460 r36; photo inset 24 h230; title 40px; body 30px | stagger 170ms, independent drift phases |
| Split list | 60px at y120 | hero 192,240,900,600; list 1180,272,548,520, rows 92px, 34/28px | block height reserved frame 0 |
| Comparison | 60px at y160 | cards 192,290,720,560 and 1008,290,720,560 | matched crop/exposure; one winner mark |
| Inverted scene | 104-132px white on black | black panel morphs in place from rounded rect to full stage, shrinks back out | NEVER crossfade the stage color (gray wash frame = fail); text exits before panel shrinks past it |
| End lockup | name 72px, URL 34px | logo 810,300,300,300 (or wordmark 640,330,640,180) | composed, micro-drift, never fade to empty |

Timeline template (16.2s, reorder/resize per subject; next scene starts at prev settle - 0.40s, overlap mandatory): claim 0-3.0, photo 2.6-6.0, screenshot 5.6-9.6, number 9.2-11.8, cards 11.4-14.8, end 14.4-16.2. Inside each scene: hero morphs 0-0.8s spring; words from +0.15s (first) or prev-settle-0.05s, stagger 290ms; hero internal motion +0.5s to settle-0.2s; sentence readable 0.8-1.2s drifting, never parked.

Sentence recentering recipe: words sit at final relative positions inside a group; the group x interpolates from (center - firstWord/2) to (center - totalWidth/2) with arrival progress, so the sentence visibly re-centers as words land. Left-growing text and right-overshooting text are both fails; check the first, middle, and last settled frames.

Density gate (visual, before metrics): lay the contact sheet beside the reference's. Fail if any settled frame has >45% empty stage, sentence under 48% width, hero under 68% width (16:9 photo/screenshot), card body unreadable at 390px-wide contact, or an end card that is just small text on white. Metrics never rescue an empty-looking film.


## 4. Build recipe (deterministic, any agent)

One HTML file, fixed stage size, `window.seek(t)` pure function of `t` in seconds, plus `window.__state(t)` returning per-scene `{alpha, rect, blur}` from the same math (the gate verifies overlap from state, not pixel vibes). No CSS transitions/animations, no timers, no wall clock, no `Math.random()` in render, no `getBoundingClientRect()` during render (measurement only in setup; render reads constants).

Determinism is a recipe, not a hope:
- Fonts: `await Promise.all([document.fonts.load('600 58px Inter'), document.fonts.load('400 30px Inter')])` for every weight/size used + `document.fonts.check(...) === true` before frame 0. `document.fonts.ready` alone resolves before an unrequested weight loads and the sentence changes width mid-film.
- Images: `await img.decode()` on all, `naturalWidth > 0` asserted; pre-resize sources to **2x display size**, bake EXIF orientation and sRGB outside the browser.
- Text: pre-measure word widths (canvas `measureText` after fonts), absolute positioning, `translate3d` only, snap landed x to integer — flex re-centering puts words on new fractional x every frame and the text boils.
- Browser: pinned Chromium version, `--force-device-scale-factor=1`, `--disable-lcd-text` (subpixel AA changes under transform), screenshot after **two** `requestAnimationFrame`s post-seek. GPU blur tiling varies between machines: accept and declare a tolerance, or pre-render blur states for large heroes.
- Render headless Chromium (Playwright/CDP) frame by frame; encode per section 5. DOM/SVG stage preferred (real text, real images, hairlines); canvas only for a shape DOM cannot draw. Same `t`, same pixels, any order. Films >30s follow `motion-design` checkpoints/segments/state; this grammar stays inside them.

```js
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const lerp=(a,b,u)=>a+(b-a)*u;
const easeOut=u=>1-Math.pow(1-u,3);
const easeOutExpo=u=>u>=1?1:1-Math.pow(2,-10*u);
const seg=(t,t0,t1)=>clamp((t-t0)/(t1-t0));
function spring(t,t0,zeta=0.9,resp=0.78){           // resp 0.78 <-> 700-900ms morph
  const x=Math.max(0,t-t0), w=2*Math.PI/resp;
  if(zeta>=1) return 1-(1+w*x)*Math.exp(-w*x);
  const wd=w*Math.sqrt(1-zeta*zeta);
  return 1-Math.exp(-zeta*w*x)*(Math.cos(wd*x)+zeta*w/wd*Math.sin(wd*x));
}
const wordU=(t,t0,i)=>easeOut(seg(t,t0+i*0.29,t0+i*0.29+0.45));
// Shared element: clone on top z; origin hides at t0, destination shows at t0+dur.
// Image object-fit:cover with interpolated object-position — never aspect stretch.
function sharedEl(t,t0,a,b,dur=0.8){ // a,b: {x,y,w,h,r,fs}
  const u=spring(t,t0,0.9,0.78);
  return {x:lerp(a.x,b.x,u),y:lerp(a.y,b.y,u),w:lerp(a.w,b.w,u),
          h:lerp(a.h,b.h,u),r:lerp(a.r,b.r,u),
          fs:Math.exp(lerp(Math.log(a.fs),Math.log(b.fs),u)),
          contentAlpha:seg(t,t0+dur*0.65,t0+dur*0.9),
          blur:Math.sin(Math.PI*seg(t,t0,t0+dur))*7}; // +24px halo padding inside
}
// Overlap alpha curves (settle from storyboard): exit 280ms, enter 380ms from settle-0.4
const exitAlpha=(t,settle)=>1-seg(t,settle-0.18,settle+0.10);
const enterAlpha=(t,settle)=>seg(t,settle-0.40,settle-0.02);
// Mask reveal for photo/screenshot: feather fixed 24px, p=-5->105 in 700ms easeOut
const maskP=(t,t0)=>lerp(-5,105,easeOut(seg(t,t0,t0+0.7)));
// Count-up: NEVER spring (overshoot = number bigger than the fact). tabular-nums required.
const countU=(t,t0,dur=1.1)=>easeOutExpo(seg(t,t0,t0+dur)); // start 60% for large values
// List stagger 100-120ms/line (cards keep 160-180), block height reserved from frame 0
const lineU=(t,t0,i)=>easeOut(seg(t,t0+i*0.11,t0+i*0.11+0.38));
// Ken Burns bounded: scale 1.06->1.12, pan clamped so edges never show, speed <=6px/s @1280w
function kenBurns(t,t0,t1,frameW){
  const u=seg(t,t0,t1), s=lerp(1.06,1.12,u), maxPan=(s-1)*frameW/2-4;
  return {scale:s, panX:clamp(lerp(-maxPan,maxPan,u),-maxPan,maxPan)};
}
// Screenshot internal zoom: max 1.35, limited by source headroom; focal clamped inside image
const maxZoom=(imgNaturalW,displayW)=>Math.min(1.35,imgNaturalW/displayW/1.5);
```

## 5. Audio, captions, formats, encode, poster

**Audio numbers, not adjectives:**
- Master: integrated **-14 LUFS ±0.5**, **true peak <= -1.0 dBTP** (-1.5 if AAC <=128kbps), LRA 4–7 LU, short-term max -10 LUFS. Measure with `ebur128`/loudnorm, report I/TP/LRA; outside the band = fail, not "measured". Zero clipped samples; undeclared silence >0.6s = fail.
- Voice stem: **-16 to -15 LUFS**, centered/mono-compatible, HPF 80Hz, noise floor < -50 dBFS, pace 130–150 wpm pt-BR / 140–160 EN, pauses 250–450ms, leading silence <=200ms. Verify narration word-by-word against the script; never claim audio was heard when only measured.
- Music under voice: **10–14 dB below voice** (bed ~-28 to -24 LUFS), sidechain duck extra 6–10 dB, attack 10–30ms, release 250–400ms; voice/music separation >=12 dB during speech. No voice (intro/outro): -18 to -16 LUFS. Music fade in 300–800ms, out 600–1000ms, never cut a reverb tail.
- SFX: peak **-18 to -12 dBFS**, never above voice; whoosh peak lands on morph settle **±1 frame**; pop only on landings, max 1 per beat.
- Sync: visual word onset **-40ms to +80ms** of the spoken onset (visual may lead slightly, never lag). With narration, real word timestamps rule and stagger is a consequence. Gate: median |offset| <=60ms, p95 <=100ms, max <=150ms; whoosh vs landing p95 <=50ms; A/V drift start-to-end <=40ms. No word timestamps = "synced" claim banned.
- Files: master 48kHz/24-bit; upload **AAC-LC 192kbps stereo** (320 if music leads). Never MP3, never 44.1kHz.

**Captions:** the kinetic sentence is not automatically a caption. Either it is the literal transcript of the narration (then it IS the burned caption; no second text layer) or narration says something else and separate captions are **mandatory**. Two text layers saying different things = fail. Deliver burned-in for TikTok/Reels/Shorts (muted autoplay) **plus** SRT/VTT sidecar for YouTube/search/accessibility; platform auto-captions alone = fail. Max 2 lines, <=32 chars/line (9:16) / <=42 (16:9), <=20 CPS (ideal 17), cue 1.2–6.0s, gap >=80ms, onset 0 to +80ms after speech, names/numbers 100% accurate. Style: font >=4% of width (9:16: 44–52px @1080w; 1:1: 40–46px; 16:9: 40–48px @1920w), contrast >=4.5:1; on white stage ink text no box; over photo black pill 72–85% opacity, padding 16x24, radius 16. No karaoke competing with the sentence blur. Caption safe zones: 9:16 bottom edge <= y1520, width <=800px (x140–940, clear of the right rail x>=960); 1:1 y870–990; 16:9 bottom edge <= y984. Film must remain legible muted.

**Formats are separate renders, never crops or letterbox** (letterbox/pillarbox = fail). Pixel budgets when sentence + hero coexist:

| Format | Canvas | Sentence | Hero max | Forbidden zones |
|---|---|---|---|---|
| 9:16 | 1080x1920 | 54–64px, width <=864, 2 lines, y220–500 | 880x800, y540–1340 | top 0–180; bottom 1520–1920; rail x960–1080 (y1000–1650) |
| 1:1 | 1080x1080 | 48–56px, width <=864, y120–300 | 864x500, y340–840 | 72px margins |
| 16:9 | 1920x1080 | 52–64px, width <=1400 | 1400x640, y280–920 | bottom 984–1080 with captions |

16:9 sentence type is ~9–12px in a vertical phone feed: 16:9 is not a vertical-feed format, do not pretend otherwise; ship the 9:16 render for feeds.

**Encode:** upload file H.264 High, `yuv420p`, BT.709 tv-range tagged, CFR, GOP 2s, B-frames 3, preset slow, `+faststart`, AAC 192k. 9:16@30: CRF 17–18, maxrate 12 Mbps/bufsize 24M. 1:1@30: CRF 18, maxrate 10 Mbps. 16:9@30: CRF 16, maxrate 16 Mbps (above platform recommendation on purpose: survive re-encode). 30fps default; 60 only when hero speed >600px/s @1080p (bitrate x1.5); **24fps banned** (260ms stagger = 6.2 frames, broken rhythm). Blur over white bands in 8-bit: master 10-bit -> dither on 8-bit conversion, `aq-mode=3`; the no-grain rule does not excuse banding. Archive master: ProRes 422 or H.264 CRF 14–16, separate from upload.

**Poster and first frame:** poster is a dedicated export, never frame 0 and never mid-morph (blur <=2px, sentence complete and legible, hero settled; typically end-hold -0.3s or hero peak), 1080x1920 / 1080x1080 / >=1280x720, JPG q90 <2MB, key content inside the central 1:1 crop of 9:16 and outside platform UI zones, no duplicated caption, no clickbait diverging from the film. In the video itself, hero or first word visible within **<=300ms**; pure white >150ms = fail (dead hook in muted autoplay).

## 6. Gate (all must pass, measured on the final MP4)

**Evidence bundle, or it did not happen:** frame manifest (indices + hashes), contact sheet at **>=4fps, max gap 250ms, thumbnails >=320px wide**, full-res settled frame per scene, asset manifest, transcript, storyboard hash from the render log. Contact sheet covers the whole duration with burned timestamps, looked at; no black/corrupt frames, no tofu glyphs.

1. **Composition measured per scene:** content bbox %W/%H, centroid x/y, hero %W/%H vs the format table, sentence span %W, accent character %, smallest readable text px, hero-sentence gap. Any value outside section 1 ranges = fail. Phone check: contact sheet at 390px wide; sentence reads at >=11px equivalent, card body >=7.5px; needing zoom to read = fail.
2. **Legibility on final pixels, not CSS:** settled sentence contrast **>=4.5:1 every word including accent and secondary** (>=3:1 only display >=72px @1080p); sub-3:1 transition <=450ms after nominal landing. X-height >=22px @1080p and >=7px in a 640x360 downscale; OCR of settled frames >=98% words correct; <=2 lines, <=42 chars/line, sentence width <=82% of safe width. Text over photo: contrast vs local background, not stage color.
3. **Subject/material:** manifest complete (section 0), real material >=70% of hero screen-time when it exists, effective resolution >=1.0, screenshot UI text legible, facts/numbers real and date-checked, no invented UI presented as the real product, no PII in screenshots.
4. **Freshness measured:** store every film's transcript + scene manifest. Fail if transcript word-3-gram Jaccard >0.20 vs reference or previous film (subject terms whitelisted), scene-type sequence LCS >0.50 or any identical ordered scene triple, or >10% of settled-frame pairs vs previous film with pHash Hamming <=8/64 (hero+text crop, stage masked out). Within-film duplicate settled scenes (Hamming <=6) fail except declared before/after.
5. **Timing measured from frames/state, not code constants:** word stagger 260–320ms (or narration timestamps), readable >=0.8s with drift, morphs 700–900ms spring-settled with resolving blur, no hard cuts, no linear easing, no bounce on calm objects, scene budgets respected.
6. **Constant motion with semantics, no camera gaming:** decode every frame. In any rolling 0.5s undeclared window, at least one must hold **inside the text/hero ROI** (shadow, caret, progress, background excluded): centroid displacement >=4px @720p, bbox area change >=1.5%, internal hero scroll/zoom >=6px, or a new word/element progressing. Periodic motion with net displacement <4px over 1s is stillness regardless of changed-pixel count (a blinking caret + 1.015 drift is 184 pixels of nothing). Report changed-pixel fraction and longest dead stretch (<=0.4s undeclared) as supporting numbers; MAD alone is never the gate on a white stage. Declared holds excluded only if in the hashed storyboard, each <=1.2s (end <=1.5s), total <=15%, never adjacent. **Overlap verified from `__state(t)` + manifest:** next.t0 within [prev.settle-0.5, prev.settle-0.3]; both alphas in (0.05, 0.95) at prev.settle-0.15; prev alpha = 0 by prev.settle+0.1; both >0.85 for <=120ms. Settle-then-next or slide-off anywhere = fail.
7. **Border audit with teeth, every frame:** non-stage = deltaE00 >3 from stage color; fail on any connected component >20px in the outer bands (x<110, x>1170, y<70, y>650 @1280x720, scaled, plus platform UI zones); report max intrusion depth, not just count. Full-bleed exception pre-declared, <=20% of runtime, never for text/CTA scenes. Chip inset >=16px measured from bounding boxes every frame. Zero violations required.
8. **Audio/captions/formats/encode/poster** per section 5: I/TP/LRA in band, sync tolerances, burned + sidecar captions checked, pixel budgets, bitrate caps and color tags, poster exported and looked at, first frame alive <=300ms. "Measured, not heard" stated when true.
9. **File integrity:** frame count = duration x fps ±1, duplicate/drop frames <=0.1%, VFR = fail, first/last frame non-blank within 100ms, SSIM vs lossless master >=0.98 (catches banding/chroma fringe on accent text), loop seam clean if looping, QR scans from final frame at phone size if present.
10. No Apple logo, product shot, SF font file, reference text/footage reused; no renamed-font or lookalike-logo evasion.

Failing any item = fix and re-render the affected segment. Known failure modes (all fail): same script/words/objects as reference or last film; fake drawn UI while real screenshots exist; undersized hero/sentence lost in empty stage; top-heavy composition; accent covering half the sentence or two brand colors competing; illegible card/step microtype; left-anchored caption; placeholder bars; gray mid-inversion frame or stage-color crossfade; empty stage with undersized type/hero; left-growing or right-overshooting sentence; typing unfinished at beat end; slide deck with fades; settle-then-next; double-text overlap mush; ambient camera drift; content crossing safe-zone/platform-UI borders; chips straddling hero edges; elements sliding offscreen; hero parked; undeclared dead stretch >0.4s; sentence re-centering jitter/boiling text; morph distorting text via non-uniform scale; radius/shadow popping mid-morph; Ken Burns cropping faces/product edges; screenshot scroll too fast to read; count-up overshooting or landing on a wrong number; truncated chart axes; stretched logo; CTA/URL too small or OCR-wrong; encoder banding on white stage; washed-out range mismatch; missing captions; copyrighted music; unconsented voice clone; stale claims; PII in screenshots.

## Credits

Grammar measured from @brandlogistics' TikTok film (7710005845664255265); Apple HIG Motion and WWDC *Designing Fluid Interfaces* for spring parameters; measured Apple launch-film studies (one idea per frame, constant calm motion, overlap) as cross-checks. Take the grammar, never content, logos, scenes, or footage.
