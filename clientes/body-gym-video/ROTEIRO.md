# Body Gym — Reel "Até quando?" · ROTEIRO (etapa 1, nada renderizado)

Vertical 9:16, 1080x1920, 30 fps, **24,3 s**. Prova do plano de 8 vídeos/mês (no BRIEFING o plano com vídeos se chama "Lenda").

## O que tem no bruto (`bruto/bruto-2026-11-29.mp4`, 720x1280, 36,6 s)
- **Não é bruto: é um vídeo já editado.** Douglas andando em direção à câmera (lente 0,5x) no salão, bandeiras de Goiás e do Brasil, piso de concreto, luz boa. Imagem nítida, fala clara.
- Já vem com **legenda queimada** (uma palavra por vez, branca, em y≈996 de 1280), marca d'água "@douglaspretto89" que muda de lugar, **prints de antes/depois colados** (3–6 s, 9–9,5 s com um arco arco-íris feio, 22–23,5 s) e **8 s finais com a logo "PRETTO Consultoria On Line"** (28,4–36,6 s), não da Body Gym.
- **A fala vende a consultoria do Douglas, não a academia.** Decidir com o senhor: versão Body Gym (cartão final com logo e WhatsApp da academia) ou versão PRETTO. Recomendo fazer as duas (o custo é só o cartão final).
- Fundo de áudio a cerca de −30 dB nas pausas (música ou ruído). Ao cortar, o fundo pula; na montagem, separar a voz (Demucs) antes de pôr sons.
- **Pedido número 1 ao Douglas: o arquivo original da câmera, sem legenda nem prints**, e as fotos de antes/depois em tamanho original (com autorização dos alunos). Com o arquivo editado, a legenda nova tem de tampar a velha (ver "Regras de enquadramento").

### Transcrição (faster-whisper, tempos do bruto)
> [0,00] Vem aqui te mostrar essas realizações, [2,14] essa, essa, essa, essa e essa, [5,86] até quando você [7,30] vai ficar aí vendo todas essas mudanças [9,74] e não vai dar o seu pontapé inicial? [11,74] Até quando você vai ficar nessa realidade [14,10] e você não vai conseguir mudar a sua realidade. [17,74] Venha comigo que eu vou conseguir te transformar [19,98] e mudar a sua realidade, [21,48] e como várias dessas outras pessoas também mudou a delas. [25,30] Me chama aqui, a gente vai mudar essa realidade. [27,36]

## O que tirei da referência (TikTok @editstartofficial, 11,8 s, 690 mil views)
- **Não é um vídeo editado: é um catálogo de efeitos sonoros** (fundo preto, linha do tempo falsa, nome do som em letra condensada branca). Sem música, sem legenda de fala. Serve como cardápio de som:
  1. Magic reveal (0–1,2 s): brilho agudo, ataque rápido, some em 1 s.
  2. Metallic riser (1,3–3,4 s): sobe de −45 para −15 dB em 2 s e **corta seco** no pico.
  3. Taking a photo (3,5–3,7 s): clique de obturador.
  4. Keyboard typing (3,7–6,7 s): ~8 cliques por segundo.
  5. Explosion (7,0–9,6 s): pico instantâneo a −12 dB, cauda grave de 2,5 s.
  6. "Fahh" (9,8–11,8 s): meme de voz.
- Lição de som: **riser de ~2 s que termina exatamente no quadro do corte + impacto no mesmo quadro**. É isso que dá a sensação de "corte no tapa".
- Nenhum dos artifacts antigos lidos ("Curtos do Canal" x2, "Curtos em Inglês", "Obra Impossível", "Como levantar a pedra") é o trabalho "de GTA 6". O mais próximo em estilo é "Curtos do Canal" (Anton amarela no topo, palavra por vez embaixo, carimbos tortos tipo "JÁ ERA").

