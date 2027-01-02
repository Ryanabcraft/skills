# Skills

[English](README.md) · [Português](README.pt-BR.md)

Skills for AI coding agents in general: Claude Code, OpenCode, Codex, and any agent that reads the `SKILL.md` format. Nothing here is specific to one agent.

Skills are written in English. This README has a Portuguese version too.

## Install

One command. It detects the agents on your machine (Claude Code, OpenCode, Codex, Cursor, and more) and installs every skill in all of them. Nothing to select.

Linux, macOS, Termux:

```sh
curl -fsSL https://raw.githubusercontent.com/Ryanabcraft/skills/main/install.sh -o install.sh && sh install.sh
```

Windows (PowerShell):

```powershell
cd $HOME
irm https://raw.githubusercontent.com/Ryanabcraft/skills/main/install.ps1 -OutFile install.ps1; powershell -ExecutionPolicy Bypass -File .\install.ps1
```

It asks one thing only: global (default, every project) or project (this folder). Press Enter for global. Skip the question with `sh install.sh --global`, `sh install.sh --project`, or `sh install.sh --yes`.

Update: run it again. It always installs the latest version, new skills included.

```sh
sh install.sh --update
```

Auto-update: a global install also registers a silent update at every login (systemd or autostart on Linux, LaunchAgent on macOS, hidden scheduled task on Windows). Turn the PC on, log in, and the global skills quietly update in the background. No window, no prompt. Log: `~/.local/share/ryanabcraft-skills/auto-update.log` (Windows: `~\.ryanabcraft-skills\auto-update.log`). Turn it off with `sh install.sh --no-auto-update` (Windows: `.\install.ps1 -NoAutoUpdate`).

No Node.js? The installer downloads the skills directly instead. Either way it also copies the `references/` catalog into every installed skill folder and verifies the frontend-design `appendices/`, so both are on disk beside each SKILL.md (a bare skills-CLI install skips the catalog; skills then fetch it from GitHub raw URLs).

Prefer the skills CLI by hand? All skills, global, no menus, for the agents it detects:

```sh
npx -y skills@latest add Ryanabcraft/skills -g --skill '*' -y
```

## Skills

