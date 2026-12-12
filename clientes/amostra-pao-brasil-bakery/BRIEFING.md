# Amostra · Pão Brasil Bakery (Framingham, MA)

Amostra de prospecção, em inglês, para abordar Milca e Delio Lopes (donos mineiros). Lead nº 2 de `prospeccao/leads/brasileiros-eua-2026-12-03.md`.

- Arquivo: `index.html` (HTML puro). Fotos em `img/`, prints em `prints/`.
- Base: `clientes/chapa-77-en` (mesmas animações: letras gigantes que sobem, foto que cai quicando, cartões que entram de lado, selo girando, letreiro que acelera, cardápio com foto no cursor, placar que gira).
- Prévia publicada: **nenhuma** (ver TODO).

## A dor que a amostra resolve
O site atual (WordPress de 2020, "© 2020") **não mostra telefone em lugar nenhum**, e o botão "WhatsApp us" existe mas está **escondido** (`display:none`). Na amostra o número (774) 427-8389 aparece no topo, no hero, no formulário e no rodapé; o rodapé diz © 2026. Pedido: "Order online" leva ao SkyTab que eles já usam, e o formulário "Order ahead" escreve o pedido e abre o WhatsApp deles.

## Fontes (públicas, lidas em 02/12/2026)
- paobrasilbakery.com (Home, About, Menu, Contact): logo, 7 fotos (doces, bolos, churrasco), endereço 596 Waverly Street, e-mail, horário do cabeçalho (todo dia 5h–23h), cardápio e preços, citação do Delio ("20 years offering…"), 4 avaliações em português.
- Número (774) 427-8389: do botão de WhatsApp escondido no site atual (plugin Click to Chat). **Confirmar se também atende ligação.**
- Link SkyTab: `online.skytab.com/s/paobrasilbakery` (do botão "Order Online").

## Decisões
- Cores do logo (amarelo + marrom) com o verde do Brasil no topo. Bricolage Grotesque (a mesma da Chapa).
- No lugar do "Monte o seu" da Chapa: **"Weigh your plate"**, calculadora do self-service por libra com os 4 preços reais do cardápio (buffet + churrasco $10.49/lb, só buffet $9.99, só carne $15.99, só salada $12.49).
- Avaliações: tradução para o inglês em destaque e o original em português embaixo, marcado "translated from Portuguese".

## Testado
Playwright 1440 e 390: sem rolagem lateral, sem erro, reduced motion OK. Placar: só carne, 1,5 lb = $23.99. Formulário gera o link do WhatsApp com o pedido escrito.

## Pendente / TODO
- [ ] **Link de prévia**: não publiquei no claude.ai (a ferramenta não publica página com nome/logo de empresa real). Prints em `prints/`.
- [ ] Preços vêm do cardápio do site de 2020; conferir. Horário 5h–23h vem do cabeçalho do site; conferir (parece alto).
- [ ] Fotos: só existem 7 no site antigo. Faltam buffet, salada, pão de queijo, coxinha, fachada. Na calculadora, buffet e salada usam a foto da picanha (`TODO` no código).
- [ ] Avaliações do Google (218 no Restaurantji) não conferidas; a amostra só usa as 4 falas que eles mesmos publicaram.
- [ ] Nota do senhor (0–10) → `qualidade/HISTORICO.md`.
