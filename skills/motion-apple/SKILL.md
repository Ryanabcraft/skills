---
name: motion-apple
description: "Universal Apple-style motion template: user states any subject/product/message, tags this skill, agent fills the slots and renders the exact @brandlogistics grammar with their content, then publishes. Grammar: light #f5f5f7 stage, one small centered sentence arriving word by word with blur, one black object that morphs pill to card to phone to player, typed search pill on an inverted black scene, blue underlined links, card row, emoji pill, DM card ending. Deterministic seek(t) render, springs, narration-synced word timing, contact-sheet gate against the reference. Use for Apple-style product/brand motion, premium minimal launch clips, montion apple, estilo Apple, igual ao vídeo, motion premium minimalista."
---

# Motion Apple

> **This skill is a locked style.** Invoking it means the user chose this exact grammar; reproduce it faithfully regardless of model or tool. Deviate only where the user explicitly asks. Hard stops stay hard only for deception, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work, logos, or trademarks as your own: clone the style, never the Apple brand, logo, product shots, or SF font files (use Inter or system-ui).

> **No excuses. Do it right the first time.** Verify the actual rendered result before delivering: extract frames from the final MP4, look at them beside the reference grammar, measure timing and loudness. A defect you could have caught by checking is your defect: fix it, re-verify, deliver the fixed result. Never deliver a slide deck with fades and call it Apple-style.

Reference grammar measured frame by frame from @brandlogistics' 34.4s, 1920x1080, 60fps film "Is it possible to make Apple-style motion graphic videos in under 20 minutes?" (TikTok, credited; grammar only, never its text, logos, or footage), cross-checked against Apple HIG Motion, WWDC *Designing Fluid Interfaces* (springs, damping/response, interruptibility), and measured Apple launch-film studies (one idea per frame, long calm holds, restraint). Any coding agent can follow this; nothing needs a specific model, Remotion, or After Effects.

Routing: this skill owns the Apple-style look and choreography. `motion-design` supplies the general render harness, checkpoints, and gate for long films; `kinetic-typography` leads only when type alone carries a non-Apple piece; `product-demo-video` leads for real screenshot demos. When the user says Apple-style, this skill's numbers win.

## 0. Universal template: input slots, then publish

This is a fill-in template, not a one-off. The user says what they want (any subject, product, brand, offer, announcement), tags `motion-apple`, and the agent produces the same film grammar with the user's content, then publishes it. Never ask the user to re-specify style, timing, or composition: those are locked below. Ask only for a missing slot that changes facts.

Slots to fill from the user's message (infer sensibly, mark invented copy as draft):
- `subject` / `product`: name shown as the phone-scene title and in the prompt box.
- `message`: the one claim; becomes the opening sentence (question form, payoff phrase in orange) and the punchline pill.
- `answer`: one-word answer pill ("Absolutely" slot) + timer value if a time claim exists.
- `ingredients`: 2-3 chips beside the phone, 3 chips under the player (tools/features actually used).
- `control_phrase`: typed search phrase on the inverted scene + 3 blue links (the controllable parts).
- `proof_cards`: 4 mini-frame cards with real captions/numbers, or clearly the user's script; never invented stats.
- `cta_keyword`: DM keyword bubble + folder label ("my style files" slot).
- `format`: 16:9 default; 9:16 recomposed, never cropped. `duration`: full template 34s; compressing below ~25s by skipping beats is a fail, shorten holds instead.
- `publish_target`: where it goes live (repo, Vercel, Drive, chat file). Default: deliver the MP4 file plus contact sheet in chat; publish to the named target when given.

Publish flow, every time: render -> gate (section 5) on the final file -> versioned filename (`<subject>-motion-apple-vN.mp4`, never overwrite) -> publish to target -> verify the published copy (duration/resolution, frame grab looked at) -> report link/path, what slots were filled with what, and any deviation. A render that was not gate-checked is not published as done.

Source note: grammar measured from @brandlogistics' film; their site brandlogistics.nl sells skill-file/prompt/template packages for this workflow (Claude Code + Remotion). This skill is an original measurement of the public film's grammar, credited; never copy their paid packages, prompts, text, or footage.

## 1. The look, exact

