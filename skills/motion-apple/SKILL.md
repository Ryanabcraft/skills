---
name: motion-apple
description: "Apple-style motion base for any subject: white/light stage, small centered sentence arriving word by word with blur, calm spring morphs, constant animation never slides, overlapping scenes in place, stable camera, safe margins, nothing clipped or exiting offscreen, one hero per frame, real photos/screenshots/material of the subject, scenes and words invented fresh for each subject — never the same script, objects, or ending twice. Use for Apple-style product/brand motion, premium minimal launch clips, montion apple, estilo Apple, fundo branco letras no meio."
---

# Motion Apple

> **This skill is a base, not a script.** What is fixed is the Apple grammar: light stage, centered type arriving word by word, calm springs, one hero per frame, generous negative space, real material of the subject. What is NEVER fixed: the words, the scenes, the objects, the order, the ending. Every film is written fresh for its subject. Reusing the reference film's beats, phrases, pill/card/phone/player sequence, emoji pill, or DM ending because "the template says so" is a failure of this skill, not fidelity to it.

> **No excuses. Do it right the first time.** Verify the actual rendered result before delivering: extract frames from the final MP4, look at them, measure timing and loudness. A defect you could have caught by checking is your defect: fix it, re-verify, deliver the fixed result. Never deliver a slide deck with fades and call it Apple-style.
>
> **Constant animation, never slides.** This is motion, not a deck: something meaningful moves in every frame from first to last. Scenes overlap in place, heroes keep travelling inside the safe zone, the camera stays stable. A frame that could be a screenshot of a presentation — settled, waiting, dead — is a defect unless it is a declared readable hold (section 2). If the film can be understood from stills alone with nothing lost, it is slides; rebuild the choreography.

Grammar measured from @brandlogistics' 34.4s Apple-style film (TikTok 7710005845664255265, credited; grammar only, never its text, logos, scenes, or footage), cross-checked against Apple HIG Motion and WWDC *Designing Fluid Interfaces*. Their site brandlogistics.nl sells skill-file packages for this workflow; never copy paid packages, prompts, or text. Clone the style, never the Apple brand, logo, product shots, or SF font files (use Inter or system-ui). Hard stops: deception, inaccessible or broken results, invented facts, unsafe or unlawful instructions, passing off others' work as your own.

Routing: this skill owns the Apple-style look and choreography. `motion-design` supplies the general render harness, checkpoints, and gate for long films. When the user says Apple-style, this skill's grammar wins; the subject decides everything else.

## 0. Start from the subject, not the template

The user says what they want (any subject, product, brand, offer, announcement) and tags `motion-apple`. Before any scene list:

1. **Research the subject.** Official site, real product, real facts, real numbers. No invented features, stats, prices, or claims.
2. **Gather real material first.** Real photos, real screenshots, real logo (when the user owns it or rights are clear), real UI captures, press-kit or official assets, licensed stock when real material truly does not exist. A film about a real subject with only drawn fake UI and generic shapes when real photos/screenshots exist is a fail. Drawn UI is for what cannot be captured, and it must be detailed and honest, never placeholder bars or gibberish.
3. **Write the film for this subject.** One message, a narrative arc that fits the subject (problem→answer, before→after, feature tour, announcement, comparison, story), scenes chosen because this subject needs them. If the previous film's scene list would fit unchanged, rewrite it.
4. **Vary deliberately.** Across films and within one film: different sentence shapes (question, statement, fragment, number-led), different heroes (photo, screenshot, device, card, chart, logo, object), different compositions (centered, split, full-bleed photo on light stage, card row, single object morph), different endings (logo lockup, URL, price, date, invitation, quiet hold). Same grammar, new film every time.

Ask only for a missing fact that changes the film. Never ask the user to re-specify style: the base below is the style.

Publish flow: render -> gate (section 5) on the final file -> versioned filename (`<subject>-motion-apple-vN.mp4`, never overwrite) -> publish to the named target (default: deliver MP4 + contact sheet in chat) -> verify the published copy -> report path/link, material used and its source, and any deviation.

## 1. The base look

