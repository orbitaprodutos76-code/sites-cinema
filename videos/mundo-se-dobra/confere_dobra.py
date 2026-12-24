"""Compara os nos de geometria com movimento.pagina() em 5 pontos: posicao (< 1 cm) e giro (< 0,5 grau)."""
import sys, os; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, os.path.join(AQUI, 'referencia')]
import bpy, dobra, movimento as mv, numpy as np; from nucleo import *; from math import *
pior = [0, 0]
for f in (104, 122, 150):
    s = zera(); dobra.linear(); D = dobra.dobrador(dobra.grupo_frente(f)); S = [8., 26., 40., 52., 80.]; P = np.array([(a, 1.5, .10) for a in S])
    espalha('teste', P, np.zeros((5, 3)), np.ones(5), np.zeros(5, int), pecas('cubo', [malha('c', *__import__('grama').esfera(1))]), dobra=D); s.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); M = [np.array(i.matrix_world) for i in dg.object_instances if i.is_instance]
    for a, m in zip(S, M):
        x, z, g = mv.pagina(a, f, .10); e = hypot(m[0][3] - x, m[2][3] - z); n = m[:3, 2]; ang = degrees(acos(np.clip(n @ np.array([-sin(g), 0, cos(g)]), -1, 1))); pior = [max(pior[0], e), max(pior[1], ang)]; print('quadro %d s=%4.1f erro %.4f m, giro %.2f graus' % (f, a, e, ang))
print('TUDO OK' if pior[0] < .01 and pior[1] < .5 else 'ERRO', pior)
