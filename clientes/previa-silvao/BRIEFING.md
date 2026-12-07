# Prévia · Silvão Barbearia (Rio Verde-GO)

Prévia para a **Barbara (gerente)**, que respondeu "sim" no WhatsApp em 07/12/2026 para ver um exemplo. Lead nº 1 de `prospeccao/leads/whatsapp-brasil-2026-12-07.md`.

- Arquivo: `index.html` (HTML puro, abre direto no navegador). Fotos em `img/`, prints e vídeo em `prints/`.
- Base: `clientes/amostra-barbearia` (Irmão Nilton), com a identidade da Silvão: preto + **ouro da logo**, Bodoni Moda + Manrope.
- `noindex` na página (meta robots) e no servidor (`previas/dist/_headers`).
- **Link público: ainda não.** A credencial da Netlify foi recusada nesta sessão. Ver "Como publicar" abaixo.
- Plano B pronto para mandar já: `prints/previa-silvao-15s.mp4` (14,5 s, celular) + `prints/390-1-topo.jpg`, `390-2-servicos.jpg`, `390-3-agendar.jpg`, `390-4-fim.jpg`.

## Fontes (tudo público, lido em 07/12/2026)
- **Trinks** (trinks.com/silvao-barbearia-rv): logo, endereço da unidade 2, horários, telefone, nota 5,0 com 13 avaliações, texto de apresentação, facilidades (climatizado, bar e lanchonete, Wi-Fi, estacionamento grátis, adultos e crianças, acesso para cadeirantes, TV), formas de pagamento, regras (chegar 10 min antes; cancelar com 2 h).
- **Logo** (do Trinks): escudo dourado, rosto de bigode, "SILVÃO · BARBEARIA · DESDE 2015". Fundo preto removido em `img/logo.webp`.
- Instagram @silvao_barbearia_rv (link no Trinks; perfil não abriu, bloqueio 429). Facebook pede login.
- CNPJ público: Silvão Barbearia Ltda (empresaqui.com.br).

## O que tem no site
| Seção | Efeito | Conteúdo |
|---|---|---|
| Abertura (~2 s, toque pula, `?intro` força) | "SILVÃO" sobe letra a letra em ouro com brilho correndo; a navalha de luz corta o nome ao meio e a tela se abre | Real (nome, "desde 2015") |
| Topo | Foto assenta, título sobe, logo (selo) entra; "Aberto agora / Fechado" pelo relógio | Real; foto de banco |
| Letreiro | Faixa que acelera com a rolagem | Fatos do Trinks |
| Serviços | Lista grande, foto no cursor (no celular: 1º toque mostra, 2º chama no WhatsApp) | **Sem preço** (não é público) |
| Monte seu horário | Cápsulas que enchem de ouro líquido; mensagem pronta no WhatsApp | Real |
| A casa | 5 faixas que expandem | Facilidades reais do Trinks; fotos de banco |
| Galeria | Fotos acendem com faixa de luz | Fotos de banco (marcado "Prévia") |
| Desde 2015 | "11 anos" contando, parallax | Texto a partir do Trinks |
| Combinado da casa | Nota 5,0 conta; regras acendem palavra por palavra | Real (regras do Trinks), **sem depoimento inventado** |
| Onde fica | Horários com hoje aceso, mapa por coordenada, Instagram | Real (unidade 2) |
| Fim | Frase de borda a borda, fundo ouro | — |

## Confirmar com a Barbara
- [ ] Lista de serviços e **preços** (na prévia: Corte, Barba, Corte + Barba, Corte infantil, Sobrancelha, sem valor).
- [ ] **Endereço da unidade 1** e se o WhatsApp é um só para as duas.
- [ ] Nome do dono/fundador ("Silvão") e a história de verdade.
- [ ] Fotos: fachada, salão, equipe, 6–10 cortes (podem vir do Instagram, com autorização).
- [ ] Nomes dos barbeiros (Trinks tem "Nossa equipe", não carregou).
- [ ] Se querem o botão "Agendar" indo para o Trinks em vez do WhatsApp.

## Testado (07/12/2026)
Playwright 1440 e 390: sem erro no console, sem rolagem lateral; reduced motion: sem abertura, sem Lenis, tudo visível.

## Como publicar (link público)
1. `bash previas/montar.sh` → gera `previas/previas-netlify.zip` (com `noindex`).
2. Caminho de 1 minuto, sem token: o senhor abre **app.netlify.com/drop** (login com Google/GitHub), arrasta o .zip e renomeia o site (ex.: `previas-xyz`). Link: `https://<nome>.netlify.app/silvao/`.
3. Para eu publicar sozinho nas próximas: um token pessoal da Netlify salvo como credencial da sessão (host `api.netlify.com`).

## Pendente
- [ ] Link público (ver acima) → anotar aqui e em `clientes/README.md`.
- [ ] Nota do senhor (0–10) → `qualidade/HISTORICO.md`.
