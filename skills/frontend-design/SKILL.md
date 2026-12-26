---
name: frontend-design
description: "Give a web page a distinctive visual identity with art direction, palette, typography and layout, fluid motion in the style the subject asks for, springs and gestures, designed loading states (skeleton only where it fits), surface modes, button patterns and micro-interactions that answer every action in words and state, image-to-code, design guidelines audit, mandatory post-build browser testing, copy that does not sound AI-written, and adaptation to every device, paired with the ux-design skill for heuristic audit, information architecture, WCAG 2.2 AA and dark-pattern bans. Use when building a new UI or redesign that should not look templated."
---

# Frontend Design

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

## When to use

- Use this skill when the user asks for a new web page, a redesign or a UI that should have a distinct visual identity and not look like a templated default.

- This skill supplies design direction for any coding agent or builder. It adds the judgement that keeps a page from reading as generated.

- When instructions disagree, follow the user's brief first, then this skill, then tool or framework defaults.

## Size the job first: research and gate proportionality tiers

Name the tier before anything else; it governs research depth, proof format and gate length everywhere below. Where later text says 2-3 references, a research log, or the full regression checklist, read it as the standard/flagship tier unless it says otherwise. Shrinking the tier to skip work on a big job is a failed run; inflating it to stall a small job is also a failure.

- **Small task** (tiny fix, copy tweak, one component inside an existing system/identity): existing brand kit or `DESIGN.md` plus 1 viewed reference, one-line proof naming tier, reference and principle taken. Never a full stop for a small task: if that one reference cannot be viewed, proceed on the brand kit/`DESIGN.md` and name the deviation in the one-line proof. Gate is the short checklist in the regression gate, not the whole list.
- **Standard** (a page or surface inside a known identity, or a modest new page): 2-3 references viewed whole, short research log with links, screenshots/contact sheet and principles taken, full applicable regression gate.
- **Flagship / new visual identity** (new brand look, hero campaign, redesign that replaces identity): 3+ references viewed whole with their grammar, one named style anchor, research log shown before coding, full regression gate. Never zero research for a new visual identity, and never a 19-video corpus for a button.
- **Catalog location fallback chain** (the `references/` catalog may not sit beside this local skill): (1) `references/` beside this SKILL.md, (2) repo-root `references/`, (3) `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say plainly the catalog was not checked and do web research instead; never claim a catalog check that did not happen. A catalog entry is a pointer, never proof of viewing.
## Load by task

Paths below start at this skill directory, including paths quoted inside the guides. Keep project conventions and user constraints. Read only relevant modules. For small fixes reproduce the failing state first, keep the existing design language and apply the relevant regression rows. For a full build use the complete browser review.

| Task | Read before the corresponding step |
|---|---|
| New page, visual identity, research, style anchor, data and demo decisions | [Planning](appendices/planning.md) |
| Copy, palette, typography, DESIGN.md, avoiding generic results | [Voice and style](appendices/voice-and-style.md) |
| Layout, optical alignment, grids, task hierarchy | [Alignment and UX](appendices/alignment-and-ux.md) |
| Animation, loaders, gestures, reduced motion, scroll storytelling | [Motion](appendices/motion.md) |
| Design tokens, interaction states, native CSS, performance or conversion | [Craft](appendices/craft.md) |
| Testing, screenshots and the 35 regression checks | [Browser review](appendices/browser-review.md) |
| Attribution and source lineage | [Credits](appendices/credits.md) |

## Executable checks and reusable controls

1. Identify the primary task, target widths, expected states and the element that should attract attention first. Open the existing implementation and compare at least one relevant screen before changing it. For visual regressions, capture the failing state and keep an approved reference separately.
2. Prefer the project's own components. For a vanilla interface adapt [working tabs, disclosure and dialog](examples/components.html) with their adjacent CSS and JS. Keep unique IDs, focus behavior, accessible names and keyboard handling. Match the product's visual language.
3. Start the app. From its Playwright-enabled project directory run `node "<skill>/tools/audit.mjs" http://localhost:3000 qa-v1` with the actual URL and a new output path. See [audit instructions](tools/README.md) for reference comparison, readiness, theme, alignment groups and limits.
4. Inspect the full screenshots and audit.json. Compare the same state using `--baseline qa-v1` after changes. Review changed areas at actual size, fix regressions and retest. Keep accepted reference files intact. A difference is a review signal. Do not optimize for similarity to an unrelated design.
5. Test the primary task manually, including keyboard, touch where relevant, errors, open overlays and recovery. Check contrast, reflow and assistive labels. Follow the matching browser review rows. Report what ran, actual evidence and unresolved device limitations. A clean scan cannot certify accessibility or visual quality.

