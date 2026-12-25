#!/bin/bash
# prepara.sh: deixa uma maquina vazia (Ubuntu, 4 nucleos, 16 GB) pronta para renderizar. Pode rodar de novo sem medo.
set -e
cd "$(dirname "$0")"; V=${VENV:-/home/user/venv313}
falta() { ! command -v "$1" >/dev/null 2>&1; }
if falta ffmpeg; then (apt-get update -qq && apt-get install -y -qq ffmpeg) >/dev/null; fi
# bibliotecas de sistema que o bpy abre mesmo sem tela
dpkg -s libxkbcommon0 libsm6 libxi6 libxxf86vm1 libxfixes3 libgl1 libegl1 >/dev/null 2>&1 || (apt-get update -qq; apt-get install -y -qq libxkbcommon0 libsm6 libxi6 libxxf86vm1 libxfixes3 libgl1 libegl1) >/dev/null
falta uv && pip install -q uv
[ -x "$V/bin/python" ] || uv venv -q --python 3.13 "$V"
uv pip install -q --python "$V/bin/python" bpy==5.3.1 numpy==2.5.5 pillow==13.0.0 fonttools==4.69.1 brotli==1.2.1 openexr==3.5.5
uv pip install -q --python "$V/bin/python" --no-deps opencv-python-headless==5.1.0.95
"$V/bin/python" -c "import bpy, numpy, cv2, PIL, OpenEXR, fontTools; print('blender', bpy.app.version_string, '| numpy', numpy.__version__, '| cv2', cv2.__version__)" | tail -1
# os dois ceus saem de uma conta com semente fixa: dao iguais em toda maquina
CACHE=${CACHE:-$PWD/cache} "$V/bin/python" ceu_grua.py 2>&1 | grep PASSADA || true
ls "${CACHE:-cache}"/ceu_cinza.npy "${CACHE:-cache}"/ceu_azul.npy >/dev/null && echo "PREPARADA"
