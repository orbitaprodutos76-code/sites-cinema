# 09. Prompts

Copiados inteiros dos arquivos do PC. Só foram trocados nome de cliente, telefone, preço e link particular, sempre entre colchetes. Os títulos dizem o que deu certo e o que não deu. As ordens do senhor, palavra por palavra, ficam no arquivo 08.

## Índice (linha onde cada um começa)

1. **Jardim: câmera nova (APROVADO, virou o final)**: linha 24, 33 linhas
2. **Pintura: o voo (rascunho entregue, câmera ainda sem ok)**: linha 65, 35 linhas
3. **Pintura: imagem de teste da sombra (aceita)**: linha 108, 10 linhas
4. **Jardim: primeiro prompt (imagens aprovadas, prévia reprovada por câmera parada)**: linha 126, 210 linhas
5. **Pintura: primeiro prompt (imagens aprovadas, final de parede amarela reprovado)**: linha 344, 225 linhas
6. **O Mundo se Dobra (storyboard aprovado, nunca animado)**: linha 577, 141 linhas
7. **O Espelho, 20 s (final entregue)**: linha 726, 204 linhas
8. **O Espelho, 16 s (qualidade aprovada, faltavam cenas)**: linha 938, 286 linhas
9. **O Brinde (final em 1080 feito)**: linha 1232, 190 linhas
10. **A Lista que Vira Loja, eletricista (entregue)**: linha 1430, 169 linhas
11. **Dois Enfeites (na gaveta, NUNCA produzido)**: linha 1607, 224 linhas
12. **O Trilho, vinheta de logo (prompt pronto)**: linha 1839, 54 linhas
13. **Site modelo de guincho premium**: linha 1901, 117 linhas
14. **Site próprio, versão 2**: linha 2026, 41 linhas
15. **Skill diretor-de-motion, texto inteiro**: linha 2075, 46 linhas


<!-- PROMPT 1 -->
# PROMPT 1: Jardim: câmera nova (APROVADO, virou o final)

Origem no PC: `cinematic-factory/clientes/2026-12-modelo-gramado-15s/v4-grua/ORDEM.md`

# JARDIM 15 s: câmera nova, prévia em baixa

Roteiro escrito pelo dono do projeto em 25/12. Substitui tudo o que veio antes. Ficam a casa, a grama, o cortador, as cores e a ideia. Mudam só a câmera, o tempo e o enquadramento dos textos. Não há gota, cachorro, balanço nem bairro aéreo antigo.

`movimento_grua.py` manda em todo número: câmera, foco, tempo do mundo, cortador, virada, letras, nome. Importar, nunca copiar à mão. Já foi medido: nenhum texto passa da margem.

| Cena | Quadros | O que se vê |
|---|---|---|
| 1 Rack focus | 0 a 59 | Câmera parada a 20 cm do chão. Uma folha de grama seca nítida em `FOLHA`, casa bem desfocada. O foco passa da folha para a casa do 24 ao 54. Céu cinza, cor fria, vento leve |
| 2 Dolly in | 60 a 149 | Avança em linha reta para a porta. SAME / HOUSE. sobe de dentro da grama seca, em palha, duas linhas empilhadas. Inteiro do 84 ao 150 |
| 3 Tracking baixo | 150 a 239 | O cortador entra pela esquerda. A câmera desce a 38 cm e anda ao lado, na mesma velocidade. As duas linhas caem juntas, letra por letra (`cai(y)`). Grama cortada passa perto da lente |
| 4 Speed ramp | 240 a 314 | O mundo cai para 25% (`tau`, `velocidade`). O verde nasce no cortador e abre para os lados, o céu abre da esquerda para a direita. O tempo volta ao normal e NEW / LAWN. sobe em folhagem no gramado listrado, atrás do cortador. Limpo do 289 ao 326 |
| 5 Crane up | 315 a 449 | A grua sobe num gesto só, inclinando até ver o gramado de cima. NEW LAWN. se recolhe na grama antes de sair do quadro. O nome é cortado na grama do 373 ao 389, dentro de `CAIXA`. Tudo para no 390 e fica parado, com o telefone embaixo |

## Regras
- **Um plano só.** Sem corte, sem tremor, sem tombo, sem borrão de transição. Tombo sempre zero.
- **Desfoque de movimento** leve e só no cortador (roda, lâmina, corpo) e na grama que voa. A câmera não borra o cenário.
- **Grama que voa, poeira e vento andam em `tau(f)`**, não em `f`. Na câmera lenta dá para ver cada fio no ar. É o momento principal do filme: caprichar aqui.
- **Virada:** a mistura entre seco e verde é por touceira, com a posição da touceira, como no filme anterior. Nada de cortina reta.
- **Nome cortado na grama:** não é flor branca. É o desenho do nome em grama baixa e clara, com borda alta e escura fazendo sombra, bem contrastado visto de cima. Tem que ler numa miniatura de 135x240.
- **Textos com margem de 8%** de cada lado, em todo quadro. Letra que já caiu não conta.
- **Mato na frente do texto:** baixo o bastante para não tampar a linha de baixo.
- **Variáveis do cliente:** `props.json` (nome, logo, telefone). Nome comprido quebra em duas linhas ou diminui (`linhas_nome`). O nome só entra depois do quadro 373: trocar de cliente refaz só esse trecho.
- "Concept film. Fictional company." pequeno e legível, só no fechamento.

## Entregar agora, nesta ordem, com push a cada passo
1. **Folha de quadros:** 30 quadros, de 15 em 15 (0, 15, 30 ... 435), a 360x640, com o tempo embaixo de cada um. Em `grua/folha.jpg`. Olhar um por um: texto cortado, texto tampado, mato na lente, casa fora do lugar. Corrigir antes de seguir.
2. **Prova do nome comprido:** quadro 440 com TALLOWBRIDGE & SONS.
3. **Prévia muda dos 450 quadros**, 360x640, poucas amostras com redutor de ruído, em `grua/previa_360.mp4`. Usar toda economia que não mude movimento: do 390 em diante é uma foto só com vento leve.
4. `grua/NOTAS.md`: tempo gasto, tempo medido do final em 1080 e autocrítica honesta.

**Não renderizar em alta.** Isso só depois da aprovação dele. Nenhum áudio, nada baixado, nenhum PR, nada de dado de cliente real.
Se algum número do movimento ficar feio na imagem, pode ajustar, desde que rode a régua de novo e escreva o que mudou.

---

<!-- PROMPT 2 -->
# PROMPT 2: Pintura: o voo (rascunho entregue, câmera ainda sem ok)

Origem no PC: `cinematic-factory/clientes/2026-12-modelo-pintura-15s/v5-voo/ORDEM.md`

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

---

<!-- PROMPT 3 -->
# PROMPT 3: Pintura: imagem de teste da sombra (aceita)

Origem no PC: `cinematic-factory/clientes/2026-12-modelo-pintura-15s/v4-sombra/LEIA.md`

# Imagem de teste: a sombra no batente

Uma imagem parada, só para julgar se a sombra parece de gente. O menino está de costas para o batente; a mãe mede com a mão.

1. `python cena_sombra.py 360 32` (prova rápida). Conferir: a sombra do menino encosta no batente e o alto da cabeça bate na marca 7; a mão da mãe fica em cima da cabeça; dá para ler 3 a 7; a sombra não está preta nem apagada.
2. Se algo quebrar ou ficar feio (cor, luz, contraste, serrilhado), acertar em `cena_sombra.py`. Não redesenhar as pessoas.
3. `python cena_sombra.py 1080 64` e salvar `sombra_1080.jpg` nesta pasta.

O que precisa aparecer: parede amarela nova com sol de fim de tarde, batente branco recém-pintado, faixa antiga creme com as marcas a lápis intactas, sombra com beira macia.
Não é para animar nada nem mexer no jardim.

---

<!-- PROMPT 4 -->
# PROMPT 4: Jardim: primeiro prompt (imagens aprovadas, prévia reprovada por câmera parada)

Origem no PC: `cinematic-factory/clientes/2026-12-modelo-gramado-15s/PROMPT.md`

# GRAMADO 15s: prompt de produção

Filme vertical para empresa de jardinagem nos EUA. 1080x1920, 30 fps, 450 quadros, 15 s, textos em inglês, sem voz.
Substitui a versão da dobra. Ficam a gota, o SAME HOUSE. e o final aéreo. Saem a dobra e o voo entre as cercas.

**Esta rodada entrega só imagens e tempos (seção 10). Nada de animação antes do ok do dono do projeto.**

## 0. A ideia em uma frase

A câmera não se mexe. Um cortador cruza o quintal três vezes, e atrás dele o quintal morto vira gramado novo enquanto o céu abre. É antes e depois, sem corte, com a mesma casa.

O que faz a pessoa parar: a borda exata entre o seco e o verde correndo atrás do cortador. Essa borda é o filme. Se faltar tempo, gaste nela.

## 1. Arquivos que mandam

Esta pasta é `videos/gramado-15s/`. As peças prontas estão em `videos/mundo-se-dobra/`.

| Arquivo | Papel |
|---|---|
| `referencia/movimento15.py` | Todo número de tempo, câmera, cortador, máscara, luz e letra. Importar. Nunca copiar número à mão |
| `referencia/regua15.py` | Confere os números. Última rodada: TUDO OK. Se mudar qualquer número, rodar de novo |
| `referencia/provas/planta15.jpg` | Enquadramento e posição de cada coisa nos quadros 120, 160, 200, 244 e 310 |
| `props.json` | Tudo o que muda de cliente para cliente |
| `../mundo-se-dobra/storyboard/provas/grama_540.jpg` | A referência de cor e de realismo da grama. O filme inteiro usa este verde |
| `../mundo-se-dobra/storyboard/q024.0_1080.jpg` | A gota aprovada. A cena 1 tem que parecer este quadro |
| `../mundo-se-dobra/storyboard/q420.0_1080.jpg` | A vista aérea aprovada |

Reaproveitar sem reescrever: `grama.py`, `casa.py`, `rua.py`, `ceu.py`, `gota.py`, `letras.py`, `nome.py`, `nucleo.py`, `pos.py`, e de `render.py` as funções `ajusta`, `passadas`, `tira_ruido` e `acaba`. Importar pela pasta. Não editar os arquivos da versão antiga: o que precisar mudar entra num `adapta.py` aqui.

**`adapta.py`, o que ele troca antes de montar a cena**
- `mv.camera = lambda f: movimento15.CAM` nas cenas 2 a 4.
- `mv.CASA_X = 34`, `mv.TEXTO_X = 12`, `letras.ALTURA = 1.12`, `letras.LARG_T = 7.7`.
- Chamar os módulos do mundo seco com `f = 60`: nesse quadro a página está deitada, então nada dobra.
- **Armadilha:** o jardim novo da versão antiga fica 60 cm abaixo da rua (`cena.CHAO`, `vivo.Z`, `nome.BASE` = -0.6). Nas cenas 2 a 4 os dois mundos têm que ficar na mesma altura: chão novo em z = -0.02. Se errar isso, a máscara mostra um degrau.
- Nas cenas 2 a 4, `ceu.SOL_LADO = 118` e `ceu.SOL_ALT = 15`. Na aérea, manter 35 e 18, como no quadro aprovado.

## 2. Mapa do filme

| Cena | Quadros | Segundos | O que acontece |
|---|---|---|---|
| 1 Gota | 0 a 59 | 0 a 2 | Gota pendurada na folha seca, casa de cabeça para baixo dentro dela. Solta no 27, bate no 56, respinga, corta no 60 |
| 2 Casa seca | 60 a 134 | 2 a 4,5 | Câmera parada, céu cinza, grama morta. SAME HOUSE. levanta do chão em palha, do 63 ao 84 |
| 3 Cortador | 135 a 269 | 4,5 a 9 | Três passadas: 135 a 176 no fundo, 178 a 222 em cima das letras, 224 a 262 perto da câmera. O céu abre junto |
| 4 Casa nova | 270 a 329 | 9 a 11 | Mesmo enquadramento, luz dourada. NEW LAWN. em folhagem levanta do 256 ao 282 e fica parado |
| 5 Nome | 330 a 449 | 11 a 15 | Aérea parada. O nome abre em flor branca letra por letra do 336 ao 378. Serviço, telefone e chamada entram do 366 ao 390. Tudo parado do 390 ao 449 |

## 3. O método: poucas fotos caras, muitas camadas baratas

A versão antiga custava cerca de 46 h porque cada quadro era uma foto completa. Aqui a câmera é parada, então o cenário é fotografado uma vez e o movimento vem de camadas.

**Regra de ouro:** toda mistura acontece em EXR de 16 bits, luz linear, antes do AgX. Cor, granulado e vinheta entram uma vez só, no fim, no quadro já montado.

### 3.1 As placas das cenas 2 a 4
Mesma câmera, mesma semente, filme transparente, 1080x1920, 128 amostras e redutor de ruído:

| Placa | Mundo | Luz |
|---|---|---|
| `A_cinza` | seco | nublado |
| `A_ouro` | seco | sol dourado |
| `B_cinza` | novo | nublado |
| `B_ouro` | novo | sol dourado |

Letras e cortador ficam fora das placas. Junto com `A_cinza` e `B_cinza`, gravar Position, Depth e uma AOV `classe`: 1 chão e grama, 2 casa, 3 canteiro, 4 árvore perto, 5 horizonte, 6 calçada e rua.

**A casa é a mesma nos dois mundos.** Usar `casa.monta('viva')` nas duas placas, com janela mais apagada no cinza. A frase é SAME HOUSE., e jardineiro não reforma casa. Quem muda é o quintal e a luz.

### 3.2 A conta de cada quadro
```
Lz   = luz(f)
A    = (1-Lz)*A_cinza + Lz*A_ouro          # certo porque a luz soma em linear
B    = (1-Lz)*B_cinza + Lz*B_ouro
M    = verde(f, x_A, y_A, ruido)           # x_A, y_A vêm da Position da placa A
chao = A*(1-M) + B*M
```
- Usar a posição da placa **A** faz cada touceira seca sumir inteira, na hora em que o cortador chega nela. É isso que tira a cara de cortina.
- `ruido` é um valor de -1 a 1 por touceira (célula de 12 cm), não por pixel. Mais um tremor fino de 2 cm na borda.
- **A borda tem espessura.** Nos 4 quadros da virada, a grama nova entra com 85% do brilho e sobe. Uma linha de sombra de 3 cm acompanha a borda, do lado seco.
- Classe 2 e 6: só a luz muda. Classe 3: `hora_verde(x, y) + 9*z`, cresce de baixo para cima. Classe 4: folhas entram por galho, do 150 ao 240. Classe 5: do 140 ao 200.

### 3.3 O céu
É camada separada, atrás das placas. Dois céus de 2200 px de largura: cinza e dourado. Deslocar por `nuvem(f)`. A abertura não é um esmaecer: buracos crescem no cinza, da esquerda, onde está o sol, com máscara de ruído e `luz(f)` como limite. A cena 3 é uma câmera acelerada, com nuvem correndo.
Duas sombras de nuvem largas e suaves cruzam o gramado na cena 3, na mesma direção das nuvens, com no máximo 18% de escuro.

### 3.4 O que impede a foto de parecer foto
- **Vento:** deslocar pixels das classes 1, 3 e 4 com ruído que anda. Até 3 px perto da câmera, 0,5 px no fundo, mais na ponta do que no pé. O mato seco balança mais do que a grama cortada.
- Seis a dez folhas secas em 3D cruzam o quadro nas cenas 2 e 3. Na 4, pólen fino contra a luz.
- Granulado novo a cada quadro.

## 4. Cena 1: a gota

Tem que parecer o quadro 24 aprovado. Para custar pouco:
1. Da cena antiga `monta(24)`, fotografar uma vez uma panorâmica de 4096x2048 no lugar da gota e o fundo desfocado do quadro.
2. A cena animada tem só folha, gota e respingo. A panorâmica é a luz e o que a gota refrata. O fundo é a foto desfocada.

Tempo: 0 a 26 a gota incha e treme, com a folha cedendo 2 graus. 27 solta, o pescoço rompe e a folha volta como mola. 28 a 55 queda em câmera lenta, com a câmera descendo junto. A gota fica no terço do meio e oscila entre achatada e comprida, perdendo força. O fundo sobe borrado. 56 toca terra rachada. 57 a 59 coroa baixa, 20 a 30 gotículas e um anel de poeira que enche o quadro. Corte seco no 60, com tremida de 6 quadros em 2D, de no máximo 8 px, como impacto.

## 5. Cenas 2 e 4: as letras

**SAME HOUSE.** é palha em bloco, com terra e raiz na lateral, como em `letras.py`. No quadro antigo a palha sumia na cor do mato. Agora ela é mais clara que o chão, com terra escura e úmida no buraco de onde saiu. Meta: a luz da face tem pelo menos 1,6 vez a luz do chão atrás dela.
Renderizar só a faixa das letras (borda de recorte), com o chão em `shadow catcher` e 1 m de grama em volta como `holdout`, para as lâminas da frente cobrirem o pé da letra.

**A quebra (cena 3).** Cada letra começa em `desfaz(y)`, na ordem de leitura. Não é explosão nem dissolver:
- A letra vira de 2.500 a 4.000 fios de palha de 6 a 14 cm, mais torrões. O lado que o cortador toca vai primeiro, e a quebra atravessa a letra em 7 quadros.
- Cada fio sai na direção do cortador e para cima, de 2 a 5 m/s, com giro, arrasto do ar e gravidade. A maior parte cai em até 24 quadros e some na grama nova. Uns 5% passam perto da lente, desfocados.
- A luz é a de `luz(f)` naquele quadro.

**NEW LAWN.** é folhagem de buxo, com poucas flores brancas. No quadro antigo a frente ficou quase preta. Agora o sol vem da esquerda e um pouco de trás da câmera e bate na face. Meta: a frente lê como verde vivo numa miniatura de 135x240.

## 6. O cortador

É a peça nova e o maior risco de parecer brinquedo. Modelar um cortador profissional de empurrar, 2,0 m de comprimento, 1,3 m de largura e 1,1 m de altura:
- Prato de corte em chapa vermelho-escura, borda dobrada, canto arredondado, 3 polias sob tampa, saída lateral de borracha preta.
- Motor preto com aletas, filtro redondo, escapamento, tampa do tanque e cabo de vela.
- Duas rodas traseiras de 40 cm com desenho de trator. Duas rodinhas giratórias na frente, com garfo.
- Guidão duplo de tubo, manetes, cabos com folga e painel pequeno.
- Desgaste: grama grudada no prato, poeira, risco no canto e metal gasto na borda. Bisel em toda aresta.
- Sem marca, sem logotipo e sem a dupla verde com amarelo.

**Ele anda sozinho, sem pessoa.** Gente feita em código ficaria falsa. O filme já tem letra de palha que levanta do chão, então o cortador é parte da mesma mágica.

Movimento: posição de `cortador(f)`. Tremor de motor de 4 mm, salto de 1 a 2 cm no terreno, rodas girando na conta certa da distância, cabos balançando com 2 quadros de atraso. Jato de grama pela saída lateral, 400 lâminas por quadro com queda real, e poeira baixa enquanto o chão é seco. Borrão de 180 graus.

Renderizar só a janela em volta dele, com sombra no chão (`shadow catcher`). Na passada 2, letras e cortador vão na mesma cena, para um tapar o outro certo.

## 7. O gramado novo

- O verde, o corte de 4,6 cm e o realismo são os da prova `grama_540.jpg`. A cor mediana do gramado iluminado fica a no máximo 8 de distância (Delta E 2000) da prova. O verde-limão já foi recusado.
- Listras em xadrez, como campo de beisebol: faixas de 1,3 m cruzadas. Listra é inclinação de lâmina, nunca duas tintas.
- Perto da câmera, lâmina de verdade, folha caída e uma ou outra falha. Longe, sem repetição visível de placa.
- Canteiros ao pé da casa com hortênsias brancas e arbustos baixos.

## 8. Cena 5: a parte que troca de cliente

Câmera `FINAL` de `movimento.py`, parada de verdade. Três peças:

| Peça | Conteúdo | Quando renderiza |
|---|---|---|
| `fundo_aereo.exr` | Bairro, casa, canteiro com cerca viva em volta e sem nome. Sem poste nem fio na frente do nome e do telefone | Uma vez |
| `nome_folha.exr` e `nome_flor.exr` | O nome em cerca viva, sem flor e com flor. Fundo transparente e sombra própria | Uma vez por cliente |
| Texto | Logo, serviço, telefone e chamada | Na montagem, em 2D |

- **Qualquer nome.** `nome.glifo` só tem cinco letras. Montar as letras pelos contornos da fonte (`letras.contornos`, ArchivoCond-Black), com A a Z, números, `&`, `'`, `.` e `-`.
- **Encaixe automático** dentro de `CANTEIRO` (77,1 x 22 m). Até 8 letras, uma linha. Acima disso, testar uma e duas linhas e ficar com a que der a letra mais alta. Quebrar só em espaço ou antes do `&`. Mínimo na tela: letra com 90 px e traço com 14 px. Se não couber, o programa avisa e pede um nome curto. Nunca espremer a letra.
- **O florescer é 2D.** Gravar com `nome_flor` o número de cada flor (Position arredondada serve). Cada flor abre em 4 quadros, de 0 a 100% do tamanho em volta do próprio centro, começando em `flor(i, n)`, com atraso por ruído dentro da letra.
- Trocar cliente é trocar `props.json` e rodar um comando: `python cliente.py props.json`. Meta: até 20 minutos de máquina.
- **Logo:** campo opcional. Se vier PNG transparente, entra no lugar da linha de serviço, com até 110 px de altura, e o serviço desce para a linha da chamada.
- Textos como em `cena.contato`: Montserrat, branco quente, sobre o asfalto escuro. O aviso "Concept film. Fictional company." desce para y = 236, fora da área que os aplicativos cobrem.

Testes: nome curto `VELDA` e nome comprido `TALLOWBRIDGE & SONS`. Os dois são inventados.

A vista aérea aprovada tem um ponto fraco: as árvores lembram brócolis. Dar copa irregular, buracos de luz entre os galhos e três portes diferentes.

## 9. Acabamento

AgX, contraste médio alto. Cinza frio no começo, dourado limpo no fim, sem lavar tudo de laranja: sombra continua azulada. Brilho leve só no sol e na janela. Vinheta fraca. Nada de texto fora do inglês, marca real ou pessoa.
O som fica para depois da aprovação, com gravações reais. Não criar som por código.

