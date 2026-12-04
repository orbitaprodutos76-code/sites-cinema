# Monta a voz do Douglas na ordem dos cortes (timeline.json) -> ../build/voz.wav
import json, subprocess, os
T=json.load(open('timeline.json')); os.makedirs('../build',exist_ok=True)
B='../../bruto/bruto-2026-11-29.mp4'
parts=[]; fil=''
for i,s in enumerate(T['secs']):
    a=s['src']/30; d=s['len']/30
    fil+=f"[0:a]atrim={a:.4f}:{a+d:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.015:.4f}:d=0.015[a{i}];"
n=len(T['secs'])
endd=(T['total']-T['end_start'])/30
fil+=''.join(f'[a{i}]' for i in range(n))+f"concat=n={n}:v=0:a=1,aresample=48000,highpass=f=70,afftdn=nr=10:nf=-40,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,apad=pad_dur={endd:.3f},atrim=0:{T['total']/30:.4f}[v]"
subprocess.run(['ffmpeg','-v','error','-y','-i',B,'-filter_complex',fil,'-map','[v]','-ac','2','-ar','48000','../build/voz.wav'],check=True)
print('ok')
