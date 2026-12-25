# PINTURA 15s: prompt técnico de produção

Filme-modelo de anúncio para empresa de pintura residencial nos EUA. 1080x1920, 30 fps, 450 quadros, 15 s, textos em inglês, sem pessoas e sem marcas.

**Esta rodada entrega só imagens paradas e tempo medido (seção 9). Nada de animação antes da aprovação do dono do projeto.**

## 0. A ideia

Uma gota de tinta devolve a cor a uma casa sem vida, e uma fita crepe revela o nome do pintor.

Dois momentos seguram o filme. O primeiro é a cor nascendo do ponto onde a gota bateu. O segundo é a fita descolando e deixando uma borda perfeita, que é o orgulho de todo pintor. O resto existe para levar de um ao outro. Quem vê uma vez, sem som, tem que entender.

## 1. Arquivos que mandam

Esta pasta é `videos/pintura-15s/`.

| Arquivo | Papel |
|---|---|
| `referencia/movimento_pintura.py` | Câmera, gota, onda, luz, fita e textos em função do quadro. Importar. Nunca copiar número à mão |
| `referencia/regua_pintura.py` | Confere os números. Última rodada: TUDO OK. Mudou número, rodar de novo |
| `referencia/provas/animatico.jpg` | 16 quadros em caixas: enquadramento e onda. É a planta, não o visual |
| `props.json` | Tudo o que muda por cliente |

Peças prontas, para importar sem editar: `../mundo-se-dobra/` (`casa.py`, `grama.py`, `rua.py`, `ceu.py`, `letras.py`, `nucleo.py`, `pos.py`, `render.py`, `fontes/`) e `../gramado-15s/` (`arvores.py`, `quintal.py`, `gota15.py`, `foto.py`, `montagem.py`). O que precisar mudar entra num `adapta.py` desta pasta.

O Blender é o módulo `bpy` 5.x do PyPI, em Python 3.13, com Cycles na CPU. Ler o começo de `render.py` antes de instalar.

**Cuidados ao reaproveitar**
- A rua aqui tem 9 m e fica entre x = 8 e x = 17. Nos filmes antigos ela tinha outra posição. Usar `RUA_X`, `CALCADAS`, `VIZINHAS`, `FRENTE` e `ARVORES` do arquivo de movimento.
- As casas são todas `casa.monta('viva')`, com outra tinta e outra telha nas vizinhas. O estado velho da casa principal é feito no material (seção 3.2), não com a geometria `'morta'`.
- Nada em pé entre a câmera e a fachada: nenhuma árvore com -20 < y < 32 no lado da casa.

## 2. Mapa do filme

| Cena | Quadros | Segundos | O que acontece |
|---|---|---|---|
| 1 Gota | 0 a 74 | 0 a 2,5 | Tudo em preto e branco, menos a gota. A câmera cai atrás dela. Bate no telhado no 70 |
| 2 Casa | 75 a 179 | 2,5 a 6 | A cor abre em círculo na telha, passa o beiral e desce a fachada. A câmera desce e contorna a casa |
| 3 Rua | 180 a 269 | 6 a 9 | A câmera sobe por cima da rua. A onda corre pelo gramado, árvores e casas, uma por uma. O céu abre |
| 4 Fita | 270 a 389 | 9 a 13 | Corte. Parede em close, câmera parada. A fita descola da esquerda para a direita. Nome inteiro à mostra no 355 |
| 5 Fecho | 390 a 449 | 13 a 15 | Logo, telefone e chamada. Tudo parado do 403 ao fim |

Do 0 ao 269 é um plano só. O único corte do filme é o da fita.

## 3. Técnica comum às cenas 1 a 3

