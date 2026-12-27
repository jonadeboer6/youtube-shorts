"""Gedeeld geluid voor de verhalen: eigen, berekende muziek en effecten. Gebruik: from geluid_lib import *; muziek([(0,'speel'),...]); add(F,t,...); klaar()"""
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
mel=[76,None,74,72,None,72,74,None,76,None,79,76,None,74,None,None]
def muziek(secs):
    """secs: (starttijd, speel|stil|mijn|jacht|blij)"""
    b=0;i=0
    while b<D:
        sec=[n for t,n in secs if b>=t-.1][-1]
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
def knal_():u=tt(2.6);y=1.3*np.sin(2*np.pi*(34*u+12*(1-np.exp(-8*u))))*np.exp(-2.1*u)+.9*filt(nz(2.6),hi=700)*np.exp(-2.6*u);y[:int(.12*sr)]+=.8*filt(nz(.12),lo=600,hi=6000)*np.exp(-30*tt(.12));return np.tanh(y*1.6)
def plof():u=tt(.4);return np.sin(2*np.pi*(62*u+5*(1-np.exp(-30*u))))*np.exp(-13*u)+.7*filt(nz(.4),lo=150,hi=1500)*np.exp(-20*u)
def klets():u=tt(.35);return filt(nz(.35),lo=300,hi=3200)*np.exp(-16*u)+.5*np.sin(2*np.pi*(170*u-140*u*u))*np.exp(-14*u)
def gil(d=1.4,n=12):
    u=tt(d);y=0
    for _ in range(n):
        f=330+330*g.random();p=np.cumsum(f*(1+.25*np.sin(np.pi*u/d)+.03*np.sin(2*np.pi*(5+2*g.random())*u)))/sr;s=sum(np.sin(2*np.pi*k*p)/k for k in range(1,7));y=y+sosfilt(butter(2,[900+300*g.random(),2300],'band',fs=sr,output='sos'),s)*np.minimum(1,u/(.05+.2*g.random()))
    return y/n*2*np.exp(-np.maximum(0,u-.7)*3)
def meeuw(d=.5):u=tt(d);f=1150+500*np.sin(np.pi*u/d)-300*u;p=np.cumsum(f)/sr;return filt(sum(np.sin(2*np.pi*k*p)/k for k in range(1,5)),lo=700,hi=5000)*np.sin(np.pi*u/d)**.7*(1+.4*np.sin(2*np.pi*31*u))/1.6
def tik():return filt(nz(.03),lo=2500)*np.exp(-150*tt(.03))
def fluit(d=1,f0=1900,f1=700):u=tt(d);f=f0+(f1-f0)*u/d;return np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*u/d)**.4
def galm(B,mix=.16):
    n=int(1.1*sr);ir=g.normal(size=(n,2))*np.exp(-5.5*np.arange(n)/sr)[:,None];ir/=np.sqrt((ir**2).sum(0));m=len(B)+n;return B+mix*np.stack([np.fft.irfft(np.fft.rfft(filt(B[:,c],lo=200),m)*np.fft.rfft(ir[:,c],m),m)[:len(B)] for c in(0,1)],1)
def klaar():
    global M,F
    M=galm(M);F=galm(F,.12);v=np.zeros(N);v[:min(N,len(st))]=st[:N];v=filt(v,lo=75);v=v+.22*filt(v,lo=2800);r=np.sqrt(sosfilt(butter(1,5,'low',fs=sr,output='sos'),v**2).clip(0));r/=np.percentile(r,95)
    v=v/np.sqrt(np.mean(v[abs(v)>.01]**2))*.16;v=np.tanh(v*1.5)/1.5
    gm=1-.5*np.clip(r*1.6,0,1);gf=1-.35*np.clip(r*1.6,0,1)
    M=M*.55*gm[:,None];F=F*.8*gf[:,None];out=v[:,None]+M+F;fade=np.minimum(1,(N-np.arange(N))/(.12*sr));out=np.tanh(out*1.1)*fade[:,None]
    dB=lambda x:20*np.log10(np.sqrt(np.mean(x**2)));sp=r>.3;print('stem %.1f muziek %.1f effecten %.1f dB (tijdens spraak)'%(dB(v[sp]),dB(M[sp]),dB(F[sp])))
    sf.write(sys.argv[3],out*.9,sr)