- **Stage:** flat `#f5f5f7` light gray, no gradient, no grain, no particles, no vignette. One inverted scene may flip the whole stage to `#000` (section 3F) and flip back; never a colored background.
- **Ink:** `#1d1d1f` primary, `#6e6e73` secondary. **One accent per scene:** orange `#f56300` for the payoff phrase/pill, or Apple blue `#0066cc` for links. Never two accents competing in one frame.
- **Objects:** near-black `#000`–`#111` pills, cards, phone, player. Measured object sizes at 1920x1080 (use these, scaled): answer pill ~580x175 radius ~52, how-card ~720x400 radius 40, phone ~415x890 radius 52, player ~1130x650 radius 28 beside a shrunken phone, search pill ~900x104, proof cards 4x ~400x228 full-width row, DM card ~680x430. Objects are big; a proof with small floating objects in a huge empty stage is wrong, however clean. Shadow: one soft, large, low-opacity shadow (`0 30px 80px rgba(0,0,0,.18)`), never hard drop shadows, never glow.
- **Type:** Inter/system-ui, semibold (600), tight tracking (`-0.02em`). The sentence is **46–54px at 1920x1080 semibold**, centered, one line, growing symmetrically as words arrive until it can span up to ~90% of frame width (measured bbox 1723px wide, ~61px tall at 3.2s). Small relative to hero type, never tiny: if the finished sentence spans under half the frame, the type is too small. Scene title beside phone ~52px bold, card-row title ~50px bold left-aligned at x~300, labels 27–34px, chips 27px in 58px pills. Scale all type proportionally for other resolutions; recompose, never crop, for 9:16 (sentence may wrap to two centered lines, object below).
- **Negative space:** the stage stays mostly empty around one hero, but the hero is large (phone ~82% of frame height, card row ~89% of width). One hero object or one sentence per frame. If two things compete, delete one.
- **Real UI, drawn detailed:** phone shows greeting, prompt box with model chip and send button, and a full QWERTY keyboard with real letters; player shows editor chrome, preview grid, timeline clips, playhead, -10/play-pause/+10 transport. Flat surfaces, hairlines `rgba(0,0,0,.08)`, real proportions, no fake gibberish text blocks, no placeholder/gray bars standing in for UI: a blank phone or gray rectangle fails the gate. Emoji appear only as small content inside a pill, never as decoration scattered on stage.

## 2. The motion, exact

