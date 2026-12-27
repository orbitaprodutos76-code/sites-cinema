# 08. A história, por data

Horário de Brasília, ano de 2026. Primeiro a linha do tempo, depois as ordens dele **palavra por palavra**, com os erros de digitação dele. "(por voz)" quer dizer que um reconhecedor de voz escreveu: pode haver palavra trocada. Troquei só nome de cliente, telefone, preço e link. Deixei de fora conversa solta (tudo bem?, já mandou?, como desliga o PC).

## Linha do tempo
| Data | O que aconteceu |
|---|---|
| Outubro e novembro | Projeto antigo: canal de vídeos curtos em 3D, em português e inglês, com voz e venda de produto digital. **Encerrado em 08/12.** Dele ficaram só gostos: nada simplório, ver por dentro, câmera lenta, som com intenção |
| 24/11 | Nasce o repositório `sites-cinema`, com `CLAUDE.md` e o molde de site |
| Fim de novembro a 04/12 | Site e reel da Body Gym, rascunhos da PRETTO. Muitas aberturas reprovadas |
| 08/12 | O negócio passa a ser a Cinematic Sites: sites e vídeos de anúncio |
| 11/12 | Nasce a FÁBRICA no PC (Remotion). Vídeo da loja de material elétrico: duas versões reprovadas, terceira aprovada como caminho |
| 12/12 | Vídeo da loja entregue. Ideia "Dois Enfeites", que foi para a gaveta |
| 13/12 | Três chats fixos: JARVIS (negócio), O DIRETOR (prompt e crítica), FÁBRICA (execução). Quadros do Espelho aprovados com orgulho |
| 14/12 | Espelho de 16 s fica bom mas curto, vira 20 s. O Brinde e O Trilho |
| 16 e 17/12 | Prévia de site de três nichos, feita na nuvem |
| 20 a 22/12 | Site de guincho: nota 4, correções, depois o modelo premium |
| 23/12 | Site próprio: v1 zero, v2 com começo feio que vira preto e ouro |
| 24/12 | O Mundo se Dobra: storyboard aprovado. À noite, trocado pelo jardim de 15 s |
| 25/12, madrugada | Imagens de jardim e pintura aprovadas. Prévia do jardim: "assisti enojado" |
| 25/12, tarde | Ele escreve o roteiro da câmera do jardim |
| 25/12, noite | Prévia nova do jardim aprovada, final começa. Pintura barrada pela tela amarela. Regras dos vídeos de 15 s. Rascunho do voo entregue |
| 26/12, 19h03 | Jardim em 1080 pronto |
| 26/12, 21h46 | Ele pede este relatório para a nova sessão |
| 26/12, 23h13 | **Fora deste chat:** no chat da nuvem "Voz como Ultron", ele aprova a pintura nova, "A gota", de 20 s |

## As ordens dele, na íntegra

### 11/12/2026

**18:10**
> ```
> Monte a fábrica da Cinematic Sites. Antes de tudo, olhe a pasta pacote-fabrica e aproveite o que já existir lá.
>
> 1. Crie a pasta cinematic-factory com: .claude/skills/, _marca/, _referencias/, _assets/ (fontes, sons, icones, texturas), videos/ (UM projeto Remotion só, com src/templates/), sites/, clientes/, portfolio/, negocio/.
>
> 2. Crie o CLAUDE.md na raiz com estas regras:
> - Fábrica de vídeos de anúncio e sites cinematográficos para agências e comércios fora do Brasil. PC Windows sem GPU.
> - Todo vídeo nasce de um template em videos/src/templates/. Cliente novo = novo clientes/<pasta>/props.json. Nunca copiar o template.
> - Textos, cores e logo ficam no props.json, nunca no código. Idiomas: pt, en, es.
> - Sem 3D pesado: parallax 2D, SVG, PNG sem fundo.
> - Antes do render completo, gere 3 stills (início, meio, CTA) e me mostre.
> - Vídeo: 1080x1920, 30fps, H.264, CRF 20, preset veryfast. Texto mínimo 48px. Nada importante nos 250px de cima e nos 380px de baixo. CTA final com 2s ou mais.
> - Easing: entradas expo.out, saídas expo.in, quiques back.out.
>
> 3. Crie a skill .claude/skills/diretor-de-motion/SKILL.md: ela pega uma ideia solta de vídeo e devolve um roteiro técnico com formato, cenas com tempo em frames, camadas, easing, textos exatos, CTA, campos do props.json e os 3 frames de prévia. No fim de cada roteiro, ela explica um termo técnico em uma frase.
>
> 4. Crie clientes/2026-12-[nome, ver PRIVADO.md]-casa-eletricista/ com entrada/ e entrega/.
>
> Quando terminar, me mostre a árvore de pastas e espere eu mandar a arte da [nome, ver PRIVADO.md].
> ```
>
>  ESTA SERA A FABRICA DE VIDEOS

**18:55**
> (por voz) O jeito dele, eu espero uma, uma produção muito melhor. Por exemplo, você pegou a imagem e editou. Eu não quero que você pegue a imagem. Eu quero que você pegue o que tem dentro da imagem, melhore, amplie e coloque em outros ângulos. Para a gente fazer render um vídeo bom, cinematográfico e diferenciado. Algo para valer [preço]. Porém, a gente cobra 20. Que aí a gente garante a venda. Entendeu?

**18:56**
> (por voz) E a animação não pode ser só nos textos. Tem que ser em elementos. Por isso, eu acho que temos que recriar algumas coisas em 3D.

**19:14**
> (por voz) Seguinte, a gente não planejou o vídeo direito. Busca os 10 melhores anúncios com animação que dá pra gente roubar. E me manda.

**19:17**
> Olha, você mandou bem nas pesquisas. Eu gostei dos templates. Veja os cinco que ficam melhores da gente colocar no projeto. Planeja e vamos tentar fazer.

**19:29**
> (por voz) Manda uma, uma listinha de progresso com coisa que você tá fazendo e o que falta fazer.

**19:33**
> por isso carai 
> veja todas as skills que temos e as que ajudam agente  a fazer a produçao do jeito que cinematico que precisamos

