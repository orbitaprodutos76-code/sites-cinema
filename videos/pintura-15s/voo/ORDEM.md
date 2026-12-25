# Pintura 15 s, "o voo": rascunho em movimento

**Para que serve:** o dono do projeto vai julgar só a câmera e a emoção. Pode ser feio e com ruído. Não é a etapa das imagens bonitas nem o final.

**O que ele pediu, nas palavras dele:** a sombra "dá pra trabalhar, porém isso não pode ser o maior destaque; o foco tem que ser os efeitos de câmera e qualidade cinematográfica". Sobre o tempo de sombra: "uns 3s só".

Tudo está calculado em `movimento_voo.py` (câmera, foco, cor, luz, fita, tempos, textos). `regua_voo.py` dá TUDO OK. Não mude a câmera; se algo atravessar a lente, me diga o quadro.

## As cenas (um plano só, sem corte)
| Quadros | Câmera | O que se vê |
|---|---|---|
| 0 a 46 | colada na madeira, desliza do aviso de porta até o batente | aviso pendurado na maçaneta com o nome (em cores), marcas 3 e 4, sombra do menino pequeno. Mundo velho e sem cor |
| 46 a 98 | recuo rápido até o jardim | a casa inteira, descascada. A cor nasce no aviso |
| 98 a 196 | meia volta pela esquerda | a tinta toma a casa: **é o momento caprichado** |
| 196 a 244 | rente à parede e por dentro da varanda, câmera lenta | a frente da tinta cruza a lente perto do 210, lascas voando devagar; depois a fita azul solta do batente |
| 244 a 298 | sobe sobre o jardim, acelerando | a rua ganha cor, fim de tarde |
| 298 a 334 | mergulha até o batente e freia macio | |
| 334 a 380 | quase parada | sombra do menino maior e da mãe medindo; marcas 3 a 7 |
| 380 a 450 | recuo lento até parar | casa pronta; nome no céu, telefone e "Free estimate" no gramado |

## O que adaptar na cena que já existe (bairro.py, onda.py, sequencia.py)
Faça numa pasta nova, `videos/pintura-15s/voo/`, sem editar os arquivos antigos.
1. Trocar `camera`, `raio`, `largura`, `luz` e `P0` pelos de `movimento_voo.py`. Sem gota, sem impacto, sem mancha amarela na telha.
2. A onda usa a distância de `cor()`: igual à antiga, mais `1.95*(y - 5.5)` para y maior que 5,5, no nó ONDA e nas lascas. O canto esquerdo da casa é o último a pintar.
3. Janela do meio (y de -1 a 1): tirar as venezianas dela. É nessa parede livre que a sombra cai.
4. Batente da direita da porta (y 1,63 a 1,75): faixa antiga de 8 cm com as marcas (`../sombra/marcas.png`, só até o 4 no começo). Fita azul por cima dela do quadro 46 até soltar; pode ser uma tira reta subindo com `descola(f)`, sem simulação.
5. Aviso de porta (`PLACA`): retângulo branco com o alto amarelo e o nome. Fica fora do preto e branco. No rascunho o nome pode ser textura.
6. Sombras: os recortes de `sombras.json`, como em `../sombra/cena_sombra.py`. Menino pequeno: escala 1,02/1,22. Aparecem nos quadros de `SOMBRA1` e `SOMBRA2`, com entrada e saída de 6 quadros. A varanda tem telhado: se ele tapar o sol, use um sol só para essa cena ou escureça a sombra na montagem. O importante é ela ser lida.
7. Textos do fim na montagem, presos na tela, legíveis desde o primeiro quadro (branco com sombra leve atrás, se o azul sumir no telhado).

## Render do rascunho
- 360x640, 450 quadros, poucas amostras com redutor de ruído. Grama e plantas podem ser mais ralas.
- Antes, 15 quadros soltos (0, 24, 44, 70, 97, 132, 171, 200, 212, 232, 262, 292, 326, 360, 440). Olhe um por um e corrija o que estiver quebrado.
- Se a conta passar de 1h30, faça um quadro sim, um não, e entregue em 15 quadros por segundo.
- Entregar em `videos/pintura-15s/voo/`: `rascunho_360.mp4`, `folha.jpg` (2 quadros por segundo) e `NOTAS.md` com o tempo por quadro medido e o que ficou feio.
