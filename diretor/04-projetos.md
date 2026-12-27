# 04. Os projetos, um por um

Ramo curto: **NUVEM** = `claude/ecstatic-cray-b845mc` no GitHub. **PC** = só em `%USERPROFILE%\cinematic-factory\clientes\`.

## 1. JARDIM (grama), 15 s: PRONTO em 1080p, falta entregar a ele
- **Ideia:** a mesma casa, o quintal morto vira gramado novo na passagem do cortador. SAME HOUSE. / NEW LAWN.
- **Arquivo final:** `videos/gramado-15s/grua/gramado_15s_1080.mp4` (NUVEM, 74 MB, 1080×1920, 450 quadros, 30 qps, mudo). Pronto em 26/12, 19h03. **[MEDIDO]** 40 emendas conferidas, nenhuma visível; nenhum tranco.
- **Prévia aprovada por ele em 25/12, 19h37:** `videos/gramado-15s/grua/previa_360.mp4` (NUVEM). *"Aprovo, pode renderizar"*.

| Quadros | Cena |
|---|---|
| 0 a 59 | Rack focus: folha seca nítida, câmera parada a 20 cm do chão; o foco passa para a casa do 24 ao 54 |
| 60 a 149 | Dolly in reto; SAME / HOUSE. sobe da palha |
| 150 a 239 | Tracking baixo ao lado do cortador; as letras caem |
| 240 a 314 | Speed ramp a 25%: o verde nasce no cortador, o céu abre, NEW / LAWN. |
| 315 a 449 | Crane up; nome cortado na grama do 373 ao 389; parado do 390 em diante, telefone embaixo |

- **Reprovadas:** (a) versão de câmera parada com gota e três passadas (`videos/gramado-15s/previa/`), 25/12: *"assisti enojado... Falta movimento de câmera"*. (b) "O balanço", história nova com cachorro, em desenho simples (`balanco/`): *"A partir do vídeo que ja temos... Não criar uma nova história"*. (c) câmera reprojetada sobre os quadros prontos (só no PC, `v3-camera\`), parada quando ele escreveu o próprio roteiro.
- **O que resolveu:** ele escreveu o roteiro de câmera; eu calculei tudo em `grua/movimento_grua.py`; prévia leve antes do final.
- **Defeito conhecido:** faixa curta de chão verde sem lâmina ao pé da varanda, perto do 350.
- **Falta:** mandar o final a ele, copiar para o OneDrive, som (lista esperando ok).
- **Depois da pintura ele quer mexer nele de novo:** manter a ideia e melhorar os efeitos de câmera (dito ao chat da nuvem em 26/12: *"temos apenas que ver os efeitos de camera e fazer algo melhor"*).

## 2. PINTURA: agora é "A gota", 20 s, feita pela nova sessão
**O que vale hoje [DECIDIDO 26/12, 23h13, no chat da nuvem "Voz como Ultron"]:** aproveitar o começo antigo, o da gota; um efeito de câmera só, seguindo a tinta que escorre; a fita tampa e sai de forma fluida; terminar com a casa inteira. Sem maquete. Até 20 s. Ordem em `videos/pintura-15s/gota/ORDEM.md`, ramo `claude/optimistic-albattani-370mwv`.
Palavras dele lá, por voz: *"eu tinha gostado de como tava o começo. Do antigo vídeo."* e *"Detestei essa maquete, sinceramente. Nós temos que fazer uma produção maior e melhor."*
**Também reprovado lá:** "As marcas do filho", com o quarto virando casa de boneca (`videos/pintura-15s/marcas/`).

**Abaixo, a versão anterior, "O voo". Está superada; serve para reaproveitar peças.**
- **Ideia, "O voo":** a casa ganha cor nova, mas o pintor protege as marcas de altura da criança. Emoção: carinho de pai e mãe. Pessoas só em sombra, 3 s ao todo.
- **Arquivo:** `videos/pintura-15s/voo/rascunho_360.mp4` (NUVEM), com `NOTAS.md`, `ORDEM.md`, `movimento_voo.py`.

| Quadros | Cena |
|---|---|
| 0 a 46 | colada na madeira velha: aviso de porta com o nome, marcas 3 e 4, sombra do menino pequeno |
| 46 a 98 | recuo rápido, a cor nasce no aviso |
| 98 a 196 | meia volta na casa, a tinta toma tudo |
| 196 a 244 | rente à parede em câmera lenta, a fita solta |
| 244 a 298 | sobe sobre o jardim, a rua ganha cor |
| 298 a 334 | mergulha de volta ao batente |
| 334 a 380 | sombra do menino maior e da mãe medindo |
| 380 a 450 | recuo final, nome, telefone, Free estimate |

- **Reprovadas ou trocadas:** (a) gota → onda de cor → rua → fita → fecho. As 8 imagens foram aprovadas (*"Aprovo tudo"*, 25/12, 2h49), mas o final foi barrado: *"são 5 segundos apenas de tela amarela isso nao e nosso padrão"*. (b) rolo de tinta com cartela de cor (só no PC, `v3-cartela\`): *"Não peguei sua ideia e acho que nao vai ficar tão bom"*.
- **Defeitos do rascunho (vistos):** tinta rachada parece barro seco; cor nasce em círculo perfeito (54 a 74); marcas fracas; sombra da mãe cai na moldura da janela; fita dura; nome sobre o telhado até o 408; luminária estourada (216 a 236); falta o aviso de filme conceito.
- **Minhas sugestões de câmera [OPINIÃO]:** meia volta mais perto e baixa (2,7 a 5 s); janela longe da sombra (11,2 a 12,7 s); manter a sombra na parede enquanto recua.
- **Não renderizar o voo em alta.** Ele preferiu recomeçar pela gota.

## 3. O MUNDO SE DOBRA, 18 s: guardado, nunca animado
- **Ideia:** o quintal morto se levanta como onda, passa por cima da câmera e revela o jardim; voo entre cercas vivas que formam o nome. 24 qps, 432 quadros.
- Ele aprovou a ideia e o storyboard (*"o storyboard tá ficando bom, continue"*, 24/12). 8 imagens em `videos/mundo-se-dobra/storyboard/` (NUVEM). Cena por cena no arquivo 09, prompt 6.
- **Por que parou:** **[CONTA]** 46 h de máquina, e trocar cliente era caro. Ele trocou pela versão de 15 s em 24/12. As peças (casa, grama, rua, céu) são a base dos outros dois. **Não apagar.**

## 4. GUINCHO: são SITES, não vídeo
- Amostra (ramo `amostra-guincho`): *"esse site esta nota 4"*, *"um caminhao todo feio e simples"*. Depois: *"está aparecendo um site feito por qualquer um"* (21/12).
- Premium, "Da pane até em casa", noite que amanhece (ramo `modelo-guincho-premium`, pasta `amostras/guincho-premium/`): *"Aprovo, pode seguir"* antes da construção. Não tenho a nota dele no site pronto.
- Duas prévias personalizadas, só no PC. Prompt inteiro no arquivo 09.

## 5. BARBEARIA E SALÃO, "O Espelho": final entregue
- **Ideia:** o espelho estilhaça, entramos pelos cacos, ferramentas mostram os serviços, o celular enche a agenda, o ouro escreve o nome na fachada. Marca inventada VERSO.
- Versão de 16 s: *"A qualidade ficou boa parabéns porém falta mais cenas"* (14/12). Virou 20 s, 600 quadros. Cenas: 0–75 estilhaço · 75–120 "Sai de outro." · 120–195 gota · 195–408 ferramentas e celular · 409–600 rua, ouro, convite.
- Som feito por código: *"os sons eu nao gostei"*. O final usa o som provisório, com o ok dele só para a prévia.
- **Tudo só no PC:** `2026-12-modelo-espelho\entrega\espelho-20s-1080-com-som-provisorio.mp4` (170 MB) e o motor em `referencia\`.
- Falta: som novo e a versão de 15 s com emoção "confiança", que ainda não tem história.

## 6. PRETTO: é um SITE, não um vídeo
- Ramo `cliente/pretto`, `clientes/pretto/BRIEFING.md` e `PLANO.md`. Dois rascunhos reprovados em 04/12, por desenhar sem foto boa, sem fonte escolhida e sem texto aprovado. Direção: preto e dourado fosco, força premium.
- Parado, esperando fotos e respostas do cliente. A marca também aparece em um dos finais do reel da Body Gym.

## 7. BODY GYM: site e reel
- **Reel "Até quando?", 27 s:** `clientes/body-gym-video/nuvem/final/` no ramo `cliente/body-gym` (dois finais, 29 MB cada). Roteiro em `ROTEIRO.md` e `nuvem/ROTEIRO-TECNICO.md`. Feito com Playwright, canvas e ffmpeg. **Sem nota dele registrada.**
- **Abertura do site:** v6 *"ficou bem ruim"*, v7 *"que trem feio"*, v11 nota 5, v13 *"que coisa feia, que animação bosta"*. A v15/v16 foi aprovada depois que ele mandou uma referência concreta. Lição: sem referência escolhida por ele, não codar abertura.

## 8. Outros vídeos (só no PC)
| Projeto | Ideia | Situação |
|---|---|---|
| Loja de material elétrico, "A Lista que Vira Loja", 17 s | palavras da lista viram produtos | Entregue em 12/12. Antes, duas versões reprovadas: foto com texto e objetos 3D em fundo azul. Gostou do final limpo; não gostou da letra à mão e do som; cabo azul nota 6 |
| "O Brinde", pedra de bancada, 10 s | taça de ouro quebra, a pedra não | Final em 1080 feito (69 MB). Sem nota registrada |
| "O Trilho", vinheta de logo, 5 s | luz risca o L e as letras batem | Prompt pronto; não achei o vídeo final no PC |
| "Dois Enfeites", estética, 15 s | dois enfeites viram os O de BOTOX | Nunca produzido |
| "A Mecha", salão, 14 s | só a ideia | Nunca produzido |
| Detailing, limpeza, barbearia de 15 s | emoção definida, sem história | No zero. Ele quer 5 vídeos ao todo; detailing vem depois da pintura |
