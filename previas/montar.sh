#!/usr/bin/env bash
# Monta a pasta de prévias públicas (previas/dist) e o .zip para o Netlify Drop.
# Uso: bash previas/montar.sh   → cada linha de LISTA vira https://<site>.netlify.app/<caminho>/
set -euo pipefail
cd "$(dirname "$0")/.."
LISTA=(
  "silvao:clientes/previa-silvao"
)
rm -rf previas/dist && mkdir -p previas/dist
for item in "${LISTA[@]}"; do
  caminho="${item%%:*}"; origem="${item#*:}"
  mkdir -p "previas/dist/$caminho"
  cp "$origem/index.html" "previas/dist/$caminho/"
  mkdir -p "previas/dist/$caminho/img" && find "$origem/img" -maxdepth 1 -type f ! -name '*.md' -exec cp {} "previas/dist/$caminho/img/" \;
done
# prévia não pode aparecer no Google
cat > previas/dist/_headers <<'H'
/*
  X-Robots-Tag: noindex, nofollow, noarchive
H
printf 'User-agent: *\nDisallow: /\n' > previas/dist/robots.txt
printf '<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>Prévias</title><p>Nada aqui.</p>\n' > previas/dist/index.html
(cd previas/dist && rm -f ../previas-netlify.zip && zip -qr ../previas-netlify.zip .)
echo "Pronto: previas/dist e previas/previas-netlify.zip"
