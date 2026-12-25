# Autocrítica das provas (seção 9 do PROMPT)

## Prova zero: grama nova, 540x960, 64 amostras
Quatro versões. A 1ª tinha verde frio, sol fraco e céu estourado. A 2ª ficou oliva e escura. A 3ª acertou o verde, com céu branco. A 4ª passou.
- **Miniatura:** lê como foto de gramado ao fim da tarde.
- **Cara de IA:** sem repetição visível de placa; cor varia por lâmina, moita e mancha de terreno.
- **Escala:** lâmina de 2 a 3 mm, cortada a 4,6 cm.
- **Luz:** sol por trás atravessa a lâmina, brilho seco nas deitadas, terra escura entre as moitas.
- **Ainda fraco:** as árvores do fundo são uma massa escura; o meio do gramado puxa para o oliva.

## Quadro 122: a casa sobre a cabeça, 540x960
Sete versões até passar.
- **Erro achado na conferência:** a posição na dobra batia com `pagina()`, mas o giro das touceiras saía errado, até 180 graus. Corrigido. `confere_dobra.py` compara 5 pontos em 3 quadros: erro abaixo de 1 mm e de 0,1 grau.
- **Miniatura:** casa pendurada, janela acesa e caminho subindo leem na hora.
- **Peso e luz:** claridade fria entra pela lateral aberta; o ponto mais claro é a janela.
- **Ainda fraco:** a câmera vê mais telhado do que parede. É o ângulo do gabarito.

## Quadro 420: o nome, 540x960
- **Miniatura:** VELDA, telefone e casa leem.
- **Corrigido:** flor lisa demais, asfalto manchado, faixa de terra na beira da calçada, casas vizinhas todas iguais, borda de baixo sem mundo.
- **Mudança minha, para o senhor aprovar:** sol a 18 graus neste quadro, em vez de 12. A 12 graus a sombra da cerca cobre o gramado inteiro e some o dourado.
- **Ainda fraco:** a avenida é larga demais para uma rua de bairro (vem da planta, 30 m).

## Quadro 24: a gota, 540x960
- **Miniatura:** a casa invertida lê dentro da gota.
- **Corrigido:** o pescoço parecia lâmpada.
- **Mudança minha:** diafragma f/28 em vez de f/4. A 14 cm da lente, f/4 apagaria a casa do fundo e a de dentro da gota.

# Storyboard: 8 quadros em 1080x1920

Substitui o que está acima sobre 122, 420 e 24 onde houver diferença. Parado antes dos últimos retoques porque chegou aviso de mudança do filme.

- **Dobra (104, 122, 150):** só a faixa de 34 m do terreno sobe. Borda de terra com raízes dos dois lados, vizinhos de pé.
- **Erros achados e corrigidos:** tábuas das casas sombreadas como almofada, arbustos transparentes, tampa preta no pescoço da gota, halo claro da névoa, fios sobre o nome, quadriculado no gramado de baixo.
- **Verde:** ajustado por plano, medido contra `provas/grama_540.jpg`.

## Ainda fraco
- **208:** o mais fraco. As cercas leem como blocos lisos, com arestas retas; faltam folhas e luz nas frestas.
- **178:** a frente de NEW WORLD. está quase preta em miniatura.
- **76:** as letras tapam a casa e têm quase a cor do mato.
- **122:** vê-se mais telhado do que parede.
- **420:** as árvores ainda lembram brócolis; a sombra tira parte do dourado.
- **Todos:** 64 amostras em vez de 256.
