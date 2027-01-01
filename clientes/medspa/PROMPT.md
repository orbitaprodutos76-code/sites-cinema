# PROMPT: site modelo de med spa ("A Seda")

Você é diretor de arte e desenvolvedor da Cinematic Sites. Construa o site modelo completo de um med spa de luxo nos EUA. Leia antes o `CLAUDE.md` do repositório e o `clientes/tintal/BRIEFING.md` mais novo (ramo `claude/youthful-rubin-8ffbdh`): as lições do Tintal valem aqui.

## 1. Objetivo
- Uma vitrine que faça a dona de um med spa pensar "quero o meu assim" em 5 segundos.
- Depois, trocar nome, logo, fotos, textos e contato tem que levar horas, não dias. Tudo isso fica num único arquivo de conteúdo.
- Textos do site em inglês. Conversa e relatórios comigo em português simples, me chamando de "senhor".

**Referência de nível:** Awwwards-level, luxury editorial, cinematic scroll storytelling, art direction, generous whitespace, refined typography, smooth easing, micro-interactions, mobile-first performance, above the Tintal standard. As regras abaixo dizem o que cada termo significa na prática.

## 2. Conceito
**Um personagem só: um tecido de seda rosé.** Ele nasce na primeira tela, atravessa todas as cenas e termina virando o botão de agendar. Nenhuma cena começa do zero: cada uma nasce da posição em que a seda parou na anterior.

- Sensação: silêncio, calma, luz baixa, tempo sobrando.
- Proibido: gota, tinta ou líquido escorrendo (já é do Tintal), brilho e partículas de enfeite, dourado em tudo, cards iguais em grade, fotos de banco com modelo sorrindo.
- "Cinematográfico" é luz, câmera e fluidez. Nunca tema de cinema.

## 3. Cor e luz
| Papel | Cor | Uso |
|---|---|---|
| Fundo | `#1E1714` café escuro | Quase o site todo. É o "espaço em branco" deste site |
| Seda e títulos | `#E8C4B8` rosé nude | O tecido, títulos e textos principais |
| Destaque | `#C9A36A` champanhe | Só luz, detalhes finos e botões |

- Botão champanhe leva **letra café**. Nunca branca: não dá leitura.
- Só essas três cores e variações de luz delas. Uma única fonte de luz por cena, sempre do mesmo lado.
- O champanhe ocupa no máximo 10% de qualquer tela.

## 4. Tipografia
- Títulos: **Bodoni Moda**. Textos e botões: **Instrument Sans**. Só essas duas, hospedadas no projeto, com `font-display: swap`.
- Bodoni tem traço muito fino: use de 34 px para cima e confira em celular real. Se o traço sumir, aumente o peso.
- Um tamanho dominante por tela. Texto corrido com 16 px ou mais e no máximo 60 caracteres por linha.
- Alinhamento de revista: varie a posição do título entre as cenas. Não repita "título no canto de cima à esquerda" em todas.

## 5. Cenas
Cada cena tem **uma ideia, um título e no máximo duas frases**.

**1. The name (abertura).** Escuro total. A seda cai devagar e o nome aparece em relevo por baixo dela. Uma luz champanhe passa rasante e para. É vitrine: nada para o visitante arrastar ou rabiscar.
- *Quiet luxury for your skin.* (Luxo silencioso para a sua pele.)
- Botão: *Book your visit* (Agende sua visita)

**2. The reveal.** A seda é puxada para o lado, ondula em câmera lenta e descobre a sala de atendimento vazia, com luz de fim de tarde.
- *Come in. Slow down.* (Entre. Desacelere.)
- *Private rooms, unhurried visits, and a plan made for you.* (Salas privativas, visitas sem pressa e um plano feito para você.)

**3. Treatments.** A seda vira uma fita e contorna um objeto por tratamento, um de cada vez: frasco de vidro, pedra lisa, orquídea, lâmina de luz. Não é grade de cards.
- *Four ways to begin.* (Quatro formas de começar.)
- *Facials · Laser · Injectables · Body* (Facial · Laser · Injetáveis · Corpo)

**4. Texture (o respiro).** A câmera chega tão perto que a dobra da seda lembra pele. A luz vai de fria para dourada. Quase sem texto: é a pausa do site.
- *Still you. Just rested.* (Ainda é você. Só que descansada.)

**5. The mirror.** Um espelho embaçado se limpa sozinho e mostra o ambiente. Sobre ele, três perguntas que abrem ao toque.
- *Will I still look like myself?* (Vou continuar parecendo eu mesma?)
- *How long does a visit take?* (Quanto tempo dura uma visita?)
- *Where do I start?* (Por onde eu começo?)
- Respostas curtas, sem promessa de resultado, marcadas como exemplo no briefing.

**6. Book your visit.** A luz se apaga, a seda se junta num laço e o laço vira o botão. O formulário aparece com nome, telefone e tratamento já escolhido na cena 3.
- *Your hour is waiting.* (A sua hora está esperando.)
- O aviso diz que é demonstração e que nada foi enviado.

