# Biblioteca de efeitos Inside Video

Montada pelo JARVIS Sócio em 29/11/2026, a partir de 10 sites premiados abertos e medidos de verdade (prints em 1440 px, peso transferido nos primeiros segundos).
Objetivo do senhor: **sites bonitos, replicáveis, que não travam, com animação e efeito de texto impecáveis**. Esta é a base da escala: cada cliente novo = escolher módulos daqui + trocar conteúdo, não começar do zero.

## Os 10 observados
| Site | Peso medido* | O que tem de melhor | Replicável com nossa stack (Astro + GSAP + Lenis)? |
|---|---|---|---|
| [obys.agency](https://obys.agency) | **1,6 MB** | Loader tipográfico, texto revelado linha a linha, hover em imagens | ✅ Sim, leve. Cuidado: o loader segura o site ~4 s (não copiar a demora) |
| [aristidebenoist.com](https://aristidebenoist.com) | **3,9 MB** | Faixa de imagens verticais que desliza e expande; tipografia mínima e precisa | ✅ Sim. Ótimo para galeria de ambiente/cardápio |
| [cuberto.com](https://cuberto.com) | 5,1 MB | Cursor magnético, cards de serviço que acendem, vídeo dentro de card arredondado | ✅ Sim |
| [darkroom.engineering](https://darkroom.engineering) | 13 MB | Título gigante em fonte "pixel/mono" que se monta; cena neon na rolagem (criadores do Lenis) | ✅ Título sim; a cena neon é pesada |
| [locomotive.ca](https://locomotive.ca) | 19,6 MB (vídeo) | **Lista de trabalhos em serifa grande com imagem que aparece no hover**; herói em vídeo | ✅ Sim. A lista-hover é perfeita para cardápio, serviços e equipe |
| [basement.studio](https://basement.studio) | 16,5 MB | Cena 3D em linhas (wireframe) + grade de logos | ⚠️ O 3D é caro; a grade de logos é fácil |
| [14islands.com](https://www.14islands.com) | 24,9 MB (vídeo) | Palavras grandes que se deformam/flutuam suavemente | ✅ Efeito de texto sim; o peso vem dos vídeos |
| [rejouice.com](https://rejouice.com) | 36,6 MB (vídeo) | **Logotipo gigante de borda a borda** + parágrafo editorial enorme | ✅ Sim; pesado só pelo vídeo |
| [gsap.com/showcase](https://gsap.com/showcase/) | — | Vitrine de sites feitos com GSAP (a nossa ferramenta) | Fonte permanente de referência |
| [buttermax.net](https://buttermax.net) | **42,9 MB** | Ainda carregando após 4,5 s | ❌ **Exemplo do que NÃO fazer**: bonito e trava |

*Peso medido com a página aberta por ~8 s; vídeo em streaming infla o número. Peso ≠ travamento, mas é o primeiro sinal.

## Módulos a construir (do mais vendável ao menos)
1. **Título que se monta** (linhas/palavras/letras sobem de máscara, com `expo.out`). Peso ~0. Base de todo site.
2. **Lista-hover com imagem** (Locomotive): cardápio, serviços, equipe. Peso baixo.
3. **Faixa de imagens que expande** (Aristide): ambiente, galeria, antes e depois.
4. **Logotipo/frase de borda a borda** (Rejouice) que reage ao scroll.
5. **Produto montando no scroll** (Apple): sequência de imagens WebP/AVIF desenhada num `<canvas>`. Hambúrguer, garrafa, ração, tênis.
6. **Cursor magnético + botões que puxam** (Cuberto).
7. **Números e preços em placar** (já temos, Lord).
8. **Abertura 3D** (já temos: pedra da Lord, letras com imagem da Body Gym), sempre com quadro parado de reserva.

## Regras para NÃO travar (inegociáveis)
- **Orçamento por página:** até **2,5 MB no carregamento inicial** (sem vídeo) e **JS até 300 KB**. Abertura 3D e vídeos carregam **depois** que a tela aparece.
- **Texto e transição = CSS/GSAP**, nunca WebGL. É o "uau" mais barato que existe.
- **3D só na abertura ou num momento único**, com imagem parada de reserva; no celular, resolução reduzida (DPR ≤ 1,5) e menos partículas.
- **Vídeo:** curto, sem som, MP4/WebM comprimido, com pôster, carregado só quando entra na tela.
- **Sequência de imagens:** no máximo ~80 quadros WebP/AVIF, pré-carregados aos poucos.
- **Animar só `transform` e `opacity`**; pausar tudo que sai da tela.
- **Teste antes de entregar:** Playwright com CPU 4× mais lenta e celular de 390 px. Se cair de ~50 fps ou o LCP passar de 2,5 s, corta efeito.
- **Nada de loader que segura o site**: no máximo 1,5 s, e só se esconder carregamento de verdade.
