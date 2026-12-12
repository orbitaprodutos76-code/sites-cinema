# Gera timeline.json: cortes, legendas (tempo final) e SFX. Uso: python3 timeline.py
import json, unicodedata
FPS = 30
# (nome, quadro inicial no bruto, quadro final exclusivo)
SECS = [('s1',351,422),('s2',0,63),('s3',63,175),('s4',210,292),('s5',292,346),
        ('s6',435,512),('s7',531,599),('s8',644,750),('s9',758,822)]
END_FRAMES = 114
words = json.load(open('words.json'))
out=[]; f0=0
for n,a,b in SECS:
    out.append(dict(name=n,src=a,len=b-a,start=f0)); f0+=b-a
END_START=f0; TOTAL=f0+END_FRAMES
def norm(w): return ''.join(c for c in unicodedata.normalize('NFD',w.lower()) if c.isalpha())
def src2out(t):
    fr=t*FPS
    for s in out:
        if s['src']-0.5<=fr<s['src']+s['len']: return (s['start']+fr-s['src'])/FPS
    return None
# legendas: cada bloco = lista de palavras exibidas; casadas em ordem com as palavras faladas
CHUNKS = {
 's1':[['ATÉ','QUANDO'],['VOCÊ','VAI','FICAR'],['NESSA','REALIDADE?']],
 's2':[['VEM','AQUI'],['TE','MOSTRAR'],['ESSAS','REALIZAÇÕES']],
 's3':[['ESSA'],['ESSA'],['ESSA'],['ESSA'],['E','ESSA']],
 's4':[['VOCÊ','VAI'],['FICAR','AÍ'],['VENDO'],['TODAS','ESSAS'],['MUDANÇAS']],
 's5':[['E','NÃO','VAI','DAR'],['O','SEU'],['PONTAPÉ','INICIAL?']],
 's6':[['VOCÊ','NÃO','VAI'],['CONSEGUIR','MUDAR'],['A','SUA','REALIDADE']],
 's7':[['VENHA','COMIGO'],['QUE','EU','VOU'],['CONSEGUIR','TE'],['TRANSFORMAR']],
 's8':[['COMO','VÁRIAS'],['DESSAS','OUTRAS'],['PESSOAS'],['TAMBÉM','MUDARAM'],['A','DELAS']],
 's9':[['ME','CHAMA','AQUI'],['A','GENTE','VAI'],['MUDAR','ESSA'],['REALIDADE']],
}
caps=[]
for s in out:
    a=s['src']/FPS; b=(s['src']+s['len'])/FPS
    ws=[w for w in words if a-0.02<=w[0]<b and w[0]<27.5]
    i=0
    for ch in CHUNKS[s['name']]:
        cw=[]
        for disp in ch:
            st,en,_=ws[i]; i+=1
            cw.append(dict(t=disp,a=round(src2out(st),3),b=round(min(src2out(en-0.001) or 99,(s['start']+s['len'])/FPS),3)))
        caps.append(dict(sec=s['name'],words=cw))
    assert i==len(ws), (s['name'],i,len(ws),[w[2] for w in ws])
# fim de cada bloco = início do próximo (ou fim da seção)
for k,c in enumerate(caps):
    nxt = caps[k+1]['words'][0]['a'] if k+1<len(caps) else END_START/FPS
    sec=[s for s in out if s['name']==c['sec']][0]
    c['a']=c['words'][0]['a']; c['b']=round(min(nxt, max(c['words'][-1]['b']+0.35, c['a']+0.3), END_START/FPS),3)
json.dump(dict(fps=FPS,secs=out,end_start=END_START,total=TOTAL,caps=caps),open('timeline.json','w'),ensure_ascii=False,indent=1)
for c in caps: print(c['sec'], c['a'], c['b'], ' '.join(w['t'] for w in c['words']))
print('END_START',END_START,'TOTAL',TOTAL, TOTAL/FPS)
