"""O filme inteiro em lotes que param sozinhos e continuam de onde pararam.
python sequencia.py LARG AMOSTRAS etapa [minutos]     etapas: pano fundo gota rua fita monta video
python sequencia.py LARG AMOSTRAS plano               quantos quadros cada camada tem e quantos faltam
O fundo da cena 1 sai em meia largura: ele esta fora de foco."""
import sys, time; from adapta import *
OP = [a for a in sys.argv[1:] if '=' in a]; op = lambda k, d: next((int(a.split('=')[1]) for a in OP if a.startswith(k + '=')), d)
PANOS = [0, 26, 44, 58, 67]; PLANO = dict(pano=PANOS, fundo=list(range(0, 70)), gota=list(range(0, 70)), rua=list(range(70, 270)), fita=list(range(281, 377)))
NOME = dict(pano='refl_q%d', fundo='rua_q%d_%d', gota='gota_q%d_%d', rua='rua_q%d_%d', fita='tira_q%d_%d')
RUA = {1080: 810, 540: 360}                                                  # cenas 1 a 3 saem menores e sao ampliadas antes do grao; gota, fita, parede e textos sao do tamanho do filme
def lr(larg): return RUA.get(larg, larg)
def lf(f, larg): return lr(larg) if f >= 56 else larg//2                     # chegando na telha o fundo entra em foco
def nome(e, f, larg): return NOME[e] % f if e == 'pano' else NOME[e] % (f, lf(f, larg) if e == 'fundo' else lr(larg) if e == 'rua' else larg)
def pronta(e, f, larg, n): return all(os.path.exists(os.path.join(CACHE, '%s_p%02d.exr' % (nome(e, f, larg), i))) for i in range(n))

def mundo(quadros):
    """a cena inteira de uma vez, com tudo o que algum quadro do plano ve"""
    import bairro as B, onda as O; t = time.time(); s = zera(); s.render.fps = 30; O.quadro(quadros[0]); cams = [mp.camera(f) for f in range(0, 270, 4)] + [mp.camera(269)]; B.casa_principal(); B.lascas(quadros[0]); B.vizinhas(); B.ruas(); B.miudezas(); B.gramado(cams); B.plantas(cams); luz_viva(s); camera_viva(s); print('MUNDO %.0fs' % (time.time() - t), flush=True); return s
def luz_viva(s):
    """as duas luzes ficam na cena; so a forca muda (sem refazer nada entre um quadro e outro)"""
    import bairro as B; B.luz(.5); s['pronta'] = 1
    for n in s.world.node_tree.nodes:
        if n.bl_idname == 'ShaderNodeMix' and not n.inputs[0].is_linked: n.name = 'QUANTO'
    for o, k in zip([o for o in bpy.data.objects if o.type == 'LIGHT'], range(9)): o['cheia'] = o.data.energy/.5
def acende(s, L):
    s.world.node_tree.nodes['QUANTO'].inputs[0].default_value = L; ls = [o for o in bpy.data.objects if o.type == 'LIGHT']
    for i, o in enumerate(ls): o.data.energy = o['cheia']*((1 - L) if i == 0 else L)                         # ordem de criacao: rebate frio, sol, rebate quente
def camera_viva(s):
    from mathutils import Matrix
    d = bpy.data.cameras.new('cam'); d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.sensor_width = 20.25; d.clip_start = .004; d.clip_end = 5000; o = objeto('cam', d); o.rotation_mode = 'QUATERNION'; ant = None; s.camera = o; d.dof.aperture_fstop = 22.
    for q in range(0, 271):
        c = mp.camera(min(q, 269)); fr, di, ci = mp.base(c); r = Matrix(((di[0], ci[0], -fr[0]), (di[1], ci[1], -fr[1]), (di[2], ci[2], -fr[2]))).to_quaternion()
        if ant is not None and r.dot(ant) < 0: r.negate()
        ant = r; o.location = c[:3]; o.rotation_quaternion = r; d.lens = c[6]; d.dof.focus_distance = max(.07, float((mp.P0 - np.array(c[:3]))@fr)); [o.keyframe_insert(k, frame=q) for k in ('location', 'rotation_quaternion')]; d.keyframe_insert('lens', frame=q); d.dof.keyframe_insert('focus_distance', frame=q)
