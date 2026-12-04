#!/bin/bash
# uso: monta.sh roteiro saida.mp4 musica.wav
cd "$(dirname "$0")/comp"
R=$1; OUT=$2; M=$3; D=../render-${R%.json}
rm -rf $D; node grava.js $R $D > ../log-render-${R%.json}.txt 2>&1 || exit 1
ffmpeg -loglevel error -y -framerate 60 -i $D/m%05d.png -i $M \
  -vf "eq=contrast=1.06:saturation=1.08:gamma=0.98,unsharp=5:5:0.35,format=yuv420p" \
  -c:v libx264 -preset slow -crf 17 -profile:v high -movflags +faststart -r 60 \
  -c:a aac -b:a 192k -shortest "$OUT" && echo "PRONTO $OUT" >> ../feitos.txt
