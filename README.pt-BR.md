# Skills

[English](README.md) · [Português](README.pt-BR.md)

Skills para agentes de IA em geral: Claude Code, OpenCode, Codex e qualquer agente que leia o formato `SKILL.md`. Nada aqui é específico de um agente só.

As skills são escritas em inglês. Este README tem versão em português também.

## Instalar

Um comando só. Ele detecta os agentes da tua máquina (Claude Code, OpenCode, Codex, Cursor e outros) e instala todas as skills em todos eles. Nada pra selecionar.

Linux, macOS, Termux:

```sh
curl -fsSL https://raw.githubusercontent.com/Ryanabcraft/skills/main/install.sh -o install.sh && sh install.sh
```

Windows (PowerShell):

```powershell
cd $HOME
irm https://raw.githubusercontent.com/Ryanabcraft/skills/main/install.ps1 -OutFile install.ps1; powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Ele pergunta uma coisa só: global (padrão, todo projeto) ou projeto (só esta pasta). Enter é global. Pula a pergunta com `sh install.sh --global`, `sh install.sh --project` ou `sh install.sh --yes`.

Atualizar: roda de novo. Sempre instala a versão mais nova, skill nova incluída.

```sh
sh install.sh --update
```

Auto-update: a instalação global também registra uma atualização silenciosa a cada login (systemd ou autostart no Linux, LaunchAgent no macOS, tarefa oculta no Windows). Ligou o PC, logou, as skills globais atualizam quietinhas em segundo plano. Sem janela, sem pergunta. Log: `~/.local/share/ryanabcraft-skills/auto-update.log` (Windows: `~\.ryanabcraft-skills\auto-update.log`). Desliga com `sh install.sh --no-auto-update` (Windows: `.\install.ps1 -NoAutoUpdate`).

Sem Node.js? O instalador baixa as skills direto. De qualquer jeito ele também copia o catálogo `references/` para dentro de cada skill instalada e confere os `appendices/` do frontend-design, então os dois ficam no disco ao lado de cada SKILL.md (instalação só pelo skills CLI pula o catálogo; aí as skills buscam ele nas URLs raw do GitHub).

Prefere a CLI skills na mão? Todas as skills, global, sem menu, pros agentes que ela detectar:

```sh
npx -y skills@latest add Ryanabcraft/skills -g --skill '*' -y
```

## Skills

- [frontend-design](skills/frontend-design/SKILL.md): uma skill de design forte, modos por superfície, direção de gosto, DESIGN.md, imagem para código, auditoria de guidelines, teste obrigatório no navegador depois de construir, movimento fluido estilo Apple, loading honesto, 41 exemplos vivos de micro-interações e padrões (botões, toast com desfazer, gaveta, busca de comandos, brilho opcional, leis de Fitts/Hick/Doherty), orçamento de performance pra celular fraco e adaptação pra todo dispositivo.
- [ux-design](skills/ux-design/SKILL.md): se a pessoa consegue terminar a tarefa de verdade: auditoria heurística com gravidade por revisor separado, arquitetura da informação, fluxos, formulários e recuperação de erro, carga cognitiva e leis de UX, WCAG 2.2 AA além do básico, proibição de dark pattern, pesquisa com usuário proporcional e métrica honesta (sucesso na tarefa, SEQ, SUS, HEART). Anda junto com a frontend-design, que cuida de como fica.
- [website-compliance](skills/website-compliance/SKILL.md): revisão antes de publicar site e app de cliente, LGPD, cookies, termos, pagamento do jeito certo (Pix, gateway, webhook, estorno), acessibilidade e honestidade comercial.
- [gsap-animation](skills/gsap-animation/SKILL.md): animação JavaScript com GSAP, timelines e ScrollTrigger.
- [webgl-animation](skills/webgl-animation/SKILL.md): shaders, Three.js e partículas, com limite pra celular fraco.
- [debugging](skills/debugging/SKILL.md): achar a causa de verdade antes de corrigir: reprodução apertada, hipóteses ranqueadas, uma mudança por vez, prova de regressão.
- [security-check](skills/security-check/SKILL.md): pentest autorizado e relatório: escopo primeiro, só dado falso, sem vazar dado real, prova em cada achado.
- [ship-it](skills/ship-it/SKILL.md): publicar e provar que está no ar: versão visível, deploy, conferência ao vivo, plano de volta.
- [research](skills/research/SKILL.md): fonte verificada, número conferido, data exata, limite honesto, citação que dá pra checar.
- [app-idea-mining](skills/app-idea-mining/SKILL.md): garimpar ideia de app/SaaS a partir de dor real e pública: vitrines de lançamento, sites de reclamação, tendências de busca e comunidades, agrupado e pontuado por evidência, com teste barato de validação antes de construir.
- [code-review](skills/code-review/SKILL.md): revisar achando bug de verdade primeiro, achado por gravidade com arquivo e linha, sem enxurrada de estilo.
- [planning](skills/planning/SKILL.md): interrogar o plano antes de construir: árvore de decisão, pergunta da fronteira, resposta recomendada em cada uma.
- [grill-me](skills/grill-me/SKILL.md): entrevista implacável, uma pergunta por vez, antes de construir: árvore de decisão, resposta recomendada em cada uma, múltipla escolha quando cabe, palavra vaga perseguida, confirmação lida de volta, fluxo de site, parar quando quiser. Fundida do grill-me/grilling/grill-with-docs do mattpocock, do brainstorming do Superpowers e de variantes da comunidade, com crédito.
- [motion-design](skills/motion-design/SKILL.md): motion graphics renderizado em código, no estilo viral do Opus 5.5: um arquivo HTML, seek(t) como função pura do tempo, springs fechados, grade de beats, morph de UI com uma forma só, coreografia fluida sobreposta com números medidos de um corpus de referência de 19 vídeos em examples/motion-design/, tipografia cinética no ritmo da fala, câmera viajando entre telas de UI, motion blur por subframes, captura de frames em navegador headless, MP4 com FFmpeg e crítica por contact sheet.
- [animacao-viral-prompt](skills/animacao-viral-prompt/SKILL.md): desenvolve a ideia antes da produção. Exemplo: `$animacao-viral-prompt E se meu reflexo pedisse demissão? 15 minutos.` Entrega um prompt pronto para copiar com cenas cronometradas, diálogos e direção, sem renderizar nem gastar créditos.
- [animacao-viral](skills/animacao-viral/SKILL.md): transforma sua história em filme 2D original em PT-BR, com atuação, falas, legendas e MP4. Exemplo: `$animacao-viral E se o elevador aceitasse promessas como pagamento?` Inclui vozes neurais opcionais via edge-tts e uma cena com trilha. Analise um piloto de 30 segundos plano a plano e detecte pausas longas entre falas antes de renderizar. Usa Python, Pillow, fonte TTF e FFmpeg. O exemplo também usa NumPy e skia-python. [Assista aos dois curtas de 30 segundos e explore o código](examples/animacao-viral/).
- [motion-apple](skills/motion-apple/SKILL.md): motion graphics estilo Apple na gramática exata do @brandlogistics: palco claro #f5f5f7, frase pequena centrada palavra por palavra, um objeto preto morfando pill, card, celular e player, busca digitada no preto invertido, links azuis, final DM; render determinístico seek(t) e gate contra a referência.
- [chart-animation](skills/chart-animation/SKILL.md): dados virando gráfico animado, corrida de barras, contadores e rankings, valor como função pura do frame.
- [kinetic-typography](skills/kinetic-typography/SKILL.md): texto como herói, reveal por máscara, stagger de palavras, peso de fonte variável.
- [product-demo-video](skills/product-demo-video/SKILL.md): screenshot real virando vídeo demo, cursor ator, zoom na região, legenda por feature.
- [explainer-video](skills/explainer-video/SKILL.md): explainer narrado, uma analogia, roteiro e legenda sincronizados.
- [lower-thirds](skills/lower-thirds/SKILL.md): overlay transparente de transmissão, WebM com alpha e ProRes 4444.
- [caption-animation](skills/caption-animation/SKILL.md): legenda palavra a palavra, destaque karaokê, área segura, queimada ou sidecar.
- [video-editing](skills/video-editing/SKILL.md): editar vídeo real de pessoa falando pela transcrição, lista de cortes revisável, legenda retimada, gates de beat e loudness.
- [social-ad-design](skills/social-ad-design/SKILL.md): criativo estático de campanha, conceitos numa frase, dominante na miniatura, teste de dois segundos, recompor por formato.

## Carregamento automático

As skills se auto-detectam: cada `description` tem palavras-gatilho PT/EN, então agentes com suporte nativo a skills carregam só a skill certa por tarefa. O [ROUTER.md](ROUTER.md) é o mapa enxuto sempre ativo (site → frontend-design, motion → motion-design, bug → debugging, plano vago → grill-me); aponte as instruções globais do agente (`AGENTS.md`/`CLAUDE.md`/`GEMINI.md`) pra ele. Nunca carregue todas as skills em toda sessão.
