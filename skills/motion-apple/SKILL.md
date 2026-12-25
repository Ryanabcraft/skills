---
name: motion-apple
description: "Apple-style motion base for any subject: white/light stage, centered sentence arriving word by word with blur, calm spring morphs, constant overlapping animation never slides (next hero already entering while the current sentence is still readable), locked stable camera, safe margins, nothing clipped or exiting offscreen, one hero per frame, real photos/screenshots/material of the subject, scenes and words invented fresh for each subject — no default scene sequence, never the same script, objects, or ending twice. Use for Apple-style product/brand motion, premium minimal launch clips, montion apple, estilo Apple, fundo branco letras no meio."
---

# Motion Apple

> **This skill is a base, not a script.** Fixed: light stage, centered type arriving word by word, calm springs, one hero per frame, real material of the subject, constant overlapping motion. NEVER fixed: words, scenes, objects, order, ending. Every film is written fresh for its subject. Reusing the reference film's beats, phrases, pill/card/phone/player sequence, emoji pill, or DM ending because "the template says so" is a failure, not fidelity.
>
> **No excuses. Do it right the first time.** Verify the rendered result before delivering: extract frames from the final MP4, look at them, measure composition, motion, borders, timing, loudness. A defect you could have caught by checking is your defect.
>
> **Constant animation, never slides.** Something meaningful moves in every frame. Scenes overlap in place; heroes keep travelling inside the safe zone; the camera stays locked. The next hero is already entering while the current sentence is still readable — readable time is overlapped time, never waiting time. A frame that could be a presentation screenshot — settled, waiting, dead — is a defect unless it is a declared readable hold (section 2). If the film loses nothing as stills, it is slides; rebuild the choreography.
>
> **Recipes are sizing envelopes, not a sequence.** The archetype rects in section 3 exist so heroes are big enough and centered. Running them in table order (claim -> photo -> screenshot -> number -> cards -> end) as a default timeline is the repeated-script failure, even with new words pasted in. Order, opening, and ending come from the subject (section 0); the table only sizes what you chose.

Grammar measured from @brandlogistics' 34.4s Apple-style film (TikTok 7710005845664255265, credited; grammar only, never its text, logos, scenes, or footage), cross-checked against Apple HIG Motion and WWDC *Designing Fluid Interfaces*. Their site brandlogistics.nl sells skill-file packages for this workflow; never copy paid packages, prompts, or text. Clone the style, never the Apple brand, logo, product shots, or SF font files (use Inter or system-ui). Hard stops: deception, inaccessible or broken results, invented facts, unsafe or unlawful instructions, passing off others' work as your own.

Routing: this skill owns the Apple-style look and choreography. `motion-design` supplies the general render harness, checkpoints, and gate for long films. When the user says Apple-style, this skill's grammar wins; the subject decides everything else.

## 0. Start from the subject, not the template

The user says what they want (any subject, product, brand, offer, announcement) and tags `motion-apple`. Before any scene list:

1. **Research the subject.** Official site, real product, real facts, real numbers. No invented features, stats, prices, or claims. Stale price/date claims are a fail; date-check every number.
2. **Gather real material first.** Real photos, screenshots, logo (user-owned or rights clear), UI captures, press-kit/official assets, licensed stock only when real material truly does not exist. A film about a real subject with only drawn fake UI while real photos/screenshots exist is a fail. Drawn UI is for what cannot be captured: detailed and honest, never placeholder bars or gibberish. Keep an **asset manifest** per asset: source URL, rights holder, license and scope (channel, commercial use, territory, term), retrieval date, original dimensions, crop box, hash. "Found on the official site" without an explicit license fails commercial use. Same for music, voice (clone consent included), and fonts (real file name + hash, never "Inter-like"). Real material covers **>=70% of hero area-time** when it exists: sum(real hero area x visible duration) / sum(all hero area x visible duration), claim and end scenes excluded from both sides. Drawn cards, numbers, and pills count in the denominator and never as real; a card row counts as real only for its actual photo/screenshot inset area. If drawn scenes push the ratio under 70%, put real material inside them (photo in the card, screenshot behind the number) or cut a drawn scene — do not relabel drawn UI as real. Claiming real material does not exist requires a pre-render search log. AI/drawn material is labeled in the manifest and never counted as real. Audit screenshots for PII, notifications, third-party marks; strip EXIF.
3. **Write the film for this subject.** One message, an arc that fits (problem->answer, before->after, feature tour, announcement, comparison, story), scenes chosen because this subject needs them. If the previous film's scene list fits unchanged, rewrite it. Mine the subject first: its concrete nouns, verbs, numbers, named features, places, and the exact things visible in the gathered photos/screenshots. Sentences are built from that mine, not from launch-film filler.
   - **Sentence<->proof lock:** every sentence names or points at something visible in its own frame (the feature in the screenshot, the object in the photo, the number on screen). A sentence floating over unrelated material is a caption, not a beat.
   - **Swap test (pass/fail per sentence):** paste the sentence into a film about a different subject. If it still fits unchanged, it is generic — rewrite it with a subject-specific noun, number, or verb. Banned filler that always fails the swap test: "feito para você", "simples assim", "tudo em um só lugar", "descubra/conheça" + name, "a nova forma de…", "pensado nos mínimos detalhes", and their English equivalents, unless the subject's own real copy says it and it is quoted as such.
