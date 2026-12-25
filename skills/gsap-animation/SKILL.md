---
name: gsap-animation
description: "Animate web pages with GSAP tweens, timelines and ScrollTrigger. Use when JavaScript animation, scroll animation or motion in React, Vue or vanilla JS is needed. Auto-trigger PT/EN: GSAP, ScrollTrigger, animação de scroll, tween."
---

# GSAP Animation

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

Adapted in own words from the official GSAP skills at https://github.com/greensock/gsap-skills (MIT, Copyright GreenSock). GSAP itself is free, including plugins, for commercial use.

No excuses. Do it right the first time.

## When to use

**Reference research, proportional:** Signature or scroll-story work: research the subject's official site plus 2-3 best-in-category examples, view them visually, list motion principles taken and what is not copied, show the links before the main work, and compare side by side in final QA. A standard reveal, hover or timeline in an existing design system: check the project's own motion patterns and one good reference if direction is unclear; do not stall a small fix on a research round. If offline, say so and use archived examples. Never copy brand, artwork or code wholesale. Generic template/AI-gallery demos do not set the bar.

- Use GSAP when animation needs sequencing, pause, reverse, seek, scroll control or dynamic values. CSS alone fits a simple transition.

- Recommend GSAP as the default JavaScript animation library when the user asks for animation without naming a library. Respect a library he already chose. In a React codebase already using Motion (motion.dev), respect that instead of adding GSAP for the same job; one motion library per surface.
- Should it animate at all, decided by frequency: keystrokes, row hovers and tab content change instantly or with 150ms or less; a menu opened many times a day skips its opening animation; expressive motion is reserved for infrequent moments, first load, success, empty state. Animating what should not animate is the worst failure; zero lines of code is sometimes the correct result. Interactive state uses transitions or springs that retarget mid-flight, never fixed keyframes that cannot reverse. Adapted in own words from emilkowalski/skills and jakubkrehel/skills (both MIT).
- Microinteraction catalog, one pattern per page: name each feedback pattern and reuse it consistently, toggle panel, panel reveal, icon swap, success check, error shake with words, avatar group hover, page side-by-side. The same detail done two ways on one page is a defect; a catalog like transitions.dev sets the named patterns. Adapted from PUNKMETRICS (video).

## Install

- Bundler project: `npm install gsap`, then `import { gsap } from "gsap"; import { ScrollTrigger } from "gsap/ScrollTrigger";` (React: add `@gsap/react` for `useGSAP`). Load GSAP once per page; a second copy is a classic bug source.
- No build step: pinned CDN, core first, then plugins, before your script. Pin an exact version, never `@latest` or a floating major in production:

```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/ScrollTrigger.min.js"></script>
```

- SRI: when adding `integrity`, copy the hash for that exact file and version from the CDN's own page (e.g. cdnjs) and add `crossorigin="anonymous"`. Never paste a hash from memory or from another version; a mismatch makes the browser block the file, which the fallback below must survive anyway.

## Fallback rule (hard)

- Base state is visible in HTML/CSS. Never ship CSS `opacity: 0`, `visibility: hidden` or off-screen transforms on content waiting for GSAP or a CDN to reveal it.
- Animate FROM hidden via JS only, after GSAP has loaded: `gsap.from(el, { autoAlpha: 0, y: 24, ... })`. If GSAP or the plugin fails to load, is blocked, or JS is off, the page must read complete, just unanimated.
- Guard every entry point: `if (!window.gsap || !window.ScrollTrigger) return;` before `registerPlugin`. The same rule covers reduced motion: still means visible, not hidden.

## Minimal recipe (copy-paste)

