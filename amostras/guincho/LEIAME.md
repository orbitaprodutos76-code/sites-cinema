# Amostra · Guincho 24h em Goiânia

Site de demonstração da Cinematic Sites para mostrar a donos de guincho. É um arquivo só (`index.html`), sem build e sem framework.

**"Reboque Cerrado" é uma marca inventada para a amostra. Telefone, endereço e números também são falsos de propósito.** Troque tudo antes de usar para um cliente de verdade.

## Como trocar os dados

Abra `index.html` e procure, no começo do `<script>` (perto do fim do arquivo), o bloco `EMPRESA`:

```js
const EMPRESA = {
  nome: "Reboque Cerrado",       // marca fictícia
  cidade: "Goiânia",
  uf: "GO",
  telefone: "(62) 90000-0000",   // como aparece na tela
  whatsapp: "5562900000000",     // só números: 55 + DDD + número
  minutos: 30,                   // tempo máximo de chegada
  anos: 10,                      // anos de estrada
  atendimentos: 5000,            // veículos atendidos
  endereco: "[ENDEREÇO]",
  seguradoras: true,             // false esconde "Atendemos seguradoras"
  bairros: [ ... ],              // linhas de "Onde a gente chega"; cada uma abre o WhatsApp com o bairro
  cidades: [ ... ]               // cidades vizinhas: mesma lista e entram no Google (areaServed)
};
```

Troque os valores e salve. A página inteira muda sozinha: título da aba, botões de ligar (`tel:`), links do WhatsApp (`wa.me` com a mensagem pronta), dados para o Google (JSON-LD), rodapé, contadores, lista de bairros e o nome gigante do rodapé.

Cuidados:

- **WhatsApp:** só números, começando por 55 e o DDD. Exemplo: `5562912345678`. Use só um número que a empresa realmente atende no WhatsApp.
- **Números (anos, atendimentos, minutos):** precisam ser verdadeiros. Se o dono não souber, apague o bloco do número no HTML em vez de chutar.
- **Para o Google e o WhatsApp lerem certo antes do JavaScript**, troque também os textos fixos do `<head>` (o `<title>`, a `description` e as tags `og:`). Elas já vêm com o modelo preenchido.
- **Imagem de compartilhamento (`og.jpg`):** depois de publicar, troque `content="og.jpg"` por endereço completo, por exemplo `https://guincho-fulano.netlify.app/og.jpg`. O WhatsApp só mostra a imagem com o endereço completo.
- **Avaliações:** a seção "Quem já chamou" tem 3 cartões com o selo **EXEMPLO** e texto de modelo. Antes de entregar, troque por avaliações reais do Google do cliente (texto, nome e nota como estão lá) e apague o selo (`.selo` e o `::after` de `.aval figure` no CSS). Nunca invente.
- **Logo:** o losango laranja com gancho (`#i-gancho`) é da marca fictícia. Troque pelo logo do cliente.
- **Mapa estilizado** ("Onde a gente chega"): é um desenho simplificado da Grande Goiânia, não um mapa exato. Para outra cidade, redesenhe ou apague o `svg.mapa-cerrado`.
- **Mapa do rodapé:** mostra só a cidade. Com o endereço real do cliente, troque o `q=` do `iframe` pelo endereço.
- **Fotos:** todas são ilustrativas. O ideal é trocar por fotos do guincho do cliente, de preferência à noite (WebP, até 120 KB, mesmo nome de arquivo em `img/`). Não achamos foto livre de guincho brasileiro, por isso os caminhões são estrangeiros com nomes borrados.

## Como publicar (só o dono da conta Netlify)

1. Entre na Netlify e clique em **Add new site → Import from GitHub**.
2. Escolha o repositório **sites-cinema**.
3. Branch: **`amostra-guincho`**.
4. Base directory: **`amostras/guincho`**.
5. Publish directory: **`amostras/guincho`**. Build command: deixe vazio.
6. Clique em **Deploy**. O link sai no formato `https://<nome-do-site>.netlify.app/`. Dá para trocar o nome em *Site configuration → Change site name*.

