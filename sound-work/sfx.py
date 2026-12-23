import json,glob,subprocess,numpy as np,wave,os
from scipy.signal import butter,sosfilt
R=44100;rng=np.random.default_rng(11)
D=json.load(open(glob.glob('/tmp/claude-tool-results/*/toolu_01KjRD7Lcb4L9QvHHRpwFi4q*.txt')[0]))
ids=dict(zip("wCouTf80z5ot3u8ocWtl ZEz9Zxxj7xHAa4Q9LAda huJDija6axjoQSOjeiP0 bWkIjmKNrO7FpO0tTV2B e2Baw0hbAFP0dJESQeE4 odS4J2j3MRwhGVtEiyGn WkRyMHyMF5YNrm3lS1CX DUb4dNvKsPKqTPaToROZ ZxTwU7re8bPathhKbHWq unSXvhA4cuF7LyQHh3Qb JfKNWfttviJ5Ep4mCqtV GgiSMlvDw2TmUrdQLxDK tDyf0C3XwKQAYZ9IDewl 92gShIceshacDnBbpdxo".split(),"wind radio boots tanks raid air_campaign siege helicopter missile win loss attacked message labels".split()))
def dec(p):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(R),'-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2).astype(float)
rms=lambda x:np.sqrt(np.mean(x**2)); dB=lambda v:20*np.log10(v+1e-9); g=lambda d:10**(d/20)
S={}
for l in D['generation_links']:
    n=ids[l['generation_id']];p=f'sfx/{n}.mp3'
    if not os.path.exists(p): subprocess.run(['curl','-sSfL','-o',p,l['download_url']],check=True)
    S[n]=dec(p)
    x=S[n]; k=int(.25*R); print(n,round(len(x)/R,2),'peak',round(dB(abs(x).max()),1),'rms',round(dB(rms(x)),1),'env',[int(dB(rms(x[i:i+k]))) for i in range(0,len(x)-k//2,max(k,len(x)//14))])
def loud(x):  # loudest 400ms window
    k=int(.4*R); return max(rms(x[i:i+k]) for i in range(0,max(1,len(x)-k+1),k//4))
def fin(x,t,fo=.6):
    y=x*g(t)/loud(x); f=int(min(fo,len(y)/R/3)*R); y=y.copy(); y[-f:]*=np.linspace(1,0,f)[:,None]**1.5; y[:200]*=np.linspace(0,1,200)[:,None]
    return .89*np.tanh(y/.89)
out={}
n=max(len(S['boots']),len(S['tanks'])+int(.8*R)); a=np.zeros((n,2)); b=S['boots']*g(-19)/loud(S['boots']); c=S['tanks']*g(-18)/loud(S['tanks'])
a[:len(b)]+=b; t=int(.8*R); r=np.ones(len(c)); r[:int(1.2*R)]=np.linspace(0,1,int(1.2*R)); a[t:t+len(c)]+=c*r[:,None]
out['assault']=fin(a,-15)
for k in ['raid','air_campaign','siege','helicopter','missile']: out[k]=fin(S[k],-15,.8)
sg=S['siege']*g(-18)/loud(S['siege']); N=int(5.4*R); bb=np.zeros((N,2))
for at,sp,lv,pan in [(0,1,0,(1,.75)),(1.05,.9,-3,(.6,1)),(1.75,1.08,-5,(1,.6)),(2.75,.84,-1,(.8,1))]:
    ix=np.arange(0,len(sg)-1,sp); q=np.stack([np.interp(ix,np.arange(len(sg)),sg[:,c]) for c in (0,1)],1)*g(lv)*np.array(pan); i=int(at*R); q=q[:N-i]; bb[i:i+len(q)]+=q
out['siege']=fin(bb,-15,1)
kk=int(.3*R);print('siege env',[int(dB(rms(out['siege'][i:i+kk]))) for i in range(0,N-kk,kk)])
out['win']=fin(S['win'],-16);out['loss']=fin(S['loss'],-16);out['attacked']=fin(S['attacked'],-16,1);out['message']=fin(S['message'],-20,.1)
def geiger(rate,T=8):
    n=T*R;y=np.zeros((n+R,2)); 
    for t in np.cumsum(rng.exponential(1/rate,int(rate*T*2))):
        if t>=T: break
        L=int(.006*R);tt=np.arange(L)/R; f=rng.uniform(2300,3000)
        k=np.exp(-tt*900)*(np.sin(6.283*f*tt)+.5*rng.standard_normal(L)); pan=rng.uniform(.8,1); i=int(t*R)
        y[i:i+L]+=np.outer(k*rng.uniform(.55,1),[pan,1.8-pan])
    y[:R]+=y[n:]; return y[:n]*.32
for nm,r in [('geiger_low',2.5),('geiger_medium',10),('geiger_high',38)]: out[nm]=np.clip(geiger(r),-.9,.9)
w=S['wind'];rd=S['radio']; W=w*g(-29)/rms(w)
m=len(w)*2; mix=np.concatenate([w,w])*g(-28)/rms(w); rr=np.resize(rd,(m,2)); mix+=rr*g(-37)/rms(rd)
out['background_demo']=mix[:int(24*R)]
out['wind']=W;out['radio']=rd*g(-38)/rms(rd)
def save(p,y,br='128k'):
    w=wave.open('/tmp/s.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/s.wav','-b:a',br,p],check=True)
for k,y in out.items():
    if k!='background_demo': save(f'sfxout/{k}.mp3',y)
# labels: 13 longest silences
L=S['labels'];mo=L.mean(1);H=441;e=np.array([rms(mo[i*H:(i+1)*H]) for i in range(len(mo)//H)]);th=max(.004,e.max()*.02);act=np.where(e>=th)[0]
gp=sorted([(q-p,p) for p,q in zip(act,act[1:]) if q-p>8],reverse=True);print('label gaps',[x[0]*10 for x in gp[:16]])
cut=[0]+sorted(p+l//2 for l,p in gp[:13])+[len(e)]
seq=['assault','raid','air_campaign','siege','helicopter','missile','win','loss','attacked','message','geiger_low','geiger_medium','geiger_high','background_demo']
rev=[];z=lambda s:np.zeros((int(s*R),2))
for i,k in enumerate(seq):
    a_=act[(act>=cut[i])&(act<cut[i+1])]; c=L[max(0,a_[0]-3)*H:(a_[-1]+12)*H]; print(k,'label',round(len(c)/R,2),'sound',round(len(out[k])/R,2))
    y=out[k]
    if k.startswith('geiger'): y=y[:5*R]
    if k=='background_demo': y=y.copy(); f=2*R; y[:f]*=np.linspace(0,1,f)[:,None]; y[-f:]*=np.linspace(1,0,f)[:,None]
    rev+=[c*g(-18)/loud(c),z(.4),y,z(1.1)]
Y=np.concatenate(rev);save('Dead Ground Sound Effects.mp3',Y,'192k');print('total',len(Y)/R)
