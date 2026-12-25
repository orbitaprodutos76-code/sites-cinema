def faixa(t):
    """'0-59,75,90-120/15' vira lista de quadros"""
    out = []
    for p in t.split(','): a = p.split('-'); b = a[-1].split('/'); out += range(int(a[0]), int(b[0]) + 1, int(b[1]) if len(b) > 1 else 1)
    return out
