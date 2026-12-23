---
name: webgl-animation
description: Build shader, Three.js and particle animation for the web with mobile performance limits. Use for a GLSL background, 3D scene, particles or GPU effect.
---

# WebGL Animation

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

- Ambient particles, shader backgrounds and spinning globes are optional decoration, never a default: one GPU moment per page only when the subject earns it, with a static image that looks finished without it. Fake data in a 3D chart or globe is a failed build.

- Frame budget: adapt pixel ratio and particle count down when frames miss, pause on visibilitychange and offscreen, and keep interaction responsive (INP under ~200ms). Blur/glass over a live canvas multiplies cost; solid surface is the safe default.

## Model budget, low fidelity first (2026-12-23 batch)
Declare a numeric web budget before shipping a model: file MB and triangle count measured, retopology and about 1K textures as the starting point, multi-angle source images for generated models, logo and texture checked after optimization. Build low fidelity first to validate idea, copy and sections, swap only the model keeping animation; concept image of the scene before generating props, few props, minimal scene weight. Credits adapted: Gustavo Campelo.
