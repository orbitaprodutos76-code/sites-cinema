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
