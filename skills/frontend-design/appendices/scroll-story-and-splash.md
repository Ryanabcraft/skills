# Frontend Design appendix: Scroll Story And Splash

> Style is not law (see core SKILL.md): style/material/layout/motion preferences here are defaults with tradeoffs; user, subject and brand decide and override them. Hard stops only: deception/dark patterns, inaccessible or broken results, invented facts, unsafe/unlawful instructions, others' rights.

Part of the frontend-design skill. The core SKILL.md decides when this appendix is mandatory; its rules carry the same weight as the core. Moved verbatim from the core to keep it lean; nothing was dropped.

### Apple scroll-driven story (recipe)

For cinematic brand/product/portfolio landings where the brief asks for Apple-style scroll animation. This lifts the routine parallax ceiling only inside one budgeted story sequence; the rest of the page stays calm.

- Structure: one pinned stage (`position: sticky`, height 100dvh inside a 250-400dvh scroll track) or CSS scroll-driven animations (`animation-timeline: scroll()` / `view()`) with a JS fallback (GSAP ScrollTrigger, Lenis-synced per appendix exact ticker pattern, or rAF lerp) where unsupported; reduced motion/weak phone skips Lenis entirely, native scroll is the fallback. Content is fully readable with JS off and under reduced motion: static stacked scenes, no pinned trap.
- Choreography in acts, mapped to scroll progress 0-1: hero word/product scales or rotates in (scale 0.92 to 1, blur to sharp), real material crossfades or morphs between states, giant type hands off to nav, one stat counts, final act lands the action. Each act overlaps the next (exit starts before entry ends); progress is scrubbed 1:1 by the user's scroll with light smoothing (lerp 0.08-0.12), never auto-playing, never scroll-jacked: native scroll speed, direction and momentum stay the user's.
- Layers: at most three depth layers (background, subject, foreground type), transform/opacity only, parallax ratio small (foreground moves 1.05-1.15x background), contact shadow kept, text legible at every progress point, screenshot proof at progress 0, 0.25, 0.5, 0.75, 1 on 390px and desktop.
- Budget: one story sequence per page, total pinned scroll under ~4 screens, images preloaded and sized, 60fps on a weak phone (throttle test), no backdrop-filter animation. Exit ramps: skip link past the story, keyboard/focus order linear through acts, find-in-page text present in DOM.
- Failures: scroll hijack or forced snap through the story, content invisible without JS, text over busy frame mid-scrub, pinned stage covering nav/CTA, jitter from unsmoothed scroll values, story repeated in every section.

### App launch and splash: one brand beat, never a fake wait

Adapted from @chodho_dev (Choma Dhova Dev), "App Launch Part 1": six splash styles, every one landing on the identical login screen. Pick exactly one style per product, chosen by the brand mark's geometry and by where it lands, never stack two:

1. **Scale + fade**: logo pops in with a slight overshoot, wordmark settles under it, then the whole mark zooms/fades away as the destination opens. The safe default for utility products and weak phones.
2. **Logo draw**: the mark's stroke draws itself (`stroke-dashoffset` on the real SVG path), then fills. Only when the mark is a clean single-weight outline; a detailed or photographic logo drawn this way reads broken.
3. **Circular reveal**: brand color expands from the mark as a growing circle (`clip-path: circle()`) until it owns the screen, then the destination opens inside it. Strong when the mark is round or the brand color can carry a full screen; the creator's own pick of the six, a preference, not a rule.
4. **Liquid fill**: the mark fills bottom-up like a vessel, then a wave mask clears it into the destination. Playful or liquid-adjacent brands only; on a bank or a clinic it reads as a toy.
5. **Shared element**: the splash logo flies and shrinks into its real place in the destination header (FLIP or `view-transition-name`), content rising around it. The strongest continuity when the destination already carries the logo; the end position must be pixel-identical to the resting header or the landing jumps.
6. **Curtain**: dark brand panel, name types or letters in, then the panel lifts and the destination rises under it. Wordmark-led brands; typing must finish fast or be skippable, never letter-by-letter hostage-taking.

Rules that keep a splash honest: it covers real startup work (auth check, first data, font/asset load) and ends the moment the destination is ready, total brand beat roughly 600-1200ms, exit overlapping destination entry so there is no blank gap; never add artificial delay after readiness to finish the show, and never fake a percentage on it. If startup runs long, the mark settles and an honest pending state takes over; if the app is already warm, a returning user, or a repeat visit, shorten or skip it. Splash is for cold app entry, not every route change. Any tap, key or scroll skips to the destination; reduced motion gets a static mark and a plain crossfade with no travel, zoom or typing; the splash is `aria-hidden` decoration, focus and screen-reader announcement land on the destination, never trapped on the splash. Preload the destination under the splash so the reveal swaps to finished content with zero layout shift; transform, opacity and clip-path only, tested cold, warm, slow-network and reduced-motion on a weak phone.

Comparing splash options for a user: hold the destination screen identical across variants and change one variable, the transition, with a visible index naming and highlighting the current variant, so the choice is about the motion, not about six different logins.

