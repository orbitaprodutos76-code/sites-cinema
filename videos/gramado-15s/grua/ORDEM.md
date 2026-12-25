# JARDIM 15 s: câmera nova, prévia em baixa

Roteiro escrito pelo dono do projeto em 25/12. Substitui tudo o que veio antes. Ficam a casa, a grama, o cortador, as cores e a ideia. Mudam só a câmera, o tempo e o enquadramento dos textos. Não há gota, cachorro, balanço nem bairro aéreo antigo.

`movimento_grua.py` manda em todo número: câmera, foco, tempo do mundo, cortador, virada, letras, nome. Importar, nunca copiar à mão. Já foi medido: nenhum texto passa da margem.

| Cena | Quadros | O que se vê |
|---|---|---|
| 1 Rack focus | 0 a 59 | Câmera parada a 20 cm do chão. Uma folha de grama seca nítida em `FOLHA`, casa bem desfocada. O foco passa da folha para a casa do 24 ao 54. Céu cinza, cor fria, vento leve |
| 2 Dolly in | 60 a 149 | Avança em linha reta para a porta. SAME / HOUSE. sobe de dentro da grama seca, em palha, duas linhas empilhadas. Inteiro do 84 ao 150 |
| 3 Tracking baixo | 150 a 239 | O cortador entra pela esquerda. A câmera desce a 38 cm e anda ao lado, na mesma velocidade. As duas linhas caem juntas, letra por letra (`cai(y)`). Grama cortada passa perto da lente |
| 4 Speed ramp | 240 a 314 | O mundo cai para 25% (`tau`, `velocidade`). O verde nasce no cortador e abre para os lados, o céu abre da esquerda para a direita. O tempo volta ao normal e NEW / LAWN. sobe em folhagem no gramado listrado, atrás do cortador. Limpo do 289 ao 326 |
| 5 Crane up | 315 a 449 | A grua sobe num gesto só, inclinando até ver o gramado de cima. NEW LAWN. se recolhe na grama antes de sair do quadro. O nome é cortado na grama do 373 ao 389, dentro de `CAIXA`. Tudo para no 390 e fica parado, com o telefone embaixo |

## Regras
- **Um plano só.** Sem corte, sem tremor, sem tombo, sem borrão de transição. Tombo sempre zero.
- **Desfoque de movimento** leve e só no cortador (roda, lâmina, corpo) e na grama que voa. A câmera não borra o cenário.
- **Grama que voa, poeira e vento andam em `tau(f)`**, não em `f`. Na câmera lenta dá para ver cada fio no ar. É o momento principal do filme: caprichar aqui.
- **Virada:** a mistura entre seco e verde é por touceira, com a posição da touceira, como no filme anterior. Nada de cortina reta.
- **Nome cortado na grama:** não é flor branca. É o desenho do nome em grama baixa e clara, com borda alta e escura fazendo sombra, bem contrastado visto de cima. Tem que ler numa miniatura de 135x240.
- **Textos com margem de 8%** de cada lado, em todo quadro. Letra que já caiu não conta.
- **Mato na frente do texto:** baixo o bastante para não tampar a linha de baixo.
- **Variáveis do cliente:** `props.json` (nome, logo, telefone). Nome comprido quebra em duas linhas ou diminui (`linhas_nome`). O nome só entra depois do quadro 373: trocar de cliente refaz só esse trecho.
- "Concept film. Fictional company." pequeno e legível, só no fechamento.

## Entregar agora, nesta ordem, com push a cada passo
1. **Folha de quadros:** 30 quadros, de 15 em 15 (0, 15, 30 ... 435), a 360x640, com o tempo embaixo de cada um. Em `grua/folha.jpg`. Olhar um por um: texto cortado, texto tampado, mato na lente, casa fora do lugar. Corrigir antes de seguir.
2. **Prova do nome comprido:** quadro 440 com TALLOWBRIDGE & SONS.
3. **Prévia muda dos 450 quadros**, 360x640, poucas amostras com redutor de ruído, em `grua/previa_360.mp4`. Usar toda economia que não mude movimento: do 390 em diante é uma foto só com vento leve.
4. `grua/NOTAS.md`: tempo gasto, tempo medido do final em 1080 e autocrítica honesta.

**Não renderizar em alta.** Isso só depois da aprovação dele. Nenhum áudio, nada baixado, nenhum PR, nada de dado de cliente real.
Se algum número do movimento ficar feio na imagem, pode ajustar, desde que rode a régua de novo e escreva o que mudou.
