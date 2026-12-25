#!/bin/bash
# Previa muda de 540: todas as camadas em movimento, em lotes de ate 8 min. Rodar de novo continua de onde parou.
cd "$(dirname "$0")"; P=${PY:-/home/user/venv313/bin/python}; L=${1:-540}; A=${2:-32}; R=cache/tempos_previa_$L.txt; mkdir -p cache
roda() { for v in $(seq 40); do local t=$(date +%s); o=$("$P" "$@" 2>&1 | grep -E 'PASSADA|PAUSA|FOTO|MONTADA|ETAPA|GOTA|Error|Segmentation|File "/home'); echo "$o" >> $R; echo "LOTE [$*] $(( $(date +%s) - t ))s" >> $R; grep -q PAUSA <<< "$o" || break; done; }
for e in letra corta ar; do roda sequencia.py $L $A $e 8; done
for m in B A; do for l in cinza ouro; do roda foto.py placa $m $L 128 $l; done; done
roda aerea.py fundo $L 128
for e in pano fundo gota perto; do roda gota_anima.py $e $L 8; done
echo FIM >> $R
