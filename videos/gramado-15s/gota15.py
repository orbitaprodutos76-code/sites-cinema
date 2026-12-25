"""Cena 1, so para medir: a cena antiga vira uma panoramica e um fundo desfocado (uma vez); o quadro tem apenas folha e gota.
python gota15.py cenario 1080 | python gota15.py quadro 1080 64"""
import sys, time; from adapta import *
import gota
def cenario(larg):
    s = cena.monta(24, larg); render.ajusta(s, larg, 64, 0); O = bpy.data.objects
    for n in ('gota', 'folha_macro'): O[n].hide_render = True
    ok = render.passadas(s, 'gota_fundo_%d' % larg, 64, 64, 8)                                     # o fundo ja sai desfocado pela lente
    O['hastes'].hide_render = True; O['casa'].visible_camera = False; O['casa_na_gota'].visible_camera = True   # a gota ve a casa 1,8 vez maior
    d = bpy.data.cameras.new('pano'); d.type = 'PANO'; d.panorama_type = 'EQUIRECTANGULAR'; d.clip_start = .02; d.clip_end = 4000; o = objeto('pano', d, loc=(mv.GOTA_X, 0, .36)); o.rotation_euler = (np.pi/2, 0, -np.pi/2); s.camera = o; s.render.resolution_x, s.render.resolution_y = 4096, 2048; return ok & render.passadas(s, 'gota_pano', 64, 64, 8)
def quadro(larg, am):
    s = cena.monta(24, larg); render.ajusta(s, larg, 32, 0); s.render.film_transparent = True; fica = ('gota', 'folha_macro', 'reflexo', 'cam')
    for o in list(bpy.data.objects):
        if not o.name.startswith(fica): bpy.data.objects.remove(o)
    from montagem import camada
    im = render.imagem('gota_pano', camada('gota_pano')['cor']); w = bpy.data.worlds.new('pano'); s.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeTexEnvironment'); e.image = im; b = t.nodes.new('ShaderNodeBackground'); u = t.nodes.new('ShaderNodeOutputWorld'); t.links.new(e.outputs[0], b.inputs[0]); t.links.new(b.outputs[0], u.inputs[0]); return render.passadas(s, 'gota_q024_%d' % larg, am, 32, 8)
if __name__ == '__main__': t = time.time(); a = sys.argv; print('OK', cenario(int(a[2])) if a[1] == 'cenario' else quadro(int(a[2]), int(a[3])), 'GOTA %s %.1fs' % (a[1], time.time() - t))
