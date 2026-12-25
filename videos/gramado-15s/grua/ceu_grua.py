"""Fotografa os dois ceus uma vez so, em pedaco de panorama (a camera nunca gira para os lados). python ceu_grua.py"""
from cena_grua import *
LON, LAT = 34., (-4., 48.)                                               # graus para cada lado e altura coberta
def ceus(larg=2400):
    for l in ('cinza', 'azul'):
        a = os.path.join(CACHE, 'ceu_%s.npy' % l)
        if os.path.exists(a): continue
        s = zera(); quintal(); render.ajusta(s, larg, 24, 0); s.render.resolution_x, s.render.resolution_y = larg, int(larg*(LAT[1] - LAT[0])/(2*LON)); c = bpy.data.cameras.new('p'); c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR'; c.longitude_min, c.longitude_max, c.latitude_min, c.latitude_max = np.radians([-LON, LON, LAT[0], LAT[1]]); o = objeto('p', c, rot=(pi/2, 0, -pi/2)); s.camera = o; (Q.ceu_cinza if l == 'cinza' else ceu_azul)(); Q.apaga(); render.passadas(s, 'ceu_' + l, 24, 24, 8); d = pos.le(os.path.join(CACHE, 'ceu_%s_p00.exr' % l)); k = next(k for k in d if k.endswith('Combined')); np.save(a, d[k][..., :3].astype(np.float32))
def ceu_azul():
    """o roteiro pede azul: mesmo ceu de sol do filme anterior, com menos nuvem"""
    sol_em(75., 22.); ceu.mundo_vivo(.32, nuvem=.92, visto=.50); sol_em(m15.SOL_LADO, m15.SOL_ALTO)
if __name__ == '__main__':
    ceus(); import cv2
    for l in ('cinza', 'azul'): im = np.load(os.path.join(CACHE, 'ceu_%s.npy' % l)); im = cv2.resize(im, (800, int(800*im.shape[0]/im.shape[1])), interpolation=cv2.INTER_AREA); px = render.revela(im, .8); from PIL import Image; Image.fromarray((px*255).astype(np.uint8)).save(os.path.join(CACHE, 'ceu_%s.jpg' % l))
