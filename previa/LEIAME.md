# Prévia cinematográfica · Cinematic Sites

Um site só, que muda de cara conforme o link: **estética**, **dentista** ou **pet**.
O vendedor gera o link no `gerador.html`, manda pelo WhatsApp, e o dono abre no celular.

```
previa/
  index.html     o site (HTML, CSS e JS num arquivo só, sem build)
  gerador.html   gerador de links (uso interno)
  img/           fotos em WebP (800 px celular, 1400 px computador)
  og.jpg         imagem que aparece quando o link é colado no WhatsApp
  netlify.toml   configuração da Netlify (cache das imagens, noindex)
  _capturas/     capturas de tela dos testes
```

## Publicar na Netlify (uma vez só, uns 3 minutos)

1. Entre em <https://app.netlify.com> com a conta da Cinematic Sites.
2. **Add new site → Import from GitHub → sites-cinema**.
3. Configure:
   - **Branch to deploy:** `previa-cinema`
   - **Base directory:** `previa`
   - **Publish directory:** `previa`
   - Build command: deixe vazio.
4. Clique em **Deploy**.
5. (Opcional) Em *Site configuration → Change site name*, troque o nome para algo como `cinematic-previa`.
   O endereço fica `https://cinematic-previa.netlify.app`.

Pronto. Todo push na branch `previa-cinema` atualiza o site sozinho.

**Recomendado depois de publicar:** no `index.html`, troque
`<meta property="og:image" content="og.jpg">` pelo endereço completo, por exemplo
`<meta property="og:image" content="https://cinematic-previa.netlify.app/og.jpg">`.
Alguns aplicativos só mostram a imagem da prévia do link com o endereço completo.

## Usar no dia a dia

1. Abra `https://<seu-site>.netlify.app/gerador.html`.
2. Escolha o nicho, preencha nome, nota, avaliações e WhatsApp (copie do Google Maps da empresa).
3. **Copiar mensagem** e cole na conversa do WhatsApp. Ou **Abrir prévia** para conferir antes.

### Parâmetros do link (se quiser montar na mão)

```
index.html?nicho=estetica&nome=Clínica%20Bella&nota=4.9&avaliacoes=405&wpp=5562999999999
```

| Parâmetro | O que faz | Se faltar |
|---|---|---|
| `nicho` | `estetica`, `dentista` ou `pet` | usa `estetica` |
| `nome` | nome da empresa (até 60 letras) | abertura diz "Feito para você"; topo mostra "Sua clínica", "Seu consultório" ou "Seu pet shop" |
| `nota` | nota do Google, aceita `4.9` ou `4,9` | esconde o bloco de avaliações |
| `avaliacoes` | número de avaliações | esconde o bloco de avaliações |
| `wpp` | WhatsApp da empresa; com 10 ou 11 dígitos ganha o 55 | esconde os botões de agendar |

- A abertura aparece uma vez por sessão para cada link. Para rever, abra o link numa aba anônima.
- A imagem do link no WhatsApp (`og.jpg`) é a mesma para todos: o WhatsApp não roda JavaScript.
- Tudo o que vem do link entra como texto puro (sem risco de alguém injetar código pelo nome).

## Créditos das fotos

Todas do **Pexels**, sob a [Licença Pexels](https://www.pexels.com/license/): uso comercial gratuito, sem atribuição obrigatória
(creditamos mesmo assim). Não pode vender a foto sem alteração nem sugerir que a pessoa da foto endossa o negócio.
As fotos foram recortadas, redimensionadas e tiveram a cor ajustada.

| Arquivo | Foto | Autor |
|---|---|---|
| `estetica-hero-*` | [Woman Closing Her Eyes](https://www.pexels.com/photo/3768163/) | Andrea Piacquadio |
| `estetica-cena-*` | [Close-up of a Beautiful Woman's Face](https://www.pexels.com/photo/11502506/) | Yvette LeBaron |
| `estetica-final-*` | [Woman Applying Skincare on Her Face](https://www.pexels.com/photo/7010961/) | Yan Krukau |
| `dentista-hero-*` | [Portrait of Smiling Young Woman Against Dark Background](https://www.pexels.com/photo/36177188/) | ilayda 0700 |
| `dentista-cena-*` | [Close Up Photo of Person's Smile](https://www.pexels.com/photo/7298633/) | Kindel Media |
| `dentista-final-*` | [Modern Dental Office Interior with Equipment](https://www.pexels.com/photo/30902075/) | Duy Tân Đại học |
| `pet-hero-*` | [Golden Retriever on Brown Grass Field](https://www.pexels.com/photo/4725943/) | Helena Lopes |
| `pet-cena-*` | [Content Golden Retriever in field at sundown](https://www.pexels.com/photo/5268300/) | Helena Lopes |
| `pet-final-*` | [Dog Running on Seashore Under Blue Sky and White Clouds](https://www.pexels.com/photo/1509237/) | Ray Bilcliff |

O rodapé do site avisa: "Prévia ilustrativa: fotos de banco de imagens".

## Fontes

- Estética: **Playfair Display** + Manrope. (O pedido original era Cormorant Garamond, mas a versão atual dela no
  Google Fonts desenha o acento de "ê" e "é" altíssimo e torto; num site em português isso parece erro.)
- Dentista e pet: **Fraunces** + Manrope.
- Só as fontes do nicho aberto são carregadas.

## Mexer no conteúdo

Os textos de cada nicho ficam no começo do `index.html`, no objeto `window.CS`
(frase, apoio, serviços, frase final). Palavras entre `*asteriscos*` saem em itálico na cor de destaque.
