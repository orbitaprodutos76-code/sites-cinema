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
    m, t = material(nome_); p = no(t, 'ShaderNodeNewGeometry'); M = lambda *e: no(t, 'ShaderNodeMapping', i0=p, i3=e); on = ruido(t, M(5, 60, 5), 1., 4); ce = ruido(t, M(11, 620, 60), 1., 5, .62); ro = ruido(t, p, 640, 3, .55); la = ruido(t, p, 9, 3)
    c = mist(t, la.faixa(.35, .70)*.05, tuple(cor), tuple(np.array(cor)*.86)); fecha(t, principled(t, Base_Color=c, Roughness=la*.10 + ro*.08 + .31, Specular_IOR_Level=.5, Normal=relevo(t, ro*.42 + ce*.62 + on*1.6, .50, .00042))); return m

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
    """papel crepe: ruga atravessada bem visivel, fosco, deixa passar luz. Do lado da cola: mais claro, com a cola em manchas brilhantes"""
    m, t = material('fita'); q = atributo(t, 'ref', saida=1); M = lambda *e: no(t, 'ShaderNodeMapping', i0=q, i3=e); w = ruido(t, q, 38, 3); tor = no(t, 'ShaderNodeVectorMath', {'operation': 'ADD'}, i0=q, i1=junta(t, (w - .5)*.012, 0., 0.)); N = lambda *e: no(t, 'ShaderNodeMapping', i0=tor, i3=e)
    r1 = ruido(t, N(330, 24, 1), 1., 3, .58); r2 = ruido(t, N(1100, 90, 1), 1., 3, .55); r3 = ruido(t, N(120, 7, 1), 1., 3, .5); fib = ruido(t, q, 1700, 4, .7); ruga = r1*.62 + r3*.42 + r2*.24; vale = ruga.faixa(.545, .665, 1., 0.); alto = ruga.faixa(.665, .80); lado = no(t, 'ShaderNodeNewGeometry', saida=6)
    F1, C1 = np.array([.016, .165, .62]), np.array([.075, .275, .72])      # azul de fita de pintor, ja contando que o AgX e o sol amarelo tiram cor
    c = mist(t, vale*.70, tuple(F1), tuple(F1*[.45, .42, .50])); c = mist(t, alto*.45, c, tuple(F1*[4., 2., 1.35])); c = mist(t, (fib - .5).abs()*.35, c, tuple(F1*.7)); man = ruido(t, q, 44, 5, .62).faixa(.42, .62); cola = mist(t, man*.22, tuple(C1), tuple(C1*[.55, .74, .88])); cola = mist(t, vale*.80, cola, tuple(C1*[.30, .50, .70])); cola = mist(t, alto*.42, cola, tuple(np.minimum(C1*[1.9, 1.5, 1.15], 1)))
    b = relevo(t, ruga + fib*.08, 1., .0018); frente = no(t, 'ShaderNodeMixShader', i0=.12, i1=principled(t, Base_Color=c, Roughness=.86, Specular_IOR_Level=.22, Normal=b), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=mist(t, .5, c, tuple(C1)), Normal=b)); b2 = relevo(t, ruga + fib*.05, 1., .0030); tras = no(t, 'ShaderNodeMixShader', i0=.24, i1=principled(t, Base_Color=cola, Roughness=man*.06 + .44, Specular_IOR_Level=.38, Normal=b2), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=cola, Normal=b2)); fecha(t, no(t, 'ShaderNodeMixShader', i0=lado, i1=frente, i2=tras)); return m

