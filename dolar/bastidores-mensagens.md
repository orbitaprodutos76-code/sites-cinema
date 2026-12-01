# Bastidores: produzir para quem já vende (white-label)

> Ideia do Sócio: em vez de caçar o cliente final, oferecer as nossas mãos a quem **já vende** landing page por US$ 1.000 a US$ 6.000 e está com a agenda cheia. Eles vendem e nós produzimos; o nome deles fica no trabalho.
> O senhor copia o **inglês**. A tradução (🇧🇷) fica embaixo só para ele entender.

## A lista (`dolar/bastidores.csv`)
- **50 estúdios e freelancers** que vendem landing page em **Framer e Webflow** no Dribbble, com preço público de US$ 900 a US$ 25.000. Priorizei EUA, Reino Unido, Europa e Dubai, quem é PRO no Dribbble e quem tem mais serviços à venda ao mesmo tempo.
- **11 têm e-mail público**; os outros 39 recebem mensagem pelo próprio Dribbble (conta grátis, a partir de 13 anos).

**Sendo honesto sobre o que o Sócio pediu e o que deu para fazer daqui:**
- **"Top Rated do Upwork" não deu para conferir:** o Upwork bloqueia meu acesso (erro 403). Troquei pelo Dribbble, que mostra preço, portfólio e contato.
- **"Sinais de sobrecarga":** só 1 dos 50 está marcado como indisponível. O sinal que sobrou é indireto: muitos serviços à venda ao mesmo tempo, e um estúdio pequeno com 5 a 11 ofertas abertas provavelmente precisa de mãos. Avaliações recentes reclamando de prazo não consegui ler.
- **"10 posts [Hiring] do Reddit e das comunidades":** o Reddit bloqueia meu acesso, o fórum do Webflow foi fechado e o diretório do Framer devolve erro 429. **Não vou inventar post.** Em vez disso, o roteiro de 5 minutos por dia abaixo faz o senhor achar os posts frescos, que é o que importa: post de 3 dias atrás já tem 40 respostas.

### Onde achar pedidos [Hiring] frescos (5 min por dia)
| Onde | Link | O que procurar |
|---|---|---|
| Reddit r/forhire | https://www.reddit.com/r/forhire/search/?q=%5BHiring%5D+website&sort=new&restrict_sr=1 | Título com **[Hiring]** e "website", "landing", "Webflow", "Framer". Responder em menos de 2 horas. |
| Reddit r/webflow e r/framer | https://www.reddit.com/r/webflow/new/ · https://www.reddit.com/r/framer/new/ | Posts "looking for a developer", "need help finishing a site" |
| Comunidade do Framer | https://www.framer.community/ | Canal de jobs |
| Contra (vagas) | https://contra.com/jobs | Filtrar por "Framer" e "Webflow" (para ver; aplicar só com conta regular) |
| X / Twitter | buscar `"looking for a framer dev"` e `"need a webflow developer"` | Ordenar por "Latest" |

Quando achar um post, anote em `dolar/bastidores.csv` (nova linha, `canal_de_contato = reddit` e o link).

---

## 1. Primeira mensagem (até 80 palavras)
> **Subject:** Extra hands for your landing pages
>
> Hi {first name}, love your {project name} work on Dribbble.
>
> I run a small studio that builds cinematic landing pages (GSAP, scroll animation, 3D) as a white-label partner, under your name. live sample (open it on your phone): https://claude.ai/artifact/ReFKVgFBdvsDN5eRQbwVwS
>
> Offer to start: your next landing page for **US$ 300, and you only pay if your client approves it**. After that, US$ 450 per landing.
>
> Written communication, delivery in 5 days. Worth a try on your next project?
>
> {your name} · Cinematic Sites

🇧🇷 **Tradução:**
> **Assunto:** Mãos extras para as suas landing pages
>
> Oi {primeiro nome}, adorei o seu trabalho {nome do projeto} no Dribbble.
>
> Tenho um estúdio pequeno que faz landing pages cinematográficas (GSAP, animação na rolagem, 3D) como parceiro white-label, com o nome de vocês. Amostra de 20 segundos: {link do vídeo}
>
> Oferta para começar: a sua próxima landing page por **US$ 300, e você só paga se o seu cliente aprovar**. Depois disso, US$ 450 por landing.
>
> Comunicação por escrito, entrega em 5 dias. Vale testar no seu próximo projeto?
>
> {seu nome} · Cinematic Sites

**Regras de envio:**
- Personalize **sempre** `{project name}` com um trabalho real do perfil. Mensagem genérica é ignorada, e no Dribbble pode virar denúncia de spam.
- Máximo de **10 por dia**. É contato comercial pontual, não disparo em massa (bom senso de LGPD e regras do Dribbble).
- Vídeo: Lord para quem faz serviço/local; Body Gym para quem faz fitness e lifestyle.

---

## 2. Follow-up do dia 3
> Hi {first name}, quick follow-up. If it helps, send me any landing page you've already sold (even a Figma file) and I'll show you the opening animation I'd build for it, free, in 48 hours. No commitment.

🇧🇷 Oi {primeiro nome}, só retomando. Se ajudar, me mande qualquer landing page que vocês já venderam (até um arquivo do Figma) e eu mostro a abertura animada que eu faria para ela, de graça, em 48 horas. Sem compromisso.

*(A amostra grátis é só a **abertura**, umas 2 a 3 horas de trabalho, nunca o site inteiro.)*

