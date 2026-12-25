"""Bancada: olha o cachorro sem quintal.  python bancada.py barro|pelo saida.jpg pose vista [larg] [fios]"""
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.dirname(A)]
from adapta import *; import cachorro as K, time; from mathutils import Matrix, Vector
modo, saida, pose, vistas = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split(','); larg = int(sys.argv[5]) if len(sys.argv) > 5 else 480; fios = int(sys.argv[6]) if len(sys.argv) > 6 else 150000
VISTA = dict(lado=(90, 4, 1.15, (-.15, 0, .37)), frente=(14, 6, 1.0, (0, 0, .37)), rosto=(0, 3, .36, (.23, 0, .63)), tres=(38, 8, 1.25, (-.12, 0, .36)), rosto3=(40, 5, .38, (.21, 0, .63)), zoom=(12, 4, .19, (.21, 0, .63)), perfil=(90, 0, .36, (.24, 0, .63)), cima=(60, 60, 1.3, (-.15, 0, .3)), atras=(130, 12, 1.3, (-.2, 0, .35)))
def camera(s, v, alvo=None):
    r, el, alt, al = VISTA[v]; al = Vector(alvo if alvo is not None else (al[0], al[1], .2) if pose == 'deitado' else al); a, e = np.radians(r), np.radians(el); d = bpy.data.cameras.new('c'); d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.lens = 85; D = alt/36*85; o = objeto('c', d); o.location = al + Vector((np.cos(a)*np.cos(e), np.sin(a)*np.cos(e), np.sin(e)))*D; o.rotation_euler = (al - o.location).to_track_quat('-Z', 'Y').to_euler(); s.camera = o; d.clip_start = .01
t = time.time(); s = zera(); M = (K.arma(K.em_pe(12, -3, 8)) if pose == 'pe' else K.arma(K.deitado(), (0, 0, -.275))) if pose in ('pe', 'deitado') else (lambda g: K.arma(g[0], (0, 0, g[1])))(K.galope(float(pose)))
if modo == 'barro':
    mb, tb = material('barro'); fecha(tb, principled(tb, Base_Color=(.55, .45, .36), Roughness=.6)); mp, tp = material('preto'); fecha(tp, principled(tp, Base_Color=(.02, .02, .02), Roughness=.25))
    (V, F), (V2, F2), _ = K.esculpe(M); objeto('corpo', malha('corpo', V, F, mb)); objeto('cab', malha('cab', V2, F2, mb))
    for l in (1, -1): q = K.orelha_malha(l, M); objeto('ore', malha('ore', q[0], q[1], mb))
    V, F = K.nariz(M); objeto('nar', malha('nar', V, F, mp)); R, tt = M['cab']
    for l in (1, -1): c = K.OLHO.copy(); c[1] *= 1; c = np.array((K.OLHO[0], l*(K.OLHO[1]), K.OLHO[2])) if True else c; bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=K.R_OLHO, location=R @ c + tt); bpy.context.object.data.materials.append(mp); bpy.ops.object.shade_smooth()
    print('ESCULPIDO %.1fs' % (time.time() - t), flush=True)
else:
    import pelo; pelo.poe(s, M, fios=fios)
    print('PELO %.1fs' % (time.time() - t), flush=True)
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .68, .90, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .7
l = bpy.data.lights.new('sol', 'SUN'); l.energy = 4.; l.angle = .03; l.color = (1, .80, .55); o = objeto('sol', l); o.rotation_euler = Vector((-.45, -.75, -.42)).to_track_quat('-Z', 'Y').to_euler()
if 1: mc, tc = material('chao'); fecha(tc, principled(tc, Base_Color=(.12, .16, .05), Roughness=1.)); objeto('chao', malha('chao', [(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [(0, 1, 2, 3)], mc))
from PIL import Image; ims = []
for v in vistas:
    camera(s, v, (M['cab'][0] @ (K.AT + (.09, 0, -.005)) + M['cab'][1]) if v in ('rosto', 'rosto3', 'perfil', 'zoom') else None); render.ajusta(s, larg, 24, 0); s.render.resolution_y = larg; f = s.render.image_settings; s.cycles.use_denoising = modo == 'barro'; f.media_type = 'IMAGE'; f.file_format = 'PNG'; f.color_depth = '8'; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .3; s.render.filepath = saida + v + '.png'
    if modo == 'pelo': s.cycles.samples = 64; s.cycles.use_denoising = True
    t = time.time(); bpy.ops.render.render(write_still=True); print('VISTA %s %.1fs' % (v, time.time() - t), flush=True); ims.append(Image.open(saida + v + '.png').convert('RGB'))
n = min(3, len(ims)); I = Image.new('RGB', (n*larg, -(-len(ims)//n)*larg)); [I.paste(im, (i % n*larg, i//n*larg)) for i, im in enumerate(ims)]; I.save(saida, quality=92)
