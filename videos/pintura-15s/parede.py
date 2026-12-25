"""Cenas 4 e 5: a parede pintada, de frente, e a fita crepe. Coordenadas do roteiro: x direita, y cima, z sai da parede; origem no centro do nome.
python parede.py parede LARG AMOSTRAS          parede amarela e parede branca (uma vez so)
python parede.py fita LARG AMOSTRAS 328 ...    fita com fundo transparente, com a sombra dela junto"""
import sys, time; from adapta import *
T = mp.TABUA; SOL = np.array([-.86, .30, .33]); DIFERE = .0052                                 # de onde vem o sol: baixo, raspando pela esquerda; quanto a tabua sai na beira de baixo

def z_parede(y):
    """tabua de sobrepor: a de cima avanca sobre a de baixo; o meio da tabua do nome fica em z = 0"""
    q = (np.asarray(y, float) + T/2) % T - T/2; return -q/(T/2)*DIFERE

def mat_parede(cor, nome_='parede'):
    """esmalte acetinado: marca leve de rolo, cerdas do pincel no sentido da tabua, veio que quase nao aparece"""
    m, t = material(nome_); p = no(t, 'ShaderNodeNewGeometry'); M = lambda *e: no(t, 'ShaderNodeMapping', i0=p, i3=e); on = ruido(t, M(5, 60, 5), 1., 4); ce = ruido(t, M(11, 620, 60), 1., 5, .62); ro = ruido(t, p, 640, 3, .55); ro2 = ruido(t, p, 260, 2, .5); la = ruido(t, p, 9, 3)
    c = mist(t, la.faixa(.35, .70)*.05, tuple(cor), tuple(np.array(cor)*.86)); fecha(t, principled(t, Base_Color=c, Roughness=la*.10 + ro*.08 + .31, Specular_IOR_Level=.5, Normal=relevo(t, ro*.55 + ro2*.30 + ce*.26 + on*.62, .80, .00060))); return m

def monta_parede(cor):
    nx = 260; x = np.linspace(-.75, .75, nx); prof = []
    for k in range(-3, 4):                                                   # de cima para baixo em cada tabua: face, quina arredondada, sombra de baixo
        y0, y1 = k*T - T/2, k*T + T/2; y = np.linspace(y1 + .02, y0 + .003, 60); a = np.linspace(0, pi/2, 7); f = [(v, -DIFERE - .0005 if v > y1 else float(-(v - k*T)/(T/2)*DIFERE)) for v in y] + [(y0 + .003 - .003*sin(e), DIFERE - .003 + .003*cos(e)) for e in a] + [(y0, -.008)]; prof.append(np.array(f))
    me = Monte()
    for k, f in enumerate(prof):
        rng = np.random.default_rng(k); X = np.repeat(x[None], len(f), 0); emp = .0007*sin(k*2.1)*np.sin(x*2.3 + k*1.7) + .00035*np.interp(x, np.linspace(-.75, .75, 9), rng.normal(0, 1, 9)); Y = np.repeat(f[:, :1], nx, 1) + .0006*np.sin(x*3.1 + k); Z_ = f[:, 1:] + emp
        for a, b in (((-.262, .143), (.241, .150))) if k == 3 else ((-.13 + .11*k, k*T + .148),): r = np.hypot(X - a, Y - b); Z_ = Z_ - .00055*(1 - mp.suave(.0030, .0052, r)) + .00012*np.exp(-((r - .0056)/.0012)**2)       # prego coberto de massa e tinta
        n, m = X.shape; i = (np.arange(n-1)[:, None]*m + np.arange(m-1)).ravel(); me.poe(np.stack([X, Y, Z_], -1).reshape(-1, 3), np.stack([i, i+m, i+m+1, i+1], 1))
    o = objeto('parede', me.malha('parede', [mat_parede(cor)])); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return o

