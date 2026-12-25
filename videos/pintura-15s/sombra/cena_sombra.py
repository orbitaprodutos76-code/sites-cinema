"""IMAGEM DE TESTE: a sombra do menino e da mae na parede nova, ao lado do batente com as marcas. Uma imagem parada.
Coordenadas: x direita, y altura a partir do piso da varanda, z sai da parede (metros).
python cena_sombra.py 360 32      prova rapida
python cena_sombra.py 1080 64     imagem final        -> sombra_LARG.jpg nesta pasta"""
import os, sys, json, time
PASTA = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(PASTA))
from adapta import *
import parede, filme
from mathutils import Vector
SOL = np.array([.50, .30, .81]); SOL = SOL/np.linalg.norm(SOL); T = .165; D = .0085          # de onde vem o sol: baixo, da direita de quem olha; exposicao da tabua; quanto ela sai embaixo
BAT = (-.28, -.16, .030); VELHA = (-.26, -.18, .80, 1.42); CAM = (.03, 1.31, 2.60); ALTO = 1.422       # batente x0, x1, saliencia; faixa antiga preservada; camera; altura que cabe no quadro

def tabuas():
    me = Monte(); x = np.linspace(-.17, 1.1, 220)
    for k in range(1, 16):
        y0, y1 = k*T, k*T+T; y = np.linspace(y1+.02, y0+.003, 40); a = np.linspace(0, pi/2, 7); f = np.array([(v, -D-.0005 if v > y1 else -(v-(y0+T/2))/(T/2)*D) for v in y]+[(y0+.003-.003*sin(e), D-.003+.003*cos(e)) for e in a]+[(y0, -.008)])
        X = np.repeat(x[None], len(f), 0); Y = np.repeat(f[:, :1], len(x), 1)+.0006*np.sin(x*3.1+k); Z = f[:, 1:]+.0007*sin(k*2.1)*np.sin(x*2.3+k*1.7); n, m = X.shape; i = (np.arange(n-1)[:, None]*m+np.arange(m-1)).ravel(); me.poe(np.stack([X, Y, Z], -1).reshape(-1, 3), np.stack([i, i+m, i+m+1, i+1], 1))
    o = objeto('tabuas', me.malha('tabuas', [parede.mat_parede(TINTA*[1., 1.19, .62])])); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return o

def mat_batente():
    """branco novo com marca de pincel; no meio, a faixa antiga: tinta creme velha, rachadinha, com as marcas a lapis. Beira da tinta nova bem reta, um fio mais alta"""
    m, t = material('batente'); p = no(t, 'ShaderNodeNewGeometry'); x, y, z = separa(t, p); M = lambda *e: no(t, 'ShaderNodeMapping', i0=p, i3=e); x0, x1, y0, y1 = VELHA; tr = (ruido(t, p, 90, 3)-.5)*.0012
    dentro = ((x+tr)-x0).min((x+tr)*-1.+x1).min(((y+tr)-y0).min((y+tr)*-1.+y1)); f = dentro.faixa(-.0004, .0004); cerda = ruido(t, M(620, 9, 60), 1., 5, .6); larga = ruido(t, M(60, 4, 6), 1., 4)
    novo = mist(t, larga*.10, (.95, .935, .895), (.86, .845, .80)); vor = no(t, 'ShaderNodeTexVoronoi', {'feature': 'DISTANCE_TO_EDGE'}, Vector=no(t, 'ShaderNodeVectorMath', {'operation': 'ADD'}, i0=M(1., .42, 1.), i1=ruido(t, p, 60, 3, cor=True)*.012), Scale=95.); racha = vor.faixa(.0, .035, 1., 0.)*ruido(t, p, 22, 3).faixa(.44, .60)
    sujo = ruido(t, p, 14, 5, .62); velho = mist(t, sujo.faixa(.35, .68), (.60, .505, .345), (.47, .375, .235)); velho = mist(t, ruido(t, p, 46, 4, .6).faixa(.60, .66)*.55, velho, (.30, .215, .13)); velho = mist(t, racha*.45, velho, (.17, .12, .075))
    im = bpy.data.images.load(os.path.join(PASTA, 'marcas.png')); im.colorspace_settings.name = 'Non-Color'; tex = no(t, 'ShaderNodeTexImage', {'image': im, 'extension': 'CLIP'}, Vector=junta(t, (x-x0)*(1/(x1-x0)), (y-y0)*(1/(y1-y0)), 0.)); lapis = separa(t, tex, True)[0]; velho = mist(t, lapis*.97, velho, (.018, .018, .021))
    fecha(t, principled(t, Base_Color=mist(t, f, novo, velho), Roughness=f*.34+cerda*.10+.30, Specular_IOR_Level=.5, Normal=relevo(t, cerda*.30*(f*-1.+1.)+larga*.25+f*-1.1+racha*f*-.55-lapis*.12, .85, .0007))); return m

def bloco(nome, a, b, mat, raio=.003):
    me = Monte(); me.caixa(a, b); o = objeto(nome, me.malha(nome, [mat])); k = o.modifiers.new('b', 'BEVEL'); k.width = raio; k.segments = 4; k.limit_method = 'ANGLE'; [setattr(p, 'use_smooth', True) for p in o.data.polygons]; o.data.shade_auto_smooth() if hasattr(o.data, 'shade_auto_smooth') else None; return o

