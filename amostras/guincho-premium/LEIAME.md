# Modelo de site para guincho

Site de uma página, sem dependências. Só HTML, CSS e JavaScript.

## Trocar os dados de um cliente

1. Copie esta pasta inteira para `clientes/<nome-do-cliente>/`. Não edite a amostra.
2. Abra `site.js`. Só o bloco `EMPRESA`, no topo, muda.
3. Rode, dentro da pasta:

   ```bash
   node montar.mjs
   ```

   Isso grava os dados no `index.html` (título, links de telefone e WhatsApp, textos, cores). Sem esse passo a página ainda se corrige sozinha no navegador, mas quem abrir sem JavaScript, o Google e a prévia do WhatsApp verão os dados antigos.
4. Abra no celular, toque em **Ligar**, **WhatsApp** e **Enviar minha localização**.

| Campo | O que é |
|---|---|
| `nome`, `logo` | Sem logo, o nome aparece em letra grande. Logo clara, SVG ou PNG sem fundo: ela fica sobre a noite no topo e sobre a `corApoio` no rodapé. |
| `telefone` | Como deve aparecer na tela, com DDD. |
| `whatsapp` | Só dígitos: `55` + DDD + número. |
| `cidade`, `uf`, `cidades` | `cidades` vazio esconde "Onde a gente busca". |
| `minutos` | Tempo de chegada. Deixe `null` se o cliente não garantir. |
| `servicos` | Escolha entre `'reboque'`, `'bateria'`, `'pneu'`, `'moto'`, ou escreva um novo: `{ nome: '', frase: '', pedido: '' }`. |
| `pagamentos`, `seguradoras`, `avaliacoes`, `endereco` | Só o que for verdade. Vazio, o bloco some. |
| `corPrincipal` | Botão de ligar. A cor da letra se ajusta sozinha. |
| `corApoio` | Botão de localização, barra fixa e rodapé. |
| `fotos` | Ver abaixo. |

Se a cor do cliente for verde, prefira um tom escuro em `corPrincipal`, para não confundir com o WhatsApp.

## Fotos

- `bateria`, `pneu`, `moto`: coloque o caminho da imagem (deitada, 1200x750, até 80 KB) e ela entra na lista de serviços.
- As cinco cenas são conjuntos de arquivos feitos sob medida. O valor em `fotos` é o começo do nome (`img/resgate` usa `img/resgate-p.avif`, `-m.avif` e assim por diante). As camadas de luz e de profundidade (`-luzes`, `-ambar`, `-fundo`, `-meio`, `-carro`, `-frente`, `-noite`) foram recortadas destas fotos. Trocar uma foto de cena exige refazer as camadas dela.
- `detalhe` é um recorte da foto da estrada, e aparece só no celular, entre as cidades e o pagamento. Vazio, some.
- Originais em `img/originais/`. Não precisam ir para o ar.

## Como a página se comporta

- **Modo leve:** economia de dados, sinal 2G ou 3G, ou "reduzir movimento". Sem animação e com fotos menores. Para ver: `index.html?leve`.
- **Modo cinema:** os efeitos entram depois que a página carregou.
- **Localização:** só funciona em endereço `https`. Sem isso, o botão abre o WhatsApp com "Estou em: " para a pessoa completar. A posição vai só para a mensagem.
- Com o telefone de amostra, a página pede para não aparecer no Google. Ao colocar o número real, isso sai sozinho.

## Antes de publicar

- Quando o endereço do site estiver definido, rode `node montar.mjs https://dominio-do-cliente.com.br`. Isso grava o endereço completo da imagem que aparece quando o link é enviado no WhatsApp.
- Fontes: Archivo, licença livre em `fontes/OFL-Archivo.txt`.