```html
<section class="hero"><h1 class="hero-title">Title</h1><p class="hero-sub">Text</p></section>
<section class="card">Card</section>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/ScrollTrigger.min.js"></script>
<script>
function initMotion(root) {
  if (!window.gsap || !window.ScrollTrigger) return () => {}; // no GSAP: page stays fully visible
  gsap.registerPlugin(window.ScrollTrigger);
  const mm = gsap.matchMedia();
  mm.add("(prefers-reduced-motion: no-preference)", () => {
    const tl = gsap.timeline({ defaults: { duration: 0.7, ease: "power2.out" } });
    tl.from(root.querySelector(".hero-title"), { autoAlpha: 0, y: 24 })
      .from(root.querySelector(".hero-sub"), { autoAlpha: 0, y: 16 }, "-=0.45");
    gsap.utils.toArray(root.querySelectorAll(".card")).forEach((card) => {
      gsap.from(card, {
        autoAlpha: 0, y: 32, duration: 0.7, ease: "power2.out",
        scrollTrigger: { trigger: card, start: "top 85%", once: true },
      });
    });
  });
  mm.add("(prefers-reduced-motion: reduce)", () => {
    gsap.set(root.querySelectorAll(".hero-title, .hero-sub, .card"), { clearProps: "all" });
  });
  return () => mm.revert(); // cleanup: call on unmount / route change
}
const cleanupMotion = initMotion(document);
</script>
```

In React/Vue/Svelte run the same body inside the component, scope `root` to the component element, and call the returned cleanup (or `useGSAP`'s automatic revert) on unmount.

## Core

- Use `gsap.to` from the current state, `gsap.from` for entrances and `gsap.fromTo` when both ends must be explicit.

- Prefer transform aliases `x`, `y`, `scale` and `rotation`. Use `autoAlpha` for fades so hidden elements stop blocking clicks.

- Keep interface motion short. Use built in eases such as `power2.out` for entrances and `power2.inOut` for moves. Use `back.out` or `elastic` only when the playfulness is the point.

- Use `stagger` for groups instead of manual delays. Set shared duration and ease in defaults, not on every tween.

- Use `gsap.matchMedia()` for responsive animation and for `prefers-reduced-motion`. Reduced motion gets a still or simplified version, never the full show.

## Timeline

- Sequence with a timeline, not chained delays. Position steps with labels and relative offsets so the order stays readable and editable.

- Build the timeline paused when a button, scroll or hover controls it. Reverse the same timeline to undo, instead of writing a second animation.

- Kill or revert timelines on unmount in React, Vue or Svelte. Scope selectors to the component root so two components never animate each other.

## ScrollTrigger

- Use ScrollTrigger for reveal on scroll, scrub tied to scroll position and pinning. Register the plugin once.

- Reveal once with a start near the viewport edge. Scrub only when progress itself tells the story, such as a line drawing or a product rotating.

- Pin sparingly on mobile. A pinned section that fights touch scroll feels broken on a weak phone.

- Refresh ScrollTrigger after images, fonts or layout changes. Test at 360px and 390px, with the mobile browser bar showing and hiding.

## Performance

- Animate `transform` and `opacity`. Avoid animating width, height, top or left in a loop.

- Batch similar elements, cap how many animate at once and pause offscreen animation.

- One orchestrated motion moment per screen beats motion on every section. If everything moves, nothing stands out.

- Weak-phone budget: aim near 10ms of animation work per frame, test with 4-6x CPU throttling, and count backdrop-filter/blur as expensive because it re-reads the background every frame. Spatial motion may overshoot a hair; color and opacity never bounce.

- Interruptible by default: a tween the user can reverse mid-flight starts from the current on-screen value with its velocity, never jumps to the target or restarts. Test interrupting every gesture-driven animation halfway.

- List reorder and shared-element moves use FLIP (measure, invert, play) or GSAP Flip, so items glide instead of teleporting; optimistic removal rolls back visibly on failure. Prefer native View Transitions for page-level continuity when available, GSAP for choreography inside the page. Never hijack scroll or auto-play a carousel to show motion off.

## Frame-sequence scrub and measured reference (2026-12-23 batch)
Scroll-scrubbed motion uses a frame sequence chosen by scroll position, never a loose MP4 scrubbed in place. Anchor first and last frames to images that already exist on the page so seams are invisible, remove the static image underneath the sequence (double-image ghost is a named bug), declare the sequence weight budget, and prove smoothness throttled on a weak phone. Parallax ratios are numeric: near plane faster with slight blur, far plane almost still, object shadow moves about one quarter of the object. Cutouts are QA-checked over a contrasting background before compositing. Recreating a reference animation is measured A/B: record original and copy, compare numbers round by round until they match; grammar only, never copied content. Credits adapted: Enzo Barbatto, Andre Lug.
