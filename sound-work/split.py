import json,glob,re,subprocess,numpy as np,wave,os
exec(open('mix2.py').read().split('off=load')[0])
F=glob.glob('/tmp/claude-tool-results/*/toolu_01PjQEQuMA6n3mfK6ZqpLRk4*.txt')[0]
D=json.load(open(F)); assert D['all_completed']
order={'HH5KriqXqotUuhAYv1uZ':'vashenko','jgsQkvNPPz1zXVsaVWC7':'adeyemi','PNCgg6pBmRNQ7nGeCebd':'kaur','8gguyL4c2QPCaxREvEyD':'lindqvist','pF8PvpTn6tXJs1vwehYT':'moreau','U6ghk0e9p93vDvb8qLeI':'ishikawa','b4xQYuFlBDza240Z7kN1':'brandt','JzGWVYmJ4872lC1JjRps':'okafor','BbbrcftH2oWJOrqPjBO2':'officer'}
off_n=['quiet','lost_ground','held','took_ground','attack_failed','strike_done','units_ready','expedition_back','treasury_empty','contamination','region_dead','officer_taken','while_away','halfway','season_over']
links={l['generation_id']:l for l in D['generation_links']}; M={m['generation_id']:m for m in D['media']}
man={};rep=[]
def save(name,y,br='96k'):
    y=np.clip(y,-1,1); w=wave.open('/tmp/x.wav','wb'); w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/x.wav','-b:a',br,name],check=True)
def filt(x,af):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af',af,'-ar',str(R),'-ac','1','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).astype(float)
clips={}
for g,who in order.items():
    p=f'full/{who}.mp3'
    if not os.path.exists(p): subprocess.run(['curl','-sSfL','-o',p,links[g]['download_url']],check=True)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(R),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    lines=[[]];tag=False
    P=[re.sub(r'\[[^]]*\]','',q).strip() for q in M[g]['prompt'].split('[long pause]')]; n=15 if who=='officer' else 9
    for w in M[g].get('words') or []:
        t=w['text']
        if w.get('type')!='word': continue
        if t.startswith('['):
            tag=True
            if t=='[long': lines.append([])
        if not tag: lines[-1].append(w)
        if t.endswith(']'): tag=False
    H=int(.01*R); e=np.array([rms(x[i*H:(i+1)*H]) for i in range(len(x)//H)]); th=max(.004,e.max()*.02)
    # n-1 longest silences
    act=np.where(e>=th)[0]; gaps=sorted([(q-p,p) for p,q in zip(act,act[1:]) if q-p>8],reverse=True)
    top=sorted(gaps[:n-1],key=lambda z:z[1]); cuts=[0]+[p+l//2 for l,p in top]
    print(who,'shortest line gap',gaps[n-2][0]*10,'ms; longest inside a line',(gaps[n-1][0]*10 if len(gaps)>=n else 0))
    ln=[l for l in lines if l]
    if ln:
        for k,l in enumerate(ln[1:],1):
            t=l[0]['start']*100
            if not (cuts[k]-25<=t): print('  MISMATCH',k,cuts[k],t,l[0]['text'])
            if ln[k-1][-1]['start']*100>cuts[k]: print('  MISMATCH end',k)
    else: print('  no timings')
    cuts.append(len(e))
    for k in range(n):
        s,f=cuts[k],cuts[k+1]; act=np.where(e[s:f]>=th)[0]; s2=s+max(0,act[0]-4); f2=min(f,s+act[-1]+12)
        c=x[s2*H:f2*H].copy(); r=int(.01*R); c[:r]*=np.linspace(0,1,r); c[-r:]*=np.linspace(1,0,r)
        txt=P[k]
        nm=who+'_'+(off_n[k] if who=='officer' else ['took','held','lost'][k//3]+str(k%3+1))
        clips[nm]=(c,txt)
def radio(c):
    v=filt(np.concatenate([c,np.zeros(100)]),'highpass=f=400,lowpass=f=2900,acompressor=threshold=0.08:ratio=5:attack=5:release=80:makeup=2,volume=6dB,asoftclip=type=tanh')
    v*=db(-17)/rms(v[np.abs(v)>.03]) ; pk=abs(v).max()
    if pk>.8: v=.8*np.tanh(v/.8)
    return v
load=lambda i,af: radio(clips[i][0])
rev=[];gap=np.zeros(int(.3*R))
for nm,(c,txt) in clips.items():
    if nm.startswith('officer'):
        y=c*db(-17)/rms(c[np.abs(c)>.02]); y=.85*np.tanh(y/.85); y=np.concatenate([y,np.zeros(int(.8*R))])
    else: y=.89*np.tanh(one(nm,-20,7)/.89)
    z=y[:-int(.6*R)]; save(f'out/{nm}.mp3',z); man[nm]={'text':txt,'seconds':round(len(z)/R,2)}; rev+= [y,gap]
save('Dead Ground All Voice Lines.mp3',np.concatenate(rev),'112k')
json.dump(man,open('out/lines.json','w'),indent=1)
print(len(man))
for k,v in man.items(): print(k,v['seconds'],v['text'], round(len(v['text'])/v['seconds'],1))
print(sum(len(r) for r in rev)/R)
