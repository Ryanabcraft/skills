---
name: webgl-animation
description: "Build shader, Three.js and particle animation for the web with mobile performance limits. Use for a GLSL background, 3D scene, particles or GPU effect. Auto-trigger PT/EN: WebGL, shader, Three.js, partículas, 3D."
---

# WebGL Animation

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

No excuses. Do it right the first time.

Adapted in own words from https://github.com/iart-ai/webgl-animation-skills (MIT, Copyright iart.ai), covering shader-glsl, threejs-animation and particle-system.

## When to use

- Use WebGL for a generative background, a 3D product or scene, particles, image distortion or a transition CSS and GSAP cannot do.
- Do not reach for WebGL for a normal landing page. It costs battery, data and frame rate, most on the weak phones most visitors use. One GPU moment per page, with a static fallback that looks finished without it.

**Reference research, proportional tier, named in the proof:** tiny fix / one component in an existing system = existing DESIGN.md/brand kit + 1 viewed reference, one-line proof; standard page/effect = subject's official site + 2-3 best-in-category WebGL examples viewed visually; flagship/new identity = 3+ viewed whole, with grammar. List principles taken and what is not copied; never copy brand, artwork, shaders or code wholesale; generic shader/template galleries do not set the bar. Show the references consulted, with links, before the main work; no visible proof means it did not happen, and opening only what the user sent does not count. If offline, say so and use archived examples. Never zero research for a new visual identity, never a 19-video corpus for a button. Shrinking the tier to skip work on a big job is a failed run.

## Minimal working recipe (fullscreen fragment shader)

Start from this, then change only the fragment math. The CSS gradient is the finished static fallback (swap in a poster image via `background-image` when one exists); the canvas fades in only after WebGL, shader compile and link all succeed. Reduced-motion, save-data, no WebGL, compile failure and context loss all leave the fallback showing, with no GPU loop.

```html
<div class="gl-wrap"><canvas aria-hidden="true"></canvas></div>
<style>
.gl-wrap{position:relative;min-height:100svh;background:
  radial-gradient(120% 90% at 20% 0%,#1d4e5f 0%,transparent 60%),
  linear-gradient(160deg,#0b2233,#123a4a 55%,#0a1a26)}
.gl-wrap canvas{position:absolute;inset:0;width:100%;height:100%;display:block;opacity:0;transition:opacity .6s}
.gl-wrap.gl-on canvas{opacity:1}
</style>
<script>
(() => {
  const wrap = document.querySelector('.gl-wrap'), canvas = wrap.querySelector('canvas');
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || navigator.connection?.saveData) return;
  let gl, uTime, uRes, raf = 0, visible = true, ready = false, last = 0, ema = 16.7, frames = 0;
  const start = performance.now();
  let dprCap = innerWidth < 768 ? 1.5 : 2;
  const FRAG = `precision mediump float;
    uniform float u_time; uniform vec2 u_res;
    float hash(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
    float noise(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
      return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),
                 mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y);}
    void main(){vec2 uv=(gl_FragCoord.xy*2.-u_res)/min(u_res.x,u_res.y);
      float n=noise(uv*2.+u_time*.08)*.6+noise(uv*4.-u_time*.05)*.4;
      vec3 col=.5+.5*cos(6.2831*(n*.6+vec3(0.,.33,.67)+u_time*.02));
      gl_FragColor=vec4(col,1.);}`;
  function shader(type, src) {
    const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { console.error(gl.getShaderInfoLog(s)); return null; }
    return s;
  }
  function resize() {
    if (!gl) return;
    const dpr = Math.min(devicePixelRatio || 1, dprCap);
    canvas.width = Math.round(canvas.clientWidth * dpr);
    canvas.height = Math.round(canvas.clientHeight * dpr);
    gl.viewport(0, 0, canvas.width, canvas.height);
  }
  function init() {
    gl = canvas.getContext('webgl', { antialias: false, powerPreference: 'low-power' });
    if (!gl) return false;
    const vs = shader(gl.VERTEX_SHADER, 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}');
    const fs = shader(gl.FRAGMENT_SHADER, FRAG);
    if (!vs || !fs) return false;
    const prog = gl.createProgram();
    gl.attachShader(prog, vs); gl.attachShader(prog, fs); gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) { console.error(gl.getProgramInfoLog(prog)); return false; }
    gl.useProgram(prog);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1, 3,-1, -1,3]), gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(prog, 'p');
    gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    uTime = gl.getUniformLocation(prog, 'u_time');
    uRes = gl.getUniformLocation(prog, 'u_res');
    resize(); ready = true; wrap.classList.add('gl-on'); return true;
  }
  function frame(now) {
    raf = requestAnimationFrame(frame);
    if (last) { ema = ema * .95 + (now - last) * .05;
      if (++frames >= 60) { frames = 0;
        if (ema > 20 && dprCap > 1) { dprCap = Math.max(1, dprCap - .25); resize(); } } }
    last = now;
    gl.uniform1f(uTime, (now - start) / 1000);
    gl.uniform2f(uRes, canvas.width, canvas.height);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  const play = () => { if (ready && !raf && visible && !document.hidden) { last = 0; raf = requestAnimationFrame(frame); } };
  const stop = () => { cancelAnimationFrame(raf); raf = 0; };
  addEventListener('resize', resize);
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; visible ? play() : stop(); }).observe(wrap);
  document.addEventListener('visibilitychange', () => document.hidden ? stop() : play());
  canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); ready = false; stop(); wrap.classList.remove('gl-on'); });
  canvas.addEventListener('webglcontextrestored', () => { if (init()) play(); });
  if (init()) play();
})();
</script>
```

