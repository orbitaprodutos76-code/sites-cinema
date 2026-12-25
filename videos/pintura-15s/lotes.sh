#!/bin/bash
# Imagens paradas em tamanho final e medida de tempo. Rodar de novo continua de onde parou. Com a fila de outro filme ligada, a medida nao vale.
cd "$(dirname "$0")"; P=${PY:-/home/user/venv313/bin/python}; mkdir -p cache; R=cache/tempos.txt
roda() { for v in $(seq 40); do local t=$(date +%s); o=$("$@" 2>&1 | grep -E 'PASSADA|PAUSA|MONTADA|PRONTO|Error|Segmentation|File "/home'); echo "$o" >> $R; echo "LOTE [${*#$P }] $(( $(date +%s) - t ))s" >> $R; grep -q PAUSA <<< "$o" || break; done; }
roda $P parede.py fita 1080 64 328
roda $P parede.py parede 1080 64
roda $P gota.py gota 1080 64 12
roda $P bairro.py foto 1080 64 134
roda $P bairro.py foto 1080 64 262
for q in 134 262 100 205; do POR=24 roda $P bairro.py foto 810 48 $q; done
roda $P parede.py fita 1080 64 372
echo FIM >> $R
