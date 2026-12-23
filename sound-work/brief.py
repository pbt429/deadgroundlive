# Cuts the officer's order call-outs, attack lines and result lines out of the three recordings.
import json,glob,subprocess,numpy as np,wave,os
exec(open('mix2.py').read().split('off=load')[0])
D=json.load(open(sorted(glob.glob('/tmp/claude-tool-results/*/%s*.txt'%__import__('sys').argv[1]))[0])); assert D['all_completed'],D['status_counts']
U={l['generation_id']:l['download_url'] for l in D['generation_links']}
T='spy sabotage disrupt rescue kidnap'.split()
IDS=['northern_reach', 'ashlands', 'gulf_corridor', 'andine_shelf', 'verdant_basin', 'southern_cone', 'atlantic_rim', 'iron_marches', 'boreal_watch', 'tessarine_plain', 'the_meridian', 'siberian_waste', 'anatolian_gate', 'sand_sea', 'maghreb_line', 'sahel_dust', 'equatorial_green', 'cape_reserve', 'steppe_khanate', 'han_basin', 'indus_delta', 'monsoon_arch', 'pacific_marches', 'southern_continent']
sets={'hzWShF7GbGLlDlyryxOU':('brief',['brief_'+k for k in 'open gained lost dead contam caught caughts takens msg msgs more rest quiet'.split()]),'IM7qL1sBhE435yTY0Zbj':('reg1',['region_'+k for k in IDS[:12]]),'NCl0YgnKypHO4YOe065G':('reg2',['region_'+k for k in IDS[12:]])}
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
