# Frontend Design Skill

Skill de design frontend do Ryan. Serve pra página nova ou redesign não sair com cara de template.

Ela junta quatro coisas. A base é direção visual com identidade própria, adaptada em palavras próprias da skill de frontend design da Anthropic, licença Apache 2.0. A segunda parte entrou em 21/12/2026, depois de um vídeo que o Ryan mandou: 10 micro-interações que a IA só faz se pedir. No mesmo dia entrou a terceira, de outro vídeo dele: as bibliotecas e referências que os vibecoders usam. E a quarta, também em 21/12/2026, a pedido do Ryan: adaptar pra todo tipo de dispositivo.

## O que tem aqui

- `SKILL.md` é a skill em si, o texto que a IA lê antes de desenhar.
- `skill.yaml` guarda nome, título e descrição.
- `examples/micro-interacoes.html` tem as 10 animações funcionando numa página só. Abre no navegador e testa.
- `docs/transcricao-video.md` tem a transcrição completa do primeiro vídeo, com os tempos e a lista escrita na tela.
- `docs/transcricao-video-2.md` tem as anotações do segundo vídeo. Ele é só música, sem fala, então o texto veio da tela, conferido frame a frame.
- `CHANGELOG.md` registra cada mudança. É aqui que a skill vai crescendo com o tempo.

## As 10 micro-interações

1. Botão elástico. O interruptor estica no caminho e encaixa no final.
2. Segurar pra confirmar. Soltou antes, volta tudo. Ninguém apaga sem querer.
3. Botão imã. Chegando perto, ele vai até o mouse.
4. Aba deslizante. A frente vai primeiro, o resto corre atrás.
5. Carregar e revelar. O brilho passa no esqueleto e o conteúdo entra no lugar.
6. Botão vira progresso. Publica, mostra o andamento e volta a ser botão.
7. Menu que nasce do botão. Cresce de onde a pessoa clicou.
8. Busca que abre. A lupa desliza e vira campo.
9. Balão com peso. No arrasto rápido, o balão do slider inclina junto.
10. Coração líquido. Enche que nem água, balança e para.

Cada uma está detalhada no `SKILL.md`: quando usar, como montar, tempo e curva, o que fazer com `prefers-reduced-motion` e quando não usar.

## Bibliotecas e referências

Do segundo vídeo, "Vibecoders legais não escondem nada, Parte 1, Melhores bibliotecas":

- **21st.dev**, componentes e elementos animados.
- **Refero Styles**, biblioteca de DESIGN.md com prompt completo de páginas profissionais.
- **Animate UI**, ícones minimalistas e animados.
- **Bencho.dev**, componentes interativos que dá pra testar e ajustar ao vivo.
- **Details.so**, inspirações, os detalhezinhos de sites reais.

Cada uma está detalhada no `SKILL.md`: quando usar, como usar e o que conferir. A regra geral é buscar a peça que a página precisa e adaptar. Copiar cego mantém a cara da demo.

## Adaptar pra todo tipo de dispositivo

Celular, tablet e computador recebem o mesmo conteúdo e as mesmas ações, arrumados pro espaço e pro toque ou mouse de cada um. Página que só funciona no computador onde foi feita não tá pronta.

O resumo do que a skill manda conferir:

- Layout fluido primeiro, com grade e largura máxima. Breakpoint entra onde o layout quebra de verdade, não no nome do aparelho.
- Fonte e espaçamento fluidos com `clamp()`, com piso e teto. Texto do corpo nunca abaixo de 16px no celular.
- Alvo de toque com pelo menos 44px. Hover nunca é o único caminho, toque e teclado chegam no mesmo lugar.
- Nada de rolagem pro lado. Header fixo não pode cortar nem cobrir o conteúdo, e a altura usa `dvh` pra barra do navegador móvel não empurrar o layout.
- Navegação de celular de verdade quando o menu do computador não cabe, com a ação principal visível sem abrir menu.
- Imagem responsiva com `srcset`, tamanho reservado pra página não pular, e celular não baixando o arquivo gigante do computador.
- Área segura dos celulares com notch respeitada nos botões fixos de baixo.
- Performance pensada pra celular fraco em internet móvel. Imagem comprimida, fonte só nos pesos usados, animação só em `transform` e `opacity`.
- Teste antes de entregar: 360px, 390px, tablet nos dois sentidos e computador. Sem rolagem lateral, sem header cortado, texto legível sem zoom.

## Regras que valem pra todas

Animar `transform` e `opacity`, não tamanho e posição. A maioria fica entre 150ms e 450ms. Teclado e toque chegam no mesmo resultado que o mouse. Quem pediu menos movimento no sistema recebe troca de estado sem enfeite, mas o estado muda do mesmo jeito.

Não colocar as 10 na mesma tela. Escolher as duas ou três que respondem a uma ação real daquela página. Animação sem ação por trás é enfeite, e enfeite que se mexe sozinho sai.

## Como melhorar com o tempo

Achou uma animação nova ou um jeito melhor de fazer uma dessas? Edita o `SKILL.md`, coloca um exemplo em `examples/` se der, e anota no `CHANGELOG.md` com a data. A cópia local da skill fica em `~/workspace/custom-skills/frontend-design/` na máquina do Muse. Mudou aqui, copia pra lá também, ou pede pro Muse sincronizar.
