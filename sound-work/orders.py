# Cuts the officer's order call-outs, attack lines and result lines out of the three recordings.
import json,glob,subprocess,numpy as np,wave,os
exec(open('mix2.py').read().split('off=load')[0])
D=json.load(open(sorted(glob.glob('/tmp/claude-tool-results/*/toolu_01PG5tpHB9ExvXDoEQ2n1crD*.txt'))[0])); assert D['all_completed']
U={l['generation_id']:l['download_url'] for l in D['generation_links']}
sets={'XX5Qv8fL8xU0OrxdxPKa':('orders1',['ordered_'+k for k in 'inf gren snip sf off apc tank drone heli fjet bomb msl'.split()]),
'9ESnam8fOzi5LRJf9NaU':('orders2',['ordered_'+k for k in 'barracks hangar motorpool hq depot synth radio flak silo fuel'.split()]),
'1JxLaTSi1wtUVshw6D14':('attackA',['officer_commence','officer_victory','officer_failed']),
'KjD875pL6XFVKD4X93ku':('attackB',['B_commence','B_victory','B_failed'])}
os.makedirs('out2',exist_ok=True)
for g,(f,names) in sets.items():
    p=f'full/{f}.mp3'
    if not os.path.exists(p): subprocess.run(['curl','-sSfL','-o',p,U[g]],check=True)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(R),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    H=int(.01*R); e=np.array([rms(x[i*H:(i+1)*H]) for i in range(len(x)//H)]); th=max(.004,e.max()*.02)
    act=np.where(e>=th)[0]; gaps=sorted([(q-p_,p_) for p_,q in zip(act,act[1:]) if q-p_>5],reverse=True); n=len(names)
    print(f,round(len(x)/R,1),'s; shortest line gap',gaps[n-2][0]*10,'ms, next',gaps[n-1][0]*10 if len(gaps)>=n else 0)
    m=[m for m in D['media'] if m['generation_id']==g][0]; ws=[(w['text'],round(w['start'],2)) for w in (m.get('words') or []) if w.get('type')=='word']; print(ws[:60])
    cuts=[0]+[a+l//2 for l,a in sorted(gaps[:n-1],key=lambda z:z[1])]+[len(e)]
    for k,nm in enumerate(names):
        s,t=cuts[k],cuts[k+1]; a=np.where(e[s:t]>=th)[0]; c=x[(s+max(0,a[0]-4))*H:min(t,s+a[-1]+12)*H].copy(); r=int(.01*R); c[:r]*=np.linspace(0,1,r); c[-r:]*=np.linspace(1,0,r)
        y=c*db(-17)/rms(c[np.abs(c)>.02]); y=.85*np.tanh(y/.85)
        w=wave.open('/tmp/x.wav','wb'); w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
        subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/x.wav','-b:a','96k',f'out2/{nm}.mp3'],check=True); print('  ',nm,round(len(y)/R,2))
