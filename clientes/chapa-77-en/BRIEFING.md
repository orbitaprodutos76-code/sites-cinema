# Chapa 77 · versão em inglês (amostra para os EUA)

Cópia da Chapa 77 v2 (`clientes/amostra-lanchonete/`) para vender a hamburguerias e restaurantes dos EUA. Nome inventado.

## Decidido (29/11/2026)
- Textos reescritos em inglês americano (copy de marketing, não tradução). `lang="en"`, sem botão PT/EN.
- Preços em US$: The 77 Works $14.99, Double Smash $13.49, Bacon BBQ $12.99, The Classic $10.99, 77 Fries $6.49. Monte o seu: base $8 + adicionais ($0.50 a $3.50). Unidades americanas (1/3 lb, 3 oz, 450°F).
- Pedido sem WhatsApp: botão "Order now" leva ao formulário "Order ahead" (nome, celular, pedido, retirada/entrega). Tocar num lanche do cardápio ou em "Add to order" no Monte o seu já escreve o item no formulário; o botão flutuante mostra quantos itens. Telefone "Call ahead" grande ao lado do formulário e no topo.
- Horário: todo dia 11h às 22h ("Open now / Closed now" pelo relógio).
- Visual e animações iguais à v2 em português.

## Testado
- Sem etapa de build (HTML puro). Playwright em 1440 e 390: sem rolagem lateral, sem erro no console, reduced motion OK, placar ($8 + 1,50 + 2 + 0,50 + 0,50 = $12.50) e formulário OK.

## Prévia
- https://claude.ai/artifact/ReFKVgFBdvsDN5eRQbwVwS (privada; o senhor compartilha pelo menu Share)

## Pendente / TODO
- O formulário é demonstração: não envia pedido. Num cliente real, ligar ao sistema dele (Square, Toast, ChowNow ou e-mail).
- Telefone (512) 555-0177 e endereço "1977 Main St · Your Town" são fictícios (faixa 555-01xx reservada para ficção).
- Fotos CC0 de banco (ver `img/v2/LICENCAS.md`); num cliente real, trocar pelas fotos dele.
- Dentro do claude.ai, o link `tel:` pode não funcionar para quem abre; o número fica visível como texto.