def poe_quadro(s, f, tinta):
    import bairro as B, onda as O, impacto
    O.quadro(f); acende(s, mp.luz(f)); impacto.poe(f, tinta)
    if 92 <= f <= 190 or 'lascas' not in bpy.data.objects: B.lascas(f)
    n = bpy.data.materials['telha_p'].node_tree.nodes['AMARELO']; n.outputs[0].default_value = float(np.interp(mp.raio(f), [0, .15, .35, .9, 1.6, 3.], [1., .75, .42, .22, .12, 0.])) if f > mp.IMPACTO else 0.
    s.camera.data.dof.use_dof = mp.IMPACTO <= f < 96; O.completa(s); s.frame_set(int(f))

def renderiza(e, larg, am, minutos, por=32):
    t0 = time.time(); por = min(por, am); n = -(-am//por) if e not in ('pano',) else 1; fila = [f for f in PLANO[e] if not pronta(e, f, larg, n)]; so = op('de', None); fila = [f for f in fila if op('de', 0) <= f <= op('ate', 9999) and (f - op('de', 0)) % op('passo', 1) == 0]
    if not fila: return True
    if e in ('fundo', 'rua'):
        import pingo as G, onda as O; s = mundo(fila); m = G.mat_tinta(); m.use_fake_user = True; O.grava(m.node_tree, 1.); render.ajusta(s, larg, por, .5); s.render.film_transparent = True
    feitos = 0
    for f in fila:
        if time.time() - t0 > minutos*60: print('PAUSA %s: %d feitos, faltam %d' % (e, feitos, len(fila) - feitos), flush=True); return False
        if e in ('fundo', 'rua'): l = lf(f, larg) if e == 'fundo' else lr(larg); s.render.resolution_x, s.render.resolution_y = l, l*16//9; poe_quadro(s, f, m); render.passadas(s, nome(e, f, larg), am, por, 99)
        elif e == 'pano': import pingo as G; G.pano(f)
        elif e == 'gota': import pingo as G; G.foto(f, larg, am)
        elif e == 'fita': import parede as W; W.tira(f, larg, am, por)
        feitos += 1
    print('ETAPA %s %d quadros em %.0fs' % (e, feitos, time.time() - t0), flush=True); return True

def monta(larg, minutos, parte=0, partes=1):
    import filme as F, final, pingo as G; t0 = time.time(); D = os.path.join(CACHE, 'filme_%d' % larg); os.makedirs(D, exist_ok=True); render.CACHE = os.path.join(CACHE, 'tmp%d' % os.getpid()); os.makedirs(render.CACHE, exist_ok=True); n = 0; import shutil; parado = os.path.join(D, 'parado.npy')
    for f in range(parte, mp.N, partes):
        s = os.path.join(D, 'q%04d.jpg' % f)
        if os.path.exists(s) or not op('de', 0) <= f <= op('ate', 9999): continue
        if time.time() - t0 > minutos*60: print('PAUSA monta', n, flush=True); shutil.rmtree(render.CACHE); return False
        t = time.time()
        try:
            if f < mp.IMPACTO: G.monta(f, larg, s, lf(f, larg))
            elif f < mp.FITA: F.quadro(f, larg, s, lr(larg))
            else: final.quadro(f, larg, P_, s)
        except (AssertionError, FileNotFoundError) as e: print('FALTA %d %s' % (f, e), flush=True); continue
        n += 1; print('Q %d %.1fs' % (f, time.time() - t), flush=True)
    shutil.rmtree(render.CACHE); print('MONTAGEM parte %d: %d quadros em %.0fs' % (parte, n, time.time() - t0), flush=True); return True

def video(larg):
    import subprocess; D = os.path.join(CACHE, 'filme_%d' % larg); falta = [f for f in range(mp.N) if not os.path.exists(os.path.join(D, 'q%04d.jpg' % f))]
    if falta: print('FALTAM %d quadros: %s' % (len(falta), falta[:12])); return
    p = os.path.join(AQUI, 'previa' if larg < 1080 else 'final'); os.makedirs(p, exist_ok=True); o = os.path.join(p, '%s_%d.mp4' % ('previa' if larg < 1080 else 'final', larg)); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', os.path.join(D, 'q%04d.jpg'), '-c:v', 'libx264', '-preset', 'slow', '-crf', '17' if larg < 1080 else '15', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', '-an', o], check=True); print('VIDEO', o, os.path.getsize(o)//1024, 'KB')

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if '=' not in x]; larg, am, e = int(a[0]), int(a[1]), a[2]; mi = float(a[3]) if len(a) > 3 else 8.
    if e == 'plano': [print(k, len(v), 'faltam', sum(not pronta(k, f, larg, 1) for f in v)) for k, v in PLANO.items()]
    elif e == 'monta': monta(larg, mi, op('parte', 0), op('partes', 1))
    elif e == 'video': video(larg)
    else: renderiza(e, larg, am, mi)