## Budgets (concrete, adapt down — never up silently)

| Knob | Desktop tier | Mobile tier | Fallback tier |
|---|---|---|---|
| DPR cap | 2 | 1.5 | no canvas |
| Frame time | target 16.7ms; degrade if EMA >20ms over 60 frames | same, DPR steps down 0.25 to floor 1.0, then cut octaves/particles | static poster/CSS, zero rAF |
| fbm/noise octaves | ≤4 | ≤3 (recipe uses 2) | — |
| Particles (starting cap) | ≤10,000 points/instances | ≤3,000, GPU-updated | — |
| Textures | ≤2048px, compressed | ≤1024px, compressed | poster ≤ ~200KB |
| Who gets it | default | viewport <768px or weak GPU | reduced-motion, save-data, no WebGL, compile/link/context failure |

- Shader compile/link is checked once at init (`COMPILE_STATUS`/`LINK_STATUS` + info log) before the first frame and before revealing the canvas; never compile in the loop, never show a black canvas on failure.
- Keep interaction responsive (INP under ~200ms). Blur over a live canvas multiplies cost; material is neutral, solid or glass per subject/user request, neither mandated nor banned, with frame-budget, contrast and opaque-fallback checks.
- Model budget, declared before shipping: file MB and triangle count measured, retopology and about 1K textures as the starting point, multi-angle source images for generated models, logo and texture checked after optimization. Build low fidelity first to validate idea, copy and sections, swap only the model keeping animation; concept image of the scene before generating props, few props, minimal scene weight. Credits adapted: Gustavo Campelo.

## Shaders, Three.js, particles

- Fragment shader: normalize coordinates, correct aspect ratio, build color from time/mouse/noise uniforms. Cosine palette for gradients, noise/fbm for plasma and aurora, SDF for crisp shapes, displacement for image transitions. Every extra octave runs on every pixel, every frame — that is why the octave caps above exist.
- Three.js: scene, camera, renderer, objects with geometry and material; one `requestAnimationFrame` loop updating uniforms/transforms, never `setInterval`. Reuse geometries/materials, instance repeated objects instead of hundreds of meshes, dispose geometries/materials/textures on unmount, pause offscreen/hidden, apply the same DPR/frame budgets and fallback tier as the recipe.
- Particles: points or instanced meshes with positions in a buffer, GPU-updated when the count is large. Reduce count and pixel ratio before reducing the idea. Pointer/scroll response only when that interaction is the point; ambient drift is usually enough.
- Ambient particles, shader backgrounds and spinning globes are decoration chosen deliberately: usually one GPU moment per page, more when the user asks and the frame budget holds. Fake data in a 3D chart or globe is a failed build.
- The page must still sell, explain or convert with no canvas at all. Test on a real weak phone, not only desktop: frame rate, heat, scroll smoothness, text legibility over the canvas.

## Visual quality gate against the reference, blocking

Numbers do not pass a WebGL piece; the still does. Capture stills of the build and the viewed reference at the same viewport and compare side by side: subject scale and framing, palette discipline, edge quality/antialiasing, banding, particle density and depth, motion speed in a short clip, and text legibility over the canvas. If the build reads visibly cheaper than the reference (flat gradient where the reference has depth, sparse dust where it has a field, mushy edges, washed palette), iterate on the shader/scene or ship the finished static fallback; do not deliver the cheap version because fps is fine. Name the remaining gaps in the proof. Vertical balance applies: a hero effect occupying the top with a dead empty bottom fails the same thirds check as frontend-design. Illustration/texture quality: generated textures and models are checked at final size for mush, seams and broken detail; below the reference bar, simplify to clean geometry, type, or photo.
- Catalog location: `references/` beside this SKILL.md when installed (the installer copies it into every skill), else the repo-root `references/`, else fetch `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say the catalog was not checked and do web research; never claim a catalog check that did not happen.
- Screenshot plan B, in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt. All four failing on a standard/flagship job keeps the stop-and-report block; only the small-task tier above may proceed, with the deviation named in the proof.