4. **Vary deliberately, checked before render.** Sentence shapes (question, statement, fragment, number-led), heroes (photo, screenshot, device, card, chart, logo, object), compositions (centered, split, full-bleed photo on light stage, card row, single-object morph), endings (logo lockup, URL, price, date, invitation, quiet hold). Same grammar, new film every time. Max **2 consecutive scenes** with the same hero-top/caption-below anchor; per 20s at least one composition change shifting the anchor **>=12% of frame height**. Against the previous film made with this skill (and the reference), the storyboard must differ in at least **2 of**: opening hero type, arc, ending type, composition-anchor pattern — and must not repeat any ordered scene-type triple. This is a pre-render check on the storyboard, not only a post-render gate measurement (section 6.4); discovering repetition after rendering means the storyboard step was skipped.

Ask only for a missing fact that changes the film. Never ask the user to re-specify style: the base below is the style.

**Storyboard before render, hashed.** Scene list with id, t0 (enter start), land time, readable-end R, handoff start H (definitions in section 2 — three different times, never one ambiguous "settle"), declared holds, declared full-bleeds, sentence text, hero, accent words, and a **motion ledger**: one named progressing event per 250ms bin (word arriving, morph geometry, internal zoom/scroll toward a named feature, count, card stagger, handoff overlap). A bin whose only event is micro-drift, Ken Burns, or a blinking caret is a dead bin; two consecutive dead bins outside a declared hold = rewrite the choreography before rendering. Hash the storyboard into the render log. Retro-declared holds/full-bleeds after seeing measurements = fail.

Publish flow: render -> gate (section 6) on the final file -> versioned filename (`<subject>-motion-apple-vN.mp4`, never overwrite) -> publish to the named target (default: deliver MP4 + contact sheet + poster in chat) -> verify the published copy -> report path/link, material and sources, deviations.

## 1. Composition and typography (measured, not vibes)

The classic failure of this style is everything undersized and top-heavy on an empty stage. These budgets are pass/fail, measured per scene on settled frames:

- **Occupancy:** combined content bounding box **58–72% of frame height** (16:9), **62–78%** (9:16) for hero scenes; centroid x **48–52%**, y **47–53%** for **every** scene, no exceptions — a top-heavy claim/number/end card is the classic empty-stage failure. Top vs bottom empty space differ by **<=8% of frame height**. Actual side margins **10–16% each** (16:9); margin >22% on any side = hero too small, fail. The safe zone is a floor, not a target. Declared exception, occupancy only: display-claim, number, and end-lockup scenes may run **43–52%** height **iff** centroid stays 47–53% and (except the end card) the next hero is already entering during their readable time, so the frame is never an empty slide. The section 3 rects are computed to satisfy this; if you move a rect, recompute occupancy and centroid — do not trust the table after editing it.
- **Hero sizing** (replace any "60–90% of height or width" thinking):
  - 16:9 (1920x1080): screenshot/photo **68–78% width**, <=68% height; logo mark **24–30% of height** opening, **28–34%** end card; card row **76–84% width total, 44–48% height**; waveform **62–72% width, 14–20% height**; timeline/steps **72–80% width**.
  - 9:16 (1080x1920): hero **84–90% width, 38–52% height** (platform UI caps it near 880x800); logo **34–42% of width**; hero+sentence group **58–70% of height**.
  - 1:1: hero **78–86% width, 48–60% height**. 4:5: **82–88% width, 42–55% height**.
