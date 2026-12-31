# Skills Router — always-on, lean

This file is the only always-loaded piece. Do **not** load every skill into
every session: that burns context and makes agents worse. Load this router,
detect the task, then load only the 1–3 matching `SKILL.md` files (plus any
appendix that skill itself points to) before doing the work. When the task
changes subject mid-session, switch: load the new skill, stop applying the
old one unless it still governs part of the work.

## How detection works

1. Read the request in whatever language it arrives (Portuguese included).
2. Match it against the table below and each skill's frontmatter
   `description`, which carries PT/EN auto-trigger words.
3. Load the matching skill file(s) from the installed skills folder
   (`~/.agents/skills/<name>/SKILL.md`, `~/.claude/skills/...`, or the
   project `.agents/skills/...`) and follow them.
4. Direct order with no open decision: execute, do not interrogate.
   Vague build with open decisions: `grill-me` first, then the build skill.
5. Nothing matches: work normally. Never force a skill onto a task.

## Routing table

| Request sounds like (PT/EN) | Load |
|---|---|
| site, página, landing, portfólio, loja, redesign, bonito, frontend, UI, tela | `frontend-design` (+ `ux-design` for flows/audit) |
| UX, usabilidade, checkout, formulário, onboarding, acessibilidade, usuário travado | `ux-design` |
| grill-me, me pergunta, stress-test, plano vago, antes de construir | `grill-me` (then build skill) |
| planejar, migração, compra grande, decisão aberta | `planning` |
| vídeo motion, montion, motion graphics, showreel, animação de logo, clip | `motion-design` |
| prompt para desenho animado, transformar história em prompt, improve cartoon production prompt | `animacao-viral-prompt` only, even when the draft mentions production or Guerra no Telhado |
| Guerra no Telhado, história em desenho, filme animado POV, animated family story | `animacao-viral` |
| motion Apple, montion apple, estilo Apple, igual ao vídeo, premium minimalista | `motion-apple` |
| demo do produto/site/app, vídeo de lançamento com screenshots | `product-demo-video` |
| vídeo explicativo, como funciona, narrado, educacional | `explainer-video` |
| editar vídeo gravado, cortar silêncio, footage | `video-editing` |
| legenda animada, karaokê, palavra por palavra, TikTok/Reels | `caption-animation` |
| gráfico animado, ranking, corrida de barras, números | `chart-animation` |
| tipografia animada, texto herói, título cinético | `kinetic-typography` |
| lower third, overlay de stream, OBS, tarja de nome | `lower-thirds` |
| post, anúncio, criativo estático, campanha | `social-ad-design` |
| animação GSAP, ScrollTrigger, scroll animado | `gsap-animation` |
| WebGL, shader, Three.js, partículas, 3D na web | `webgl-animation` |
| bug, erro, quebrou, crash, teste falhando, lento | `debugging` |
| revisar código, PR, diff, code review | `code-review` |
| segurança, pentest, vulnerabilidade, auditoria | `security-check` |
| LGPD, cookies, termos, Pix, pagamento, publicar site de cliente | `website-compliance` |
| publicar, deploy, release, subir, ship | `ship-it` |
| pesquisar, comparar, preço, fato, fonte | `research` |
| ideia de app/SaaS, nicho, demanda real, dor do cliente | `app-idea-mining` |

Combos that are normal: site novo = `grill-me` (if vague) →
`frontend-design` + `ux-design` → `website-compliance` → `ship-it`.
Vídeo de portfólio = `motion-design` or `product-demo-video`.
Anúncio em vídeo = `motion-design` + `caption-animation`.

## Per-agent wiring

- Agents with native skills support (Claude Code, OpenCode, Codex, Cursor,
  Gemini CLI and the other skills-CLI agents): the installed
  `description` frontmatter is the trigger; the agent auto-loads the
  matching skill. This router is the fallback map.
- Agents that read a global instructions file (`AGENTS.md`, `CLAUDE.md`,
  `GEMINI.md`, `.github/muse-instructions.md`, Windsurf global rules,
  Cline/Roo/Continue rules): point that file at this router with one line:
  "Before any task, check the skills router table and load the matching
  SKILL.md from the installed skills folder; do not load all skills."
- Agents with neither: paste this table into their custom instructions, or
  name the skill in the prompt. No installer can force a closed agent to
  auto-load; that is a limit of the agent, not of the skills.
