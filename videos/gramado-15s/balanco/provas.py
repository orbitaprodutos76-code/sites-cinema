"""As quatro provas do cachorro no quintal do filme, sem balanco.
python provas.py N LARG AMOSTRAS            quadro inteiro (N = 1 deitado, 2 correndo de frente, 3 em pe, 4 correndo de lado)
python provas.py N LARG AMOSTRAS perto      recorte so do cachorro; LARG e a largura do quadro inteiro
python provas.py N LARG AMOSTRAS solto      cachorro recortado em PNG transparente e a sombra em outro PNG"""
import sys, os, time; from math import degrees, atan2, radians, cos, sin
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.dirname(A)]
from adapta import *; import cachorro as K, escultura as E, pelo; from PIL import Image; from mathutils import Matrix
n, larg, am = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); modo = sys.argv[4] if len(sys.argv) > 4 else ''; FIOS = int(os.environ.get('FIOS', 600000)); t0 = time.time()
FILME, BAIXA = tuple(m15.CAM), (18.81, -2.64, 1.02, 31.59, .24, -.24, 35.)      # a camera do filme atual; e a da prova 3, comecada antes de o balanco cair
PISO = .36                                                                        # piso da varanda na casa pronta
P3 = (21.89, -.48, 200.3)
#      camera, luz (0 cinza seco, 1 sol verde), lugar x y, rumo, pose, passos por quadro (m), fase
PROVA = {1: (FILME, 0, (28.42, 1.95), 186., 'deitado', 0, 0), 2: (FILME, 1, (7.9, -.25), 176., 'galope', .30, .84), 3: (BAIXA, 1, P3[:2], P3[2], 'em_pe', 0, 0), 4: (FILME, 1, (8.3, .1), 97., 'galope', .30, .20)}
C, L, lugar, rumo, pose, passo, fase = PROVA[n]; nome_ = 'prova%d_%d%s' % (n, larg, '_' + modo if modo else ''); SAI = os.environ.get('SAIDA', os.path.join(A, 'provas')); os.makedirs(SAI, exist_ok=True); m15.CAM = C
import quintal as Q, montagem as MT
chao = lambda x, y: float(Q.relevo(np.array([x]), np.array([y]))[0]*(.55 if L else 1.) + (CHAO_NOVO if L else 0))
def corpo(q):
    r = radians(rumo); p = np.array((lugar[0] + cos(r)*passo*q, lugar[1] + sin(r)*passo*q, 0.)); g = (degrees(atan2(C[1] - p[1], C[0] - p[0])) - rumo + 180) % 360 - 180
    if pose == 'deitado': P, d = K.deitado(float(np.clip(g, -30, 30)), -3, 5), (0, 0, -.280); p[2] = PISO
    elif pose == 'galope': P, h = K.galope(fase + q*passo/2.1, float(np.clip(g, -28, 28))*.6); d = (0, 0, h); p[2] = chao(*lugar)
    else: P, d = K.em_pe(float(np.clip(g, -45, 45)), -6, 8), (0, 0, 0); p[2] = chao(*lugar)
    return K.arma(P, d), E.Rz(rumo), p
