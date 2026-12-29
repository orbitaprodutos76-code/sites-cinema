# Tintal: site modelo de empresa de pintura (EUA, em inglês)

Marca inventada, para mostrar a prospects e trocar pelo nome do cliente.

- **Conceito:** a tinta do nome pinta a casa. A pessoa pinta com o cursor e escolhe a cor.
- **Paleta:** branco quente, azul `#1a3bd0` no comando, apoio em verde `#1c5a47`, terracota `#b9563a` e ocre `#dfa32a`. **Uma cor de tinta por vez.** Seis cores juntas foi testado e reprovado (pouco profissional).
- **Fonte:** Archivo (uma família só).
- **Ordem das cenas:** abertura, linha de tinta, troca de cor, partes da casa, dentro de casa, antes e depois, avaliações, orçamento.
- **Regra de vida:** nada parado e quase tudo responde ao mouse ou ao dedo. Sem interação, a tinta brinca sozinha.
- **Celular nunca roda a tinta completa ao vivo.** A primeira versão travou num celular real. Celular e tablet usam vídeo na queda da tinta e, depois, `toque.js`: relevo das letras já pronto e uma passada só por quadro. Sem placa de vídeo, `leve.js` usa imagens prontas. O computador usa `tinta.js` e `linha.js` e cai sozinho para a leve se ficar lento.
- **Já reprovado:** seis cores juntas, nome em fita de pintor, primeira tela com tinta que segue o dedo ou o mouse, casa solta depois do formulário.
- **Primeira tela é vitrine:** só bonita, sem brincadeira. A pessoa escolhe a cor e pronto.
- **Palco único** (`abertura/palco.js`): cor, partes, dentro, antes e perguntas acontecem na mesma tela, em plano-sequência. A casa fica parada; a tinta cai, cobre e escorre, e a câmera entra pela porta.
- **Reprovado:** onda de tinta em imagem passando entre as cenas. Travava no celular e ficou com cara de PowerPoint.
- **Linha de tinta:** caminho com cantos marcados (aprovado), faixa grossa com textura e respingos; o texto fica sempre dentro dela. Rolo com cabo de madeira, pontas redondas e peso na curva.
- **No celular, cada passada de dedo para numa cena** e a animação roda inteira no tempo dela (classe `passo`). Presa à rolagem, a passada de polegar atropelava tudo: 0,4 s por animação. Conferir com `fontes/toque.js` e `fontes/corrida.js`.
- **Rolagem:** só uma tela desenha por vez, e ela congela enquanto está só entrando ou saindo. A nitidez é escolhida antes e nunca muda com a página em movimento. Medir com `fontes/rolar.js`.
- **Foto da casa em alta:** `fontes/nitida.py` amplia e `fontes/ativos2.py` gera as texturas.
- **Sempre à vista:** botão de orçamento e WhatsApp.

## Pastas
- `abertura/`: o site modelo completo, com as oito cenas funcionando (abrir por servidor local). `#RIVERA` no fim do endereço troca o nome.
- `storyboard/`: as oito cenas em imagem.
- `fontes/`: imagens de origem e scripts que geram os quadros.

## TODO
- Correções do senhor nas animações.
- Montar o site em Astro a partir de `template/`.
- O formulário e o WhatsApp ainda não enviam nada (aviso de demonstração na tela).
- Fotos, avaliações, licença e região: só do cliente real. No site modelo, a cena de avaliações virou "Good questions".
