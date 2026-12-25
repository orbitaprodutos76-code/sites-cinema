"""Caminhos e pecas para a montagem, sem carregar o mundo 3D."""
import os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('CACHE', os.path.join(AQ, 'cache')); sys.path[:0] = [AQ, os.path.dirname(AQ)]
from adapta import *
import cv2, movimento_grua as g
m15.CAM = g.camera(150); import montagem as MT
render.CACHE = os.path.join(CACHE, 'tmp_%d' % os.getpid()); os.makedirs(render.CACHE, exist_ok=True)      # dois processos nao disputam o mesmo arquivo