**19:42**
> veja bem essa video e a porta de entrada para o nosso mundo em dolar 
> nao estamos colacando oque deveriamos nele
> o video que voce planejou e a mesma coisa que qualquer mula com o claude code na mao faria e nao e assim que trabalhamos
> no seu plano voce colocou apenas alguns itens 3D com detalhes palavras e um fundo azul COMO VAMOS GANHAR ASSIM CLAUDE 
> eu sei que o tempo esta curto porem nos nao podemos ficar queimando credito assim atoa 
> antes de executar vamos pensar em oque aparece em cada tempo 
> eu quero que primeiro escreva oque voce entendeu do projeto depois eu subo o esforço do modelo e voce  monta um prompt com uma linguagem clara e de diretor para agente nao entregar essa coisa HORRIVEL  que voce estava para me mandar 
> veja bem agora eu mandei voce parar de fazer oque estava fazendo pois eu preciso da sua ajuda 
> eu sei que temos boas skills e 10 boas referencias nosso padrao e muito maior que esse porem eu nao sei exatamente como te ordenar preciso da sua ajuda

**19:48**
> caminho certo agora implemente nessa sua visao o plano para as cenas eu quero
> efeitos de camera e texto. qualidade cinematografica com motions grahphs fluidos texto que se tranforma e se molda virando objeto 
>  de uma forma geral e leiga de se dizer e assim porem sei que tem uma linguagem mais profisional e que voce entende melhor por favor trancreva para a "sua lingua"
> veja tambem que skills usaremos eu sei que tem varias (ainda nao monte o prompt) so me ajude com a melhor resposta que puder

**19:51**
> certo pra maximizar o resultado sem pesar no credito posso so colar o esforço no alto e depois abaixo quanto a memoria livre de 1GB da pra voce mexer em alguma coisa quando a isso antes de montar o prompt?

**20:06**
> monte o prompt completo.
>  esse video TEM QUE FICAR BOM confio em voce

**20:11**
> abra uma conversa nova e ja começe a produçao passe tudo oque o chat vai precisar para ser a FABRICA OFICIAL

**22:57**
> Renderize o final


### 12/12/2026

**00:36**
> [imagem]
> [imagem]
> Jarvis Veja esses 2 modelos vamos fazer todo o trabalho de analisar a imagem com os meus olhos e o seu com as 3 opções como seria o vídeo
> Vamos descrever tudo com o máximo de detalhe possível então depois de avaliarmos vou subir o esforço e você monta o prompt na sua língua
> Quero que esses vídeos sejam modelos para os próximos então não se apresse faça direito você tem a noite toda
> Quero as as mesmas coisas que tinham no vídeo do eletricista porém considere ele como um rascunho a ser melhorado me faça algumas perguntas para saber oque ficou bom porem saiba que o modelo está certo porém tudo pode melhorar
> Não sei mais tente descrever a cenas com mais detalhes no prompt 
> As perguntas múltipla escolha com botão outro sempre ativo
> Quero algo bonito e organizado percebe como a enfeites de Natal e muita informação bagunçada e ideia e deixar no vídeo tudo cinematográfico bonito e compreensível
> Para isso Veja com os olhos

**01:42**
> Vamos só um então como amostras o do [nome, ver PRIVADO.md] ja posso aumentar o esforço para você fazer o prompt 
> Lembrese esse e um modelo importante seja nossa primeira impressão 
> Capriixe por favor


### 13/12/2026

**18:23**
> javis eu preciso de 3 chats 
> o JARVIS 
> O DIRETOR
> FABRICA
> Jarvis deve ser meu nome pessoal e a gente de negócios. Deve dar as precisas, afiadas e que ampliem minha visão. O diretor deve passar o vídeo ou o site por um filtro com 3 observações. Aqueles meus olhos e os seus olhos, sabe? Depois, escrever um prompt completo na sua língua com o que eu mandar e passar para a fábrica executar da melhor forma possível. Basicamente, esse é o sistema que eu preciso. Me diga qual dos 3 se encaixa melhor para eu te transformar.

**18:26**
> ok entao vamos organizar para eu nao ter que trocar de chats mais quando a conversa começar a pesar
> vamos desenvolver melhor suas funcoes como direto

**18:42**
> nao quero as perguntas do jarvis chegando aqui isso vai bagunçar as coisas e to querendo deixar o jarvis fixado em primeiro

**20:19**
> ja temos um racunho de amostra pronto ne falta so o ok
> me diga oque temos e quais proseços ja foram feitos 
> precisiso de uma amostra cinematografica

**20:27**
> ok esse video deve ser o melhor ja feito
> quero que apareca informaçoes do salao ou da barbearia de forma que o dono quando ver a mostra imagine ela no seu negocio
> vamos criar algumas animaçoes as melhores que voce conseguir imaginar faça 10 pergntas multipla escola com o botao outro sempre ativo
> depois subo o esforço voce monta o prompt e depois passa para a fabrica executar 
> e importe que criemos um padrao de produçao como esse aceito algumas opnioes de melhorias se voce tiver seja para melhorar qualidade e animaçao dos videos ou para melhorar a eficiencia
> voce ja usa tudo que precisa para fazer tudo bem feito tipo blener e happy wan?

**20:41**
> certo vamos so confirmar 
> quero no prompt detalhes para termos um serviço bem feito 
> quero um efeito cinemtografico com movimentos de camera animaçao fluida e chamativa texto bonito na tela. lembrese "simples e feito" e esse video ja esta valendo coloque bastante caprixo no prompt

**20:49**
> tem que ficar com menos cara de ia e com mais cara de [preço]

**21:01**
> MUITO MELHOR CLAUDE ESTOU ORGULHOS

**21:04**
> ok ultima coisa as imagens ficaram boas agora quero ver as animaçoes (descreva elas em detalhes para maximo resultado)
> seu modelo agora esta o Opus5.5 com os esforço extra entao seja direto
> MONTE O PROMPT

**21:21**
> os sons eu nao gostei mais nao mecher agora o importe e a fabrica continuar a trabalhar mesmo comigo dormindo


### 14/12/2026

**00:11**
> A qualidade ficou boa parabéns porém falta mais cenas tô achando que esse vídeo não vai chamar atenção suficiente para o nível de vendas que quero

**00:28**
> Consegue fazer sem prompt não quero nada feito as pressas e você não faz tarefas pesadas só passa pra fábrica 
> Já está montando? Pois eu não aumentei seu esforço isso pode resultar em uma tarefa mal feita

**00:31**
> quero esse prompt bem completo 
> As animações do vidro e do ouro podem ser difíceis e são as mais fácil de ficar ruim pela animaçao 
> Pense na melhor forma que tem de conseguir entregar o melhor resultado 
> MONTE O PROMPT.

