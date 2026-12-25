"""Fotografa qualquer quadro do filme.
  python render.py --quadros 24,76 --largura 540 --amostras 64
  python render.py --grama                                      (prova zero)
Cada quadro e feito em passadas curtas, guardadas em cache/. Se a maquina cair, rode de novo: continua de onde parou."""
import argparse, os, sys, time, glob, bpy, numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); CACHE = os.environ.get('CACHE', os.path.join(AQUI, 'cache')); sys.path[:0] = [AQUI, os.path.join(AQUI, 'referencia')]

def ajusta(s, larg, passada, borrao=0.5, nitido=0):
    c = s.cycles; r = s.render; r.engine = 'CYCLES'; c.device = 'CPU'; r.resolution_x = larg; r.resolution_y = larg*16//9; r.resolution_percentage = 100
    c.samples = passada; c.use_adaptive_sampling = False; c.use_denoising = False; c.max_bounces = 6; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 4; c.transparent_max_bounces = 4
    c.sample_clamp_indirect = 6.; c.sample_clamp_direct = 12.; c.blur_glossy = .5; c.caustics_reflective = False; c.caustics_refractive = False; c.debug_use_spatial_splits = False
    c.pixel_filter_type = 'BLACKMAN_HARRIS'; c.filter_width = 1.5; c.light_sampling_threshold = .01
    r.use_persistent_data = True; r.use_motion_blur = borrao > 0; r.motion_blur_shutter = max(borrao, .01); r.film_transparent = False
    vl = s.view_layers[0]; vl.cycles.denoising_store_passes = True; vl.cycles.use_denoising = True; vl.update_render_passes()
    f = r.image_settings; f.media_type = 'MULTI_LAYER_IMAGE'; f.file_format = 'OPEN_EXR_MULTILAYER'; f.color_depth = '16'; f.exr_codec = 'ZIP'
    s.render.use_compositing = False; s.render.use_sequencer = False

def passadas(s, nome, total, passada, minutos):
    os.makedirs(CACHE, exist_ok=True); n = -(-total//passada); t0 = time.time(); tempos = []
    for i in range(n):
        a = os.path.join(CACHE, '%s_p%02d.exr' % (nome, i))
        if os.path.exists(a): continue
        if tempos and time.time() - t0 + np.mean(tempos) > minutos*60: print('PAUSA', nome, '%d de %d' % (i, n), flush=True); return False
        t = time.time(); s.cycles.seed = 1000 + i*17; s.render.filepath = a[:-4] + '_tmp.exr'; bpy.ops.render.render(write_still=True); os.replace(a[:-4] + '_tmp.exr', a); tempos.append(time.time() - t); print('PASSADA %s %d/%d %.1fs' % (nome, i+1, n, tempos[-1]), flush=True)
    return True

def imagem(nome, a, linear=True):
    h, w = a.shape[:2]; im = bpy.data.images.new(nome, w, h, alpha=False, float_buffer=True); im.colorspace_settings.name = 'Linear Rec.709' if linear else 'Non-Color'
    b = np.ones((h, w, 4), np.float32); b[..., :3] = a[::-1, :, :3]; im.pixels.foreach_set(b.ravel()); im.update(); return im

def tira_ruido(cor, alb, nor):
    """OIDN pelo compositor do Blender, com cor e normal de apoio"""
    h, w = cor.shape[:2]; s = bpy.data.scenes.new('limpa'); g = bpy.data.node_groups.new('limpa', 'CompositorNodeTree'); g.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    ims = [imagem('cor', cor), imagem('alb', alb, False), imagem('nor', nor, False)]; d = g.nodes.new('CompositorNodeDenoise'); so = {i.name: i for i in d.inputs}
    for im, k in zip(ims, ('Image', 'Albedo', 'Normal')): n = g.nodes.new('CompositorNodeImage'); n.image = im; g.links.new(n.outputs[0], so[k])
    if 'HDR' in so: so['HDR'].default_value = True
    if 'Prefilter' in so:
        try: so['Prefilter'].default_value = 'Accurate'
        except Exception as e: print('prefiltro', e)
    o = g.nodes.new('NodeGroupOutput'); g.links.new(d.outputs[0], o.inputs[0]); s.compositing_node_group = g; s.render.use_compositing = True; s.render.compositor_device = 'CPU'
    cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); s.collection.objects.link(cam); s.camera = cam; s.render.engine = 'CYCLES'; s.cycles.samples = 1; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.cycles.use_denoising = False
    f = s.render.image_settings; f.media_type = 'IMAGE'; f.file_format = 'OPEN_EXR'; f.color_depth = '32'; f.color_mode = 'RGB'; tmp = os.path.join(CACHE, '_limpo.exr'); s.render.filepath = tmp
    bpy.ops.render.render(write_still=True, scene=s.name); import pos; a = pos.le(tmp); a = a.get('RGB', next(iter(a.values()))); bpy.data.scenes.remove(s); return a[..., :3]

