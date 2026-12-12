# Body Gym · Reel "Até quando?" (vídeo do Douglas)

Douglas: dono da academia Body Gym e da PRETTO Consultoria On Line (Mineiros-GO). Instagram @douglaspretto89.
Roteiro aprovado: `ROTEIRO.md` (inclui a DECISÃO DO SENHOR de 30/11 sobre o final PRETTO).

## Versão NUVEM (30/11/2026) · `nuvem/`
- Prévia (as duas versões, boa no celular): https://claude.ai/artifact/N2zmXDJPuRB7ar9kTwRmdL
- Finais em qualidade cheia (H.264 1080x1920, 30 fps, 27 s, sem música, voz original + SFX Mixkit):
  - `nuvem/final/body-gym-nuvem-pretto.mp4` (principal)
  - `nuvem/final/body-gym-nuvem-bodygym.mp4`
- Como foi feito: `nuvem/ROTEIRO-TECNICO.md`. Render: `nuvem/src/render.html` (canvas) + `render.js` (Playwright) + `voz.py` + `mix.py`; QA `qa.sh` (quadro a cada 0,5 s).
- Recorte do Douglas por quadro (MediaPipe) para palavras gigantes ATRÁS dele; prints colados do bruto cobertos por cenas de motion em tela cheia; legenda velha fora do quadro (zoom ≥1,45 com corte acima de y=962); marca d'água borrada (delogo).
- Logo PRETTO redesenhada em vetor no código (V cromado com serifas, PRETTO em Cinzel, CONSULTORIA ON LINE dourado), não é o arquivo original.
- SFX: Mixkit (licença grátis, uso comercial), ids em `nuvem/sfx/mixkit/`.

## Pendente
- Nota do dono (comparar com a versão do outro computador e mostrar a melhor ao Douglas).
- Pedir ao Douglas: vídeo original da câmera (sem legenda/prints), logo PRETTO em PNG/SVG, fotos de antes/depois originais com autorização dos alunos.
- Número de "vidas mudadas" para o selo (hoje só "VIDAS MUDADAS").