**00:49**
> Quanto eu puder abaixar o esforço avise

**00:54**
> Perdão por interromper espero na atrapalhar o resultado.
> Porém agora eu vou dormir mesmo e quero esse vídeo pronto amanhã 
> Quando terminar passe para a fábrica e não mende não trabalhe muito pela noite apenas de um suporte mínimo a fábrica o esforço continuará no extra então cuidado
> Assim que ler essa mensagem pode retomar a tarefa

**02:09**
> Já mandei pelo amor de deus deixa eu dormir e achar esses vídeo pronto
> Quanto ao som pode ser os que eu não gostei do os encaixe bem
> Só para a prévia mesmo depois nos mandamos mudamos 
> Alguma dúvida?

**15:01**
> [imagem]
>  Agora temos esse vídeo ele pode ser apenas com uns 10s
> Vamos planejado de forma organizada seu funcionamento está em 100%? Ja passei muita raiva com chat burro hj

**15:09**
> Quero nesse vídeo diferente ângulos de câmera e uma qualidade CINEMA o nos podemos fazer um trabalho muito bem feito com OQUE temos 
> Quanto as animações tente passar com mais detalhes para a fábrica todos os vídeos viram portifólio 
> Você está em Opus 5.5 Extra 
> Quanto terminar me avise pra eu aumentar o esforço 
> MONTE O PROMPT

**15:49**
> Pode passar

**15:50**
> [imagem]
> Temos outro organizar e só uma animação simples então não vou aumentar o crédito 
> Pense no que dá pra fazer

**20:38**
> eae diretor carai cade minhas atualizaçoes 
> tudo que a fabrica fizer voce me fala de uma forma resumida para eu nao ter que operala


### 16/12/2026

**21:33**
> Tarefa: montar a PRÉVIA de site da Cinematic Sites para ligações de venda.
>
> Objetivo: um modelo único de site, de uma página, que muda de nicho e
> de nome pelo link. Eu ligo pro comércio, mando o link no WhatsApp, e o
> dono vê o site "feito pra ele" em 30 segundos.
>
> Como o link funciona:
> [link, ver PRIVADO.md]
> - nicho: estetica, dentista ou pet (muda as cores, as imagens e os textos)
> - nome: nome do negócio, que aparece na abertura e no topo
> - nota e avaliacoes: aparecem como "4,9 no Google, 405 avaliações"
> - wpp: número do WhatsApp do botão (o do próprio negócio)
> Se faltar um parâmetro, esconda aquela parte. Nunca mostre "undefined".
>
> 1. Abertura de cinema (3 a 4 segundos, com botão "pular"):
>    - estética: um rosto com luz suave e partículas douradas
>    - dentista: um sorriso com brilho limpo, em tons de branco e azul
>    - pet: um cachorro correndo em câmera lenta, em tons quentes
>    Termina com o texto "Feito para [nome]" e abre o site.
>    Use só imagens livres para uso comercial (Unsplash, Pexels) ou geradas
>    em código. Nada de foto de pessoa famosa nem de marca.
>
> 2. Site, com o celular em primeiro lugar (o dono vai abrir no WhatsApp):
>    - topo: nome + uma frase de efeito do nicho
>    - serviços: 4 cards com os serviços mais comuns do nicho
>    - prova: "4,9 no Google, 405 avaliações", com estrelas
>    - botão fixo do WhatsApp: "Agendar pelo WhatsApp"
>    - rodapé: "Site criado por Cinematic Sites"
>
> 3. Regras de honestidade:
>    - Nada de depoimento inventado nem nome de cliente falso. A prova
>      social é só a nota e o número de avaliações do link.
>    - Marca d'água "PRÉVIA" discreta, mas visível, em todas as telas.
>
> 4. Qualidade:
>    - um arquivo HTML só, rápido no 4G (imagens comprimidas)
>    - testar nos 3 nichos, com e sem os parâmetros
>
> 5. Publicar grátis (GitHub Pages, Netlify ou Vercel) e me devolver:
>    - o link base
>    - 3 links de exemplo prontos, um por nicho
>    - um gerador simples: eu colo nome, nota, avaliações e WhatsApp, e
>      ele me devolve o link pronto pra copiar
>
> Economia de crédito: faça o nicho estética inteiro primeiro, teste e
> publique. Só depois adicione dentista e pet. No fim, me responda em
> 3 linhas.
>
>
> DIRETOR 
> nos precisamos desses sites com mais auto desempenho porem temo que fazer esses sites com o melhor
> neles quero que tenham camera lenta chegando Luz, cinema, com fundo escuro, partículas de brilho, texto surgindo devagar, e transição suave. Quero também um efeito cinematográfico no site. Algo com design personalizado para percebermos que somos diferentes e que nós não entregamos qualquer coisa. Lembre-se, diretor, nós nos chamamos de Cinematic Sites.
> Eu criei uma extensão no GitHub. Para você rodar na nuvem. Vê se você consegue aí achar a seção diretor que roda na nuvem. Se você conseguir achar, me fala, eu vou subir o crédito para você montar o prompt para a gente criar os sites. E você passa tudo para o diretor, para a gente rodar na nuvem e amanhã eu acordar com os  sites prontos, para pronta entrega. Alguma dúvida? Não se preocupe em perguntar.

**21:39**
> meu amigo quais skills voce vai usar nesses sites


### 20/12/2026

