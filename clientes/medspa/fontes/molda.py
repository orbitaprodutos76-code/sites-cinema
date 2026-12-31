# molda o nome na seda: python molda.py base.blend NOME d|m largura amostras saida [fold]
import sys, os; sys.path.insert(0, '.')
from base import *
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
bl, nome, fm, lar, sm, out = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; import json; Q = dict(AM=.05, REL=.2, ang=40, ele=42, key=1500, tam=2.2, rim=70, chei=20, mx=1.5, my=1.2, a=.55, b=.35, c=.2, amb=.05, foco=34); Q.update(json.loads(sys.argv[7]) if len(sys.argv) > 7 else {}); AM, REL = Q['AM'], Q['REL']
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(bl)); s = bpy.context.scene; cel = fm == 'm'
for o in list(s.objects):
    if o.type in ('LIGHT', 'CAMERA'): bpy.data.objects.remove(o)
p = s.objects['pano']; p.modifiers['s'].iterations = 3; p.modifiers['u'].levels = p.modifiers['u'].render_levels = 2; Y0 = 2.1 if cel else .15
vg = p.vertex_groups.new(name='calmo')
for v in p.data.vertices:
    ex, ey = max(abs(v.co.x)-2.9, 0)/1.3, max(abs(v.co.y-Y0)-.7, 0)/1.0; vg.add([v.index], math.exp(-(ex*ex+ey*ey)), 'REPLACE')
al = p.modifiers.new('al', 'SMOOTH'); al.vertex_group = 'calmo'; al.iterations = 40; al.factor = .5; p.modifiers.move(len(p.modifiers)-1, 0)
p = congela(p); p.name = 'pano'
# mapa de altura das letras
LT, PX = 5.5, 260; W, H = int(8*PX), int(3*PX); f = ImageFont.truetype('f/BodoniModa%5Bopsz,wght%5D.ttf', 400); f.set_variation_by_axes([6, 800])
def desenha(tam):
    im = Image.new('L', (W, H)); d = ImageDraw.Draw(im); ff = f.font_variant(size=tam); ff.set_variation_by_axes([6, 800]); esp = tam*.10; larg = [ff.getlength(c) for c in nome]; tot = sum(larg)+esp*(len(nome)-1); x = (W-tot)/2
    for c, l in zip(nome, larg): d.text((x, H/2), c, font=ff, fill=255, anchor='lm'); x += l+esp
    return im, tot
_, tot = desenha(400); im, _ = desenha(int(400*LT*PX/tot)); bb = im.getbbox(); im = im.transform(im.size, Image.AFFINE, (1, 0, 0, 0, 1, (bb[1]+bb[3])/2-H/2)); hy = .62 if REL == 0 else (bb[3]-bb[1])/2/PX
def bor(r): return np.asarray(im.filter(ImageFilter.GaussianBlur(r*PX)), float)/255
L = Q['a']*bor(.024)+Q['b']*bor(.055)+Q['c']*bor(.13)
def pega(A, x, y):
    u = np.clip((x+W/2/PX)*PX, 0, W-1.01); v = np.clip((H/2/PX-y)*PX, 0, H-1.01); i, j = u.astype(int), v.astype(int); a, b = u-i, v-j
    return (A[j, i]*(1-a)+A[j, i+1]*a)*(1-b)+(A[j+1, i]*(1-a)+A[j+1, i+1]*a)*b
Y0 = 2.1 if cel else .15
n = len(p.data.vertices); c = np.empty(n*3); p.data.vertices.foreach_get('co', c); c = c.reshape(-1, 3); x, y = c[:, 0], c[:, 1]-Y0
dx = np.maximum(np.abs(x)-LT/2+.1, 0)/Q['mx']; dy = np.maximum(np.abs(y)-hy+.05, 0)/Q['my']; M = np.exp(-(dx*dx+dy*dy))
zm = np.median(c[:, 2]); c[:, 2] = c[:, 2]*(1-M*(1-AM))+zm*.7*M+REL*pega(L, x, y); p.data.vertices.foreach_set('co', c.ravel()); p.data.update()
for q in p.data.polygons: q.use_smooth = True
mundo(s, hx('#3a2a24'), Q['amb']); t = t_luz = (0, Y0, .3); an = math.radians(180-Q['ang']); el = math.radians(Q['ele']); R = 11
area('chave', (R*math.cos(an)*math.cos(el), Y0+R*math.sin(an)*math.cos(el), R*math.sin(el)), t, Q['tam'], Q['key'], hx('#FFF6F1')); bpy.data.objects['chave'].data.spread = math.radians(Q['foco'])
area('contra', (5.5, Y0+6.5, 2.2), t, 6, Q['rim'], hx('#E3B878'), .35); area('cheia', (3, Y0-5, 7), t, 4, Q['chei'], hx('#F6DACF'))
if cel: camera((0, -1.2, 17.6), (0, -.55, 0), 42); WW, HH = lar, round(lar*844/390)
else: camera((0, -1.6, 10.2), (0, -.25, 0), 42); WW, HH = lar, round(lar*.5625)
s.render.film_transparent = False; OUT = os.path.abspath(out); tira(OUT+'.png', WW, HH, sm)
if REL == 0:
    # normais da seda e a posição do letreiro na tela: com isso o nome é esculpido depois, sem 3D
    import json as J
    from bpy_extras.object_utils import world_to_camera_view as wv
    m = bpy.data.materials.new('n'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); g = t.nodes.new('ShaderNodeNewGeometry'); v = t.nodes.new('ShaderNodeVectorMath'); v.operation = 'MULTIPLY_ADD'; v.inputs[1].default_value = (.5,)*3; v.inputs[2].default_value = (.5,)*3; e = t.nodes.new('ShaderNodeEmission'); o = t.nodes.new('ShaderNodeOutputMaterial')
    t.links.new(g.outputs['Normal'], v.inputs[0]); t.links.new(v.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs[0]); p.data.materials.clear(); p.data.materials.append(m)
    s.view_settings.view_transform = 'Raw'; s.cycles.use_denoising = False; z0 = zm*.7
    qd = [[round(k, 5) for k in (lambda c: (c.x, 1-c.y))(wv(s, s.camera, Vector((x, Y0+y, z0))))] for x, y in ((-3.2, 1.2), (3.2, 1.2), (3.2, -1.2), (-3.2, -1.2))]
    l = bpy.data.objects['chave'].location-Vector(t_luz); l.normalize(); cm = (s.camera.location-Vector((0, Y0, z0))).normalized()
    J.dump(dict(quad=qd, caixa=[6.4, 2.4], luz=[round(k, 4) for k in l], olho=[round(k, 4) for k in cm]), open(OUT+'.json', 'w')); tira(OUT+'_n.png', WW, HH, 4)