### 3.1 Preto e branco é máscara, não material
O mundo é construído já com as cores finais. O preto e branco entra na montagem, em luz linear:
```
C   = cor(Position, f, ruido)                      # 0 fora da onda, 1 dentro
cz  = dot(rgb, (.2126,.7152,.0722)) * (.96, 1.00, 1.05) * 0.85
rgb = mix(cz, rgb, C)
```
Position é a passada do Cycles. A gota fica fora da máscara: sempre colorida. O respingo também.
Fora da onda, contraste baixo, sem brilho e sem preto puro. É um dia sem graça, não um filme noir.

### 3.2 A pintura velha é material
Só na casa principal. Um material com dois estados, misturados pela mesma distância até `P0`, com o raio do quadro entrando como valor animado:
- **Velho:** tinta desbotada com placas soltas. Três escalas de ruído: placas de 4 a 20 cm, trincas finas no sentido da tábua, poeira escorrida sob a janela. Onde a tinta caiu, madeira cinza com veio. Relevo na beira da placa. Rugosidade 0,9.
- **Novo:** tinta lisa, acetinada, com a marca leve do rolo. Rugosidade 0,38.
- **Lascas de verdade:** 1.500 a 2.500 lascas curvas de 1 a 5 cm, mais juntas no beiral, embaixo das janelas e no rodapé. Encolhem a zero em 4 quadros quando a onda chega.
- Telha: velha é clara, seca e com musgo. Nova é marrom quente. Guarnição nova é branca, porta azul-petróleo.

### 3.3 A frente da onda
**Não simular líquido.** A frente é uma faixa do material com a espessura de `largura(f)`:
- Beira molhada: um cordão de tinta de 4 a 8 mm de relevo, brilho alto, mais claro no topo e com sombra fina na frente.
- Atrás dela, a tinta seca em 1,5 m: a rugosidade vai de 0,08 a 0,38.
- O desenho da beira segue o que ela atravessa. Na telha, avança telha por telha. Na tábua, corre um pouco mais pelo sentido do comprimento. Na grama, vira por touceira. Na árvore, por grupo de folhas. Usar `ruido` por peça, nunca por pixel.
- Sem escorrer, sem dedo de tinta pingando, sem brilho mágico, sem partícula de luz.
- Da rua em diante a beira molhada some, e fica só a cor passando.

### 3.4 Luz
`luz(f)`: nublado frio até o 176, fim de tarde no 258. As duas luzes ficam na cena, com força animada. O sol vem de `SOL_LADO` e `SOL_ALTO`, bate de frente nas fachadas e estica a sombra das árvores no gramado.
Entre o 84 e o 176 ainda está nublado: a casa amarela num dia cinza é a imagem mais forte da cena 2. Não antecipar o sol.
O céu é camada à parte, como em `montagem.ceu_do_quadro`, mas gira junto com a câmera. As nuvens abrem do lado do sol.

### 3.5 Cor
A tinta é a única cor saturada do filme até o 180. Amarelo quente `#EBAA20`: aparece no cinza, não lembra sangue, contrasta com a fita azul e deixa um nome escuro muito legível. No sol, ele não pode virar laranja. As vizinhas usam tons calmos: sálvia, azul-acinzentado, creme, tijolo. Nenhuma amarela.

## 4. Cena 1: a gota (0 a 74)

- Lente 24 mm tipo sonda, a 7,8 cm da gota, f/22. A gota tem 18 mm e uns 300 px. A casa aparece inteira embaixo dela, levemente desfocada, e dá para reconhecer a fachada descascada.
- Tinta grossa e brilhante: superfície lisa, reflexo do céu cinza e da casa curvado nela, um pouco de luz atravessando a beira. Não é bola de plástico. O contorno oscila entre achatado e comprido, 6% no começo e 2% no fim, com um rabicho curto que se recolhe até o quadro 14.
- Três a cinco gotículas acompanham, a mais de 3 cm.
- Do 58 ao 70 a queda quase para: a gota chega na telha em câmera lentíssima, e a sombra dela encontra ela por baixo.
- 70 a 74: impacto. Coroa baixa de tinta com 20 a 30 gotículas, feita por forma pronta, sem simulação. A primeira mancha tem borda molhada e irregular. A câmera treme com `camera(f)` e nada mais.
- **Economia:** gota e respingo são uma camada. O fundo sai em 540x960, sem profundidade de campo, e o desfoque entra na montagem pela Depth. Com esse desfoque, ninguém vê a diferença.