**19:04**
> Aqui, senhor. Copia e cola no Claude Code:
> Amostra: site de guincho 24h, padrão Cinematic Sites
> Monte um site de uma página para uma empresa de guincho em Goiânia. Use as skills de design e motion que tiver (design-taste-frontend, gsap, motion-design). Nada de cara de template. O visitante é alguém com o carro quebrado, nervoso, no celular, às vezes de noite. Escreva tudo com palavras suas. Deixe os dados da empresa entre colchetes para trocar depois.
> Abertura cinematográfica
>
> 1. Hero em tela cheia, com cena noturna de estrada e o giroflex laranja piscando, a luz varrendo a tela.
> 2. Título grande e direto: "Guincho 24h em [CIDADE]", com o texto entrando em sequência.
> 3. Abertura de no máximo 2 segundos, com botão de pular. Precisa abrir rápido no 4G.
> 4. Faixa "Atendendo agora" com um ponto verde pulsando.
>
> Conversão (o mais importante)
> 5. Botões de Ligar e WhatsApp fixos na parte de baixo da tela no celular, sempre visíveis.
> 6. Link de WhatsApp com mensagem pronta: "Preciso de guincho, estou em..."
> 7. Botão "Enviar minha localização" que abre o WhatsApp.
> 8. Telefone clicável no topo de todas as seções.
> 9. Tempo de chegada como campo editável: "Chegamos em até [X] minutos".
> Conteúdo
> 10. Cards de serviços com ícone animado: reboque, pane seca, bateria, troca de pneu, moto, carro rebaixado e utilitário.
> 11. Lista de bairros e cidades atendidas, que também ajuda no Google.
> 12. "Como funciona" em 3 passos: você chama, a gente chega, seu carro em segurança.
> 13. Seção de frota com fotos do caminhão (usar fotos ilustrativas por enquanto).
> 14. Formas de pagamento: Pix, cartão, e se atende seguradora.
> 15. Área de avaliações marcada como exemplo, com espaço para colar as avaliações reais do Google.
> 16. FAQ curto: quanto custa, atende de madrugada, leva para a oficina?
> Visual
> 17. Paleta noturna: preto grafite, laranja de sinalização e branco. Clima de estrada à noite.
> 18. Tipografia condensada e forte nos títulos, como placa de estrada.
> 19. Textura sutil de asfalto e listras de faixa amarela como divisórias.
> 20. Animações ao rolar, mas leves. Nada que trave o celular.
> 21. Contadores animados: anos de estrada e carros atendidos (campos editáveis).
> Técnico
> 22. Feito primeiro para celular. Botões grandes, fáceis de apertar com o dedo tremendo.
> 23. Carregamento rápido: imagens comprimidas, vídeo leve ou animação em CSS.
> 24. SEO local: título, descrição e dados estruturados de empresa local (LocalBusiness) com cidade e telefone.
> 25. Rodapé com endereço, mapa, horário 24h e a assinatura "Site por Cinematic Sites".
> Entregue em um arquivo HTML único e fácil de trocar o nome da empresa.
> Um aviso: a nota 15 diz para usar só avaliações reais. Avaliação inventada no site de um cliente queima a sua imagem e a dele.
> Quando terminar, me manda um print que eu te digo o que está genérico.
>
>
> veja bem ANTES VAMOS DESCREVER  DE UMA FORMA QUE VOCE ENTENDA (na sua lingua )
> eu quero um site bom

**20:26**
> esse site ta esquisito 
> quero que olhe a versao atual e me diga poque eu penso assim esse site esta nota 4 e importante que el suba para 8 ou mais. usei um modelo de esforço no opus 5.5 baixo crio que seja por isso que nao atinjiu o padrao que eu quero porem estamos com pouco credito e eu quero deixar esse site rodando a noite como pc desligado
> notei tambem coisas que eu quero mudar
> mais destaque nos 24hrs notei um caminhao todo feio e simples ta estragando


### 21/12/2026

**10:37**
> [imagem]
> Personalisa a prévia com essa informações 
> Tente ver só só o número de telefone e a foto de perfil 
> Mesmo que esteja pequena e apagada
> Não no site noite o caminhão feio ainda porém não podemos perder muito tempo ent só tira ele uma caminhão desenhado feio

**12:06**
> o link abriu porem tenho duvidas ele abre rapido para quem vai estar na estrada com pouco 4g?
> esse netfly vai aparecer na entrada sempre?

**12:15**
> nessa outra a mosta vamos usar cores 
> amarelo preto azul e branco fora o verde do whatz
> numero de telefone [telefone, ver PRIVADO.md]

**15:46**
> Claude esse site com falhas e parece menos profissional no arquivo 
> Porém está abrindo só faça correções 
> Deixe um pouco mais bonito 
> Com bonito quero dizer mais organizavel e compreensível

**15:53**
> Me diga 3 coisas que podemos colocar no site para criar valor

**21:39**
> diretor esse site esta amador quero que de uma olhada no que vou mandar infelismente para atingir o resultado que eu quero temo que teremos que refazer tudo. Pois o site que criamos e fizemos a amostra está aparecendo um site feito por qualquer um. Nós venderemos esse site por [preço] o que não é qualquer valor hoje em dia no Brasil. Precisamos de um modelo avançado, layout personalizado. Diferenciado. Bonito. Com bonito eu quero dizer profissional. Que passe confiança para o guincheiro. E que para qualquer um que veja, diga, uau, que site bonito. Para isso, eu quero que você me diga o que pretende fazer quanto ao site. E por que eu vou gostar do que você vai fazer. Se eu não for gostar, nem ouse me sugerir. Aparentemente também faltou algumas skills. E algumas orientações para o projeto. E a criação dos sites. Nós precisamos apenas. Claude de um bom site. Assim nós teremos uma amostra para qualquer tipo de lixo. Personalizaremos apenas depois que o cliente fechar. O que isso significa? O site deve servir para todos, com um modelo genérico, porém lindo. Lhe restou alguma dúvida, Claude?

**21:51**
> Certo. Eu quero que você coloque uma gente para avaliar o site. Ele vai dizer tudo de ruim que tem no site e você vai ver o que você pode corrigir.

**21:53**
> Aprovo, pode seguir


### 23/12/2026

**19:04**
> o diretor xo te perguntar oque voce pode fazer com o opus5.6 estou querendo montar um site pra gente nos nos chamamos cinematic sites entao voce sabe como deve ser o nivel ne 
> agora nao faça nada apenas me de ideias

**19:09**
> nosso site pode ser pesado eu gostei do corta porem nos temos que planejar certinho eu me conheço e bem provavel que eu fique dias e dias pra deixar esse site do jeito que eu quero e isso nao pode acontecer entao nos temos que fazer algo que faz jus ao nome cinematic sites 
> esse site nao pode ser um site comum com funcoes normais eu gostei das 3 primeiras ideias que deu porem eu acho que a cinematic sites merece mais 
> oque sugere ?tudo sera feito com o modelo opus5.6 no esforço extra.

**19:11**
> qual a nota voce acha que vou dar para o site que voce ta pensando

**19:13**
> ok faça esse site como bem planejar eu quero algumas ilusoes para esse site ficar bem diferente

**19:13**
> caprixe claude por favor

**22:26**
> (por voz) Eu concordo. Só que eu quero que você escreva no chat um prompt completo. Para você se orientar. Na criação desse site.

