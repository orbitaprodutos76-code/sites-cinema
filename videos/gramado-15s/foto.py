"""Fotografa as camadas do filme.  python foto.py placa A 540 64 [cinza,ouro]"""
import sys, time; from adapta import *
import quintal as Q

def passes(s, placa=True):
    vl = s.view_layers[0]; vl.use_pass_position = placa; vl.use_pass_z = placa; vl.use_pass_material_index = placa; s.render.film_transparent = True

def placa(mundo, larg, amostras, luzes=('cinza', 'ouro'), suf='', minutos=8):
    falta = [l for l in luzes if len([1 for i in range(-(-amostras//32)) if os.path.exists(os.path.join(CACHE, 'placa_%s_%s_%d%s_p%02d.exr' % (mundo, l, larg, suf, i)))]) < -(-amostras//32)]
    if not falta: return True
    t = time.time(); s = Q.monta(mundo); render.ajusta(s, larg, 32, 0); passes(s); print('MONTADA %s %.0fs' % (mundo, time.time() - t), flush=True); ok = True
    for l in falta: Q.apaga(); getattr(Q, 'luz_' + l)(); ok &= render.passadas(s, 'placa_%s_%s_%d%s' % (mundo, l, larg, suf), amostras, 32, minutos)
    return ok

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'placa': placa(a[1], int(a[2]), int(a[3]), a[4].split(',') if len(a) > 4 else ('cinza', 'ouro'), a[5] if len(a) > 5 else '')
    if a[0] == 'ceu':                                            # dois ceus de 2200 px de largura, mesma lente, so o fundo
        larg = int(a[1]); s = zera(); Q.quintal(); Q.camera_parada(s); render.ajusta(s, larg, 32, 0); s.render.film_transparent = False; s.render.resolution_x = 2200*larg//1080; c = s.camera.data; c.sensor_fit = 'VERTICAL'
        for l in ('cinza', 'ouro'): Q.apaga(); getattr(Q, 'ceu_' + l)(); render.passadas(s, 'ceu_%s_%d' % (l, larg), 32, 32, 8)
