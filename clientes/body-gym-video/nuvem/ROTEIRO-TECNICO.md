# Versão NUVEM · roteiro técnico (30/11)

Renderizada na nuvem (Playwright + canvas + ffmpeg). Base: `../ROTEIRO.md`. Duas saídas: final **PRETTO** (principal) e final **Body Gym**.
1080x1920, 30 fps, H.264, sem música, voz original do Douglas + SFX Mixkit (licença grátis, uso comercial).

## Cortes (quadros do bruto a 30 fps → tempo final)
| # | Bruto | Final | Fala | Visual |
|---|---|---|---|---|
| 1 | 11,70–14,07 | 0,00–2,37 | até quando você vai ficar nessa realidade | GANCHO: zoom no rosto com tremor, ATÉ / QUANDO? gigantes ATRÁS dele (recorte por quadro), flash + preto e branco em "realidade" |
| 2 | 0,00–2,10 | 2,37–4,47 | vem aqui te mostrar essas realizações | anel de texto 3D girando em volta dele (metade passa atrás), contador 0/5, brilho em "realizações" |
| 3 | 2,10–5,83 | 4,47–8,20 | essa, essa, essa, essa e essa | TELA CHEIA de motion: fundo de cor que troca a cada "essa" e forma que vira outra (círculo → quadrado → losango → estrela → flor), 5 cartões de antes/depois (recortados dos prints do próprio bruto) batendo, contador 1/5…5/5, saem em leque |
| 4 | 7,00–9,73 | 8,20–10,93 | você vai ficar aí vendo todas essas mudanças | close; VENDO digitado (terminal); faixa vermelha com MUDANÇAS e os cartões passando ATRÁS dele (tampa o arco arco-íris do bruto) |
| 5 | 9,73–11,53 | 10,93–12,73 | e não vai dar o seu pontapé inicial | PONTAPÉ gigante atrás, INICIAL leva o "chute" (tremor) |
| 6 | 14,50–17,07 | 12,73–15,30 | você não vai conseguir mudar a sua realidade | clima cai: cor sai, vinheta, zoom lento, REALIDADE cinza atrás |
| 7 | 17,70–19,97 | 15,30–17,57 | venha comigo que eu vou conseguir te transformar | VIRADA: forma vermelha engole a tela e devolve a cor; TRANSFORMAR em metal vermelho atrás; riser cortando seco + explosão |
| 8 | 21,43–25,00 | 17,57–21,13 | como várias dessas outras pessoas também mudou a delas | grade 2x2 de cartões tela cheia (tampa os prints do bruto) que se funde no selo VIDAS MUDADAS |
| 9 | 25,27–27,40 | 21,13–23,27 | me chama aqui, a gente vai mudar essa realidade | botão (Direct/WhatsApp) sobe e pulsa 2x |
| F | — | 23,27–27,07 | (silêncio + SFX) | FINAL: formas se fundem na marca (PRETTO ou Body Gym), magic reveal + impacto, chamada animada |

## Regras de enquadramento aplicadas
- Bruto sempre ampliado (≥1,42x) com o corte de baixo em y ≤ 965 (de 1280): a legenda velha (y≈980–1015) nunca entra no quadro.
- Marca d'água "@douglaspretto89" (canto sup. direito y 290–400 e inf. esquerdo y 830–910): borrada com `delogo` no bruto inteiro.
- Prints colados do bruto (3–6 s, 9–9,5 s, 22–23,6 s): cobertos por cenas de motion em tela cheia (cortes 3, 4 e 8).

## Legenda
Montserrat Black, caixa alta, 2–3 palavras, branca com contorno preto e sombra dura, palavra falada em #E10600 e maior, entrada escala 0,6→1,12→1 em 4 quadros. Faixa y 1180–1420 (acima da interface do TikTok/Reels, abaixo do rosto).

## Movimentos tirados das referências do senhor (TikTok ZSsPX3KBF)
1. Campos de cor chapada em tela cheia trocando no tempo da fala.
2. Forma que vira outra (círculo → quadrado arredondado → estrela → flor).
3. Anel de texto girando em 3D em volta do objeto.

## SFX (Mixkit, `sfx/mixkit/<id>.mp3`)
Impacto 2908 · whoosh 1491 · riser 790 · obturador 1440 · teclado 2535 · brilho mágico 2342/1485 · impacto grave 788 · explosão 2589.