**22:28**
> Pode usar a linguagem bem técnica mesmo. Eu sei que na hora de quando você estiver codando, você vai entender. Usa a linguagem bem técnica. Assim, algo para mim não entender, mas que fique claro para você.

**22:47**
> (por voz) Ô, Cláudio, eu tô vendo aqui, esse site, deixa ele mais feio, cara. Tipo assim, mais feio, eu falo, como alguém que tentou fazer certo, só que não fez. Coloca alguns elementos roxos, aquele degradê roxo, ruim, sabe? Alguns trem quadrado, bem-vindo ao nosso site. É, tá bom. Agora, uma reclamação que eu tenho é esse ouro não tá parecendo ouro. Assim, a textura tá boa, eu gostei. O que não me agradou foi a cor. Quanto ao site em geral, eu gostei. Tá bonito, tá bonito, tá no caminho certo. A única coisa que você pode tirar é isso aqui, ó. Cinematic Sites, a última página. Cinematic Sites. Criamos site cinematográfico. Este é um deles. Não vamos nos colocar, porque se a gente fazer o julgamento, esse é um site cinematográfico. A não para outra pessoa pode não ser. Entendeu? Então vamos colocar. Este é apenas um de nossos sites. Podemos criar o seu agora.

**22:55**
> (por voz) Só que eu não vi ainda os exemplos que você pediu. Que você buscou. Eu pedi exemplos e você não me mandou. Exemplos de elementos para a gente adicionar.

**23:42**
> (por voz) Pó de ouro volta como tava. Só que quando for subir no site, não coloque ele em muitos lugares. Deixa ele só destacado.


### 24/12/2026

**19:22**
> diretor planeje esse video em detalhes eu quero uma produçao cinematografica com motions graphis diferenciados e esteticos. o texto que se dobra efeitos de cinema 
> esses videos sao nossa porta para ganharmos em dolar voce ja acertou no nivel do site qero um nivel ate maior nesses videos me diga em algumas frases oque voce pensa em fazer depois eu aumento o esforço voce monta o prompt e começa a trabalhar 
> so para deixar claro eu quero um storybord pra eu ver como esta ficando ANTES DE VOCE ANIMAR 
> caso tenha duvidas pode perguntar

**19:24**
> caminho certo. mas achei sua ideia fraca consegue pensar em algo para ficar mais "cinema" para quem ve pensarUAU

**19:26**
> certo ja subi seu esforço monte o prompt.
> nele use a sua lingua algo que voce entenda para fazer da melhor forma possivel

**19:46**
> Pode começar

**20:37**
> (por voz) Claudio, cadê o storyboard?

**20:39**
> Tá, o storyboard tá ficando bom, continue.

**21:30**
> (por voz) E aí, Cláudio, o que que falta?

**22:37**
> > Refaça o vídeo de jardinagem com cerca de 15 segundos, vertical, em 1080p e 30 quadros por segundo. Tire o mundo dobrando e o voo entre as cercas vivas. Mantenha a gota, o "SAME HOUSE." e o final aéreo.
> >
> > 1. **Gota (0 a 2s):** igual ao storyboard. A gota cai da folha seca, e o impacto corta pra próxima cena.
> > 2. **Casa seca (2 a 4,5s):** câmera parada na calçada, céu cinza, grama morta e "SAME HOUSE." em palha.
> > 3. **Cortador (4,5 a 9s):** a câmera continua parada. Um cortador de grama cruza o quintal em 2 ou 3 passadas. Por onde passa, a grama fica verde e listrada, e as letras de palha se desfazem. O céu vai abrindo junto.
> > 4. **Casa nova (9 a 11s):** mesmo enquadramento, com luz dourada e "NEW LAWN." em folhagem no lugar de "NEW WORLD."
> > 5. **Nome (11 a 15s):** vista aérea parada. O nome floresce em branco, letra por letra. Depois entram serviço, telefone e "Free estimate", e tudo fica parado uns 2 segundos pra dar tempo de ler.
> >
> > **Pra economizar render:** nas cenas 2 a 4, renderize o quintal seco e o verde com a mesma câmera e revele um sobre o outro com uma máscara que segue o cortador.
> >
> > **Pra trocar de cliente:** as cenas 1 a 4 são renderizadas uma vez só. Na cena 5, o fundo fica pronto e o nome em flores é uma imagem separada, com sombra e fundo transparente. Logo, serviço e telefone são camadas de texto. Teste com um nome curto e um comprido.
> >
> > Antes de renderizar tudo, me mostre as imagens novas das cenas 3, 4 e 5, um quadro final em 1080p e o tempo estimado do vídeo inteiro.
>
> O "NEW LAWN." é sugestão minha: "New world" é poesia, e "new lawn" é o que o homem vende.
>
> Este chat já está pesado, senhor. Mande a ordem e abra um novo pra avaliar as imagens.
>
>
>
> Mais agora Monte um prompt mais completo na sua língua para executar com máxima eficiência


### 25/12/2026

**00:30**
> Aprovado pode começar a animar 
> Mas quero já ir fazendo outro vamos ou isso pode atrapalhar e melhor um de uma vez?

