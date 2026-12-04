# Amostra · Restaurante Brasil (Pompano Beach + Boca Raton, FL)

Amostra de prospecção, em inglês, para abordar o Anésio Lacerda (dono). Lead nº 3 de `prospeccao/leads/brasileiros-eua-2026-12-03.md`.
**Origem do dono agora confirmada:** a página "Our Story" do site conta que ele é brasileiro, morou em Framingham (MA) e comprou o restaurante em 2008.

- Arquivo: `index.html` (HTML puro). Fotos em `img/`, prints em `prints/`.
- Base: `clientes/chapa-77-en` (mesmas animações), adaptada para buffet com 2 unidades.
- Prévia publicada: **nenhuma** (ver TODO).

## A dor que a amostra resolve
No site atual o link **"Menu" leva a `#`** (lugar nenhum) e **não há pedido online**. Na amostra: cardápio com foto de cada prato (dados reais do buffet deles), um quadro **"Today's buffet"** que já abre no dia de hoje (fuso da Flórida) e troca por unidade e por dia, e o formulário **"Order ahead for pickup"** com escolha da unidade e horário de retirada (só horários em que a unidade está aberta).

## Fontes (públicas, lidas em 02/12/2026)
- restaurantebrasil.com (Home, Our Buffet, Our Story): logo, 11 fotos profissionais de 2019, endereços, telefones e horários das 2 unidades, lista do grill / buffet quente / frio, especiais de cada dia por unidade, história e frase do Anésio, linha do tempo (2007, 2008, 2013).
- Restaurantji: 4,3 com 172 avaliações (não usado no site; sem fala pública conferida).

## Decisões
- Topo cor de carvão (churrasqueira) com BRASIL em amarelo do "S" do logo e o laranja do logo nos destaques; seção final em laranja.
- Cardápio sem preço (o site deles não tem preço); a coluna de preço mostra quando o prato aparece (Daily, Saturday, Rotating).
- Sem seção de avaliações: não achei falas públicas que eu pudesse conferir. No lugar, a história da família.
- Formulário é demonstração (não há número de WhatsApp público); a mensagem diz isso.

## Testado
Playwright 1440 e 390: sem rolagem lateral, sem erro, reduced motion OK. Quadro do dia: Boca + sábado mostra feijoada, beef stew, frango, tilápia; "Add a buffet plate" escreve no pedido e marca a unidade.

## Pendente / TODO
- [ ] **Link de prévia**: não publiquei no claude.ai (a ferramenta não publica página com nome/logo de empresa real). Prints em `prints/`.
- [ ] Preços (buffet por peso? preço fixo?) e se fazem entrega/catering.
- [ ] Ligar o formulário ao sistema dele (POS, SMS ou e-mail) e conferir se os especiais do dia ainda são os de 2019.
- [ ] Avaliações reais do Google das 2 unidades.
- [ ] Nota do senhor (0–10) → `qualidade/HISTORICO.md`.
