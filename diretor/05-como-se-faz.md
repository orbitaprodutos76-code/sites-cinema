# 05. Como um vídeo é feito, do zero ao arquivo final

Há **dois caminhos**. O da nuvem é o atual. O do PC é o antigo e só existe no computador dele.

## A. Caminho da nuvem: Blender em código
### Programas e versões [MEDIDO]
Ubuntu, 4 núcleos, 16 GB, sem placa de vídeo · Python 3.13 em ambiente próprio · `bpy==5.3.1` (Blender como módulo, Cycles na CPU, redutor de ruído do próprio Blender) · numpy 2.5.5 · pillow 13.0.0 · fonttools 4.69.1 · brotli 1.2.1 · openexr 3.5.5 · opencv-python-headless 5.1.0.95 · ffmpeg pelo apt.

`videos/gramado-15s/grua/prepara.sh` instala tudo em 1 min 30.

### A regra de ouro
**Todo movimento é função do quadro, em um arquivo Python só** (`movimento_grua.py`, `movimento_voo.py`). Câmera, letras, luz e tempo saem dali. Cena, montagem e conferência importam dali. Nunca digite número duas vezes, nunca ajuste a olho no Blender, não existe `.blend`.

```python
def liga(t): t = clip(t, 0, 1); return t*t*t*(t*(6*t-15)+10)     # curva suave, sem tranco
# soma de trechos (inicio, fim, quanto anda): cada movimento comeca onde o anterior parou
```

### Do zero ao final
1. **Ideia em uma frase e emoção em uma palavra.** Ok dele.
2. **Movimento em números** e um programa-régua que acusa tranco, câmera batendo em parede e texto cortado.
3. **Rascunho em movimento**, 360 a 480 px, poucas amostras, cerca de 1 h. Ok dele. **É a etapa que decide.**
4. **Três imagens bonitas** no tamanho final. Ok dele. Tempo por quadro medido ali.
5. **Final em lotes**, retomável. 6. Conferência de emendas. 7. Entrega.

### Comandos do jardim (pasta `videos/gramado-15s/grua/`)
```bash
bash prepara.sh                                   # maquina vazia pronta
bash previa.sh                                    # 450 quadros em 360x640
python cena_grua.py A 360 16 0-289                # mundo seco
python cena_grua.py B 360 16 237-390              # mundo verde
python junta_grua.py 360 0-449                    # mistura, ceu, nevoa, texto, cor
python folha_grua.py saida.jpg 6 0,60,120,180     # quadros lado a lado
python confere_grua.py 360                        # margem de texto e tranco
bash final.sh 1        # ate 4; cada parte numa maquina, ou uma depois da outra
LARG=360 AM=8 DE=100 ATE=103 REMOTO=/repo bash final.sh 1     # teste sem alta
bash junta_final.sh saida.mp4                     # busca os blocos, une, procura emenda
```
- **Partes:** 0–119, 120–239, 240–309, 310–449. Blocos de 10 quadros. Seco vai até 289, verde começa em 240, nome parado no 390.
- **Amostras:** base 32 em 1080. `am*4//3` antes do quadro 60, `am*2` do 373 em diante, 96 no quadro 390.
- **Arquivo:** blocos em `libx264 -preset slow -crf 14`; junção em crf 16, cor bt709, `faststart`. Resultado: 74 MB.
- **Cache:** cada passada de cada quadro fica em `cache/`. Quadro pronto é pulado. O cache do final antigo (6,6 GB) só existe na máquina da sessão do storyboard.

### Comandos da pintura
```bash
bash lotes_voo.sh 0-449                           # rascunho do voo inteiro
python cena_voo.py 360 0 0-449 8                  # largura, amostras (0 = padrao), quadros, minutos
python monta_voo.py 360 0-449 && python folha_voo.py saida.jpg 6 0-435/15
python confere_voo.py 360 && python regua_voo.py
```
Voo: 8 amostras na varanda, 12 no jardim, luz rebate 1 vez nas superfícies foscas e 4 no total, semente `1000 + quadro`.
Versão antiga: `python sequencia.py LARG AMOSTRAS etapa`, com etapas `pano fundo gota rua fita monta video`.

