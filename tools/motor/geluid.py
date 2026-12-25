"""Eigen, berekende muziek en effecten. music: root (Hz), scale (halve tonen), bpm, wave, seed. events: [tijd, soort, sterkte]"""
import json,sys,wave,numpy as np
q=json.load(open(sys.argv[1]));m=q['music'];S=q['S'];sr=44100;L=sum(s['dur'] for s in S);n=int(L*sr)+sr;x=np.zeros(n);g=np.random.default_rng(m.get('seed',1))
def add(t,a,v=1):
    i=int(t*sr)
    if i<n:a=a[:n-i];x[i:i+len(a)]+=v*a
t=lambda d:np.arange(int(d*sr))/sr
def tone(f,d,w='sine',dec=6):
    u=t(d);p=2*np.pi*f*u;y={'sine':np.sin(p),'tri':2/np.pi*np.arcsin(np.sin(p)),'fm':np.sin(p+2.2*np.exp(-5*u)*np.sin(2*p)),'saw':sum(np.sin(p*k)/k for k in range(1,7))*.6}[w];return y*np.exp(-dec*u)*np.minimum(1,u/.004)
def noise(d,lo):
    a=g.normal(size=int(d*sr));k=np.ones(lo)/lo;a=np.convolve(a,k,'same');return a/abs(a).max()
def boom(v=1):u=t(1.6);return v*np.sin(2*np.pi*(36*u+11*(1-np.exp(-7*u))))*np.exp(-2.6*u)
def kick():u=t(.35);return np.sin(2*np.pi*(45*u+9*(1-np.exp(-28*u))))*np.exp(-9*u)
def whoosh():u=t(.9);return noise(.9,14)*np.exp(-((u-.4)/.17)**2)
R=m.get('root',110);sc=m.get('scale',[0,3,7,10,12]);bt=60/m.get('bpm',100);w=m.get('wave','fm');ch=m.get('chords',[0,-4,3,-2]);A=m.get('arp',.10)
b=0;i=0
while b<L:
    c=ch[(i//8)%len(ch)]
    if i%8==0:
        d=bt*8+.6;u=t(d);e=np.minimum(1,np.minimum(u/.5,np.maximum(0,d-u)/.6));pad=sum(np.sin(2*np.pi*R*2**((c+s)/12)*u*(1+j*.0007)+j)for j,s in enumerate((0,sc[1],sc[2],12)))*e;add(b,pad,.035)
    if A:add(b,tone(R*4*2**((c+sc[int(g.integers(len(sc)))])/12),.7,w),A)
    if m.get('kick',1) and i%2==0:add(b,kick(),.32)
    if m.get('hat',1) and i%2:add(b,noise(.06,2)*np.exp(-60*t(.06)),.05)
    b+=bt/2 if m.get('dubbel') else bt;i+=1
o=0
for s in S:
    if not s['intro']:
        add(max(0,o-.35),whoosh(),.3);add(o+.45,tone(R*8,.5,'sine',9)+.5*tone(R*12,.5,'sine',10),.16)
        if s['rank']==1:add(o+.45,boom(),.7)
    for e in s['ev']:
        k=e[1];v=e[2] if len(e)>2 else 1
        if k=='beat':add(o+e[0],kick(),.55*v)
        elif k=='boom':add(o+e[0],boom(),.7*v)
        elif k=='tik':add(o+e[0],tone(1500,.05,'sine',70),.12*v)
        elif k=='ruis':add(o+e[0],noise(1.6,30)*np.exp(-2.4*t(1.6)),.4*v)
        elif k=='zap':add(o+e[0],noise(.5,3)*np.exp(-9*t(.5)),.35*v)
        elif k=='toon':add(o+e[0],tone(*(e[3:5] if len(e)>4 else (880,.5)),'tri',3),.2*v)
    o+=s['dur']
x=x[:int(L*sr)];x*=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/(.05*sr));x=np.tanh(x*1.1)
with wave.open(sys.argv[2],'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes((x*30000).astype('<i2').tobytes())
