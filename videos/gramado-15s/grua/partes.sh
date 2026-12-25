# Os cortes do final, num lugar so. parte -> primeiro e ultimo quadro, sempre em dezena cheia. O seco (A) vai ate 289, o verde (B) comeca em 240: na virada os dois sao fotografados
INI=(x 0 120 240 310); FIM=(x 119 239 309 449); BLOCO=10; ULT_A=289; PRI_B=240; PARADO=390
# para onde cada parte manda os blocos. A sessao que so puder usar outro ramo troca aqui por fora, por exemplo: RAMO2=meu/ramo bash final.sh 2 (e o mesmo RAMO2 na hora de juntar)
RAMOS=(x "${RAMO1:-claude/ecstatic-cray-b845mc}" "${RAMO2:-video/gramado-final-2}" "${RAMO3:-video/gramado-final-3}" "${RAMO4:-video/gramado-final-4}")
