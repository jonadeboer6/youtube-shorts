"""python geluid_emu.py tijden.json stem.wav uit.wav"""
from geluid_lib import *
a=lambda l:L[l]['a']
def tok(f=95):u=tt(.28);return np.sin(2*np.pi*(f*u+3*(1-np.exp(-40*u))))*np.minimum(1,u/.006)*np.exp(-14*u)       # emoes 'trommelen'
def trom(t,n=3,v=.3,p=0):[add(F,t+j*.17,tok(88+6*(j%2)),v,p) for j in range(n)]
def schot(d=.6,v=.3,t=0,p=0):[add(F,t+j*.085,plof(),v*(.85+.3*g.random()),p) for j in range(int(d/.085))]
def ren(t,d,v=.16):[add(F,t+j*.055,filt(nz(.05),lo=120,hi=1100)*np.exp(-60*tt(.05)),v,g.random()*1.4-.7) for j in range(int(d/.055))]
bi=at('hook','birds');wo=at('hook','won');mg=at('leger','machine');sp=at('dag1','split');wa=at('val','thousand')-.15;ja=at('val','jams');bu=at('truck','but');em=at('uitleg','but');co=at('uitleg',"it's");fi=at('op','almost');he=at('majoor','he');de=at('huis','in');ee=at('eind','emu');gr=at('uitleg','great')-.1
muziek([(0,'jacht'),(bi-.1,'stil'),(at('hook','and'),'blij'),(a('graan'),'speel'),(a('dag1'),'jacht'),(a('val'),'mijn'),(ja-.05,'stil'),(a('truck'),'jacht'),(a('wait')-.1,'stil'),(a('uitleg'),'speel'),(a('op'),'mijn'),(fi-.1,'blij'),(a('majoor'),'speel'),(a('huis'),'mijn'),(a('eind'),'blij')])
add(F,.02,pop(),.3);trom(.5,3,.3,.4);add(F,bi-.15,plof(),.6);trom(bi+.1,4,.45);add(F,wo,ding(84),.14);add(F,wo,pop(),.3)
[trom(a('graan')+.4+j*.7,3,.2,(-1)**j*.5) for j in range(5)];e=at('graan','start');[add(F,e+j*.19,klets(),.13,.4*(-1)**j) for j in range(9)]
add(F,a('leger'),gil(1.1,4),.06);so=at('leger','so');[add(F,so+j*.29,plof(),.22,.3*(-1)**j) for j in range(int((mg-so)/.29))];add(F,mg-.05,clank(),.35);add(F,mg-.05,boom(),.5)
add(F,a('dag1')+.05,ding(74),.14);add(F,sp-.6,whoosh(.4),.15);schot(1.0,.26,sp-.15);ren(sp-.05,a('val')-sp);add(F,sp,gil(.01+.8,3),.03)
[trom(wa+.1+j*.45,3,.18+.04*j,(-1)**j*.4) for j in range(4)];th=max(ja-.7,at('val','the'));schot(max(.1,ja-th-.08),.3,th);add(F,ja,clank(),.4);add(F,ja+.1,tik(),.6);[add(F,ja+.3+j*.2,tik(),.4) for j in range(3)]
W=a('wait')-a('truck');u=tt(W);ph=np.cumsum(62+10*np.sin(2*np.pi*2.7*u))/sr;add(F,a('truck'),filt(np.sign(np.sin(2*np.pi*ph))*np.exp(-5*(ph%1))+.3*nz(W)[:len(u)],lo=60,hi=900)*np.minimum(1,np.minimum(u/.2,(W-u)/.2)),.22);ren(bu,a('wait')-bu,.13)
[(add(F,bu+j*.37,plof(),.32),add(F,bu+j*.37,clank(),.06)) for j in range(int((a('wait')-bu)/.37))];[schot(.25,.2,bu+.4+j*.9) for j in range(int((a('wait')-bu-.5)/.9))]
[add(F,a('wait')+j*.17,tik(),.12,.3) for j in range(8)];add(F,a('wait')+.1,ding(79),.10);trom(a('wait')+1.4,3,.3,.4)
schot(.9,.28,gr);[add(F,gr+j*.16,clank(),.16,.6*(j-2)/2) for j in range(5)];add(F,em-.2,whoosh(.4),.14);ren(em+.3,co-em-.3)
[(add(F,co+.3+j*.6,ding(90),.05),add(F,co+.3+j*.6,klets(),.22)) for j in range(int((a('op')-co-.4)/.6))]
[add(F,a('op')+.2+j*.09,ding(92+[0,3,5,7][j%4]),.03,g.random()-.5) for j in range(16)];add(F,fi-.1,cheer(1.5),.08);trom(fi+.2,4,.3)
add(F,a('majoor')+.2,ding(81),.10);m=he+.9;[(add(F,m+j*.4,plof(),.30),add(F,m+j*.4,clap(),.14)) for j in range(int((a('huis')-m)/.4))]
schot(.9,.2,a('huis')+.2);ren(a('huis')+.3,de-a('huis')-.4,.10);[add(F,de+.2+j*.58,plof(),.18,.3*(-1)**j) for j in range(5)];trom(de+1,3,.18,.4)
add(F,ee-.25,whoosh(.6),.13);[add(F,ee+.5+j*.1,ding(84+[0,4,7,12][j]),.08) for j in range(4)];trom(D-1.3,3,.3)
klaar()
