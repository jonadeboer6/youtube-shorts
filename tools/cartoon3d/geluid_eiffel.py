"""python geluid_eiffel.py tijden.json stem.wav uit.wav"""
from geluid_lib import *
a=lambda l:L[l]['a']
def stap(t,d,ps=3.2,v=.16,p=0):[add(F,t+j/ps,plof(),v*(.8+.4*g.random()),p+.15*(-1)**j) for j in range(int(d*ps))]
def kassa(t,v=.12):add(F,t,clank(),v*.8);[add(F,t+.09+k*.07,ding(88+k*3),v) for k in range(3)]
def papier(t,v=.10):add(F,t,filt(nz(.22),lo=1800,hi=8000)*np.exp(-12*tt(.22)),v)
def tsjoek(t,d,v=.12,r=6):[add(F,t+j/r,filt(nz(.13),lo=250,hi=2600)*np.exp(-22*tt(.13)),v*(1.3 if j%4==0 else .8),.1) for j in range(int(d*r))]
def toeter(t,v=.07):
    u=tt(.8);add(F,t,sum(np.sin(2*np.pi*f*u) for f in(622,740,932))*np.minimum(1,np.minimum(u/.05,(.8-u)/.15)),v,.2)
def politie(t,d,v=.05):
    u=tt(d);f=1900+260*np.sign(np.sin(2*np.pi*11*u));add(F,t,np.sin(2*np.pi*np.cumsum(f)/sr)*np.minimum(1,np.minimum(u/.03,(d-u)/.06)),v,-.3)
so=at('hook','sold');an=at('hook','and');ro=at('krant','tower');co=at('krant','costs');re=at('krant','one');idee=at('idee','idea');inv=at('brief','invites');shh=at('geheim','shh');ton=at('geheim','tons');br=at('koper','bribe');too=at('koper','too');tr=at('weg','jumps');lie=at('uitleg','so');pi=at('uitleg','pill');bu=at('stil','but');bk=at('stil','buyer');go=at('weer','goes');ag=at('weer','again');po=at('eind','somebody');to=at('eind','tower');st=at('eind','still')
muziek([(0,'speel'),(so-.05,'blij'),(an-.1,'stil'),(a('krant'),'speel'),(a('idee'),'mijn'),(idee-.2,'stil'),(a('brief'),'speel'),(a('geheim'),'mijn'),(shh-.3,'stil'),(a('koper'),'speel'),(a('weg'),'jacht'),(a('wait')-.1,'stil'),(a('uitleg'),'speel'),(a('stil'),'mijn'),(bk,'speel'),(a('weer'),'stil'),(go,'blij'),(a('eind'),'jacht'),(to-.45,'stil'),(st-.05,'blij')])
add(F,.05,whoosh(.5),.08);add(F,so,plof(),.7);add(F,so,klets(),.3);kassa(so+.15);add(F,an+.55,fluit(.35,900,1200),.035);add(F,an+1.0,fluit(.3,1200,900),.035)
stap(a('krant'),re-a('krant'),3,.15);papier(re,.14);add(F,re+.05,whoosh(.4),.08);add(F,re+.35,gil(.5,1),.04)
[add(F,ro+.1+j*.23,clank(),.10,.4*(-1)**j) for j in range(max(1,int((a('idee')-ro)/.23)))];add(F,ro,creak(1.2),.14);kassa(co+.15,.08)
add(F,idee-.12,ding(88),.14);add(F,idee-.02,ding(95),.10);add(F,idee,pop(),.3)
c=(np.ceil(a('brief')*2.2)+.35)/2.2
while c<inv-.05:add(F,c,clank(),.12);add(F,c,plof(),.45);papier(c+.12,.07);c+=1/2.2
[(add(F,inv+.05+j*.16,pop(),.18,-.4+.16*j),papier(inv+.1+j*.16,.05)) for j in range(6)]
papier(a('geheim')+.1);add(F,ton,boom(),.4);add(F,ton,clank(),.2);add(F,ton+.45,gil(.6,2),.05);add(F,shh-.02,filt(nz(.7),lo=2500,hi=9000)*np.sin(np.pi*tt(.7)/.7)**.7,.09)
stap(a('koper'),1.0,5,.14,.3);kassa(a('koper')+1.3,.1);add(F,br,plof(),.4);add(F,br+.1,gil(.4,1),.03);add(F,too-.35,whoosh(.3),.10);kassa(too,.13)
stap(a('weg'),tr-a('weg'),6,.15);[papier(a('weg')+.2+j*.35,.05) for j in range(3)];D=a('wait')-tr;tsjoek(tr-.1,D,.13,7);toeter(tr+.15);toeter(tr+1.05,.05)
[add(F,a('wait')+j*.17,tik(),.12,.3) for j in range(8)];add(F,a('wait')+.1,ding(79),.10)
add(F,a('uitleg')+.1,plof(),.3);[add(F,a('uitleg')+.5+j*.25,tik(),.12) for j in range(10)];add(F,pi+.15,fluit(.7,1300,420),.06);add(F,pi+.88,plof(),.5);add(F,pi+.88,pop(),.35);[add(F,pi+1.0+j*.1,ding(79+[0,4,7][j]),.07) for j in range(3)]
[papier(a('stil')+j*.588,.13) for j in range(int((bu-a('stil'))/.588)+1)];papier(bu,.13);add(F,bk+.05,gil(1.2,6),.05);[papier(bk+.2+j*.5,.04) for j in range(3)]
add(F,a('weer')+.2,fluit(.4,700,500),.04);add(F,go,whoosh(.4),.12);add(F,go+.35,plof(),.4);add(F,ag-.1,plof(),.6);kassa(ag,.12)
stap(a('eind'),to-.5-a('eind'),7,.16);politie(po,.45);politie(po+.6,.45);politie(po+1.5,.35,.04)
add(F,st-.25,whoosh(.35),.12);add(F,st,plof(),.75);[add(F,st+.1+j*.1,ding(79+[0,5,9,12][j]),.09) for j in range(4)]
klaar()
