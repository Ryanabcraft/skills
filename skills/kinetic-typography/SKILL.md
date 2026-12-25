---
name: kinetic-typography
description: "Animate text as the hero: word/character/line staggers, mask reveals, variable-font weight, text on a path, lyric and title cards. Use when typography carries the video or page. Auto-trigger PT/EN: tipografia animada, animação de texto, texto herói, título cinético, kinetic type, text animation presets."
---

# Kinetic Typography

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

Adapted in own words from iart-ai/motion-skills (MIT, https://github.com/iart-ai/motion-skills), merged with this repo's measured motion grammar. Credit the source; never copy a reference's brand, footage or copy.

**Reference research first, proportional tier named in the proof:** tiny fix/copy tweak/one component in an existing system = existing DESIGN.md/brand kit plus 1 viewed reference, one-line proof; standard page/film = official subject material plus 2-3 best-in-category viewed whole; flagship/new identity = 3+ watched whole with grammar extracted. Never zero research for a new visual identity, never a corpus for a button; shrinking the tier to skip work on a big job is a failed run. Grep `kinetic` in this repo's `references/` (`by-subject.md`, `sources.md`, `archived.md`) before web research; list what is taken and what is not copied. No visible proof means it did not happen; opening only what the user sent does not count. If offline, say so plainly and use archived examples, never claim viewing that did not occur.

## Static type first
Get the still frame right before motion: hierarchy, scale floors legible at phone size, one accent word by default in the accent color, generous empty space around small type or giant type cropped by the frame edge. If the still is weak, motion will not save it.

## Split granularity
Choose per meaning: character for hero words (stagger about 45ms), word for sentences at speaking pace (140ms, 80-250ms; with voiceover text lands 200-400ms before the spoken word finishes), line for editorial blocks. Split must preserve accessibility: aria-label with full text, split spans aria-hidden.

## Hard rule: visible base state, motion only enhances
The shipped HTML/CSS shows the final text fully readable with JavaScript off, blocked, or errored. Never put `opacity: 0`, `visibility: hidden`, or an off-mask transform in the base state waiting for JS or an animation library to rescue the hero: if that code fails, the headline must not vanish. An initial hidden state may only be applied by the same code that immediately plays the animation (WAAPI `fill: 'backwards'` below, or a `.js-armed` class added in the same frame as play, with a timeout fallback that removes it). Reduced motion means the settled final frame: do not split or animate at all, and keep a CSS backstop that forces the final state; static/video exports render that same settled frame.

## Minimal recipe: split + descender-safe mask reveal
Parent carries the full text (`aria-label`, on a heading or another element whose role takes an accessible name; for a generic wrapper use visually-hidden full text plus an `aria-hidden` visual copy instead), every mask/piece is `aria-hidden`, and plain text is the no-JS state:

```html
<h1 class="kt" data-kt="word">Typography that jumps</h1>
<style>
  /* Padding gives descenders (g/y/p/q/j) and accents room inside the
     overflow-hidden mask; equal negative margins keep layout/leading
     unchanged. Tune per font until a g/y/p test word clears. */
  .kt-mask { display: inline-block; overflow: hidden; vertical-align: bottom;
             padding: .08em 0 .16em; margin: -.08em 0 -.16em; }
  .kt-piece { display: inline-block; will-change: transform; }
  @media (prefers-reduced-motion: reduce) {
    .kt-piece { animation: none !important; transition: none !important;
                transform: none !important; opacity: 1 !important; }
  }
</style>
<script>
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('.kt').forEach(el => {
    if (reduceMotion.matches || !el.animate) return; // settled visible base stays
    const text = el.textContent.trim().replace(/\s+/g, ' ');
    const mode = el.dataset.kt === 'char' ? 'char' : 'word';
    el.setAttribute('aria-label', text);
    el.textContent = '';
    const pieces = [];
    text.split(' ').forEach((word, wi, words) => {
      (mode === 'char' ? [...word] : [word]).forEach(unit => {
        const mask = document.createElement('span');
        mask.className = 'kt-mask'; mask.setAttribute('aria-hidden', 'true');
        const piece = document.createElement('span');
        piece.className = 'kt-piece'; piece.textContent = unit;
        mask.append(piece); el.append(mask); pieces.push(piece);
      });
      if (wi < words.length - 1) el.append(document.createTextNode(' '));
    });
    // fill:'backwards' holds the first frame only during each delay;
    // no forwards fill, so cancel/failure returns to the visible base.
    pieces.forEach((piece, i) => piece.animate(
      [{ transform: 'translateY(115%)' }, { transform: 'translateY(0)' }],
      { duration: 500, delay: i * (mode === 'char' ? 45 : 140),
        easing: 'cubic-bezier(.22,1,.36,1)', fill: 'backwards' }));
  });
</script>
```

Mixed sizes on one line: use block masks per line instead of inline-block words, or the bottom alignment shifts baselines. If the padded mask reveals glyphs too early or overlaps the next line at tight leading, drop the mask and animate `clip-path: inset(100% 0 0 0)` to `inset(-.1em 0 -.18em 0)` on the piece with `line-height` at least 1.15: the negative final inset lets descenders paint below the line box.

## Reveal techniques
- Mask reveal: line rises inside an overflow-hidden mask, blur 8-16px resolving, scale from 0.94 or giant blurred shrinking to rest, rotation 2-6 degrees settling. Alpha-only fade is weak as the sole transition.
- Word swap: outgoing and incoming overlap 200-500ms, anchor word survives across scenes when possible.
- Variable font: animate weight/width axes for emphasis instead of color alone; check the font actually has the axis.
- Text on a path: SVG textPath, animate startOffset as pure function of time; keep baseline readable, never decorative illegibility.
- Ghost word: oversized outlined/faint word behind hero type fills white/minimal stages.

## Named presets, chosen by meaning
Keep a named preset vocabulary so a request like "scramble" or "liquid fill" maps to one known move instead of a fresh invention each time (catalog adapted with credit from @digify.product / Digify Motion on TikTok, 33s, "20 Text Animations"; names are generic technique names, never copy their stage, palette or copy). Pick by the word's job, one hero preset per scene, supporting text stays calm:

- Calm / editorial: fade-up, blur-in (focus pull with corner brackets when framing matters), tracking-expand (letter-spacing opens and settles), marker-highlight (accent sweep or underline draws under the key word after it lands), word-stagger, rise-squiggle (hand-drawn underline draws in as the word rises).
- Data / tech: typewriter (caret visible, per-character cadence, caret stops blinking once done), number count-up (tabular figures so width never jitters, lands on the exact real number, unit/label arrives with it), scramble-decode (random glyphs lock into the real letters left to right), decode-marker (a solid block sweeps across revealing glyphs behind it), RGB glitch (channel split + slice displacement, 2-4 frames on a beat, never sustained).
- Playful / impact: letter-flip (each glyph flips on its axis with a short stagger), sine-wave (per-letter phase offset, one pass, settles flat), blur-bounce (drops in blurred, one squash, resolves sharp), zoom-shake (scale punch with a few decaying shake frames for a hit word like BOOM), strike-rotate (line strikes through as the word tilts, for negation or a crossed-out old price).
- Dimensional: split-reveal (glyph halves part and rejoin), 3D-extrude (depth layers trail the face as it tilts in), liquid-fill (outline word fills bottom-up like a vessel), outline-extrude (outlined face with extruded depth, glow optional).

Preset rules: every preset ends on the exact final text, fully legible and still enough to read; the effect is the entrance, not a loop fighting the hold. Scramble/typewriter/decode never hide meaning from assistive tech (full text in aria-label from frame one) and never run so long the viewer waits for the word. Count-up only for real numbers. Reduced motion or a static export shows the settled final frame. Two impact presets in one scene cancel each other; sequence them across scenes instead.

Catalog / showcase format, when the piece itself demonstrates effects: same stage, same word length class, one preset at a time about 1-1.5s each, a persistent checklist with progress (n/total) and checkmarks ticking as each preset completes, then a recap grid replaying every preset at once before the single CTA. The checklist is the retention device: viewers stay to see the list finish.

## Timing
Entrance about 450ms, exit about 320ms, springs closed-form, no linear robotic easing outside tickers. Holds drift slightly; near-static frames under 5%. Beat-sync: word arrival is the sound hit, within 50ms.

## Gates, blocking
Stills at start/mid/end inspected, plus JS-off and reduced-motion stills showing the settled readable text: no clipped descenders in masks (test a word with g/y/p), no overflow at 360px, contrast holds in both themes for web, proofread hero text character by character. For video: duration exact, loudness at the platform/user target (about -14 LUFS default for social feeds) measured. Alpha-only, dead hold, a hero that vanishes without JS, or illegible phone type blocks delivery.

## Bans
Same entrance for every element without intent, bounce that fights the tone the user asked for, glow or gradient text as unexamined default, splitting that breaks screen readers, invented quotes or numbers.

## Harness and test corrections

- Harness: motion-design is the general rendered-film harness (deterministic `seek(t)`, timing chart, contact sheet, measured gates, two-pass loudnorm, near-static method); this skill leads the subject rules and inherits those gates. If motion-design is not loaded, apply the gates named here and say so.
- Catalog location: `references/` beside this SKILL.md when installed (the installer copies it into every skill), else the repo-root `references/`, else fetch `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say the catalog was not checked and do web research; never claim a catalog check that did not happen.
- Screenshot plan B, in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt. All four failing on a standard/flagship job keeps the stop-and-report block; only the small-task tier below may proceed, with the deviation named in the proof.
- Labeled demo exception to the real-material block: only when the person asks for a demo/mock/concept, or no real material exists yet, invented data/screens may be used if labeled beside the demo itself in readable type (example data, scripted demo, concept), never presented as real product, users, or results, and swapped for real material before publishing as real. Unlabeled invented material still blocks.
- Near-static under 5% by motion-design's reproducible method (10 fps, grayscale 320px, MAD < 0.35), count/total reported; loudness two-pass loudnorm to -14 LUFS measured on the final file where the piece has audio.

- Vertical composition balance: check stills in thirds. Visual weight must be distributed through the frame; a top-heavy layout with a dead, empty bottom (roughly the lower quarter carrying nothing but background, safe area excepted) fails unless the negative space is deliberate and anchored by an element, CTA, or ground line. Fix by scaling the subject, redistributing spacing, or moving the anchor down, then re-shoot the still.
- Illustration quality gate: one illustration style system per piece, subject-specific, checked at final size. Blob/corporate-flat illustration is a valid style when chosen deliberately and executed cleanly; mixed styles without intent, broken anatomy/hands, or AI mush at final size fails. If illustration cannot meet the reference bar, use real photo, type, or a clean diagram instead; a weak illustration is worse than none.
