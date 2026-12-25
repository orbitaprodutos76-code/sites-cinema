#!/bin/bash
# lotes_voo.sh: o rascunho inteiro em lotes de 8 minutos; quadro pronto e pulado
cd "$(dirname "$0")"; P=${PY:-/home/user/venv313/bin/python}; date +%s > cache/ini
for i in $(seq 1 30); do s=$($P cena_voo.py 360 0 "${1:-0-449}" 8 2>&1); echo "$s" | grep "^Q\|MUNDO\|Error"; echo "$s" | grep -q "NADA A FAZER" && break; done; date +%s > cache/fim; echo PRONTO
