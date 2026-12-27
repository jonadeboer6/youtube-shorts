"""python geluid_beer.py tijden.json stem.wav uit.wav"""
from geluid_lib import *
a=lambda l:L[l]['a']
def stap(t,d,ps=3.2,v=.16,p=0):[add(F,t+j/ps,plof(),v*(.8+.4*g.random()),p+.15*(-1)**j) for j in range(int(d*ps))]
def grom(t,d=.8,v=.16,f0=88,p=0):
    u=tt(d);f=f0*(1+.25*np.sin(np.pi*u/d)+.04*np.sin(2*np.pi*23*u));ph=np.cumsum(f)/sr;y=sum(np.sin(2*np.pi*k*ph)/k**.8 for k in range(1,14))*(1+.5*np.sin(2*np.pi*27*u))+.5*nz(d);add(F,t,filt(y,lo=90,hi=1300)*np.sin(np.pi*u/d)**.7,v*.45,p)
def snurk(t,v=.10):u=tt(.95);f=52+12*np.sin(np.pi*u/.95);ph=np.cumsum(f)/sr;add(F,t,filt(np.sign(np.sin(2*np.pi*ph))*np.exp(-6*(ph%1))+.35*nz(.95),lo=90,hi=950)*np.sin(np.pi*u/.95)**1.5,v)
def slok(t,n=4,v=.16):[add(F,t+j*.24,pop()[::-1]*1.0,v) for j in range(n)]
def toeter(t,d=1.3,v=.10):u=tt(d);add(F,t,filt(sum(np.sin(2*np.pi*98*k*u)/k for k in range(1,9)),hi=900)*np.minimum(1,np.minimum(u/.1,(d-u)/.3)),v)
bc=at('hook','because');be=at('hook','bear');me=at('vondst','meet');ta=at('vondst','take')-.7;fe=at('melk','feed');sl=at('melk','sleeps')-.3;so=at('groot','soon');dr=at('groot','drinking');ri=at('groot','riding');th=at('schip','there');no=at('schip','no');sd=at('uitleg','soldiers');dog=at('uitleg',"it's");cw=at('uitleg','coworker');ls=at('leger','soldier');pr=at('leger','private');nu=at('leger','number');ss=at('strijd','soldiers');ju=at('strijd','just');ba=at('logo','badge');ol=at('zoo','some');cp=at('eind','corporal');im=at('eind','imagine')
muziek([(0,'mijn'),(bc-.05,'stil'),(be-.05,'blij'),(a('vondst'),'speel'),(a('groot'),'speel'),(so,'jacht'),(dr,'blij'),(a('schip'),'speel'),(th,'stil'),(a('wait')-.1,'stil'),(a('uitleg'),'speel'),(a('leger'),'blij'),(a('strijd'),'jacht'),(a('logo'),'blij'),(a('zoo'),'speel'),(a('eind'),'speel'),(cp-.1,'blij')])
add(F,.02,boom(),.4);stap(.3,bc-.5,1.6,.2);add(F,be-.05,plof(),.6);grom(be+.1,.9,.2);add(F,be+.2,cheer(1.4),.05)
stap(a('vondst'),me-a('vondst'),2.6,.14);add(F,me-.1,pop(),.25);grom(me+.5,.3,.10,260,.3);grom(me+1.0,.25,.08,300,.3);[add(F,ta+.1+j*.14,ding(84+[0,4,7,12][j]),.08) for j in range(4)];grom(ta+.8,.3,.08,250)
add(F,a('melk')+.75,plof(),.4);slok(fe,5);[snurk(sl+.2+j*1.15,.11) for j in range(max(1,int((a('groot')-sl)/1.15)))]
[(add(F,a('groot')+.01+j*.3125,pop(),.22+.05*j),add(F,a('groot')+j*.3125,plof(),.2+.12*j)) for j in range(4)];grom(a('groot')+.95,.5,.16)
stap(so,dr-so,5,.2);[add(F,so+.2+j*.4,klets(),.14,.3*(-1)**j) for j in range(max(1,int((dr-so-.2)/.4)))];grom(so+.3,.6,.13);add(F,so+.3,cheer(1.3),.06)
add(F,dr,clank(),.10);slok(dr+.12,4);add(F,ri-.1,motor(a('schip')-ri),.12);add(F,ri+.25,toeter.__globals__['clank'](),.05)
toeter(a('schip')+.1);stap(a('schip'),th-a('schip'),2.2,.17);add(F,no-.25,whoosh(.3),.12);add(F,no,plof(),.75);add(F,no,clank(),.2);grom(no+.6,.4,.10,170,.3)
[add(F,a('wait')+j*.17,tik(),.12,.3) for j in range(8)];add(F,a('wait')+.1,ding(79),.10)
add(F,a('uitleg')+.1,plof(),.3);add(F,sd-.2,ding(88),.10);add(F,sd-.1,ding(95),.08)
def blaf(t,v=.15,f0=300):u=tt(.17);f=f0*(1.35-1.6*u);ph=np.cumsum(f)/sr;add(F,t,filt(sum(np.sin(2*np.pi*k*ph)/k for k in range(1,9))+.5*nz(.17),lo=400,hi=2100)*np.sin(np.pi*u/.17)**.6,v,.2)
add(F,dog,pop(),.25);blaf(dog+.25);blaf(cw+.5);blaf(cw+.72);add(F,cw-.15,plof(),.4)
add(F,ls-.15,plof(),.5);add(F,ls-.1,ding(84),.1);grom(ls+.2,.5,.14);add(F,pr,filt(nz(.3),lo=1800,hi=8000)*np.exp(-9*tt(.3)),.12);add(F,pr+.05,whoosh(.35),.08);add(F,nu-.05,klets(),.35);add(F,nu-.05,plof(),.7)
[add(F,a('strijd')+.15+j*.62+.2*g.random(),boom(),.32,.5*(-1)**j) for j in range(int((a('logo')-a('strijd'))/.62))];stap(ss,a('logo')-ss,2.6,.26);grom(ss+.4,.5,.12);[add(F,ss+.3+j*.77,clank(),.07) for j in range(int((a('logo')-ss)/.77))];stap(ju,a('logo')-ju,4,.12,-.3)
add(F,a('logo')+.05,cheer(1.8),.12);add(F,ba-.2,plof(),.7);[add(F,ba-.1+j*.1,ding(79+[0,4,7,12][j]),.10) for j in range(4)];grom(ba+.6,.7,.13)
[add(F,a('zoo')+.3+j*.5,fluit(.13,2600,3300),.02,.4*(-1)**j) for j in range(5)];grom(ol+.5,.6,.13);add(F,ol+.1,cheer(1.8),.07);stap(ol,1.2,5,.12)
stap(a('eind'),.8,2.4,.14);add(F,cp-.1,klets(),.2);add(F,cp,cheer(1.6),.12);[add(F,cp+j*.1,ding(79+[0,5,9,12][j]),.09) for j in range(4)];grom(im+.35,.8,.2);[add(F,im+.5+j*.52,plof(),.35) for j in range(4)];add(F,im+.9,gil(.9,3),.035)
klaar()
