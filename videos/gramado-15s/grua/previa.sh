#!/bin/bash
# previa.sh: os 450 quadros em 360x640, em lotes de ate 8 minutos. Quadro pronto e pulado: se cair, rode de novo
cd "$(dirname "$0")"; P=/home/user/venv313/bin/python; export MINUTOS=8; mkdir -p cache
lote() { until $P cena_grua.py $1 360 16 $2 2>&1 | grep -v "^[0-9][0-9]:\|^Fra\|^$" | tee -a cache/previa_$1.log | grep -q "NADA A FAZER"; do sleep 1; done; }
lote A 0-289 & lote B 237-390 & wait; echo PRONTO >> cache/previa_A.log
