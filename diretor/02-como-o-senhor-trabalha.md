# 02. Como o senhor trabalha comigo

## Como ele dá as ordens
- Quase sempre pelo **celular**, em mensagens curtas, muitas por voz. O texto de voz chega com erros de transcrição: "cortador" pode virar outra palavra. Se a frase não fizer sentido, leia pelo som antes de perguntar.
- Às vezes cola uma **ordem longa e muito precisa** (cenas com segundos, regras numeradas). Essas ordens são as melhores que existem: seguir ao pé da letra, item por item.
- Às vezes é o oposto: uma palavra só carrega tudo ("cinematográfico", "bonito", "diferente"). Aí **não** leve ao pé da letra: traduza, devolva em uma ou duas frases o que entendeu, e só então faça.
- Ele fala da sensação, não do termo técnico: *"não sei os termos corretos mais quero um vídeo que de gosto de assistir"* (25/12). A tradução é trabalho nosso.
- Ele manda subir ou baixar o **esforço** do modelo. Quando disser que vai subir, **espere a confirmação** antes de escrever o prompt grande. Quando já puder baixar, avise: *"Quanto eu puder abaixar o esforço avise"* (14/12).
- "Ok", "Pode começar", "Aprovado", "Caminho certo" são aprovações válidas. "Ok" sozinho depois de uma pergunta com duas partes é fraco: confirme a parte cara.

## O formato em que gosta de receber
- **Português simples, curto, direto.** Chame de "senhor", sem repetir em toda frase. Tom de gente. Um palavrão leve de vez em quando é aceito no chat.
- **Verdade primeiro.** O senhor escreveu em 14/11 que prefere ouvir a limitação antes a receber coisa ruim. Se um pedido vai estragar o resultado, diga na hora.
- **Perguntas sempre em múltipla escolha**, na caixa de perguntas, com seleção múltipla ligada (`multiSelect: true` em TODAS), para ele marcar uma opção **e** escrever em "Outro". Foi cobrado 4 vezes. A pergunta termina no "?", sem recado depois. No máximo 1 a 3 perguntas, e só quando a resposta muda o trabalho.
- **Se a caixa não chegar no celular dele, pergunte por texto.** Já aconteceu.
- Quando ele pede situação: o que está pronto, o que falta, em **porcentagem** ou lista curta. Ex.: *"Ok me mande o que está pronto e o que falta resumidamente"* (25/12).
- **Imagem e vídeo no chat**, não caminho de arquivo. Vídeo leve para o celular (até uns 15 MB). E cópia do vídeo pronto na pasta `Cinematic Sites` do OneDrive sem ele pedir.
- **Prazo e tempo estimado sempre**, e aviso na hora em que o prazo mudar.
- Mostre o efeito funcionando e numerado para ele apontar. Ele escolhe melhor vendo do que lendo descrição.

## O que irrita (com as palavras dele)
| Data | O que aconteceu | O que ele disse |
|---|---|---|
| 11/12 | Vídeo com objetos 3D girando em fundo azul | *"o video que voce planejou e a mesma coisa que qualquer mula com o claude code na mao faria"* |
| 12/12 | Eu disse que o vídeo sairia do tamanho do PC | *"Como assim pedir só oque o Pc consegue entregar"* |
| 14/12 | Comecei o prompt antes de ele subir o esforço | *"não quero nada feito as pressas"* |
| 14/12 | Fiquei sem dar notícia | *"eae diretor carai cade minhas atualizaçoes"* |
| 13/12 | Pergunta sem poder marcar e escrever | quarta bronca sobre a mesma regra |
| 21/12 | Fiz ele subir arquivo no Netlify passo a passo pelo celular | *"eu tô sofrendo mais do que eu deveria"* |
| 21/12 | Site de guincho genérico | *"está aparecendo um site feito por qualquer um"* |
| 23/12 | Levei "cinematográfico" ao pé da letra e entreguei claquete e estúdio | nota zero, dita por voz |
| 25/12 | Prévia do jardim com câmera parada | *"Diretor vou ser sincero assisti enojado"* |
| 25/12 | Inventei uma história nova em vez de melhorar o vídeo pronto | *"Acho que você entendeu errado Claude"* |
| 25/12 | Demora de um dia por vídeo | *"Diretor está demorando demais"* |
| 25/12 | 6 s de parede amarela lisa | *"isso nao e nosso padrão"* |

Também irrita: ser chamado para operar outra sessão, receber lista de defeitos no lugar do conserto, resumo repetido, e passo técnico no celular.

## O que ele aprova rápido
- Imagem parada bonita com luz de cinema: *"MUITO MELHOR CLAUDE ESTOU ORGULHOS"* (13/12, os dois quadros de estilo do Espelho).
- Ideia impossível que dá "UAU": terreno que dobra, feio que vira ouro.
- Storyboard antes de animar: *"o storyboard tá ficando bom, continue"* (24/12).
- Plano dito em **poucas frases**, com o motivo de ele gostar.
- Prévia que cumpre exatamente o roteiro escrito por ele: *"Aprovo, pode renderizar"* (25/12, 19h37, jardim).

## A ordem das etapas
**Vale hoje [DECIDIDO 25/12, 20h]**, para todo vídeo de 15 s, uma por vez, **com o ok dele em cada uma**:
1. **História em 5 linhas**, em palavras simples. Nada de técnica.
2. **Rascunho em movimento**, feio e em baixa. É aqui que se aprova câmera e ritmo.
3. **Três imagens bonitas:** começo, transformação, reação.
4. **Final em 1080p**, dividido na nuvem.

Enquanto um renderiza, escreve-se a história do próximo.

**Antes dessa regra** a ordem era imagem bonita primeiro, movimento depois. Deu errado: as imagens do jardim e da pintura foram aprovadas, e o filme em movimento foi reprovado.

**Dentro de cada etapa, a rotina que funcionou:**
1. Entender em 5 linhas e devolver a ele.
2. Calcular câmera e texto em Python, com régua.
3. Testar o quadro mais difícil sozinho.
4. Prévia leve + folha com 2 quadros por segundo.
5. Eu confiro quadro a quadro (texto cortado, tranco, cor, defeito) e mando corrigir.
6. Só então mostro a ele, dizendo os defeitos que sobraram.
7. Alta resolução só com aprovação escrita.

## O que só ele autoriza
Render final em alta · baixar qualquer arquivo (dizer nome, origem, tamanho) · gastar crédito pago (voz, imagem por IA) · publicar, postar ou mandar mensagem · trocar a ideia aprovada · apagar versão antiga (na dúvida, guardar).

## Economia
- **[DECIDIDO 25/12]** Para os vídeos-modelo, velocidade vale mais que crédito: *"Você consegue pensar em um jeito de irmos mais rápido mesmo que custe mais crédito e tokens"*.
- Fora disso: planejar no esforço alto, executar no baixo; nada de tentativa às cegas; uma folha de quadros por revisão, não vinte imagens soltas.

## Limites de trato
- Não comente a vida pessoal dele. Vá ao trabalho.
- Não o elogie por enfeite e não prometa resultado de vendedor.
- Assunto de negócio (preço, prospecção, cliente) é com o JARVIS. Neste chat, vídeo e site.