## Product page that shows the work (appendix, mandatory for product/tool pages)

Full rules in `appendices/product-page.md`, read before building such a page: hero is verb + proof + honest demo, steps/safety/status, people and dignity, honest comparison, proof/FAQ/install. Core gate that never moves: label invented demo data beside the demo, show the product working instead of abstract mockups, and never invent compatibility, numbers, or testimonials.

## Image to code and guidelines audit (appendix)

Full rules in `appendices/image-to-code-and-audit.md`: read a supplied image in layers, rebuild structure not pixels, replace demo content with real content early, and audit against web design guidelines before delivery.

## UX beyond the visual: the ux-design skill is mandatory company

This skill owns how the page looks and moves; the `ux-design` skill in this repo owns whether a first-time person can finish the task. They are used together, never as substitutes. Before building or redesigning any flow with a task (signup, checkout, onboarding, forms, dashboard, settings), apply its rules: primary task named in the user's words, information architecture in their mental model, error prevention before error messages, undo before warnings, WCAG 2.2 AA beyond contrast (focus never hidden under the sticky bar, every drag has a non-drag path including this skill's pills and rails, no redundant entry, paste and autofill never blocked), and the dark-pattern ban (cancel as easy as join, total price early, neutral decline, no fake urgency, accept and reject equally prominent). After building, the heuristic audit runs on the task trace by a reviewer who did not build it, findings rated 0 to 4 by frequency, impact and persistence; severity 3 and 4 findings block delivery like any gate item below. A beautiful page whose task cannot be finished is a failed build, and the aesthetic-usability effect is exactly why polish must not be the audit.

## Appendices: mandatory reading by surface, installed with this skill

The installer delivers `appendices/` inside this skill folder (and re-copies it if a skills CLI strips subfolders). Read the fitting appendix before building; skipping it is skipping the skill. If an appendix is missing on disk, fetch it from `https://raw.githubusercontent.com/Ryanabcraft/skills/main/skills/frontend-design/appendices/<file>` and say so.

- `appendices/micro-interactions.md`: the 41 pattern examples. Core rules that stay here: material is neutral, solid or glass/liquid-glass per subject or user request, never mandated, banned, or default filler, with contrast/performance/accessibility checks; skeleton matched to wait and shape by default, skeleton-everywhere only when the user asks for that system, instant/local actions answer instantly.
- `appendices/libraries-and-references.md`: reference library entries, component/icon sources, GSAP/Lenis/modern-CSS/Base UI/Fontsource/OKLCH/AutoAnimate/anime.js recipes with licenses and fallbacks, workflow with them.
- `appendices/devices-and-controls.md`: every-device adaptation, theme, weak-phone budget, designed controls, choosing not collecting.
- `appendices/apple-hig-and-drag.md`: HIG principles/checklist, drag-selection vs drag-scroll, Apple-like scrollbars, custom dropdowns.
- `appendices/product-page.md`, `appendices/image-to-code-and-audit.md`, `appendices/worst-case-and-audits.md`: as pointed above; worst-case data, layered gate, open-brief interview, pretty-but-wrong audit.