## 3. Follow-up do dia 7 (último)
> Hi {first name}, last note from me. If your calendar fills up and a client wants something more cinematic than usual, keep this link: https://claude.ai/artifact/ReFKVgFBdvsDN5eRQbwVwS. US$ 300 for the first one, paid only if your client approves. Have a great week.

🇧🇷 Oi {primeiro nome}, última mensagem minha. Se a sua agenda lotar e um cliente quiser algo mais cinematográfico que o normal, guarde este link: {link do vídeo}. US$ 300 pela primeira, paga só se o seu cliente aprovar. Ótima semana.

*Sem resposta depois do dia 7: marcar `status = sem resposta` no CSV e não insistir.*

---

## 4. Respostas prontas para as perguntas mais comuns
**"Can we jump on a call?"**
> I keep everything in writing so nothing gets lost, and I usually reply within a few hours. Send me the brief and I'll come back with a plan and a timeline today.

🇧🇷 "Dá para fazer uma chamada?" Eu deixo tudo por escrito para nada se perder, e costumo responder em poucas horas. Me mande o briefing e eu volto hoje com um plano e um prazo.

**"Which tools do you use?"**
> Custom code (HTML/CSS, GSAP, Three.js) deployed on Netlify or Vercel. If your client needs Webflow or Framer, I can rebuild the animation inside it or embed it.

🇧🇷 "Que ferramentas você usa?" Código próprio (HTML/CSS, GSAP, Three.js), publicado na Netlify ou na Vercel. Se o cliente precisar de Webflow ou Framer, eu refaço a animação dentro dele ou incorporo.

⚠️ **Atenção:** se o parceiro exigir o site **dentro** do Webflow ou do Framer, cobre como Cinematic (US$ 450) desde o início. Montar no construtor dá mais trabalho, e o senhor ainda não tem portfólio nessas ferramentas.

---

## 5. Contrato simples (white-label)
> Mandar como texto no e-mail ou em PDF. O "OK" por escrito da agência vale como aceite. Para valor acima de US$ 1.000, pedir para um contador revisar.

### WHITE-LABEL SERVICE AGREEMENT
**Between:** {Agency name} ("Agency") and {MEI legal name, CNPJ} ("Studio").

1. **Scope.** Studio will design and build the landing page described in the brief attached (1 page, up to {N} sections, 2 rounds of revisions). Anything outside the brief is quoted separately.
2. **Trial project.** The first project costs **US$ 300** and is paid **only if the Agency's client approves** the final version. If the client does not approve, Agency owes nothing and **may not use any part of the work**.
3. **Following projects.** **US$ 450** per landing page. **50% upfront** before work starts, 50% on delivery.
4. **Files and ownership.** Source files and the live site are handed over **only after full payment**. Upon payment, all rights transfer to the Agency (and its client).
5. **White-label.** Studio will not contact the Agency's clients, will not show the work publicly as its own and will not reveal the partnership, unless the Agency agrees in writing. The Agency may present the work under its own name.
6. **Timeline.** Delivery in 5 business days after the brief and all assets (logo, photos, texts) are received. Delays in assets move the date.
7. **Payment.** By bank transfer or Wise to the Studio's account, in US dollars, with an invoice. Each party pays its own taxes and fees.
8. **Non-solicitation.** For 12 months, neither party will hire or work directly with the other's clients introduced through this agreement.
9. **Acceptance.** Replying "I agree" to this e-mail is acceptance of these terms.

🇧🇷 **Tradução, cláusula por cláusula:**
1. **Escopo:** o estúdio desenha e constrói a landing page do briefing anexo (1 página, até {N} seções, 2 rodadas de ajuste). O que estiver fora do briefing é orçado à parte.
2. **Projeto-teste:** o primeiro custa **US$ 300** e só é pago **se o cliente da agência aprovar**. Se não aprovar, a agência não paga nada e **não pode usar nenhuma parte do trabalho**.
3. **Projetos seguintes:** **US$ 450** por landing, **50% adiantado** antes de começar e 50% na entrega.
4. **Arquivos e direitos:** arquivos e site no ar **só depois do pagamento total**. Pago, os direitos passam para a agência e o cliente dela.
5. **White-label:** o estúdio não procura os clientes da agência, não mostra o trabalho como seu e não revela a parceria sem autorização por escrito. A agência pode apresentar o trabalho com o nome dela.
6. **Prazo:** 5 dias úteis depois de receber o briefing e todo o material (logo, fotos, textos). Atraso no material empurra a data.
7. **Pagamento:** transferência ou Wise para a conta do estúdio, em dólar, com invoice. Cada um paga os seus impostos e taxas.
8. **Não aliciamento:** por 12 meses, ninguém contrata nem trabalha direto com os clientes do outro apresentados por este acordo.
9. **Aceite:** responder "I agree" a este e-mail vale como aceite.

**Por que essas cláusulas protegem o senhor:**
- A cláusula 2 limita o risco do "só paga se aprovar": se o cliente não aprovar, a agência **não pode usar** o trabalho.
- A cláusula 4 impede receber o site e sumir sem pagar.
- A cláusula 5 deixa o senhor **mostrar o trabalho no portfólio só com permissão**. Peça essa permissão logo no primeiro projeto.
- O contrato sai no nome do **MEI** (ver `dolar/receber-pagamento.md`, que trata do problema do CNAE).

## Contas rápidas
| | Recebe | Horas (meta) | Por hora |
|---|---|---|---|
| Teste (aprovado) | US$ 300 | 12 h | US$ 25 |
| Seguintes | US$ 450 | 10 h (reaproveitando efeitos) | US$ 45 |

Meta do mês 1: **2 parceiros fixos** mandando 2 landings por mês cada = US$ 1.800/mês.