## O que tem na página

Hero de noite com chuva na Avenida Araguaia: "Guincho [giroflex] 24h em Goiânia", placa "Chegamos em até 30 MIN", o guincho chegando de faróis acesos, botão gigante Ligar agora e Enviar minha localização. Depois, como uma estrada com placas de KM: serviços (3 em destaque + lista), Chame / Chegamos / Pronto em tela cheia, números, frota, mapa com bairros que já abrem o WhatsApp, pagamento, avaliações de exemplo, perguntas e rodapé laranja.

- **Barra fixa no celular** com LIGAR e WHATSAPP, visível o tempo todo, inclusive durante a abertura.
- **Enviar minha localização:** pede a posição ao navegador (até 8 s) e abre o WhatsApp com o link do Google Maps. Se a pessoa negar, mostra como mandar a localização pelo próprio WhatsApp e abre a conversa com a mensagem pronta.
- **Abertura de 1,2 s** (giroflex, faixas da estrada, a foto assentando e o guincho entrando), uma vez por sessão, com botão "Pular". Toque, rolagem ou tecla também pulam. Com "reduzir movimento" ligado no celular, não há abertura nem varredura.
- **Chuva em canvas:** leve, começa depois que a página carrega, pausa fora da tela e com a aba escondida.

## Créditos das fotos

Fotos ilustrativas, não da empresa. Foram recortadas, escurecidas e tiveram nomes de empresas borrados, por isso seguem a mesma licença (CC BY-SA). O crédito também está no rodapé da página.

| Arquivo | Original | Autor | Licença |
|---|---|---|---|
| `img/hero-celular.webp`, `img/hero-computador.webp` | [Avenida Araguaia à noite](https://commons.wikimedia.org/w/index.php?curid=127422178) | Fronteira | CC BY-SA 4.0 |
| `img/passo-1*.webp` | [Rua 9 à noite, Oeste, Goiânia](https://commons.wikimedia.org/wiki/File:Rua_9_%C3%A0_noite,_Oeste,_Goi%C3%A2nia,_maio_de_2024.jpg) | Fronteira | CC BY-SA 4.0 |
| `img/passo-2*.webp`, `img/servico-reboque.webp` | [JAF tow truck in Ebisu](https://commons.wikimedia.org/wiki/File:JAF_tow_truck_in_Ebisu.jpg) | Syced | CC0 |
| `img/passo-3*.webp` | [Bergingstruck met auto](https://commons.wikimedia.org/w/index.php?curid=747302) | não indicado no Commons | CC BY-SA 3.0 |
| `img/servico-bateria.webp` | [Commuter waits as her car battery is charged (NARA)](https://commons.wikimedia.org/wiki/File:COMMUTER_WAITS_AS_HER_CAR_BATTERY_IS_CHARGED._SHERIDAN_ROAD_IN_ROGERS_PARK_-_NARA_-_551927.jpg) | Paul Sequeira | domínio público |
| `img/servico-pneu.webp` | [Flat Tire](https://commons.wikimedia.org/wiki/File:Flat_Tire_(4189258588).jpg) | Justin Morgan | CC BY-SA 2.0 |
| `img/frota-1.webp` | [Flatbed tow trucks in Germany 01](https://commons.wikimedia.org/wiki/File:Flatbed_tow_trucks_in_Germany_Towing_Tow_trucks_in_Germany_01.jpg) | Arths-at | CC BY-SA 4.0 |
| `img/frota-2.webp` | [Bergingstruck](https://commons.wikimedia.org/w/index.php?curid=747299) | não indicado no Commons | CC BY-SA 3.0 |

A chuva, a silhueta do guincho, o mapa, os ícones, o logo e a `og.jpg` foram feitos em código para esta amostra.

## Pasta `_capturas/`

Capturas de tela do teste (celular 390×844 e computador 1440×900). Não fazem parte do site; o `netlify.toml` redireciona esse caminho para a página inicial.