- **Stage:** flat white/light `#ffffff`–`#f5f5f7`, no gradient, no grain, no particles, no vignette. One inverted black scene is allowed when the subject earns it, never as a mandatory beat; never a colored background.
- **Ink:** `#1d1d1f` primary, `#6e6e73` secondary. **One accent per scene**, chosen from the subject's brand (orange `#f56300` and Apple blue `#0066cc` are examples, not defaults to repeat). Never two accents competing in one frame.
- **Type:** Inter/system-ui, semibold (600), tight tracking (`-0.02em`). The sentence is small relative to hero type but never tiny: at 1920x1080 roughly 46–58px semibold, centered, growing symmetrically as words arrive, finished sentence spanning a good share of frame width. Scale proportionally; recompose, never crop, for 9:16 (sentence may wrap to two centered lines, hero below).
- **One hero per frame:** one sentence, one photo, one screenshot, one object, or one card group. Hero is large (roughly 60–90% of frame height or width as composition demands); stage stays mostly empty around it. If two things compete, delete one.
- **Objects:** near-black pills/cards/devices when drawn; real photos and screenshots keep their real colors inside clean rounded frames (radius ~28–52 scaled) with one soft large low-opacity shadow (`0 30px 80px rgba(0,0,0,.18)`), never hard drop shadows, never glow.
- **Real material rules:** credit/source noted in the report; demo/fan pieces labeled as such; commercial use needs rights; never strip watermarks or imply endorsement. Crop photos to the subject, keep faces/products unclipped, check resolution at final size (no blurry hero).

## 2. The base motion

- **Word-by-word sentence:** words arrive in reading order at speaking pace, stagger **260–320ms**, synced to narration word timestamps when voice exists. Each word: opacity 0→1, blur 12px→0, y +14px→0, scale 1.04→1, over **450ms**, long ease-out (`cubic-bezier(0.16,1,0.3,1)`). Sentence re-centers smoothly as it grows, never jumps. One payoff phrase may land in the accent. The finished sentence stays readable **0.8–1.2s** — but readable is not frozen: during that window the sentence drifts (slow scale 1→1.015 or y travel ~6px), the next hero is already entering at the edge or morphing beneath, or the hero keeps morphing. Text never sits pixel-static while the film waits.
- **Morphs, not cuts:** scene changes are morphs, blur-throughs, or a deliberate inversion. Morph geometry (x, y, w, h, radius) over **700–900ms** on a spring, damping ratio **0.9**, response **0.55s**; 4–8px blur mid-morph resolving on land; content crossfades after the shape is ~70% arrived. Which object morphs into what is the subject's choice: photo→device, card→chart, logo→button, screenshot→full frame. Zero hard cuts unless the user asks for one.
- **Typing** (only when the subject involves text input): **45–60ms/char**, blinking caret, real text exactly as scripted, finished before the beat ends.
- **Chips, cards, rows:** stagger **160–180ms**, spring settle, slight rise/rotation resolving to 0, blur resolving on land. Content is the subject's real features/numbers, max 3–4 visible. After landing, cards keep a slow drift/parallax offset from each other; they never park.
- **Overlap is mandatory, in place:** the next scene starts **300–500ms before** the current one settles, entering while the previous is still leaving — both centered in the same composition zone. Settle-then-next (element lands, film pauses, next element starts) is banned — it is the slide tell. Overlap is a cross-morph (alpha + blur + scale 0.97→1 entering, 1→1.015 exiting, travel <=18px), never a slide-off: nothing exits toward an edge, nothing enters from offscreen, no gray slab sweeping across the frame. At any timestamp, at least one of these is mid-flight: type, hero geometry, internal hero motion, or a staggered group.
- **Camera stable, motion inside the frame:** the stage camera does NOT drift, pan, push, or parallax by default. A moving camera on a white stage reads as the whole film shaking and pushes content toward the edges — it is a defect, not life. Constant animation comes from the content: words arriving, hero geometry morphing/pushing inside its fixed frame, internal zoom/scroll clipped inside the hero frame, waveform/count/sweep, cards bobbing a few px. A camera move is allowed only when intentional and named in the storyboard (one slow push toward a named feature), never as ambient drift to pass a motion metric. Never game near-static numbers with global camera movement.
- **Safe margins, hard rule:** all content — hero, sentence, chips, cards, shadows, blur halos — stays inside the safe zone: at 1280x720, x 110..1170 and y 70..650 (scale proportionally, ~8.5% sides, ~9% top/bottom). Chips and callouts sit fully inside their hero frame with >=16px inset, never straddling the frame edge. Shadows and blur must fade out before the safe-zone boundary. Anything touching or crossing the frame border outside a declared full-bleed photo is a fail.
- **Hero never parks:** photos slowly scale/pan inside their frame (Ken Burns, subtle), screenshots scroll or zoom toward the feature being named, devices rotate a few degrees or travel across the stage, numbers count or sweep. Between beats the hero is travelling toward its next state, not waiting for it.
- **Calm regime, constant motion:** calm means smooth springs, no bounce/spin/shake/fly-across, no particles, light sweeps, or gradient text. Calm does NOT mean still. Deliberate readable holds are the only exception: declare each hold in the storyboard with start, duration (max **1.2s**, end card max **1.5s**), and what the viewer is reading; even then a micro-drift (scale, caret, progress sweep) keeps pixels alive. Undeclared stillness is dead time and fails the gate.
- **Audio:** narration carries timing when present; music under voice; soft whoosh/pop only on morph landings, synced within 50ms. Measure loudness (~-14 LUFS social default) and true peak; never claim audio was heard when only measured.