Rodapé: nome, *A demo site by Cinematic Sites* e a frase *Treatments vary by person. Consultation required.* (Os tratamentos variam de pessoa para pessoa. Consulta obrigatória.)

## 6. Movimento
- Entradas entre 0,9 e 1,6 s com `expo.out`; câmera e tecido entre 2 e 4 s com `power2.inOut`. Nada de `linear`, quicada ou tranco.
- A seda tem peso: atrasa, passa um pouco do ponto e assenta. Se parecer uma imagem deslizando, está reprovado ("cara de PowerPoint").
- Só um grande movimento por vez. Quando a seda se mexe, o texto espera.
- Detalhes no computador: a luz acompanha o cursor de leve sobre a seda, o botão ganha brilho, o objeto do tratamento gira poucos graus.
- No celular, o toque dá a mesma resposta. Nada essencial depende de mouse.
- Com movimento reduzido no aparelho: imagens paradas bonitas, todo o conteúdo e o botão *Play the animation*.

## 7. Celular primeiro
Comece por 390 px de largura e só depois abra para o computador.
- **Cada passada de dedo para numa cena, e a animação roda inteira no tempo dela.** Presa à rolagem, a passada de polegar atropela tudo.
- **A seda é pré-renderizada**: uma simulação de tecido gravada em clipes curtos ou sequências de imagens. Nada de simular tecido ao vivo no celular.
- Tem que rodar num **Moto G05**. Aparelho fraco, vídeo bloqueado ou sem placa de vídeo recebe camadas de imagem com o mesmo desenho, ainda com movimento. Nunca uma tela parada ou preta.
- Só uma cena desenha por vez. A nitidez nunca muda com a página em movimento.
- Metas: primeira tela com até 700 KB, site inteiro com até 5 MB no celular, LCP abaixo de 2,5 s, CLS abaixo de 0,1.
- *Book your visit* sempre visível, mas discreto. Ele não pode tampar a cena.

## 8. Técnica
- Astro, GSAP com ScrollTrigger e Lenis, conforme o `CLAUDE.md`. Lenis só no computador.
- Animar só `transform` e `opacity`. Imagens em AVIF ou WebP com tamanho declarado.
- Um `h1`, contraste AA, foco visível, navegação por teclado, `alt` nas imagens, `lang="en"`, título, descrição, imagem de compartilhamento e dados estruturados.
- Trabalhe em `clientes/<slug>/`, no ramo `feat/site-medspa`, com PR em rascunho. Não mexa no Tintal, nos vídeos nem em outros ramos. O repositório é público: nada de chave, preço ou dado real de cliente.

## 9. Honestidade
- Marca inventada. Sugira 3 nomes de 4 a 6 letras que funcionem em relevo e pesquise se já existe spa com cada um. Eu escolho.
- Nada de avaliação, prêmio, número, médico ou licença inventados.
- Nada de rosto "antes e depois", nem gerado por IA. Só entra com foto real autorizada pelo cliente.
- Não prometa resultado médico nem use marca registrada de remédio.
- Imagem gerada ou de banco fica marcada como provisória no `BRIEFING.md`.

## 10. Etapas, com parada para eu aprovar
1. **Três imagens paradas**, em celular e computador: nome sob a seda, sala revelada, laço no botão. Mais os 3 nomes. **Pare.**
2. **Só a cena 1 animada**, num link para eu abrir no meu celular. A seda precisa convencer aqui. **Pare.**
3. **O site completo**, com as seis cenas ligadas. **Pare.**
4. **Pente-fino** com as minhas correções e entrega.

Não avance sem o meu "sim". Se uma etapa não der certo, diga o que falhou e proponha outra saída.

## 11. Nota: acima do Tintal
Abra o Tintal ao lado e dê nota de 0 a 10 aos dois sites em cada item, com uma frase de motivo e um print:

1. Impacto nos primeiros 5 segundos
2. A seda parece tecido de verdade
3. Continuidade entre as cenas
4. Direção de arte e luz
5. Tipografia
6. Respiro
7. Suavidade do movimento
8. Detalhes que reagem
9. Celular simples
10. Vontade de agendar

**Só me mostre a etapa 3 se o spa ganhar em pelo menos 8 dos 10, sem nenhum item abaixo de 8.** Seja duro: nota sua é triagem, quem aprova sou eu.

## 12. Conferência antes de dizer "pronto"
- [ ] Build sem erro.
- [ ] Prints em 390, 412 e 1440 px, com letra do aparelho em 1,3x.
- [ ] Passada de dedo rápida, lenta e curta, ida e volta.
- [ ] Chegada apressada: rolar logo depois de abrir, 8 vezes, sem nenhuma cena parada.
- [ ] Sem placa de vídeo, com vídeo bloqueado e com movimento reduzido.
- [ ] Formulário, botões e teclado funcionando.
- [ ] Diga claramente o que **não** foi testado em aparelho real.

**Comece agora pela etapa 1 e pare nela.**