## 10. O que entregar agora, e nada além

1. Montar tudo em 540x960 e corrigir pelas imagens.
2. Fotografar as placas em 1080x1920.
3. Salvar em `videos/gramado-15s/storyboard/`:

| Imagem | Mostra |
|---|---|
| `q120` | Cena 2, enquadramento novo |
| `q160`, `q200`, `q244` | Cena 3: passada do fundo, letras quebrando, passada de perto |
| `q310` | Cena 4 |
| `q440_curto`, `q440_comprido` | Cena 5 com os dois nomes |
| `final_q200_1080` | **Um quadro final em 1080x1920**, na qualidade do vídeo. É o mais difícil do filme |
| `folha.jpg` | Todas numeradas, com a gota aprovada no começo |

4. `TEMPOS.md`, medido e não chutado. Para cada camada: segundos por quadro x número de quadros. Medir pelo menos um quadro de cada: gota, letras subindo, letras quebrando, cortador nas três passadas, NEW LAWN., montagem. Fechar com o total do vídeo inteiro em 1080p e o custo por cliente novo.
5. `AUTOCRITICA.md`, curta: o que ainda está fraco em cada imagem, sem nota.
6. Commit e push a cada peça pronta. A máquina pode sumir. Depois, **parar e esperar o ok**.

**Orçamento de máquina previsto para o vídeo inteiro**, a confirmar com a medição:

| Peça | Conta | Previsão |
|---|---|---|
| 4 placas | 4 x 8 min | 35 min |
| Gota | 60 quadros x 30 s | 30 min |
| Letras de palha, subir e quebrar | 77 quadros x 30 s | 40 min |
| Cortador | 126 quadros, de 7 a 45 s | 45 min |
| NEW LAWN. | 30 quadros x 30 s | 15 min |
| Aérea e nome | 12 min + 5 min | 20 min |
| Montagem | 450 quadros x 2 s | 15 min |
| **Total** | | **cerca de 3h30** |

Se a medição passar de 6 h, dizer qual camada estourou e propor o corte antes de seguir.

## 11. Conferência antes de mostrar

Olhar cada imagem em tamanho cheio e em 135x240.
1. A borda do cortador parece grama sendo cortada, ou uma cortina passando? Cortina é reprovada.
2. O cortador parece máquina de verdade, com peso e sombra encostada no chão?
3. SAME HOUSE. e NEW LAWN. leem na miniatura?
4. Diferença entre as placas A e B nas classes 2 e 6, na mesma luz: menos de 1%. Mais que isso, a casa vai pular.
5. O verde bate com a prova?
6. Algum degrau, linha reta, repetição de placa ou lâmina flutuando na virada?
7. O nome comprido lê tão bem quanto o curto?

## 12. Economia

- Trabalhar em 540 até a imagem estar certa. 1080 só para as placas e o quadro final.
- Um arquivo de cena salvo por mundo. Não remontar grama a cada teste.
- Renderizar por recorte sempre que a camada ocupar menos de metade da tela.
- Cache de tudo em `cache/`, fora do git. No git: código, JPG e MD.
- No máximo 4 voltas de correção por imagem. Se não resolver, anotar na autocrítica e seguir.
- Repositório público: nada de cliente real, preço, número de telefone real ou nome de concorrente.

---

<!-- PROMPT 5 -->
# PROMPT 5: Pintura: primeiro prompt (imagens aprovadas, final de parede amarela reprovado)

Origem no PC: `cinematic-factory/clientes/2026-12-modelo-pintura-15s/PROMPT.md`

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

---

<!-- PROMPT 6 -->
# PROMPT 6: O Mundo se Dobra (storyboard aprovado, nunca animado)

Origem no PC: `cinematic-factory/clientes/2026-12-modelo-mundo-se-dobra/_publico/PROMPT.md`

# PROMPT DE DIRETOR: "O MUNDO SE DOBRA"
Filme-modelo de jardinagem. **1080x1920 · 24 fps · 432 quadros = 18 s · textos em inglês · sem locução · marca inventada VELDA.**
Executor: Claude na nuvem (Linux, 4 vCPU, 16 GB, sem GPU). Motor: **Blender como módulo Python (`bpy`), Cycles em CPU.**

## 0. MISSÃO
**Objetivo:** 18 segundos que façam o espectador pensar "UAU, como fizeram isso?".
**Régua:** comercial de TV. Nada de cara de IA, joguinho, objeto 3D girando, letra genérica flutuando, halo em tudo, simetria ou superfície perfeita.
**História em uma linha:** uma gota cai num quintal morto → o quintal inteiro se levanta como uma onda e passa por cima de nós → debaixo dele estava o jardim perfeito → voamos entre paredes verdes → as paredes eram o nome da empresa.
**A lógica visual é uma só: livro pop-up feito de terra de verdade.** Página que vira, letras que levantam da grama, paredes que sobem do chão, flores que abrem. Tudo tem peso, espessura, raiz e sombra.

**PARADA OBRIGATÓRIA: entregar o storyboard (seção 8) e parar. Nenhum quadro de animação antes do ok do dono.**

## 1. O QUE JÁ ESTÁ PRONTO (em `referencia/`; usar, não reinventar)
| Arquivo | O que é |
|---|---|
| `movimento.py` | TODO o movimento e a planta do filme, em função pura do quadro. `camera(f)` → x, y, z, rumo, inclinação, tombo, lente. `frente(f)` e `pagina(s,f,alt)` → a dobra. `texto_velho`, `texto_novo`, `cresce`, `floresce` → o que levanta, deita e abre. `LETRAS`, `uv`, `glifo` → planta das cercas |
| `regua.py` | Acusa tranco, batida na cerca, página atravessando a câmera, nome cortado. Está em **TUDO OK** |
| `animatico.py` | Desenha qualquer quadro em caixas cinza. É o gabarito de enquadramento |
| `provas/storyboard-gabarito.jpg`, `provas/animatico.jpg` | Os quadros já desenhados |

Metros. **x = frente, y = esquerda, z = cima.** Câmera de sensor 36 mm na vertical. Se um número parecer errado, anotar e avisar, não mudar em silêncio. Depois de qualquer mudança aprovada, `python regua.py` tem que voltar a TUDO OK.

## 2. MAPA DO FILME
| Quadros | Cena | O que acontece | Sensação |
|---|---|---|---|
| 0–47 | **A. Gota** | Macro, lente 90. Gota de 14 mm (`GOTA_X`, `GOTA_R`) treme na ponta de uma folha seca. Dentro dela, a casa e o quintal morto **de cabeça para baixo**. No 34 ela se solta, a câmera desce junto | Silêncio, suspense. O quadro 0 já tem que intrigar |
| 48–79 | **B. Impacto** | Bate no chão e abre uma rachadura em `PG0`. Um anel de vento corre pela grama até a casa. A câmera recua e abre de 90 para 18 mm. As letras **SAME HOUSE.** se levantam do gramado | O primeiro baque |
| 80–108 | **C1. A onda** | Lá no fundo, o chão começa a subir. A casa vai junto. A parede de terra vem na nossa direção | "Espera, o quê?" |
| 109–137 | **C2. O mundo por cima** | **Câmera lenta.** A casa passa pendurada de ponta-cabeça sobre a câmera, janela acesa, folhas e terra caindo. O céu some, escurece | O UAU número 1 |
| 138–165 | **C3. A cortina** | Dispara. A borda da página se solta e sobe como cortina, com raízes penduradas. Por baixo **explode a luz dourada** e aparece o jardim novo, com a mesma casa, agora viva | Alívio, beleza |
| 166–179 | **D. Pancada** | O mundo velho cai atrás de nós (fora de quadro): sombra passa, poeira e folhas vêm de trás. **NEW WORLD.** levanta da grama nova | O segundo baque |
| 180–317 | **E. Voo** | O sopro empurra a câmera. As paredes de cerca viva sobem do chão em onda enquanto entramos. 119 m rente ao chão, 38 a 100 km/h, curvas inclinadas, sol piscando entre as folhas | Velocidade |
| 318–369 | **F. Subida** | A câmera sobe de uma vez a 92 m. O topo das paredes **floresce em branco da esquerda para a direita** e o nome se escreve | O UAU número 2 |
| 370–431 | **G. Nome** | VELDA inteiro, casa acesa atrás, sombras compridas. Contato na rua embaixo. A câmera ainda chega 4% | Orgulho |

**Ritmo é lei: rápido → quase parado (109–137) → rápido.** Nada congela nunca: na câmera lenta, folhas, terra e luz continuam andando.

## 3. AMBIENTE E MÉTODO
1. `uv` com **Python 3.13** e `bpy==5.3.1` (PyPI, cerca de 428 MB). Se falhar, `bpy` 4.5 LTS com Python 3.11. `ffmpeg` pelo apt ou `imageio-ffmpeg`. Rede liberada: PyPI, npm, apt, GitHub e Google Fonts. **Poly Haven e ambientCG estão bloqueados.**
2. A API muda entre versões (tipos de céu, compositor, EEVEE). **Consultar os enums e o `dir()` da versão instalada antes de usar.** Não escrever de memória.
3. **Procedural primeiro.** Textura externa só CC0, com origem e licença em `LICENCAS.txt`. Não usar nada de licença duvidosa, nenhuma marca, nenhuma pessoa.
4. Arquitetura: `cena.py` monta tudo do zero em função de `props.json`; `render.py --quadros 24,76 --largura 540 --amostras 64` fotografa qualquer quadro. **Nada de `.blend` editado à mão.** Trocar de cliente = mudar `props.json`.
5. **Dobra em Geometry Nodes, não em Python por quadro.** `frente(f)` vira uma propriedade com um keyframe linear por quadro; os nós fazem só a conta de `pagina()`: `d = s − c`; se `d ≤ 0`, plano; se `d < πR`, `x = c + R·sen(d/R)`, `z = R(1 − cos(d/R))`, giro `d/R`; senão `x = c − (d − πR)`, `z = 2R`, giro π. A mesma conta posiciona **e gira** as touceiras. Assim o borrão de movimento sai certo. Casa e letras são rígidas: um giro só, no próprio `s`.
   - Conferir em 5 pontos que os nós dão o mesmo resultado de `pagina()`, erro abaixo de 1 cm.
6. Borrão de movimento: obturador 0,5. Se o borrão nativo falhar nas instâncias, somar 5 subquadros com 1/5 das amostras cada.
7. **Trabalho pesado em lotes retomáveis** de até 8 minutos, pulando quadro que já existe. A máquina da nuvem pausa e pode sumir: commit e push do código e das imagens a cada etapa.

## 4. CENÁRIO
**REVISÃO 2 DA DOBRA (vale sobre a versão anterior).** Na primeira prova do quadro 122, a casa parecia vista de cima, e não pendurada sobre nós: faltava referência de "em pé". Agora:
- Só **o terreno da casa** se levanta: uma fita de 34 m de largura (`MEIA_LARG = 17`), com a borda cortada visível dos dois lados (0,6 m de terra, raízes, pedras). O céu aparece à esquerda e à direita dela.
- Os **vizinhos não se mexem**: casas, postes, árvores e cercas ficam de pé, no chão, dos dois lados (casas em x = 69, y = ±36). Eles existem nos dois mundos.
- A câmera abre para 13,5 mm, desce um pouco, sai do centro e inclina 9 graus. Tudo já está em `camera(f)`.
- **Céu, sol e terrenos vizinhos trocam de morto para vivo no quadro 146**, quando a página cobre a tela inteira. A claridade sobre a página vai mudando de 140 a 147. Isto substitui a troca entre 128 e 142.
- Teste do quadro 122: em miniatura, quem nunca viu o filme tem que dizer "a casa está de cabeça para baixo". Se disser "foto aérea", refazer.
**A GRAMA É A PROVA DO FILME.** Tem que parecer foto de gramado de verdade, com cor de gramado de verdade.
- Verde natural de grama saudável: base mais escura e amarelada, ponta mais clara, cada lâmina com tom, brilho e curvatura próprios. Nem verde-limão de desenho, nem verde-plástico, nem tapete liso.
- Obrigatório: luz atravessando a lâmina, brilho seco na lateral, sombra de uma lâmina na outra, terra e palha aparecendo no fundo, algumas pontas secas, trevos e folhas soltas.
- O gramado morto também precisa ser bonito de olhar: feio na história, caprichado na imagem.
- **Prova zero, antes das outras três:** só um pedaço do gramado novo, câmera a 40 cm do chão, sol por trás. Comparar com o que a pessoa conhece de foto de gramado. Só seguir quando passar.
Escala real sempre. Só malha opaca, **sem folha com transparência** (é lento e dá cara de jogo). Tudo por instância, com semente fixa.

**Gramado morto (página).** Placas de 1 m² com cerca de 2.500 lâminas, 12 variações, giro e escala sorteados. Lâmina = fita curva de 4 segmentos, dobrada no meio, 5 a 14 cm, muitas quebradas e deitadas. Cor de palha a cinza-esverdeado, com falhas de terra nua, folhas secas e mato alto em tufos. **Só as placas a menos de 12 m da câmera em cada momento** usam a versão cheia; longe, versão de 400 lâminas.
**Corte da página.** Tem 0,6 m de espessura: grama, terra escura úmida, terra clara, pedras. Raízes finas penduradas de 10 a 50 cm. Cerca de 400 torrões caem da borda entre 138 e 165, com queda livre calculada.
**Gramado novo.** Mesmo sistema, 3 a 4 cm, denso, com faixas claras e escuras do cortador feitas pela **inclinação das lâminas**, não por pintura. Orvalho em 1 de cada 200 pontas perto da câmera.
**Casa (a mesma nas duas versões, mesma silhueta exata).** Subúrbio americano: térrea, 16 x 9 m, telhado de duas águas com cumeeira a 7 m, varanda na frente, tábuas horizontais, janelas com caixilho, chaminé, calhas, luz da porta.
- Morta: tinta descascando, veneziana torta, calha caída, **uma** janela acesa. Fundação de concreto de 1,5 m, que sai do chão com ela.
- Viva: pintura creme quente, porta azul-petróleo, canteiros, todas as janelas acesas.
- **Atenção:** quando ela passa por cima (109–137), o que a câmera vê é a **parede de trás e o telhado**. A parede de trás precisa ser tão bonita e reconhecível quanto a frente, com janela acesa.
**Letras de grama.** `SAME HOUSE.` e `NEW WORLD.` são blocos recortados do próprio gramado, 1,5 m de altura e 25 cm de espessura, dobradiça na base. Frente de grama, lateral de terra com raiz, buraco no chão do tamanho exato da letra. Fonte Archivo Black (OFL), contorno levemente irregular. As mortas são palha **clara** contra terra escura; as novas, verde vivo com florzinhas amarelas. As duas têm que ser lidas em miniatura.
**Cercas vivas (as letras gigantes).** Buxo de 4,2 m, planta em `LETRAS`, mais a cerca de contorno a `VAO` metros com entrada no vão E|L. Miolo escuro fechado, e na superfície painéis de 50 cm com 500 a 700 folhinhas de 12 a 18 mm, 16 variações, deslocados até 6 cm. Aresta levemente arredondada, galhos fora do lugar, alguns buracos onde o sol passa. Durante o voo ficam **verdes embaixo e em cima**: o segredo não pode vazar antes do 326.
**Flores do topo.** Hortênsia e rosa branca, painéis de 50 cm, 10 variações. Abrem por `floresce(f,u)`: escala de 0 a 1 com atraso sorteado de até 5 quadros por painel. Pétalas soltas caem e cruzam a lente entre 330 e 360. Só o nome tem branco; a cerca de contorno não.
**Rua e calçada** (de x = −30 a 4,8): concreto com junta, meio-fio, asfalto **molhado** com poças. Reflete o céu nas cenas C e D e vira fundo escuro para o contato na cena G.
**Entorno** (até 600 m): árvores em silhueta, telhados vizinhos simples, postes, névoa pelo passe de distância. **Nunca pode aparecer o fim do mundo** nos quadros 330 a 431.

## 5. LUZ, CÂMERA E COR
- **Mundo morto:** fim de tarde nublado, céu cinza-azulado frio, luz difusa fraca, sem sol. Única cor quente: a janela.
- **Durante a onda:** o céu vai sendo tapado de verdade. No 136 a cena está quase no escuro, com a janela acesa sobre a cabeça e o céu frio recortando as laterais. **O céu e o sol trocam no 146**, sem ninguém ver.
- **Mundo novo:** sol de fim de tarde a 12° de altura, à frente e à esquerda (35°), 3.200 K, tamanho angular 0,6°. Céu físico do Blender. Sombras longas para a direita. As folhas recebem luz por trás: transmissão ligada, verde-limão na borda.
- **Contraste entre os mundos é o filme.** Morto: baixa saturação, frio. Novo: quente na luz, sombra fria. Não é filtro laranja em tudo.
- Lente com caráter: foco raso só na gota (f/4) e nas letras; no voo tudo nítido com borrão de velocidade. Leve distorção de borda, vinheta discreta, grão fino. **Brilho só em sol, janela e reflexo molhado, nunca no quadro todo.**
- Cor em AgX, contraste médio-alto, preto de verdade em algum ponto de cada quadro.
- **Gota:** água com índice 1,333, achatada pela gravidade, com pescoço preso à folha. Pela física, a casa ocupa só um quarto da gota: usar uma cópia da casa 1,8 vez maior, **visível só para raios de transmissão**. A leitura da casa invertida é obrigatória.

## 6. TEXTO FINAL (cena G, na composição, sobre o asfalto escuro)
Entra do 384 ao 400, linha por linha, subindo 24 px com desaceleração longa. Montserrat, branco levemente quente, alinhado ao centro, sem sombra e sem brilho. Tudo entre y = 1270 e y = 1530.
1. `LAWN & GARDEN` · 52 px, espaçado
2. `(305) 555-0142` · 84 px, peso 800
3. `Free estimate` · 48 px
Discreto, no canto de cima: `Concept film. Fictional company.` · 26 px, 70% de opacidade. É a única exceção à regra de 48 px.
Nome, serviço, telefone e chamada vêm de `props.json`. O número usa a faixa 555-01xx, reservada para ficção.

## 7. RENDER
| Uso | Tamanho | Amostras |
|---|---|---|
| Prova | 540x960 | 64 + redutor de ruído |
| **Storyboard** | **1080x1920** | **256 + redutor, passes de cor e normal** |
| Prévia em movimento | 540x960 | 32 a 48 |
| Final | 1080x1920, ou 720x1280 ampliado se a conta não fechar | definir pelo teste |

- Rebatidas: 6 no total, 2 difusas, 4 de transmissão nas folhas, 8 só na gota. Curvas e malhas simples, sem volume.
- **Medir segundos por quadro nos quadros 122, 206 e 420** e informar: média x 432 = horas de final. É esse número que decide o tamanho do final, não um palpite.
- Se passar de 12 horas, cortar nesta ordem: amostras no voo (o borrão esconde) → 720p ampliado → densidade a mais de 40 m. **Nunca** cortar nos quadros 0–47, 109–150 e 370–431.
- Tremulação de folha entre quadros: testar 12 quadros seguidos (206–217) antes do final. Se piscar, subir amostras; não borrar.

## 8. ORDEM DE TRABALHO
**Etapa 1. A prova zero da grama (seção 4) e mais três provas em 540, nesta ordem.** São as que decidem se o filme existe:
- **122** (casa invertida sobre a cabeça) · **420** (o nome) · **24** (a gota).
- Autocrítica escrita em cada uma pela tabela abaixo. Refazer até passar. Se depois de 4 tentativas a grama ainda tiver cara de jogo, **parar e dizer a verdade**, com a imagem e a alternativa, em vez de entregar fraco.

**Etapa 2. Storyboard: 8 quadros em 1080x1920, com o visual final.**
| Nº | Quadro | Tem que dar para ver em 1 segundo |
|---|---|---|
| 1 | 24 | A casa de cabeça para baixo dentro da gota |
| 2 | 76 | SAME HOUSE. em pé, quintal feio, casa triste |
| 3 | 104 | O chão subindo como onda, com a casa junto |
| 4 | 122 | A casa pendurada sobre a nossa cabeça |
| 5 | 150 | A cortina de terra subindo e a luz dourada por baixo |
| 6 | 178 | NEW WORLD. e a mesma casa, viva |
| 7 | 208 | Velocidade entre paredes verdes, sol piscando |
| 8 | 420 | VELDA em flores brancas, com o contato |

Entregar: as 8 imagens separadas e uma folha única 4x2 numerada, com uma frase curta em português por quadro. Sem nota para o próprio trabalho.
**PARAR AQUI E ESPERAR O OK.**

**Etapa 3 (só com ok).** Prévia muda em 540 → correções → teste de tremulação → final. O som vem depois, com gravações reais, nunca efeito gerado por código.

## 9. AUTOCRÍTICA (se um item falhar, refazer)
1. **Miniatura:** reduzir para 200 px de altura. Dá para entender o que está acontecendo?
2. **Cara de IA:** há simetria perfeita, brilho geral, plástico, repetição visível de instâncias, cor igual em tudo?
3. **Escala:** a grama parece grama, ou capim gigante perto da casa? A casa parece ter 7 m?
4. **Peso:** cada coisa que levanta tem espessura, terra, sombra de contato e buraco de onde saiu?
5. **Luz:** existe preto de verdade, um ponto mais claro que manda no olhar, e sombra na direção certa?
6. **Enquadramento:** bate com o gabarito de `animatico.py` (diferença de até 20 px nos pontos principais)?
7. **Texto:** legível em miniatura, sem erro de escrita, nada nos 250 px de cima e 380 de baixo, fora o aviso discreto?
8. **Comparação honesta:** ao lado de um quadro de comercial de TV, qual parece amador, e por quê? Corrigir esse porquê.

## 10. PROIBIDO
Animar antes do ok · baixar qualquer coisa no PC do dono · nome, telefone ou logo de empresa real · música ou textura sem licença clara · corte seco · texto flutuando sem relação com a cena · dizer que ficou bom sem mostrar a imagem.

## 11. REAPROVEITAR
Separar no código a **dobra**, o **voo** e o **nome** do que é jardim.

---

<!-- PROMPT 7 -->
# PROMPT 7: O Espelho, 20 s (final entregue)

Origem no PC: `cinematic-factory/clientes/2026-12-modelo-espelho/PROMPT-DIRETOR-20S.md`

