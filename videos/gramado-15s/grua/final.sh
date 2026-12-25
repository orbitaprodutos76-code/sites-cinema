#!/bin/bash
# final.sh PARTE     renderiza uma das 4 partes do filme em 1080x1920. SO RODAR COM A APROVACAO DO DONO DO PROJETO.
# Trabalha em blocos de 10 quadros. Cada bloco pronto vira um mp4 de alta qualidade e vai para o ramo da parte (partes.sh).
# Se cair, rode de novo, nesta maquina ou em outra: ele le o ramo, pula os blocos que ja estao la e continua. Nao usa nada das outras partes.
# Antes: bash prepara.sh     Teste sem alta: LARG=360 AM=8 DE=100 ATE=103 REMOTO=/repositorio/de/teste bash final.sh 1
cd "$(dirname "$0")"; source partes.sh; N=${1:?diga a parte, 1 a 4}; [ -n "${INI[$N]}" ] && [ "$N" != 0 ] || { echo "parte de 1 a 4"; exit 1; }
P=${VENV:-/home/user/venv313}/bin/python; L=${LARG:-1080}; AM=${AM:-32}; R=${REMOTO:-origin}; RAMO=${RAMOS[$N]}; export CACHE=${CACHE:-$PWD/cache} MINUTOS=8; mkdir -p "$CACHE" final
DE=${DE:-${INI[$N]}}; ATE=${ATE:-${FIM[$N]}}; RAIZ=$(git rev-parse --show-toplevel); AQUI=$(git rev-parse --show-prefix); LOG="$CACHE/final_$N.log"
[ -f "$CACHE/ceu_azul.npy" ] || { echo "rode antes: bash prepara.sh"; exit 1; }
menor() { [ "$1" -lt "$2" ] && echo "$1" || echo "$2"; }; maior() { [ "$1" -gt "$2" ] && echo "$1" || echo "$2"; }
render() { # camada, de, ate. Lotes de ate 8 minutos; quadro pronto e pulado
  [ "$2" -gt "$3" ] && return 0; local v=0
  while :; do s=$($P cena_grua.py "$1" "$L" "$AM" "$2-$3" 2>&1); echo "$s" | grep "^Q\|MUNDO\|Error" | tee -a "$LOG"; echo "$s" | grep -q "NADA A FAZER" && return 0; echo "$s" | grep -q "^Q" && v=0 || v=$((v+1)); [ $v -ge 3 ] && { echo "$s" | tail -5; return 1; }; done; }
busca() { git fetch -q "$R" "$RAMO" 2>/dev/null && PAI=$(git rev-parse FETCH_HEAD) || PAI=; }
tem() { [ -n "$PAI" ] && git cat-file -e "$PAI:${AQUI}final/$1" 2>/dev/null; }
envia() { # guarda um arquivo no ramo da parte sem mexer na pasta de trabalho
  local i t c k b; for k in 1 2 3 4 5; do busca; i=$(mktemp -u); b=$(git hash-object -w "final/$1"); GIT_INDEX_FILE=$i git read-tree "${PAI:-HEAD}"; (cd "$RAIZ"; GIT_INDEX_FILE=$i git update-index --add --cacheinfo "100644,$b,${AQUI}final/$1"); t=$(GIT_INDEX_FILE=$i git write-tree); rm -f "$i"; c=$(printf 'guarda %s do filme do jardim\n\n%s' "$1" "${RODAPE:-}" | git commit-tree "$t" -p "${PAI:-HEAD}"); git push -q "$R" "$c:refs/heads/$RAMO" && return 0; sleep $((2**k)); done; return 1; }
t0=$(date +%s); busca
for ((a=DE; a<=ATE; a=z+1)); do
  z=$(menor $((a/BLOCO*BLOCO+BLOCO-1)) "$ATE"); [ "$a" -gt $PARADO ] && z=$ATE; [ "$a" -le $PARADO ] && z=$(menor "$z" $PARADO); b=$(printf 'p%d_%03d_%03d.mp4' "$N" "$a" "$z")
  tem "$b" && { echo "JA NO RAMO $b"; continue; }
  render A "$a" "$(menor "$z" $ULT_A)" && render B "$(menor "$(maior "$a" $PRI_B)" $PARADO)" "$(menor "$z" $PARADO)" || { echo "PAROU em $b"; exit 1; }
  $P junta_grua.py "$L" "$a-$z" 2>&1 | grep "JUNTOU\|Error"; q=14
  while :; do ffmpeg -y -loglevel error -framerate 30 -start_number "$a" -i "$CACHE/fotos_$L/q%03d.png" -frames:v $((z-a+1)) -an -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset slow -crf $q -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 "final/$b" || exit 1; [ "$(stat -c %s "final/$b")" -lt 90000000 ] && break; q=$((q+2)); done      # o GitHub recusa arquivo de 100 MB
  n=$(ffprobe -v error -count_frames -show_entries stream=nb_read_frames -of csv=p=0 "final/$b"); [ "$n" = $((z-a+1)) ] || { echo "BLOCO INCOMPLETO $b: $n"; exit 1; }
  envia "$b" && echo "NO RAMO $b ($(($(date +%s)-t0)) s)" | tee -a "$LOG" || { echo "NAO CONSEGUI ENVIAR $b"; exit 1; }
done
echo "PARTE $N PRONTA: quadros $DE a $ATE em $(( ($(date +%s)-t0)/60 )) min" | tee -a "$LOG"
