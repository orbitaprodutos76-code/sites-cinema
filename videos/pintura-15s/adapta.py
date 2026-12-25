"""Liga esta pasta nas pecas prontas de ../mundo-se-dobra e ../gramado-15s, sem editar nenhuma. O que muda de la para ca esta aqui."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); VIDEOS = os.path.dirname(AQUI); VELHO = os.path.join(VIDEOS, 'mundo-se-dobra'); JARDIM = os.path.join(VIDEOS, 'gramado-15s')
os.environ.setdefault('CACHE', os.path.join(AQUI, 'cache')); CACHE = os.environ['CACHE']; os.makedirs(CACHE, exist_ok=True)
sys.path[:0] = [AQUI, os.path.join(AQUI, 'referencia'), VELHO, os.path.join(VELHO, 'referencia')]
import json, numpy as np, movimento_pintura as mp
from math import pi, sin, cos, radians
from nucleo import *
import render, pos
render.CACHE = CACHE
P_ = json.load(open(os.path.join(AQUI, 'props.json'), encoding='utf-8')); FONTES = os.path.join(VELHO, 'fontes')

def linear(h):
    """#RRGGBB -> luz linear"""
    v = np.array([int(h[i:i+2], 16) for i in (1, 3, 5)])/255.; return np.where(v > .04045, ((v + .055)/1.055)**2.4, v/12.92)
TINTA, NOME, FITA, COLA = [linear(c) for c in (P_['cores']['tinta'], P_['cor_do_nome'], P_['cores']['fita'], P_['cores']['cola'])]

def camada(nome_):
    """media das passadas, sem ruido, guardada pronta. Traz tambem luz difusa e brilho quando a foto gravou"""
    import glob
    arq = sorted(glob.glob(os.path.join(CACHE, nome_ + '_p[0-9][0-9].exr'))); assert arq, nome_; guard = os.path.join(CACHE, nome_ + '_limpa.npz')
    if os.path.exists(guard) and os.path.getmtime(guard) > os.path.getmtime(arq[-1]): z = np.load(guard); return {k: z[k] for k in z.files}
    d = {k.split('.', 1)[-1]: v for k, v in pos.media(arq).items()}; nor = np.stack([d['Denoising Normal.' + e] for e in 'XYZ'], -1); alb = d['Denoising Albedo'][..., :3]; bruto = d.get('Noisy Image', d.get('Combined')); L = lambda im: np.maximum(render.tira_ruido(im[..., :3], alb, nor), 0).astype(np.float32)
    o = dict(cor=np.maximum(L(bruto)*.8 + .2*np.minimum(bruto[..., :3], L(bruto)*3 + .2), 0).astype(np.float32), z=d['Denoising Depth.Z'].astype(np.float32)); c = d['Combined']; o['a'] = np.clip(c[..., 3:], 0, 1).astype(np.float32) if c.shape[-1] > 3 else np.ones_like(o['cor'][..., :1])
    if 'Diffuse Direct' in d: o['difusa'] = L(d['Diffuse Direct'] + d['Diffuse Indirect']); o['brilho'] = L((d['Glossy Direct'] + d['Glossy Indirect'])*d['Glossy Color'])
    for k in d:
        if k == 'Position.X': o['p'] = np.stack([d['Position.' + e] for e in 'XYZ'], -1).astype(np.float32)
    np.savez(guard, **o); return o
