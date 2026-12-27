"""A casa do filme antigo (mundo-se-dobra/casa.py) com tres mudancas, sem editar o original: beiral de 14 cm, porta sem telhadinho, janelas afastadas do batente.
Assim a tinta que sai do telhado encosta na parede e chega na porta. E a casinha 'Cape Cod' americana."""
import types, re
import movimento_gota as g
def faz(casa_velha):
    s = open(casa_velha.__file__, encoding='utf-8').read()
    def t(a, b, n=1): nonlocal s; assert s.count(a) >= 1, a; s = s.replace(a, b)
    t('.5, 7.0, .5, .35', '.5, 7.0, %r, .35' % g.BEI); t('jan = [(-5, -3, .95, 2.45), (-1, 1, .95, 2.45), (3.4, 5.4, .95, 2.45)]', 'jan = [(a, b, .95, 2.45) for a, b in %r]' % (g.JAN,))
    t("q((a-.12, c, -.02), (a, d+.12, .055), 'guarnicao'); q((b, c, -.02), (b+.12, d+.12, .055), 'guarnicao'); q((a-.16, d, -.02), (b+.16, d+.15, .075), 'guarnicao')", "q((a-.12, c, -.02), (a, d+.15, .055), 'guarnicao'); q((b, c, -.02), (b+.12, d+.15, .055), 'guarnicao'); q((a, d, -.02), (b, d+.15, .050), 'guarnicao')")
    t('y0, y1, xf = 1.15, 5.75, -6.1', 'y0, y1, xf = 1.25, 3.25, -5.2'); a = s.index('    for y in (y0+.1, 3.35, y1-.1)'); b = s.index('    # degrau e toldo nos fundos'); s = s[:a] + '    cai = 0.\n' + s[b:]
    t('calha(m, X0-BEI-.07, ZP-.06, Y0-.4, Y1+.4, .38 if morta else .03); zb', 'zb'); t('for x, y in ((X0-.09, Y0+.12), (X1+.09, Y1-.12))', 'for x, y in ((X1+.09, Y1-.12),)')
    # moldura de coroa embaixo do beiral: leva a tinta da beira ate a parede em degraus curtos
    t('    telhas(m, rng, morta)\n', "    telhas(m, rng, morta)\n    for p, h0, h1 in ((.105, 3.035, 3.12), (.075, 2.985, 3.035), (.050, 2.86, 2.985)): m.caixa((X0-p, Y0-.05, h0), (X0+.01, Y1+.05, h1), I['guarnicao'])\n")
    m = types.ModuleType('casa_cape'); m.__file__ = casa_velha.__file__; exec(compile(s, 'casa_cape', 'exec'), m.__dict__); return m