- **Gap hero<->sentence: 3.5–5% of frame height** (38–54px @1080p). Bigger gaps read as disconnected elements, not a group.
- **Stage:** flat white/light `#ffffff`–`#f5f5f7`, no gradient, grain, particles, vignette. One inverted black scene allowed when the subject earns it, never a mandatory beat; never a colored background. **Ink:** `#1d1d1f` primary, `#6e6e73` secondary (4.66:1 on `#f5f5f7` — barely passes; any opacity residue kills it).
- **Type scale** (sentence = 1x): sentence **60–72px** @1920x1080 when paired with a hero, **88–110px** for a sentence-only claim scene, **132–152px** for a display-claim archetype (section 3; display tier, max 2 lines — do not confuse the two claim tiers), **58–68px** @1080-wide formats; display/number **2.2–3.0x** (140–200px), weight 700; a short sentence (<=24 chars) paired with a hero may rise to **76–88px** to reach its span floor below — short text at 60px spans ~28% of frame width and fails, so size up or add words, never leave it small and centered on emptiness; caption paired with hero **0.9–1.0x, never smaller**; card title **0.62–0.72x** (36–42px); card body **0.48–0.55x** (28–32px), weight 400–500 in secondary ink; URL/labels **>=24px @1920**. **Nothing readable below 24px @1920 / 22px @1080-wide.** All-semibold = no hierarchy. Tracking/leading by size: sentence -0.015 to -0.02em, line-height 1.08–1.15; body tracking 0 to +0.01em, line-height 1.35; uppercase labels +0.08em.
- **Sentence discipline:** **3–7 words, 18–42 characters, one clause, one payoff.** Over 7 words = split into two beats. Two sentences in one line only if <=5 words total. Finished sentence spans **48–72% of frame width** (16:9; claim scene 62–82%) or **72–86%** (9:16); if it spans less, shorten the sentence or raise size — never shrink below the floor to fit. 16:9: **one line only**; exceeding 72% width means cut words, not type size. 9:16: max 2 lines, 14–22 chars/line, break at a clause boundary, last line >=40% of first line's width, no orphan word under 4 chars alone on line 2. Sentence center x = **50% always**, re-centering as words arrive; left-anchored captions growing rightward are a fail.
- **Accent budget:** **1–2 words, <=25% of sentence characters, one accent element per scene**, same weight as surrounding words (color is the only signal). The logo's brand color counts as the accent — one brand color per film, not two. If the hero itself is accent-colored, the sentence is 100% ink. Never accent color **and** underline on the same phrase. Accent must pass contrast (section 6): `#f56300` on white is 3.15:1 and **fails** sentence text; darken the accent or move it to display size. Meaning is never carried by accent color alone.
- **Screenshot legibility:** smallest meaningful UI text renders **>=20px** at final 1920 width (>=11px absolute floor at 1080p delivery, verified on a full-res crop); otherwise crop/zoom **1.6–2.2x** into the named feature. A full desktop UI at 58% width puts UI text at 8–12px: decorative dark rectangle, not proof.
- **Objects:** near-black pills/cards/devices when drawn; real photos/screenshots keep real colors inside clean rounded frames (radius ~28–52 scaled) with one soft large low-opacity shadow (`0 24px 64px rgba(0,0,0,.16)`; heroes whose rect margin is <12% of width use `0 18px 48px rgba(0,0,0,.14)` so the shadow fades inside the margin instead of being clipped by the frame edge), never hard shadows, never glow. White/near-white heroes need edge separation (visible shadow/border) along >=90% of the perimeter — white-on-white disappearance is a fail.
- **Visual envelope, budgeted:** every element's envelope = rect + shadow reach + blur halo (~24px) + enter scale (0.97->1 grows outward from center) + rotation corners + travel. Hard content (hero rect, sentence, chips, cards, logo) stays inside the safe zone at every frame including mid-morph overshoot; shadow and halo may extend into the margin but must fade to stage color before the frame edge — a shadow or halo visibly cut by the frame border is offscreen content, fail. Check the envelope at maximum extent (mid-morph, max scale, max rotation), not only on the settled frame.
- **End lockup:** height **38–46% of frame height**: logo 28–34% H, name **64–80px**, URL **30–36px**, gaps 20px/28px. End composed, never fade to empty; the end hold is the one declared stillness, entered through the handoff overlap like every scene.
- **Crop/subject gate (hard):** subject head >=8% of photo height from top edge, no decapitated faces, subject >=55% of photo height, clipped highlights <=2%; remove the caption and the subject must still be identifiable, else replace the photo. Hierarchy ratios sentence:caption:card-title:card-body:end-name approx 92:64:40:30:108 @1920, adjacent levels >=1.35x. Proof is a fresh subject passing the gate at phone size; a side-by-side clone of the reference is never proof.
- **Real material treatment:** effective resolution after crop / displayed pixels **>=1.0 linear** (>=1.5 preferred); citing a 6000px original cropped to 400px fails. Aspect distortion <=0.5%, logo never stretched, clearspace respected. sRGB conversion with correct BT.709 range flagging; clipped highlights/shadows inside hero <=2% each; exposure across product shots within 0.5 EV; before/after pairs matched within 0.1 EV, same crop/scale within 2%, or the comparison is rigged. Cutout halo/fringe visible at 200% zoom = fail.

## 2. Motion grammar

**Three times per scene, never one ambiguous "settle".** Confusing them is how overlap collapses into slides (morph lands, film waits, fade, next slide):
- **Land** — the hero morph finishes: first t where |u-1| < 0.002 and |velocity| < 0.01/s, precomputed in the storyboard.
- **R (readable end)** — sentence complete + **0.8–1.2s** of readable time. The sentence itself does not drift, scale, or travel during readable time (a scaling sentence reads as camera wobble and boils the text); motion during readable time comes from the hero and from the incoming scene, below.
- **H (handoff start)** — **H = R - 0.50s**: the next hero starts entering while the current sentence is still fully readable. Overlap is measured from H, not from land. A scene whose next scene starts at or after R is settle-then-next, banned.

