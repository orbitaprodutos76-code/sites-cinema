# Amostra · Bunker Barbershop (Deerfield Beach, FL)

Amostra de prospecção, em inglês, para abordar o Gui Soares (dono brasileiro, casa fundada em São Paulo em 2017). Lead nº 1 de `prospeccao/leads/brasileiros-eua-2026-12-03.md`.

- Arquivo: `index.html` (HTML puro, abre direto no navegador). Fotos em `img/`, prints em `prints/`.
- Base: `clientes/amostra-barbearia` (Irmão Nilton), traduzida e personalizada. Mesmas animações aprovadas: navalha de luz que corta o nome, tabela com foto no cursor, cápsulas de couro líquido + placar, faixas do ritual, galeria que acende, fala que acende palavra por palavra, frase final de borda a borda.
- Prévia publicada: **nenhuma** (ver "Link" abaixo).

## A dor que a amostra resolve
O site atual (bunkerbarbershopusa.com, Next.js 2026) mostra **"0 Google Rating · 0+ Reviews · 0 Established"**: os contadores nunca animam. Na amostra, logo no topo, um quadro "The real numbers" conta de verdade até **5.0 · 249 · 2017**. Também: agenda em 1 toque (botão "Book" leva ao app dele), calculadora de visita com barbeiro e desconto militar/idoso, equipe com Instagram de cada barbeiro.

## Fontes (tudo público, lido em 02/12/2026)
- bunkerbarbershopusa.com: nome, logo, todas as fotos, serviços e preços (Haircut $45, Haircut & Beard $90, Beard $45, Lineup $30, Waxing $20), descontos (militar/socorrista −$8, 65+ −$15), equipe e textos de cada barbeiro, história do Gui, 4 falas de avaliação, endereço (109 SE 15th Terrace, Floor 1, The Cove), telefone (954) 242-4462, horários, comodidades, idiomas, link do app de agenda e Instagrams.
- Nota 5.0 e 249 avaliações: **número citado no próprio site dele** ("5.0 on Google (249 reviews)"), não conferido no Google (sem chave do Places).

## Decisões
- Paleta tirada das fotos da casa: preto da parede, verde-garrafa das cadeiras, latão das luminárias. Bodoni Moda + Manrope (as mesmas da amostra-base).
- Topo no computador: barbeiros trabalhando (`salao.webp`); no celular: fileira de cadeiras verdes (`space-10.webp`).
- Sem WhatsApp: ele já paga app de agenda, então todo CTA vai para `app.bunkerbarbershopusa.com/booking`, com telefone ao lado.
- Desconto militar/idoso aplicado **por serviço** (o site diz "$8 off all services"). Confirmar com ele.
- Horário "aberto agora" calculado no fuso da Flórida.

## Testado
Playwright 1440 e 390: sem rolagem lateral, sem erro no console, reduced motion OK (sem abertura, sem Lenis, tudo visível). Calculadora: corte + barba vira combo $90; com militar dá $82.

## Pendente / TODO
- [ ] **Link de prévia**: não publiquei no claude.ai. A ferramenta de Artifact não publica página com nome e logo de empresa real (conta como imitar a empresa), mesmo sendo amostra. O senhor decide como mostrar; os prints em `prints/` servem para mandar no WhatsApp.
- [ ] Conferir no Google se continuam 5.0 e 249 avaliações.
- [ ] As falas de avaliação são as que ele mesmo publicou; 3 delas não têm nome (aparecem como "Google reviewer").
- [ ] Não há fotos de cortes prontos no site dele; a galeria mostra o espaço. Pedir 6 a 10 cortes.
- [ ] Duração de cada serviço não existe no site (removida da tabela).
- [ ] Nota do senhor (0–10) → `qualidade/HISTORICO.md`.
