# Jardim, câmera nova: notas

## O que entendi do roteiro, em 5 linhas
1. Um plano só, sem corte: a câmera nasce no chão, atrás de uma folha seca, e o foco passa dela para a casa.
2. Ela avança reto. SAME / HOUSE. sobe de dentro da palha e fica inteiro na tela.
3. O cortador entra pela esquerda, a câmera desce e anda ao lado dele. As letras tombam e viram palha.
4. No centro do quadro o mundo cai a 25%: o verde nasce no cortador, o céu abre em azul, NEW / LAWN. sobe no gramado listrado.
5. A câmera sobe como grua, num gesto só, até o nome cortado na grama. Para em 13,0 s, com o telefone embaixo.

## O que está aqui
- `folha.jpg`: 30 quadros, 2 por segundo. `previa_360.mp4`: 450 quadros, 15 s, sem som.
- `nome_comprido_440.jpg`: TALLOWBRIDGE & SONS, em duas linhas, dentro da margem.
- Nome, logo e telefone saem de `../props.json`. Trocar o cliente refaz só do quadro 373 em diante.

## Conferência (`confere_grua.py`, medida nos pixels de cada quadro)
- Texto fora da margem de 8%: nenhum. Menor folga: 10,8%, no quadro 204, com as letras já caindo.
- Tranco entre quadros vizinhos: nenhum. Da parada (390) em diante só o vento mexe.
- SAME HOUSE. inteiro do 90 ao 178: 3 s. NEW LAWN. inteiro e livre do cortador do 289 ao 326: 1,2 s, no limite do pedido.

## O que mudei no movimento (régua rodada de novo, passa em tudo)
- Cena 2: a câmera sobe um pouco mais (1,95 m em vez de 1,65) e termina de subir no 130. Assim SAME sai da frente da parede da casa mais cedo.
- Cena 4: a onda verde anda mais devagar, para se ver atravessando o gramado.
- `FOLHA` está medida a partir do eixo da câmera (y = 2,4). Lida ao pé da letra, ficava fora do quadro.

## Os dois acertos pedidos depois da folha: entraram
- Cortador limpo: o que voa não passa por cima do corpo da máquina. Continua atrás dele e perto da lente.
- Nome: grama aparada, com fio, risco do aparador, rebaixo e sombra da beirada. Sem brilho e sem volume de balão.

## Autocrítica
- Com poucas amostras, a grama de longe ferve um pouco. É da prévia, some no final.
- As letras quebram mais do que caem: tombam uns 25 graus e já viram palha. Lê bem, mas não é um tombo inteiro.
- O nome é cortado em meio segundo. É rápido; não dá para alongar sem ele nascer fora da margem.
- A parede da casa fica quase branca no sol. Fica assim: foi o que ele aprovou.
- Na cena 1 o vento é discreto demais. Quem segura a cena é a troca de foco.

# Final em 1080: quatro máquinas

O dono do projeto aprovou a prévia em 25/12, 22:37 UTC. O final é a prévia em alta: câmera, tempo, cor e textos iguais.

## Como rodar (máquina vazia, Ubuntu, 4 núcleos, 16 GB)
1. Baixar o ramo `claude/ecstatic-cray-b845mc` e entrar em `videos/gramado-15s/grua`.
2. `bash prepara.sh` (1 min 30 no teste).
3. `bash final.sh 2` (ou 3, ou 4). Se cair, rodar a mesma linha: ele lê o ramo e continua do bloco que falta.
4. Com as quatro prontas: `bash junta_final.sh`. Ele acusa quadro faltando ou repetido e procura emenda visível.

A cada 10 quadros sai um bloco de vídeo e vai para o ramo da parte. O máximo que uma queda leva é um bloco.
Os ramos estão em `partes.sh`. A parte 1 vai para `claude/ecstatic-cray-b845mc`, o único ramo em que esta sessão pode escrever. Sessão com a mesma trava usa, por exemplo, `RAMO2=meu/ramo bash final.sh 2`, e o mesmo `RAMO2` na hora de juntar.

## Tempo medido em 1080, 32 amostras, um quadro por vez
| Quadro | Camada | Tempo |
|---|---|---|
| 60 | seco | 123 s |
| 180 | seco | 136 s |
| 264 | seco e verde | 146 s + 155 s |
| 350 | verde | 185 s |
| montagem | qualquer | 6,5 s |

## Total estimado por parte
Do 0 ao 59 e do 373 ao 390 há mais amostras. O custo deles vem da proporção medida na prévia, não de medida em 1080.

| Parte | Quadros | Conta | Total |
|---|---|---|---|
| 1 | 0 a 119, só seco | 60 x 170 s + 60 x 125 s | 5,1 h |
| 2 | 120 a 239, só seco | 120 x 137 s | 4,8 h |
| 3 | 240 a 309, seco até 289 e verde | 50 x 146 s + 50 x 158 s + 20 x 170 s | 5,3 h |
| 4 | 310 a 390 verde, e o fecho parado | 63 x 183 s + 17 x 315 s + 12 min | 5,1 h |

Mudei os cortes sugeridos: a parte 4 passaria de 6 h.

## Por que a emenda não aparece
- Semente do ruído e do grão saem do número do quadro.
- Quadros 111, 205, 222 e 290 feitos sozinhos, contra os mesmos feitos em sequência: iguais até 205; em 222 e 290, 0,0001 de diferença média, invisível.
- Os dois céus, gerados numa instalação nova, saíram idênticos byte a byte.
- Ciclo completo testado em baixa com quatro partes: nenhuma emenda.

## Ficou como ele aprovou, mas anoto
- Em alta, ao pé da varanda (por volta do quadro 350), há uma faixa curta de chão verde sem fio de grama. Não mexi.

## Final em alta (pronto)
`gramado_15s_1080.mp4`: 1080x1920, 450 quadros, 30 por segundo, 15 s, sem som. As quatro partes foram feitas nesta máquina e unidas por `junta_final.sh`.
- Emendas: 40 juntas conferidas, nenhuma visível. Tranco entre quadros vizinhos: nenhum em 450.
- Contra a prévia aprovada, quadro a quadro: diferença média de 3 em 255, maior de 4,4 no quadro 325. Mesma câmera, mesmos tempos, mesmos textos.
- Essa diferença é do render, não do arquivo: em alta a grama tem mais fios e mais sombra entre eles, e fica cerca de 1% mais escura.
- Tempo medido por quadro: 120 a 190 s, 330 a 360 s na virada (240 a 289, duas camadas), 390 a 470 s no nome aparado (380 a 390).