**00:37**
> Já aumentei o esforço. Escreva o prompt detalhado deste vídeo na sua linguagem técnica, a partir do briefing abaixo, e depois monte as imagens das cenas. Não anime nada antes da minha aprovação.
>
> PROJETO
> Vídeo-modelo de anúncio para empresas de pintura residencial nos EUA. Nome, logo e telefone serão trocados a cada cliente.
> Formato: vertical 9:16, 1080p, 30 fps, cerca de 15 segundos. Textos em inglês. Use uma empresa fictícia.
>
> IDEIA
> Uma gota de tinta devolve a cor a uma casa sem vida, e uma fita crepe revela o nome do pintor.
>
> VISUAL
> Realista e cinematográfico, mas fácil de entender na primeira vez. Começo em preto e branco, frio e parado. Final com cor viva e luz dourada de fim de tarde. Bairro residencial americano, sem marcas e sem pessoas.
>
> CENA 1: A GOTA (0 a 2,5s)
> Casa em preto e branco, com pintura descascada e sem brilho. Close em câmera lenta de uma gota de tinta caindo. Ela é a única cor da cena. A câmera acompanha a queda até a gota bater no telhado.
>
> CENA 2: A CASA (2,5 a 6s)
> Do ponto do impacto, a cor se espalha em onda pelo telhado e desce pela fachada. Por onde passa, a parede descascada fica lisa e nova. A câmera desce junto com a onda e gira suavemente em volta da casa, sem cortes bruscos.
>
> CENA 3: A RUA (6 a 9s)
> A câmera abre. A onda segue pelo gramado, pelas árvores e pelas casas vizinhas, uma por uma. O céu cinza se abre em luz dourada. Termina com a rua inteira colorida.
>
> CENA 4: A FITA (9 a 13s)
> Corte para um close da parede recém-pintada, com a câmera parada. Uma fita crepe azul e larga atravessa a parede. Ela é puxada devagar, de fora do quadro, sem mostrar mão. Por baixo aparece o nome da empresa pintado, com bordas retas e perfeitas. Este é o momento principal do vídeo: o nome precisa ficar grande e legível no celular.
>
> CENA 5: FECHAMENTO (13 a 15s)
> Mesma parede. Entram o logo, o telefone e "Free estimate". Tudo fica parado até o fim, para dar tempo de ler.
>
> SOM
> Quase silêncio no começo, impacto grave quando a gota bate, música crescendo com a onda e som real da fita descolando. Use só áudio com licença comercial. O vídeo também precisa funcionar sem som.
>
> RENDER
> Meu PC é fraco, então o render é na nuvem.
> Não simule líquido escorrendo. Faça a onda no próprio material, pela distância até o ponto do impacto.
>
> TROCA DE CLIENTE
> As cenas 1 a 3 são renderizadas uma vez só e servem para todos.
> Na cena 4, separe em camadas: parede, nome e fita com fundo transparente.
> Logo, telefone e "Free estimate" são texto por cima, fáceis de editar.
> Trocar de cliente não pode exigir renderizar o vídeo inteiro de novo.
>
> ME ENTREGUE AGORA
> 1. O prompt técnico detalhado de cada cena.
> 2. Uma imagem de cada cena, na ordem.
> 3. A cena 4 com um nome curto e com um nome comprido.
> 4. O tempo estimado de render do vídeo inteiro na nuvem.
>
> Depois, pare e espere a minha aprovação.

**02:49**
> Aprovo tudo

**03:11**
> Ok vamos fazer apenas isso por hj termine e me mande aqui os 2 vídeos prontos

**05:40**
> Diretor vou ser sincero assisti enojado 
> Tanto potencial para ser desperdiçado em um video sem graça como esse
> Falta movimento de câmera 
> Um anúncio como esse deve passar emoção para quem assistir esse e o intuito de "cinema" um vídeo só com gráfico bonito está longe de ser o suficiente 
> Me diga o que pretende fazer para resolver e me mande algumas opções em múltipla escolha com o botão outro sempre ativado para observações

**16:57**
> TAREFA: refazer a câmera do vídeo de jardinagem (SAME HOUSE / NEW LAWN).
> Mantenha a casa, a grama, o cortador, as cores e a ideia. Mude só a câmera, o tempo e o enquadramento dos textos.
>
> FORMATO: vertical 9:16, 15 segundos. Converta os tempos abaixo para o fps do projeto.
>
> SENSAÇÃO: uma câmera de cinema só, contínua, pesada e suave. Cada movimento começa de onde o anterior terminou. Sem cortes, sem tremor, sem giro brusco.
>
> CENA 1 | 0,0 a 2,0 s | RACK FOCUS
> - Câmera a uns 20 cm do chão, parada.
> - Uma folha de grama seca nítida bem na frente, casa desfocada ao fundo.
> - Entre 0,8 e 1,8 s o foco passa da folha para a casa.
> - Céu cinza, cores frias. Vento leve na grama.
>
> CENA 2 | 2,0 a 5,0 s | DOLLY IN LENTO
> - A câmera avança devagar em direção à casa, em linha reta.
> - "SAME HOUSE." surge de dentro da grama seca, em duas linhas: SAME / HOUSE.
> - O texto fica inteiro e legível por pelo menos 1,5 s.
>
> CENA 3 | 5,0 a 8,0 s | TRACKING BAIXO
> - O cortador vermelho entra pela lateral.
> - A câmera desce e anda ao lado dele, rente à grama, na mesma velocidade.
> - O cortador derruba as letras de SAME HOUSE ao passar. Grama cortada voa perto da lente.
>
> CENA 4 | 8,0 a 10,5 s | SPEED RAMP (momento principal)
> - Quando o cortador cruza o centro, o tempo cai para uns 25% da velocidade.
> - Nessa câmera lenta a grama seca vira verde e o céu cinza abre em azul, acompanhando a passagem do cortador.
> - Depois acelera até o normal, com curva suave na entrada e na saída.
> - "NEW LAWN." surge na grama listrada, em duas linhas: NEW / LAWN. Legível por pelo menos 1,2 s.
>
> CENA 5 | 10,5 a 15,0 s | CRANE UP
> - A câmera sobe como uma grua, contínua, inclinando para baixo aos poucos até ver o gramado de cima.
> - Revela o nome do cliente cortado na grama, inteiro e centralizado.
> - O movimento desacelera e para em 13,0 s. Os 2 s finais ficam parados no nome, com o telefone embaixo.
> - REMOVA a transição atual em borrão, que passa a sensação de câmera de cabeça para baixo.
>
> REGRAS DE TEXTO
> - Nenhuma letra pode encostar ou sair da borda. Margem mínima de 8% de cada lado.
> - Se o nome for comprido, quebre em duas linhas ou diminua. Nunca corte.
> - Nome, logo e telefone ficam em variáveis, para trocar por cliente.
>
> REGRAS DE CÂMERA
> - Easing suave (ease in-out) em todos os movimentos. Nada linear.
> - Desfoque de movimento leve, só no cortador e na grama que voa.
> - O horizonte fica sempre reto.
>
> ENTREGA
> 1. Antes de renderizar, me explique em 5 linhas o que entendeu.
> 2. Mande uma prévia em baixa resolução e uma folha de quadros com 2 quadros por segundo.
> 3. Confira em cada quadro se algum texto está cortado e corrija antes de me mostrar.
> 4. Só renderize em alta depois que eu aprovar.

**19:19**
> Diretor está demorando demais. Nós terminamos que fazer dezenas de vídeos como esses então precisamos de eficiência e velocidade 
> Você consegue pensar em um jeito de irmos mais rápido mesmo que custe mais crédito e tokens

**19:24**
> Ok me mande o que está pronto e o que falta resumidamente