- **Word-by-word sentence:** reading order, stagger **260–320ms** (quantized to whole frames: 8–10 @30fps, 16–19 @60), synced to narration word timestamps when voice exists (section 5). Each word: opacity 0->1, blur 12px->0, y +14px->0, scale 1.04->1, over **450ms**, `cubic-bezier(0.16,1,0.3,1)`. Re-centers smoothly, never jumps, never boils: pre-measure word widths after fonts load, position absolute, animate `transform: translate3d` only, snap final x to integer (section 4). Re-centering moves landed words as **one rigid group**, monotonic leftward, velocity capped so no word travels >40px in any 100ms, zero overshoot, and the group is pixel-still from sentence-complete to R. Per-word independent x animation after landing = wobble, fail.
- **Morphs, not cuts:** morph geometry (x, y, w, h, radius) over **700–900ms** on a spring, damping **0.9**, response **0.78s** (response 0.55 settles in ~0.48s and leaves a dead blur tail inside a 800ms morph — the numbers must agree). **Translation is monotonic:** clamp spring u to <=1 for x/y so the hero never overshoots its center and swings back — that swing is the wobble this style gets rejected for. Overshoot <=0.5% is allowed on scale/radius only, never on sentence position. 4–8px blur mid-morph resolving on land; blur halo needs ~3x blur (24px) of padding inside the element or `filter` clips it into a visible rectangle on white, and the halo is part of the visual envelope (section 1). Container animates the rect; inner content animates only opacity/blur/translate <=12px; **font size never scales with the container** (reflow jitter / distorted text). Content crossfades only after the shape is ~65–90% arrived. Zero hard cuts unless the user asks.
- **Overlap is mandatory, in place, on this exact handoff clock** (both scenes centered in the same composition zone):
  - **H = R-0.50:** incoming hero starts entering (morph 700–900ms, scale 0.97->1, travel <=18px toward center, blur 8->0). Incoming sentence does **not** start yet.
  - **R-0.05 to R+0.50:** outgoing hero exits in place — light hero: alpha 1->0 over this window, blur 0->6px, scale ->0.985, travel <=12px toward center, never toward an edge. Dark hero: **cover mode** — outgoing stays opaque while the incoming hero morphs over it; outgoing is removed only when covered >=92% by area, or fades in <=160ms after cover. A dark screenshot alpha-fading over white is a gray slab, banned at any duration; the 380ms enter / 280ms exit alpha curves below apply to light heroes and text, never to a dark hero container.
  - **R to R+0.28:** outgoing sentence exits (alpha 1->0, blur 0->6px); its accent dies first (alpha 0 by R+0.15) so two accents never share the frame.
  - **R+0.20:** incoming sentence's first word starts (outgoing sentence alpha <0.35 by then); incoming hero lands ~R+0.30 while its words are arriving.
  - Result that must hold: **both heroes visible (alpha >0.05) with at least one geometry still changing for >=500ms**; never both heroes above alpha 0.85 for more than 120ms (cover mode: outgoing occluded, not alpha-stacked, so it does not count); both sentences above 35% opacity for >120ms = illegible double-text, fail. Sentence->hero is a shared-layout move (sentence shrinks/rises to caption position, hero is born beneath), not a centered text-over-photo crossfade. Nothing exits toward an edge, nothing enters from offscreen, no gray slab sweeping across.
- **Camera locked, motion inside the frame:** stage/root transform is **identity in every frame** (`__state(t).camera = {x:0,y:0,scale:1}`, section 4) — no ambient drift/pan/push/parallax, no whole-sentence drift, no simultaneous independent drifts. On a white stage any of those reads as the whole film shaking and pushes content to the edges. Constant animation comes from content: words, hero geometry morphing inside its fixed frame, internal zoom/scroll clipped inside the hero, waveform/count/sweep. **One primary motion + at most one secondary per beat**, same direction sign (hero internal pan and card drift moving opposite ways = wobble). Card bobbing after landing is not a motion source; cards move because they are staggering in, morphing, or handing off. A camera move only when intentional and named in the storyboard (one slow push toward a named feature, inside the hero clip, never the stage). Never game motion metrics with global camera movement.
- **Safe margins, hard rule:** all hard content — hero rect, sentence, chips, cards, logo — inside the safe zone at every frame, mid-morph included: at 1280x720, x 110..1170, y 70..650 (scale proportionally, ~8.5% sides, ~9% top/bottom), plus platform UI zones per format (section 5). Chips/callouts fully inside their hero frame with >=16px inset, never straddling the edge. Shadow/blur halo may use the margin but must fade to stage color before the frame edge (visual envelope, section 1); a clipped shadow/halo at the border is a fail. Anything hard touching the frame border outside a declared full-bleed photo is a fail.
- **Hero never parks, and drift does not count as motion:** photos Ken Burns inside their frame (bounded, section 4, <=4px/s, one direction), screenshots scroll/zoom toward the named feature, numbers count/sweep. But Ken Burns, micro-drift, and caret blink are **background aliveness, not beats**: they never satisfy the motion ledger (section 0) for more than **0.6s** on their own. If the only thing moving is drift, the scene is a slide with a screensaver — add a word, a morph, an internal zoom step, a chip, or start the handoff earlier.
- **Calm regime, constant motion:** smooth springs, no bounce/spin/shake/fly-across, no particles, light sweeps, gradient text. Calm does NOT mean still. Readable time (to R) is not a hold because the handoff overlaps it. True holds are the only exception: declared in the storyboard with start/duration (max **1.0s**, end card **1.5s**, QR hold >=2s if a QR must scan), total holds **<=10% of runtime**, never adjacent; micro-drift never converts a hold into "motion" for the gate. Undeclared stillness is dead time.
- **Calm ceiling:** hero scale rate <=8%/s outside morphs, no direction reversals >2 per beat, flash rate <=3/s. Constant motion is not agitation.
- **Typing** (only when the subject involves text input): **45–60ms/char**, blinking caret, exact scripted text, finished before the beat ends.
- **Chips/cards/rows:** stagger **160–180ms**, spring land, slight rise/rotation resolving to 0, blur resolving on land; real features/numbers, max 3–4 visible.

