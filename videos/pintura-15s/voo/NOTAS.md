# Pintura, "o voo": notas do rascunho

`rascunho_360.mp4`: 450 quadros, 30 por segundo, 15 s, sem som. `folha.jpg`: 2 quadros por segundo. `quadros_soltos.jpg`: os 15 do teste.
A câmera é a de `movimento_voo.py`, sem nenhuma mudança. `regua_voo.py` dá TUDO OK.

## Conferência (`confere_voo.py`)
- Tranco entre quadros vizinhos: nenhum em 450.
- Passa rente à lente: o beiral branco da varanda, nos quadros 330 a 332 (a imagem escurece de um quadro para o outro, porque a câmera entra na sombra). Lê como passagem. Se incomodar, baixar a câmera uns 20 cm antes do 328 deve resolver.
- Perto do 252 uma coluna da varanda cruza o quadro, desfocada.

## Tempo medido, em 360x640, com o jardim em prioridade mínima
| Trecho | Amostras | Por quadro |
|---|---|---|
| varanda (0 a 57, 195 a 251, 327 a 389) | 8 | 10,9 s |
| jardim e rua | 12 | 7,9 s |
| montagem | | 1,3 s |

Fila inteira: 67 min. O tempo em alta **não foi medido**: não rodei nada em alta.

## Como foi ligado
- Nada antigo foi editado. `cena_voo.py` põe a câmera, a onda e a luz novas por cima das peças de `bairro.py`.
- A sombra vem da montagem: escurece a parede só onde a pessoa tapa o sol. Por isso o telhado da varanda não atrapalha.
- No começo ela fica 1,5 s na tela e na reação mais 1,5 s: os 3 s pedidos.
- Tirei a caixa de correio deste lote: ficava no meio do quadro na meia volta.
- Aviso de porta, nome, telefone e chamada saem de `props.json`.

## O que ficou feio
- As trincas da tinta velha, de perto, parecem barro seco. É o que mais denuncia o computador, e está no primeiro segundo e meio.
- A frente da cor nasce como um círculo certinho na porta (quadros 54 a 74). Precisa de beira de tinta.
- Marcas de altura claras demais na reação: em 360 mal se leem.
- A sombra da mãe cai em parte na moldura da janela e perde o rosto.
- A fita solta é uma tira dura, e desenrola rápido demais no recuo.
- O nome entra em cima do telhado e só ganha o céu perto do 408.
- Luminária da porta estourada nos quadros 216 a 236. Falta o aviso de filme conceito no fecho.
