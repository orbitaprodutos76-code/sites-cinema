"""Troca o cliente: le um props.json, renderiza so o nome em cerca viva e monta o quadro final da cena 5.
python cliente.py props.json [LARG] [AMOSTRAS] [forcar]   ->  cache/cliente_<nome>_<larg>.jpg
As cenas 1 a 4 e o fundo aereo nao sao tocados. Nome que nao cabe com letra de 90 px para e avisa ('forcar' segue mesmo assim)."""
import sys, json, os, time, subprocess
A = os.path.dirname(os.path.abspath(__file__)); a = [x for x in sys.argv[1:] if x != 'forcar']; pr = json.load(open(a[0], encoding='utf-8')); larg = a[1] if len(a) > 1 else '1080'; am = a[2] if len(a) > 2 else '64'
falta = [k for k in ('nome', 'servico', 'telefone', 'chamada', 'aviso') if not pr.get(k)]
if falta: sys.exit('Falta no props.json: ' + ', '.join(falta))
if pr.get('logo') and not os.path.exists(pr['logo']): sys.exit('Logo nao encontrado: ' + pr['logo'])
if not os.path.exists(os.path.join(A, 'cache', 'aerea_fundo_%s_p00.exr' % larg)): sys.exit('Falta o fundo aereo. Rode uma vez: python aerea.py fundo %s 128' % larg)
t = time.time(); r = subprocess.run([sys.executable, os.path.join(A, 'aerea.py'), 'nome', larg, am, pr['nome']] + (['forcar'] if 'forcar' in sys.argv else []), capture_output=True, text=True); print('\n'.join(l for l in r.stdout.split('\n') if l.startswith(('NOME', 'AVISO', 'PASSADA'))))
if r.returncode: sys.exit(r.stderr.strip().split('\n')[-1])
t1 = time.time(); ficha = ''.join(c if c.isalnum() else '_' for c in pr['nome']).lower(); saida = os.path.join(A, 'cache', 'cliente_%s_%s.jpg' % (ficha, larg)); r = subprocess.run([sys.executable, os.path.join(A, 'final.py'), '440', larg, a[0], saida], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr[-800:])
print('CLIENTE nome %.0fs, um quadro montado %.0fs -> %s' % (t1 - t, time.time() - t1, saida))