**Scene time budgets** (t0 to next scene's H, i.e. readable time already includes the 0.5s overlapped handoff; total runtime = sum of budgets + final scene's R-to-end tail; over contract = cut a scene, never accelerate word stagger below 260ms, never buy time by removing the overlap):

| Scene | Budget | Basis |
|---|---|---|
| Sentence | 2.2–3.8s | (n-1)x0.29 + 0.45 + hold 0.8; max 9 words hard, 7 by discipline |
| Photo hero | 2.4–3.2s | enter 0.8 + Ken Burns >=1.2 + overlapped exit |
| Screenshot | 3.0–4.5s | enter 0.8 + zoom 0.9 + hold 0.6 + chip 0.4 |
| Number | 1.8–2.6s | count 0.9–1.4 + hold 0.8 |
| Card row | 2.6–3.4s | 3x0.17 stagger + land 0.6 + handoff overlap |
| List | 2.4–3.6s | lines x 0.11 + 0.38 + hold |
| Logo/end | 1.2–1.5s | declared hold, composed and still |

## 3. Scene building blocks (pick and order per subject)

Ingredients, not a sequence. Use what the subject needs, invent new ones in the same grammar when none fit:

- **Sentence scene:** centered words build the claim; accent on the payoff.
- **Photo hero:** real photo morphs in large on the light stage, caption sentence above or below.
- **Screenshot/device scene:** real UI in a device/browser frame, internal zoom toward the named feature, callout chips naming real features (chip enters after zoom lands +150ms, never chasing a moving target).
- **Number scene:** one real number counts/lands large with a small sentence; source real.
- **Comparison:** before/after or A/B as two calm cards, one accent marking the winner, matched crop/exposure.
- **Card row:** 3–4 real proof/feature cards stagger in with real captions at readable sizes.
- **List scene:** short lines arrive one by one beside a hero, each a checkable fact; block height reserved from frame 0.
- **Logo/ending scene:** real logo or name lockup at end-lockup scale, URL/date/price/CTA as the subject demands.
- **Inverted scene:** black stage, white type/object, only when contrast serves the story.

Anti-repetition check before rendering: list the scenes; if words, objects, or order match the reference film or the last film made with this skill, rewrite. The reference's specific beats (answer pill, search pill with blue links, emoji pill, DM keyword ending) appear only when the subject genuinely is about that.

### Template recipes — exact rects @1920x1080 (scale proportionally, never shrink to fit)

Weak films in this style share one root cause: everything undersized on an empty stage, type too small to read on a phone, heroes floating top-heavy. These rects are the floor. If a settled frame looks emptier than the reference contact sheet, it fails before any metric runs.

Rects below are recomputed to pass section 1 (occupancy + centroid 47–53%); earlier versions of this table failed their own gate (screenshot/card/number/split centroid 44–46%, top-heavy). Sentence y = top of the sentence block; gap to hero 38–54px.

| Archetype | Sentence | Hero rect (x,y,w,h) | Occupancy / centroid | Notes |
|---|---|---|---|---|
| Display claim | 132–152px, max 2 lines, block 200,280,1520,340 | none; black pill 610,680,700,120 may morph beneath | 48% / 50% (declared exception) | opening/pivot; accent payoff only; next hero enters during readable time |
| Photo hero | 60px at y140 (or caption-below: hero y150, sentence y844) | 240,250,1440,640 r40 | 69% / 48% | Ken Burns inside clip, scale 1.06->1.12, pan <=4px/s, one direction |
| Screenshot/device | 60px at y128 | 280,240,1360,660 r36 | 72% / 48% | internal zoom to named feature: 1->1.28 only if UI text already >=20px at final width, else crop/zoom 1.6–2.2x (section 1 legibility wins over this rect); chip inside hero, >=24px inset, after zoom lands +150ms |
| Number proof | label 30px caps y280; sentence 60px y630; source 28px y730 | number 190px tabular, block 360,350,1200,240 | 45% / 48% (declared exception) | count easeOutExpo, never spring overshoot; real photo/screenshot strip behind/below the number preferred (area-time, section 0) |
| Card row | 60px at y216 | cards x192/720/1248, y340, 480x500 r36; photo inset 24 h260; title 40px; body 30px | 58% / 49% | stagger 170ms; cards move by staggering/morphing/handoff, no idle bobbing |
| Split list | 60px at y150 | hero 192,260,900,620; list 1180,292,548,560, rows 92px, 34/28px | 68% / 48% | block height reserved frame 0 |
| Comparison | 60px at y176 | cards 192,300,720,580 and 1008,300,720,580 | 66% / 49% | matched crop/exposure; one winner mark |
| Inverted scene | 104-132px white on black | black panel morphs in place from rounded rect to full stage, shrinks back out | full stage (declared) | NEVER crossfade the stage color (gray wash frame = fail); text exits before panel shrinks past it |
| End lockup | name 72px at y630, URL 34px at y720 | logo 800,290,320,320 (or wordmark 640,350,640,200, name/URL shift down to keep centroid 47–53%) | 43% / 48% (declared exception) | composed, never fade to empty; only scene allowed a true hold |

