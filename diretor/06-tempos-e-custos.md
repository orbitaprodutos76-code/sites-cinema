# 06. Tempos e custos

Máquina da nuvem: 4 núcleos, 16 GB, sem placa de vídeo. Tudo em Cycles na CPU. **[MEDIDO]** = relógio. **[CONTA]** = multiplicação minha.

## Jardim, câmera "grua" (o final que ficou pronto)
| O quê | Tempo | |
|---|---|---|
| Preparar máquina vazia (`prepara.sh`) | 1 min 30 | MEDIDO |
| Teste em 1080: quadro 60 / 180 / 264 / 350 | 123 s / 136 s / 146+155 s / 185 s | MEDIDO |
| Montagem de um quadro em 1080 | 6,5 s | MEDIDO |
| Final, quadro comum | 120 a 190 s | MEDIDO |
| Final, virada seco/verde (240 a 289), duas camadas | 330 a 360 s | MEDIDO |
| Final, nome na grama (380 a 390) | 390 a 470 s | MEDIDO |
| Um quadro fora da curva | 2.031,9 s | MEDIDO |
| Bloco de 10 quadros, partes 1 e 2 | 20 a 30 min | MEDIDO |
| Bloco na virada | 61 a 66 min | MEDIDO |
| Bloco na parte 4 | 28 a 38 min; 65 min (370–379); 85 min (380–389) | MEDIDO |
| **Filme inteiro, 450 quadros, uma máquina** | **cerca de 23 h** (25/12 19h48 → 26/12 19h03) | MEDIDO, com 1h20 dividida com o rascunho da pintura |
| Se fosse em 4 máquinas | 5,1 / 4,8 / 5,3 / 5,1 h por parte | CONTA |

Teste de câmera andando no quintal: 540 px = 33 a 36 s por quadro (4,5 h o filme); 810 px = 69 a 75 s (9,4 h); 1080 = 16 h. Os segundos são MEDIDOS, as horas são CONTA. **O real foi 23 h: some 40% à conta.**

## Pintura
| O quê | Tempo | |
|---|---|---|
| Voo em 360 px, varanda / jardim e rua | 10,9 s / 7,9 s por quadro | MEDIDO |
| Montagem do voo em 360 | 1,3 s | MEDIDO |
| Fila inteira do rascunho do voo, 450 quadros | 67 min | MEDIDO |
| Versão antiga em 1080/64: q12 / 134 / 205 / 262 / 300 / 328 / 372 | 41 / 392 / — / 238 / 255 / 280 / 313 s | MEDIDO |
| Versão antiga em 810/48: q100 / 134 / 205 / 262 | 192 / 165 / 97 / 99 s | MEDIDO |
| Filme antigo inteiro | 21,5 h em 1080; 10,5 h e 8,2 h em opções menores | CONTA |
| Voo em 1080 | 8 a 12 h com 4 máquinas | ESTIMATIVA, nunca medido |

## Mundo se dobra, 1080 com 64 amostras, segundos por quadro [MEDIDO]
q24 379 · q76 259 · q104 507 · q122 587 · q150 528 · q178 252 · q208 211 · q420 356. Média × 432 quadros = **46 h** [CONTA]. Com 256 amostras, 181 h [CONTA]. Em 720p, 21 h [ESTIMATIVA].

## No PC (Remotion e WebGL)
| Filme | Tempo | |
|---|---|---|
| Espelho 16 s, 540 px, 480 quadros | 21 min | MEDIDO |
| Espelho 20 s | 3,2 s por quadro em 540; 8 a 15 s em 1080 | MEDIDO |
| Dois Enfeites, teste do ouro em 1080 | 4,6 a 4,9 s por quadro | MEDIDO |
| Brinde 10 s | 40 min em 540; 2h30 em 1080 | ESTIMATIVA |
| Eletricista 17 s, final | 29 min | MEDIDO |
| Trocar só um telefone no eletricista | 10 min | MEDIDO, aproximado |

## Custo por cliente novo
- **Jardim:** refazer do quadro 373 ao 449, porque o nome é cortado na grama. **[CONTA]** com os tempos de bloco acima, 4 a 5 h em uma máquina. Nunca foi feito em 1080 com outro cliente.
- **Pintura antiga:** 7 a 10 min [CONTA], porque o nome era só montagem 2D. **É esse o modelo certo:** nome fora do 3D.
- **Mundo se dobra:** caro. O nome é a planta da cerca viva, e o voo passa dentro dele.
- **Espelho:** o nome é ouro desenhado pelo motor. Refaz do quadro 409 em diante.
- **Dinheiro:** nenhum serviço pago foi usado nos filmes. O custo é o limite do plano do Claude. **Não medi créditos nem tokens por vídeo.**

## Lições de tempo
1. Prévia em 360 px com 8 a 16 amostras: cerca de 1 h. É o melhor teste que existe. Faça sempre antes do final.
2. A tarefa de fundo da nuvem morre em 2 h. Trabalhe em lotes de até 8 min, com quadro pronto pulado.
3. Duas filas na mesma máquina dividem a velocidade. Não meça tempo com outra fila ligada.
4. Prazo que eu dei furou três vezes. Dê faixa, e diga se é medido ou conta.
