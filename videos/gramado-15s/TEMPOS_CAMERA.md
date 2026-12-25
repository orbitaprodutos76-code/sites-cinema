# Quanto custa a câmera andando de verdade

Câmera dentro do quintal, a cerca de 0,5 m do chão, olhando para a casa, sem nenhuma placa parada.
Medido em 25/12/2026, 4 núcleos, 32 amostras, com borrão de movimento e nenhum outro render ligado.
Três quadros seguidos de cada (`camera_anda.py`).

| Estado | Largura | Montar a cena (uma vez) | Render por quadro | Limpeza e cor por quadro |
|---|---|---|---|---|
| Seco | 540 | 4 s | 32,8 / 33,2 / 33,5 s | 1,7 s |
| Verde | 540 | 14 s | 36,3 / 33,5 / 34,1 s | 1,7 s |
| Seco | 810 | 5 s | 69,4 / 73,5 / 69,8 s | 3,0 s |
| Verde | 810 | 12 s | 72,2 / 74,4 / 75,0 s | 3,2 s |

## Em horas de máquina

| | Por segundo de filme | 15 s inteiros |
|---|---|---|
| 540 | 18 min | 4,5 h |
| 810 | 38 min | 9,4 h |
| 1080 | cerca de 1 h 05 | cerca de 16 h |

A linha de 1080 é **conta feita a partir das outras duas, não medida**.
Seco e verde custam quase o mesmo.

## O que esta conta não inclui
- **Virada de seco para verde:** se os dois estados aparecem no mesmo quadro, ele é renderizado duas vezes. Cada segundo de virada em 810 custa mais 38 min.
- **Letreiro, cortador, palha voando e gota** dentro da cena: não medidos com a câmera andando.
- **Cintilação entre quadros:** só olhei quadros soltos. Falta montar um trecho seguido e ver em movimento.

## O que vi nas imagens
- A grama aguenta a câmera baixa: lâminas separadas, nos dois estados.
- A câmera ia a uns 8,5 cm por quadro (2,6 m/s). Nessa velocidade o chão perto da lente já borra bastante. Mais devagar mostra mais grama.
- De frente e reta, a casa fica chapada, parecendo fachada. Uma câmera em diagonal ou em curva deve ajudar.
- O céu toma mais da metade do quadro.

| Seco, 810 | Verde, 810 |
|---|---|
| ![seco](medidas/camera_seco_810.jpg) | ![verde](medidas/camera_verde_810.jpg) |

As versões em 540 estão em `medidas/`.

## Onde o final parou
Interrompido por ordem, nada apagado. Prontas em 1080: as 4 placas e as 112 camadas do letreiro. Do cortador, do ar e da gota, só os quadros da medição.
Esses arquivos estão na máquina da sessão, fora do repositório (6,6 GB). Se ela for recolhida, somem; o código refaz.
