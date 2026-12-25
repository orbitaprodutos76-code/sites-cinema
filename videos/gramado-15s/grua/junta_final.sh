#!/bin/bash
# junta_final.sh [saida.mp4]     busca os blocos nos 4 ramos, confere se ha um e so um de cada quadro, une e procura emenda visivel
cd "$(dirname "$0")"; source partes.sh; P=${VENV:-/home/user/venv313}/bin/python; R=${REMOTO:-origin}; S=${1:-gramado_15s_1080.mp4}; AQUI=$(git rev-parse --show-prefix); D=$(mktemp -d); export CACHE=${CACHE:-$PWD/cache}
for n in 1 2 3 4; do git fetch -q "$R" "${RAMOS[$n]}" || { echo "falta o ramo da parte $n"; exit 1; }; for f in $(git ls-tree --name-only --full-tree FETCH_HEAD "${AQUI}final/" | grep "/p${n}_"); do git cat-file blob "FETCH_HEAD:$f" > "$D/$(basename "$f")"; done; done
esp=${DE:-0}; ult=${ATE:-449}; for f in $(ls "$D" | sort -t_ -k2); do a=$((10#$(echo "$f" | cut -d_ -f2))); z=$((10#$(echo "$f" | cut -d_ -f3 | cut -d. -f1))); [ $a = $esp ] || { echo "falta do quadro $esp ao $((a-1))"; exit 1; }; esp=$((z+1)); echo "file '$D/$f'" >> "$D/lista.txt"; done
[ $esp = $((ult+1)) ] || { echo "falta do quadro $esp ao $ult"; exit 1; }
ffmpeg -y -loglevel error -f concat -safe 0 -i "$D/lista.txt" -an -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart "$S" && ffprobe -v error -show_entries stream=width,height,nb_frames,duration -of csv "$S"
$P emenda.py "$S" "$D" "${DE:-0}"; rm -rf "$D"
