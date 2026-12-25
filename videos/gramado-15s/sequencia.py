"""O filme inteiro em lotes que param sozinhos e continuam de onde pararam.
python sequencia.py LARG AMOSTRAS etapa [minutos]     etapas: letra corta ar monta video
python sequencia.py LARG AMOSTRAS plano               quantos quadros cada camada tem, e quantos faltam"""
import sys, time; from adapta import *
import recorte
P1, P2, P3 = m15.PASSADAS; C = recorte.CAUDA; FIM_AR = 226; OPCOES = [a for a in sys.argv[1:] if '=' in a]
PARADA1, PARADA2 = 96, 292                                               # quadro em que cada letreiro ja parou de se mexer
CHAVES = [141, 147, 153, 159, 165, 171, 177]                             # letreiro parado, so a luz muda: foto a cada 6 quadros e passagem macia entre elas
PLANO = dict(letra=list(range(60, PARADA1 + 1)) + CHAVES + list(range(P2[1] + 1, P2[1] + C + 8)) + list(range(255, PARADA2 + 1)),
             corta=[f for a, b, *_ in m15.PASSADAS for f in range(a, b + 1)],
             rastro=list(range(P1[1] + 1, P1[1] + 15)) + list(range(P3[1] + 1, P3[1] + 17)),
             ar=list(range(60, FIM_AR)))

def pronta(tipo, f, larg, am): n = '%s_q%d_%d' % (tipo, f, larg); j = os.path.join(CACHE, n + '.json'); return os.path.exists(j) and ((lambda q: q[1] - q[0] < 16)(json.load(open(j))) or all(os.path.exists(os.path.join(CACHE, '%s_p%02d.exr' % (n, i))) for i in range(-(-am//32))))

def camadas(f):
    """de tras para a frente"""
    c = []
    if P1[0] <= f <= P1[1]: c.append('corta')
    if f in PLANO['rastro'] and f < P2[1]: c.append('rastro')
    if f < P2[0] or P2[1] < f <= P2[1] + C + 7 or f >= 255: c.append('letra')
    if P2[0] <= f <= P2[1] or P3[0] <= f <= P3[1]: c.append('corta')
    if f in PLANO['rastro'] and f > P3[1]: c.append('rastro')
    if f < FIM_AR: c.append('ar')
    return c

def fonte(n, f, larg):
    """letreiro parado usa a mesma foto; enquanto so a luz muda, passa de uma foto para a outra"""
    import montagem as M
    if n != 'letra' or f in PLANO['letra']: return M.pronta(n, f, larg)
    if f < CHAVES[0]: return M.pronta(n, PARADA1, larg)
    if f > PARADA2: return M.pronta(n, PARADA2, larg)
    a = max(k for k in CHAVES if k <= f); b = min(k for k in CHAVES if k >= f); (ca, x, y), (cb, _, _) = M.pronta(n, a, larg), M.pronta(n, b, larg); u = (f - a)/(b - a); return dict(cor=ca['cor']*(1 - u) + cb['cor']*u, a=ca['a']*(1 - u) + cb['a']*u), x, y

def renderiza(etapa, larg, am, minutos):
    t0 = time.time(); tipos = ('letra',) if etapa == 'letra' else ('corta', 'rastro') if etapa == 'corta' else (etapa,); fila = [(t, f) for t in tipos for f in PLANO[t] if not pronta(t, f, larg, am)]
    if not fila: return True
    recorte.panoluz(); feitos = 0
    for t, f in fila:
        if time.time() - t0 > minutos*60: print('PAUSA %s: %d feitos, faltam %d' % (etapa, feitos, len(fila) - feitos), flush=True); return False
        recorte.camada(t, f, larg, am); feitos += 1
    print('ETAPA %s %d quadros em %.0fs' % (etapa, feitos, time.time() - t0), flush=True); return True

def monta(larg, minutos, parte=0, partes=1):
    """quadros prontos em JPG de alta qualidade; cada processo com a sua pasta de rascunho"""
    import montagem as M, final as F; t0 = time.time(); D = os.path.join(CACHE, 'filme_%d' % larg); os.makedirs(D, exist_ok=True); render.CACHE = os.path.join(CACHE, 'tmp%d' % os.getpid()); os.makedirs(render.CACHE, exist_ok=True); pr = json.load(open(os.path.join(AQUI, 'props.json'))); n = 0
    for f in range(parte, m15.N, partes):
        s = os.path.join(D, 'q%04d.jpg' % f)
        if os.path.exists(s): continue
        if time.time() - t0 > minutos*60: print('PAUSA monta', n, flush=True); return False
        t = time.time()
        try:
            if f < m15.SECA: import gota_anima as G; G.monta(f, larg, s)
            elif f < m15.NOME: M.quadro(f, larg, s, camadas(f), fonte)
            else: F.quadro5(f, larg, pr, s)
        except (AssertionError, FileNotFoundError) as e: print('FALTA %d %s' % (f, e), flush=True); continue
        n += 1; print('Q %d %.1fs' % (f, time.time() - t), flush=True)
    print('MONTAGEM parte %d: %d quadros em %.0fs' % (parte, n, time.time() - t0), flush=True); return True

def video(larg, saida):
    import subprocess; D = os.path.join(CACHE, 'filme_%d' % larg); assert len([a for a in os.listdir(D) if a.endswith('.jpg')]) == m15.N, 'faltam quadros'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', os.path.join(D, 'q%04d.jpg'), '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', saida], check=True); print('VIDEO', saida, os.path.getsize(saida)//1024, 'KB')

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if '=' not in x]; larg, am, et = int(a[0]), int(a[1]), a[2]; mi = float(a[3]) if len(a) > 3 else 8.; k = dict(o.split('=') for o in OPCOES)
    if et == 'plano': [print(t, len(q), 'quadros, faltam', sum(not pronta(t, f, larg, am) for f in q)) for t, q in PLANO.items()]
    elif et == 'monta': monta(larg, mi, int(k.get('parte', 0)), int(k.get('partes', 1)))
    elif et == 'video': video(larg, a[4] if len(a) > 4 else os.path.join(AQUI, 'previa', 'previa_%d.mp4' % larg))
    else: renderiza(et, larg, am, mi)