## 5. Cena 2: a casa (75 a 179)

- A câmera sai de cima da telha, recua e desce de 8,4 m para 3,2 m enquanto contorna a casa para a esquerda. A frente pintada fica sempre no terço do meio do quadro.
- Quadro-chave **134**: metade da fachada nova, metade descascada, e a divisa passando pela janela.
- De perto a casa precisa aguentar: pingadeira, calha, prego, junta de tábua, cortina atrás do vidro. Reflexo do céu na janela.
- Borrão de movimento de 180 graus.

## 6. Cena 3: a rua (180 a 269)

- A câmera sobe de 3,4 m para 15,8 m por cima da rua e olha ao longo dela. A onda acelera: 12 m no 180, 74 m no 235, 150 m no 262.
- **Uma por uma:** cada casa vira em 5 a 8 quadros. O olho tem que conseguir contar as três primeiras.
- Quadro-chave **262**: rua inteira colorida, asfalto com um pouco de brilho, sombras compridas, névoa leve e dourada no fim da rua.
- Gramado real perto da câmera e mais leve longe, com listras de corte. Verde da prova `../mundo-se-dobra/storyboard/provas/grama_540.jpg`.
- Sinais de bairro americano: caixa de correio, entrada de carro em concreto, hidrante, poste de madeira. Nenhum carro, placa ou marca.

## 7. Cena 4: a fita (270 a 389)

O momento principal. Câmera parada, de frente, 50 mm. A parede visível tem 62 cm de largura.

**Parede.** A mesma tinta amarela, em tábuas de 34 cm. O nome cabe inteiro na tábua do meio. Acetinada, com marca fina de rolo e pincel, um prego coberto e poeira nenhuma. Sol baixo e raspante pela esquerda, que mostra o relevo. Sombra de folha muito suave, até 12% de escuro, que se move devagar e para no 403.

**Nome.** Pintado, `#16263A`, sem brilho de adesivo. Tem 0,3 mm de altura: um fio de luz na beira de cima e um fio de sombra embaixo. Borda reta e perfeita. Fonte ArchivoCond-Black, caixa de 923 x 322 px.
- Encaixe automático: testar uma e duas linhas e ficar com a letra mais alta. Quebrar só em espaço ou antes do `&`. Mínimo: letra com 110 px de altura. Nunca espremer.

**Fita.** Crepe azul com 22,5 cm de altura, de `fita(s, y, f)`:
- Papel crepado: ruguinhas finas atravessadas no comprimento, fosco, levemente translúcido contra o sol. A ponta da esquerda é rasgada à mão.
- O lado da cola é azul mais claro e um pouco brilhante. Ele aparece na parte dobrada.
- A linha de descolar é inclinada 7 graus. A ponta solta sai pela direita, subindo e vindo na direção da lente. Ninguém aparece.
- Espessura de 0,15 mm, raio da dobra de 17 mm. A dobra tem que parecer papel tenso, não fita de cetim.
- Trancos curtos de cola já estão em `descola(f)`. Junto da linha, fiapos finíssimos de cola que esticam e somem.
- Sombra de contato na linha de descolar e sombra macia da parte solta na parede e no nome.
- Do 270 ao 282 a fita está inteira e parada. Dar tempo de entender que é uma parede com fita.

**Não mostrar o nome antes da hora.** Nenhum relevo das letras aparece por cima da fita.

## 8. Cena 5 e a troca de cliente