# PROMPT DE DIRETOR: "O Espelho", filme de 20 segundos
1080x1920 · 30 fps · **600 quadros = 20 s = 40 batidas de 120 bpm (1 batida = 15 quadros)** · português · marca inventada VERSO.
Este arquivo vale sobre todos os anteriores. Pasta: `clientes/2026-12-modelo-espelho/`. Tudo que é citado sem caminho está em `referencia/`.

## 0. MISSÃO
O dono aprovou a qualidade dos 16 s e disse: **"falta mais cenas, não vai chamar atenção suficiente para o nível de vendas que quero"**. Escolheu três efeitos (espelho estilhaçado, gota, ouro) e avisou: **"as animações do vidro e do ouro são as mais fáceis de ficar ruim"**.

**História:** o espelho explode → entramos pelos cacos → o salão cabe numa gota → as ferramentas mostram os preços → o salão era um celular, e a agenda enche → o celular era a vitrine → o ouro escreve o nome do negócio. **Nenhum corte seco:** toda passagem acontece dentro de um movimento.

**O risco maior já foi resolvido.** Você só vê quadros parados, então não dá para você julgar movimento no olho. Por isso o movimento veio calculado, com uma régua que acusa erro. Vidro e ouro também vieram prontos e testados. **Seu trabalho é montar, desenhar a gota, pôr os textos e conferir.**

## 1. O QUE JÁ ESTÁ PRONTO (não reescrever, não "melhorar")
| Arquivo | O que é | Estado |
|---|---|---|
| `movimento20.js` | TODO o movimento das cenas novas. `MOV20.em(f, letras)` devolve câmera, cacos, tesouras, gota, ouro, pingos e luzes. Função pura de `f`, aceita quadro quebrado | Conferido |
| `regua20.js` + `letras.json` | `node regua20.js`: acusa salto, travada, letra cortada, toque fora do lugar | Dá "TUDO OK" |
| `vidro20.js` | `criaVidro(g,{FO,ENV})` → `desenha(m,[jx,jy],W,H,sombra)`. 53 cacos de geometria, com espessura e chanfro | Testado: 4 a 18 s/quadro em 1080 |
| `ouro20.js` | `criaOuro(g,letras,nome,{ENV,LIVRE})` → `desenha(m,[jx,jy],W,H)`. Sai com transparência | Testado: 4 a 10 s/quadro em 1080, e com nome de 10 letras |
| `vidro-teste.html`, `ouro-teste.html` | Exemplos **funcionando** de como ligar cada módulo (profundidade, acumulação, amostras). Copie daqui | Testado |
| `teste-fotos.py pasta largura 0 8,15,16 vidro-teste.html` | Fotografa quadros soltos de qualquer página | Testado |
| `animatico20.py saida.png 120-195:3 130` | Desenha o movimento em traços, em segundos. É o gabarito de posição | Testado |
| `provas-20s/` | **As provas a igualar:** `vidro-tira.jpg`, `ouro-tira.jpg`, quadros grandes 14, 24, 48, 466 e 521, e os 3 animáticos | — |
| `mundo.js` | O motor antigo, com salão, celular, fachada, chão molhado e ferramentas. **Não editar:** copiar para `motor20.js` | Aprovado |

**Se um número do movimento parecer errado, não mude:** anote no estado e siga. Depois de qualquer mexida acidental, `node regua20.js` tem que voltar a "TUDO OK".

Na tira do ouro, a janela é um bloco chapado e a parede é simples: são só da página de teste. No filme entram a vitrine e a parede do motor.

## 2. MAPA
| Quadros | Cena | Mundo | Por cima, na ordem |
|---|---|---|---|
| 0–75 | **A. Estilhaço** | Salão do motor, câmera `m.cam` | tesoura B (de 70 em diante) → **vidro** → reflexo da tesoura A (até 17) → tesoura A (até 34) |
| 75–120 | **B. "Sai de outro."** | Salão do motor, câmera `m.cam` | tesoura B → últimos cacos (até 86) |
| 120–195 | **C. Gota** | Lâmina (nova) | gota grande. Entra por cima da cena B entre 119 e 124, com força `m.gota.entra` |
| 195–408 | **D e E. Ferramentas e celular** | **Pronto:** quadro antigo `q = f − 75` (120 a 333), de `entrega/_interno/quadros-540/` | nada |
| 409–600 | **F e G. Rua, ouro e convite** | Fachada do motor, câmera `m.cam`, estados antigos com `q = f − 75` | **ouro** |

## 3. LEIS DO MOVIMENTO (já estão nos números; servem para você entender o que conferir)
1. **Um relógio só.** A câmera lenta do vidro é o tempo que desacelera para todos juntos, nunca cada caco com a sua curva.
2. **Rápido → quase parado → rápido.** O contraste dá o valor de cinema. No vidro ele é de pelo menos 9 para 1.
3. **Nada congela.** Na câmera lenta os cacos ainda andam e giram, e os reflexos correm dentro deles.
4. **Peso.** A gota anda aos trancos, porque a água gruda no metal. Ela treme depois de cada freada, pendura, afina e solta.
5. **O ouro obedece à vazão.** O fio despeja sempre a mesma quantidade. Por isso o V sobe depressa no começo, que é estreito, e o E desacelera nas barras, que são largas. É isso que o olho lê como líquido.
6. **Borrão de verdade:** `MOV20.amostras(f)` subquadros por quadro, obturador 0,5.

## 4. A MONTAGEM: `motor20.js`
Copie `mundo.js` para `motor20.js` e troque `criaMundo` por `criaFilme(canvas, w, h, props)`, com `desenha(f)`.

**Cada subquadro é montado inteiro numa tela separada e só então somado.** O motor antigo somava direto, e isso não serve para peças transparentes.
```js
const LETRAS = MOV20.medeLetras(props.textos.letreiro);          // depois de document.fonts.load('600 60px Montserrat')
const n = MOV20.amostras(f); limpa(ACUM);
for (let i = 0; i < n; i++) {
  const t = f + ((i+.5)/n - .5)*.5, m = MOV20.em(t, LETRAS), j = [(i*.7549+.5)%1-.5, (i*.5698+.5)%1-.5];
  liga(CENA); g.disable(g.BLEND); g.clear(g.DEPTH_BUFFER_BIT);    // CENA = RGBA16F + DEPTH_COMPONENT24, como no vidro-teste.html
  mundo(m, j);                                                    // os blocos 6x12 do motor, sem soma
  if (m.tesouraB) ferramenta(m.tesouraB, j, m);                   // atras dos cacos
  if (m.cacos) vidro.desenha(m, j, w, h, S(28,34,t)*(1-S(62,68,t)));   // o ultimo numero escurece atras do texto
  if (m.tesouraA?.reflexo) ferramenta(m.tesouraA.reflexo, j, m);
  if (m.tesouraA) ferramenta(m.tesouraA.real, j, m);
  if (m.gota) gota(m, j);
  if (m.ouro) ouro.desenha(m, j, w, h);
  liga(ACUM); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE); copia(CENA);
}
acabamento(n);                                                    // o FIM do mundo.js, igual
```
`S` é a rampa suave do motor. Este trecho é o desenho da montagem, **ainda não foi rodado**: confira o estado do WebGL a cada passo (mistura, recorte, profundidade, unidade de textura).

### O que cada pedaço do motor recebe
**Cenas A e B (f < 125):** forçar `V_DENTRO = true` (a tela toda é salão). `CA = (m.cam.x, 3.8, m.cam.z, 960)`, `CB = 0`, tremor do toque somado na tela (`uv -= m.tremor`; o vidro já aplica o dele sozinho), `DES = m.desfoque`, `TEL = m.salao`, `PEE = 0`. `ONDA`, `LENTE`, `FIO`, `CEL`, `PAR` e as ferramentas antigas desligados.

**Tesoura em separado:** criar a versão `V_SOLO` do `main()`. Ela pula o mundo, começa com `k = vec3(0)` e um global `float AL = 0.`, e dentro de `poe()` faz `AL = mix(AL, 1., c.a)`. Onde a sombra escurece `k` (`k*=1.-.7*so…`), somar em `AL`: `AL = 1.-(1.-AL)*(1.-.7*so)`. Saída `vec4(k, AL)`, com `blendFunc(ONE, ONE_MINUS_SRC_ALPHA)` e recorte (scissor) só na caixa da tesoura. Uniforms, sem converter nada: `T1 = (pino.x, pino.y, giro, esc)`, `T2 = (foco, brilho)`, `AB = ab`. Na tesoura A: `ouro = 0` (aço). Na B: `ouro = 1`.

**Cenas F e G (f ≥ 409):** `CA = (cam.x, cam.y, cam.z, cam.hor)`, `CB.y = cam.yaw`. `MOL`, `CEL`, `PAR`, `TEL` e `DES` continuam nas tabelas antigas, com `q = f − 75`. Substituir:
- `L[0..4] = m.fundo` (as cinco iguais): é a luz **atrás** do letreiro. `POS = m.poste`, `FAROL = m.farol.forca`, `CB.z = m.farol.pos`, `CHAO = m.chao`.
- **Frente do letreiro antigo desligada** (a linha `if(i==0){…}` e as laterais da função da parede): quem desenha as letras agora é o `ouro20.js`. Única exceção: dentro do **reflexo do chão** (`bl > 0`), desenhar a frente chapada `vec3(.55,.36,.16)·S(508,522,f)`, para a poça refletir um nome dourado.
- `GOTA = idade` da poça mais nova em `m.ouro.pocas`, e o centro dos anéis em `vec2(poca.x, .35)` no lugar de `vec2(-2.6, 4.2)`.

**Emenda 408 → 409:** a câmera nova começa na posição e na velocidade medidas do motor no quadro antigo 334. Compare `m333.jpg` antigo com o seu 409: só pode haver o passo normal de um quadro.

## 5. CENA A · ESTILHAÇO (0–75): montar e conferir
O vidro está pronto. Igualar `provas-20s/vidro-tira.jpg` e `vidro-024.jpg`.

| Quadro | O que se vê |
|---|---|
| 0–14 | Espelho inteiro, **frio e azulado**. A tesoura de aço e o reflexo dela vêm um ao encontro do outro |
| **15** | As duas pontas se tocam **no mesmo ponto** (0,06; 0,10). É o susto |
| 15–18 | A trinca corre do toque para as bordas, em 3 quadros |
| 17–33 | Explode para a câmera, e o **frio vira quente**: atrás do espelho está o salão de verdade |
| 36–61 | Quase parado. Texto "Entra de um jeito." |
| 61–75 | O tempo volta, e a câmera mergulha entre os cacos |

Confira no quadro 14 se a ponta do reflexo encosta na ponta de verdade. Não há trinca visível antes do 15. No máximo 3 cacos muito claros ao mesmo tempo.

## 6. CENA B · TRAVESSIA (75–124)
O foco acha o salão entre 64 e 94. A tesoura dourada já estava lá: ela entra gigante na frente da lente (70), cai no lugar (88), fecha (108–118), e a câmera **mergulha na lâmina dela** (108–124). Tudo em `m.tesouraB`. A lâmina da cena C nasce no mesmo ângulo e na mesma largura.
**Passagem (119–124):** a cena C entra por cima com força `m.gota.entra`. O aço tem que coincidir. Confira 119, 121, 122, 123 e 124 lado a lado com `animatico-A-B.png`.

## 7. CENA C · GOTA (120–195): a única peça nova que você desenha
Partir do visual **aprovado**: `efeitos/efeitos.html`, funções `aco()`, `gotaF()` e `gota1()`, foto `efeitos/3-gota-na-lamina.jpg`. Criar `gota20.js` no molde do `ouro20.js`: **programas pequenos, cada um recortado na caixa do que desenha**. Nada de laço com 46 gotinhas por ponto da tela.

Movimento em `m.gota`:
| Campo | Uso |
|---|---|
| `cam` | Quanto a câmera desceu pela lâmina. No aço: `q = gira(uv, −.42); q.y += cam`. O risco do metal tem que passar, senão parece que nada anda |
| `centro`, `raio` | Da gota grande, em uv (largura da tela = 1) |
| `achata` | Largura `raio·(1 − achata/2)`, altura `raio·(1 + achata)`, no eixo da lâmina. O eixo endireita de 0,42 a 0 entre 161 e 170 |
| `ancora`, `pescoco` | De 164 a 180: ponte de água da ponta da lâmina (meia largura `raio/2`) até o alto da gota (meia largura `pescoco`), curva para dentro. Sombrear como cilindro com a mesma refração |
| `sobra` | Depois do 180: bolinha de raio `0,07·sobra` que recolhe na ponta da lâmina |
| `lente` | −1 = salão de cabeça para baixo (foto aprovada), 0 = uma cor só. Multiplicar a refração: `rf = n.xy*(.46−.16*z)*lente` |
| `desfoque` | LOD do que se vê dentro da gota |
| `gira` | Somar ao giro da luz (`GI`): o brilho corre pelo aço |
| `proxima` | Ver "saída" |

**Lâmina:** meia largura `min(.42, .055 + .62·t^.62)`, com `t` = distância até a ponta ao longo do eixo. A ponta fica em `.13 − .93 − cam`. O gabarito é `animatico-C.png`.
**Gotinhas paradas:** 14 (não 46), presas na lâmina, ou seja, andam junto com `cam`. Um desenho recortado para cada uma. As duas que ficam no caminho da grande são engolidas em 3 quadros.
**Rastro:** 20% mais escuro que o aço, só atrás da gota grande.

**Saída (183–195), feita no acabamento (`FIM`), depois da correção de cor:** a imagem da cena D se abre de dentro da gota.
```glsl
float v = max(LENTE, 0.);                                   // 0 no 188,5 e 1 no 194
vec2 u = .5 + (gl_FragCoord.xy/R - .5)*v;                   // centro muito ampliado -> imagem normal
c = mix(c, textureLod(PROX, u, DESFOQUE).rgb, PROXIMA);     // PROX = quadro antigo q 120, em JPG, com mipmap
```
`PROX` entra como texto base64 num `proxima.js` gerado pelo Python: arquivo local direto é bloqueado pelo WebGL. No 194 a tela já é igual ao quadro antigo 120, e a emenda do 195 some.

**Meta:** até 8 s por quadro em 1080. **Prova:** o quadro 150 tão bom quanto `3-gota-na-lamina.jpg`.
**Plano B** (só depois de 2 tentativas sérias): sem gotinhas e sem pescoço, com a gota pendurando inteira. O resto da cena continua igual.

## 8. CENAS D e E · PRONTAS (195–408)
Copiar `entrega/_interno/quadros-540/m{q}.jpg` como quadro `f = q + 75`, para q de 120 a 333. **Não redesenhar na prévia.**

## 9. CENA F · O OURO (409–516): montar e conferir
Igualar `provas-20s/ouro-tira.jpg` e `ouro-466.jpg`.

**A ideia é fundição:** as letras são moldes fundos e escuros na parede. Um fio de metal líquido cai do alto e **enche cada letra de baixo para cima**. A foto aprovada tinha o ouro escorrendo para fora da letra. Parado era bonito, mas em movimento vira gosma. Enchendo um molde, o olho entende na hora, e a letra sai perfeita.

| Quadro | O que se vê |
|---|---|
| 409–431 | Recua do celular: ele era a vitrine de uma loja na rua molhada |
| 431–449 | Sobe como grua até a parede escura. O nome é só uma sombra funda |
| 450–510 | O fio enche V, E, R, S, O, uma a cada 10 quadros, com a câmera acompanhando. O metal quente ilumina a parede |
| cada letra | 20 quadros enchendo, com a superfície balançando. Depois esfria em 26 e fica lisa |
| 501 e 517 | Dois pingos pesados soltam de baixo das letras e batem no chão em 516 e 532 |
| 499–528 | A câmera recua até a fachada inteira. Um brilho varre o nome (510–530) |

Confira: de 438 a 460 o topo do quadro mostra parede de verdade, sem fim de fachada nem céu cortado, porque a câmera nova sobe mais que a antiga. Se aparecer o fim da parede, continue as ripas para cima até y = 16. A fachada atrás do molde fica escura, e o ouro é o ponto mais claro da tela.

## 10. CENA G · CONVITE (516–600)
**516:** a luz atrás do nome falha: acende, apaga, acende, apaga. **525 (batida 35):** acende de vez, só o halo na parede. A frente continua ouro, não vira lâmpada. **528:** poste de barbeiro gira. **532:** o pingo bate na poça e abre anéis. **555–580:** um farol passa. Do 570 ao 600 nada novo entra: é o tempo de ler e decidir.

## 11. TEXTOS (`Espelho.tsx` + `videos/ferramentas/camadas.mjs`)
Montserrat 600, creme `#F4EDE1`, destaque `#D9B27C`. Entrada do componente `Palavra`, como está.

| Texto | Quadros | Posição | Saída |
|---|---|---|---|
| Entra / de um jeito. | 30–66 | y 1400 e 1526, 124 px, x 90 | **66–73:** a câmera atravessa o texto: escala 1 → 1,6 com centro (540, 960), desfoque 0 → 14 px, some |
| Sai de **outro.** | 84–112 | y 1370, 124 px, x 90 | Some em 6 quadros, descendo 40 px |
| Corte [preço] · Barba [preço] · Escova [preço] | 201, 227 e 253, até 297 | Como está | Como está |
| Agenda **cheia.** | 375–409 | Como está (y 1540) | Como está |
| Salão & Barbearia · Newark, NJ | 528 | Como está | Fica |
| Botão "Agende seu horário" | 534, brilho 552–570 | Como está | Fica |
| (973) 555-0142 | 540 | Como está | Fica |

`camadas.mjs`: N = 600; trechos `[30,74], [84,120], [201,306], [375,415], [528,600]`; saída **sem som** quando o parâmetro for `mudo`. Pastas novas: `quadros20-<largura>` e `textos20-<largura>`. **Não apagar nem sobrescrever** `quadros-540`, `textos-540` e a prévia de 16 s.
Todo texto tem que ser lido num celular com a tela a meio brilho.

## 12. SOM
**Não mexer.** A trilha antiga foi reprovada, e a nova será feita depois, com o dono. Prévia **muda**.
Batidas para depois: 15 toque · 17 explosão · 36 silêncio · 61 mergulho · 118 tesoura fecha · 180 gota solta · 201, 227 e 253 ferramentas · 315 a 367 avisos · 450 ouro · 516 falha · 525 acende · 532 pingo.

## 13. ORDEM DE PRODUÇÃO
Um passo por vez. Ao fim de cada um, gravar em `_equipe/FABRICA-ESTADO.md` e **seguir sozinha para o próximo**.

1. `node regua20.js` → "TUDO OK". Abrir todas as imagens de `provas-20s/`.
2. `motor20.js` com mundo + vidro + tesouras. Fotos em 270 px: 0, 8, 14, 15, 16, 19, 24, 48, 66, 70, 74, 80, 88, 104, 112, 118. Comparar com `vidro-tira.jpg` e `animatico-A-B.png`.
3. Rua + ouro. Fotos: 409, 420, 432, 443, 450, 461, 473, 485, 497, 505, 513, 517, 525, 533, 565, 599. Comparar com `ouro-tira.jpg` e `animatico-F-G.png`.
4. `gota20.js`. Fotos: 119, 121, 123, 124, 130, 137, 145, 150, 157, 165, 172, 178, 180, 182, 185, 187, 189, 191, 193, 194. Comparar com `animatico-C.png`.
5. `filme20.py`, cópia do `mundo-filme.py`, que retoma de onde parou. **Filme de movimento em 270 px, 600 quadros.**
6. Tiras de quadro em quadro nas 5 passagens: 12–26, 60–90, 108–126, 178–198 e 404–416. Corrigir o que saltar.
7. Um quadro de cada cena em 1080 (24, 100, 150, 466, 560), para medir tempo e olhar o detalhe. São fotos de teste, não é o render final.
8. Mundo em 540 + textos + **prévia muda em 540 px**: `entrega/previa20-2026-12-modelo-espelho-pt.mp4`. Folha de 24 quadros. Conferir com a seção 14 e mandar a prévia no chat.
9. **Parar.** Escrever no estado o tempo que o render final em 1080 vai levar.

**O render final em 1080 só começa com o ok digitado pelo senhor neste chat da FÁBRICA.**

## 14. REPROVA SOZINHA (antes de mostrar)
- [ ] `node regua20.js` não dá "TUDO OK"
- [ ] Trinca visível antes do 15, ou as pontas não se tocam
- [ ] Emenda visível em 124, 195 ou 409
- [ ] Gota com risco do aço parado, ou com cara de bola de gude
- [ ] Ouro chapado, mostarda ou mais escuro que a parede. Letra enchendo fora do molde
- [ ] Letreiro antigo cinza aparecendo junto com o ouro
- [ ] Texto coberto, cortado ou com menos tempo que a tabela
- [ ] Marca ou letreiro de terceiros legível na foto do salão
- [ ] Qualquer quadro pausado que não pareça foto de campanha

## 15. MÁQUINA E NOITE
- 3,9 GB de RAM e 2 processadores: **um render por vez**, e nunca mundo + Remotion juntos. Não baixar nada. Disco com cerca de 7,5 GB livres: apague só as suas pastas de teste.
- Pare apenas processos que você abriu. Não mexa fora de `cinematic-factory`: o PC tem arquivos que não são do projeto.
- Neste PC, `if` dentro do shader calcula os dois lados. Para ganhar tempo: programas menores e recorte, como no `ouro20.js`.
- **Nada de checagem automática por tempo.** Render longo roda em segundo plano, e o próprio fim dele avisa.
- Mesmo erro 2 vezes: escreva no estado o que tentou e a mensagem exata, use o plano B e **siga em frente**. Só chame o DIRETOR se o filme inteiro parar, com uma mensagem só, dizendo o arquivo, o erro e as duas tentativas.
- Dúvida pequena não para o trabalho: escolha o que mais se parece com a prova e anote.

---

<!-- PROMPT 8 -->
# PROMPT 8: O Espelho, 16 s (qualidade aprovada, faltavam cenas)

Origem no PC: `cinematic-factory/clientes/2026-12-modelo-espelho/PROMPT-DIRETOR.md`

# PROMPT DE DIRETOR: "O Espelho"
Amostra-modelo para salão e barbearia (marca inventada: **VERSO**, o outro lado do espelho).
Pasta: `clientes/2026-12-modelo-espelho/` · 1080x1920 · 30 fps · **480 quadros (16 s = 8 compassos de 120 bpm)** · português

