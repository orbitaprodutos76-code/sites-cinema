# Amostra barbearia · Barbearia Irmão Nilton (Mineiros-GO)

Amostra que serve para **qualquer barbearia** e, em especial, para fechar com a barbearia de bairro do **Irmão Nilton** em Mineiros-GO.

- Prévia: https://claude.ai/artifact/3dtMvYPUGMNwXk8PnQSips (privada até o senhor compartilhar)
- Arquivo: `index.html` (HTML puro, abre direto no navegador; mesmo formato das amostras de lanchonete e da Lord). Fotos em `img/`, licenças em `img/LICENCAS.md`.
- Cola para a visita: `COLA-DE-VENDA.md`.

## Decidido (30/11/2026)
- Nome **confirmado pelo dono: "Barbearia Irmão Nilton"**.
- Estilo: barbearia masculina clássica de alto padrão. Branco (toalha), preto (cadeira), **marrom couro/madeira** como destaque. Nada de dourado.
- Tipografia: **Bodoni Moda** (títulos, itálico como assinatura) + **Manrope** (texto). 2 famílias.
- Preços: o dono disse que o corte custa entre R$ 50 e R$ 70; o senhor avisou que podem ficar só de exemplo. Na amostra: Corte 60 · Barba 45 · Corte + Barba 95 · Pigmentação 35 · Sobrancelha 20 (**TODO confirmar**).
- Prioridade do senhor: **animação nível 9** na abertura e nas passagens de rolagem.

## Onde trocar os dados (5 minutos)
Tudo fica no objeto `CONFIG`, no primeiro `<script>` do `index.html`: nome, WhatsApp, endereço, link do mapa, Instagram, anos de profissão, nota do Google, horários, serviços e preços, frases do letreiro, passos do ritual, legendas da galeria, história e avaliações.
Itens marcados `TODO` no código são exemplo.

## O que tem no site (cada seção com UM efeito)
| Seção | Efeito | De onde veio |
|---|---|---|
| Abertura (~2 s, toque pula, 1 vez por sessão, `?intro` força) | O nome sobe letra a letra; um fio de luz (a navalha) atravessa a tela e **corta o nome ao meio**; as duas metades se abrem e revelam o barbeiro na navalha | Novo, no espírito da Lord (história curta, câmera rápida) |
| Topo | Foto em tela cheia que assenta (zoom), título sobe da máscara, "Aberto agora / Fechado" pelo relógio, mini-tabela de preços (estilo Porem) | Título que se monta (Biblioteca nº 1) |
| Passagem do topo | Conteúdo sobe e some enquanto a página passa por cima | Lord v6 (aprovado) |
| Letreiro | Faixa em itálico que acelera com a rolagem | Chapa 77 (aprovado) |
| A tabela da casa | Lista grande em serifa, faixa de couro sobe no hover, **foto segue o cursor**; preço corre como placar; no celular o 1º toque mostra a foto e o 2º chama no WhatsApp | Chapa 77 + Lord v7 (aprovados) |
| Monte seu horário | Cápsulas que **enchem de couro líquido** (serviço, dia, período); comanda soma; corte + barba vira combo sozinho com desconto; **placar de rodoviária**; mensagem pronta no WhatsApp | Lord (cápsulas) + Chapa 77 (placar) |
| O ritual | 5 faixas de foto que expandem; a rolagem escolhe a faixa | Lord v7 (aprovado) |
| Galeria de cortes | Fotos começam apagadas e uma faixa de luz acende cada uma | Lord v7 (aprovado) |
| O barbeiro | Retrato em parallax, "20 anos" contando | Lord (placar) |
| Avaliações | Nota do Google conta; cada fala acende palavra por palavra com a rolagem | Novo |
| Onde fica | Horários com o dia de hoje aceso, mapa, Instagram, WhatsApp escrito | Lord v6 |
| Fim | Frase gigante atravessa a tela de borda a borda com a rolagem | Biblioteca nº 4 (Rejouice) |
| Seções escuras | Entram como uma toalha que se abre até a tela inteira | Novo |

Reduced motion: sem abertura, sem Lenis, tudo parado e visível. Testado em 1440 e 390 sem rolagem lateral e sem erro no console.

## Fotos que o dono precisa mandar (TODO)
Hoje são fotos CC0 de banco (StockSnap/rawpixel), só como placeholder.
1. **Fachada** de dia, de frente (entra no "Onde fica").
2. **Salão por dentro**: as cadeiras, a bancada, o espelho (entra no ritual e no "Onde fica").
3. **Ele trabalhando**: na navalha (topo do computador, deitada) e no corte (topo do celular, em pé). As duas mais importantes do site.
4. **6 a 10 cortes prontos** (de costas, de lado, barba) com o cliente autorizando (galeria e fotos da tabela).
5. **Retrato dele** na cadeira ou na porta (seção O barbeiro).
6. Detalhes: toalha quente, navalha, pincel, café (ritual).
7. Se tiver: logo. Se não tiver, o nome em Bodoni já funciona como marca.

Dica para a visita: fotos no celular, na horizontal e na vertical, luz da janela, sem flash.

## Dados que faltam (TODO)
- [ ] WhatsApp real (hoje `5564999990000`, fictício).
- [ ] Endereço e link do Google Maps.
- [ ] Horários reais (hoje seg–sex 8h–19h, sex até 20h, sáb 7h30–17h, dom fechado).
- [ ] Preços reais de cada serviço (e se existe pacote mensal).
- [ ] Há quantos anos ele corta cabelo (hoje "20") e a história dele, contada por ele (a da amostra é inventada).
- [ ] Instagram.
- [ ] Nota e avaliações reais do Google (as da amostra são marcadas como exemplo).

## Pendente
- [ ] Nota do senhor (0–10) nesta prévia → registrar em `qualidade/HISTORICO.md`.
- [ ] Depois do fechamento: trocar fotos, dados e preços; publicar com domínio (Netlify/Vercel) e sitemap.
