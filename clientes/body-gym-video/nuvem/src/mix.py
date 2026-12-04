# Mixa voz + SFX (Mixkit) alinhando o PICO de cada som ao tempo do evento. Uso: python3 mix.py <pretto|bodygym>
import subprocess, numpy as np, json, sys
ver=sys.argv[1]; D='../sfx/mixkit/'
T=json.load(open('timeline.json')); st={s['name']:s['start']/30 for s in T['secs']}; E0=T['end_start']/30
def pico(f,a=0,b=None):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+f,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
    x=x[int(a*8000):int(b*8000) if b else None]; env=np.sqrt(np.convolve(x*x,np.ones(80)/80,'same')); return a+env.argmax()/8000
# (arquivo, tempo do pico no vídeo, volume, [trecho a..b do arquivo], filtro extra)
EV=[('2908',0.0,1.0),('790',1.84,.6),('2182',1.84,.9),('1491',st['s2'],.6),('2342',st['s2']+1.22,.55)]
EV+=[('1440',st['s3']+x,.9) for x in [0.04,0.86,1.42,2.16,3.38]]
EV+=[('1486',st['s3']+3.6,.55),('2535',st['s4']+0.92,.8,(1.0,1.5)),('1489',st['s4']+1.2,.6),
     ('788',st['s5']+.87,1.0),('2182',st['s5']+1.37,.9),('1491',st['s5']+1.3,.5),
     ('1491',st['s6'],.4),('2908',st['s6']+2.08,.55,None,'lowpass=f=500'),
     ('2908',st['s7'],.45),('1144',st['s7']+1.56,.75,(4.2,6.3)),('2589',st['s7']+1.56,1.0),
     ('1491',st['s8'],.45)]
EV+=[('1440',st['s8']+x,.85) for x in [0.25,0.67,1.57,1.95]]
EV+=[('1491',st['s8']+2.37,.5),('2182',st['s8']+2.3,.8),('1491',st['s9'],.4),('2568',st['s9']+.62,.9),('2568',st['s9']+1.2,.7),('2568',st['s9']+1.82,.7),
     ('1486',E0+.2,.5),('2342',E0+34/30,.7),('2908',E0+34/30,1.0),('1485',E0+3.05,.6)]
if ver=='bodygym': EV+=[('2568',E0+3.1,.8)]
cmd=['ffmpeg','-v','error','-y','-i','../build/voz.wav']; fil=''; lab=[]
for i,e in enumerate(EV):
    f,t,v=e[0],e[1],e[2]; win=e[3] if len(e)>3 else None; ex=e[4] if len(e)>4 else None
    a,b=(win if win else (0,None)); p=pico(f+'.mp3',a,b) if f!='2535' else a
    start=t-(p-a)  # quando o trecho começa no vídeo
    trim_a=a+max(0,-start); start=max(0,start)
    cmd+=['-i',D+f+'.mp3']
    tr=f"atrim={trim_a:.3f}"+(f":{b:.3f}" if b else '')
    fil+=f"[{i+1}:a]{tr},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,{ex+',' if ex else ''}volume={v*0.55:.3f},adelay={int(start*1000)}|{int(start*1000)}[s{i}];"
    lab.append(f'[s{i}]')
dur=T['total']/30
fil+=f"[0:a]volume=1.0[v];[v]{''.join(lab)}amix=inputs={len(lab)+1}:normalize=0:duration=first,atrim=0:{dur:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[o]"
cmd+=['-filter_complex',fil,'-map','[o]','-ar','48000','-c:a','pcm_s16le',f'../build/audio-{ver}.wav']
subprocess.run(cmd,check=True); print('ok',len(EV),'sons')