**No timeline template.** There is deliberately no default scene order or duration map here: a fixed claim->photo->screenshot->number->cards->end timeline is how every film becomes the same film with swapped words. Build the timeline from the storyboard (section 0): each scene gets t0, land, R, H on the handoff clock (section 2) — incoming hero at H = prev R-0.50, incoming words at prev R+0.20, stagger 290ms, hero internal motion from land to H of the next scene. If a subject genuinely needs the table order above, the storyboard must say why this subject needs it and still pass the vary-deliberately check against the previous film.

Sentence recentering recipe: words sit at final relative positions inside a group; the group x interpolates from (center - firstWord/2) to (center - totalWidth/2) with arrival progress, so the sentence visibly re-centers as words land — rigid group, monotonic, velocity-capped, pixel-still after completion (section 2). Left-growing text and right-overshooting text are both fails; check the first, middle, and last settled frames.

Density gate (visual, before metrics): lay the contact sheet beside the reference's. Fail if any settled hero-scene frame has >42% empty stage (declared claim/number/end exceptions: >57%), sentence under 48% width, hero under 68% width (16:9 photo/screenshot), centroid outside 47–53% on any scene, card body unreadable at 390px-wide contact, or an end card that is just small text on white. Metrics never rescue an empty-looking film.


## 4. Build recipe (deterministic, any agent)

One HTML file, fixed stage size, `window.seek(t)` pure function of `t` in seconds, plus `window.__state(t)` returning per-scene `{alpha, rect, blur, land, R, H}` and `camera:{x:0,y:0,scale:1}` from the same math (the gate verifies overlap and the locked camera from state, not pixel vibes). No CSS transitions/animations, no timers, no wall clock, no `Math.random()` in render, no `getBoundingClientRect()` during render (measurement only in setup; render reads constants).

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
  const u=spring(t,t0,0.9,0.78), uxy=Math.min(1,u); // x/y monotonic, no wobble overshoot
  return {x:lerp(a.x,b.x,uxy),y:lerp(a.y,b.y,uxy),w:lerp(a.w,b.w,u),
          h:lerp(a.h,b.h,u),r:lerp(a.r,b.r,u),
          fs:Math.exp(lerp(Math.log(a.fs),Math.log(b.fs),u)),
          contentAlpha:seg(t,t0+dur*0.65,t0+dur*0.9),
          blur:Math.sin(Math.PI*seg(t,t0,t0+dur))*7}; // +24px halo padding inside
}
// Handoff clock (section 2): H = R-0.50 incoming hero enters; outgoing hero exits
// R-0.05..R+0.50 (light heroes only; dark heroes use cover mode, alpha stays 1);
// outgoing sentence exits R..R+0.28; incoming words start R+0.20.
const heroEnterAlpha=(t,H)=>seg(t,H,H+0.38);
const heroExitAlpha=(t,R)=>1-seg(t,R-0.05,R+0.50);
const sentExitAlpha=(t,R)=>1-seg(t,R,R+0.28);
// Translation never overshoots: clamp spring u for x/y (scale/radius may use raw u)
const springXY=(t,t0)=>Math.min(1,spring(t,t0,0.9,0.78));
// Mask reveal for photo/screenshot: feather fixed 24px, p=-5->105 in 700ms easeOut
const maskP=(t,t0)=>lerp(-5,105,easeOut(seg(t,t0,t0+0.7)));
// Count-up: NEVER spring (overshoot = number bigger than the fact). tabular-nums required.
const countU=(t,t0,dur=1.1)=>easeOutExpo(seg(t,t0,t0+dur)); // start 60% for large values
// List stagger 100-120ms/line (cards keep 160-180), block height reserved from frame 0
const lineU=(t,t0,i)=>easeOut(seg(t,t0+i*0.11,t0+i*0.11+0.38));
// Ken Burns bounded: scale 1.06->1.12, pan clamped so edges never show, speed <=4px/s @1280w, one direction; background aliveness only, never the scene's motion beat (section 2)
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
- SFX: peak **-18 to -12 dBFS**, never above voice; whoosh peak lands on morph land **±1 frame**; pop only on landings, max 1 per beat.
- Sync: visual word onset **-40ms to +80ms** of the spoken onset (visual may lead slightly, never lag). With narration, real word timestamps rule and stagger is a consequence. Gate: median |offset| <=60ms, p95 <=100ms, max <=150ms; whoosh vs landing p95 <=50ms; A/V drift start-to-end <=40ms. No word timestamps = "synced" claim banned.
- Files: master 48kHz/24-bit; upload **AAC-LC 192kbps stereo** (320 if music leads). Never MP3, never 44.1kHz.