## 3. Scene building blocks (pick and order per subject)

These are ingredients, not a sequence. A film uses the ones its subject needs, in the order its story needs, and invents new ones in the same grammar when none fit:

- **Sentence scene:** centered words build the claim; accent on the payoff.
- **Photo hero:** real photo rises/morphs in large on the light stage, caption sentence above or below.
- **Screenshot/device scene:** real UI in a device or browser frame, hero frame pushing in place while UI state changes by morph/crossfade and the view zooms inside the clipped frame toward the feature being named, callout chips naming real features.
- **Number scene:** one real number counts or lands large with a small sentence; source real.
- **Comparison:** before/after or A/B as two calm cards, one accent marking the winner.
- **Card row:** 3–4 real proof/feature cards stagger in with real captions.
- **List scene:** short lines arrive one by one beside a hero, each checkable fact.
- **Logo/ending scene:** subject's real logo or name lockup, URL/date/price/CTA as the subject demands, declared readable hold max 1.5s with micro-drift, end composed, never fade to empty, never frozen.
- **Inverted scene:** black stage, white type/object, only when contrast serves the story.

Anti-repetition check before rendering: list the scenes; if words, objects, or order match the reference film or the last film made with this skill, rewrite. The reference's specific beats (answer pill, search pill with blue links, emoji pill, DM keyword ending) appear only when the subject genuinely is about that.

## 4. Build recipe (deterministic, any agent)

One HTML file, fixed stage size, `window.seek(t)` pure function of `t` in seconds. No CSS transitions/animations, no timers, no wall clock, no `Math.random()` in render. Fonts and real images loaded before frame one. Render headless Chromium (Playwright) frame by frame, encode FFmpeg H.264 `yuv420p`, CRF 16–18, 30fps default (60 for morph-heavy pieces), versioned outputs, never overwrite.

```js
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const lerp=(a,b,u)=>a+(b-a)*u;
const easeOut=u=>1-Math.pow(1-u,3);
const seg=(t,t0,t1)=>clamp((t-t0)/(t1-t0));
function spring(t,t0,zeta=0.9,resp=0.55){
  const x=Math.max(0,t-t0), w=2*Math.PI/resp;
  if(zeta>=1) return 1-(1+w*x)*Math.exp(-w*x);
  const wd=w*Math.sqrt(1-zeta*zeta);
  return 1-Math.exp(-zeta*w*x)*(Math.cos(wd*x)+zeta*w/wd*Math.sin(wd*x));
}
const wordU=(t,t0,i)=>easeOut(seg(t,t0+i*0.29,t0+i*0.29+0.45));
// Constant motion with a STABLE camera: hero travel/morph/internal zoom
// inside the safe zone, never global drift. Travel stays <=18px in overlaps.
const heroPush=(t,t0,t1,amt=0.06)=>1+amt*seg(t,t0,t1);          // hero scale in place
const drift=(t,t0,t1,px=8)=>px*seg(t,t0,t1);                     // hero travel, contained
const overlapStart=(prevSettle,ms=0.4)=>prevSettle-ms;           // next scene early
function morphRect(t,t0,a,b,dur=0.8){
  const u=spring(t,t0,0.9,0.55), s=seg(t,t0,t0+dur);
  return {x:lerp(a.x,b.x,u),y:lerp(a.y,b.y,u),w:lerp(a.w,b.w,u),
          h:lerp(a.h,b.h,u),r:lerp(a.r,b.r,u),
          blur:Math.sin(Math.PI*s)*7};
}
```