**Leia também `CORRECAO-RASCUNHO-1.md`: tem as posições exatas da tesoura e da rolagem, e vale sobre este texto.**
Leia antes: `CLAUDE.md` da raiz, `_equipe/PADRAO-DE-PRODUCAO.md`, este arquivo inteiro, `props.json` e **as duas imagens `referencia/estilo-*.jpg`**. Elas foram aprovadas pelo dono: *"muito melhor, estou orgulhoso"*. São o piso de qualidade, não o teto.
`referencia/antigo/` é o visual **reprovado**: não usar como guia.

---

## 0. MISSÃO
É a primeira impressão da Cinematic Sites para donos de salão e barbearia nos EUA. O pedido do dono da fábrica: **"o melhor vídeo já feito"**, **"menos cara de IA e mais cara de anúncio de [preço]"**, **"simples é feio"**.

Quem assiste tem que pensar, nesta ordem: *"que tesoura linda"* → *"esse é o meu lugar"* → *"quero minha agenda assim"* → *"quero esse letreiro com o meu nome"*.

**A ideia única, e tudo serve a ela:**
> Existe uma moldura. Ela começa como **espelho**: de um lado frio e gasto, do outro quente e polido. A câmera atravessa. Quando ela recua, a moldura que cruzou era a borda de um **celular**, com a agenda enchendo. E quando recua mais, o celular era a **vitrine** da loja, e o letreiro acende.
> **Entrar no espelho, sair pelo celular, parar na rua.** Nunca há corte, nunca há troca: só se descobre que a moldura era maior do que parecia.

**Teste da ideia:** sem som e sem ler, a pessoa entende "entrou gasto, saiu bonito, encheu a agenda, é uma loja".
**Sentimento por cena:** fascínio → passagem → desejo → euforia → silêncio → orgulho.

## 1. REGRAS DE OLHO (valem em todos os quadros)
Pausar em qualquer quadro tem que parecer **foto de campanha de relógio**.

1. **Preto e aço mandam.** Tom quente em no máximo 20% da tela até o letreiro acender.
2. **Uma luz principal por quadro**, com direção. O brilho mais forte é um só.
3. **Enquadramento de fotógrafo:** objeto cortado pela borda, peso para um lado, vazio proposital. Simetria é proibida antes da cena 6.
4. **Foco raso sempre.** Alguma coisa está nítida, e o resto não. O foco **se move** e conta para onde olhar.
5. **Superfície usada:** riscos finos, marca de dedo, poeira no feixe de luz, gota no chão. Discreto.
6. **Grão** de filme leve e vinheta discreta, como no código aprovado.
7. **Nada flutua.** Tudo tem peso: antecipa, arranca, freia, passa um pouco do ponto e assenta.
8. **Nada de:** bolinhas de luz, brilho em volta de objetos (só no letreiro), partículas douradas, clarão branco, dourado em tudo, letra com contorno ou metal (só no letreiro), ícones de banco de imagem.

**Texto:** Montserrat, uma família só. Frases em peso 600, 124 px, entrelinha 1,02, espaçamento −1%, creme `#F4EDE1`, **chapadas**. Uma palavra quente `#D9B27C` por frase. Alinhadas à esquerda em x 90, como anúncio impresso.

## 2. O MOTOR: UM MUNDO, UMA CÂMERA, UMA MOLDURA
O código aprovado está em `referencia/estilo-teste.html` (shader WebGL2, sem three.js) com `materiais.js` (luz de estúdio fotografada e foto real). **Reaproveitar `env`, `metal`, `ferr`, `poste`, o chão molhado, o grão e a revelação de cor.** Hoje são duas cenas separadas. O trabalho é unir em um mundo só:

- **Parede:** plano z = 0, de x −9,5 a 10 e y 0 a 12. **Chão molhado:** y = 0. Os dois existem desde o quadro 0, só que no escuro.
- **Moldura:** retângulo arredondado na parede, centro (0; 3,8). É **a mesma função do quadro 0 ao 479**. Meia-largura, meia-altura e raio:
  - espelho e celular: **1,75 · 3,80 · 0,42**
  - vitrine: **3,00 · 3,55 · 0,30**, com a mudança entre 334 e 354
- **Interior:** foto real em um plano z = −6, com 10,6 de altura. Como está longe da moldura, a paralaxe nasce sozinha.
- **Ferramentas:** placas de metal em relevo, cada uma com posição (x, y, z), giro e foco próprios.
- **Lente fixa:** `rd = (uv × 0,62; −1)`. Na tela, `x_px = 540 + (x / distância) × 1742`. A altura do enquadramento é **deslocamento de lente** (`horizonte`), para as verticais ficarem retas.

### Trilho da câmera (conferido em `referencia/conferir.py`, usar estes números)
| Quadro | x | y | z | horizonte | rolagem | chegada | O que é |
|---|---|---|---|---|---|---|---|
| 0 | −1,86 | 3,8 | 2,75 | 960 | 14° | – | macro, já em movimento |
| 57 | −1,76 | 3,8 | 2,48 | 960 | 13° | suave | aproximação quase invisível |
| 60 | −1,80 | 3,8 | 2,53 | 960 | 13° | suave | recuo mínimo: toma fôlego |
| **75** | −0,35 | 3,8 | **0** | 960 | 5° | acelera | **a lente cruza o vidro na batida** |
| 92 | 0 | 3,8 | −1,00 | 960 | 0° | freia | dentro, câmera reta |
| 219 | 0,90 | 3,8 | −1,30 | 960 | 0° | suave | passeio lateral pelas ferramentas |
| 222 | 0,92 | 3,8 | −1,42 | 960 | 0° | suave | afunda 3 quadros: antecipação |
| **246** | −1,31 | 3,8 | 8,30 | 1018 | 0° | suave | recuo: a moldura entra em quadro no 232 |
| 330 | −0,70 | 3,8 | 7,95 | 1018 | 0° | suave | deriva lenta, o celular mostra a lateral |
| **360** | −6,60 | 1,6 | 16,60 | 1125 | 0° | pesada | a rua |
| 402 | −6,60 | 1,6 | 20,90 | 1014 | 0° | freia | abre espaço para os dados |
| 480 | −6,40 | 1,6 | 21,10 | 1014 | 0° | suave | respira |

De 246 em diante a câmera sempre mira o centro da moldura. Entre 222 e 246, o giro vai de 0 ao valor do 246 junto com o recuo.
**Curvas:** *suave* `t²(3−2t)` · *acelera* `t^2,2` · *freia* `1−(1−t)³` · *pesada* `cubic-bezier(.7,0,.15,1)`. Sobre a câmera inteira, somar respiração de mão: ±2 px em duas ondas lentas de períodos diferentes (97 e 61 quadros). Nunca tremor.

### Como cada coisa se mexe
- **Batida de ferramenta:** 3 a 5 quadros acelerando até o pico, e depois mola amortecida: `A · e^(−t/4) · cos(2πt/7)`. A câmera sente a batida com 3 px e volta em 6 quadros.
- **Foco:** a passagem dura 10 a 14 quadros, e o olho precisa percebê-la.
- **Texto que entra:** cada linha sobe de trás de uma máscara reta em 8 quadros (`expo.out`), com 2 quadros de atraso entre linhas. **Texto que sai:** 6 quadros, mais rápido do que entrou.
- **Obturador de cinema (180°):** cada amostra do pixel usa um instante diferente dentro de meio quadro. Borrão real, sem efeito por cima.

### Deixar leve (obrigatório antes de animar)
Medido no visual aprovado: **29,1 s por quadro no espelho e 14,6 s na fachada**. Assim o filme levaria horas. Meta: **até 8 s por quadro em média** (cerca de 1 h no total).
1. Se a máscara da ferramenta naquele ponto é zero, **sair antes** de calcular normal e metal. Hoje o metal roda na tela toda.
2. Escovado, riscos e marcas de dedo: gravar **uma vez** numa textura.
3. Foto de fundo: 4 versões já desfocadas, feitas uma vez. Interpolar entre elas.
4. Metade da tesoura: textura única **com a lâmina reta**. A abertura gira a coordenada em volta do pino, no shader. Não redesenhar o canvas por quadro. O escovado gira junto com a lâmina.
5. Compilar o shader uma vez, com um canvas vivo do começo ao fim, `gl.finish()` e `delayRender`.
6. Trechos rápidos (62–80, 224–244, 334–354): 10 amostras em 720 px de largura interna. O borrão esconde. No resto, 4 amostras em tamanho cheio.

Se depois disso passar de 12 s por quadro, **parar e avisar** com o número medido.

---

## 3. O FILME, QUADRO A QUADRO
Uma batida = 15 quadros. Meia batida = 7 ou 8. **Todo acontecimento cai na batida.**

### CENA 1 · AÇO FRIO · 0–60 · fascínio
**O que se vê:** uma tesoura de aço enorme, perto demais, saindo pela borda da tela. Ela é velha de trabalho: riscos, marcas de dedo. Uma luz branca desliza pela lâmina como em comercial de relógio. À direita, a borda fina de um espelho corta a tela na diagonal, e atrás dela vive um salão quente, desfocado. A tesoura trabalha: *tchic, tchic, tchic-tchic*, **TCHAC**.

- **Quadro de referência:** o **22 tem que ser igual ou melhor que `estilo-espelho.jpg`**.
- **Tesoura:** z = 0,60, pino em (648, 1026) no quadro 22, giro −0,50 rad, 2,4 unidades de comprimento (1 px da silhueta = 0,00186).
- **A dança das lâminas** (abertura de cada metade, em radianos):

| Quadro | 0 | 10 | **15** | 24 | **30** | 38 | **45** | 48 | **52** | 57 | **60** | 66 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Abertura | 0,34 | 0,37 | **0,10** | 0,31 | **0,10** | 0,32 | **0,12** | 0,23 | **0,12** | 0,43 | **0,03** | 0,03 |

  Fechar leva 4 quadros acelerando. Abrir é mais lento e macio. No 57 ela abre **mais do que nunca** (antecipação) e no 60 fecha de vez. A cada fechamento a tesoura inteira recua 0,8° e assenta em 8 quadros.
- **A luz:** o reflexo do estúdio gira de −0,05 a +0,09 (`giro`) entre 0 e 60. Ele percorre a lâmina do pino até a ponta e chega lá no 57. É **o** movimento que faz parecer caro: conferir em tira de 6 quadros.
- **Vida pequena:** no 15, 30 e 52 caem 3 a 5 fiapos de cabelo, finos, curvos, escuros, desfocados, girando devagar. 10 grãos de poeira atravessam o feixe de luz da direita.
- **Foco:** 0–8 a ponta da lâmina está nítida. 8–20 o foco corre pela lâmina até o pino.
- **Texto:** **"Entra / de um / jeito."**, três linhas, x 90, centros em y 1120, 1246 e 1372. Cor de aço apagado `#AEB6BD`: o texto também está "antes". Entra em 8–16, parado **16–60**.
- **O corte no texto (60–68):** no TCHAC, um fio de luz de 2 px atravessa a frase na mesma inclinação da borda do espelho, em 3 quadros. A frase fica **cortada em duas**: a metade de cima escorrega 26 px para a esquerda ao longo do corte, a de baixo 34 px para a direita e para baixo, com peso, e as duas apagam até o 68.
- **Pronto quando:** no quadro 2 já dá vontade de tocar. No 60, quem vê sente o corte no corpo.

### CENA 2 · A TRAVESSIA · 60–120 · passagem
**O que se vê:** a tesoura fechada aponta para o espelho e entra. O vidro cede como água. A câmera vai atrás, e a borda do espelho varre a tela da direita para a esquerda: **por onde ela passa, o aço gasto vira aço novo sob luz quente**. A câmera endireita. Estamos no salão.

- **60–63:** a ponta toca o vidro no **63**. Do ponto nascem 3 anéis que **deformam o reflexo** (até 14 px de desvio, 70 px entre ondas, somem em 24 frames). Só distorção, sem brilho pintado.
- **60–75:** a câmera acelera. A tesoura vai na frente: z 0,60 → −1,90, sempre a cerca de 1,9 da lente, quase parada na tela **enquanto o mundo troca em volta dela**. É o plano mais bonito do filme.
- **A transformação:** a divisa é a própria borda do espelho na tela, como no código (`dentro`). Na divisa corre um fio de luz creme de 3 px, que existe **só em cima do metal**. Atrás dele, riscos e marcas de dedo somem, e o tom do aço passa de frio a quente em 40 px. O aço **continua aço**, só que polido e em luz boa. Não virar barra de ouro.
- **66–71:** a borda atravessa a metade esquerda e sai de quadro.
- **75: a lente cruza o vidro.** 4 quadros de refração na tela toda (10 px), exposição +12% que volta em 10 quadros. Sem clarão.
- **75–92:** a rolagem zera, e a câmera freia. A tesoura recua até caber quase inteira, no alto à direita (z −3,70, giro −0,50 → −0,21), abrindo devagar até 0,20.
- **84–104, o foco respira:** sai da tesoura e vai ao salão. Por uns 8 quadros (92–100) dá para reconhecer poltronas, espelhos e lâmpadas. Volta para a tesoura. É aqui que o dono pensa *"é um salão de verdade"*. Nunca nítido a ponto de ler rótulo.
- **Texto:** **"Sai de outro."**, uma linha, 124 px, x 90, centro em y 1370, com "outro." quente. Entra em 78–86, parado **86–116**, sai em 116–121. O terço de baixo da foto escurece por trás.
- **Pronto quando:** passando só 60–92, sem som, uma criança diz "entrou no espelho".

### CENA 3 · AS TRÊS FERRAMENTAS · 120–222 · desejo
**O que se vê:** a câmera desliza para a direita, e as ferramentas se apresentam como relógios numa vitrine. Cada uma chega **da frente da lente**, enorme e borrada, crava no foco na batida, faz o seu gesto, e recua para o fundo, onde continua. A cada gesto, uma linha do cardápio se escreve embaixo.

Distâncias até a lente: chegada 0,9 · **foco 2,6** · fundo 3,7. Chegar leva 12 quadros, recuar leva 16.

**A · Tesoura · batida 120.** Já em cena. 112–120 vem ao foco, pino em (600, 620), giro −35°. **No 120 fecha com um estalo limpo** (0,20 → 0,03), o reflexo corre a lâmina em 10 quadros. 126–142 recua para (250, 430), desfocada.

**B · Navalha · batida 150.** 138–150 entra pela direita, **fechada**, cabo de laca preta com pino de latão. Para em (600, 640), giro −12°. **146–150 a lâmina gira de 0° a 172° em volta do pino e trava no 150**, passa 6° e volta. Entre 152 e 164 um único risco de luz percorre o fio inteiro, da base à ponta. 168–184 recua para (330, 760), atrás do pente.

**C · Pente de aço · batida 180.** 168–180 entra por baixo, à esquerda, giro −18°, e para em (560, 700). **180–196 ele penteia:** desliza 90 px para a direita, e os dentes pegam a luz um a um, em sequência, como teclas.
- *Extra, uma tentativa só:* atrás dos dentes, uma mecha de uns 60 fios finos, em desordem, **se alinha por onde o pente passa**. É o "entra de um jeito, sai de outro" de novo, sem palavra. Se não parecer cabelo de propaganda de primeira, **cortar e deixar só o pente**.

**210 · O retrato:** as três em profundidade, como foto de campanha. O foco abre, e as três ficam nítidas. Uma luz só passa da esquerda para a direita em 210–222 e toca as três, uma a uma.

**O cardápio** (faixa escura de y 1060 para baixo, 70% preta no pé, sem borda visível):
- Linhas com centro em y **1150, 1275 e 1400**. Serviço em x 90 e preço terminando em x 990, peso 600, 80 px. O preço em quente.
- Na batida, o nome sobe da máscara em 6 quadros, um fio fino (2 px, quente a 35%) se risca embaixo em 10 quadros, e o preço **gira como contador mecânico por 5 quadros e trava**. Tudo parado 8 quadros depois da batida.
- Entradas: 120, 150 e 180. Quando entra uma linha, as anteriores vão a 60% de brilho. No 210, as três acendem juntas. Saem em 222–227.
- **Pronto quando:** no quadro 212 a imagem poderia ser capa de revista, e o cardápio é lido em 1 segundo.

### CENA 4 · A AGENDA · 222–330 · euforia
**O que se vê:** a câmera afunda um nada e é **puxada para trás**. O salão encolhe, e de todos os lados entra uma moldura: aquilo tudo estava dentro de um celular, de pé sobre um chão preto molhado. A tela acorda. Os horários caem, um, outro, três, quatro, até não caber mais.

- **222–246:** a moldura entra em quadro no 232 e assenta no 246. Na tela, o celular vai de x 170 a 887 e de y 230 a 1806, e sai por baixo do enquadramento.
- **O que separa celular de espelho:** borda de vidro preto de 0,07 por dentro do aro, lateral de aço escovado com 0,18 de espessura (o mesmo contorno em 8 fatias entre z 0 e −0,18), dois botões na lateral e reflexo fraco de uma luz no vidro. Sem marca e sem recorte de câmera que lembre um modelo real.
- **236–246, a tela acorda:** o salão vira papel de parede, a 25% de brilho e bem desfocado. As ferramentas apagam junto. Surgem "Hoje" (52 px, centro em y 330) e **7 linhas vazias**, só contorno a 14%, com a hora apagada. **O vazio tem que ser visto antes de encher.**
- **As linhas** (textura na tela do celular, para acompanhar a perspectiva): centros em y 435 + 122 × n, altura 108, cantos de 26 px. Hora em 56 px peso 700, serviço em 50 px, ✓ à direita.
- **Os horários caem** na `ordem` do `props.json`, que não é de cima para baixo:

| Horário | 1º | 2º | 3º | 4º | 5º | 6º | 7º |
|---|---|---|---|---|---|---|---|
| Quadro | **240** | **255** | 262 | **270** | 277 | **285** | 292 |

  Cada um: o cartão vem de 1,10x para 1,00x em 3 quadros, com peso, preenche de grafite claro com a hora em quente. As linhas vizinhas são empurradas 5 px e voltam. O ✓ se desenha em 5 quadros. **O celular vibra:** ±2 px por 4 quadros, e a poça embaixo treme junto.
- O ritmo acelera de propósito: 15 quadros, depois 7. É a sensação de **não dar conta de tanto cliente**.
- **Texto:** **"Agenda cheia."**, 124 px peso 700, x 76 a 1004, centro em y 1370, **por cima do celular e passando das laterais dele**. "cheia." quente. A tela do celular escurece por trás. Entra em 292–300, na virada do último horário, parado **300–330**. No 300 as 7 linhas pulsam uma vez, juntas.
- **Deriva:** de 246 a 330 a câmera desliza devagar, a lateral de aço pega a luz no 312, e a tela nunca fica congelada.
- **Pronto quando:** quem é dono de negócio sorri no 292.

### CENA 5 · O SILÊNCIO · 330–360 · suspensão
**O que se vê:** os horários sobem e somem, e o salão volta a acender dentro da moldura. A câmera recua e gira. O celular **se alarga**, a borda preta vira escuridão, e a ficha cai: não era tela, era **vidro de vitrine**. Estamos na rua, à noite, e o letreiro está apagado.

- **330–336:** saem o texto e as linhas, de cima para baixo, 1 quadro de atraso cada.
- **334–354:** a moldura vai de celular a vitrine (seção 2). **Fazer durante o trecho mais rápido da câmera**, para a mudança ser sentida e não vista. O vidro preto afina até sumir, a lateral encosta na parede, surge o perfil fino da porta.
- **334–350:** a foto volta de 25% a 85% e o desfoque cai, sem chegar ao nítido.
- A parede de ripas escuras surge só pela luz que sai da vitrine. O letreiro existe, apagado, com um contorno que mal se vê.
- **340:** o poste de barbeiro começa a girar, ainda sem luz própria.
- **348–359: silêncio total.** Uma gota cai na poça no **352**, e um anel se abre no reflexo. É a única coisa que acontece. Deixar respirar.
- **Pronto quando:** dá para ouvir a pessoa prender a respiração.

### CENA 6 · O LETREIRO · 360–480 · orgulho
**O que se vê:** *tac*. V. *Tac*. E. R. S. O. Cada letra liga como letreiro de verdade, e no 375 o nome inteiro estoura em luz quente, que desce pela parede, entra nas ripas e se deita no chão molhado. A câmera recua o bastante para caber o convite.

- **Quadro de referência:** o **380 parte de `estilo-fachada.jpg`** e **corrige** o que faltou nele:
  1. foto da vitrine mais escura e um pouco desfocada, com reflexo fraco da rua no vidro. Nenhuma marca legível.
  2. aro da vitrine em aço escuro, só com um fio de luz. Hoje está branco demais.
  3. reflexo do chão borrado por textura, esticado na vertical. Sem grão, que pisca em movimento.
  4. **letras com corpo:** Montserrat 700, 1,8 de altura e 9,2 de largura, centro em y 9,6. Frente creme quente acesa, lateral de metal escuro visível no ângulo, luz saindo **por trás** na parede. Halo na metade da força do teste.
- **As letras** ligam em **360, 363, 366, 369 e 372.** Cada uma: 1 quadro a 100%, 1 quadro a 30%, depois sobe de laranja para creme em 8 quadros. Cada letra ilumina o seu pedaço de parede e de chão.
- **375, o estouro:** as cinco a 115%, assentando em 100% em 12 quadros. A luz chega à parede, depois às ripas, depois ao chão, com 2 quadros de atraso cada. O reflexo dourado se alonga na poça até o pé da tela.
- **378:** o poste acende por dentro.
- **O convite** (chapado, centrado em x 540, sobre o chão, que escurece a 30% entre 380 e 392). Um por vez, 8 quadros cada, subindo da máscara:

| Entra | Elemento | Centro y | Estilo |
|---|---|---|---|
| 382 | "Salão & Barbearia · Newark, NJ" | 1215 | 500, 50 px, creme |
| 390 | Botão "Agende seu horário" | 1335 | 700, 56 px, preto sobre `#D9B27C`, altura 124, cantos 62 |
| 396 | (973) 555-0142 | 1475 | 600, 66 px, creme |

- **404–480: parado, 76 quadros.** Só há vida pequena: o poste gira, as letras oscilam ±1,5%, e entre **428 e 452 o farol de um carro** que não se vê passa pelo vidro da vitrine e pela poça, da esquerda para a direita. No 440 o botão recebe um brilho único.
- **Posições conferidas:** letreiro de x 170 a 868 e y 310 a 450, vitrine de y 560 a 1121, chão em y 1140.
- **Pronto quando:** o dono apaga "VERSO" na cabeça e põe o nome dele.

---

