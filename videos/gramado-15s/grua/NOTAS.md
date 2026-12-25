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
- A parede da casa fica quase branca no sol. No final eu baixaria um ponto.
- Na cena 1 o vento é discreto demais. Quem segura a cena é a troca de foco.