DOM/SVG stage preferred (real text, real images, hairlines); canvas only for a shape DOM cannot draw. Every visual value from `t` alone; same `t`, same pixels, any order. Long films (>30s) follow `motion-design` checkpoints, segments, and state file; this grammar stays inside them.

## 5. Gate (all must pass, measured on the final MP4)

1. Contact sheet covering the **whole** duration with burned timestamps, frames from the final file, looked at. No scene missing, no black/corrupt frames, nothing clipped, no tofu glyphs.
2. **Subject check:** real photos/screenshots/material of the subject present where they exist, sourced and credited in the report; facts and numbers real; no invented UI presented as the real product.
3. **Freshness check:** words, scenes, objects, and ending written for this subject; not the reference film's script and not a copy of the previous film's structure.
4. White/light stage, centered sentence type, one accent per scene, one hero per frame, generous negative space.
5. Word stagger 260–320ms synced to narration when voice exists; sentences readable >=0.8s with drift, never frozen; morphs 700–900ms spring-settled with resolving blur; no hard cuts, no linear easing, no bounce on calm objects.
6. **Constant-motion measurement on the final MP4, without camera gaming:** decode every frame. Report (a) changed-pixel fraction per frame pair (pixels differing by >10/255), (b) longest stretch where changed pixels stay <0.02% — must be **<=0.4s** undeclared, (c) MAD for reference. Whole-frame MAD alone is NOT the gate on a white stage: it rewards global camera drift (a defect here) and punishes a stable camera with a small hero. Declared readable holds are excluded only if declared in the storyboard before rendering, each <=1.2s (end card <=1.5s), and they must still show micro-motion pixels. Grain, particles, HUD, blinking caret, or camera drift alone never count as motion. Verify overlap: at scene boundaries the next scene's first movement starts 300–500ms before the previous settles, both in place; settle-then-next or slide-off anywhere is a fail.
7. **Border audit on every frame:** decode all frames and assert no non-stage pixels in the outer bands outside the safe zone (x<110, x>1170, y<70, y>650 at 1280x720, scaled), except a declared full-bleed photo. Zero violations required; report the count. This catches clipped chips, shadows leaking to the edge, and elements exiting offscreen that a contact sheet at 2fps misses.
8. Duration/resolution/fps as contracted; loudness and true peak measured; "measured, not heard" stated when true.
9. No Apple logo, product shot, SF font file, or reference text/footage reused.

Failing any item = fix and re-render the affected segment. Known failure modes (all fail): same script/words/objects as the reference or last film, fake drawn UI while real screenshots exist, tiny sentence/objects lost in empty stage, placeholder bars, gray mid-inversion frame, typing unfinished when the beat ends, slide deck with fades, settle-then-next choreography, ambient camera drift/pan/push, content touching or crossing the safe-zone border, chips straddling a hero frame edge, elements sliding offscreen, hero parked between beats, undeclared dead stretch over 0.4s, longest still stretch over 0.4s undeclared.

## Credits

Grammar measured from @brandlogistics' TikTok film (7710005845664255265); Apple HIG Motion and WWDC *Designing Fluid Interfaces* for spring parameters; measured Apple launch-film studies (one idea per frame, constant calm motion, overlap) as cross-checks. Take the grammar, never content, logos, scenes, or footage.
