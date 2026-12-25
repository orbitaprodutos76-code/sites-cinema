#!/bin/bash
# Final mudo em 1080, em duas filas de lotes de ate 8 min. Rodar de novo continua de onde parou.
# ./final.sh a   placas e gota        ./final.sh b   letreiro, cortador e ar        ./final.sh monta   os 450 quadros e o arquivo
cd "$(dirname "$0")"; P=${PY:-/home/user/venv313/bin/python}; L=1080; R=cache/tempos_final_$1.txt; mkdir -p cache
roda() { for v in $(seq 60); do local t=$(date +%s); o=$("$P" "$@" 2>&1 | grep -E 'PASSADA|PAUSA|MONTADA|ETAPA|GOTA|MONTAGEM|FALTA|Error|Segmentation|File "/home'); echo "$o" >> $R; echo "LOTE [$*] $(( $(date +%s) - t ))s" >> $R; grep -q PAUSA <<< "$o" || break; done; }
date "+INICIO %s" >> $R
case $1 in
a) roda foto.py ceu $L; for m in B A; do for l in cinza ouro; do roda foto.py placa $m $L 128 $l; done; done; for e in fundo gota perto; do roda gota_anima.py $e $L 8; done;;
b) for e in letra corta ar; do roda sequencia.py $L 32 $e 8; done;;
monta) for i in 0 1 2; do roda sequencia.py $L 32 monta 8 parte=$i partes=3 & done; wait
   mkdir -p final; ffmpeg -y -loglevel error -framerate 30 -i cache/filme_$L/q%04d.jpg -c:v libx264 -preset slow -crf ${CRF:-16} -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -an final/gramado_15s_mudo.mp4;;
esac
date "+FIM %s" >> $R
