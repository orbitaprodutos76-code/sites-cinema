# Abertura do site da Cinematic Sites

Um filme de uma tomada só. Nesta etapa existe só a abertura: página comum, "Corta!", estúdio, claquete e chegada no guincho. O roteiro e as ideias guardadas estão em `ROTEIRO.md`.

## Abrir
Precisa de um servidor simples (módulos de JavaScript não abrem com dois cliques no arquivo). Dentro de `site-cinematic/`:

```bash
npx serve .
```

ou

```bash
python3 -m http.server 8000
```

Não tem etapa de build. Para hospedar, é só subir a pasta; todos os caminhos são relativos.

- `?2d` força a versão sem 3D (a que entra sozinha em aparelho sem WebGL).
- `?calmo` força a versão de movimento reduzido.

## Trocar o WhatsApp
No topo do script do `index.html`:

```js
const CONFIG = { whatsapp: '' };   // país + DDD + número, só dígitos
```

Vazio, "Quero o meu site" abre o WhatsApp com a mensagem pronta e a pessoa escolhe para quem mandar. **Este repositório é público:** o número só deve entrar na cópia que vai ao ar. Os textos do site ficam no objeto `TEXTOS`, logo abaixo.

## Capturar um quadro
O filme inteiro obedece a um relógio só. No console do navegador:

```js
__filme.irPara(12.5)   // para o filme nesse segundo
__filme.tocar()        // volta a andar
```

Ou pelo terminal, com o site aberto e o Playwright instalado:

```bash
node _capturas/captura.mjs http://localhost:8000/ celular 0 4 12.5 24.4 "--nome=Guincho do Zé"
```

## Antes de ir ao ar
- Tirar a linha `<meta name="robots" content="noindex,nofollow">` do `index.html`.
- Trocar o endereço da imagem do link (`og:image`) por um endereço completo, com domínio: WhatsApp e Facebook ignoram caminho relativo.
- Dentro de um `iframe` com `sandbox` sem `allow-same-origin`, a hospedagem precisa mandar `Access-Control-Allow-Origin: *`; sem isso o navegador recusa os módulos e aparece "O filme não carregou".
- Ligar a compressão (gzip ou brotli) na hospedagem. Quase todas já ligam.

## O que tem na pasta
| | |
|---|---|
| `index.html` | página comum, "Corta!", contagem e o relógio. Sozinho já aparece na tela. |
| `js/estudio.js` | cenário, câmera, luz. `PLANTA`, no topo, diz onde fica cada objeto. |
| `js/objetos.js` | refletor, câmera de cinema, trilho, painel com a madeira atrás. |
| `js/foto.js` | a foto que acorda: chuva, giroflex, faróis. |
| `js/nome.js` | o nome pintado na lataria. O texto não sai do navegador. |
| `js/filme.js` | carregamento, claquete, botões, WhatsApp. |
| `js/plano.js` · `js/som.js` | versão sem 3D · som feito na hora, sem arquivo. |
| `vendor/three.js` | three 0.188 só com as peças usadas (licença ao lado). |
