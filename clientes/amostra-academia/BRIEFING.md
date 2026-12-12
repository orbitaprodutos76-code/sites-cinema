# Amostra academia · Aresta Academia (nome fictício)

Amostra **genérica** de academia para vender a academias de **outras cidades** (Jataí, Rio Verde etc.). Tudo troca no `CONFIG` em 5 minutos.

- Prévia: https://claude.ai/artifact/UY3VQY6J9ezgirJ33JJPaR (privada até o senhor compartilhar)
- Arquivo: `index.html` (HTML puro, abre direto no navegador; mesmo formato da amostra de barbearia). Fotos em `img/`, licenças em `img/LICENCAS.md`. Prints em `prints/`.
- Cola para a visita: `COLA-DE-VENDA.md`.
- Atalhos de teste: `?intro` força a abertura, `?t=0.6` congela a abertura no segundo 0,6, `?estatico` mostra sem animação, `?quadro` pula a abertura.

## Decidido (02/12/2026)
- **Norte: skulptfitness.nl** (de `referencias/academia.md`): condensada preta gigante + verde-limão + letreiro correndo + 3 cards de benefício com foto. Do Essor pegamos só o "1ª aula por nossa conta" e o número "01/05" nas modalidades.
- **Precisa ser CLARAMENTE diferente da Body Gym** (cliente pagante, Mineiros). Comparação:

| | Body Gym | Aresta (amostra) |
|---|---|---|
| Fundo | preto | papel claro `#eeede6` |
| Destaque | vermelho + pôr do sol | **verde-limão `#c8f031`**, fotos sempre P&B |
| Fonte | Anton + Barlow | **Archivo** (uma família: condensada 62% nos títulos, normal no texto) |
| Abertura | palavras 3D em WebGL, ~5 s | **cronômetro 3-2-1-VAI em CSS/GSAP, ~2 s**, sem 3D |
| Clima | épico, trailer | editorial, direto, bem-humorado ("Chega de começar na segunda.") |

- Nome **"Aresta"**: conferido na busca (02/12) sem academia conhecida com esse nome. "Forja Fit" foi descartado: já existe a ForjaFit em Caruaru-PE.
- **Lição da Body Gym aplicada:** nada de Three.js; bibliotecas (GSAP, ScrollTrigger, Lenis) carregam **depois** do conteúdo; Lenis desligado no celular (rolagem nativa); trilho fixo das modalidades só no PC.

## O que tem no site (cada seção com UM efeito)
| Seção | Efeito |
|---|---|
| Abertura (~2,1 s, 1 vez por sessão, toque/Esc/"Pular" pula, nunca com reduzir movimento; trava de segurança em 4 s) | Tela limão, anel de cronômetro fecha enquanto 3-2-1 batem, "VAI" e o painel sobe revelando o site |
| Topo | Título em 3 linhas sobe da máscara, "segunda" com marca-texto limão; foto sai de baixo com o bloco limão deslizando; selo "Aberto agora / Fechado · abre às…" (hora de Brasília); placa "1ª aula por nossa conta" |
| Faixa corrida | Faixa preta inclinada que acelera e **inverte de sentido** com a rolagem |
| Por que treinar aqui (3 cards) | Cards caem como cartas na mesa (rotações diferentes); foto assenta no scroll |
| Modalidades | PC: seção fixa e trilho **anda na horizontal** com a rolagem · celular: carrossel nativo com setas |
| Estrutura | Números contam (900 m², 80+, 16h, 5) e uma **cortina limão** sai de cima de cada foto |
| Planos | **Calculadora**: treinos por semana + objetivo → plano sugerido, custo por treino e WhatsApp com tudo escrito; o cartão sugerido sobe e ganha selo. Cada plano abre o WhatsApp com o plano escrito |
| Professores | Foto sobe de dentro do bloco limão |
| Antes e depois | Comparador de arrastar (placeholders listrados); a linha "mostra" que arrasta ao entrar; depoimentos marcados como exemplo |
| Horários + onde fica | Dia de hoje aceso; selo aberto/fechado; mapa estilizado + botão do Google Maps |
| Fim | "BORA?" cresce de borda a borda com a rolagem + CTA |

Reduced motion: sem abertura, sem Lenis, sem cortinas, tudo visível.

## Testes (02/12/2026, Playwright)
- 1440 px e 390 px; celular com **CPU 4x mais lenta**: ~55-59 fps rolando a página inteira; sem rolagem lateral; zero erro no console; LCP < 0,5 s sem abertura; CLS do carregamento 0,03 (PC) / 0,006 (celular).
- Reduced motion em 1440 e 390: tudo visível, sem abertura.
- Observação: o trilho fixo das modalidades gera "layout shift" só durante a rolagem (normal do pin do GSAP; não conta no carregamento).
- Peso: fotos ~0,8 MB no total; JS ~120 KB (GSAP + ScrollTrigger + Lenis, do CDN).

## Nota
- Estimativa com desconto: **7,5** (abertura 7 · entrada 7,5 · design geral 7,5; conteúdo real 4 por serem fotos de banco). Ver `qualidade/HISTORICO.md`.
- O que leva a 9: fotos reais da academia vendida (fachada, salão cheio, professores de verdade) e o senhor aprovar a abertura do cronômetro. Código não resolve isso.

## Fotos que o dono precisa mandar (TODO)
1. **Aluno treinando com professor do lado** (topo; a mais importante). Horizontal para o PC, vertical para o celular.
2. Salão inteiro, de um canto, com luz acesa (estrutura).
3. Uma foto por modalidade, em aula de verdade.
4. Retrato de cada professor no salão + **CREF**.
5. Antes e depois de 3 alunos **com autorização por escrito** (LGPD e regra do CREF/CONFEF: sem promessa de resultado).
6. Fachada (onde fica). Logo, se tiver.
Fotos podem ser coloridas: o site já tem a direção P&B; se o dono preferir cor, é tirar o filtro na conversão.

## Dados que faltam (TODO, todos no CONFIG)
- [ ] Nome, cidade, WhatsApp, Instagram, endereço e link do Maps.
- [ ] Horários reais (hoje seg–qui 5h30–22h, sex até 21h, sáb 8h–13h, dom fechado).
- [ ] Planos e preços reais (hoje Básico 99, Completo 139, Anual 109/mês).
- [ ] Modalidades e horários das aulas.
- [ ] Números da estrutura (m², aparelhos).
- [ ] Professores, depoimentos reais do Google.

## Pendente
- [ ] Nota do senhor (0–10) → `qualidade/HISTORICO.md`.
- [ ] Ao fechar: trocar dados e fotos, migrar para o template Astro e publicar com domínio (Netlify/Vercel), sitemap.