def mat_fita():
    """papel crepe de pintor: ruga curta e fina atravessada no comprimento, regular no conjunto. Frente azul fosca; avesso bem palido, com a cola brilhando em manchas leves; beira clara do papel cortado"""
    m, t = material('fita'); q = atributo(t, 'ref', saida=1); giro, beira, _ = separa(t, atributo(t, 'extra', saida=1)); N = lambda *e: no(t, 'ShaderNodeMapping', i0=q, i3=e, i1=(e[0]*.013, 0, 0)); lado = no(t, 'ShaderNodeNewGeometry', saida=6)
    w = (ruido(t, q, 210, 2) - .5)*.0012; tor = no(t, 'ShaderNodeVectorMath', {'operation': 'ADD'}, i0=q, i1=junta(t, w, 0., 0.)); T_ = lambda *e: no(t, 'ShaderNodeMapping', i0=tor, i3=e)
    r1 = ruido(t, T_(760, 120, 1), 1., 2, .5); r2 = ruido(t, T_(1650, 300, 1), 1., 2, .5); fib = ruido(t, q, 2300, 3, .7); ruga = r1*.68 + r2*.32; vale = ruga.faixa(.40, .52, 1., 0.); alto = ruga.faixa(.52, .64)
    F1, C1 = np.array([.050, .138, .360]), np.minimum(COLA*[.77, .87, 1.03], 1.); B1 = (.78, .84, .88)
    c = mist(t, vale*.34, tuple(F1), tuple(F1*[.50, .55, .62])); c = mist(t, alto*.24, c, tuple(np.minimum(F1*[3.6, 1.75, 1.25], 1))); c = mist(t, beira.faixa(.0002, .0011, .55, 0.), c, B1)
    man = ruido(t, q, 58, 4, .6).faixa(.46, .60); cu = giro.faixa(1.62, 2.20, .40, 1.18)*giro.faixa(2.26, 2.58, 1., .76); cola = mist(t, vale*.78, tuple(C1), tuple(C1*[.50, .60, .74])); cola = mist(t, alto*.45, cola, tuple(np.minimum(C1*1.22, 1))); cola = mist(t, 1., cola, junta(t, cu, cu, cu), 'MULTIPLY'); cola = mist(t, beira.faixa(.0002, .0011, .6, 0.), cola, (.92, .95, .97))
    b = relevo(t, ruga + fib*.06, 1., .0011); frente = no(t, 'ShaderNodeMixShader', i0=.10, i1=principled(t, Base_Color=c, Roughness=.95, Specular_IOR_Level=.10, Normal=b), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=mist(t, .5, c, tuple(C1)), Normal=b)); b2 = relevo(t, ruga + fib*.05, 1., .0017)
    tras = no(t, 'ShaderNodeMixShader', i0=.26, i1=principled(t, Base_Color=cola, Roughness=man*-.20 + .52, Specular_IOR_Level=man*.22 + .30, Normal=b2), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=mist(t, .35, cola, tuple(F1*[2.5, 1.8, 1.3])), Normal=b2)); fecha(t, no(t, 'ShaderNodeMixShader', i0=lado, i1=no(t, 'ShaderNodeAddShader', i0=frente, i1=no(t, 'ShaderNodeEmission', Color=c, Strength=.27)), i2=tras)); return m