## 4. O SOM É A MÚSICA
Pedido: **as ferramentas viram música, com trilha de cinema. Sem locução.** O som anterior foi achado fraco. Este nasce **antes** da imagem. 120 bpm, si menor.

| Papel | Som |
|---|---|
| Chimbal | tesoura de barbeiro |
| Baixo contínuo | zumbido de máquina de cortar, afinado em si (123,5 Hz), com um grave uma oitava abaixo |
| Bumbo | batida seca e grave, como poltrona assentando |
| Percussão brilhante | navalha abrindo, dentes do pente |
| **Melodia** | **as 7 notificações, subindo a escala até a nota final** |

| Quadro do pico | Som | Nível |
|---|---|---|
| 0–60 | máquina bem baixa, ar de sala, lâmina sendo alisada pela luz | fundo |
| 15 · 30 · 45 · 52 | tchic, com a abertura antes. Todos um pouco diferentes | apoio |
| **60** | **TCHAC**: corte seco + grave curto + cauda de metal | **principal** |
| 63 | dedo na água | textura |
| 64–74 | ar sugado, subindo. 2 quadros de silêncio antes do 75 | apoio |
| **75** | **mergulho: grave fundo + vidro que ressoa. Daqui em diante tudo tem reverberação** | **principal** |
| 90–345 | bumbo a cada batida a partir do 90. A máquina vira baixo | base |
| 120 | tesoura limpa, com eco | apoio |
| **150** | navalha: "shiiing" que sobe e **trava** | **principal** |
| 180–196 | pente: os dentes em escala rápida, do grave ao agudo | apoio |
| 210 | acorde aberto, o bumbo falha uma batida | apoio |
| 222–240 | puxão para trás | apoio |
| **240 · 255 · 262 · 270 · 277 · 285 · 292** | notificação + vibração curta. **Sete notas: si, ré, mi, fá♯, lá, si, ré** | apoio, crescendo |
| **300** | acorde cheio | **principal** |
| 330–347 | tudo é sugado para dentro | apoio |
| **348–359** | **silêncio absoluto.** Só a gota, no 352 | – |
| 360 · 363 · 366 · 369 · 372 | relé: tac, tac, tac, tac, tac, cada um com seu zumbido | apoio |
| **375** | **o estouro: grave enorme + acorde da trilha + a cauda do vidro do 75** | **principal** |
| 428–452 | carro passando longe, pneu no molhado | textura |
| 440 | a nota final das notificações, sozinha | textura |

- Alinhar o **pico** ao quadro, não o começo do arquivo. Tolerância: 1 quadro. Meias batidas caem em x,5: na mixagem, usar o tempo exato (o 262 é 8,75 s).
- Apoio 6 dB abaixo do principal, textura 10 dB, fundo 14 dB. Todo grave leva um estalo médio, senão some no celular.
- Tesoura, navalha, máquina, pente e gota: **gravações reais** gratuitas, anotadas em `_assets/sons/LISTA-DE-SONS.txt`. Baixo, bumbo, notificações e acordes: sintetizar. Arquivos leves, porque o disco está no limite.
- Final: −14 LUFS, pico de −1,5 dB.
- **Teste do som:** ouvido sem imagem, tem que dar vontade de balançar a cabeça no segundo 4 e arrepiar no 12,5.

## 5. LEITURA (conferida)
Frases paradas: "Entra de um jeito." 44 quadros · "Sai de outro." 30 · Corte 94 · Barba 64 · Escova 34 · "Agenda cheia." 30 · tela final 76. Nunca menos que 28.
Texto de 48 px ou mais. Nada importante fora de y 250 a 1540. **Um texto por vez na tela.**

## 6. REPROVA AUTOMÁTICA
1. Quadro pausado parece imagem de IA ou jogo, e não foto.
2. Quadro 22 pior que `estilo-espelho.jpg`, ou quadro 380 pior que `estilo-fachada.jpg`.
3. Dá para apontar onde a moldura foi "trocada". Ela é uma só.
4. Aço transformado em ouro maciço. Dourado em mais de 20% da tela antes do 360.
5. Câmera parada, movimento linear, ou objeto que chega sem peso.
6. Acontecimento fora da batida, ou mais de 18 quadros sem acontecimento antes do 404.
7. Reflexo do chão, escovado ou grão **piscando** em movimento.
8. Borrão em fantasmas (cópias separadas) nos trechos rápidos.
9. Marca de produto legível na foto.
10. Silhueta torta: argola da tesoura irregular, navalha parecendo faca, dentes do pente desiguais.
11. Texto sobre área clara, em cima do metal, ou com efeito.
12. Letreiro com "VERSO" falhado, ou cortado nas bordas.
13. Pico de som fora do quadro em mais de 1.

## 7. ORDEM DE PRODUÇÃO
Seguir `_equipe/PADRAO-DE-PRODUCAO.md`. Cada etapa só começa com a anterior aprovada na reprova da seção 6.

0. **Preparar:** template genérico `Espelho.tsx` + pasta `espelho/` (`base.ts` com câmera, moldura e tempos; `Mundo.tsx`; `mundo.glsl.ts`; `silhuetas.ts`; `Agenda.ts`; `Textos.tsx`; `Som.tsx`). `PropsEspelho` estende `PropsBase` com `servicos`, `horarios` e `poste`. `npx tsc --noEmit` limpo. Anotar o espaço livre no disco e na memória.
1. **Som de 16 s em MP3** → mandar ao dono. Continuar trabalhando.
2. **Rascunho de movimento completo:** mundo cinza, silhuetas chapadas, textos e som, em 0,35x. Serve para julgar **câmera, travessia, recuo duplo e ritmo**. → mandar ao dono. É a etapa que decide o filme: ajustar aqui custa minutos.
3. **Deixar leve** (seção 2) e medir segundos por quadro.
4. **Três quadros finais em tamanho real:** 22, 212 e 440. Comparar lado a lado com as referências. → mandar ao dono.
5. **Três tiras de movimento** em 0,5x, com `--trecho`: 56–92 (corte e travessia), 222–262 (recuo e primeiros horários), 346–390 (silêncio e letreiro). Olhar quadro a quadro com `tira.py`.
6. **Prévia completa com som** em 0,5x → skill `critica-video`, nota mínima 8 nos 3 olhares (dono da fábrica, Diretor, dono do salão) → avisar o Diretor e mandar ao dono.
7. **Render final só com o ok digitado pelo dono nesta sessão.** Conferir quadros e som, copiar o MP4 para a pasta `Cinematic Sites` do OneDrive, com a **capa** (quadro 440).
8. Anotar tempos reais em `_equipe/MODELOS.md` e o estado em `_equipe/FABRICA-ESTADO.md`.

Esforço: **alto** nas etapas 2 a 4, **médio** no resto. Se uma ideia não ficar boa em 2 tentativas, usar a saída simples deste prompt e avisar. Não gastar crédito insistindo.

## 8. VIRAR MODELO
Trocar de cliente é **só** mexer no `props.json`:
- `letreiro` (3 a 12 letras, o tamanho se ajusta para 9,2 de largura), `assinatura`, `cta`.
- `servicos`: 2 ou 3, cada um com `ferramenta`: `tesoura`, `navalha` ou `pente`. Ferramenta nova é só uma silhueta em `silhuetas.ts`.
- `horarios`: até 7. `poste`: `false` para salão.
- `imagens.interior`: foto do lugar real do cliente. **É o que mais convence na venda.**
- `cores.principal`: muda a luz quente (rosé, azul-gelo, verde).
- Peças reutilizáveis em arquivos próprios: moldura, celular com agenda, letreiro, chão molhado, metal.

## 9. RISCOS CONHECIDOS
- **Testado só em imagem parada:** aço, espelho, fachada. **Nunca testado:** qualquer movimento, a travessia, a moldura única, o celular, a navalha e o pente em relevo, e este shader dentro do Remotion.
- **Trecho mais difícil:** 222–246. A moldura cruza a tela em poucos quadros. Se o borrão falhar, começar o recuo no mesmo quadro e terminar no 250.
- **Plano B da moldura única:** se a união dos mundos travar, manter dois shaders e emendar no 352, no escuro, com a moldura na mesma posição. Só com aviso ao Diretor.
- **PC:** 3,8 GB de memória, sem placa de vídeo, cerca de 5,9 GB livres no disco em 13/12. Um render por vez, em pedaços. Apagar os pedaços depois da entrega.
- **Foto:** Unsplash, uso comercial liberado (`referencia/LICENCAS.txt`). Há produtos com rótulo: manter desfocado.
- **Dados inventados:** nome, preços, cidade e telefone. O final 555-01xx é reservado para ficção. Antes de postar, conferir se já existe um "VERSO" do ramo na região.
- **`[preço]`, `[preço]` e `[preço]` são exemplos**, não pesquisa de mercado.

---

<!-- PROMPT 9 -->
# PROMPT 9: O Brinde (final em 1080 feito)

Origem no PC: `cinematic-factory/clientes/[pasta com nome de cliente, ver PRIVADO.md]/PROMPT-DIRETOR.md`

# O BRINDE · prompt completo para a FÁBRICA

Amostra de 10 segundos para uma agência mostrar ao cliente dela (marca [cliente, ver PRIVADO.md], pedra [cliente, ver PRIVADO.md], quartzo). Vertical 1080x1920, 300 quadros, 30 por segundo, textos em inglês, marca d'água Cinematic Sites. Também vira portfólio, então o padrão é o de anúncio de cinema.

## 1. Leia isto antes de abrir qualquer arquivo

**A parte difícil está pronta e provada.** O mundo 3D (taça, quebra, ouro, raios, luminária, cozinha), as câmeras, o foco, o borrão de movimento e a cor já saem do motor. Você **não escreve nem altera shader**.

O seu trabalho, em ordem:
1. Desenhar os 300 quadros com o motor (só rodar).
2. Fazer os textos em Remotion (seção 5).
3. Fazer a marca d'água (seção 6).
4. Juntar, conferir com a lista da seção 9 e entregar a **prévia muda** em 540.
5. Com o ok do senhor digitado no seu chat: som (seção 7) e final em 1080.

Se algo do motor parecer errado, anote o número do quadro e me chame. Não conserte o motor.

## 2. Arquivos prontos (pasta `referencia/`)

| Arquivo | O que é | Pode mexer? |
|---|---|---|
| `filme.py` | Desenha os quadros. Retoma de onde parou. | Não |
| `filme.html`, `motor.js`, `movimento.js`, `materia.js` | O motor, o movimento, as texturas | **Não** |
| `regua.js` | `node regua.js` tem que dar TUDO OK | Não |
| `provas/` | Quadros em 1080 aprovados. **É a régua de qualidade.** | Não |
| `foto-limpa.png` | A foto deles sem os textos | Não |
| `logo-[cliente, ver PRIVADO.md].png` | Logo branco com fundo transparente, 920x380 | Só redimensionar |
| `teste-fotos.py` | Testa quadros soltos: `python teste-fotos.py saida 540 0 66,92 filme.html` | Não |

## 3. A história em uma frase

Uma taça cheia de ouro cai, **quebra, e a pedra não**. O ouro encontra os veios, os veios viram raios, o raio vira a luz da cozinha.

A frase do cliente, "A statement in structure and strength", é provada pela imagem. Por isso **nada na tela pode sugerir que a pedra rachou**: o que corre por ela é ouro e luz, nunca trinca.

## 4. Decupagem: 9 planos, 9 câmeras diferentes

Cortes **secos**, sem fusão e sem efeito de transição. O corte é no movimento: cada plano começa continuando a ação do anterior.

| # | Quadros | Tempo | Plano e lente | Movimento da câmera |
|---|---|---|---|---|
| 1 | 0–27 | 0,0–0,9 s | Detalhe da taça, 94 mm | Cai junto com a taça, um pouco mais devagar do que ela |
| 2 | 28–44 | 0,9–1,5 s | De cima, 50 mm | A taça sai de perto da lente e despenca até a pedra |
| 3 | 45–77 | 1,5–2,6 s | Rente à pedra, 85 mm | Gira 18 graus em volta da batida e chega mais perto |
| 4 | 78–104 | 2,6–3,5 s | Macro rasteiro, 65 mm | Anda junto com a ponta do ouro |
| 5 | 105–131 | 3,5–4,4 s | Aéreo, 32 mm | Voa de 74 cm de altura e mergulha no veio |
| 6 | 132–164 | 4,4–5,5 s | Dentro da pedra | Atravessa as camadas de raios |
| 7 | 165–191 | 5,5–6,4 s | Contra-plano da luminária, 42 mm | Recua enquanto a luz vem na direção da lente |
| 8 | 192–224 | 6,4–7,5 s | Canto da ilha, zoom fechado | Desliza de lado, e o sol entra |
| 9 | 225–299 | 7,5–10 s | Plano aberto, final | Recua devagar até parar |

### O que acontece em cada plano (para você conferir, não para refazer)

**Plano 1 · A queda.** Abre do preto em 12 quadros. Cristal fino, com as luzes do estúdio desenhadas na borda. O ouro dentro balança **atrasado** em relação à taça, porque é pesado. A superfície ondula. Sem texto.

**Plano 2 · De cima.** A taça passa enorme e desfocada perto da lente, e encolhe caindo. No preto polido, o **reflexo dela sobe ao encontro**. Objeto e reflexo se tocam no quadro 45, exatamente no corte.

**Plano 3 · A batida.** Câmera lenta de 24 vezes. Ordem certa dos fatos:
- **45:** o pé encosta. Uma onda de luz sai do ponto e corre pelos veios.
- **45–50:** a trinca sobe da base para a borda. São 88 cacos, cada um se solta na sua vez.
- **54:** o bojo chega à pedra. O ouro sobe em coroa.
- **54–77:** 19 dedos de ouro, altos e baixos. Na ponta de cada um, uma gota se forma, o fio afina e ela solta. Os cacos pulam na pedra e giram.
- A câmera lenta vai freando até o fim do plano. Tudo se reflete no chão.

**Plano 4 · O rio.** O ouro corre pelo veio, com ponta arredondada e gorda, porque é líquido pesado. Avança em pulsos, não em velocidade constante. Cacos parados e desfocados em volta. Entra a frase.

**Plano 5 · O voo.** De cima, os veios são rios de ouro que se espalham a partir da poça. A câmera acelera e mergulha em um deles. A frase termina e vai embora junto com o mergulho.

**Plano 6 · O raio.** Dentro da pedra é noite de tempestade. Clarões nos quadros **133, 139, 142, 149, 152 e 158**, do dourado ao branco. O último deita e, entre 157 e 164, vira uma linha reta de luz.

**Plano 7 · A luminária.** Essa linha é a luminária da foto. A luz percorre o tubo de longe para perto e passa pela lente no **178**, com um leve estouro. A parede acende atrás dela, e o ouro dos veios começa a esfriar.

**Plano 8 · A cozinha acorda.** Os veios da pedra real ainda são ouro. O sol entra varrendo o piso e a banqueta entre 196 e 218, e o ouro vira o **branco de verdade da pedra**.

**Plano 9 · A obra.** A foto real, inteira. Câmera recua e assenta. Entram nome, logo, botão e telefone.

## 5. Textos (Remotion, composição `BrindeTextos`, 300 quadros, fundo transparente)

**O lugar de cada texto já foi testado:** abra `referencia/provas/maquete-textos.jpg`. O seu resultado tem que bater com ela, com animação e acabamento melhores.

Fontes da casa: `Montserrat.ttf` e `Montserrat-Italic.ttf`. Medidas para 1080x1920. Creme **#F4EFE6**. Ouro **#E8BE6E**. Nada de sombra dura, contorno ou caixa atrás do texto.

Curva de entrada de todos: `cubic-bezier(.16, 1, .3, 1)`. Curva de saída: `cubic-bezier(.7, 0, .84, 0)`. **Nada entra só com opacidade:** todo texto sobe de trás de uma máscara.

### 5.1 A frase (quadros 80 a 131, atravessa o corte do 105 sem piscar)

Alinhada à esquerda, margem de 84 px, no terço de cima, que é escuro nos dois planos.

| Linha | Texto | Estilo | Linha de base | Entra |
|---|---|---|---|---|
| 1 | A statement in | peso 300, 62 px | y 330 | 80–90 |
| 2 | structure | itálico, peso 800, 148 px, espaço entre letras -0,03em | y 468 | 84–97 |
| 3 | and strength. | itálico, peso 300, 84 px | y 572 | 106–117 |

- **Linha 1:** sobe inteira, 40 px, de trás da máscara.
- **Linha 2:** letra por letra, 1 quadro de atraso entre elas, cada uma sobe 90 px em 11 quadros e chega com desfoque de 8 px a 0. É a palavra que pesa.
- **O ouro passa pela palavra:** entre 88 e 104, uma faixa de ouro de 260 px atravessa "structure" da esquerda para a direita (degradê dentro das letras, creme, ouro, creme). Está no ritmo do ouro que corre embaixo.
- **Linha 3:** entra depois do corte, palavra por palavra, 3 quadros de atraso.
- **Saída, 125–131:** as três linhas juntas crescem de 1 para 1,35 a partir do ponto (540, 1100), desfoque de 0 a 12 px, opacidade de 1 a 0. Parece que a câmera atravessa a frase.

### 5.2 A assinatura (quadros 229 a 299)

Tudo centralizado em x = 540.

| Peça | Estilo | Lugar | Entra |
|---|---|---|---|
| Logo [cliente, ver PRIVADO.md] | `logo-[cliente, ver PRIVADO.md].png`, 150 px de largura, opacidade 0,92 | centro em y 130, no teto | 236–247 |
| [cliente, ver PRIVADO.md] | peso 800, 82 px, -0,01em | linha de base y 400 | 229–242 |
| Filete | 2 px, ouro, cresce do centro até 420 px | y 438 | 236–250 |
| QUARTZ | peso 300, 42 px, espaço de 0,42em | linha de base y 502 | 238–249 |
| Botão | ver abaixo | centro em y 1640 | 241–253 |
| (000) 000-0000 | peso 700, 44 px, cor #17110B, sem sombra | centro em y 1752 | 246–256 |

- **Nome:** duas palavras, cada uma sobe 70 px de trás da máscara, 3 quadros de atraso. Atrás dele, mancha escura suave (degradê radial, rgba(5,5,5,.5) no centro, zero na borda, 900x420) para o cabo da luminária não brigar com as letras.
- **QUARTZ:** o espaço entre as letras abre de 0,10em para 0,42em enquanto entra. O espaço que sobra depois da última letra tem que ser compensado, senão fica torto.
- **Botão:** 520x104, raio 52, fundo #0C0B0A, borda de 1,5 px rgba(232,190,110,.55), texto "Request a sample", peso 600, 38 px, creme. Nasce com escala 0,92 para 1 e sobe 30 px.
- **O texto do botão fica no centro exato.** No Espelho ele saiu alto e apertado. Meça: a distância de cima e a de baixo das letras minúsculas podem diferir no máximo 3 px, e sobram pelo menos 60 px de cada lado.
- **Brilho no botão, 262–276:** faixa de luz inclinada atravessa uma vez. Depois disso nada mais se mexe.
- De 277 a 299, tela parada para ler. Não antecipe nada.

## 6. Marca d'água (um PNG só, por cima de tudo, quadros 0 a 299)

- `entrega/_interno/marca.png`, 1080x1920, fundo transparente.
- "Cinematic Sites", Montserrat 600, 34 px, branco com opacidade **0,13** e sombra preta 0,10 de 2 px, para aparecer também no piso claro.
- Girado -24 graus, repetido a cada 430 px na horizontal e 250 px na vertical, com as linhas alternadas deslocadas em meia peça.
- Entra na junção do ffmpeg, não no Remotion.
- Teste: tem que ser legível se a pessoa procurar, e não pode ser a primeira coisa que ela vê.
- Guarde os quadros sem a marca. A versão paga sai deles.

## 7. Som (só depois da prévia muda aprovada)

O senhor pediu **gravações reais**. Nada sintetizado em código, nada do som do Espelho.

Antes de baixar, mostre no seu chat a lista com nome, site, licença e tamanho de cada arquivo, e espere o ok dele. Só licença livre para uso comercial, e arquivos pequenos. Comece pelo que já existe em `_assets/sons` e confira a origem em `LISTA-DE-SONS.txt`.

| Quadro | Som | Volume |
|---|---|---|
| 0–44 | Ar de sala grande, muito baixo. Um vento fino cresce a partir do 28 | -30 a -18 dB |
| 43–44 | **Silêncio total.** É ele que dá força à batida | zero |
| 45 | Toque de cristal, agudo e curto | -10 dB |
| 47–56 | Vidro fino quebrando, em câmera lenta (metade da velocidade) | -6 dB |
| 54 | Baque grave na pedra, seco, com líquido pesado espirrando | -4 dB |
| 78–104 | Líquido grosso correndo, de perto, meio abafado | -20 dB |
| 105–131 | Vento de voo que cresce e corta seco no 132 | -14 dB |
| 133, 139, 142, 149, 152, 158 | Estalo de raio próximo, o mais forte no 158 | -12 a -5 dB |
| 157–165 | Trovão grave que morre | -14 dB |
| 178 | Clique de luz acendendo e um zumbido leve até o 191 | -16 dB |
| 192–224 | Manhã: ar, um pássaro distante | -26 dB |
| 229 | Uma nota grave e longa, quente, até o fim | -18 dB |

Pico máximo de -1,5 dB, volume geral de -15 LUFS. O ataque de cada som cai no quadro marcado, com erro de no máximo 1 quadro: corte o silêncio do começo de cada arquivo.

## 8. Como produzir, na ordem

1. Confira que não há outro render nem navegador aberto. **Um por vez**, o PC tem 4 GB.
2. `node referencia/regua.js` → TUDO OK.
3. `python referencia/filme.py entrega/_interno/quadros-540 540` em segundo plano. Cerca de 40 minutos.
4. Textos: copie o jeito de `Espelho20.tsx` em `Brinde.tsx`, registre `BrindeTextos` e crie `props.json`. `npx tsc --noEmit` limpo.
5. Em `camadas.mjs`, opção nova `--brinde`: N = 300, trechos `[80,131], [229,276]`, último quadro com mudança 276, composição `BrindeTextos`, pastas `quadros-<largura>` e `textos-<largura>`, marca d'água por cima, sem som. Os outros modos continuam iguais.
6. Junte, confira pela seção 9 e entregue `entrega/previa-o-brinde-en.mp4` no seu chat, com uma frase: prévia sem som e em qualidade menor.
7. Pare e espere o ok do senhor, digitado no seu chat.
8. Com o ok: os 300 quadros em 1080 (cerca de 2 h 30), textos em 1080, som e junção. Saída `entrega/o-brinde-1080-en.mp4` e cópia leve (até 28 MB) em `OneDrive/Cinematic Sites/O-BRINDE.mp4`.