**19:26**
> Sim mas nós temos que fazer 5 vídeos e estou meio perdido no progresso me diga em porcentagem o quanto os 5 vídeos estão finalizados

**19:45**
> Sim no da pintura vamos trabalhar mais os efeitos de câmeras para deixar o vídeo mais interessante ( não sei os termos corretos mais quero um vídeo que de gosto de assistir)

**19:48**
> Pare acabo de ver uns problemas no vídeo da pintura são 5 segundos apenas de tela amarela isso nao e nosso padrão
> Vamos pensar em efeitos que podemos trabalhar lembrando que esses nomes serão trocados e precisam ser fácies de trocar me ajude a pensar em um efeitos para esse vídeo dar aquele gosto de ver e para passarmos confiança para quem está vendo
> Algo profissional e bonito

**19:54**
> Sim seu modelo está em opus.5.6 esforço extra faça um bom trabalho diante disso
> (Também estou avaliando sua performance) Mas não fique tímido kkk

**20:05**
> Cara não tô gostando

**20:07**
> Não não o detaling depois

**20:10**
> Você acha que isso pode dar problema?
> Estou em dúvida se com esses elementos de pessoa nós conseguimos entregar um melhor resultado

**20:11**
> Ok imagem teste

**20:20**
> Da pra trabalhar porém isso não pode ser o maior destaque 
> O foco tem que ser os efeitos de câmera e qualidade cinematográfica

**20:22**
> Eu digo uns 3s só

**20:52**
> Ok


## Respostas dele em múltipla escolha
O que está em negrito é o que ele marcou ou escreveu.

**11/12 18:34**
- A arte da [loja, ver PRIVADO.md] ([nome, ver PRIVADO.md]) está em português. Em que idioma sai o vídeo? → **Só português (Recommended)**
- O botão final da arte diz 'Envie sua lista pelo WhatsApp'. Qual contato vai no final do vídeo? → **Número de exemplo**

**11/12 19:35**
- Qual formato o vídeo da [loja, ver PRIVADO.md] deve ter? → **9:16 mas outra coisa errada**

**12/12 00:39**
- No vídeo do eletricista, o que ficou BOM e tem que continuar nos próximos? → **Final limpo,A escrita a mão não gostei. Cabo azul nota 06 . Palavra que vira objeto tá no caminho bom porem pode melhorar muito**
- E o que ficou FRACO no vídeo do eletricista e precisa melhorar? → **Som,Câmera e transições,Ritmo e telas vazias**
- Vídeo 1, [nome, ver PRIVADO.md] (Botox com um amigo, [preço] OFF para cada): qual ideia? → **A: Dois Enfeites (Recommended)**
- Vídeo 2, [nome, ver PRIVADO.md] (hidratação, corte e secagem, desde [preço]): qual ideia? → **A: A Mecha (Recommended)**

**12/12 01:38**
- O [nome, ver PRIVADO.md] e o [nome, ver PRIVADO.md] já são clientes ou são amostras para conquistar os dois? → **Vamos fazer os vídeos como amostras genéricas para oque aprendemos com o vídeo era [nome, ver PRIVADO.md] valer. E para vendemos de uma melhor forma**
- Que material o senhor consegue além das duas artes? → **Só as artes**
- Qual som o senhor quer nesses dois vídeos? → **Efeitos fortes,Natal sutil**
- Qual duração para cada vídeo? O do eletricista tem 17 segundos. → **12 a 15 segundos (Recommended)**

**13/12 18:30**
- Quando o senhor mandar uma arte, ideia ou site, como o Diretor deve responder primeiro? → **sao 3 interpretaçoes de como deve ser o video, qual a mensagem principal e que estilo de animaçoao deve ter sua opniao e aceita voce me manda em multipla eu escolho e passo a ideia no boatao outro que pela regra que temos deve estar sempre ativo**
- O terceiro olhar do filtro: de quem deve ser? → **Olhos do cliente (Recommended)**
- O que o Diretor pode barrar sozinho, sem esperar o senhor? → **Vídeo abaixo de nota 8,Ideia fraca**
- Além de prompt e crítica, o que mais o Diretor deve fazer? → **Biblioteca de referências,Catálogo de modelos**

**13/12 20:31**
- 1/10 · Para qual negócio é esta amostra? → **Salão de beleza (Recommended),Barbearia**
- 2/10 · Como o dono vai se imaginar dentro do vídeo? → **Fachada com o nome (Recommended),Celular do cliente**
- 3/10 · Quais informações do negócio devem aparecer? → **Nome e logo (Recommended),Serviços e preços,Contato e cidade**
- 4/10 · Qual é a mensagem principal do vídeo? → **Entra uma, sai outra (Recommended),Agenda cheia**

**13/12 20:33**
- 5/10 · Qual história deve guiar o vídeo? → **O espelho (Recommended)**
- 6/10 · Que estilo de animação o vídeo deve ter? → **Um plano só (Recommended),Ritmo de máquina**
- 7/10 · Qual deve ser o visual do vídeo? → **Preto e ouro (Recommended)**
- 8/10 · Como deve ser o som? → **Ferramentas viram música (Recommended),Trilha de cinema**

**13/12 20:36**
- 9/10 · Em que ordem e idioma produzimos as amostras? → **jarvis na verdade eu acho que apenas uma ja serve para os 2 basta termos um bom modelo de animaçao,Salão primeiro, português (Recommended)**
- 10/10 · Quais ferramentas novas o senhor aceita testar? → **por enquanto estamos com zero reais para investir mais logo vem com o tempo  oque precisar de detalhe coloca tudo no prompt quero,Só o que já temos**

**13/12 20:52**
- Para tirar a cara de IA sem gastar nada, posso baixar materiais reais gratuitos para o vídeo Espelho? → **baixa mais tenda deixar na nuvem esse computator ta no limite,Sim, fotos e luz real (Recommended)**
- Qual referência de anúncio caro o vídeo deve seguir? → **Comercial de relógio (Recommended)**

**14/12 00:14**
- O que deve acontecer no primeiro segundo do vídeo para o dono parar de rolar a tela? → **Corte na tela (Recomendado)**
- Quais cenas novas devem entrar no vídeo? → **Quanto aos efeitos me diga se consegue pensar em alguns bons para encher quero efeitos que possamos fazer com uma qualidade bem acima com o nosso podre PC**
- Qual deve ser a duração da versão nova? → **20 segundos**

