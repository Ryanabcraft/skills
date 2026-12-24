---
name: webgl-animation
description: "Build shader, Three.js and particle animation for the web with mobile performance limits. Use for a GLSL background, 3D scene, particles or GPU effect. Auto-trigger PT/EN: WebGL, shader, Three.js, partículas, 3D."
---

# WebGL Animation

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

Adapted in own words from https://github.com/iart-ai/webgl-animation-skills (MIT, Copyright iart.ai), covering shader-glsl, threejs-animation and particle-system.

## When to use

**Reference research, mandatory:** Before building, research beautiful reference sites/demos for this subject and effect: the subject's official site plus 2-3 best-in-category WebGL examples when available; view them visually, list the principles taken and what is not copied, and follow this skill. Generic shader/template galleries do not set the bar. If offline, say so and use archived examples. Never copy brand, artwork, shaders or code wholesale. Final QA compares side by side and names gaps; skipping reachable references means the piece is not done. Proof, not promises: show the person the references consulted, with links, before the main work; no visible proof means it did not happen, and opening only what the user sent does not count.

- Use WebGL for a generative background, a 3D product or scene, particles, image distortion or a transition CSS and GSAP cannot do.

- Do not reach for WebGL for a normal landing page. It costs battery, data and frame rate, most on the weak phones most visitors use. One GPU moment per page, with a static fallback.

## Shaders

- A fragment shader colors one pixel at a time on the GPU. Normalize coordinates, correct aspect ratio, then build color from time, mouse and noise uniforms.

- Start from a cosine palette for gradients. Add noise or fbm for plasma and aurora, an SDF for crisp shapes, displacement for image transitions.

- Keep the loop cheap. Every extra noise octave runs on every pixel, every frame. Cap device pixel ratio at 1.5 on mobile and lower it when frames drop.

## Three.js

- Scene, camera, renderer, then objects with geometry and material. Animate in one requestAnimationFrame loop and update uniforms or transforms there, never with setInterval.

- Reuse geometries and materials. Use instancing for repeated objects instead of hundreds of meshes.

- Handle resize, dispose geometries, materials and textures on unmount, and pause rendering when the tab or section is offscreen.

- Load models and textures compressed and sized for mobile. A desktop texture on a phone is wasted data and memory.

## Particles

- Use points or instanced meshes with positions in a buffer. Update positions on the GPU with a shader when the count is large.

- Tune count to the device. Thousands of particles that look fine on desktop can halve the frame rate on a Moto G class phone. Reduce count and pixel ratio before reducing the idea.

- Particles answer the pointer or scroll only when that interaction is the point. Ambient drift is usually enough.

## Limits and fallback

- Respect `prefers-reduced-motion` and reduced data. Show a static gradient or image instead of starting the GPU loop.

- Detect WebGL failure and fall back to the static version. The page must still sell, explain or convert with no canvas at all.

- Test on a real weak phone, not only desktop. Check frame rate, heat, scroll smoothness and that text over the canvas stays readable.

- Ambient particles, shader backgrounds and spinning globes are decoration options, chosen deliberately rather than by default: usually one GPU moment per page, more when the user asks and the frame budget holds, with a static image that looks finished without it. Fake data in a 3D chart or globe is a failed build.

- Frame budget: adapt pixel ratio and particle count down when frames miss, pause on visibilitychange and offscreen, and keep interaction responsive (INP under ~200ms). Blur over a live canvas multiplies cost; material is neutral, solid or glass per subject/user request, neither mandated nor banned, not unexamined filler, with frame-budget, contrast and opaque-fallback checks.

## Model budget, low fidelity first (2026-12-23 batch)
Declare a numeric web budget before shipping a model: file MB and triangle count measured, retopology and about 1K textures as the starting point, multi-angle source images for generated models, logo and texture checked after optimization. Build low fidelity first to validate idea, copy and sections, swap only the model keeping animation; concept image of the scene before generating props, few props, minimal scene weight. Credits adapted: Gustavo Campelo.

## Visual quality gate against the reference, blocking

Numbers do not pass a WebGL piece; the still does. Capture stills of the build and the viewed reference at the same viewport and compare side by side: subject scale and framing, palette discipline, edge quality/antialiasing, banding, particle density and depth, motion speed in a short clip, and text legibility over the canvas. If the build reads visibly cheaper than the reference (flat gradient where the reference has depth, sparse dust where it has a field, mushy edges, washed palette), iterate on the shader/scene or ship the finished static fallback; do not deliver the cheap version because fps is fine. Name the remaining gaps in the proof. Vertical balance applies: a hero effect occupying the top with a dead empty bottom fails the same thirds check as frontend-design. Illustration/texture quality: generated textures and models are checked at final size for mush, seams and broken detail; below the reference bar, simplify to clean geometry, type, or photo.
- Catalog location: `references/` beside this SKILL.md when installed (the installer copies it into every skill), else the repo-root `references/`, else fetch `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say the catalog was not checked and do web research; never claim a catalog check that did not happen.
- Research proportionality: tiny fix, copy tweak, or one component inside an existing system = existing DESIGN.md/brand kit plus 1 viewed reference and a one-line proof; standard page/film = 2-3 references viewed whole; flagship/new identity = 3+ watched whole with grammar. Never zero research for a new visual identity, and never a 19-video corpus for a button. Tier is named in the proof; shrinking the tier to skip work on a big job is a failed run.
- Screenshot plan B, in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt. All four failing on a standard/flagship job keeps the stop-and-report block; only the small-task tier below may proceed, with the deviation named in the proof.