S0 = -.392
def pontos_fita(f, ns=1500, ny=90):
    """a fita inteira no quadro f, ponto a ponto por mp.fita, mais o que o papel faz sozinho: ruga de tensao na dobra, onda na parte solta, ponta rasgada a mao"""
    import morto; v = np.linspace(-1, 1, ny); ras = S0 + .010*(morto.campo(v*3, v*0, .5, 3, 5) - .5)*2 + .006*np.abs(np.sin(v*2.2 + .5)); s = np.concatenate([np.linspace(0, .12, ns//3, endpoint=False), np.linspace(.12, 1, ns - ns//3)]); Sg = ras[None] + (.62 - ras[None])*s[:, None]; Y = np.broadcast_to(v*mp.FITA_ALT/2, Sg.shape).copy(); Y = Y + .00045*(morto.campo(Sg*40, Y*0 + np.sign(Y), .5, 6, 3) - .5)*(np.abs(v)[None] > .98)
    n = (cos(mp.INCLINA), sin(mp.INCLINA)); d = mp.descola(f) + .0034*(morto.campo(v*1. + f*.004, v*0, .42, 15, 3) - .5)[None]*float(mp.suave(280, 290, f)) + .0026*(morto.campo(v*.1125, v*0 + mp.descola(f), .034, 16, 3) - .5)[None]*float(mp.suave(280, 290, f)); q = Sg*n[0] + Y*n[1]; u = d - q; R, V_ = mp.CURVA_R, mp.VOLTA; a = np.clip(u/R, 0, V_); r = np.maximum(0, u - R*V_); dq = np.where(u <= 0, 0, d - R*np.sin(a) - r*np.cos(a) - q); X, Yp, Z_ = Sg + dq*n[0], Y + dq*n[1], np.where(u <= 0, 0, R*(1 - np.cos(a)) + r*np.sin(a)); gi = np.where(u <= 0, 0, a)
    C_ = morto.campo; solto = mp.suave(.0, .05, u); on = .0075*(C_(Sg, Y, .075, 9, 3) - .5)*2*solto + .0022*(C_(Sg, Y*.35, .013, 10, 3) - .5)*2*mp.suave(.0, .012, u)*(1 - .50*mp.suave(.03, .14, u)); lev = .0010*mp.suave(-.012, 0, u)*(C_(Y, Y*0, .018, 11, 3) - .25)      # a cola levanta o papel um pouco antes da linha
    ruga = .00042*(C_(Sg + .006*(C_(Sg, Y, .05, 12, 2) - .5), Y*.07, .0042, 13, 2) - .5)*2                                                    # crepe de verdade na malha, para a beirada nao ser regua
    rk = np.random.default_rng(21); vinco = sum(am*np.exp(-np.abs((Sg - sk + inc*Y + .006*(C_(Y, Y*0 + k, .05, 30 + k, 2) - .5))/la)**1.35) for k, (sk, am, inc, la) in enumerate(zip(S0 + .018 + np.cumsum(rk.uniform(.022, .075, 18)), rk.choice([-1, 1], 18)*rk.uniform(.0008, .0030, 18), rk.normal(0, .16, 18), rk.uniform(.0025, .0085, 18))))*mp.suave(.004, .030, u)      # cada tranco da cola deixa um vinco no papel
    concha = -.030*(v[None]**2 - .35)*mp.suave(.02, .22, u); onda = .012*solto*np.sin(v[None]*pi*.9 + .6)*mp.suave(.03, .30, u) + concha; e = on + onda + vinco + ruga*(u > 0); X, Yp = X - e*np.sin(gi)*n[0], Yp - e*np.sin(gi)*n[1] + np.abs(v)[None]**3*mp.suave(0, .03, u)*(.0034*(C_(Sg, np.sign(Y), .034, 41, 3) - .5) + .0016*(C_(Sg, np.sign(Y), .0045, 42, 2) - .5)); Z_ = Z_ + e*np.cos(gi)*(u > 0) + np.where(u <= 0, np.maximum(lev, 0) + np.abs(ruga)*.5, 0); Z_ = Z_ + z_parede(Yp)*np.exp(-np.maximum(Z_, 0)/.02) + .00022; return np.stack([X, Yp, Z_], -1), np.stack([Sg, Y, np.zeros_like(Y)], -1)

def confere_fita():
    P, R = pontos_fita(328, 60, 9); e = max(np.linalg.norm(np.array(mp.fita(a, b, 328)[:2]) - c[:2]) for c, (a, b, _) in zip(P.reshape(-1, 3), R.reshape(-1, 3))); print('fita: maior distancia ate mp.fita (mm): %.1f' % (e*1000))

def monta_fita(f):
    P, R = pontos_fita(f); n, m = P.shape[:2]; i = (np.arange(n-1)[:, None]*m + np.arange(m-1)).ravel(); me = malha('fita', P.reshape(-1, 3), np.stack([i, i+m, i+m+1, i+1], 1), mat_fita(), dict(ref=('POINT', 'FLOAT_VECTOR', R.reshape(-1, 3)))); o = objeto('fita', me)
    o.shape_key_add(name='base'); me.shape_keys.use_relative = False if False else True
    for nome_, q in (('antes', f - 1), ('depois', f + 1)):                    # borrao: a fita um quadro antes e um depois
        k = o.shape_key_add(name=nome_); k.data.foreach_set('co', pontos_fita(q)[0].astype(np.float32).ravel())
        for fr, v in ((f - 1, 1. if nome_ == 'antes' else 0.), (f, 0.), (f + 1, 0. if nome_ == 'antes' else 1.)): k.value = v; k.keyframe_insert('value', frame=fr)
    return o

def luz(s):
    """sol de fim de tarde raspando pela esquerda e ceu azul de enchimento"""
    from mathutils import Vector
    l = bpy.data.lights.new('sol', 'SUN'); l.energy = 6.2; l.angle = radians(1.1); l.color = (1., .87, .66); o = objeto('sol', l); o.rotation_euler = Vector(SOL).to_track_quat('Z', 'Y').to_euler()
    w = bpy.data.worlds.new('m'); s.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); x, y, z = separa(t, no(t, 'ShaderNodeTexCoord', saida=0)); c = rampa(t, y*.5 + .5, [(.0, (.055, .062, .030)), (.44, (.10, .105, .060)), (.50, (.62, .54, .44)), (.60, (.40, .47, .60)), (1., (.20, .30, .52))]); fecha_mundo(t, c, 1.05)
def fecha_mundo(t, c, f): b = no(t, 'ShaderNodeBackground', Color=c, Strength=f); o = t.nodes.new('ShaderNodeOutputWorld'); t.links.new((b.q if hasattr(b, 'q') else b), o.inputs[0])

def cena4(larg):
    s = zera(); s.render.fps = 30; d = bpy.data.cameras.new('cam'); d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.sensor_width = 20.25; d.lens = mp.LENTE4; d.clip_start = .02; d.dof.use_dof = True; d.dof.focus_distance = mp.CAM4[2]; d.dof.aperture_fstop = 6.3; s.camera = objeto('cam', d, loc=mp.CAM4); luz(s); render.ajusta(s, larg, 32, .5); s.cycles.diffuse_bounces = 3; return s

def foto_parede(larg, am):
    ok = True
    for n, c in (('parede', TINTA), ('parede_branca', np.full(3, .80))):
        s = cena4(larg); monta_parede(c); vl = s.view_layers[0]; vl.use_pass_diffuse_direct = vl.use_pass_diffuse_indirect = vl.use_pass_glossy_direct = vl.use_pass_glossy_indirect = vl.use_pass_glossy_color = True; ok &= render.passadas(s, '%s_%d' % (n, larg), am, 32, 8)
    return ok
def foto_fita(f, larg, am):
    s = cena4(larg); p = monta_parede(TINTA); p.is_shadow_catcher = True; monta_fita(f); s.render.film_transparent = True; s.frame_set(int(f)); reg = os.environ.get('REGIAO')
    if reg: x0, x1, y0, y1 = map(float, reg.split(',')); r = s.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, 1 - y1, 1 - y0      # so para olhar um pedaco em tamanho final
    return render.passadas(s, '%s_q%d_%d' % ('teste' if reg else 'fita', f, larg), am, 32, 8)

if __name__ == '__main__':
    a = sys.argv[1:]; t = time.time()
    if a[0] == 'parede': foto_parede(int(a[1]), int(a[2]))
    elif a[0] == 'fita': [foto_fita(int(f), int(a[1]), int(a[2])) for f in a[3:]]
    elif a[0] == 'confere': confere_fita()
    print('PRONTO %s %.1fs' % (' '.join(a), time.time() - t), flush=True)
