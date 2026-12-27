"""python geluid_meer.py tijden.json stem.wav uit.wav - eigen, berekende muziek (speels -> spannend -> warm) + effecten, onder de stem weggedrukt"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
T=json.load(open(sys.argv[1]));sr=48000;st,s0=sf.read(sys.argv[2]);st=resample_poly(st,sr,s0);D=T['dur'];N=int(D*sr);g=np.random.default_rng(4)
M=np.zeros((N,2));F=np.zeros((N,2))
def at(l,w,d=0): return next(x['a'] for x in T['words'] if x['l']==l and x['w'].lower().startswith(w))+d
L={x['id']:x for x in T['lines']}
def add(B,t,a,v=1,p=0):
    i=int(t*sr)
    if i<0:a=a[-i:];i=0
    a=a[:max(0,N-i)];B[i:i+len(a),0]+=a*v*np.sqrt((1-p)/2)*1.2;B[i:i+len(a),1]+=a*v*np.sqrt((1+p)/2)*1.2
tt=lambda d:np.arange(int(d*sr))/sr
def filt(x,lo=None,hi=None):
    if lo:x=sosfilt(butter(2,lo,'high',fs=sr,output='sos'),x)
    if hi:x=sosfilt(butter(2,hi,'low',fs=sr,output='sos'),x)
    return x
nz=lambda d:g.normal(size=int(d*sr))
def env(u,a,d):return np.minimum(1,u/a)*np.exp(-np.maximum(0,u-a)*d)
def pluck(m,d=.5):
    f=440*2**((m-69)/12);u=tt(d);return sum(np.sin(2*np.pi*f*k*u*(1+.0003*k*k))*np.exp(-(5+2.5*k)*u)/k**1.4 for k in range(1,8))*np.minimum(1,u/.002)
def marimba(m,d=.6):
    f=440*2**((m-69)/12);u=tt(d);return (np.sin(2*np.pi*f*u)*np.exp(-6*u)+.35*np.sin(2*np.pi*3.93*f*u)*np.exp(-18*u)+.1*np.sin(2*np.pi*9.5*f*u)*np.exp(-40*u))*np.minimum(1,u/.002)
def pizz(m,d=.35):
    f=440*2**((m-69)/12);u=tt(d);return filt(sum(np.sin(2*np.pi*f*k*u)/k for k in range(1,10))*np.exp(-11*u),hi=2600)
def strings(ms,d,bright=1500):
    u=tt(d);y=0
    for m in ms:
        f=440*2**((m-69)/12)
        for dt in(-.07,0,.08):y=y+sum(np.sin(2*np.pi*f*2**(dt/12)*k*u+.02*k*np.sin(2*np.pi*5.2*u)+g.random()*6)/k for k in range(1,9))
    e=np.minimum(1,np.minimum(u/.35,(d-u)/.4));return filt(y*e,hi=bright)/len(ms)/3
def kick():u=tt(.3);return np.sin(2*np.pi*(48*u+7*(1-np.exp(-30*u))))*np.exp(-11*u)
def shaker():u=tt(.07);return filt(nz(.07),lo=5000)*np.exp(-50*u)
def clap():u=tt(.18);return filt(nz(.18),lo=900,hi=5000)*np.exp(-26*u)
# ---- muziek: blokjes van 1 maat (4/4)
bpm=112;bt=60/bpm
A=[(57,[57,60,64]),(53,[57,60,65]),(48,[55,60,64]),(55,[55,59,62])]   # Am F C G
C=[(48,[55,60,64]),(55,[55,59,62]),(57,[57,60,64]),(53,[57,60,65])]
tplug=at('plug','pulled');tmine=L['mine']['a'];tpoke=at('mine','poked');tevery=at('miners','every');tend=L['end']['a'];twait=L['wait']['a'];b=0;i=0
mel=[76,None,74,72,None,72,74,None,76,None,79,76,None,74,None,None]
while b<D:
    sec='speel' if b<twait-.3 else 'stil' if b<tmine-.1 else 'mijn' if b<tplug-.1 else 'jacht' if b<tevery-.1 else 'blij'
    k=i//4;q=i%4;root,ch=(C if sec=='blij' else A)[k%4]
    if sec!='stil':
        for h in(0,1):
            t=b+h*bt/2;n=(i%8)*2+h
            if sec in('speel','blij'):
                add(M,t,pizz(ch[(n)%3]+12),.10,.35*(-1)**n)
                m=mel[(n+ (8 if k%4>1 else 0))%16]
                if m and(k%4 in(1,3) or sec=='blij'):add(M,t,marimba(m+(0 if ch[0]!=55 else -2)),.17,-.25)
                add(M,t,shaker(),.05+.03*h,.4)
            elif sec=='mijn':
                add(M,t,marimba(ch[[0,1,2,1][n%4]]+12),.12,.4*(-1)**n)
            else:
                for z in(0,1):add(M,t+z*bt/4,pizz(ch[(n*2+z)%3]+(12 if n%4 else 24)),.13,.35*(-1)**z)
                add(M,t,shaker(),.08,.4)
        if q==0:
            add(M,b,strings(ch if sec!='jacht' else[root-12]+ch,bt*4+.3,{'speel':900,'mijn':700,'jacht':1900,'blij':1500}[sec]),{'speel':.10,'mijn':.13,'jacht':.24,'blij':.17}[sec])
        if q in(0,2) or sec=='jacht':add(M,b,pluck(root-12-(12 if root>54 else 0),.7),.26,0);add(M,b,kick(),.28 if sec!='mijn' else .12)
        if q in(1,3) and sec in('speel','jacht','blij'):add(M,b,clap(),.07,.1)
    b+=bt;i+=1
for m,p in((72,-.3),(76,0),(79,.3),(84,.1)):add(M,D-.95+(m-72)*.012,marimba(m,1.1),.2,p)
def duck(t,d,v):  # muziek even weg
    i,j=int(t*sr),int((t+d)*sr);M[i:j]*=v
duck(at('stuck','stuck'),.55,.15)
# ---- effecten
def whoosh(d=.6,lo=300,hi=3500):
    u=tt(d);x=nz(d);return (filt(x,lo=lo,hi=hi*.4)*(1-u/d)+filt(x,lo=lo*2,hi=hi)*(u/d))*np.sin(np.pi*u/d)**2
def splash(d=1.1,v=1):
    u=tt(d);y=filt(nz(d),lo=350,hi=5200)*np.minimum(1,u/.03)*np.exp(-4.2*u)+.6*filt(nz(d),hi=420)*np.exp(-7*u)
    for _ in range(9):
        a=int((.1+.7*g.random()*d)*sr*.9);f=500+900*g.random();w=tt(.07);z=.25*np.sin(2*np.pi*(f*w+3500*w*w))*np.exp(-38*w)
        y[a:a+len(z)]+=z[:max(0,len(y)-a)]
    return y*v
def boom():u=tt(1.5);return np.sin(2*np.pi*(38*u+9*(1-np.exp(-9*u))))*np.exp(-3*u)+.35*filt(nz(1.5),hi=240)*np.exp(-5*u)
def clank():u=tt(.9);return sum(a*np.sin(2*np.pi*f*u)*np.exp(-c*u) for f,a,c in((311,.7,6),(743,1,8),(1190,.7,11),(1893,.5,15),(2710,.35,22)))+filt(nz(.9),lo=2500)*np.exp(-60*u)*.6
def creak(d=1.2,f0=95):
    u=tt(d);f=f0*(1+.5*np.sin(2*np.pi*.7*u)+.25*u);ph=np.cumsum(f)/sr;y=np.sign(np.sin(2*np.pi*ph))*np.exp(-12*(ph%1));return sosfilt(butter(2,[380,1900],'band',fs=sr,output='sos'),y)*np.sin(np.pi*u/d)**.6
def pop():u=tt(.16);return np.sin(2*np.pi*(280*u+2600*u*u))*np.exp(-20*u)
def motor(d):
    u=tt(d);f=70+75*np.minimum(1,u/.6);ph=np.cumsum(f)/sr;return filt(np.sign(np.sin(2*np.pi*ph))*np.exp(-5*(ph%1))+.2*nz(d),lo=80,hi=1500)*np.minimum(1,u/.1)*np.exp(-np.maximum(0,u-.7)*3)
def drill(d):u=tt(d);return filt(np.sin(2*np.pi*62*u)*(1+.5*np.sign(np.sin(2*np.pi*31*u)))+.5*nz(d),lo=60,hi=1300)*np.minimum(1,np.minimum(u/.15,(d-u)/.1))
def rush(d,lo=120,hi=1500):
    u=tt(d);x=filt(nz(d),lo=lo,hi=hi);return x*(1+.3*np.sin(2*np.pi*.9*u)+.2*np.sin(2*np.pi*2.3*u))*np.minimum(1,np.minimum(u/.4,(d-u)/.3))
def ding(m=88):u=tt(.8);f=440*2**((m-69)/12);return (np.sin(2*np.pi*f*u)+.4*np.sin(2*np.pi*2.76*f*u)*np.exp(-6*u))*np.exp(-6*u)
def cheer(d=2.3):
    u=tt(d);y=0
    for _ in range(26):
        f=170+260*g.random();p=np.cumsum(f*(1+.10*np.sin(2*np.pi*(2+2*g.random())*u+6*g.random())+.15*np.minimum(1,u*2)))/sr;s=sum(np.sin(2*np.pi*k*p)/k for k in range(1,8));y=y+sosfilt(butter(2,[650+300*g.random(),1500+500*g.random()],'band',fs=sr,output='sos'),s)*np.minimum(1,u/(.08+.25*g.random()))
    return (y/9+.12*filt(nz(d),lo=700,hi=3500))*np.exp(-np.maximum(0,u-1)*1.6)
def rec(t0,d,x,v):add(F,t0,x,v)
add(F,.02,pop(),.35,-.4);add(F,.05,clank(),.10,.4);add(F,.75,ding(84),.12)
tp=at('hook1','made');add(F,tp-.35,whoosh(.5),.35);add(F,tp,boom(),.55);add(F,tp,rush(1.95,90,1300),.17)
add(F,L['setting']['a']-.2,whoosh(.5),.16);add(F,L['shallow']['a'],splash(.8),.09,.3);add(F,at('shallow','what')-.3,whoosh(.55),.14)
add(F,L['stuck']['a'],drill(at('stuck','stuck')-L['stuck']['a']),.22);add(F,at('stuck','stuck'),clank(),.5);add(F,at('stuck','stuck'),boom(),.3)
tl=at('stuck','and');add(F,tl,creak(1.6,80),.55);add(F,tl+.5,splash(),.22,.3);add(F,L['leave']['a']+.3,creak(1.4,70),.22,-.3)
tv=at('leave','leave')-.2;add(F,tv,motor(1.0),.36);add(F,tv,splash(.8),.24)
ts=at('sink','tower')-.3;add(F,L['sink']['a']+.5,creak(1.5,75),.22,.3);add(F,ts,creak(1.9,60),.4,.2)
for j in range(6):add(F,ts+.2+j*.32,splash(1),.16+.05*g.random(),.4*(-1)**j)
for j in range(5):add(F,ts+2.05+j*.09,pop(),.2-.03*j,.2)
u=tt(.2)
for j in range(6):add(F,L['wait']['a']-.05+j*.17,filt(nz(.03),lo=3800)*np.exp(-150*tt(.03)),.1,.3)   # krekel/stilte
add(F,at('wait','where')-.1,ding(79),.10)
add(F,tmine+.2,whoosh(1.9,120,1500),.3);add(F,tmine+.4,drill(tpoke-tmine-.4),.13);add(F,tpoke,clank(),.35);add(F,tpoke,boom(),.5);add(F,tpoke+.05,rush(L['tea']['a']-tpoke-.05,300,4200),.12)
tt0=at('tea','sugar')-.55;add(F,tt0+.28,pop(),.4);add(F,tt0+.3,splash(.5),.14)
for j in range(12):add(F,tt0+.5+j*.1,pop(),.07*g.random()+.02,g.random()-.5)
lw=L['wider'];add(F,lw['a'],rush(tplug-lw['a']-.0,200,3200)*np.linspace(.6,1.2,int((tplug-lw['a'])*sr)),.10)
W=[x['a'] for x in T['words'] if x['l']=='wider' and x['w'].lower().startswith('wider')]
for j,t in enumerate(W):add(F,t,boom(),.35+.1*j);add(F,t,filt(nz(.7),hi=900)*np.exp(-6*tt(.7)),.3+.08*j)
add(F,tplug-.9,creak(.9,120),.2);add(F,tplug,pop(),1.0);add(F,tplug+.03,pop(),.5);add(F,tplug,boom(),.6);add(F,tplug+.1,rush(L['canal']['a']-tplug-.1,80,1100),.26)
tb=at('swallow','then');add(F,tb-.3,whoosh(.5),.25)
for j in range(5):add(F,tb+.3+j*.22,splash(.8),.14,.5*(-1)**j)
t2=[x['a'] for x in T['words'] if x['l']=='swallow' and x['w'].lower().startswith('then')][1];add(F,t2-.2,whoosh(.45),.22)
for j in range(6):add(F,t2+.5+j*.1,splash(.7),.15,.6*g.random()-.3)
tc=at('canal','starts');add(F,tc-.25,whoosh(.6),.25);add(F,tc-.1,rush(L['miners']['a']-tc,150,2400),.12)
for j,d in enumerate((-.1,.25,.65,1.05)):add(F,at('canal','dragging')+d,pop(),.3,.5-.3*j)
add(F,L['miners']['a'],rush(tevery-L['miners']['a'],150,2600),.12)
for j in range(22):add(F,L['miners']['a']+j*.088,filt(nz(.05),lo=200,hi=1400)*np.exp(-60*tt(.05)),.16,g.random()-.5)
add(F,tevery-.05,cheer(),.15)
n=at('pop','popped')-.1
for j,d in enumerate((0,.22,.4,.58,.76,.94,1.1,1.24,1.38)):add(F,n+d,pop(),.45,(-.5+j/8));add(F,n+d,splash(.7),.13,(-.5+j/8));(n+d+1.12<tend) and add(F,n+d+1.12,splash(.7),.11,.4*(-1)**j)
add(F,tend-.15,whoosh(.6),.12);add(F,at('end','but')-.3,whoosh(.7),.12);add(F,at('end','deepest'),ding(88),.13)
# ---- galm, wegdrukken en mix
def galm(B,mix=.16):
    n=int(1.1*sr);ir=g.normal(size=(n,2))*np.exp(-5.5*np.arange(n)/sr)[:,None];ir/=np.sqrt((ir**2).sum(0));m=len(B)+n;return B+mix*np.stack([np.fft.irfft(np.fft.rfft(filt(B[:,c],lo=200),m)*np.fft.rfft(ir[:,c],m),m)[:len(B)] for c in(0,1)],1)
M=galm(M);F=galm(F,.12);v=np.zeros(N);v[:min(N,len(st))]=st[:N];v=filt(v,lo=75);v=v+.22*filt(v,lo=2800);r=np.sqrt(sosfilt(butter(1,5,'low',fs=sr,output='sos'),v**2).clip(0));r/=np.percentile(r,95)
v=v/np.sqrt(np.mean(v[abs(v)>.01]**2))*.16;v=np.tanh(v*1.5)/1.5
gm=1-.5*np.clip(r*1.6,0,1);gf=1-.35*np.clip(r*1.6,0,1)
M*=.55*gm[:,None];F*=.8*gf[:,None];out=v[:,None]+M+F;fade=np.minimum(1,(N-np.arange(N))/(.12*sr));out=np.tanh(out*1.1)*fade[:,None]
dB=lambda x:20*np.log10(np.sqrt(np.mean(x**2)));sp=r>.3;print('stem %.1f muziek %.1f effecten %.1f dB (tijdens spraak)'%(dB(v[sp]),dB(M[sp]),dB(F[sp])))
sf.write(sys.argv[3],out*.9,sr)