M, R, p = corpo(0); M1 = corpo(1) if passo else None; Rc, tc = M['cab']; alvo = ((np.array(C[:3]) - p) @ R - tc) @ Rc - K.AT - (.11, 0, .008); alvo /= np.linalg.norm(alvo); alvo[1:] = np.clip(alvo[1:], -.40, .40); F0 = 10
s = zera(); s.render.fps = 30; Q.quintal()
if modo == 'solto': camera_parada(s, C)
else: (Q.novo if L else Q.seco)(); Q.fixo(4.2); camera_parada(s, C)
Q.apaga(); (Q.luz_ouro if L else Q.luz_cinza)(); s.frame_set(F0); t1 = time.time(); print('QUINTAL %.1fs' % (t1 - t0), flush=True)
dist = np.linalg.norm(p - np.array(C[:3])); px = C[6]/36*larg*16/9/dist; obs = pelo.poe(s, M, fios=FIOS, mundo=(R, p), f0=F0, M1=M1, olhar=alvo if n in (1, 3) else None, abre=.60 if n == 1 else .95, grosso=float(np.clip(.16/px, .00016, .00060)))
if n == 3: antes = set(bpy.data.objects); pelo.bolinha(s, (21.86, -.49, chao(21.86, -.49) + .046), velha=.45); obs += [o for o in bpy.data.objects if o not in antes]
print('CACHORRO %.1fs (%.0f px por metro)' % (time.time() - t1, px), flush=True)
render.ajusta(s, larg, 16, .5 if passo else 0.); s.cycles.transmission_bounces = s.cycles.max_bounces = 8
if modo:                                                                          # janela em volta dele
    X = np.array([R @ (M[o][0] @ K.JUNTA[o] + M[o][1]) + p for o in ('ded_E', 'ded_D', 'pat_E', 'pat_D', 'rab3', 'rab5', 'bacia')] + [R @ (Rc @ (K.AT + q) + tc) + p for q in ((.19, 0, -.05), (.05, .08, .06), (.05, -.08, .06))]); fr, di, ci = m15.base(C); d = X - np.array(C[:3]); k = C[6]/36*1920/(d @ fr); x, y = 540 + k*(d @ di), 960 - k*(d @ ci); f = .11*k.max() if modo == 'perto' else .5*k.max(); r = s.render
    b = [max(0, x.min() - f), min(1080, x.max() + f), max(0, y.min() - f), min(1920, y.max() + f)]; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = b[0]/1080, b[1]/1080, 1 - b[3]/1920, 1 - b[2]/1920; print('JANELA no quadro de 1080x1920: x %.0f a %.0f, y %.0f a %.0f' % tuple(b), flush=True)
def fecha_cor(im): return render.revela(MT.frio_quente(L)(im.astype(np.float32)), MT.EXPO + .25*(1 - L))
if modo == 'solto':
    z = PISO if n == 1 else chao(*lugar) + .012; mc = pelo.simples('chao_solto', (.34, .33, .31) if n == 1 else (.035, .075, .012), 1.); ch = objeto('chao', malha('chao', [(p[0] - 4, p[1] - 4, z), (p[0] + 4, p[1] - 4, z), (p[0] + 4, p[1] + 4, z), (p[0] - 4, p[1] + 4, z)], [(0, 1, 2, 3)], mc)); s.render.film_transparent = True
    for parte in ('cachorro', 'sombra'):
        if parte == 'cachorro': ch.visible_camera = False
        else:
            ch.visible_camera = True; ch.is_shadow_catcher = True
            for o in obs: o.visible_camera = False
        render.passadas(s, nome_ + '_' + parte, am, 16, 99); q = MT.camada(nome_ + '_' + parte); a = np.clip(q['a'][..., :1] if q['a'].ndim == 3 else q['a'][..., None], 0, 1)
        px_ = fecha_cor(q['cor']/np.maximum(a, 1e-3)) if parte == 'cachorro' else np.zeros((*a.shape[:2], 3)); px_ = np.where(a > .004, px_, 0); Image.fromarray((np.concatenate([px_, a], 2)*255 + .5).astype(np.uint8), 'RGBA').save(os.path.join(SAI, '%s_%s.png' % (nome_, parte)), optimize=True)
else:
    s.render.film_transparent = False; t = time.time(); render.passadas(s, nome_, am, 16, 99); print('RENDER %.1fs' % (time.time() - t), flush=True); MT.termina(MT.camada(nome_)['cor'], larg, n, os.path.join(SAI, nome_ + '.jpg'), cor=MT.frio_quente(L), expo=MT.EXPO + .25*(1 - L), vin=0. if modo else .26)
print('PRONTO %s total %.1fs' % (nome_, time.time() - t0), flush=True)