### Truques que valem
- **Preto e branco é máscara na montagem**, não material. Uma passada chamada `cor` diz onde a tinta já chegou.
- **Seco e verde são dois mundos iguais** fotografados com a mesma câmera, misturados por touceira.
- **Céu é panorâmica à parte**, fotografada uma vez, que gira com a câmera.
- **O que está fora de foco** sai em meia resolução.
- **Cor, granulado, vinheta e lente** entram uma vez só, no fim, em luz linear antes disso.
- **Sombra de gente** é silhueta desenhada em metros (`pintura-15s/sombra/silhuetas.py`), que só projeta sombra.

### Trocar o cliente
| Filme | O que muda | O que refaz |
|---|---|---|
| Jardim | `videos/gramado-15s/props.json`: nome, logo, telefone | quadros 373 a 449. Nome com mais de 9 letras quebra em 2 linhas |
| Pintura antiga | `props.json` | só a montagem 2D, minutos |
| Voo | `props.json` | aviso da porta (0 a 98) e o fim |

**[OPINIÃO]** Todo filme novo deveria ter nome e telefone fora do 3D.

## B. Caminho do PC: Remotion e WebGL (só no computador)
Windows 11, 2 núcleos, 3,8 GB. Node 24.22.1, npm 11.19.1, Remotion 4.0.549, React 18.3.1, three 0.170.0, @react-three/fiber 8.17, zod 3.22.3, TypeScript 5.6.3, Python 3.12.10, ffmpeg 9.0.2. **GSAP** foi usado em sites, não nestes filmes. Blender não está instalado lá.

```bash
npm run previa -- <pasta>                         # 3 imagens: inicio, meio, fim (--scale 0.5, --so 45,58)
npm run render -- <pasta>                         # --trecho 60-260, --retomar
node camadas.mjs <pasta> <largura> <som>          # mundo em PNG + textos + som; --filme20, --brinde, --refazer, --so-textos
python clientes/<pasta>/referencia/mundo-filme.py <saida> <largura>
```
- 1080×1920, 30 qps, H.264, crf 17 a 20, blocos de 30 quadros, um processo, `--gl=swangle`, volume em −14 LUFS.
- Constantes em `videos/src/padrao.ts`: topo livre 250, base livre 380, texto mínimo 48.
- Cliente novo = nova pasta com `props.json`. O molde nunca é copiado.
- Apoio: `folha.py` e `tira.py` (quadros lado a lado), `mixar.py`, `som_*.py`, `logo_nitido.py`, `gerar_voz.py`, `transcrever_voz.py`.

## C. Reel da Body Gym: navegador na nuvem
Playwright abre `render.html`, desenha quadro a quadro em canvas, ffmpeg junta. Scripts em `clientes/body-gym-video/nuvem/src/`, ramo `cliente/body-gym`: `timeline.py`, `render.html`, `render.js`, `voz.py`, `mix.py`, `qa.sh`.

## D. Cada script da nuvem
Caminhos a partir de `videos/`, no ramo `claude/ecstatic-cray-b845mc`. A descrição é a que está escrita dentro do próprio arquivo.

