# Amostra · Guincho 24h em Goiânia

Site de demonstração da Cinematic Sites para mostrar a donos de guincho. É um arquivo só (`index.html`), sem build e sem framework.

**Telefone, nome, endereço e números são falsos de propósito.** Troque tudo antes de usar para um cliente de verdade.

## Como trocar os dados

Abra `index.html` e procure, no começo do `<script>` (perto do fim do arquivo), o bloco `EMPRESA`:

```js
const EMPRESA = {
  nome: "[NOME DO GUINCHO]",
  cidade: "Goiânia",
  uf: "GO",
  telefone: "(62) 90000-0000",   // como aparece na tela
  whatsapp: "5562900000000",     // só números: 55 + DDD + número
  minutos: 30,                   // tempo máximo de chegada
  anos: 10,                      // anos de estrada
  atendimentos: 5000,            // veículos atendidos
  endereco: "[ENDEREÇO]",
  seguradoras: true,             // false esconde "Atendemos seguradoras"
  bairros: [ ... ],              // lista que aparece em "Onde atendemos"
  cidades: [ ... ]               // cidades: viram placa amarela e entram no Google (areaServed)
};
```

Troque os valores e salve. A página inteira muda sozinha: título da aba, botões de ligar (`tel:`), links do WhatsApp (`wa.me` com a mensagem pronta), dados para o Google (JSON-LD), rodapé, contadores e lista de bairros.

Cuidados:

- **WhatsApp:** só números, começando por 55 e o DDD. Exemplo: `5562912345678`. Use só um número que a empresa realmente atende no WhatsApp.
- **Números (anos, atendimentos, minutos):** precisam ser verdadeiros. Se o dono não souber, apague o bloco do número no HTML em vez de chutar.
- **Para o Google e o WhatsApp lerem certo antes do JavaScript**, troque também os textos fixos do `<head>` (o `<title>`, a `description` e as tags `og:`). Elas já vêm com o modelo preenchido.
- **Imagem de compartilhamento (`og.jpg`):** depois de publicar, troque `content="og.jpg"` por endereço completo, por exemplo `https://guincho-fulano.netlify.app/og.jpg`. O WhatsApp só mostra a imagem com o endereço completo.
- **Avaliações:** a seção "Quem já chamou" tem 3 caixas "Cole aqui". Cole só avaliações reais do Google do cliente (texto, nome e nota como estão lá). Nunca invente.
- **Mapa do rodapé:** mostra só a cidade. Com o endereço real do cliente, troque o `q=` do `iframe` pelo endereço.
- **Fotos da frota:** são ilustrativas. O ideal é trocar por fotos do guincho do cliente (WebP, até 120 KB, mesmo nome de arquivo em `img/`).

## Como publicar (só o dono da conta Netlify)

1. Entre na Netlify e clique em **Add new site → Import from GitHub**.
2. Escolha o repositório **sites-cinema**.
3. Branch: **`amostra-guincho`**.
4. Base directory: **`amostras/guincho`**.
5. Publish directory: **`amostras/guincho`**. Build command: deixe vazio.
6. Clique em **Deploy**. O link sai no formato `https://<nome-do-site>.netlify.app/`. Dá para trocar o nome em *Site configuration → Change site name*.

## O que tem na página

Hero com "Guincho 24h em Goiânia", "Atendendo agora", placa "Chegamos em até 30 MIN" e os botões Ligar, WhatsApp e Enviar minha localização; serviços (7); como funciona (3 passos); números; frota; onde atendemos; pagamento; espaço para avaliações; perguntas frequentes; rodapé com mapa.

- **Barra fixa no celular** com LIGAR e WHATSAPP, visível o tempo todo, inclusive durante a abertura.
- **Enviar minha localização:** pede a posição ao navegador (até 8 s) e abre o WhatsApp com o link do Google Maps. Se a pessoa negar, mostra como mandar a localização pelo próprio WhatsApp e abre a conversa com a mensagem pronta.
- **Abertura de 1,2 s** (giroflex e faixas da estrada), uma vez por sessão, com botão "Pular". Toque, rolagem ou tecla também pulam. Com "reduzir movimento" ligado no celular, não há abertura nem varredura.
- **Estrada noturna em canvas:** pausa fora da tela e com a aba escondida.

## Créditos das fotos

Fotos ilustrativas, não da empresa. Foram recortadas, escurecidas e tiveram nomes de empresas borrados, por isso seguem a mesma licença (CC BY-SA). O crédito também está no rodapé da página.

| Arquivo | Original | Autor | Licença |
|---|---|---|---|
| `img/frota-1.webp` | [Flatbed tow trucks in Germany 01](https://commons.wikimedia.org/wiki/File:Flatbed_tow_trucks_in_Germany_Towing_Tow_trucks_in_Germany_01.jpg) | Arths-at | CC BY-SA 4.0 |
| `img/frota-2.webp` | [Bergingstruck (tow truck)](https://commons.wikimedia.org/w/index.php?curid=747299) | não indicado no Commons | CC BY-SA 3.0 |
| `img/frota-3.webp` | [Bergingstruck met auto (tow truck with car)](https://commons.wikimedia.org/w/index.php?curid=747302) | não indicado no Commons | CC BY-SA 3.0 |

A estrada do topo, os ícones e a `og.jpg` foram feitos em código para esta amostra.

## Pasta `_capturas/`

Capturas de tela do teste (celular 390×844 e computador 1440×900). Não fazem parte do site; o `netlify.toml` redireciona esse caminho para a página inicial.