Mesma parede. Entram logo (386), telefone (390) e "Free estimate" (394), 9 quadros cada, subindo 16 px com freio suave. Do 403 ao 449 nada se mexe.
- Logo: até 150 px de altura, centrado em y = 470. Sem logo, entra `servico` no lugar.
- Telefone: Montserrat 800, perto de 104 px, y = 1290. Chamada: Montserrat 600, 66 px, y = 1420. Tudo entre y = 230 e y = 1500, por causa dos botões dos aplicativos.
- Aviso "Concept film. Fictional company." pequeno, em y = 1490, só no modelo.
- O texto recebe a luz da parede (multiplicar pela foto da parede), para não parecer colado.

**Camadas da parede, renderizadas uma vez e guardadas**

| Camada | O que é | Depende do cliente? |
|---|---|---|
| `parede.exr` | Parede amarela sem nome | Não |
| `parede_branca.exr` | A mesma parede e luz, com tinta branca | Não |
| `fita_####` | Fita com fundo transparente, 282 a 376, e a sombra dela separada | Não |
| `nome.png` | O nome com fundo transparente, em 2D: máscara da fonte x cor do cliente x `parede_branca`, mais o fio de luz da borda | Sim, em segundos |
| Textos e logo | 2D por cima | Sim, em segundos |

O nome não precisa de render 3D: é tinta na mesma parede, com a mesma luz. Um comando troca o cliente: `python cliente.py props.json`. Ele refaz só do 270 ao 449 e emenda nas cenas 1 a 3, que ficam prontas em arquivo sem perda. **Meta: até 10 minutos de máquina.**
Se a cor do cliente tiver contraste menor que 4,5 com a parede, o programa avisa e usa a cor padrão.

## 9. O que entregar agora, e nada além

Em `videos/pintura-15s/storyboard/`, 1080x1920, com a mesma qualidade do vídeo:

| Imagem | Mostra |
|---|---|
| `c1_q012` | A gota, com a casa descascada embaixo |
| `c2_q134` | A onda no meio da fachada |
| `c3_q262` | A rua inteira colorida |
| `c4_q328_curto` | A fita no meio do caminho, nome `VELDA` |
| `c4_q328_comprido` | O mesmo quadro com `TALLOWBRIDGE & SONS` |
| `c4_q372` | A fita saiu, nome inteiro |
| `c5_q440` | Fechamento parado |
| `folha.jpg` | Todas na ordem, numeradas, com o segundo de cada uma |

Mais dois arquivos:
- `TEMPOS.md`, medido: segundos por quadro x quadros, por camada. Medir ao menos dois quadros da cena 2 e dois da cena 3, inclusive o mais pesado. Fechar com o total do vídeo e o custo por cliente novo.
- `AUTOCRITICA.md`, curta: o que ainda está fraco em cada imagem. Sem nota.

**Ordem:** cena 4 primeiro, porque é a principal e a mais barata. Depois 2, 1 e 3. Trabalhar em 540 até a imagem estar certa. Subir as provas de 540 para o ramo em `storyboard/provas/` assim que existirem. No máximo 4 voltas por imagem.

**Previsão de máquina para o vídeo inteiro, a confirmar com a medição**

| Peça | Conta | Previsão |
|---|---|---|
| Cena 1 | 75 quadros x 25 s | 30 min |
| Cenas 2 e 3 | 195 quadros x 115 s, em 810x1440 e 48 amostras, ampliado | 6 h 15 |
| Parede e fita | 2 fotos + 95 quadros x 15 s | 35 min |
| Montagem | 450 quadros x 2 s | 15 min |
| **Total** | | **cerca de 7 h 30** |

Testar uma imagem da cena 2 e uma da cena 3 em 1080x1920 e em 810x1440 ampliado, lado a lado em recorte. Se der para notar a diferença no celular, dizer, com o tempo de cada opção. Se passar de 9 h, dizer onde estourou e propor o corte.

**Depois disso, parar e esperar a aprovação.** Não renderizar sequência nenhuma.

## 10. Conferência antes de mostrar

