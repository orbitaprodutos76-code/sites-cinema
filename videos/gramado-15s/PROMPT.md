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