S0 = -.392
_U = np.linspace(0, 1.3, 5201); _A = mp.VOLTA*(1 - np.exp(-_U/(.0133*mp.VOLTA))); _I1 = np.r_[0, np.cumsum((np.cos(_A[1:]) + np.cos(_A[:-1]))/2)*(_U[1] - _U[0])]; _I2 = np.r_[0, np.cumsum((np.sin(_A[1:]) + np.sin(_A[:-1]))/2)*(_U[1] - _U[0])]
SOBRA = float(_I1.max())                              # quanto o rolinho avanca para a esquerda da linha de descolar
def pontos_fita(f, ns=1500, ny=230):
    """a fita inteira no quadro f. O papel sai da linha num rolinho que avanca os mesmos 17 mm do roteiro e se abre aos poucos ate o angulo final (papel tem rigidez): por isso a dobra e redonda, e nao uma aresta. Ponta rasgada a mao"""
    import morto; C_ = morto.campo; v = np.linspace(-1, 1, ny); yy = v*mp.FITA_ALT/2
    ras = S0 + .009*(C_(v*3, v*0, .5, 3, 5) - .5)*2 + .006*np.abs(np.sin(v*2.2 + .5)) + .0060*(C_(yy, yy*0, .010, 23, 3) - .5) + .0032*(C_(yy, yy*0, .0022, 24, 2) - .5); s = np.concatenate([np.linspace(0, .12, ns//3, endpoint=False), np.linspace(.12, 1, ns - ns//3)]); Sg = ras[None] + (.62 - ras[None])*s[:, None]; Y = np.broadcast_to(yy, Sg.shape).copy(); n = (cos(mp.INCLINA), sin(mp.INCLINA))
    d = mp.descola(f) + (.0030*(C_(v*1. + f*.004, v*0, .42, 15, 3) - .5) + .0022*(C_(yy, v*0 + mp.descola(f), .034, 16, 3) - .5))[None]*float(mp.suave(280, 290, f)); q = Sg*n[0] + Y*n[1]; u = d - q; solta = u > 0; uu = np.maximum(u, 0); gi = np.interp(uu, _U, _A)*solta; dq = np.where(solta, d - np.interp(uu, _U, _I1) - q, 0); X, Yp, Z_ = Sg + dq*n[0], Y + dq*n[1], np.interp(uu, _U, _I2)*solta
    lev = .0010*mp.suave(-.012, 0, u)*(C_(Y, Y*0, .018, 11, 3) - .25)                                                                          # a cola levanta o papel um pouco antes da linha
    on = .0050*(C_(Sg, Y, .11, 9, 2) - .5)*2*mp.suave(.02, .12, u); ruga = .00022*(C_(Sg, Y*.12, .0026, 13, 2) - .5)*2; rk = np.random.default_rng(21)
    vinco = sum(am*np.exp(-np.abs((Sg - sk + inc*Y + .005*(C_(Y, Y*0 + k, .05, 30 + k, 2) - .5))/la)**1.5) for k, (sk, am, inc, la) in enumerate(zip(S0 + .03 + np.cumsum(rk.uniform(.05, .12, 9)), rk.choice([-1, 1], 9)*rk.uniform(.0005, .0014, 9), rk.normal(0, .10, 9), rk.uniform(.003, .008, 9))))*mp.suave(.02, .06, u)      # cada tranco da cola deixa um vinco leve
    concha = -.022*(v[None]**2 - .35)*mp.suave(.03, .25, u); onda = .008*np.sin(v[None]*pi*.9 + .6)*mp.suave(.04, .30, u) + concha; e = on + onda + vinco + ruga*solta; X, Yp = X - e*np.sin(gi)*n[0], Yp - e*np.sin(gi)*n[1] + np.abs(v)[None]**3*mp.suave(0, .03, u)*(.0024*(C_(Sg, np.sign(Y), .034, 41, 3) - .5) + .0012*(C_(Sg, np.sign(Y), .0045, 42, 2) - .5)); Z_ = Z_ + e*np.cos(gi)*solta + np.where(solta, 0, np.maximum(lev, 0) + np.abs(ruga)*.5); Z_ = Z_ + z_parede(Yp)*np.exp(-np.maximum(Z_, 0)/.02) + .00022
    beira = np.minimum(mp.FITA_ALT/2 - np.abs(Y), (Sg - ras[None])*.55); return np.stack([X, Yp, Z_], -1), np.stack([Sg, Y, np.zeros_like(Y)], -1), np.stack([gi, beira, np.zeros_like(Y)], -1)

def confere_fita():
    P, R, _ = pontos_fita(328, 60, 9); e = max(np.linalg.norm(np.array(mp.fita(a, b, 328)[:2]) - c[:2]) for c, (a, b, _) in zip(P.reshape(-1, 3), R.reshape(-1, 3))); print('fita: maior distancia ate mp.fita (mm): %.1f. No 355 o rolinho esta em x = %.3f e o nome acaba em %.3f' % (e*1000, mp.descola(355) - SOBRA, mp.NOME_L/2))

def monta_fita(f):
    P, R, Ex = pontos_fita(f); n, m = P.shape[:2]; i = (np.arange(n-1)[:, None]*m + np.arange(m-1)).ravel(); me = malha('fita', P.reshape(-1, 3), np.stack([i, i+m, i+m+1, i+1], 1), mat_fita(), dict(ref=('POINT', 'FLOAT_VECTOR', R.reshape(-1, 3)), extra=('POINT', 'FLOAT_VECTOR', Ex.reshape(-1, 3)))); o = objeto('fita', me)
    o.shape_key_add(name='base'); me.shape_keys.use_relative = False if False else True
    for nome_, q in (('antes', f - 1), ('depois', f + 1)):                    # borrao: a fita um quadro antes e um depois
        k = o.shape_key_add(name=nome_); k.data.foreach_set('co', pontos_fita(q)[0].astype(np.float32).ravel())
        for fr, v in ((f - 1, 1. if nome_ == 'antes' else 0.), (f, 0.), (f + 1, 0. if nome_ == 'antes' else 1.)): k.value = v; k.keyframe_insert('value', frame=fr)
    return o

def luz(s):
    """sol de fim de tarde raspando pela esquerda e ceu azul de enchimento"""
    from mathutils import Vector
    l = bpy.data.lights.new('sol', 'SUN'); l.energy = 6.2; l.angle = radians(1.1); l.color = (.97, 1., .70); o = objeto('sol', l); o.rotation_euler = Vector(SOL).to_track_quat('Z', 'Y').to_euler()
    w = bpy.data.worlds.new('m'); s.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); x, y, z = separa(t, no(t, 'ShaderNodeTexCoord', saida=0)); c = rampa(t, y*.5 + .5, [(.0, (.055, .062, .030)), (.44, (.10, .105, .060)), (.50, (.62, .54, .44)), (.60, (.40, .47, .60)), (1., (.20, .30, .52))]); fecha_mundo(t, c, 1.05)
def fecha_mundo(t, c, f): b = no(t, 'ShaderNodeBackground', Color=c, Strength=f); o = t.nodes.new('ShaderNodeOutputWorld'); t.links.new((b.q if hasattr(b, 'q') else b), o.inputs[0])

def cena4(larg):
    s = zera(); s.render.fps = 30; d = bpy.data.cameras.new('cam'); d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.sensor_width = 20.25; d.lens = mp.LENTE4; d.clip_start = .02; d.dof.use_dof = True; d.dof.focus_distance = mp.CAM4[2]; d.dof.aperture_fstop = 6.3; s.camera = objeto('cam', d, loc=mp.CAM4); luz(s); render.ajusta(s, larg, 32, .25); s.cycles.diffuse_bounces = 3; return s

def foto_parede(larg, am):
    ok = True
    for n, c in (('parede', TINTA*[.95, 1.035, .85]), ('parede_branca', np.full(3, .80))):
        s = cena4(larg); monta_parede(c); vl = s.view_layers[0]; vl.use_pass_diffuse_direct = vl.use_pass_diffuse_indirect = vl.use_pass_glossy_direct = vl.use_pass_glossy_indirect = vl.use_pass_glossy_color = True; ok &= render.passadas(s, '%s_%d' % (n, larg), am, 32, 8)
    return ok
def foto_fita(f, larg, am):
    s = cena4(larg); p = monta_parede(TINTA); p.is_shadow_catcher = True; monta_fita(f); s.render.film_transparent = True; s.frame_set(int(f)); reg = os.environ.get('REGIAO')
    if reg: x0, x1, y0, y1 = map(float, reg.split(',')); r = s.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, 1 - y1, 1 - y0      # so para olhar um pedaco em tamanho final
    return render.passadas(s, '%s_q%d_%d' % ('teste' if reg else 'fita', f, larg), am, 32, 8)

def caixa(f):
    """em fracao do quadro: x0, x1, y0, y1 (de cima para baixo) que cobre a fita e a sombra dela neste quadro"""
    P = np.concatenate([pontos_fita(q, 160, 24)[0].reshape(-1, 3) for q in (f - 1, f, f + 1)]); S = P + (-SOL/SOL[2])*np.maximum(P[:, 2:], 0); Q_ = np.r_[P, np.c_[S[:, :2], np.zeros(len(S))]]; Z = mp.CAM4[2] - Q_[:, 2]; k = mp.LENTE4/mp.SENSOR*mp.H/Z; X = .5 + (Q_[:, 0] - mp.CAM4[0])*k/mp.W; Y = .5 - (Q_[:, 1] - mp.CAM4[1])*k/mp.H; d = (X > -.05) & (X < 1.05) & (Y > -.05) & (Y < 1.05)
    if not d.any(): return .97, 1., .40, .44
    return max(0., X[d].min() - .02), min(1., X[d].max() + .02), max(0., Y[d].min() - .015), min(1., Y[d].max() + .015)
def tira(f, larg, am, por=32):
    s = cena4(larg); p = monta_parede(TINTA); p.is_shadow_catcher = True; monta_fita(f); s.render.film_transparent = True; s.frame_set(int(f)); r = s.render; h = larg*mp.H//mp.W; x0, x1, y0, y1 = caixa(f); b = [int(x0*larg)//2*2, min(larg, int(x1*larg) + 2), int(y0*h)//2*2, min(h, int(y1*h) + 2)]
    r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = b[0]/larg, b[1]/larg, 1 - b[3]/h, 1 - b[2]/h; s.cycles.samples = por; n = 'tira_q%d_%d' % (f, larg); json.dump(b, open(os.path.join(CACHE, n + '.json'), 'w')); return render.passadas(s, n, am, por, 99)

if __name__ == '__main__':
    a = sys.argv[1:]; t = time.time()
    if a[0] == 'parede': foto_parede(int(a[1]), int(a[2]))
    elif a[0] == 'fita': [foto_fita(int(f), int(a[1]), int(a[2])) for f in a[3:]]
    elif a[0] == 'confere': confere_fita()
    print('PRONTO %s %.1fs' % (' '.join(a), time.time() - t), flush=True)