| Script | Para que serve |
|---|---|
| `gramado-15s/adapta.py` | Liga esta pasta nas pecas prontas de ../mundo-se-dobra, sem editar nenhuma. Tudo o que muda de la para ca esta aqui. |
| `gramado-15s/aerea.py` | Cena 5: o bairro visto do alto (uma vez) e o nome em cerca viva (uma vez por cliente). python aerea.py fundo 540 64 / python aerea.py nome 540 64 'TALLOWBRIDGE & SONS' |
| `gramado-15s/arvores.py` | Arvore por galho: o mesmo esqueleto serve pelado (quintal morto) e com folha (quintal novo). A copa sai dos galhos, por isso tem buraco. |
| `gramado-15s/balanco/bancada.py` | Bancada: olha o cachorro sem quintal. python bancada.py barro/pelo saida.jpg pose vista [larg] [fios] |
| `gramado-15s/balanco/cachorro.py` | O cachorro do filme, feito em codigo: esqueleto, musculo, pele e pelo fio a fio. Medidas em metros, corpo em repouso de frente para +x, origem no chao embaixo do peito, 55 cm no ombro. Nada baixado. |
| `gramado-15s/balanco/escultura.py` | Esculpir por conta: volumes simples presos a ossos, fundidos com dobra macia, e a pele tirada do resultado. So numpy. |
| `gramado-15s/balanco/pelo.py` | Veste o cachorro: pele, pelo fio a fio com direcao e comprimento por regiao, olho, nariz, coleira. Tambem a bolinha. |
| `gramado-15s/balanco/provas.py` | As quatro provas do cachorro no quintal do filme, sem balanco. python provas.py N LARG AMOSTRAS quadro inteiro (N = 1 deitado, 2 correndo de frente, 3 em pe, 4 correndo de lado) python provas.py N LARG AMOSTRAS perto recorte so do cachorro; LARG e a largura do quadro inteiro python provas.py N LARG AMOSTRAS solto cachorro recortado em PNG transparente e a sombra em outro PNG |
| `gramado-15s/balanco/referencia/animatico_balanco.py` | Rascunho em movimento, com formas simples. python animatico_balanco.py f0 f1 pasta (cenas 1 e 5 saem da previa pronta) |
| `gramado-15s/balanco/referencia/movimento_balanco.py` | O BALANCO, 15 s. Todo o movimento em funcao pura do quadro f. Metros; x para a casa, y para a esquerda, z para cima. 30 fps, quadros 0 a 449. So precisa de numpy. No Blender e na montagem: importar daqui, nunca refazer numero a olho. |
| `gramado-15s/bordas.py` | Acha camada cortada pela propria janela: coisa visivel encostada na beira que nao e a beira do quadro. python bordas.py LARG [limite] |
| `gramado-15s/camera_anda.py` | Quanto custa por quadro ter a camera andando de verdade dentro do quintal, sem placa parada. python camera_anda.py A/B LARG A = seco, B = verde. Tres quadros seguidos: o primeiro paga a montagem, os outros sao o preco real |
| `gramado-15s/cliente.py` | Troca o cliente: le um props.json, renderiza so o nome em cerca viva e monta o quadro final da cena 5. python cliente.py props.json [LARG] [AMOSTRAS] [forcar] -> cache/cliente_<nome>_<larg>.jpg As cenas 1 a 4 e o fundo aereo nao sao tocados. Nome que nao cabe com letra de 90 px para e avisa ('forcar' segue mesmo assim). |
| `gramado-15s/confere.py` | Mede o que da para medir: casa igual nos dois mundos, verde contra a prova, letra contra o chao. python confere.py 540 |
| `gramado-15s/cortador.py` | O cortador: profissional, de andar atras, sem marca. Local: x para a frente, y para a esquerda, z para cima; 2,0 x 1,3 x 1,1 m. |
| `gramado-15s/final.py` | Montagem da cena 5: fundo + nome que floresce + textos. python final.py 440 540 props.json saida.jpg |
| `gramado-15s/final.sh` | Final mudo em 1080, em duas filas de lotes de ate 8 min. Rodar de novo continua de onde parou. ./final.sh a placas e gota ./final.sh b letreiro, cortador e ar ./final.sh monta os 450 quadros e o arquivo |
| `gramado-15s/folha.py` | Folha com as imagens de prova numeradas, a gota aprovada no comeco. python folha.py |
| `gramado-15s/foto.py` | Fotografa as camadas do filme. python foto.py placa A 540 64 [cinza,ouro] |
| `gramado-15s/gota15.py` | Cena 1, so para medir: a cena antiga vira uma panoramica e um fundo desfocado (uma vez); o quadro tem apenas folha e gota. python gota15.py cenario 1080 / python gota15.py quadro 1080 64 |
| `gramado-15s/gota_anima.py` | Cena 1, quadros 0 a 59: a gota incha, solta no 27, cai em camera lenta e bate no 56. python gota_anima.py pano/fundo/gota/perto LARG [minutos] retomavel: quadro pronto nao e refeito pano o mundo visto do lugar da gota, em duas alturas (uma vez) fundo o quintal desfocado atras dela: um quadro parado (0 a 27) e a queda (28 a 43), em meia resolucao porque ja esta fora de foco gota folha e gota com fundo transparente, 0  |
| `gramado-15s/grua/adapta_grua.py` | Caminhos e pecas para a montagem, sem carregar o mundo 3D. |
| `gramado-15s/grua/cena_faixa.py` | (sem descrição no arquivo) |
| `gramado-15s/grua/cena_grua.py` | A camera nova dentro do quintal de verdade: um mundo montado uma vez, a camera e o que se mexe trocados a cada quadro. python cena_grua.py A 360 16 0-289 A = seco no ceu cinza (quadros 0 a 289) python cena_grua.py B 360 16 237-390 B = verde no sol (237 a 390). Na virada, os dois sao fotografados e a montagem mistura Todo numero de camera, tempo e texto vem de movimento_grua.py. Quadro ja feito e pulado: se cair, rode |
| `gramado-15s/grua/ceu_grua.py` | Fotografa os dois ceus uma vez so, em pedaco de panorama (a camera nunca gira para os lados). python ceu_grua.py |
| `gramado-15s/grua/confere_grua.py` | Confere os 450 quadros prontos: python confere_grua.py [360] 1) margem: onde caem, na tela, os pixels das letras de verdade (nao so a conta) 2) tranco: quadro que muda muito mais que os vizinhos |
| `gramado-15s/grua/emenda.py` | Procura emenda: compara a mudanca entre quadros vizinhos em cada junta de bloco com a dos quadros em volta. python emenda.py video.mp4 pasta_dos_blocos primeiro |
| `gramado-15s/grua/final.sh` | final.sh PARTE renderiza uma das 4 partes do filme em 1080x1920. SO RODAR COM A APROVACAO DO DONO DO PROJETO. Trabalha em blocos de 10 quadros. Cada bloco pronto vira um mp4 de alta qualidade e vai para o ramo da parte (partes.sh). Se cair, rode de novo, nesta maquina ou em outra: ele le o ramo, pula os blocos que ja estao la e continua. Nao usa nada das outras partes. Antes: bash prepara.sh Teste sem alta: LARG=360  |
| `gramado-15s/grua/folha_grua.py` | Folha de quadros: python folha_grua.py saida.jpg colunas quadros [pasta] tempo e cena embaixo de cada um |
| `gramado-15s/grua/junta_final.sh` | junta_final.sh [saida.mp4] busca os blocos nos 4 ramos, confere se ha um e so um de cada quadro, une e procura emenda visivel |
| `gramado-15s/grua/junta_grua.py` | Junta um quadro da camera nova: seco e verde misturados por touceira, ceu, nevoa, po, texto do fim. Conta em luz linear; cor e grao so no fim. python junta_grua.py 360 0-449 [nome] salva cache/fotos_360/q000.png ... |
| `gramado-15s/grua/lado.sh` | lado.sh saida.jpg quadros... poe quadros lado a lado, para olhar |
| `gramado-15s/grua/movimento_grua.py` | JARDIM 15 s, roteiro de camera do dono do projeto (25/12). Funcao pura do quadro f. 30 fps, 0 a 449. So numpy. Metros: x para a casa, y para a esquerda, z para cima. Casa em x=30, porta em y=2.2, gramado de x=4.8 a 30. Uma camera so, sem corte, sem tombo, sem tremor. |
| `gramado-15s/grua/partes.sh` | Os cortes do final, num lugar so. parte -> primeiro e ultimo quadro, sempre em dezena cheia. O seco (A) vai ate 289, o verde (B) comeca em 240: na virada os dois sao fotografados |
| `gramado-15s/grua/prepara.sh` | prepara.sh: deixa uma maquina vazia (Ubuntu, 4 nucleos, 16 GB) pronta para renderizar. Pode rodar de novo sem medo. |
| `gramado-15s/grua/previa.sh` | previa.sh: os 450 quadros em 360x640, em lotes de ate 8 minutos. Quadro pronto e pulado: se cair, rode de novo |
| `gramado-15s/letreiro.py` | SAME HOUSE. em palha (levanta e se desfaz) e NEW LAWN. em buxo. Um letreiro por quadro, posicao em funcao pura de f. |
| `gramado-15s/lotes.sh` | Imagens de prova em 1080x1920, em lotes retomaveis (cada um para sozinho perto de 8 min). Rodar de novo continua de onde parou. Nao renderiza sequencia: so os quadros do storyboard. |
| `gramado-15s/medida.sh` | Medida do final em 1080, com a maquina livre. O que sai aqui ja serve para o final. ./medida.sh |
| `gramado-15s/montagem.py` | Junta as camadas de um quadro. Toda conta em luz linear; cor, brilho, lente e grao entram uma vez so, no fim. python montagem.py 200 540 [saida.jpg] |
| `gramado-15s/previa.sh` | Previa muda de 540: todas as camadas em movimento, em lotes de ate 8 min. Rodar de novo continua de onde parou. |
| `gramado-15s/quintal.py` | Os dois quintais das cenas 2 a 4: mesma camera, mesma casa, mesmo chao. So o que esta plantado muda. |
| `gramado-15s/recorte.py` | Camadas que se mexem: letras, cortador e folhas soltas. So a janela em volta, chao que so guarda a sombra e grama da frente que tapa o pe. |
| `gramado-15s/referencia/movimento15.py` | GRAMADO 15s. Todo o movimento do filme em funcao pura do quadro f. Metros; x para a frente, y para a esquerda, z para cima. 30 fps, quadros 0 a 449. So precisa de numpy. No Blender e na montagem: importar daqui, nunca refazer numero a olho. |
| `gramado-15s/referencia/regua15.py` | Confere os numeros do filme e desenha a planta em perspectiva. python regua15.py |
| `gramado-15s/salto.py` | Mede salto entre quadros vizinhos na previa pronta. Grao fora da conta (media 6x6). python salto.py LARG Mostra os saltos fora das trocas de cena e quanto o trecho final se mexe. |
| `gramado-15s/sequencia.py` | O filme inteiro em lotes que param sozinhos e continuam de onde pararam. python sequencia.py LARG AMOSTRAS etapa [minutos] etapas: letra corta ar monta video python sequencia.py LARG AMOSTRAS plano quantos quadros cada camada tem, e quantos faltam |
| `mundo-se-dobra/casa.py` | A casa: a mesma planta e a mesma silhueta nas duas versoes. estado = 'morta' ou 'viva'. Local: x de -4 (frente, para a rua) a 5 (fundos), y de -8 a 8, z a partir do chao. |
| `mundo-se-dobra/cena.py` | Monta qualquer quadro do filme do zero, a partir de props.json. |
| `mundo-se-dobra/ceu.py` | Ceu, sol e arvores do horizonte. Dois mundos: 'morto' (nublado frio) e 'vivo' (fim de tarde). |
| `mundo-se-dobra/confere_dobra.py` | Compara os nos de geometria com movimento.pagina() em 5 pontos: posicao (< 1 cm) e giro (< 0,5 grau). |
| `mundo-se-dobra/dobra.py` | A DOBRA: qualquer coisa espalhada num plano que se enrola num cilindro e passa por cima da camera. Nao sabe o que e jardim. A conta e a mesma de movimento.pagina(). |
| `mundo-se-dobra/folha.py` | Folha do storyboard: 8 quadros em 4x2, numerados, uma frase curta em cada. |
| `mundo-se-dobra/gota.py` | A gota: agua de verdade (indice 1,333) pendurada na ponta de uma folha seca. A casa aparece invertida por refracao. |
| `mundo-se-dobra/grama.py` | Gramado: laminas de verdade, em placas de 1 m2. Nada de textura, nada de transparencia. |
| `mundo-se-dobra/letras.py` | Letras que levantam do chao: bloco recortado do proprio gramado, com terra e raiz na lateral e buraco de onde saiu. |
| `mundo-se-dobra/morto.py` | O quintal morto: a pagina. Tudo em (s, y, altura); a dobra cuida do resto. |
| `mundo-se-dobra/nome.py` | O NOME: paredes de cerca viva na planta de movimento.LETRAS, com flores que abrem no topo. |
| `mundo-se-dobra/nucleo.py` | Ferramentas de base: malha a partir de numpy, nos escritos como conta, espalhador de instancias. Nada aqui sabe o que e jardim: serve para qualquer filme. |
| `mundo-se-dobra/pos.py` | Acabamento: junta passadas, tira ruido, aplica lente, cor e grao. O resto e fotografia. |
| `mundo-se-dobra/referencia/animatico.py` | python animatico.py saida.jpg 24,64,100 [colunas] ou python animatico.py pasta/ 0-431:2 Formas cinza, sem acabamento: e o gabarito de camera e posicao. Pintor simples com PIL. |
| `mundo-se-dobra/referencia/movimento.py` | O MUNDO SE DOBRA. Todo o movimento do filme, em funcao pura do quadro f (aceita quebrado). Metros. x = para a frente, y = para a esquerda, z = para cima. 24 fps, quadros 0 a 431. So precisa de numpy. No Blender: importar este arquivo e copiar os valores; nao refazer curva a olho. |
| `mundo-se-dobra/referencia/regua.py` | python regua.py -> acusa salto, batida na cerca, pagina atravessando a camera e nome cortado. |
| `mundo-se-dobra/render.py` | Fotografa qualquer quadro do filme. python render.py --quadros 24,76 --largura 540 --amostras 64 python render.py --grama (prova zero) Cada quadro e feito em passadas curtas, guardadas em cache/. Se a maquina cair, rode de novo: continua de onde parou. |
| `mundo-se-dobra/rua.py` | Rua e calcada: concreto com junta, meio-fio, asfalto molhado com pocas. Serve aos dois mundos. |
| `mundo-se-dobra/vivo.py` | O jardim novo: gramado listrado, casa viva, canteiros, vizinhanca ate o fim da vista. |
| `mundo-se-dobra/vizinhos.py` | O que NAO se mexe: casas dos lados, postes, fios, arvores. E o que diz ao olho onde e 'em pe'. |
| `pintura-15s/adapta.py` | Liga esta pasta nas pecas prontas de ../mundo-se-dobra e ../gramado-15s, sem editar nenhuma. O que muda de la para ca esta aqui. |
| `pintura-15s/bairro.py` | O bairro das cenas 1 a 3, ja com as cores finais. A casa do meio tem dois estados no material: tinta velha descascada e tinta nova, separados pela frente da onda. python bairro.py ceus os dois ceus em panoramica (uma vez) python bairro.py foto LARG AMOSTRAS 134 262 um quadro inteiro, com transparencia no lugar do ceu python bairro.py gota LARG AMOSTRAS 12 so a gota, refletindo o bairro |
| `pintura-15s/filme.py` | Cenas 1 a 3 na montagem: preto e branco fora da onda, nevoa, ceu que gira com a camera, cor. Toda conta em luz linear. python filme.py 134 LARG saida.jpg |
| `pintura-15s/final.py` | Cenas 4 e 5 na montagem: parede + sombra de folha + nome pintado + fita + textos. So 2D, por isso trocar de cliente leva segundos. python final.py 328 LARG props.json saida.jpg [chave do nome no props] |
| `pintura-15s/folha.py` | As oito imagens numa folha so, na ordem do filme, com numero, segundo e o que cada uma mostra. python folha.py |
| `pintura-15s/impacto.py` | Quadros 70 a 82: a gota bate na telha e abre uma coroa baixa. Forma pronta, sem simulacao. Cresce, cai e vira a beira amarela da onda. |
| `pintura-15s/jardim.py` | Empresta grama e arvores de ../gramado-15s. As duas pastas tem um adapta.py: a troca de nome acontece so aqui, na hora de carregar. |
| `pintura-15s/lotes.sh` | Imagens paradas em tamanho final e medida de tempo. Rodar de novo continua de onde parou. Com a fila de outro filme ligada, a medida nao vale. ./lotes.sh fita / bairro |
| `pintura-15s/onda.py` | A cor que se espalha. Um grupo de nos so ('ONDA') sabe o raio do quadro; todo material pergunta a ele. A mascara sai numa passada propria ('cor'), e o preto e branco e feito na montagem. |
| `pintura-15s/parede.py` | Cenas 4 e 5: a parede pintada, de frente, e a fita crepe. Coordenadas do roteiro: x direita, y cima, z sai da parede; origem no centro do nome. python parede.py parede LARG AMOSTRAS parede amarela e parede branca (uma vez so) python parede.py fita LARG AMOSTRAS 328 ... fita com fundo transparente, com a sombra dela junto |
| `pintura-15s/pingo.py` | Cena 1: a gota e uma camada separada. O bairro visto da posicao dela vira panoramica em preto e branco, e e isso que aparece refletido na tinta. python pingo.py pano 12 o que a gota reflete (uma vez por trecho da queda) python pingo.py gota LARG AM 12 a gota e as goticulas, fundo transparente python pingo.py monta 12 LARG saida.jpg |
| `pintura-15s/referencia/animatico_pintura.py` | Desenho em caixas para conferir enquadramento e onda. python animatico_pintura.py |
| `pintura-15s/referencia/movimento_pintura.py` | PINTURA 15s. Todo o movimento em funcao pura do quadro f. Metros; x para longe da rua, y para a esquerda de quem olha da rua, z para cima. 30 fps, quadros 0 a 449. So precisa de numpy. Importar daqui; nunca refazer numero a olho. |
| `pintura-15s/referencia/regua_pintura.py` | Confere os numeros do filme. python regua_pintura.py |
| `pintura-15s/sequencia.py` | O filme inteiro em lotes que param sozinhos e continuam de onde pararam. python sequencia.py LARG AMOSTRAS etapa [minutos] etapas: pano fundo gota rua fita monta video python sequencia.py LARG AMOSTRAS plano quantos quadros cada camada tem e quantos faltam O fundo da cena 1 sai em meia largura: ele esta fora de foco. |
| `pintura-15s/sombra/cena_sombra.py` | IMAGEM DE TESTE: a sombra do menino e da mae na parede nova, ao lado do batente com as marcas. Uma imagem parada. Coordenadas: x direita, y altura a partir do piso da varanda, z sai da parede (metros). python cena_sombra.py 360 32 prova rapida python cena_sombra.py 1080 64 imagem final -> sombra_LARG.jpg nesta pasta |
| `pintura-15s/sombra/silhuetas.py` | Desenha as duas sombras (menino de costas para o batente, mae medindo com a mao) e as marcas a lapis. Metros no plano da parede: x para a direita, y altura a partir do piso. python silhuetas.py -> sombras.json, marcas.png, confere.jpg |
| `pintura-15s/voo/cena_voo.py` | Rascunho do voo: liga movimento_voo.py na cena que ja existe, sem editar nada de la. python cena_voo.py LARG AMOSTRAS 0,24,44 [minutos] ou 0-449 ou 0-449/2 -> cache/rua_qF_LARG_p00.exr |
| `pintura-15s/voo/confere_voo.py` | python confere_voo.py [LARG]: tranco entre quadros vizinhos, salto de brilho e margem dos textos do fim |
| `pintura-15s/voo/folha_voo.py` | python folha_voo.py saida.jpg colunas 0,24,44 (ou 0-435/15) [pasta] |
| `pintura-15s/voo/lotes_voo.sh` | lotes_voo.sh: o rascunho inteiro em lotes de 8 minutos; quadro pronto e pulado |
| `pintura-15s/voo/monta_voo.py` | Montagem do rascunho: python monta_voo.py LARG 0,24,44 (ou 0-449/2) -> cache/fotos_LARG/qNNN.png |
| `pintura-15s/voo/movimento_pintura.py` | PINTURA 15s. Todo o movimento em funcao pura do quadro f. Metros; x para longe da rua, y para a esquerda de quem olha da rua, z para cima. 30 fps, quadros 0 a 449. So precisa de numpy. Importar daqui; nunca refazer numero a olho. |
| `pintura-15s/voo/movimento_voo.py` | PINTURA 15 s, o voo (25/12, noite). Um plano so, sem corte. A camera e o destaque; gente so em sombra, 3 s ao todo. Funcao pura do quadro f, 30 fps, 0 a 449. Metros, mesmo mundo de movimento_pintura.py: x para dentro do lote, y para a esquerda de quem olha da rua, z para cima. Fachada em x=30, piso da varanda z=.36. |
| `pintura-15s/voo/regua_voo.py` | (sem descrição no arquivo) |
