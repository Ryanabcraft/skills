# Dois curtas de 30 segundos

Animações originais em português brasileiro, 1920 × 1080 e 60 fps. Clique nas imagens para abrir os MP4. Se o GitHub não exibir o player, use o botão de download do arquivo.

## O Avião de 50 Milhões

[![Seis planos do pedido de Caio até a vizinha levantar o celular](aviao/planos.jpg)](aviao/aviao.mp4)

[Vídeo · 22 MB](aviao/aviao.mp4) · [Legendas e falas](aviao/aviao.srt) · [Código dos planos](aviao/filme.py)

- **0–8 s** — A avó dá permissão antes de identificar o papel. Observe como a dobra transforma uma resposta inocente num problema.
- **8–20 s** — A avó baixa a voz antes do grito. Compare a trajetória do avião que cai de bico com a do que passa pelo varal.
- **20–30 s** — A vizinha resolve o problema com uma mão. A outra levanta o celular. O som da notificação encerra a cena.

## A Geladeira X-9

[![Seis planos do visor da geladeira até a limpeza da cozinha](geladeira/planos.jpg)](geladeira/geladeira.mp4)

[Vídeo · 29 MB](geladeira/geladeira.mp4) · [Legendas e falas](geladeira/geladeira.srt) · [Código dos planos](geladeira/filme.py)

- **0–7 s** — O visor vira um rosto. A reação de Caio dá tempo para entender a resposta inesperada.
- **7–15 s** — A mão aponta o culpado. A expressão “eu gelei” vira uma ação que funciona mesmo sem som.
- **15–30 s** — Siga a travessa, da mão à queda. As duas vassouras respondem à pergunta de Caio e provocam o último respingo.

## Como estudar e editar

Veja uma vez sem som e tente identificar quem causou cada problema. Depois ouça as pausas e observe onde a fala muda de intenção. Para outra história, escolha outro objeto, outra relação entre personagens e uma consequência própria.

Cada pasta contém a arte e a animação em filme.py, os tempos das palavras e a intensidade das vozes em tempo.json e o áudio final dentro do MP4. Os vídeos já exibem legendas. Os arquivos SRT servem para consulta e edição.

No Windows com Python 3.13, fontes Segoe UI Black e Semibold e FFmpeg com libx264 no PATH, abra a pasta aviao ou geladeira e execute nela os comandos abaixo. Preserve o nome da pasta e do vídeo original.

~~~powershell
py -m pip install -r requirements.txt
py filme.py
py render.py
~~~

O primeiro script gera uma folha de quadros. O segundo redesenha a animação e copia a mixagem original para um novo MP4 com sufixo -edit. Para testar apenas o início, use py render.py --seconds 1. Renomeie o teste antes da próxima exportação. Os scripts não fazem chamadas a serviços de voz.
