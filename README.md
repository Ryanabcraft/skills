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

## Examples

Sites built with the `frontend-design` skill in this repo. Same skill, three different subjects, each with its own look.

| WhatsApp history | Netflix history | OpenCode |
| --- | --- | --- |
| <img src="examples/whatsapp-dark.jpg" width="260" alt="WhatsApp history site on a phone, dark theme, chat bubbles with blue ticks"> | <img src="examples/netflix-dark.jpg" width="260" alt="Netflix history site on a phone, dark theme, player with chapters"> | <img src="examples/opencode-mobile.jpg" width="260" alt="OpenCode site on a phone, terminal look with install command"> |
| Full history as a real chat, blue ticks and all | A player that plays the story in chapters | Terminal look, copy button that turns into a check |

The theme toggle all three share, mid-animation. Sun, clouds, stars, and a knob that stretches as it slides:

<img src="examples/theme-toggle.jpg" width="520" alt="Elastic day and night theme toggle in the middle of its animation">

What the skill made them do: respect the phone theme and remember the choice, nav in its own bar below the hero, no blue tap flash, tabs that never overlap, skeleton placeholders while content loads, and a visual check at 360px, 390px, and desktop before calling it done.
