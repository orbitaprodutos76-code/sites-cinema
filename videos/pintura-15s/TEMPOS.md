# Tempo de render, medido

Máquina da nuvem: 4 núcleos, 16 GB, sem placa de vídeo. Medido com nada mais rodando, salvo onde está escrito.
"Amostras" é quanta luz cada ponto da imagem recebe: mais amostras, menos ruído, mais tempo.

## O que foi medido

| Quadro | O que tem | 1080, 64 amostras | 810, 48 amostras |
|---|---|---|---|
| 12 | gota sozinha (o fundo é outra camada) | 41 s | |
| 100 | cena 2, câmera sobre o telhado (**o mais pesado**) | | 192 s |
| 134 | cena 2, fachada | 392 s (1) | 165 s |
| 205 | cena 3, a cor correndo a rua | | 97 s |
| 262 | cena 3, rua inteira | 238 s | 99 s |
| 300 | fita | 255 s | |
| 328 | fita | 280 s | |
| 372 | parede sem fita | 313 s (2) | |
| parede | fundo das cenas 4 e 5, **uma vez só** | 303 s | |

(1) Os primeiros minutos dividiram a máquina com um teste; limpo, seriam uns 330 s. (2) Também dividiu a máquina com um teste.
Montagem em 1080: 12 a 14 s por quadro nas cenas 1 a 3, 4 a 12 s nas cenas 4 e 5.

## O vídeo inteiro

| Parte | 1080 puro, 64 | 810 ampliado, 48 | 810 ampliado, 32 |
|---|---|---|---|
| Cena 1: fundo, reflexo e gota (70 quadros) | 1,8 h | 1,5 h | 1,5 h |
| Cenas 2 e 3 (200 quadros) | 17,6 h | 6,9 h | 4,6 h |
| Fita em 1080, só a faixa dela (96 quadros) | 1,3 h | 1,3 h | 1,3 h |
| Montagem (450 quadros, 2 por vez) | 0,8 h | 0,8 h | 0,8 h |
| **Total** | **21,5 h** | **10,5 h** | **8,2 h** |

O teto combinado é 9 h. **Só a última coluna cabe.**

## Por que 810 ampliado

`storyboard/provas/comparacao_1080_x_810.jpg` mostra os dois lado a lado, em recorte. A diferença só aparece na textura da grama e no fio do beiral.
Só as cenas 1 a 3 sairiam assim. A fita, a parede, o nome e todos os textos saem em 1080 de verdade.
Falta provar em movimento que 32 amostras não cintilam. É para isso que serve a prévia. Se cintilar, eu aviso antes de gastar as 10,5 h.

## Cliente novo

O nome é pintado em 2D sobre a foto da parede. Nada de 3D é refeito: só a montagem do quadro 270 ao 449.
Pela medida de cada quadro, dá cerca de 7 a 10 minutos de máquina com 2 ou 3 quadros por vez. Conta, ainda não um teste do comando inteiro.
Trocar a **cor** da casa é outra história: refaz as cenas 1 a 3 inteiras.
