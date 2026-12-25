#!/bin/bash
# Medida do final em 1080, com a maquina livre. O que sai aqui ja serve para o final. ./medida.sh
cd "$(dirname "$0")"; P=${PY:-/home/user/venv313/bin/python}; R=cache/tempos_medida.txt
m() { local t=$(date +%s.%N); "$P" "$@" 2>&1 | grep -E 'PASSADA|FOTO|Error' >> $R; echo "MEDIDA [$*] $(echo "$(date +%s.%N) - $t" | bc | cut -c1-6)s" >> $R; }
#m recorte.py 1080 64 letra:78 letra:275; m recorte.py 1080 64 corta:150 corta:205 corta:240; m recorte.py 1080 64 rastro:268 ar:90
"$P" - 2>&1 <<'X' | grep -E 'PASSADA|OK|Error' >> $R
import sys; sys.argv = ['x']; import gota_anima as G
G.FUNDO = [30]; G.roda('fundo', 1080, 1.); f = G.falta; G.CORTE_ = 44
import builtins
G.falta = lambda n, p=1: f(n, p) if any(k in n for k in ('pano', '_q50_', '_q20_')) else False
print('OK gota'); G.roda('gota', 1080, 1.); print('OK perto'); G.roda('perto', 1080, 1.)
X
echo FIM >> $R
