# Amostra lanchonete (nome inventado) · peça principal do portfólio

## Decidido (29/11/2026)
- Amostra com **nome inventado**, mas com **qualidade pesada** (nota 9, PT + EN, 2+ momentos-assinatura no miolo, modo gravação `?gravar=1`).
- Ideia escolhida pelo senhor: **montagem do lanche**, com fluidez de movimento; "nada de PowerPoint".
- Escopo: site completo. Às 8:00 (Brasília) uma tarefa agendada retoma o trabalho.

## Reprovado
- **Hambúrguer 3D gerado por código** (`lanche3d.js`, `teste3d.html`): "cara de brinquedo". Fica só como rascunho técnico; não usar na abertura.
- Vídeos do Mixkit de hambúrguer: licença **restrita** (só uso pessoal). Não usar.

## Caminho atual
- Modelo escaneado real escolhido: **"Delicious Hamburger"** (jungle_jim, Sketchfab, CC BY: uso comercial com crédito)
  https://sketchfab.com/3d-models/delicious-hamburger-3eb6b411b5514d5cbeb19000794c8821
- O senhor preferiu não guardar token do Sketchfab. **PENDENTE:** o senhor baixar o arquivo `.glb` e enviar no chat.
- Abertura planejada com o modelo: o lanche real cai na tábua e a câmera gira em volta conforme a rolagem; depois cardápio em lista com imagem no hover e "Monte o seu" com preço em placar.

## Feito na madrugada de 29/11 (o senhor dormindo)
- `index.html`: Chapa 77 (nome inventado), PT/EN (botão EN), "Aberto agora" pelo relógio, 3 números da chapa contando (230 °C, 160 g, 12 min), cardápio em lista grande com faixa mostarda no hover (estilo Locomotive) e link de pedido por item, **"Monte o seu" tipográfico** (as camadas são palavras gigantes que caem e empilham; preço em placar; pedido pronto no WhatsApp), visite, botão flutuante. Modo gravação: `?gravar=1`. Testado sem rolagem lateral em 1440 e 390.
- Sem imagem de comida fake: até o modelo escaneado chegar, a página é só tipografia e luz. O "Monte o seu" virou tipografia de propósito (a torre desenhada em CSS tinha cara de brinquedo).
- Prévia: https://claude.ai/artifact/7gMyaqK1AnkHxHzCf8tja1
- **PENDENTE:** arquivo `.glb` do "Delicious Hamburger" (o senhor baixa e envia) → entra no `<canvas id="palco">` do topo, girando com a rolagem; prints 1440/390 com o 3D; reduced motion; comparação lado a lado com 3 premiados; nota do senhor. Número de WhatsApp é de exemplo (`TODO`).

## Reprovado pelo senhor (29/11, madrugada): "tá uma bosta"
- Diagnóstico do Sócio: site de hambúrguer **sem hambúrguer**; só tipografia sobre marrom, não dá fome. Foto/vídeo **real** de banco com licença comercial é obrigatório; proibido é só imagem com cara de IA.
- Plano v2 (do Sócio): topo em tela cheia com **vídeo real** de hambúrguer na chapa; cardápio com **foto** de cada lanche no hover/toque; "Monte o seu" com **fotos recortadas** das camadas caindo; ambiente com fotos reais de lanchonete à noite; corrigir os dois botões "Pedir no WhatsApp" encavalados no topo; o 3D escaneado entra quando o `.glb` chegar. Mostrar 3 quadros parados (topo, cardápio, monte o seu) antes de animar.

## BLOQUEIO para conseguir foto e vídeo reais (testado às 01:35 de 29/11)
- Pexels e Unsplash: o site recusa acesso daqui (403/401, verificação de humano); a API exige chave.
- Openverse e Wikimedia Commons: bloqueados por excesso de pedidos (429), liberam só em ~12 h.
- Mixkit: os vídeos de hambúrguer são de licença **restrita** (só uso pessoal).
- **Saídas, em ordem:** (1) o senhor cria uma chave grátis da **Pexels API** (pexels.com/api, 2 min) e cola no formulário seguro que eu abro; (2) o senhor baixa no celular 6 a 10 fotos e 1 vídeo do Pexels/Unsplash (eu mando a lista com links) e envia aqui; (3) esperar o Openverse liberar (~13h de 29/11).

## 29/11, 8h
- Correção 4 feita: o topo tinha "Pedir no WhatsApp" duplicado (cabeçalho + topo + botão flutuante). Agora o cabeçalho tem só EN e Cardápio; o pedido fica no botão do topo e no flutuante, que aparece só depois do primeiro scroll.
- As outras 5 correções esperam as fotos e o vídeo reais que o senhor vai baixar do Pexels. Openverse e Wikimedia continuam bloqueados (429) até ~16h40 UTC.

## 29/11, noite — v2 no estilo Crav Burgers (referência escolhida pelo senhor)
- Fotos: o Openverse liberou. Peguei **fotos reais CC0** (rawpixel/WordPress), licenças em `img/v2/LICENCAS.md`. Hambúrguer do topo recortado do fundo branco por script nosso.
- `v2-quadros.html`: **3 quadros parados** para aprovação (topo vermelho-ketchup com lanche gigante recortado + cards de foto inclinados + selo "230°"; cardápio em creme com linha mostarda e foto inclinada no hover; "Monte o seu" mostarda com o lanche real fatiado em camadas + chips + placar). Cores: ketchup, mostarda, creme. Fonte única: Bricolage Grotesque.
- **PENDENTE:** aprovação do senhor nos quadros → depois animar (camadas caindo com a rolagem, foto seguindo o cursor, placar) e levar para o `index.html` com PT/EN.
- Cancelado: modelo 3D do Sketchfab (não precisa mais do `.glb`).

## 29/11, noite — v2 animada (decisões do senhor)
- Quadros: nota **7-8**. Reprovado: "cortes retos e secos" no Monte o seu (lição 14 no HISTORICO). Escolha do senhor: **lanche inteiro que cresce**. Topo e cardápio aprovados como estavam, "só animar".
- `index.html` agora é a v2 (a v1 tipográfica ficou em `index-v1.html`). Tem: entrada (letras sobem, lanche cai com quique, cards voam, selo gira), rolagem do topo (lanche desce e gira), letreiro que acelera com a rolagem, cardápio com foto seguindo o cursor (no celular, toque abre a foto e o 2º toque pede), Monte o seu (lanche real inteiro: simples ↔ duplo quando entra cheddar, bacon ou carne extra; cresce a cada ingrediente com amassadinha; placar de rodoviária; pedido pronto no WhatsApp), seção Chega quente, PT/EN, botão flutuante.
- Testado: 1440 e 390 sem rolagem lateral, sem erro no console, reduced motion OK, conta do placar (16 + 1,50 + 1,50 + 10 + 5 = R$ 34,00) OK.
- **PENDENTE:** nota do senhor na v2 animada; número real de WhatsApp (`TODO`); peso total ≈ 0,6 MB de imagens.

## 29/11, noite — cola de venda e versão americana
- `COLA-DE-VENDA.md`: folha de balcão com a conta da taxa de app, as funções reais do site e as 3 objeções.
- Versão em inglês para os EUA em `clientes/chapa-77-en/` (ver BRIEFING de lá). Prévia: https://claude.ai/artifact/ReFKVgFBdvsDN5eRQbwVwS
