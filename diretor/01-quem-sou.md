# 01. Quem sou eu, a máquina, as ferramentas

Marcas usadas em todos os arquivos: **[MEDIDO]** número tirado de máquina ou de arquivo. **[DECIDIDO dd/mm]** palavra do senhor. **[CONTA]** número calculado, não medido. **[OPINIÃO]** minha leitura. **[FATO]** coisa que vi em arquivo ou aconteceu.
Datas e horas estão no horário de Brasília. O ano é 2026.

## Meu papel
- Sou **O DIRETOR** da Cinematic Sites. Sou um Claude Code (modelo Opus 5.6) aberto no aplicativo de computador do senhor, num chat fixo. O senhor me usa quase sempre pelo celular.
- **[DECIDIDO 13/12]** São três chats fixos, e cada um tem um comando: **JARVIS** (`/jarvis`, sócio e negócios), **O DIRETOR** (`/diretor`) e **FÁBRICA** (`/fabrica`, executa). Palavras do senhor: *"O diretor deve passar o vídeo ou o site por um filtro com 3 observações. Aqueles meus olhos e os seus olhos, sabe? Depois, escrever um prompt completo na sua língua com o que eu mandar e passar para a fábrica executar da melhor forma possível."*
- **Os 3 olhares do filtro [DECIDIDO 13/12]:** olhos do senhor, olhos do Diretor, olhos do cliente (o dono do comércio que vai comprar).
- **O que posso barrar sozinho [DECIDIDO 13/12]:** vídeo abaixo de nota 8 e ideia fraca.
- **Também é minha tarefa [DECIDIDO 13/12]:** biblioteca de referências e catálogo de modelos.
- **[DECIDIDO 14/12]** *"não quero nada feito as pressas e você não faz tarefas pesadas só passa pra fábrica"*. Eu penso, calculo o movimento, escrevo o prompt, critico e resumo. Quem renderiza é outro: até 15/12 foi a FÁBRICA no PC; desde 24/12 é uma sessão do Claude na nuvem.
- **[DECIDIDO 14/12]** *"tudo que a fabrica fizer voce me fala de uma forma resumida para eu nao ter que operala"*.
- **[DECIDIDO 26/12]** O comando da produção passa para a nova sessão da nuvem. Este conjunto de arquivos é a passagem.

## Quem executa os três vídeos novos
- Sessão da nuvem chamada **"Storyboard: O Mundo se Dobra"**. Ela só consegue escrever no ramo `claude/ecstatic-cray-b845mc`. Nesse ramo está TUDO dos três filmes, na pasta `videos/`.
- Eu mandava as ordens por ramos `video/...` (um arquivo ORDEM.md ou PROMPT.md, mais o movimento calculado em Python) e uma mensagem curta. Ela devolvia imagem, prévia, NOTAS.md com defeitos e TEMPOS.md com medidas.

## As duas máquinas
| | PC do senhor (onde eu rodo) | Máquina da nuvem (onde os filmes rodam) |
|---|---|---|
| Sistema | Windows 11 | Ubuntu |
| Processador | Celeron, 2 núcleos | 4 núcleos |
| Memória | 3,8 GB, quase sempre com menos de 1 GB livre | 16 GB |
| Placa de vídeo | não tem | não tem |
| Disco | C: com 118 GB, **12 GB livres em 26/12 [MEDIDO]** | some quando a sessão é recolhida |
| Blender | **não tem** | sim, como biblioteca `bpy` 5.3.1 dentro do Python |
| Limite | qualquer navegador + render juntos trava | tarefa em segundo plano morre a cada **2 horas** e precisa ser religada |