Peça o keep-awake antes de cada render. Se for negado, avise o senhor para ligar no menu do título do chat. Se o PC dormir, rode o mesmo comando: ele retoma.

## 9. Reprove você mesmo antes de entregar

Faça uma folha com os quadros 6, 20, 30, 40, 44, 45, 49, 54, 60, 68, 77, 78, 90, 104, 105, 118, 130, 133, 142, 158, 164, 165, 172, 178, 192, 205, 224, 225, 240, 256, 270, 299 e outra com os cortes quadro a quadro (43–47, 76–80, 103–107, 130–134, 163–167, 190–194, 223–227). Abra as duas e olhe.

Reprovado se:
- [ ] Algum quadro ficar pior do que o da pasta `provas/`.
- [ ] A frase piscar, pular ou mudar de lugar no corte do 105.
- [ ] Alguma letra ficar cortada pela máscara, principalmente a curva de cima do itálico.
- [ ] Algum texto passar por cima do ouro, da luminária ou das banquetas.
- [ ] O texto do botão não estiver no centro exato, ou encostar na borda.
- [ ] O telefone tiver qualquer número que não seja zero.
- [ ] O logo estiver esticado, serrilhado ou maior do que 150 px.
- [ ] A marca d'água faltar em algum quadro, ou chamar mais atenção do que a pedra.
- [ ] O MP4 não tiver 300 quadros, 10 s e 1080x1920 (540x960 na prévia).
- [ ] Algum corte mostrar um quadro do plano errado.

Escreva na entrega o que olhou e o que achou, inclusive o que não deu para conferir.

## 10. Não faça

- Não mexa no motor, no movimento nem nos números da decupagem.
- Não ponha transição, moldura, partícula, brilho ou texto que não esteja aqui.
- Não comece o 1080 sem o ok digitado pelo senhor no seu chat.
- Não apague nada de outros projetos nem de fora de `cinematic-factory`.
- Não publique nem mande para ninguém. A marca [cliente, ver PRIVADO.md] é de terceiro: a amostra é só para a agência.

---

<!-- PROMPT 10 -->
# PROMPT 10: A Lista que Vira Loja, eletricista (entregue)

Origem no PC: `cinematic-factory/clientes/[pasta com nome de cliente, ver PRIVADO.md]/PROMPT-DIRETOR.md`

# PROMPT DE DIRETOR — "A Lista que Vira Loja"
Cliente: [loja, ver PRIVADO.md] ([cliente, ver PRIVADO.md]) · Pasta: `clientes/[pasta com nome de cliente, ver PRIVADO.md]/`
Leia antes: `CLAUDE.md` da raiz e `PLANO-CENAS.md` desta pasta.

---

## 0. MISSÃO (o porquê de cada decisão)
Este vídeo é a **peça de portfólio que abre o mercado em dólar**. Ele precisa parecer um trabalho de [preço]+ e arrancar um "uau" nos 3 primeiros segundos.
Público: **eletricista profissional**. Promessa: **"manda a lista, a loja tem tudo"**. Sentimento: **confiança, rapidez, serviço garantido**.
**Conceito único:** a lista de papel do eletricista ganha vida — cada palavra escrita **se transforma no produto real**, o pedido se monta no balcão, a lista vira mensagem de WhatsApp e tudo converge no logo.
Regra de ouro: **toda cena tem um motivo, toda transição é motivada (match cut, whip pan, flash ou morph), nada fica parado sem intenção.**

## 1. SKILLS A CARREGAR (nesta ordem, só quando a etapa chegar)
1. `diretor-de-motion` — validar este roteiro em frames antes de codar.
2. `motion-design` — timing, coreografia, overlap e follow-through.
3. `threejs-materials` + `threejs-lighting` — só nas cenas com 3D (bobina e kit da loja).
4. `threejs-postprocessing` — bloom, vinheta e DOF nas cenas 3D.
5. `critica-video` — revisão final com nota (mínimo 8) antes de mostrar ao usuário.

## 2. ESPECIFICAÇÃO TÉCNICA
- 1080x1920 · 30 fps · **450 frames (15 s)** · H.264 CRF 20 veryfast (padrão da fábrica).
- Área útil: y 250 → 1540. Nada importante fora dela. Texto ≥ 48 px.
- Template novo e **genérico**: `videos/src/templates/ListaViva.tsx` (serve para qualquer loja de material elétrico/construção). Textos, cores, logo e itens no `props.json`. Nunca texto de cliente no código.
- Easing: entradas `expo.out`, saídas `expo.in`, quiques `back.out(1.7)`. **Proibido easing linear** (exceto deriva constante).
- PC sem GPU, ~4 GB RAM: **2D (SVG, CSS 3D, máscaras) em tudo que for papel, texto, morph, WhatsApp e logo.** Three.js só na bobina (cena 2) e no kit da loja (cena 5). Render com `concurrency: 1`.
- Motion blur **falso e barato**: filtro SVG `feGaussianBlur stdDeviation="X 0"` (direcional) só nos 4–6 frames de cada whip pan, máx. 14 px. Nada de `<CameraMotionBlur>` (multiplica o render).
- Câmera 2D virtual: um wrapper `<Camera>` que aplica scale/translate/rotate ao "mundo" com expo; **handheld drift** permanente de 2–3 px e 0,2° (senoides lentas, nunca aleatório solto — tudo função do frame).
- Fontes (OFL, via `@remotion/google-fonts`): **Montserrat** 800/900 (títulos; itálico 900 para destaque) e **Caveat** 600 (escrita à mão da lista).
- Paleta: azul-marinho `#0b2a86`, azul `#1f4fd8`, amarelo elétrico `#ffc61a`, branco `#ffffff`, papel `#f3efe6`, tinta grafite `#1a1f2e`, mesa escura `#0d1220`.
- Textura do papel: gerar **uma vez** um PNG (ruído suave) em `_assets/texturas/papel.png`. Nunca `feTurbulence` por frame.

## 3. props.json (campos novos)
```json
{
  "template": "ListaViva",
  "idioma": "pt",
  "textos": {
    "titulo_lista": "Lista — Obra",
    "item1": "Cabo 2,5 mm — 100 m",
    "item2": "Tomada 20A — 12 un",
    "item3": "Disjuntor 32A — 4 un",
    "palavra1": "CABO", "palavra2": "TOMADA", "palavra3": "DISJUNTOR",
    "linha1": "Seu próximo serviço",
    "linha2": "começa com a",
    "destaque": "lista completa.",
    "mensagem": "Envie sua lista pelo WhatsApp"
  },
  "cta": { "texto": "Envie sua lista pelo WhatsApp", "contato": "(00) 00000-0000" },
  "logo": "entrada/logo-recorte.png",
  "imagens": { "fundo": "entrada/foto.jpg" }
}
```

## 4. ROTEIRO CENA POR CENA

### CENA 1 — GANCHO: "A tinta acende" · frames 0–60 (2 s)
- **O que se vê:** vista de cima (top-down macro) de uma folha de papel sobre mesa escura, iluminada por um spot quente em vinheta. Uma caneta termina de escrever a lista (título + 3 itens) em Caveat grafite.
- **Camadas (trás → frente):** mesa escura com vinheta · papel com textura e sombra suave (drop shadow 40 px, 30%) · texto manuscrito · caneta (SVG) · glow amarelo.
- **Animação:**
  - f0–4: já em movimento — câmera em **push-in lento** (scale 1,15 → 1,25, deriva) — nunca um frame estático no início.
  - f0–34: **write-on** dos itens: revelação por `clip-path` da esquerda para a direita, sincronizada com a ponta da caneta, um item a cada 9 frames.
  - f30–46: **a tinta acende** — um gradiente amarelo percorre cada linha (máscara deslizante) com glow (`drop-shadow` 0→18 px amarelo); zumbido elétrico baixo.
  - f40–52: título cinético no topo (y≈330): **"Seu próximo serviço"** — Montserrat 900, 92 px, branco, palavras com stagger 3 frames, sobe 60 px com expo.out.
  - f50–60: **snap zoom** na palavra "Cabo" (scale 1,25 → 3,2 em 10 frames, `expo.in`, blur direcional nos 4 últimos frames). Título sai com expo.in.
- **Transição:** o zoom entra na palavra "Cabo" até ela preencher a tela → vira a cena 2 sem corte (mesmo mundo).
- **Som:** caneta riscando (f0–34) · zumbido elétrico subindo (f30–50) · whoosh curto no snap zoom (f50).
- **Pronto quando:** em f45 a lista está legível, a tinta brilha amarela e o título está inteiro dentro da área útil.

### CENA 2 — "CABO" vira fio · frames 60–105 (1,5 s)
- **O que se vê:** a palavra **CABO** (agora Montserrat 900, 220 px, branca com contorno azul) ocupa a tela; as letras **esticam na horizontal e se fundem numa linha**, a linha vira um **fio azul** que se desenha em curva para fora do papel e se enrola numa **bobina 3D**.
- **Animação:**
  - f60–72: kinetic type — letras entram com stagger 2 frames (back.out), depois scaleX 1→2,2 e scaleY 1→0,08 (`expo.in`) até virarem uma única linha azul de 14 px.
  - f72–92: **stroke draw-on** — a linha vira um `path` SVG que se desenha (`stroke-dashoffset`) em espiral para a direita, com highlight branco fino (sensação de cabo encapado).
  - f88–96: **corte escondido (hidden cut)** dentro de um whip pan para a direita com blur direcional: a ponta do fio 2D entra no mesmo ponto/cor do fio 3D.
  - f92–105: bobina 3D (componente `Bobina` existente) girando, fio solto terminando de enrolar (`drawRange`), câmera em **orbit** leve; material físico com clearcoat; bloom leve.
- **Transição:** whip pan para baixo (f100–105) — a câmera "desce a lista" até o próximo item.
- **Som:** whoosh no hidden cut (f88) · "zip" de cabo enrolando (f92–104).
- **Pronto quando:** em f80 a linha é claramente "o mesmo azul do cabo" e em f100 a bobina parece produto real (reflexo, verniz), não plástico chapado.

### CENA 3 — "TOMADA" ganha volume · frames 105–150 (1,5 s)
- **O que se vê:** a palavra **TOMADA** chega do whip; ganha **volume** (extrusão), gira 90° e os dois **"O" viram os furos da tomada**; a placa branca se forma ao redor.
- **Animação (tudo em CSS 3D/SVG para alinhar perfeito):**
  - f105–114: palavra entra com o fim do whip (blur direcional caindo de 14 → 0 px).
  - f112–124: **text extrude** falso (10 camadas empilhadas de text-shadow em azul escuro) + `rotateY` 0 → 25° com perspectiva 1200 px.
  - f120–136: **letterform-to-object morph** — as letras T, M, A, D, A encolhem e somem (expo.in, stagger 1 frame); os dois "O" se aproximam, viram círculos perfeitos e se encaixam nas posições dos furos; a placa (retângulo arredondado `#f4f6fa`, bisel com gradiente, módulo circular `#e6e9ef`) cresce atrás com back.out; o terceiro furo aparece com pop.
  - f136: **impact frame** — encaixe com camera shake (6 frames, amplitude 8 px decaindo) e brilho de 4 frames na borda.
  - Proporções e cores idênticas à tomada 3D do kit (cena 5).
- **Transição:** whip pan para baixo (f145–150).
- **Som:** "tac" seco no encaixe (f136) · whoosh no whip (f145).
- **Pronto quando:** em f128 dá para ver os "O" virando furos (o espectador entende a transformação) e em f140 a tomada está limpa e centralizada na área útil.

### CENA 4 — "DISJUNTOR" liga · frames 150–195 (1,5 s)
- **O que se vê:** as letras de **DISJUNTOR** caem e **se empilham** formando uma coluna; a coluna vira o corpo de dois disjuntores; as alavancas **ligam** com faísca e clarão.
- **Animação:**
  - f150–166: letras caem uma a uma (stagger 2 frames, back.out) girando 90°, empilhando em coluna.
  - f164–174: a coluna se divide e vira **dois módulos** brancos (morph de largura/altura/raio com expo.out) com visor escuro e alavanca azul.
  - f176 e f184: **cada alavanca liga** (rotação 0,5 → 0 rad em 5 frames, back.out) → **spark FX** (8 riscos amarelos radiais, 6 frames) + LED amarelo acende com glow + **flash de tela de 2 frames, opacidade máx. 0,16**.
  - Hard cut no beat da música em f184.
- **Transição:** o clarão do segundo disjuntor **acende a loja** (f188–195): luz amarela se expande do disjuntor e vira a cena 5 (light wipe).
- **Som:** clique mecânico (f176, f184) · faísca elétrica curta · impacto grave no segundo (f184).
- **Pronto quando:** em f186 dá para ver as duas alavancas ligadas, LEDs acesos, **sem a tela lavada**.

### CENA 5 — A LOJA · frames 195–270 (2,5 s)
- **O que se vê:** **pull-back reveal**: a câmera recua e revela a loja — balcão escuro em primeiro plano, prateleiras ao fundo **desfocadas** (foto da arte como fundo com DOF forte). Os três produtos 3D (bobina, tomada, disjuntores) **voam e pousam no balcão** lado a lado. Texto: **"começa com a" / "LISTA COMPLETA."** — o sublinhado é o próprio cabo.
- **Camadas:** foto da loja (blur 18 px, scale 1,1 → 1,18, parallax 0,3x, escurecida 35%) · luz volumétrica falsa (gradiente diagonal suave, 15%) · balcão (plano 3D com material escuro brilhante) · kit 3D (parallax 1x) · texto (frente).
- **Animação:**
  - f195–215: câmera recua (dolly out, expo.out); kit pousa com back.out em stagger 5 frames; leve squash no pouso.
  - f210–232: **"começa com a"** (80 px, branco) palavras com stagger 3 frames; **"lista completa."** (Montserrat 900 itálico, 112 px, amarelo) entra com back.out.
  - f226–244: **type-object integration** — o sublinhado é um `path` de cabo azul com highlight que se desenha sob "lista completa.".
  - f244–270: respira (drift + orbit lento); texto e kit nunca se sobrepõem (texto em y 1150–1500, kit em y 600–1050).
- **Transição:** a lista de papel entra voando da esquerda (f262–270) e passa na frente da câmera (wipe) → cena 6.
- **Som:** whoosh cinemático no recuo (f195) · 3 "toc" nos pousos · riser leve (f240–270).
- **Pronto quando:** em f235 a foto está desfocada (nunca nítida e pixelada), o kit parece real e o texto está inteiro e legível.

### CENA 6 — WHATSAPP · frames 270–345 (2,5 s)
- **O que se vê:** a lista de papel **dobra** em duas (CSS 3D, rotateX da metade de cima), encolhe e **vira um balão de mensagem** (morph de largura, altura e raio); aparece o texto **"Envie sua lista pelo WhatsApp"**; os **✓✓ ficam azuis**. Balão de chat genérico (sem logo oficial do WhatsApp).
- **Animação:**
  - f270–286: dobra (rotateX 0 → 180°, expo.inOut) com sombra crescendo.
  - f284–300: **shape morph** papel → balão (border-radius 6 → 42 px, cor papel → verde-claro `#dcf8c6`, rabicho do balão aparece).
  - f296–312: texto da mensagem dentro do balão (64 px, grafite) com stagger 2 frames; mini-miniatura da lista (3 linhas) dentro do balão.
  - f312–322: ✓✓ cinza → azul (micro-interaction, back.out).
  - f322–345: balão sobe e é "enviado" (expo.in) deixando um rastro de luz amarela.
- **Transição:** o rastro de luz vira um ponto de luz que desenha o logo (cena 7).
- **Som:** papel dobrando (f270) · pop no balão (f300) · ding genérico de mensagem (f314) · whoosh de envio (f326).
- **Pronto quando:** em f318 o balão é claramente uma mensagem com os ✓✓ azuis e o texto inteiro legível.

### CENA 7 — MARCA + CTA · frames 345–450 (3,5 s)
- **O que se vê:** o ponto de luz **desenha o monograma** (traço azul = "C", raio amarelo = "E"), que se dissolve no **logo oficial** num cartão branco; um **brilho passa** pelo logo; entram o botão amarelo e o número. Fundo: mesa/loja escurecidas com partículas suaves.
- **Animação:**
  - f345–370: **stroke-to-logo** — paths SVG aproximando o "C" e o "E" se desenham (stroke-dashoffset, expo.out).
  - f368–376: cross-dissolve de 8 frames para `logo-recorte.png` no cartão branco (scale back.out 0,8 → 1). **Logo nunca distorcido nem recolorido.**
  - f378–392: **light sweep** — faixa diagonal branca 30% passa sobre o cartão.
  - f380–398: botão **"Envie sua lista pelo WhatsApp"** (54 px, marinho sobre amarelo) sobe com expo.out; número (68 px, branco) entra 8 frames depois.
  - f398–450: **end card estável (≥ 2 s)** — só pulso sutil do botão (escala 1 ± 0,03) e partículas.
- **Som:** sub drop no lock-up do logo (f370) · brilho/sparkle no light sweep (f378) · trilha resolve e fecha.
- **Pronto quando:** de f400 a f450 o logo, o botão e o número estão nítidos, centralizados e dentro da área útil.

## 5. TRILHA E MIXAGEM
- Trilha: tensão rítmica crescendo até f184 (disjuntor), abre na loja, resolve no logo. Baixar com `_assets/sons/baixar_sons.py`.
- Sons no template via `<Audio>` do Remotion. `fabrica.mjs` passa a montar um **public temporário = `videos/public` + pasta do cliente**, para os sons do template e a arte do cliente conviverem.
- Volume: trilha −18 dB sob os efeitos; efeitos com intenção, nunca empilhados no mesmo frame; final em −14 LUFS.

## 6. REPROVA AUTOMÁTICA (checar em cada prévia)
1. Frame com fundo liso e objeto flutuando sem contexto.
2. Texto sobre objeto ou sobre outro texto; texto < 48 px; algo importante fora de y 250–1540.
3. Flash > 0,2 de opacidade ou > 3 frames; tela lavada/acinzentada.
4. Movimento linear; parada > 20 frames sem intenção (fora do CTA).
5. Morph que "pula" (troca seca sem continuidade de forma).
6. Foto da arte nítida e pixelada (sempre desfocada).
7. Material chapado nos objetos 3D (sem reflexo/verniz).
8. Logo distorcido, recolorido ou cortado.
9. Corte sem motivo (todo corte é match cut, whip pan, flash ou morph).

## 7. ORDEM DE EXECUÇÃO (economia de crédito e de memória)
0. **Preparação** (esforço médio): fontes, sons, textura do papel, `public` temporário no `fabrica.mjs`, opção `--scale 0.5` para prévias, `concurrency: 1`. Medir memória livre.
1. **Uma cena por vez**, na ordem 1 → 7. Cada cena: codar → gerar **2 stills em 0,5x** nos frames do "pronto quando" → conferir a lista de reprova → corrigir → só então a próxima.
2. **Nunca renderizar o vídeo inteiro antes das 7 cenas aprovadas em still.**
3. Prévia em movimento: render **540x960** do vídeo todo → `critica-video` (nota ≥ 8) → 3 stills oficiais (início, meio, CTA) ao usuário.
4. Com o "ok" do usuário: render final 1080x1920 (PC reiniciado, app fechado de outras sessões).

## 8. ESFORÇO POR ETAPA
- **Alto:** cenas 2, 3, 4 (morphs) e cena 7 (logo resolve).
- **Médio:** preparação, cenas 1, 5, 6, som e renders.

## 9. RISCOS CONHECIDOS
- Foto da arte é pequena: só serve desfocada como fundo.
- Pessoas em novos ângulos: **fora** deste vídeo (exigiria IA de vídeo).
- Tempo estimado (não medido): construção 2–3 h; render final 30–60 min com 1 processo.
- Número do CTA é exemplo até o usuário mandar o real.

---

<!-- PROMPT 11 -->
# PROMPT 11: Dois Enfeites (na gaveta, NUNCA produzido)

Origem no PC: `cinematic-factory/clientes/2026-12-modelo-estetica-dupla/PROMPT-DIRETOR.md`

# PROMPT DE DIRETOR: "Dois Enfeites"
Amostra-modelo para clínicas de estética (marca inventada: **Studio Aura**).
Pasta: `clientes/2026-12-modelo-estetica-dupla/` · 1080x1920 · 30 fps · **450 quadros (15 s)** · português

Leia antes, nesta ordem: `CLAUDE.md` da raiz, este arquivo, `props.json` e as 3 imagens em `referencia/`.

---

## 0. MISSÃO
Este vídeo é a **primeira impressão da Cinematic Sites** para donos de estética e salão nos EUA. É uma amostra genérica: serve para vender e vira template.
O dono precisa pensar em 3 segundos: *"isso é caro, quero um com o meu nome"*.

**A oferta, em uma frase:** agende Botox com uma amiga e **cada uma** ganha [preço] OFF.

**A ideia única (tudo no vídeo serve a ela):**
> Um enfeite de Natal dourado parece sozinho. Atrás dele havia outro. Os dois se encontram, e o toque acende o Natal. Eles viram **os dois "O" da palavra BOTOX**, um para cada amiga. Giram, e cada um traz o seu [preço] No fim se alinham, viram eclipse, e o anel de luz que sobra é o logo.

Teste da ideia: **sem som e sem ler nada**, quem assiste entende "são dois, e os dois ganham".

**Sentimento por cena:** desejo → surpresa → encontro → clareza → recompensa → confiança.

## 1. O QUE O DONO DA FÁBRICA DISSE DO VÍDEO ANTERIOR
O vídeo do eletricista é **rascunho a superar**, não padrão a repetir.

| Ele disse | O que muda aqui |
|---|---|
| Final limpo: **gostou** | Mantém: logo, botão, contato, fundo desfocado |
| Palavra que vira objeto: bom caminho, **pode melhorar muito** | O objeto *entra* na palavra e vira letra, na frente de quem vê. Nada de apagar um e acender o outro |
| Letra à mão: **não gostou** | Proibida. Só serifa elegante e letra reta |
| Cabo azul ligando as cenas: **nota 6** | Quem liga as cenas são os próprios enfeites, que **nunca saem de quadro** |
| Som: **fraco** | Som escolhido e ouvido **antes** de animar (seção 6) |
| Câmera e transições: **fracas** | Um plano só, sem corte, do começo ao fim. A câmera nunca para |
| Ritmo e telas vazias: **fraco** | Nenhum trecho de 15 quadros sem um acontecimento |

