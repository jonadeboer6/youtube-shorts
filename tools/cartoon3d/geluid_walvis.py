"""python geluid_walvis.py tijden.json stem.wav uit.wav"""
from geluid_lib import *
a=lambda l:L[l]['a'];tb=at('hook','blew')+.12;tr=at('hook','and');bo=at('boem','boom')-.05
muziek([(0,'speel'),(a('strand'),'speel'),(a('boem')-.2,'stil'),(a('mooi'),'blij'),(a('wait')-.1,'stil'),(a('soep')+.3,'mijn'),(a('regen'),'jacht'),(a('wie'),'stil'),(a('meeuw'),'speel'),(a('eind'),'blij')])
add(F,0,rush(D,200,1300)*(1+.5*np.sin(2*np.pi*.16*tt(D)[:int(D*sr)])),.035)          # zee
add(F,.02,pop(),.3,-.4);add(F,tb-.12,clank(),.12,.2);add(F,tb,knal_(),.8);duck(tb,.8,.2)
for j in range(7):add(F,tr+.05+j*.15,klets(),.28+.1*g.random(),g.random()*1.4-.7)
add(F,a('strand')-.2,whoosh(.5),.18)
for j,t in enumerate((.5,1.2,1.35,2.6,3.4)):add(F,a('strand')+t,meeuw(),.10,(-.6,.5,.2,-.3,.6)[j])
add(F,a('weg'),creak(1.3,70),.3);w=at('weg','waves')
for j in range(6):add(F,w+.25+j*.16,splash(1),.15,.4*(-1)**j)
add(F,at('weg','right')-.1,pop(),.45);add(F,at('idee','idea')-.1,ding(86),.16)
d=at('idee','dynamite');add(F,d,boom(),.45);add(F,d,clank(),.10);h=at('idee','half');[add(F,h+.2+j*.05,plof(),.26,(j%4-1.5)*.35) for j in range(20)]
add(F,a('plan')-.25,whoosh(.5),.18);l=at('plan','let');add(F,l-.25,whoosh(.45),.15);add(F,l+.3,meeuw(),.12,-.3);add(F,l+.8,meeuw(),.12,.4)
add(F,at('man','way')-.15,ding(74),.14);n=at('man','nobody');[add(F,n+.1+j*.24,fluit(.2,1500+[0,300,150,400][j],1550+[0,300,150,400][j]),.05,.4) for j in range(4)]
for k in('three','two','one'):add(F,at('boem',k),tik(),.5);add(F,at('boem',k),kick(),.55)
add(F,bo-.06,clank(),.12);add(F,bo,knal_(),1.15);add(F,bo+.15,rush(1.9,80,900),.14);add(F,a('mooi')+.05,cheer(1.9),.20)
for j in range(8):add(F,a('wait')+j*.17,tik(),.12,.3)
add(F,a('wait')+.1,ding(79),.10);add(F,a('wait')+.4,fluit(1.1,2300,900),.05)
s=at('soep','slap')+.12;add(F,s-.3,whoosh(.35),.3);add(F,s,klets(),.8);add(F,s,splash(1.2),.4);[add(F,s+.35+j*.06,klets(),.20,g.random()-.5) for j in range(8)]
r0=a('regen')
for j in range(24):add(F,r0-.1+j*.175,plof() if j%2 else klets(),.26+.14*g.random(),g.random()*1.6-.8)
add(F,r0+.3,gil(1.2,6),.10);add(F,at('regen','and'),gil(1.7),.18)
c=at('auto','crushes');add(F,at('auto','lands')-.3,fluit(c-at('auto','lands')+.28,2100,600),.07);add(F,c,boom(),.8);add(F,c,clank(),.5);add(F,c,plof(),.8);[add(F,c+.02+j*.03,filt(nz(.2),lo=3000)*np.exp(-25*tt(.2)),.10,g.random()-.5) for j in range(6)];add(F,c+.35,creak(1,110),.3)
add(F,at('wie','the')-.1,ding(72),.16);add(F,a('meeuw'),ding(88),.07);add(F,at('meeuw','but')+.5,meeuw(),.13,.3);add(F,at('meeuw','but')+.8,meeuw(),.11,-.3)
add(F,at('meeuw','most')-.4,whoosh(.45),.14);add(F,a('eind')-.2,whoosh(.6),.13);add(F,at('eind','they')-.5,whoosh(.6),.1)
klaar()