## Estilo proposto
- **Legenda:** 2 a 3 palavras por vez, Montserrat Black 900 em CAIXA ALTA, 120 px, branca com contorno preto 10 px e sombra dura; **palavra falada em vermelho Body Gym (#E10600)** e 8% maior. Entrada: escala 0,6 → 1,12 → 1 em 4 quadros (`back.out`), leve inclinação −2°. Posição: faixa y 1440–1580 (tampa a legenda velha, ver abaixo).
- **Palavras gigantes (motion):** Anton 420–600 px, vermelha ou cromada, **atrás do Douglas** (recorte da pessoa por quadro com rembg/mediapipe, como a referência Rockway que o senhor aprovou). Entram em 3 quadros com borrão de movimento e tremor de 6 px.
- **Ritmo:** troca de plano a cada 0,6–1,2 s (zoom 100% ↔ 135%, espelhar não). Nada parado mais de 1,2 s.
- **Cor:** contraste +15%, pretos mais fundos, vermelho reforçado; vinheta leve.

## Regras de enquadramento (enquanto não vier o original)
- 720x1280 × 1,5 = 1080x1920 exatos (sem perda de proporção).
- Planos "abertos" (100%): a nossa legenda fica numa **faixa sólida preta inclinada (largura mínima 640 px)** exatamente sobre y 1440–1580, tampando a legenda velha.
- Planos "fechados" (zoom 135% ancorado no topo + nitidez leve): a legenda velha sai do quadro; a nossa pode ficar mais alta (y≈1250).
- Marca d'água "@douglaspretto89": cobrir com o próprio zoom ou desfoque pontual.
- Nunca usar 9,0–9,5 s (arco-íris) nem 28,4 s em diante (logo PRETTO).

## Roteiro segundo a segundo
Legenda: **negrito** = palavra destacada. "SFX" = efeito sonoro; "Batida" = onde a música do app deve bater (ver nota no fim).

| Tempo final | Trecho do bruto | Imagem / motion | Legenda (texto exato) | SFX e batida |
|---|---|---|---|---|
| 0,00–0,40 | 11,74–12,14 | **GANCHO.** Zoom 135% no rosto, entra com tremor. "ATÉ" gigante vermelho atrás dele | ATÉ **QUANDO** | Impacto grave (boom curto) no quadro 0 · batida 1 |
| 0,40–1,00 | 12,14–12,74 | Corte para 100%. "QUANDO?" gigante cromado atrás, entra pela direita com borrão | ATÉ **QUANDO** VOCÊ | Whoosh rápido no corte |
| 1,00–2,20 | 12,74–13,95 | Zoom contínuo 100→115%. Na palavra "realidade", flash branco de 2 quadros e cor cai para quase preto e branco | VAI FICAR NESSA **REALIDADE?** | Riser metálico curto (1 s) terminando em impacto seco em "realidade" (2,0 s) · batida 2 |
| 2,20–4,10 | 0,00–1,90 | Volta a cor. 100%, Douglas aponta. Contador "0/5" aparece no canto superior | VEM AQUI TE **MOSTRAR** / ESSAS **REALIZAÇÕES** | Magic reveal (brilho) em "realizações" |
| 4,10–4,92 | 2,14–2,96 | **"ESSA" 1:** cartão de foto (antes/depois) bate na tela de cima, girando −6°, sombra forte; contador 1/5 | **ESSA** | Obturador de câmera + flash branco |
| 4,92–5,48 | 2,96–3,52 | Cartão 2 bate por cima, +5° | **ESSA** | Obturador |
| 5,48–6,22 | 3,52–4,26 | Cartão 3 | **ESSA** | Obturador |
| 6,22–7,44 | 4,26–5,48 | Cartão 4 | **ESSA** E | Obturador |
| 7,44–7,82 | 5,48–5,86 | Cartão 5; os 5 se espalham em leque e saem para fora da tela | E **ESSA** | Obturador + whoosh de saída |
| 7,82–9,30 | 7,02–8,50 | Zoom 135%. "VENDO" digitado letra a letra em letra de terminal acima da cabeça | VOCÊ VAI FICAR AÍ / **VENDO** | Teclado (só durante "vendo", ~0,5 s) |
| 9,30–10,50 | 8,50–9,70 | Corte 100%. Os 5 cartões passam ao fundo, desfocados | TODAS ESSAS **MUDANÇAS** | Whoosh |
| 10,50–12,40 | 9,74–11,62 | Zoom 120%. "PONTAPÉ INICIAL" gigante atrás, a palavra "INICIAL" leva um chute (deslocamento + tremor) | E NÃO VAI DAR / O SEU **PONTAPÉ INICIAL?** | Impacto pesado em "pontapé" · batida 3 |
| 12,40–15,00 | 14,52–17,12 | Clima cai: cor dessatura, vinheta fecha, câmera lenta de 4% no zoom. "REALIDADE" em cinza atrás | VOCÊ NÃO VAI / CONSEGUIR **MUDAR** / A SUA **REALIDADE** | Música abaixa (o senhor faz no app) · grave abafado em "realidade" |
| 15,00–15,10 | — | Preto total de 3 quadros | — | Silêncio de 0,1 s (respiro antes da virada) |
| 15,10–17,30 | 17,74–19,95 | **VIRADA.** Luz volta com flash vermelho; zoom 100→130% em 2 s; "TRANSFORMAR" gigante em metal vermelho atrás dele | **VENHA COMIGO** / QUE EU VOU TE / **TRANSFORMAR** | Riser metálico de 2 s **cortando seco** em "transformar" (17,1 s) + explosão curta · batida 4 (drop) |
| 17,30–19,20 | 21,48–23,38 | Grade 2x2 de fotos de alunos bate em sequência no topo (substitui os prints colados) | COMO **VÁRIAS** / DESSAS **PESSOAS** | Obturador x4 rápido |
| 19,20–20,70 | 23,38–24,98 | Fotos se juntam em um selo "+ DE 100 VIDAS MUDADAS" (**número a confirmar com o Douglas**, senão "VIDAS MUDADAS") | TAMBÉM MUDARAM **A DELAS** | Impacto médio |
| 20,70–22,80 | 25,30–27,36 | Zoom 135%. Botão de WhatsApp verde entra de baixo, "pulsa" 2 vezes | **ME CHAMA AQUI** / A GENTE VAI MUDAR / ESSA **REALIDADE** | Clique de botão no pulso · batida 5 |
| 22,80–24,30 | — (quadro final) | Cartão final: logo Body Gym (espartano) em metal sobre o pôr do sol real da academia, "Av. Afonso José Carrijo · Mineiros-GO", "(64) 9 9231-9285" | BODY GYM · ALÉM DE UM SIMPLES TREINO | Magic reveal + impacto final |

Versão PRETTO: mesmo vídeo, cartão final com a logo da consultoria e o @douglaspretto89.

**DECISÃO DO SENHOR (30/11): o final da PRETTO Consultoria TEM que ser editado também.** É onde o Douglas vai ver valor. Em vez de descartar os 8 s finais (28,4–36,6 s do bruto), refazer esse encerramento em motion:
- A logo PRETTO não fica parada: monta-se por formas (traços/cortes que se fundem na marca), transição cinética leve vinda do último quadro do Douglas.
- Chamada da consultoria em legenda animada no mesmo estilo (ex.: "CONSULTORIA ONLINE · TREINO E DIETA SOB MEDIDA"), @douglaspretto89 e botão "Chama no direct / WhatsApp".
- 3–4 s, magic reveal + impacto final no fechamento da logo.
- Entregar as duas versões: final PRETTO (principal, para mostrar ao Douglas) e final Body Gym.
- Pedir ao Douglas a logo PRETTO em arquivo (PNG/SVG) para vetorizar e animar sem perda.

## Gancho dos 2 primeiros segundos
Abrir pela pergunta mais dura do Douglas, **"Até quando você vai ficar nessa realidade?"**, em vez do "Vem aqui te mostrar" (morno). Três palavras gigantes, impacto no quadro 0 e flash no "realidade" em 2,0 s.

## Música (o senhor escolhe no app na hora de postar; nada com direito autoral embutido)
A fala manda no tempo; a música entra **baixa (−18 a −22 dB sob a voz)**. Para os cortes casarem, escolher faixa entre **120 e 140 BPM** e alinhar o início no app de modo que o primeiro tempo forte caia em 0,0 s; a "batida 4" (17,1 s) é o drop ideal. Como cada música tem o drop num lugar, eu entrego também uma versão com música livre (Pixabay Music) já sincronizada, só para mostrar ao Douglas.

1. **Phonk de academia (Recomendado)** · 130–150 BPM, grave distorcido e cowbell. Exemplos que costumam estar no catálogo: "Murder In My Mind" (Kordhell), "Metamorphosis" (INTERWORLD), "Close Eyes" (DVRST), "Passo Bem Solto" (ATLXS, phonk brasileiro).
2. **Funk/automotivo brasileiro** · 125–135 BPM, mais local e mais "Mineiros". Procurar "montagem" / "automotivo" em Sons em alta do Instagram no dia.
3. **Cinematográfico motivacional** · piano + cordas que crescem até o drop na virada (15,1 s). Exemplos: "Experience" (Ludovico Einaudi), "Time" (Hans Zimmer), "Runaway" (Aurora).

Conferir na hora se a faixa está liberada para conta comercial (perfil de empresa tem catálogo menor no Instagram).

## Efeitos sonoros livres (embutidos no vídeo)
Todos reproduzíveis com bibliotecas livres de direitos:
- **Pixabay Sound Effects** (licença Pixabay, sem atribuição): "whoosh", "metal riser", "cinematic boom", "camera shutter", "keyboard typing", "magic reveal".
- **Mixkit** (licença Mixkit, grátis): impactos de trailer (já usados na abertura do site, `clientes/body-gym/midia/som`).
- **freesound.org** com filtro CC0.
- O "Fahh" da referência é meme de origem incerta: **não embutir**; se o senhor quiser, põe no CapCut/app.

## Próximos passos
1. Senhor aprova o roteiro (ou corta linhas).
2. Pedir ao Douglas o arquivo original sem legenda e as fotos de antes/depois originais.
3. Quadros-chave (3 PNG) para aprovar antes do vídeo (não feitos nesta etapa, por economia de crédito).
4. Render final.

**Estimativa do render depois da aprovação:** 2 a 3 horas de trabalho (recorte da pessoa nos trechos com palavra atrás, legendas animadas em HTML/HyperFrames, mixagem de SFX, conferência quadro a quadro a cada 0,5 s). Com o arquivo original do Douglas, a qualidade sobe e o tempo cai uns 30 min (sem tampar legenda velha).
