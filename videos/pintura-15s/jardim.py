"""Empresta grama e arvores de ../gramado-15s. As duas pastas tem um adapta.py: a troca de nome acontece so aqui, na hora de carregar."""
import sys, importlib.util, adapta as meu
_p = list(sys.path); _s = importlib.util.spec_from_file_location('adapta', meu.JARDIM + '/adapta.py'); _m = importlib.util.module_from_spec(_s); sys.modules['adapta'] = _m; _s.loader.exec_module(_m)
import arvores, quintal
sys.modules['adapta'] = meu; sys.path[:] = _p; sys.modules['arvores'], sys.modules['quintal'] = arvores, quintal
import morto, ceu, casa, rua, grama as gr, vivo