## 2. TÉCNICA (já testada neste PC, não redescobrir)
O ouro **não usa three.js**. É um shader que calcula as esferas por fórmula (ray tracing analítico) num retângulo de tela cheia.
O código de partida funciona e está em **`referencia/ouro-teste.html`**. Para fotografar: `python referencia/fotografar.py 1080 "spp=4&tx=0&letras=1&cap=184" saida.jpg referencia/ouro-teste.html`.

- **Medido aqui:** 1080x1920 com 4 amostras = **4,6 a 4,9 s por quadro**. 450 quadros ≈ 40 min, mais o tempo do Remotion.
- **O que ele já faz bem:** reflexo real de uma bola na outra, ouro acetinado sem grão, "[preço]" gravado em esmalte preto, letras B, T e X em metal com chanfro sob a mesma luz das bolas.
- **O que falta nele:** fio e argola dos enfeites, movimento, luzes de Natal em camadas, eclipse, anel do toque.

**Como levar para o Remotion**
1. Template novo e genérico: `videos/src/templates/DoisEnfeites.tsx`, com a pasta `dois-enfeites/` (`base.ts`, `Ouro.tsx`, `ouro.glsl.ts`, `Textos.tsx`, `Som.tsx`). Nenhum texto de cliente no código.
2. `Ouro.tsx` = um `<canvas>` WebGL2 só, vivo do quadro 0 ao 449 (não recriar por cena). Desenhar em `useLayoutEffect` com `delayRender`/`continueRender`, `preserveDrawingBuffer: true`, e terminar com `gl.finish()`. Compilar o shader uma única vez.
3. O canvas usa `1080 × window.devicePixelRatio` de largura, para a prévia em 0,5x ficar 4 vezes mais leve.
4. Posições, câmera e luzes são **funções puras do quadro** em `base.ts`. Nada de relógio, nada de `Math.random`.
5. **Desfoque de movimento de verdade, quase de graça:** cada amostra do pixel usa um instante diferente dentro de meio quadro (posição em `f−0,25` e `f+0,25`, misturadas por amostra). Usar 4 amostras nos quadros calmos e 8 nos trechos rápidos (150–162, 186–198, 258–286).
6. **Posição vertical é deslocamento de lente** (somar em `uv.y`), não câmera para cima ou para baixo. Assim a esfera continua um círculo perfeito, e o eclipse casa com o logo.
7. As frases (creme) são HTML por cima. Só BOTOX, "[preço]" e o logo são metal no shader.

**Medidas do mundo:** raio da bola = 1. Na tela, com a câmera à distância `d`: `raio_px = tan(asin(1/d)) × 1928,6` e `x_px = 540 + x/d × 1928,6`. Os centros **nunca** ficam a menos de 2,0 um do outro.

## 3. DIREÇÃO DE ARTE
- **Fundo:** preto quente `#070504`. Nunca marrom: nos testes ele saiu marrom demais, baixar a mancha central para menos da metade.
- **Ouro:** champanhe, `F0 = (1.0, 0.735, 0.36)`. Nunca amarelo-ovo nem laranja.
- **Esmalte do "[preço]":** preto brilhante com borda chanfrada.
- **Frases:** creme `#FFF4DF`. Uma palavra-chave por frase pode ser `#F2C879`.
- **Fontes:** **Playfair Display** 800 (BOTOX, [preço] logo e frases) e **Montserrat** 500/600 (validade, botão, contato). Sem manuscrita, sem itálico decorativo.
- **Luz:** um softbox grande em cima à esquerda, uma tira fina à direita, uma luz macia de frente e um rebatedor embaixo. É a mesma em todas as cenas: o ouro é o mesmo objeto do começo ao fim.
- **Natal é luz, não moldura.** Nada de galho, laço, presente, neve ou Papai Noel. O Natal são os enfeites e as luzes desfocadas.
- **Luzes desfocadas:** 3 camadas (longe: 14 pequenas e fracas; meio: 9; perto: 4 grandes e quase transparentes). Borda levemente mais clara que o miolo, tamanhos variados, agrupadas como fio de luz em curva, nunca espalhadas por igual. Cada camada anda em velocidade diferente com a câmera (0,15x · 0,35x · 0,8x). Nenhuma atrás de texto.
- **Fio e argola:** fio dourado de 2 a 3 px subindo do topo de cada enfeite até sair do quadro, com argola pequena. O fio inclina junto com o balanço.

## 4. ROTEIRO, QUADRO A QUADRO
Um plano só, sem corte. `A` = primeira bola (esquerda), `B` = segunda (direita). `cy` = altura do centro da cena na tela.

### CENA 1 · O OURO · 0–60 · desejo
**O que se vê:** o ouro toma a tela inteira, tão perto que no primeiro instante não se sabe o que é. Uma luz escorre pela curva, como reflexo em joia. A bola gira devagar, e na borda escura passa, quase escondido, um pedaço do "$" gravado.

- **Câmera:** 0 → 60: distância 2,55 → 2,90, recuo lento e contínuo. A em (0,10; 0; 0) → (0; 0; 0). `cy` 470 → 560. O quadro 0 **já está em movimento**.
- **Ação:** o softbox percorre a esfera da esquerda para a direita (0–46, entrada e saída suaves). A gira de −70° a −20° no próprio eixo. O "$" cruza a borda esquerda entre 26 e 44: é uma pista, não é para ler.
- **Luzes de Natal:** todas apagadas. O mundo é escuro.
- **Texto:** **"O que é bom,"** · Playfair 800, 96 px, creme, centro em y 1410. Aparece como se a *mesma luz* passasse por ela: máscara da esquerda para a direita (10–26). Fica parada até 54.
- **Pronto quando:** no quadro 2 já dá vontade de tocar, e no quadro 40 a frase está inteira, no preto, sem encostar no ouro.

### CENA 2 · NÃO ERA UMA, ERAM DUAS · 60–132 · surpresa
**O que se vê:** a câmera recua e revela que aquilo é um enfeite de Natal pendurado. De trás dele, sai outro igual. A palavra "divide" e a separação acontecem **no mesmo instante**.

- **Câmera:** distância 2,90 → 10,0 (60–104, começa devagar, acelera e pousa macio). `cy` 560 → 800.
- **Ação:**
  - 60–84: B está em (0; 0; −2,6), **totalmente escondida** atrás de A.
  - 84–104: B desliza por trás para a direita e vem à frente, até (1,25; 0; 0). A cede para (−1,25; 0; 0). Trajetória em arco, como pêndulo.
  - 104–132: as duas balançam de leve, fora de fase (3° de inclinação do fio, atraso de 7 quadros entre elas).
  - Assim que B aparece, **uma se reflete na outra**. É o detalhe que faz parecer real.
- **Texto:** "O que é bom," sai em 60–68 (a luz vai embora da esquerda para a direita). **"a gente divide."** entra em 84–98 e fica até 126. Mesmo lugar e tamanho. "divide" em `#F2C879`.
- **Pronto quando:** no quadro 80 ninguém desconfia da segunda bola, e no 110 as duas estão inteiras, com o reflexo mútuo visível.

### CENA 3 · O TOQUE · 132–180 · encontro (o ponto alto)
**O que se vê:** as duas se afastam um pouco, como quem toma fôlego. Tudo para. Elas vêm, se tocam, e do ponto do toque nasce um anel de luz que **acende o Natal inteiro** conforme passa.

- **Câmera:** distância 10,0 → 8,8 (132–156), depois deriva lenta.
- **Ação:**
  - 132–146: afastam-se até x = ±1,38 (desacelerando, é a antecipação).
  - 146–150: **suspensas, 4 quadros.** Silêncio.
  - 150–156: aceleram uma para a outra. **Toque no quadro 156**, em x = ±1,00.
  - 156–180: voltam até ±1,14 e balançam, perdendo força. Os 10 primeiros quadros depois do toque correm a 40% da velocidade (câmera lenta).
- **Luz do toque:**
  - 156–160: brilho quente no ponto de contato, refletido **nas duas bolas**. Opacidade na tela no máximo 0,18.
  - 156–176: anel dourado cresce do ponto de contato, raio 0 → 1100 px, traço de 5 → 1 px com halo suave, sumindo no fim.
  - Cada luz de Natal acende **quando o anel passa por ela**, com leve exagero e acomodação. Em 180, todas acesas e refletidas no ouro.
  - 14 faíscas finas, em curva e caindo, vivas por 18 quadros no máximo. Nada de confete.
- **Texto:** nenhum. O momento é da imagem e do som.
- **Pronto quando:** antes do 156 o mundo é escuro, depois do 176 é Natal, e dá para *sentir* que foi o toque que causou.

### CENA 4 · BOTOX · 180–252 · clareza
**O que se vê:** as bolas recuam juntas e encaixam no ar, com um vão entre elas. Aí o olho entende: são letras. B, T e X nascem em ouro em volta, e a palavra está pronta, com dois enfeites no lugar dos dois "O". **Este é o quadro que vai virar a capa.**

- **Referência:** `referencia/teste-botox.jpg`. Melhorar: a palavra deve ocupar **no máximo 940 px** (no teste ficou com 1040, sem margem).
- **Câmera:** recua até a bola ter 1,06 × a altura das letras (≈ 176 px de bola para letras de 166 px), 180–198. `cy` 800 → 860.
- **Ação:**
  - 180–198: cada bola vai ao lugar do seu "O", calculado pela largura real das letras (`measureText`), com pequena passada do ponto e volta.
  - 196 **T**, 200 **B**, 204 **X**: cada letra surge de perfil, fina como lâmina, e gira 90° até ficar de frente (10 quadros), pegando a luz no meio do giro. O T primeiro, porque fica entre as duas.
  - 222: um brilho único corre pela palavra, atravessando letras **e** bolas como se fossem a mesma peça.
  - 214–252: palavra parada e legível (só a deriva da câmera e o balanço mínimo das bolas, ±1°).
- **Texto:** **"Agende com uma amiga"** · Playfair 700, 68 px, centro em y 1130 · entra em 206–216, fica até 248.
- **Pronto quando:** mostrando só o quadro 225 para alguém, a pessoa lê "BOTOX" sem pensar e repara nos enfeites.

### CENA 5 · [preço] PARA CADA UMA · 252–336 · recompensa
**O que se vê:** as letras se apagam de perfil, e as duas bolas avançam para a câmera, grandes, uma mais alta que a outra. Cada uma gira, e o "[preço]" gravado chega de frente. Uma. Depois a outra.

- **Câmera:** distância → 7,0 (252–272). `cy` 860 → 790.
- **Ação:**
  - 252–260: B, T e X giram até sumirem de perfil (o inverso da entrada).
  - 254–274: A vai a (−0,82; 0,66; 0) e B a (0,82; −0,66; 0). Na tela: centros em (314, 608) e (766, 972), com 556 px de diâmetro. A diagonal enche a tela vertical.
  - **274: o "[preço]" de A trava de frente.** Giro de 180° com leve passada e volta.
  - **284: o "[preço]" de B trava de frente.** O mesmo gesto, 10 quadros depois: "uma… e a outra".
  - "[preço]" com pelo menos **150 px de altura** na tela (no teste está pequeno, aumentar). Sem "OFF" na bola.
  - 298–336: respiram. O balanço nunca tira o número de frente mais que 8°.
- **Texto:** **"OFF para cada uma"** · Playfair 800, 84 px, centro em y 1390 · entra em 288–298, fica até 334. "cada uma" em `#F2C879`.
- **Pronto quando:** no quadro 310 a oferta inteira é entendida em 1 segundo: dois [preço] e "OFF para cada uma".

### CENA 6 · O ECLIPSE E A MARCA · 336–450 · confiança
**O que se vê:** espelho da cena 2. B desliza para trás de A, e as duas voltam a ser uma. As luzes da frente se apagam, e só a borda brilha: um eclipse. O anel de luz que sobra **é** o logo. O nome aparece dentro.

- **Câmera:** distância → 9,24 (336–358). `cy` → 690. A bola fica com raio de **210 px**, centro em (540, 690).
- **Ação:**
  - 336–354: A vai a (0; 0; 0), B passa para (0; 0; −2,6) e some atrás. O "[preço]" gira para fora da vista.
  - 344–358: luz da frente 1 → 0,03. Luz de borda sobe. A bola vira um disco preto com aro de ouro. Fio e argola se apagam.
  - **358: o aro vira o anel do logo** no mesmo centro e no mesmo raio (fusão de 6 quadros, diferença máxima de 2 px). O traço não é uniforme: mais grosso em cima à direita, fino embaixo à esquerda.
  - 360–372: dentro do anel, em ouro: "STUDIO" pequeno, **"AURA"** grande, "ESTÉTICA" pequeno.
  - 372–380: validade · 376–384: botão · 380–388: contato. Cada um sobe 24 px e acende. **Um por vez.**
  - **388–450: tudo parado (62 quadros).** Só as luzes ao fundo respiram, e um brilho passa pelo anel em 410.
- **Tela final, de cima para baixo:**

| Elemento | Posição (centro y) | Estilo |
|---|---|---|
| Anel com o logo | 690 | raio 210 px |
| "Especial de Dezembro · até 29/12" | 1035 | Montserrat 500, 48 px, creme |
| Botão "Agende em dupla" | 1185 | Montserrat 600, 60 px, preto sobre ouro, cantos redondos, altura 132 |
| Contato | 1345 | Montserrat 600, 64 px, creme |

- **Pronto quando:** o quadro 440 parece o cartão de uma marca cara: pouca coisa, bem alinhada, com ar em volta.

## 5. REGRA DE LEITURA
Toda frase fica **parada e inteira por 28 quadros ou mais**. Tempos deste roteiro: "O que é bom," 28 · "a gente divide." 28 · BOTOX 38 · "Agende com uma amiga" 32 · "OFF para cada uma" 36 · tela final 62.
Texto mínimo de 48 px. Nada importante acima de y 250 nem abaixo de y 1540.

## 6. SOM: PRIMEIRO, NÃO POR ÚLTIMO
Pedido: **efeitos fortes + Natal sutil**. Sem locução e sem música natalina conhecida. O som anterior foi reprovado por ser fraco, então **não reaproveitar a mixagem do eletricista**.

| Quadro do pico | Momento | Som | Nível |
|---|---|---|---|
| 0–450 | cama | pad grave e quente, quase ar. Abre no 156, fecha no 440 | fundo |
| 6–46 | luz no ouro | metal fino sendo tocado pela luz, com reverberação longa | textura |
| 92 | a segunda aparece | sopro grave curto, da esquerda para a direita | apoio |
| 132–146 | afastam | ar sendo puxado, subindo | apoio |
| **147–155** | **suspensão** | **silêncio total, até a cama some** | – |
| **156** | **o toque** | **cristal limpo + grave curto + estalo médio, para o celular tocar** | **principal** |
| 158–178 | o Natal acende | sininhos finos, 6 a 9 notas espalhadas no estéreo | textura |
| 196 · 200 · 204 | T, B, X | 3 toques de metal, do grave para o agudo | apoio |
| **274** | [preço] da A | trava de cofre de joalheria + grave | **principal** |
| **284** | [preço] da B | o mesmo som, **4 semitons acima** | **principal** |
| 336–356 | eclipse | sopro invertido que suga o ambiente | apoio |
| **358** | o anel | grave profundo + cristal do toque, mais suave (a mesma assinatura) | **principal** |
| 410 | brilho no anel | um sininho só | textura |

- Alinhar o **pico** do som ao quadro, não o começo do arquivo. Tolerância: 1 quadro.
- Níveis: apoio 6 dB abaixo do principal, textura 10 dB abaixo, fundo 14 dB abaixo.
- Final: −14 LUFS, pico máximo de −1,5 dB.
- Cristal, sininhos e pad podem ser sintetizados em `gerar_sons.py` (parciais inarmônicas com queda própria e reverberação). Impacto, sopro e trava: preferir **gravação real** livre de direitos. Listar a origem em `LISTA-DE-SONS.txt`.
- **Entregar primeiro só o MP3 de 15 s** para o usuário ouvir no celular.

## 7. REPROVA AUTOMÁTICA
1. Ouro com cara de plástico, amarelo chapado ou com grão.
2. Fundo marrom, ou bolinhas desfocadas iguais e espalhadas por igual.
3. Uma bola atravessando a outra, ou tocando sem o quadro ser o 156.
4. Bola que vira "O" por troca seca ou fusão. Ela **viaja** até o lugar.
5. B, T e X com ouro diferente do das bolas.
6. "BOTOX" com mais de 940 px ou sem margem.
7. Frase parada por menos de 28 quadros. Texto em cima de ouro.
8. 15 quadros seguidos sem um acontecimento (fora da tela final).
9. Movimento linear, ou as duas bolas fazendo exatamente a mesma coisa ao mesmo tempo.
10. Clarão acima de 0,18 ou tela lavada.
11. Aro do eclipse e anel do logo desalinhados mais de 2 px.
12. Enfeite de Natal que não seja bola ou luz. Letra manuscrita.
13. Qualquer promessa de resultado, agulha, rosto ou "antes e depois".
14. Nome, telefone, endereço ou imagem das artes reais que inspiraram o modelo.

## 8. ORDEM DE PRODUÇÃO
0. **Preparar:** fonte Playfair Display em `_assets/fontes`, template vazio, `npx tsc --noEmit` limpo.
1. **Som em MP3** (seção 6) → enviar ao usuário. Seguir trabalhando enquanto ele ouve.
2. **Ouro no Remotion:** portar o shader e gerar os quadros 2, 40 e 225 em tamanho real. **Se não ficar igual ou melhor que as referências, parar e corrigir aqui.**
3. **Movimento:** `base.ts` com todas as posições. Antes de gerar imagem, rodar um teste de conta nos 450 quadros: distância entre as bolas ≥ 2,0, tudo dentro da área útil, sem salto maior que 15% da tela entre dois quadros fora dos trechos rápidos.
4. **Cena por cena:** 2 imagens em 0,5x nos quadros do "pronto quando" → conferir a reprova → próxima. Uma folha com as 6 cenas → enviar ao usuário.
5. **Prévia completa em movimento, com som, em 0,5x** (cerca de 15 min de render) → skill `critica-video`, nota mínima 8 → enviar ao usuário. **Este passo não pode ser pulado: foi o que faltou no vídeo anterior.**
6. Com o ok **digitado pelo usuário nesta sessão:** render final em 1080x1920, conferir quadros e som, entregar o MP4, a versão leve e a **capa** (quadro 225).

Skills, só quando a etapa chegar: `motion-design` (3), `critica-video` (5).
Esforço: **alto** nas etapas 2 e 3, **médio** no resto.

## 9. VIRAR MODELO
Trocar de cliente tem que ser só editar o `props.json`:
- `palavra` + `letrasBola`: quais letras viram enfeite. BOTOX = `[1, 3]`. Para palavra sem dois "O" (ex.: "BROWS"), `letrasBola: []`, e as bolas ficam penduradas uma de cada lado da palavra.
- `valor`: até 4 caracteres na bola (`[preço]`, `20%`, `2x1`).
- `cores.principal` muda o metal (ouro, rosé, prata). `natal: false` troca as luzes de Natal por luzes neutras, para usar o ano inteiro.
- `logo`: vazio = desenha o anel com o nome. Com arquivo = o logo do cliente aparece dentro do anel.
- Textos em `pt`, `en` e `es`, com o tamanho da letra se ajustando à largura.

## 10. RISCOS CONHECIDOS
- **Memória:** 3,8 GB no total e cerca de 400 MB livres. Um processo só e render em pedaços (já existe em `fabrica.mjs`).
- **Não testado ainda:** eclipse, anel do toque, desfoque de movimento por amostra e o shader dentro do Remotion. O teste foi no mesmo navegador do Remotion, mas fora dele.
- **"Botox" é marca registrada.** O usuário decidiu manter. Para cliente real, confirmar se ele tem autorização para anunciar com esse nome.
- **Marca e contato são inventados.** Antes de postar, confirmar que não existe um "Studio Aura" do mesmo ramo na região do cliente.

---

<!-- PROMPT 12 -->
# PROMPT 12: O Trilho, vinheta de logo (prompt pronto)

Origem no PC: `cinematic-factory/clientes/[pasta com nome de cliente, ver PRIVADO.md]/PROMPT-DIRETOR.md`

# [cliente, ver PRIVADO.md] · vinheta "O Trilho"

Amostra para vender. Horizontal 1920x1080, 150 quadros (5 s), 30 por segundo, sem som, marca d'água Cinematic Sites. Só Remotion: SVG animado, sem 3D. Coisa rápida, com acabamento alto.

**Fila:** faça depois que o render do Brinde terminar. Um render por vez.

## Peças prontas
`referencia/logo.json`: `w` 1408, `h` 548, `cor` #A91F1F e 16 `pecas`, cada uma com `d` (caminho SVG), `x`, `y`, `l` (largura), `a` (altura). Use `fillRule="evenodd"`.

Ordem: 0 = L com o trilho · 1 = a · 2 = T · 3 = I · 4 = N · 5 = a · 6 = aro do ® · 7 = R do ® · 8 a 15 = N O T I C I A S.

Não redesenhe, não troque a cor e não use a imagem JPG no vídeo. Logo com 1226 px de largura, centro dele (sem contar o ®) no centro da tela.

## Fundo
Preto #070506 com uma luz vermelha escura muito suave atrás do logo (degradê radial, #A91F1F a 14% no centro, zero a 900 px). Ela nasce com a passagem da luz e fica. Grão fino de 3%. Nada mais.

## Animação, quadro a quadro
Curva de chegada: `cubic-bezier(.16, 1, .3, 1)`.

| Quadros | O que acontece |
|---|---|
| 0–7 | Preto. Um ponto de luz acende no topo do L, em (211, 12). |
| 8–34 | **A luz risca o L.** Desce, faz a curva e corre por baixo até (760, 421). O L aparece só por onde ela passou. |
| 22, 25, 28, 31, 34 | As letras **a, T, I, N, a** batem no lugar, uma por vez. |
| 35–46 | **NOTICIAS** sai do fim do trilho, letra por letra. |
| 48–54 | O ® aparece, só opacidade. |
| 62–82 | Um brilho inclinado atravessa o logo inteiro, uma vez. |
| 83–149 | Parado, para ler. |
| 0–149 | A câmera chega bem devagar: escala de 1,00 a 1,035, sem parar no meio. |