- [frontend-design](skills/frontend-design/SKILL.md): one strong design skill: surface modes, taste direction, DESIGN.md brief, image to code, guidelines audit, mandatory post-build browser testing, Apple-style fluid motion, honest loading, 41 live micro-interaction and pattern examples (buttons, toast with undo, sheet, command palette, optional shine, Fitts/Hick/Doherty laws), weak-phone performance budget, and adaptation to every device.
- [ux-design](skills/ux-design/SKILL.md): whether people can actually finish the task: heuristic audit with severity ratings by a separate reviewer, information architecture, flows, forms and error recovery, cognitive load and UX laws, WCAG 2.2 AA beyond the basics, dark-pattern ban, proportionate user research and honest metrics (task success, SEQ, SUS, HEART). Pairs with frontend-design, which owns how it looks.
- [website-compliance](skills/website-compliance/SKILL.md): pre-publish review for client sites and apps, LGPD, cookies, terms, payments done right (Pix, gateway, webhook, refunds), accessibility, and commercial honesty.
- [gsap-animation](skills/gsap-animation/SKILL.md): JavaScript animation with GSAP, timelines, and ScrollTrigger.
- [webgl-animation](skills/webgl-animation/SKILL.md): shaders, Three.js, and particles, with limits for weak phones.
- [debugging](skills/debugging/SKILL.md): find the real cause before fixing: tight reproduction loop, ranked hypotheses, one change at a time, regression proof.
- [security-check](skills/security-check/SKILL.md): authorized pentest and report: scope first, fake data only, no leaking real data, proof for every finding.
- [ship-it](skills/ship-it/SKILL.md): publish and prove it is live: version bump, deploy, cache-aware verification, rollback plan.
- [research](skills/research/SKILL.md): verified sources, checked numbers, exact dates, honest gaps, citations the reader can check.
- [app-idea-mining](skills/app-idea-mining/SKILL.md): mine app/SaaS ideas from real public pain: launch showcases, complaint sites, search trends and communities, clustered and scored on evidence, with a cheap validation test before building.
- [code-review](skills/code-review/SKILL.md): review for real bugs first, findings by severity with file and line, no style nitpick flood.
- [planning](skills/planning/SKILL.md): grill the plan before building: design tree, frontier questions, recommended answer each.
- [grill-me](skills/grill-me/SKILL.md): relentless one-question-at-a-time interview before building: design tree, recommended answer each, multiple choice when bounded, vague words chased, read-back confirmation, site flow, stop anytime. Merged from mattpocock grill-me/grilling/grill-with-docs, Superpowers brainstorming, and community variants, with credit.
- [motion-design](skills/motion-design/SKILL.md): code-rendered motion graphics in the viral Opus 5.5 style: one HTML file, seek(t) as a pure function of time, closed-form springs, beat grid, one-shape UI morphs, fluid overlapping choreography with measured numeric defaults from a 19-video reference corpus in examples/motion-design/, kinetic type at speaking pace, camera travelling between UI rooms, subframe motion blur, headless-browser frame capture, FFmpeg MP4 encode, and contact-sheet critique.
- [animacao-viral-prompt](skills/animacao-viral-prompt/SKILL.md): turn a cartoon idea into a copy-ready `$animacao-viral` production prompt with timed scenes, dialogue, voice direction and a payoff. Text only, no rendering or credit use.
- [animacao-viral](skills/animacao-viral/SKILL.md): direct an original Brazilian 2D cartoon from a story, with character acting, voice-timed captions and MP4 export. Includes optional online edge-tts casting and a scored example. Study a 30-second pilot shot by shot and flag long dialogue gaps before rendering. Requires Python, Pillow, a TTF font and FFmpeg. The example also uses NumPy and skia-python. [Watch the two 30-second cartoons and explore their source files](examples/animacao-viral/).
- [motion-apple](skills/motion-apple/SKILL.md): Apple-style motion graphics in the exact @brandlogistics grammar: light #f5f5f7 stage, small centered sentence word by word, one black object morphing pill to card to phone to player, typed search pill on inverted black, blue links, DM ending; deterministic seek(t) render and reference gate.
- [chart-animation](skills/chart-animation/SKILL.md): datasets into animated charts, bar races, counters and rankings, values as pure functions of frame.
- [kinetic-typography](skills/kinetic-typography/SKILL.md): text as hero, mask reveals, word staggers, variable-font weight.
- [product-demo-video](skills/product-demo-video/SKILL.md): real screenshots into demo videos, cursor actor, zoom to region, feature captions.
- [explainer-video](skills/explainer-video/SKILL.md): narrated explainers, one analogy, script and caption sync.
- [lower-thirds](skills/lower-thirds/SKILL.md): transparent broadcast overlays, WebM alpha and ProRes 4444.
- [caption-animation](skills/caption-animation/SKILL.md): word-by-word captions, karaoke highlight, safe areas, burn-in or sidecar.
- [video-editing](skills/video-editing/SKILL.md): edit real talking footage transcript-first, reviewable cut list, retimed captions, beat and loudness gates.
- [social-ad-design](skills/social-ad-design/SKILL.md): static campaign creative, one-sentence concepts, thumbnail dominance, two-second test, recompose per format.

## Auto-loading

Skills auto-detect: each `description` carries PT/EN trigger words, so agents with native skills support load only the matching skill per task. [ROUTER.md](ROUTER.md) is the lean always-on map (site → frontend-design, motion → motion-design, bug → debugging, vague plan → grill-me); point your agent global instructions (`AGENTS.md`/`CLAUDE.md`/`GEMINI.md`) at it. Never load all skills every session.