def recorte(nome, P, dist):
    """silhueta reta entre o sol e a parede: a sombra cai exatamente em P. Quem esta na frente da camera nao aparece, so faz sombra"""
    c = bpy.data.curves.new(nome, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; s = c.splines.new('POLY'); s.points.add(len(P)-1); [setattr(q, 'co', (a[0], a[1], 0, 1)) for q, a in zip(s.points, P)]; s.use_cyclic_u = True
    o = objeto(nome, c); d = SOL/SOL[2]*dist; o.location = tuple(d); o.visible_camera = False; o.visible_glossy = False; m, t = material('escuro'); fecha(t, no(t, 'ShaderNodeBsdfDiffuse', Color=(.10, .08, .06))); c.materials.append(m); return o

def folhas():
    """sombra solta de arvore no alto e no canto direito, bem desfocada"""
    r = np.random.default_rng(12); V, F = [], []; d = SOL/SOL[2]*3.4
    for cx, cy, rx, ry, n in ((.30, 2.02, .34, .13, 60), (-.20, 2.05, .26, .08, 26), (.62, 1.86, .16, .20, 30)):
        for _ in range(n):
            g, L, w = r.uniform(0, 6.28), r.uniform(.045, .085), r.uniform(.018, .034); c = np.array([cx+r.normal(0, rx*.55), cy+r.normal(0, ry*.55), r.uniform(-.3, .3)]); u, v = np.array([cos(g), sin(g), .2]), np.array([-sin(g), cos(g), .1]); b = len(V); V += [c+d+u*L*cos(a)+v*w*sin(a)*(1+.25*cos(a)) for a in np.linspace(0, 2*pi, 10, endpoint=False)]; F.append(list(range(b, b+10)))
    me = bpy.data.meshes.new('folhas'); me.from_pydata([tuple(v) for v in V], [], F); m, t = material('folha_s'); fecha(t, no(t, 'ShaderNodeBsdfDiffuse', Color=(.05, .10, .03))); me.materials.append(m); o = objeto('folhas', me); o.visible_camera = False; o.visible_glossy = False

def monta(larg):
    s = zera(); d = bpy.data.cameras.new('cam'); d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.sensor_width = 20.25; d.lens = 36*CAM[2]/ALTO; d.clip_start = .02; d.dof.use_dof = True; d.dof.focus_distance = CAM[2]-.02; d.dof.aperture_fstop = 5.6; s.camera = objeto('cam', d, loc=CAM)
    tabuas(); bloco('batente', (BAT[0], .2, -.03), (BAT[1], 2.6, BAT[2]), mat_batente()); ma, t = material('massa'); fecha(t, principled(t, Base_Color=(.74, .71, .65), Roughness=.4)); bloco('vedacao', (BAT[1]-.004, .2, -.01), (BAT[1]+.0035, 2.6, .0068), ma, .003)
    mp_, t = material('porta'); p = no(t, 'ShaderNodeNewGeometry'); c = linear(P_['cores']['porta']); g = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(420, 7, 40)), 1., 5, .6); fecha(t, principled(t, Base_Color=mist(t, g*.25, tuple(c), tuple(c*.7)), Roughness=g*.12+.30, Normal=relevo(t, g, .6, .0005))); bloco('porta', (-1.2, .2, -.09), (-.300, 2.6, -.045), mp_); bloco('marco', (-.302, .2, -.10), (BAT[0]+.004, 2.6, -.004), ma)
    J = json.load(open(os.path.join(PASTA, 'sombras.json'))); recorte('menino', np.array(J['menino'])-[.007, 0.], .75); recorte('mae', J['mae'], 1.05); folhas()
    l = bpy.data.lights.new('sol', 'SUN'); l.energy = 6.4; l.angle = radians(.95); l.color = (1., .87, .64); o = objeto('sol', l); o.rotation_euler = Vector(SOL).to_track_quat('Z', 'Y').to_euler()
    w = bpy.data.worlds.new('m'); s.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); x, y, z = separa(t, no(t, 'ShaderNodeTexCoord', saida=0)); c = rampa(t, y*.5+.5, [(.0, (.10, .085, .055)), (.46, (.16, .14, .09)), (.52, (.66, .54, .42)), (.64, (.42, .46, .56)), (1., (.24, .32, .50))]); parede.fecha_mundo(t, c, 1.75)
    render.ajusta(s, larg, 32, 0.); s.cycles.diffuse_bounces = 3; return s

if __name__ == '__main__':
    larg, am = int(sys.argv[1]), int(sys.argv[2]); t0 = time.time(); n = 'sombra_%d' % larg; s = monta(larg); render.passadas(s, n, am, 32, 60); im = camada(n)['cor']; print('RENDER %.0fs' % (time.time()-t0), flush=True)
    lum = im@np.array([.2126, .7152, .0722], np.float32); w = np.clip((lum - .2)/1., 0, 1); w = (w*w*(3 - 2*w))[..., None]; im = np.maximum(lum[..., None] + (im - lum[..., None])*(.92 + .22*w), 0)      # cor cheia no sol, contida na sombra
    filme.acaba(im, larg, 0, os.path.join(PASTA, '%s.jpg' % n), float(os.environ.get('EXPO', '-.60')), vin=.16, tela=1.24, luz_=.4); print('PRONTO %.0fs' % (time.time()-t0), flush=True)