**Captions:** the kinetic sentence is not automatically a caption. Either it is the literal transcript of the narration (then it IS the burned caption; no second text layer) or narration says something else and separate captions are **mandatory**. Two text layers saying different things = fail. Deliver burned-in for TikTok/Reels/Shorts (muted autoplay) **plus** SRT/VTT sidecar for YouTube/search/accessibility; platform auto-captions alone = fail. Max 2 lines, <=32 chars/line (9:16) / <=42 (16:9), <=20 CPS (ideal 17), cue 1.2–6.0s, gap >=80ms, onset 0 to +80ms after speech, names/numbers 100% accurate. Style: font >=4% of width (9:16: 44–52px @1080w; 1:1: 40–46px; 16:9: 40–48px @1920w), contrast >=4.5:1; on white stage ink text no box; over photo black pill 72–85% opacity, padding 16x24, radius 16. No karaoke competing with the sentence blur. Caption safe zones: 9:16 bottom edge <= y1520, width <=800px (x140–940, clear of the right rail x>=960); 1:1 y870–990; 16:9 bottom edge <= y984. Film must remain legible muted.

**Formats are separate renders, never crops or letterbox** (letterbox/pillarbox = fail). Pixel budgets when sentence + hero coexist:

| Format | Canvas | Sentence | Hero max | Forbidden zones |
|---|---|---|---|---|
| 9:16 | 1080x1920 | 58–68px, width <=864, 2 lines, y220–500 | 880x800, y540–1340 | top 0–180; bottom 1520–1920; rail x960–1080 (y1000–1650) |
| 1:1 | 1080x1080 | 58–64px, width <=864, y120–300 | 864x500, y340–840 | 72px margins |
| 16:9 | 1920x1080 | 60–72px, width <=1400 | 1440x660, y240–900 | bottom 984–1080 with captions |

16:9 sentence type is ~9–12px in a vertical phone feed: 16:9 is not a vertical-feed format, do not pretend otherwise; ship the 9:16 render for feeds.

**Encode:** upload file H.264 High, `yuv420p`, BT.709 tv-range tagged, CFR, GOP 2s, B-frames 3, preset slow, `+faststart`, AAC 192k. 9:16@30: CRF 17–18, maxrate 12 Mbps/bufsize 24M. 1:1@30: CRF 18, maxrate 10 Mbps. 16:9@30: CRF 16, maxrate 16 Mbps (above platform recommendation on purpose: survive re-encode). 30fps default; 60 only when hero speed >600px/s @1080p (bitrate x1.5); **24fps banned** (260ms stagger = 6.2 frames, broken rhythm). Blur over white bands in 8-bit: master 10-bit -> dither on 8-bit conversion, `aq-mode=3`; the no-grain rule does not excuse banding. Archive master: ProRes 422 or H.264 CRF 14–16, separate from upload.

**Poster and first frame:** poster is a dedicated export, never frame 0 and never mid-morph (blur <=2px, sentence complete and legible, hero settled; typically end-hold -0.3s or hero peak), 1080x1920 / 1080x1080 / >=1280x720, JPG q90 <2MB, key content inside the central 1:1 crop of 9:16 and outside platform UI zones, no duplicated caption, no clickbait diverging from the film. In the video itself, hero or first word visible within **<=300ms**; pure white >150ms = fail (dead hook in muted autoplay).

## 6. Gate (all must pass, measured on the final MP4)

**Evidence bundle, or it did not happen:** frame manifest (indices + hashes), contact sheet at **>=4fps, max gap 250ms, thumbnails >=320px wide**, full-res settled frame per scene, asset manifest, transcript, storyboard hash from the render log. Contact sheet covers the whole duration with burned timestamps, looked at; no black/corrupt frames, no tofu glyphs.