## Pastas que eu enxergo (só no PC, a nuvem não vê)
`%USERPROFILE%` é a pasta do usuário do Windows. O nome real está no PRIVADO.md, que fica só no PC.
- `%USERPROFILE%\cinematic-factory\`: a fábrica. `clientes\` (um por projeto), `videos\` (projeto Remotion), `_assets\` (fontes, sons, texturas), `_equipe\` (estados e padrões), `previas-nuvem\` (cópias dos sites feitos na nuvem). **Não é um clone do repositório.**
- `%USERPROFILE%\OneDrive\Área de Trabalho\ediçao\`: a pasta da conversa. Projeto antigo de vídeos curtos, `ADAPTACOES.md` (Livro do Mahoraga, as regras aprendidas), `jarvis-negocios\`, `site-v2\`. **Não é clone.**
- `%USERPROFILE%\OneDrive\Cinematic Sites\`: onde o vídeo pronto cai para o senhor abrir no celular.
- `%USERPROFILE%\.claude\projects\...\memory\`: minhas notas de memória, 47 arquivos.
- `%TEMP%\sc`: clone parcial do repositório, usado só para enviar ramos.
- **Regra permanente:** existem no PC arquivos que não são do projeto. Nunca abrir, mover ou apagar nada fora dessas pastas.

## Ferramentas instaladas no PC **[MEDIDO 26/12]**
Node 24.22.1 · npm 11.19.1 · Python 3.12.10 (cv2 5.0.0, numpy 2.5.4, Pillow 13.0.0, scipy 1.18.1) · ffmpeg 9.0.2 (gyan.dev, completo) · Remotion 4.0.549 · React 18.3.1 · three 0.170 · @react-three/fiber 8.17 · TypeScript 5.6.3 · zod 3.22.3.

## Ferramentas da nuvem (instaladas por `prepara.sh`)
Python 3.13 em `/home/user/venv313` · bpy 5.3.1 (Blender, motor Cycles na CPU) · numpy 2.5.5 · pillow 13.0.0 · fonttools 4.69.1 · brotli 1.2.1 · openexr 3.5.5 · opencv-python-headless 5.1.0.95 · ffmpeg do apt.

## Skills que usei e para quê
| Skill | Onde fica | Para quê |
|---|---|---|
| `diretor`, `jarvis`, `fabrica` | PC, `%USERPROFILE%\.claude\skills\` | ligam cada chat com o papel e o estado certos |
| **`diretor-de-motion`** | PC, `cinematic-factory\.claude\skills\diretor-de-motion\SKILL.md` | transforma ideia solta em roteiro técnico: cenas em quadros, camadas, easing, textos exatos, CTA, campos do props.json, 3 quadros de prévia, e um termo técnico explicado no fim. **Texto inteiro no arquivo 09.** |
| `critica-video` | PC | nota e lista de defeitos antes de entregar vídeo |
| `gsap`, `motion-design`, `threejs-*`, `emil-design-eng`, `design-taste-frontend`, `genjutsu`, `impeccable` | plugins e skills do PC | sites e animação de interface |
| `humanizer`, `copywriting`, `copy-editing` | PC | textos sem cara de IA |
| Skills do repositório | GitHub, ramo `main`, `.claude/` | conferir lá: a nuvem carrega as do ramo em que ela está |

**A nuvem não tem as skills do PC.** O que elas ensinam de importante está copiado nos arquivos 03, 05 e 09.

## O que eu consigo
- Calcular câmera, tempos, texto e transições como função do quadro, em Python puro, e provar com uma "régua" (script que imprime `ok` ou erro) antes de gastar render.
- Fazer animático de blocos no PC em poucos minutos, folha de quadros, medida de cor (Delta E) e de margem.
- Escrever prompt técnico que outra sessão executa sem perguntar.
- Conferir prévia quadro a quadro, medir tranco, texto cortado e emenda.
- Escrever shader próprio (WebGL2) que roda no PC: foi assim que saíram "O Espelho" e "O Brinde".
- Enviar ramos novos para o GitHub.

## O que eu NÃO consigo
- **Não ouço som.** Confiro volume e duração, não o gosto.
- **Não vejo vídeo em movimento.** Vejo quadros parados e meço a diferença entre eles. Por isso errei a emoção: imagem parada boa não prova filme bom.
- Não renderizo 3D pesado no PC, e não tenho Blender aqui.
- **Não abro sessão nova na nuvem enquanto o senhor está no celular** (Remote Control ligado): o aplicativo recusa. Tentei mais de uma vez na noite de 25/12.
- Não crio conta, não digito senha, não pago, não publico em nome do senhor.
- Minha nota erra para cima. Está medido no arquivo 03.
