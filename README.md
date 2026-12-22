# Skills

[English](README.md) · [Português](README.pt-BR.md)

Skills for AI coding agents in general: Claude Code, OpenCode, Codex, and any agent that reads the `SKILL.md` format. Nothing here is specific to one agent.

Skills are written in English. This README has a Portuguese version too.

## Install

All skills:

```sh
npx skills@latest add Ryanabcraft/skills
```

One skill only:

```sh
npx skills@latest add Ryanabcraft/skills --skill=frontend-design
```

The installer detects the agents on the machine. Use `--agent '*'` to install for all of them.

## Skills

- [frontend-design](skills/frontend-design/SKILL.md): one strong design skill: taste direction, DESIGN.md brief, image to code, guidelines audit, browser visual QA, Apple-style fluid motion and loading, micro-interactions, libraries, and adaptation to every device.
- [website-compliance](skills/website-compliance/SKILL.md): pre-publish review for client sites, LGPD, cookies, terms, accessibility, and commercial honesty.
- [gsap-animation](skills/gsap-animation/SKILL.md): JavaScript animation with GSAP, timelines, and ScrollTrigger.
- [webgl-animation](skills/webgl-animation/SKILL.md): shaders, Three.js, and particles, with limits for weak phones.
- [debugging](skills/debugging/SKILL.md): find the real cause before fixing: tight reproduction loop, ranked hypotheses, one change at a time, regression proof.
- [security-check](skills/security-check/SKILL.md): authorized pentest and report: scope first, fake data only, no leaking real data, proof for every finding.
- [ship-it](skills/ship-it/SKILL.md): publish and prove it is live: version bump, deploy, cache-aware verification, rollback plan.
- [research](skills/research/SKILL.md): verified sources, checked numbers, exact dates, honest gaps, citations the reader can check.
- [code-review](skills/code-review/SKILL.md): review for real bugs first, findings by severity with file and line, no style nitpick flood.
- [planning](skills/planning/SKILL.md): grill the plan before building: design tree, frontier questions, recommended answer each.
