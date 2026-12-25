# Tempos medidos (1080x1920, processador de 4 núcleos, sem placa de vídeo)

As 8 imagens do storyboard estão com **64 amostras** + redutor de ruído, e não com as 256 previstas. A coluna de 256 é projeção pela conta das passadas medidas.

| Quadro | Medido, 64 amostras | Projeção, 256 amostras |
|---|---|---|
| 24 | 379 s | 1488 s |
| 76 | 259 s | 1007 s |
| 104 | 507 s | 1996 s |
| 122 | 587 s | 2317 s |
| 150 | 528 s | 2082 s |
| 178 | 252 s | 978 s |
| 208 | 211 s | 815 s |
| 420 | 356 s | 1396 s |

**O quadro 206 não foi medido.** O 208, do mesmo voo, entra no lugar dele. A média de 122, 208 e 420 é igual à média dos 8.

| 432 quadros | 64 amostras | 256 amostras |
|---|---|---|
| 1080x1920 | cerca de 46 h | cerca de 181 h |
| 720x1280 ampliado (estimado pela área, não medido) | cerca de 21 h | cerca de 81 h |

Cada tempo inclui uns 10 s de montagem da cena e acabamento.
