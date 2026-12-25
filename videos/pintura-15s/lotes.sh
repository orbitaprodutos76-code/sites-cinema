#!/bin/bash
# Imagens paradas em tamanho final e medida de tempo. Rodar de novo continua de onde parou. Com a fila de outro filme ligada, a medida nao vale.
# ./lotes.sh fita | bairro
cd "$(dirname "$0")"; P=${PY:-/home/user/venv313/bin/python}; mkdir -p cache; R=cache/tempos.txt
roda() { for v in $(seq 40); do local t=$(date +%s); o=$("$P" "$@" 2>&1 | grep -E 'PASSADA|PAUSA|MONTADA|PRONTO|Error|Segmentation|File "/home'); echo "$o" >> $R; echo "LOTE [$*] $(( $(date +%s) - t ))s" >> $R; grep -q PAUSA <<< "$o" || break; done; }
if [ "$1" = fita ]; then roda parede.py parede 1080 64; for q in 300 328 372; do roda parede.py fita 1080 64 $q; done
else roda pingo.py gota 1080 64 12; for q in 134 262; do roda bairro.py foto 1080 64 $q; done; export POR=24; for q in 134 262 100 205; do roda bairro.py foto 810 48 $q; done; fi
echo "FIM $1" >> $R