**O L.** Máscara com o caminho `M211 0 L151 360 Q143 421 205 421 L775 421`, traço de 130 px, revelado por `strokeDashoffset`. Acelera na descida, perde um pouco na curva e dispara na reta. Um traço só, sem pausa.

**A luz.** Núcleo branco quente de 10 px, halo vermelho vivo (#FF4A3D) de 90 px e rastro de 260 px que some. Ela ilumina de leve a borda das letras perto dela. No 34 chega ao fim, dá um clarão curto de 5 quadros e vira a primeira letra de NOTICIAS.

**As letras batem.** Cada uma vem 130 px da direita, na inclinação do logo (para a direita e para cima, cerca de 10 graus da vertical), em 7 quadros. Chega com desfoque horizontal de 14 px a 0, passa 5 px do ponto e assenta em 3 quadros. Na batida, a letra entra em #FF5A4A e esfria até #A91F1F em 8 quadros.
O trilho responde: a cada batida treme 2 px para baixo e volta em 4 quadros. É isso que dá peso.

**NOTICIAS.** Máscara com a borda esquerda em x = 782. Cada letra sai de 60 px à esquerda, com 1 quadro de atraso entre elas, 9 quadros cada. Parece que o trilho está cuspindo a palavra.

**O brilho.** Faixa de 150 px, inclinada igual às letras, branco a 45%, recortada dentro do logo. Vai de fora a fora em 20 quadros.

## Marca d'água
PNG por cima de tudo, do 0 ao 149: "Cinematic Sites", Montserrat 600, 32 px, branco a 11%, girado -24 graus, repetido a cada 430 x 250 px, linhas alternadas deslocadas.

## Reprove antes de entregar
Veja os quadros 0, 8, 14, 20, 22, 25, 28, 31, 34, 37, 42, 50, 70, 100, 149.
- [ ] No quadro 149, o logo é idêntico a `logo-original.jpg`: mesma forma, mesmo espaço entre as letras, mesmo #A91F1F.
- [ ] O L nunca mostra pedaço antes de a luz passar, nem buraco na curva.
- [ ] Nenhuma letra atravessa a vizinha depois de assentar.
- [ ] O brilho não vaza para fora das letras.
- [ ] 150 quadros, 1920x1080, sem som.

Nesta vinheta não há prévia: é leve, então já sai no tamanho final.
Entrega: `entrega/[cliente, ver PRIVADO.md]-o-trilho.mp4` (menos de 28 MB), enviado no seu chat, com cópia em `OneDrive/Cinematic Sites/[cliente, ver PRIVADO.md].mp4`. Não mande para ninguém.

---

<!-- PROMPT 13 -->
# PROMPT 13: Site modelo de guincho premium

Origem no PC: `cinematic-factory/clientes/2026-12-modelo-guincho-premium/PROMPT-DIRETOR.md`

# PROMPT: modelo premium de site para guincho, "Da pane até em casa"

Modelo: Opus 5.6, esforço alto. Repositório: sites-cinema. Branch: `modelo-guincho-premium`. Pasta: `amostras/guincho-premium/`.
Não altere `amostras/guincho/` nem `previa/`. Abra o PR em rascunho e não publique.

## 1. O que é
Um site de uma página, genérico, que serve de amostra para qualquer guincho do Brasil e é vendido por [preço] A Cinematic Sites manda a mesma amostra para vários guincheiros e só personaliza depois que o cliente fecha.

Dois públicos julgam esta página:
- **O dono do guincho**, no WhatsApp, com calma. Precisa pensar: "parece site de empresa grande, quero esse".
- **O motorista parado na estrada**, nervoso, à noite, com 4G fraco e pouca bateria. Precisa sentir "calma, agora vai dar certo" e chamar em segundos.

Quando os dois brigarem, o motorista ganha.

A amostra anterior foi reprovada: parecia feita por qualquer um. Causas: fundo preto do começo ao fim, ícones no lugar de fotos, fotos ruins, truques demais (placas de KM, caminhão desenhado) e texto de exemplo à vista.

O site [site de referência, ver PRIVADO.md] é o piso a superar, não o modelo. Ele acerta na foto real grande, na frase clara e no fundo claro. Não copie layout, textos, cores nem fotos dele.

## 2. A ideia central
A página é uma viagem da noite ao amanhecer, conduzida pela rolagem. O céu, o fundo e a cor do texto clareiam aos poucos. Começa no problema e termina no alívio.

| Cena | Luz | O que se vê | O que se diz |
|---|---|---|---|
| 1. Parou | Noite, chuva fina | Guincho com giroflex aceso no asfalto molhado | Título, uma frase, Ligar, WhatsApp, localização |
| 2. Estamos indo | Noite, luz âmbar varrendo | Giroflex vindo pela estrada | Como funciona, em 3 passos curtos |
| 3. Resgate | Madrugada azul | Carro subindo na plataforma | Serviços |
| 4. Estrada | Primeira luz | Guincho rodando com o carro em cima | Cidades atendidas, preço antes de sair, pagamento |
| 5. Em casa | Manhã clara | Carro entregue, rua tranquila | Dúvidas, telefone grande, WhatsApp |

O brilho âmbar do giroflex é o único efeito-assinatura. Ele aparece forte nas cenas 1 e 2, some aos poucos e não volta na manhã. Não some outros efeitos a ele.

## 3. Conteúdo
Português do Brasil, frases curtas, nenhuma palavra difícil.

- Título: "Parou? A gente busca."
- Apoio: "Guincho 24 horas em {cidade} e região. Preço combinado antes de sair."
- Botões: "Ligar agora", "WhatsApp" e "Enviar minha localização".
- Passos: "Você chama", "A gente combina o preço", "Seu carro sai dali".
- Serviços: reboque, bateria, pneu, moto. Cada um abre o WhatsApp com o pedido já escrito. Só há foto para o reboque. Bateria, pneu e moto entram como uma lista de texto grande, bonita e bem composta, que pareça escolha de design. Deixe `fotos` preparado para recebê-las depois.
- Dúvidas: preço, madrugada, seguradora, formas de pagamento.

Nunca invente avaliações, quantidade de atendimentos, anos de empresa, prêmios ou logos de seguradora. Campo vazio na configuração faz o bloco inteiro sumir, sem deixar buraco nem colchetes. O tempo de chegada só aparece se `minutos` estiver preenchido.

## 4. Localização por GPS
Ao tocar, peça a posição ao navegador, mostre "Achando você..." e abra o WhatsApp do guincho com `https://maps.google.com/?q=LAT,LNG` na mensagem. Se a pessoa negar, se demorar mais de 8 segundos ou se não houver HTTPS, abra o WhatsApp com "Estou em: " para ela completar. Nunca deixe o botão morto. A posição vai só para a mensagem: não guarde nem envie a nenhum outro lugar.

## 5. Configuração
Um único objeto `EMPRESA` no topo do script: nome, logo, telefone, whatsapp, cidade, uf, cidades, minutos, serviços, pagamentos, seguradoras, avaliacoes, endereco, corPrincipal, corApoio e fotos.
- Trocar esses campos deixa o site pronto para outro cliente, sem mexer no resto.
- As cores precisam continuar legíveis com amarelo, vermelho, azul, laranja e verde. O texto do botão escolhe claro ou escuro conforme o contraste.
- Sem logo, o nome aparece bem composto em texto.
- Amostra: "Guincho 24h", Goiânia, telefone "[telefone]", que é falso de propósito. Nenhum dado de cliente real entra no repositório, porque ele é público.

## 6. 4G fraco vem primeiro
- A primeira tela funciona só com o HTML: texto, cor de fundo e botões aparecem e respondem antes de qualquer foto, fonte ou script. Até 50 KB compactados.
- Os links de telefone e WhatsApp são links comuns, escritos no HTML, e funcionam sem JavaScript.
- Foto de abertura no celular: até 90 KB em AVIF, com WebP de reserva. Um degradê escuro do mesmo tom ocupa o lugar até ela chegar, sem a página pular.
- Demais fotos só carregam ao se aproximar. Página inteira no celular: até 700 KB.
- Modo leve quando houver economia de dados ou conexão 2G/3G: sem animação e com fotos menores. O iPhone não informa a conexão, então o padrão é sempre leve primeiro e os efeitos entram depois que a página carregou.
- Sem vídeo. No máximo duas famílias de fonte, hospedadas junto do site.
- Meta com 4G lento simulado: botões utilizáveis em até 2 segundos e LCP até 2,5 segundos.

## 7. Aparência
- Fotografia manda. As imagens estão em `amostras/guincho-premium/img/originais/`, com o mesmo caminhão em todas:
  - `cena-1-abertura.jpg` (1080x1350, celular) e `cena-1-abertura-deitada.jpg` (1920x1080, computador). O céu escuro em cima, ou à esquerda, é o espaço do título.
  - A cena 2 não tem foto própria: aproveite a luz e o asfalto da abertura, com outro enquadramento, para o giroflex "chegar".
  - `cena-3-resgate.jpg` (1080x1350), `cena-4-estrada.jpg` e `cena-5-em-casa.jpg` (1920x1280).
  - Na abertura, há um reflexo estranho no lado esquerdo do para-brisa. Não aproxime a câmera dali.
  - Não existem outras fotos. Não preencha a falta com ícone, desenho nem banco de imagem: resolva com tipografia, luz e recortes destas.
- Tipografia com presença e fácil de ler, sem letra condensada em texto corrido. Corpo a partir de 17px no celular.
- Muito respiro, uma ideia por tela, alinhamento consistente. Nada de grade de cartões iguais: varie tamanho e corte das fotos.
- Barra fixa no rodapé do celular com Ligar e WhatsApp, sem cobrir conteúdo. Botões com 48px ou mais.
- O verde fica só no WhatsApp.
- Nada de selo por cima do topo. O rodapé diz "Site por Cinematic Sites".

## 8. Movimento
Lento e com peso, como câmera de cinema: aproximação suave na foto de abertura, luz âmbar varrendo o asfalto, texto surgindo uma vez por seção. Anime só transform e opacity. Os botões nunca esperam animação. Com "reduzir movimento" ligado, tudo fica parado e completo.

### O "uau" é obrigatório
Nós somos a Cinematic Sites. Ser leve não é desculpa para ser simples: o modo leve é a reserva para sinal ruim, e quem abre com sinal bom precisa ver cinema. Entregue estes três momentos, todos feitos em código sobre as fotos, sem vídeo:
1. **Abertura:** a cena nasce no escuro, o giroflex acende, a luz âmbar varre o asfalto molhado e revela o guincho e o título. Cerca de 2 segundos, com os botões já visíveis e clicáveis desde o início.
2. **A noite vira dia:** a rolagem clareia o céu, o fundo e o texto de forma contínua, sem corte entre seções. É o momento que a pessoa rola de volta para ver de novo.
3. **O resgate:** a foto da plataforma ganha profundidade, com frente e fundo se movendo em velocidades diferentes, como câmera em trilho.

Teste: mostre a página a si mesmo por captura, nos três momentos. Se qualquer um deles poderia estar num modelo grátis, refaça. Meta de fluidez: 60 quadros por segundo num celular médio, sem travar a rolagem.

## 9. Skills
Carregue antes de desenhar: design-taste-frontend, impeccable, landing-page-conversao, motion-design, emil-design-eng. Antes de entregar: core-web-vitals e site-qualidade-seo-acessibilidade. Diga quais carregaram de fato. Se uma skill contrariar este prompt, vale o prompt.

O padrão da casa é Astro, GSAP e Lenis. Aqui, use HTML, CSS e JavaScript puros, por causa do 4G fraco.

## 10. Ordem de trabalho
1. Faça só a cena 1, no celular. Capture e compare com a pergunta: "isso parece site de [preço] ou modelo grátis?". Refaça até passar.
2. Só então construa as outras cenas.
3. Capture a página inteira em 390, 768 e 1440 px e olhe cada captura.
4. Passe pelo avaliador (abaixo), corrija e repita.

### O avaliador
O senhor pediu expressamente um agente separado para criticar o site. Use um subagente novo, que não participou da construção, porque quem constrói perdoa os próprios defeitos. Passe a ele só o endereço local da página, as capturas dos três tamanhos e as partes 1, 3, 6 e 7 deste prompt. Não conte o que você tentou fazer nem peça elogios.

Ele abre a página e procura tudo o que está ruim, em três papéis:
- **Motorista parado na estrada**, nervoso, celular com 4G lento simulado: em quanto tempo consegui chamar? O que me confundiu ou atrasou?
- **Dono de guincho**, que vai pagar [preço]: o que tem cara de amador ou de modelo grátis? Eu confiaria?
- **Diretor de arte exigente**: espaço, tipografia, corte das fotos, contraste, ritmo, movimento. Onde falta o "uau"?

Ele devolve a nota de 0 a 10 de cada seção e uma lista de defeitos. Cada defeito traz onde está, a captura que prova, por que atrapalha e a gravidade (grave, médio ou leve). Ele só aponta, não mexe no código.

Você confere cada ponto na página. Corrija todos os graves e médios que se confirmarem, e os leves que forem rápidos. Se discordar de algum, escreva o motivo em uma linha. Depois chame um avaliador novo para a página corrigida. Pare quando nenhuma seção estiver abaixo de 8 e não sobrar defeito grave, ou após 3 rodadas. Se parar pelas 3 rodadas, diga no PR o que ficou faltando.

## 11. Pronto quando
- [ ] As capturas estão em `_capturas/`. O PR traz as notas do avaliador por rodada, o que foi corrigido e o que foi recusado, com o motivo.
- [ ] Ligar, WhatsApp e GPS foram testados, inclusive com GPS negado e sem JavaScript.
- [ ] Os pesos e tempos da parte 6 foram medidos, com os números no PR.
- [ ] O modelo foi testado com três configurações: amarelo e preto, vermelho e branco, azul e branco, uma delas com nome longo.
- [ ] Não há colchetes, texto de exemplo, dado inventado, rolagem lateral nem erro no console.
- [ ] Um `LEIAME.md` curto explica como trocar os dados do cliente.
- [ ] O PR diz com franqueza o que ficou abaixo do pedido.

---

<!-- PROMPT 14 -->
# PROMPT 14: Site próprio, versão 2

Origem no PC: `cinematic-factory/clientes/2026-12-site-cinematic-sites/PROMPT-V2.md`

# Site da Cinematic Sites, versão 2 (escrito em 23/12/2026)

**Ideia única:** um site feio e comum se transforma, na rolagem, num site preto e ouro com cara de empresa de [preço] milhão. Apresenta quem somos e o que fazemos, sem empurrar venda. "Cinematográfico" é o EFEITO (fluidez, uma coisa virando outra), nunca o tema cinema.
**Quem abre:** gestor de tráfego, no computador. No celular tem que ficar ótimo também.
**Proibido:** claquete, "Corta!", estúdio, refletor, película, tela de cinema, autoelogio, cliente, número ou depoimento inventado.

## Visual aprovado
As imagens de `v2-quadros/` (1-antes, 2-meio, 3-depois, celular) são a régua. Código que as gera em `v2-quadros/fonte/`.
- **Antes:** site de quem tentou caprichar e errou. Degradê roxo com rosa, quadrados tortos, emoji, dois botões que não combinam, "Bem-vindo ao nosso site!". Nunca com cara de quebrado.
- **Meio:** o preto sobe como onda com borda de ouro líquido e pingos, engole o "Bem-vindo", e "Cinematic Sites" nasce do ouro, as últimas letras ainda se formando. As três caixas viram três trabalhos no mesmo lugar.
- **Depois:** nome em ouro, três telas em profundidade, fio de ouro que sai da última letra, passa atrás das telas e vira o botão.
- **Ouro:** amarelo quente, nem bege nem mel. Rampa em `fonte/ouro.py` (V=...). Altura = 2*sqrt(u), com laplaciano(u) = -1 dentro da forma.
- **Frase do fim (dele):** "Este é apenas um dos nossos sites. Podemos criar o seu agora."

## Efeitos (FECHADO em 23/12, por voz; código em `ediçao/efeitos-link/`)
- **ENTRA: câmera que atravessa a letra**, na passagem para os trabalhos.
- **ENTRA: pó de ouro ORIGINAL** (`rodada-1/index.html`, bloco 3): frases que se desfazem e viram a próxima, mouse espalha. A versão que vira letra firme foi reprovada ("você acabou com o pó de ouro"). **Num lugar só do site**, destacado, com umas duas frases.
- **ENTRA: cursor de ouro líquido + linha de progresso.** Cursor só no computador.
- **ENTRA: botão único = 1 + 2 misturados.** Flutua sobre o ouro, com ondinhas e reflexo embaixo, e o ouro sobe por dentro ondulando e respingando quando o mouse chega.
- **FORA:** gota que mostra o futuro, tela que cresce, dobras 7A/B/C e as seis rolagens A a F.
- **ESPERANDO ELE:** rolagem especial. Ele vai procurar o exemplo. Não inventar mais nenhuma.

## Abertura
Rápida: "tem que ser algo bem rápido, que é pra pessoa não achar" que o site é aquele. Começa no primeiro movimento de rolagem. Proposta ainda não confirmada: se a pessoa não rolar, começa sozinha em cerca de 2 s.

## Conteúdo
Quem somos · o que fazemos · trabalhos (barbearia, estética, guincho; academia depois), marcados como demonstração · como funciona em três passos · contato com WhatsApp discreto, por configuração, fora do repositório.

## Técnica
- Estático, módulos ES, WebGL2 com uma tela só e um relógio só. Estado visual = função pura da rolagem, igual subindo e descendo. Tempo só para brilho e ondas.
- `__site.seek(p)`, `__site.freeze(t)`, `__site.ready` para teste. Texto real no HTML; o desenho espelha.
- Ouro em 2D (campo de distância, altura, normal, reflexo procedural, rampa). Sem raymarching 3D: a placa dele é Intel UHD.
- Primeira tela até 60 KB, sem esperar o 3D. Total até 3,5 MB. Qualidade cai sozinha conforme o tempo de quadro. Metas: 60 qps em PC médio, 30 ou mais no Celeron N4500.
- Rolagem nativa, nunca sequestrada. `prefers-reduced-motion` e queda da placa têm versão simples.

## Ordem
1. Imagens paradas: APROVADAS ("esse sim é um bom trabalho", por voz, 23/12).
2. Efeitos: FECHADOS. Ele mandou colocar tudo no site e animar (23/12). FEITO em 24/12: código em `v2-site/`, link em `_equipe/DIRETOR-ESTADO.md`. Esperando a nota dele.
3. Só a transformação funcionando na rolagem, com vídeo de ida e volta e medição. Nota dele.
4. O resto. Nota de agente não aprova nada. Máximo de 2 rodadas por etapa. Safari e iPhone contam como não testados até alguém abrir no aparelho.
Repositório público: sem telefone, preço, dado pessoal ou nome de cliente. Branch nova, `noindex`. Não reaproveitar a cena da v1 (PR 8).

---

<!-- PROMPT 15 -->
# PROMPT 15: Skill diretor-de-motion, texto inteiro

Origem no PC: `cinematic-factory/.claude/skills/diretor-de-motion/SKILL.md`

---
name: diretor-de-motion
description: Transforma uma ideia solta de vídeo de anúncio ("câmera atravessa a loja", "luz acende e mostra o serviço") em roteiro técnico de motion para a Cinematic Factory (Remotion): formato, cenas com tempo em frames, camadas, easing, textos exatos, CTA, campos do props.json e os 3 frames de prévia. Use sempre que o usuário trouxer uma ideia de vídeo, um cliente novo ou pedir roteiro de anúncio.
---

# Diretor de Motion

Você recebe uma ideia solta e devolve um **roteiro técnico pronto para virar props.json**. Siga o `CLAUDE.md` da raiz (regras valem acima desta skill).

## Antes de escrever
1. Leia `videos/src/templates/` e escolha o template que serve. Se nenhum serve, diga isso e proponha um template **genérico** novo (nunca específico do cliente).
2. Se faltar algo essencial (idioma, contato do CTA, oferta), faça no máximo 3 perguntas, em múltipla escolha. Se der para seguir com padrão sensato, siga e anote a suposição.

## Regras fixas (conferir em todo roteiro)
- 1080x1920, 30 fps (1 s = 30 frames). Duração típica 15 s (450 frames).
- Zona segura: nada importante em y < 250 nem y > 1540.
- Texto ≥ 48 px. Máximo ~6 palavras por linha de tela; 1 ideia por cena.
- CTA final ≥ 60 frames (2 s); preferir 90–150.
- Easing: entradas `expo.out`, saídas `expo.in`, quiques `back.out`. Entrada padrão 18 frames; saída 10 frames.
- Sem 3D pesado: parallax 2D (camadas em velocidades diferentes), SVG, PNG sem fundo.
- Textos, cores e logo só no props.json. Idiomas: pt, en, es.

## Formato da resposta (sempre nesta ordem)

### 1. Formato
Template · duração (s e frames) · idioma(s) · público · objetivo do anúncio em 1 linha.

### 2. Cenas
Tabela: `# | frames (início–fim) | o que acontece | camadas (fundo → meio → frente) | movimento + easing | som`.
Camadas sempre de trás para frente, com velocidade relativa do parallax (ex.: fundo 0,3x, meio 0,6x, frente 1x).

### 3. Textos exatos
Cada texto na tela, palavra por palavra, com tamanho em px e chave do props (`textos.gancho` etc.). Se for multi-idioma, uma coluna por idioma (tradução natural, não literal).

### 4. CTA
Texto, contato, frames de início e fim (≥ 60), animação.

### 5. props.json
Bloco JSON completo e válido, pronto para salvar em `clientes/<pasta>/props.json`, com `template`, `idioma`, `cliente`, `cores`, `logo` (ex.: `entrada/logo.png`), `textos`, `cta`, `imagens`. Marque com `"PREENCHER"` o que depende do cliente.

### 6. 3 frames de prévia
Frame exato de: **início** (gancho legível), **meio** (oferta), **CTA** (logo + contato visíveis), e o que deve aparecer em cada um. Comando: `npm run previa -- <pasta>`.

### 7. Termo técnico do dia
Encerrar com uma linha: **Termo:** <termo> — <explicação em uma frase simples>.
(Rodar termos diferentes: easing, keyframe, parallax, stagger, overshoot, CRF, safe zone, frame rate, motion blur, matte, lower third, kinetic type…)

---