**14/12 00:16**
- Quais efeitos o senhor quer ver em imagem de teste antes de entrarem no vídeo? → **Não entendi essa pergunta**

**14/12 00:22**
- De quais destas quatro imagens o senhor gostou? → **2. Espelho estilhaçado,3. Gota na lâmina,4. Ouro líquido**

**14/12 00:25**
- Posso montar o vídeo de 20 segundos com essa ordem de cenas? → **Eu gostei dos efeitos e quero poupar tempo e crédito vamos pular para a parte em que eu aumento o crédito para você fazer o prompt das animações você está fazendo um bom trabalho até agora Jarvis continue com esse nível de detalhe. De bastante atenção aos movimentos esses são bons efeitos precisam estar com boa qualidade e animações a altura. Monte o prompt mais perfeito que conseguir**

**14/12 15:05**
- Para que serve este vídeo da pedra preta (marca [nome, ver PRIVADO.md])? → **Amostra para vender,Vamos mandar com marca dgua pois estamos falando com uma agência esse e um anúncio para os clientes dela**
- Qual ideia o vídeo de 10 s deve seguir? → **Achei opções muito simples mande outras que ficariam boas e da pra fazer com boa qualidade rápido em nosso Pc**
- Quais textos devem aparecer no vídeo? → **Botão e contato,Frase da foto,Todos os textos bem encaixados com botão e contato com apenas zeros**
- O que o senhor consegue de material além desta foto? → **Só esta foto**

**14/12 15:06**
- Qual destas ideias vira o vídeo de 10 s da pedra preta? → **Ouro nos Veios,Impacto + Tempestade (Recomendado)**
- Qual nome vai na marca d'água da amostra? → **Cinematic Sites**

**14/12 15:07**
- (taça com ouro que estoura na pedra preta)? → **Espere eu aumentar o esforço**
- Que tipo de som o senhor quer neste vídeo? → **Gravações reais (Recomendado)**

**14/12 15:52**
- Qual ideia usar na vinheta do logo [nome, ver PRIVADO.md]? → **O Trilho (Recomendado)**
- Onde essa vinheta da [nome, ver PRIVADO.md] Noticias vai ser usada? → **Horizontal 16:9**
- Para quem é esta vinheta da [nome, ver PRIVADO.md]? → **Amostra para vender**

**16/12 21:36**
- Qual é o repositório do GitHub para os sites rodarem na nuvem? → **eu coloquei O DIRETOR pra rodar nao sei se foi mais ve se roda no repositorio cinematic sites la e onde estao as o nosso portifolio eu acho**
- Onde os sites devem ser publicados de graça? → **Netlify (Recomendado)**

**20/12 19:06**
- Para quem é esse site de guincho? → **Amostra genérica (Recomendado)**
- Onde fazer o site de guincho? → **quero que tenha as skills,Nuvem (Recomendado)**
- Qual efeito de cinema o site de guincho deve ter? → **Giroflex e estrada (Recomendado)**

**21/12 12:04**
- Qual é a próxima prévia que vamos entregar, senhor? → **O botão publish não está disponível para clicar por que**

**21/12 12:15**
- Essa nova prévia (amarelo, preto, azul e branco, tel [telefone, ver PRIVADO.md]) é de qual ramo e com qual nome, senhor? → **Outro guincho**

**21/12 12:16**
- Qual o nome da empresa e a cidade desse guincho, senhor? (escreva no 'Outro') → **Nome genérico**

**21/12 21:41**
- O modelo genérico é só para guincho ou tem que servir para qualquer tipo de negócio? → **Só guincho (Recomendado)**
- Posso gerar as fotos do site com IA (guincho moderno à noite, sem marca), já que é o que mais dá o 'uau'? → **Sim, fotos por IA**
- Onde produzimos esse site novo? → **Nuvem (Recomendado)**

**25/12 16:10**
- Qual história o novo vídeo de jardim deve contar? → **O balanço (Recomendado),Diretor observe as cenas que temos e pense em como podemos passar mais sentimento nelas**
- Quanta vida o vídeo de jardim deve mostrar? → **Um cachorro**
- O que faço com o vídeo de pintura, que ainda não foi animado? → **Rever a história antes (Recomendado)**

**25/12 16:45**
- O que achou do rascunho do jardim, com o balanço e o cachorro? → **Acho que você entendeu errado Claude  A partir do vídeo que ja temos que já temos renderizado, você deve criar uma história visando o vídeo que já temos, entendeu? Não criar uma nova história. Nesse dashboard que eu vi, talvez seja porque ainda não é a versão final, mas faltou muitas coisas. Eu não sei se você consegue entender. Me fala se você ficou com alguma dúvida.**
- O que achou da história nova da pintura, em que a fita protege as marcas de altura da criança na parede? → **The user did not answer this question. Make a reasonable assumption and carry on, but tell the user what assumption you made.**

**25/12 19:23**
- O que demora é o render, que hoje roda sem placa de vídeo (cerca de 16 h por vídeo em 1080). Quais caminhos o senhor quer usar para acelerar? → **4 sessões da nuvem (Recomendado),Filme mestre por nicho (Recomendado),Organizaremos o filme mestre depois**

**25/12 19:31**
- Dos 5 vídeos, só jardinagem (50%) e pintura (20%) começaram. Quais são os outros 3? → **Ok então temos 3 no zero? Disparei alguns agentes para fazermos um estudo da concorrência assim olhamos o que fizemos de bom nos 2 e implementamos nos outros 3 com um toque mais profissional o que acha?. Mas para isso temos que ter os 2 e começaram 100% prontos**

**25/12 19:37**
- Assistiu à prévia nova da jardinagem (15 s, em baixa e sem som, enviada agora no chat)? Posso começar o render final em 1080, dividido em 4 partes? → **Aprovo, pode renderizar**

**25/12 19:52**
- Vídeo da pintura: quais 2 cenas novas entram nos primeiros 10 segundos? → **Rolo de tinta de perto (Recomendado),Fita e marquinhas (Recomendado)**
- Vídeo da pintura: no final, com a casa pronta ao fundo, onde aparecem o nome e o telefone do cliente? → **Pensei em algo mostrando o cabeamento algo pra conversar bem com o pintor o que sugere?**

**25/12 20:07**
- O vídeo da pintura está parado, e o que existe até agora é só a câmera medida em desenhos de blocos. O que o senhor não está gostando? → **Não peguei sua ideia e acho que nao vai ficar tão bom**