- **Word-by-word sentence:** words arrive in reading order at speaking pace, stagger **260–320ms** synced to narration word timestamps when voice exists. Each word: opacity 0→1, blur 12px→0, y +14px→0, scale 1.04→1, over **450ms** with a long ease-out (`cubic-bezier(0.16,1,0.3,1)`). The sentence re-centers smoothly as it grows (animate the line's width/offset, never jump). The payoff phrase lands in the accent color. Hold the finished sentence **0.8–1.2s** readable.
- **One object morphs, never cuts:** the black shape is one continuous object: rounded rect → pill with label → card → phone → player. Morph geometry (x, y, w, h, radius) over **700–900ms** on a spring, damping ratio **0.9**, response **0.55s** (Apple's fluid-interface defaults; bounce only on thrown/snapped things, damping ~0.8). Add 4–8px blur mid-morph that resolves as it lands. Content inside crossfades only after the shape is 70% arrived. There are **zero hard cuts** in the reference; every scene change is a morph, a stage inversion, or a blur-through.
- **Typing:** search/DM text types at **45–60ms per character** with a blinking caret (530ms half-period), inside a white pill/card that scaled in from 0.94 with blur. Typed text is real text, exactly as scripted, and finishes before the beat ends (start typing as the container lands, ~32–45ms/char for short lines).
- **Chips and labels:** small white pills with icon + label pop in beside the hero object, stagger **180ms**, scale 0.8→1 spring, slight y rise. They name the ingredients ("+ Remotion", "AI", "animations", "React"); max 3 visible, they exit by shrinking into the next morph.
- **Card row:** 3–4 black cards stagger in **160ms** apart, each from y+40, rotate -2°→0, blur 10→0, spring settle; a white pill label rises under the row. Cards hold, then blur out together (blur 0→14, opacity→0, 500ms) into the next sentence.
- **Stage inversion:** background and ink swap fast, **~250ms**, no lingering mid-gray frame while the hero pill stays put and inverts with it. Links appear under the pill in blue, underlined, stagger 300ms, blur-fade.
- **Calm regime:** deliberate holds are the style. Something small stays alive (caret blink, ring timer sweep, emoji bob ±4px, shadow breathing) but nothing bounces, spins, shakes, or flies across frame. Camera is static; scale changes belong to objects, not a zooming camera. No parallax rooms, no particles, no light sweeps, no gradient text.
- **Audio:** narration carries timing; words land on their spoken timestamps. Music, if any, sits under voice; soft whoosh/pop only on morph landings, synced within 50ms. Measure final loudness (about -14 LUFS social default) and true peak; never claim audio was heard when only measured.

## 3. Scene template (the reference structure, reuse it)

Map any script onto these beats; drop or repeat beats, keep the order logic: question → answer pill → how → ingredients → control scene → result → proof → invitation.

- **A. Question (0–4s):** empty stage, sentence builds word by word, accent on the payoff phrase, hold.
- **B. Answer pill:** black rounded rect morphs in over the sentence center, becomes a pill: orange ring/timer + one-word answer ("Absolutely"). Hold 1s.
- **C. How card:** pill expands to a black card, typed line inside ("And here's how."), caret. Card morphs into a phone at left; title + chips stack at right.
- **D. Player:** a black video-player card springs in right of the phone, play triangle becomes pause, then editor UI; ingredient chips line up below. Phone and player hold as a pair.
- **E. Invert + search:** stage flips black, white search pill types the control phrase ("Custom skill files"), blue underlined links stagger in below (Timing · Transitions · Motion design).
- **F. Result:** flip back to light, short sentence ("The result?"), card row staggers in, white pill label under it ("normally hours", accent on "hours").
- **G. Proof sentence:** cards blur out, small floating emoji/icons drift around a centered phrase ("and companies"), black pill with the punchline lands below.
- **H. Invitation + DM ending:** white emoji pill ("yourself?"), then a DM/message card rises, typed keyword becomes a blue bubble, folder + file icons stagger in beside it, final hold 1.5s+. End on the composed frame, never fade to empty.

## 4. Build recipe (deterministic, any agent)

One HTML file, fixed stage size, `window.seek(t)` pure function of `t` in seconds. No CSS transitions/animations, no timers, no wall clock, no `Math.random()` in render. Fonts loaded before frame one. Render with headless Chromium (Playwright) frame by frame, encode FFmpeg H.264 `yuv420p`, CRF 16–18, 30fps default (60 for morph-heavy pieces), versioned outputs, never overwrite the previous render.

```js
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const lerp=(a,b,u)=>a+(b-a)*u;
const easeOut=u=>1-Math.pow(1-u,3);            // long calm ease
const seg=(t,t0,t1)=>clamp((t-t0)/(t1-t0));
// closed-form spring, damping zeta, response in seconds
function spring(t,t0,zeta=0.9,resp=0.55){
  const x=Math.max(0,t-t0), w=2*Math.PI/resp;
  if(zeta>=1) return 1-(1+w*x)*Math.exp(-w*x);
  const wd=w*Math.sqrt(1-zeta*zeta);
  return 1-Math.exp(-zeta*w*x)*(Math.cos(wd*x)+zeta*w/wd*Math.sin(wd*x));
}
// word i of a sentence starting at t0, speaking-pace stagger
const wordU=(t,t0,i)=>easeOut(seg(t,t0+i*0.29,t0+i*0.29+0.45));
// morph one rect into another: geometry + radius on the same spring
function morphRect(t,t0,a,b,dur=0.8){
  const u=spring(t,t0,0.9,0.55), s=seg(t,t0,t0+dur);
  return {x:lerp(a.x,b.x,u),y:lerp(a.y,b.y,u),w:lerp(a.w,b.w,u),
          h:lerp(a.h,b.h,u),r:lerp(a.r,b.r,u),
          blur:Math.sin(Math.PI*s)*7}; // blur peaks mid-morph, resolves on land
}
```

DOM/SVG stage is preferred (real text, hairlines, pills); canvas only for a shape the DOM cannot draw. Every visual value computed from `t` alone; same `t`, same pixels, any order. Long films (>30s) follow `motion-design` checkpoints, segments, and state file; this skill's grammar stays locked inside them.

## 5. Gate (all must pass, measured on the final MP4)

1. Contact sheet covering the **whole** duration with burned timestamps, frames extracted from the final file, looked at beside section 3 beats. No scene missing, no black/corrupt frames, nothing clipped at edges. For template proofs, a side-by-side sheet against the reference at the same timestamps: every beat present in the same order, object sizes within ~15% of the measured sizes in section 1, no skipped player/card-row/emoji beats, no tofu/missing glyphs.
2. Zero hard cuts: every transition is morph, inversion, or blur-through, verified on mid-transition frames.
3. Sentence type small and centered, stage `#f5f5f7` (or inverted `#000`), one accent per scene, >=60% negative space, one hero per frame.
4. Word stagger 260–320ms and synced to narration timestamps when voice exists; finished sentences hold >=0.8s readable; typing 45–60ms/char with caret.
5. Morphs 700–900ms spring-settled, blur resolving on land, no bounce on calm objects, no linear easing anywhere.
6. Duration/resolution/fps as contracted; loudness and true peak measured; audio sync checked; "measured, not heard" stated when true.
7. No Apple logo, product shot, SF font file, or reference text/footage reused; UI is original simplified drawing; facts and numbers real or clearly the user's script.

Failing any item = fix and re-render the affected segment. Known failure modes from the first proof (all fail): compressing to 12s and skipping beats, sentence/object sizes far under measured, blank phone with placeholder bars, gray mid-inversion frame, typing still unfinished when the beat ends. A pretty contact sheet with a hard cut or giant type is a fail, not a style choice, inside this skill.

## Credits

Grammar measured from @brandlogistics' TikTok film (7710005845664255265); Apple HIG Motion and WWDC *Designing Fluid Interfaces* for spring parameters; OlafMotion's Apple text-animation breakdown (blur/drift/long ease) and refs.video's measured Apple launch-film study (one idea per frame, calm holds) as cross-checks. Take the grammar, never content, logos, or footage.
