# Prévias públicas

Uma pasta servida num site gratuito (Netlify) para mandar UM link que abre em qualquer celular: `https://<site>.netlify.app/<cliente>/`.

- Lista de prévias: array `LISTA` em `montar.sh` (`caminho:pasta-do-cliente`).
- `bash previas/montar.sh` gera `previas/dist/` e `previas/previas-netlify.zip`.
- Tudo sai com `noindex` (cabeçalho `X-Robots-Tag` em `_headers`, `robots.txt` bloqueando tudo, e meta robots em cada página). Prévia não aparece no Google.
- Publicar: arrastar o .zip em app.netlify.com/drop (manual) ou, com token salvo como credencial da sessão para `api.netlify.com`, o Claude publica pela API.
- Nunca gravar token no repositório.

| Caminho | Cliente | Link |
|---|---|---|
| `/silvao/` | `clientes/previa-silvao` | aguardando publicação |
