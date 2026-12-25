"""Quanto custa por quadro ter a camera andando de verdade dentro do quintal, sem placa parada.
python camera_anda.py A|B LARG     A = seco, B = verde. Tres quadros seguidos: o primeiro paga a montagem, os outros sao o preco real"""
import sys, time; from adapta import *
CAM_ = (11.0, 1.6, .56, -4., 6., 0., 24.); PASSO = .06                 # uns 0,5 m acima do chao; 6 cm por quadro na media, 8,5 nos quadros medidos (o Blender suaviza partida e chegada)
m15.CAM = CAM_                                                          # recorte e nivel de detalhe da grama pela camera nova
import quintal as Q, montagem as M
from mathutils import Matrix
mundo, larg = sys.argv[1], int(sys.argv[2]); L = 0. if mundo == 'A' else 1.; t0 = time.time()
s = zera(); s.render.fps = 30; Q.quintal(); (Q.seco if mundo == 'A' else Q.novo)(); Q.fixo(4.2); camera_parada(s, CAM_); Q.apaga(); (Q.luz_cinza if mundo == 'A' else Q.luz_ouro)()
o = s.camera; o.location = CAM_[:3]; o.keyframe_insert('location', frame=0); o.location = (CAM_[0] + PASSO*10, CAM_[1], CAM_[2]); o.keyframe_insert('location', frame=10); render.ajusta(s, larg, 32, .5); s.render.film_transparent = False; print('CENA %s %d montada %.1fs' % (mundo, larg, time.time() - t0), flush=True)
for f in (3, 4, 5): t = time.time(); s.frame_set(f); render.passadas(s, 'camteste_%s%d_%d' % (mundo, f, larg), 32, 32, 99); print('QUADRO %s %d f%d %.1fs' % (mundo, larg, f, time.time() - t), flush=True)
t = time.time(); im = camada('camteste_%s4_%d' % (mundo, larg))['cor'] if 'camada' in globals() else M.camada('camteste_%s4_%d' % (mundo, larg))['cor']; os.makedirs(os.path.join(AQUI, 'medidas'), exist_ok=True); M.termina(im, larg, 4, os.path.join(AQUI, 'medidas', 'camera_%s_%d.jpg' % ('seco' if mundo == 'A' else 'verde', larg)), cor=M.frio_quente(L), expo=M.EXPO + .25*(1 - L)); print('MONTAGEM %s %d %.1fs' % (mundo, larg, time.time() - t), flush=True)
