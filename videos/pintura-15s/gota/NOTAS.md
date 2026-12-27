# "A gota": como o rascunho foi feito

Ordem aprovada: `ORDEM.md`. 20 s, um plano só, 480x854, 12 quadros por segundo.

| Arquivo | O que faz |
|---|---|
| `movimento_gota.py` | Câmera, tinta, fita, luz, sombras e letreiro em função do tempo. Rodar sozinho confere velocidade e enquadramento |
| `tinta.py` | O mapa da tinta: hora em que ela chega em cada ponto. Gravidade, dedos, desvio de janela. Nunca círculo |
| `cape.py` | A casa antiga com beiral curto e sem telhadinho na porta |
| `cena_gota.py` | A cena 3D. Usa casa, rua, gota e coroa do filme antigo sem editar nada |
| `monta_gota.py` | Cinza e cor, céu, letreiro e vídeo |
| `folha.py` | Folha de quadros para conferir |

As peças antigas moram no ramo `claude/ecstatic-cray-b845mc`. Diga onde com `PECAS=/caminho/videos/pintura-15s`.

## O que mudou na casa, e por quê
Com o beiral de 60 cm e a varanda do desenho antigo, a tinta pingaria no chão: nunca chegaria à parede. O beiral agora tem 14 cm e a porta não tem telhadinho, como as casinhas Cape Cod americanas.