Olhar em tamanho cheio e em 135x240.
1. Na cena 1, dá para ver que é uma casa velha? A gota parece tinta?
2. Na cena 2, a divisa entre velho e novo parece tinta avançando, ou um filtro de cor? Filtro é reprovado.
3. Na cena 3, parece rua de verdade ou maquete?
4. Na cena 4, dá para saber em meio segundo que aquilo é fita crepe? O nome curto e o comprido leem na miniatura?
5. A borda da tinta está perfeita em recorte de 300%?
6. O amarelo é o mesmo na gota, na casa e na parede?
7. Algum texto torto, marca, pessoa ou placa ilegível?

## 11. Depois da aprovação, para não esquecer

Prévia em movimento de 540, sem som. Depois o final. O som entra por último, só com gravação de licença comercial, anotando arquivo, autor, licença e link: quase silêncio, impacto grave no 70, música que cresce do 75 ao 262, fita descolando do 282 ao 372. Baixar qualquer áudio depende de ok do dono do projeto. O vídeo tem que funcionar mudo.

Repositório público: nada de cliente real, preço, telefone real ou nome de concorrente.

## 12. Revisão 1 (25/12), depois das provas de 540

Aprovado pelo Diretor, sem mexer: composição da gota sobre a casa, a cena 2 inteira como ideia, o nome e o fechamento. O que muda antes de subir para 1080:

**Cena 4 (a mais importante).** Hoje a fita parece pano ou madeira pintada.
1. A dobra é uma aresta viva. Tem que ser um rolinho redondo de 17 mm de raio, com luz no topo da curva e sombra dentro.
2. As listras parecem veio de madeira. Papel crepe tem ruga curta e fina, de 0,5 a 1,5 mm, atravessada no comprimento da fita, regular no conjunto. Sem mancha comprida.
3. O avesso é a cor `cola` nova do `props.json`: azul bem pálido, acinzentado, com brilho leve de cola em manchas. Assim ninguém confunde frente e verso.
4. A frente está azul-marinho saturado. Usar `#2C78C4`, fosco.
5. Uma ponta rasgada à mão na extremidade solta e espessura visível na beira.
6. Imagem nova: `c4_q300`, com a fita quase toda colada e só a ponta levantando. É a imagem que explica a cena.
7. Parede: puxar o amarelo de volta (está laranja) e igualar com o da casa. Granulado pela metade em área lisa. Marca de rolo e de pincel visível no sol raspante.

**Cena 3.** A casa amarela estava cortada e o asfalto dominava, todo na sombra azul.
1. Câmera nova no `movimento_pintura.py`: a casa amarela fica inteira. Sol em 21 graus. Régua: TUDO OK.
2. Fim de tarde de verdade: fachadas acesas de dourado e asfalto em faixas de sol e de sombra comprida de árvore. Hoje parece manhã nublada.
3. Grama mais clara, no verde da prova de referência.
4. As entradas de carro da direita avançam para dentro do asfalto. Terminar no meio-fio.
5. Nada de poste atravessando copa de árvore. As trincas do asfalto podem ficar pela metade.
6. Vizinhas com cores mais diferentes entre si: sálvia, creme, azul, tijolo. Hoje parecem todas cinza.

**Cena 1.** A gota lembra gema de ovo.
1. Forma de gota: barriga embaixo e rabicho fino em cima, ainda se recolhendo no quadro 12.
2. Reflexo com desenho: casa e horizonte curvados, nítidos, e um brilho pequeno e forte. Hoje são duas faixas lisas.
3. A casa atrás precisa parecer velha mesmo desfocada: placas de tinta caída maiores e com mais contraste na fachada.

**Cena 2.** Está boa. Falta só a beira molhada: cordão de tinta com brilho e sombra fina na divisa da parede, e as lascas soltando na frente dela. Mais tinta descascada na parte velha, que aparece pouco.

**Cena 5.** O aviso "Concept film. Fictional company." sobe para y = 250 e só entra junto com o telefone.
