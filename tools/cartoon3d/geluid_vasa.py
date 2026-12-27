"""python geluid_vasa.py tijden.json stem.wav uit.wav"""
from geluid_lib import *
a=lambda l:L[l]['a'];ts=at('hook','sank');tw=at('zwaar','way')+.15;st=at('test','stop');ca=at('dag','cannons');le=at('wind','leans');an=at('wind','another');cu=at('gaten','cup');pr=at('zink','pride');ri=at('zink','right');ev=at('schuld','everyone');pu=at('omhoog','pulled');al=at('omhoog','almost')
muziek([(0,'speel'),(a('koning'),'speel'),(a('zwaar')-.1,'stil'),(a('test'),'speel'),(st-.3,'stil'),(a('toch'),'speel'),(a('dag'),'blij'),(a('wind'),'mijn'),(a('wait')-.1,'stil'),(a('gaten'),'mijn'),(a('zink'),'jacht'),(a('schuld')-.1,'stil'),(ev,'speel'),(a('omhoog'),'mijn'),(al-.3,'blij')])
add(F,0,rush(D,200,1200)*(1+.5*np.sin(2*np.pi*.18*tt(D)[:int(D*sr)])),.03);add(F,.02,pop(),.3,-.4)
add(F,ts-.1,creak(1.6,70),.45);[add(F,ts+j*.13,splash(1),.2,.4*(-1)**j) for j in range(7)];add(F,ts,boom(),.4)
h=at('hook',"didn't");add(F,h-.25,whoosh(.45),.16);[add(F,h+.15+j*.12,tik(),.35) for j in range(9)];add(F,h+1.25,plof(),.6);add(F,h+1.27,ding(70),.12)
add(F,at('koning','wants')-.1,ding(86),.14);s=at('koning','cannons')-.75;add(F,s-.2,whoosh(.45),.16);[add(F,s+.2+j*.16,clank(),.10,.5-j*.2) for j in range(5)];hh=at('koning','hundreds');add(F,hh-.25,whoosh(.4),.14);[add(F,hh+j*.11,ding(84+[0,4,7,12][j]),.07) for j in range(4)]
add(F,tw-.3,fluit(.3,2100,700),.07);add(F,tw,boom(),.9);add(F,tw,clank(),.35);add(F,tw,splash(1.1),.3);add(F,tw+.4,creak(1.5,65),.4)
n=int((st-a('test')-.95)/.105)
for j in range(max(0,n)):add(F,a('test')+.9+j*.105,filt(nz(.05),lo=200,hi=1400)*np.exp(-60*tt(.05)),.24,.6*np.sin(j*.26))
[add(F,a('test')+1+j*1.25,creak(1.2,60+8*j),.18+.05*j,.4*(-1)**j) for j in range(4)];add(F,st-.3,pop(),.4);add(F,st-.1,gil(.8,5),.07)
t0=at('toch','nobody');[add(F,t0+.1+j*.22,fluit(.19,1500+[0,300,150,400,250][j],1550+[0,300,150,400,250][j]),.05,.4) for j in range(5)]
add(F,a('dag'),cheer(2.4),.16);add(F,at('dag','sails')-.1,whoosh(.9,150,1800),.4);[add(F,at('dag','sails')+.15+j*.1,klets(),.14) for j in range(3)]
[ (add(F,ca+j*.12,knal_()[:int(1.3*sr)]*np.linspace(1,0,int(1.3*sr)),.36,.6-j*.17)) for j in range(8)];add(F,ca+1.0,cheer(1.4),.10)
add(F,a('wind')+.4,whoosh(1.4,150,1600),.4);add(F,le-.2,creak(1.3,70),.4);add(F,at('wind','back')-.1,whoosh(.6),.12);add(F,an-.6,whoosh(1.5,120,1900),.55);add(F,an-.1,creak(1.6,58),.5);[add(F,an+.2+j*.12,splash(.9),.14) for j in range(4)]
[add(F,a('wait')+j*.17,tik(),.12,.3) for j in range(8)];add(F,a('wait')+.1,ding(79),.10);add(F,a('wait')+.6,creak(1.4,75),.16)
[add(F,a('gaten')+.4+j*.35,clank(),.08,.5-j*.25) for j in range(5)];add(F,cu-1.25,whoosh(.45),.15);w=a('zink')-cu-.0;add(F,cu-.05,rush(max(.5,w),700,5200),.13);[add(F,cu+j*.13,pop(),.07,g.random()-.5) for j in range(int(w/.13))]
add(F,a('zink'),rush(pr-a('zink'),90,1800),.42);[add(F,a('zink')+j*.22,splash(1),.17,.5*(-1)**j) for j in range(6)]
add(F,pr-.35,creak(2,55),.5);[add(F,pr-.4+j*.22,splash(1.1),.19,.5*(-1)**j) for j in range(12)];[add(F,ri-.9+j*.09,pop(),.16) for j in range(8)];add(F,ri,gil(1.2,8),.10)
add(F,a('schuld')-.1,rush(ev-a('schuld'),90,500),.12);add(F,a('schuld')+.5,ding(64),.10);add(F,a('schuld')+1.7,ding(60),.08)
[add(F,ev+j*.31,pop(),.22,[-.5,0,.5][j%3]) for j in range(6)];q=at('schuld','nobody');[add(F,q+.1+j*.22,fluit(.19,1500+[0,300,150,400][j],1550+[0,300,150,400][j]),.05,.4) for j in range(4)]
add(F,a('omhoog'),filt(rush(al-a('omhoog')-.3,60,420),hi=420),.3);[add(F,a('omhoog')+.3+j*.27,pop(),.10,g.random()-.5) for j in range(int((al-a('omhoog')-.5)/.27))];[add(F,pu-.8+j*.07,clank(),.10,.5-j*.2) for j in range(6)];add(F,pu,creak(1.7,60),.4)
[add(F,al-.35+j*.12,splash(1.1),.21,.5*(-1)**j) for j in range(9)];add(F,al+.3,cheer(1.8),.15)
add(F,a('eind')-.2,whoosh(.6),.12);add(F,at('eind','famous'),ding(88),.13)
klaar()