1. **Composition measured per scene:** content bbox %W/%H, centroid x/y, hero %W/%H vs the format table, sentence span %W, accent character %, smallest readable text px, hero-sentence gap. Any value outside section 1 ranges = fail. Phone check: contact sheet at 390px wide; sentence reads at >=11px equivalent, card body >=7.5px; needing zoom to read = fail.
2. **Legibility on final pixels, not CSS:** settled sentence contrast **>=4.5:1 every word including accent and secondary** (>=3:1 only display >=72px @1080p); sub-3:1 transition <=450ms after nominal landing. X-height >=22px @1080p and >=7px in a 640x360 downscale; OCR of settled frames >=98% words correct; <=2 lines, <=42 chars/line, sentence width <=82% of safe width. Text over photo: contrast vs local background, not stage color.
3. **Subject/material:** manifest complete (section 0), real material >=70% of hero **area-time** when it exists (claim/end excluded, drawn scenes in the denominator), effective resolution >=1.0, screenshot UI text legible, facts/numbers real and date-checked, no invented UI presented as the real product, no PII in screenshots.
4. **Freshness measured, and pre-checked:** store every film's transcript + scene manifest. Fail if transcript word-3-gram Jaccard >0.20 vs reference or previous film (subject terms whitelisted), scene-type sequence LCS >0.50 or any identical ordered scene triple, or >10% of settled-frame pairs vs previous film with pHash Hamming <=8/64 (hero+text crop, stage masked out). Within-film duplicate settled scenes (Hamming <=6) fail except declared before/after. Also fail if any sentence fails the swap test or the sentence<->proof lock (section 0), or if the storyboard's vary-deliberately check (2 of opening/arc/ending/anchor-pattern differ) was not recorded before render — new words over the same sequence is repetition.
5. **Timing measured from frames/state, not code constants:** word stagger 260–320ms (or narration timestamps), readable 0.8–1.2s to R with the sentence pixel-still and the incoming hero entering from H, morphs 700–900ms spring-landed with resolving blur, translation monotonic (no x/y overshoot reversal >1px on hero or sentence group), no hard cuts, no linear easing, no bounce on calm objects, scene budgets respected.
6. **Constant motion with semantics, no camera gaming:** decode every frame. The hashed motion ledger (section 0) is verified bin by bin: every 250ms bin outside a declared hold contains a named progressing event, and drift/Ken Burns/caret alone never covers >0.6s. Pixel check inside the text/hero ROI (shadow, caret, progress, background excluded), any rolling 0.5s undeclared window: centroid displacement >=4px @720p, bbox area change >=1.5%, internal hero scroll/zoom >=6px, or a new word/element progressing. Periodic motion with net displacement <4px over 1s is stillness regardless of changed-pixel count (a blinking caret + drift is pixels of nothing). Report changed-pixel fraction and longest dead stretch (<=0.4s undeclared) as supporting numbers; MAD alone is never the gate on a white stage. Declared holds excluded only if in the hashed storyboard, each <=1.0s (end <=1.5s), total <=10%, never adjacent. **Camera verified locked:** `__state(t).camera` identity at every sampled t and no root/stage transform in the render code. **Overlap verified from `__state(t)` + manifest on the handoff clock:** next.t0 = H within prev R-0.60..R-0.40; both heroes alpha >0.05 with a geometry changing for >=500ms across the boundary; prev hero alpha = 0 (or >=92% covered, dark cover mode) by prev R+0.50; both heroes >0.85 for <=120ms; both sentences >0.35 for <=120ms; incoming first word at prev R+0.20 ±0.05. Settle-then-next, next scene starting at/after prev R, or slide-off anywhere = fail.
7. **Border audit with teeth, every frame:** non-stage = deltaE00 >3 from stage color; fail on any **hard-content** connected component >20px in the outer bands (x<110, x>1170, y<70, y>650 @1280x720, scaled, plus platform UI zones); report max intrusion depth, not just count. Soft shadow/blur halo in the margin is reported separately and fails only if it reaches the frame edge still visibly darker than stage (clipped envelope, section 1) — shadow in the margin is not offscreen content, hard content in the band is. Full-bleed exception pre-declared, <=20% of runtime, never for text/CTA scenes. Chip inset >=16px measured from bounding boxes every frame. Zero hard violations required.
8. **Audio/captions/formats/encode/poster** per section 5: I/TP/LRA in band, sync tolerances, burned + sidecar captions checked, pixel budgets, bitrate caps and color tags, poster exported and looked at, first frame alive <=300ms. "Measured, not heard" stated when true.
9. **File integrity:** frame count = duration x fps ±1, duplicate/drop frames <=0.1%, VFR = fail, first/last frame non-blank within 100ms, SSIM vs lossless master >=0.98 (catches banding/chroma fringe on accent text), loop seam clean if looping, QR scans from final frame at phone size if present.
10. No Apple logo, product shot, SF font file, reference text/footage reused; no renamed-font or lookalike-logo evasion.

Failing any item = fix and re-render the affected segment. Known failure modes (all fail): same script/words/objects as reference or last film; default archetype-table timeline with new words pasted in; generic sentence passing the swap test (fits any subject); sentence over unrelated material (no proof lock); drift/Ken Burns/caret as the only motion for >0.6s; sentence group drifting/scaling during readable time; hero x/y spring overshoot swinging back (wobble); two independent drifts in opposite directions; fake drawn UI while real screenshots exist; undersized hero/sentence lost in empty stage; top-heavy composition; accent covering half the sentence or two brand colors competing; illegible card/step microtype; left-anchored caption; placeholder bars; gray mid-inversion frame or stage-color crossfade; empty stage with undersized type/hero; left-growing or right-overshooting sentence; typing unfinished at beat end; slide deck with fades; settle-then-next; double-text overlap mush; ambient camera drift; content crossing safe-zone/platform-UI borders; chips straddling hero edges; elements sliding offscreen; hero parked; undeclared dead stretch >0.4s; sentence re-centering jitter/boiling text; morph distorting text via non-uniform scale; radius/shadow popping mid-morph; Ken Burns cropping faces/product edges; screenshot scroll too fast to read; count-up overshooting or landing on a wrong number; truncated chart axes; stretched logo; CTA/URL too small or OCR-wrong; encoder banding on white stage; washed-out range mismatch; missing captions; copyrighted music; unconsented voice clone; stale claims; PII in screenshots.

## Credits

Grammar measured from @brandlogistics' TikTok film (7710005845664255265); Apple HIG Motion and WWDC *Designing Fluid Interfaces* for spring parameters; measured Apple launch-film studies (one idea per frame, constant calm motion, overlap) as cross-checks. Take the grammar, never content, logos, scenes, or footage.
