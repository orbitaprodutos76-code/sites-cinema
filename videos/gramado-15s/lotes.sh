#!/bin/bash
# Imagens de prova em 1080x1920, em lotes retomaveis (cada um para sozinho perto de 8 min). Rodar de novo continua de onde parou.
# Nao renderiza sequencia: so os quadros do storyboard.
cd "$(dirname "$0")"; P=${PY:-/home/user/venv313/bin/python}; L=1080; mkdir -p cache; R=cache/tempos_1080.txt
roda() { for v in 1 2 3 4; do local t=$(date +%s); o=$("$P" "$@" 2>&1 | grep -E 'PASSADA|PAUSA|FOTO|NOME|AVISO|AEREA|MONTADA|Error|Segmentation|File "/home'); echo "$o" >> $R; echo "LOTE [$*] $(( $(date +%s) - t ))s" >> $R; grep -q PAUSA <<< "$o" || break; done; }
roda foto.py ceu $L
for m in B A; do for l in cinza ouro; do roda foto.py placa $m $L 128 $l; done; done
roda recorte.py $L 64 letra:72 letra:120 ar:120
roda recorte.py $L 64 letra:160 corta:160
roda recorte.py $L 64 letra:200 corta:200 ar:200
roda recorte.py $L 64 corta:244 letra:264 letra:310
roda aerea.py fundo $L 128
roda aerea.py nome $L 64 VELDA
roda aerea.py nome $L 64 'TALLOWBRIDGE & SONS'
echo FIM >> $R
