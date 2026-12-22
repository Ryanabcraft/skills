# Skills

[English](README.md) · [Português](README.pt-BR.md)

Skills para agentes de IA em geral: Claude Code, OpenCode, Codex e qualquer agente que leia o formato `SKILL.md`. Nada aqui é específico de um agente só.

As skills são escritas em inglês. Este README tem versão em português também.

## Instalar

Todas as skills:

```sh
npx skills@latest add Ryanabcraft/skills
```

Uma só:

```sh
npx skills@latest add Ryanabcraft/skills --skill=frontend-design
```

O instalador detecta os agentes da máquina. Use `--agent '*'` para instalar em todos.

## Skills

- [frontend-design](skills/frontend-design/SKILL.md): uma skill de design forte, direção de gosto, DESIGN.md, imagem para código, auditoria de guidelines, conferência visual no navegador, movimento fluido estilo Apple e loading, micro-interações, bibliotecas e adaptação pra todo dispositivo.
- [website-compliance](skills/website-compliance/SKILL.md): revisão antes de publicar site de cliente, LGPD, cookies, termos, acessibilidade e honestidade comercial.
- [gsap-animation](skills/gsap-animation/SKILL.md): animação JavaScript com GSAP, timelines e ScrollTrigger.
- [webgl-animation](skills/webgl-animation/SKILL.md): shaders, Three.js e partículas, com limite pra celular fraco.

## Exemplos

Sites feitos com a skill `frontend-design` deste repo. Mesma skill, três assuntos diferentes, cada um com a própria cara.

| História do WhatsApp | História da Netflix | OpenCode |
| --- | --- | --- |
| <img src="examples/whatsapp-dark.jpg" width="260" alt="Site da história do WhatsApp no celular, tema escuro, bolhas de conversa com ticks azuis"> | <img src="examples/netflix-dark.jpg" width="260" alt="Site da história da Netflix no celular, tema escuro, player com capítulos"> | <img src="examples/opencode-mobile.jpg" width="260" alt="Site do OpenCode no celular, cara de terminal com comando de instalação"> |
| História completa como conversa de verdade, com ticks azuis | Player que roda a história em capítulos | Cara de terminal, botão copiar que vira check |

O toggle de tema que os três têm, no meio da animação. Sol, nuvem, estrela e um botão que estica enquanto desliza:

<img src="examples/theme-toggle.jpg" width="520" alt="Toggle elástico de dia e noite no meio da animação">

O que a skill fez eles fazerem: respeitar o tema do celular e lembrar a escolha, navegação em barra própria abaixo do hero, sem flash azul no toque, abas que nunca sobrepõem, skeleton enquanto o conteúdo carrega e conferência visual em 360px, 390px e desktop antes de chamar de pronto.