def revela(lin, exposicao=0.0, look='AgX - Medium High Contrast', temp=None):
    """linear -> tela, por AgX"""
    s = bpy.data.scenes.new('revela'); v = s.view_settings; v.view_transform = 'AgX'; v.look = look; v.exposure = exposicao; s.display_settings.display_device = 'sRGB'
    f = s.render.image_settings; f.media_type = 'IMAGE'; f.file_format = 'PNG'; f.color_mode = 'RGB'; f.color_depth = '16'; tmp = os.path.join(CACHE, '_revela.png')
    im = imagem('rev', np.maximum(lin, 0)); im.save_render(tmp, scene=s); bpy.data.scenes.remove(s); bpy.data.images.remove(im)
    im = bpy.data.images.load(tmp); im.colorspace_settings.name = 'Non-Color'; w, h = im.size; b = np.empty(w*h*4, np.float32); im.pixels.foreach_get(b); bpy.data.images.remove(im); return b.reshape(h, w, 4)[::-1, :, :3].copy()

def nevoa_da_cena(d, ini, esc, cor, forca, no_ceu, ceu=4000.):
    """nevoa pela distancia. No contorno contra o ceu a distancia vem misturada: separa quanto do pixel e ceu, senao nasce um halo claro"""
    def vizinho(a, op, r=11):
        for e in (0, 1): a = op.reduce([np.roll(a, k, e) for k in range(-r, r + 1)])
        return a
    d = np.where(d > 0, d, ceu); mn, mx = vizinho(d, np.minimum, 3), vizinho(d, np.maximum); mn = np.where(mn < 130, mn, vizinho(d, np.minimum)); misto = (mx > 1500) & (d > 130); perto = np.where(misto, np.minimum(mn, 1500), d); a = np.where(mn > 1500, 1., np.where(misto, np.clip((d - mn)/(np.maximum(mx, 2000) - mn), 0, 1), 0.)); return ((1 - a)*(1 - np.exp(-np.clip(perto - ini, 0, 4000)/esc)) + a*no_ceu)*forca

def acaba(nome, saida, exposicao=0., look='AgX - Medium High Contrast', cru=.25, cor=None, qual=93, bri=.10, vin=.30, texto=None, gr=.018, nevoa=None, flare=None):
    import pos; from PIL import Image
    d = pos.media(sorted(glob.glob(os.path.join(CACHE, nome + '_p[0-9][0-9].exr')))); ch = {k.split('.', 1)[-1]: v for k, v in d.items()}; normal = np.stack([ch['Denoising Normal.' + e] for e in 'XYZ'], -1)
    bruto = ch.get('Noisy Image', ch.get('Combined'))[..., :3]; limpo = tira_ruido(bruto, ch['Denoising Albedo'], normal)
    sujo = np.minimum(bruto, limpo*3 + .2); im = limpo*(1 - cru) + sujo*cru; esc = im.shape[1]/1080
    if nevoa: f_ = nevoa_da_cena(ch['Denoising Depth.Z'], *nevoa)[..., None]; im = im*(1 - f_) + np.array(nevoa[2], np.float32)*f_
    if flare: im = pos.sol_na_lente(im, *flare)
    im = pos.lente(pos.brilho(im, forca=bri, esc=esc), vin=vin)
    if cor is not None: im = cor(im)
    px = revela(im, exposicao, look)
    if texto: px = texto(px)
    px = pos.grao(px, gr, semente=abs(hash(nome)) % 9999); Image.fromarray((px*255 + .5).astype(np.uint8)).save(saida, quality=qual, subsampling=0); print('SALVO', saida, flush=True); return px

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('--quadros', default=''); a.add_argument('--largura', type=int, default=540); a.add_argument('--amostras', type=int, default=64); a.add_argument('--passada', type=int, default=32)
    a.add_argument('--minutos', type=float, default=8); a.add_argument('--grama', action='store_true'); a.add_argument('--saida', default=os.path.join(AQUI, 'storyboard')); a.add_argument('--sufixo', default=''); a.add_argument('--regiao', default=''); a.add_argument('--so-acabar', action='store_true'); a = a.parse_args()
    import cena; os.makedirs(a.saida, exist_ok=True); lista = ['grama'] if a.grama else [float(q) for q in a.quadros.split(',')]
    for q in lista:
        nome = ('grama' if q == 'grama' else 'q%05.1f' % q) + '_%d%s' % (a.largura, a.sufixo); t = time.time(); aj = cena.ajustes(q); pronto = True
        if not a.so_acabar:
            s = cena.monta(q, a.largura); ajusta(s, a.largura, a.passada, aj.pop('borrao', .5)); extra = aj.pop('cycles', {}); [setattr(s.cycles, k, v) for k, v in extra.items()]; print('MONTADA %s %.1fs' % (nome, time.time() - t), flush=True)
            if a.regiao: x0, x1, y0, y1 = map(float, a.regiao.split(',')); r = s.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, 1 - y1, 1 - y0      # so para olhar um pedaco em tamanho final
            pronto = passadas(s, nome, a.amostras, a.passada, a.minutos)
        aj.pop('borrao', None); aj.pop('cycles', None)
        if pronto: acaba(nome, os.path.join(a.saida, nome + '.jpg'), **aj)
        print('TEMPO %s %.1fs' % (nome, time.time() - t), flush=True)
