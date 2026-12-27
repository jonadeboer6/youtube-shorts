"""python geluid_marathon.py tijden.json stem.wav uit.wav"""
from geluid_lib import *
a=lambda l:L[l]['a']
def stap(t,d,ps=3.2,v=.16,p=0):[add(F,t+j/ps,plof(),v*(.8+.4*g.random()),p+.15*(-1)**j) for j in range(int(d*ps))]
def hijg(t,d,v=.05):[add(F,t+j*.42,filt(nz(.2),lo=700,hi=2600)*np.sin(np.pi*tt(.2)/.2)**2,v*(1 if j%2 else .6)) for j in range(int(d/.42))]
def tuf(t,d,v=.17,r=9):[add(F,t+j/r,filt(nz(.09),lo=70,hi=700)*np.exp(-34*tt(.09))+.5*np.sin(2*np.pi*70*tt(.09))*np.exp(-30*tt(.09)),v*(1.15 if j%2 else .85),.2) for j in range(int(d*r))]
def toet(t,v=.10):
    for k,f in((0,392),(.17,311)):
        u=tt(.16);add(F,t+k,filt(sum(np.sin(2*np.pi*f*n*u)/n for n in range(1,9)),lo=300,hi=3000)*np.minimum(1,np.minimum(u/.015,(.16-u)/.03)),v,.2)
def blaf(t,v=.16,p=0,f0=330):
    u=tt(.17);f=f0*(1.35-1.6*u);ph=np.cumsum(f)/sr;y=sum(np.sin(2*np.pi*k*ph)/k for k in range(1,9))+.5*nz(.17);add(F,t,sosfilt(butter(2,[500,2100],'band',fs=sr,output='sos'),y)*np.sin(np.pi*u/.17)**.6,v,p)
def snurk(t,v=.10):u=tt(.75);f=62+14*np.sin(np.pi*u/.75);ph=np.cumsum(f)/sr;add(F,t,filt(np.sign(np.sin(2*np.pi*ph))*np.exp(-6*(ph%1))+.35*nz(.75),lo=120,hi=1100)*np.sin(np.pi*u/.75)**1.5,v)
pr=at('hook','there');ca=at('hook','he');du=at('start','dusty');cr=at('fred','fred');ho=at('fred','so');hu=at('felix','he');na=at('felix','nap');an=at('felix','and');jo=at('stuk','so');wi=at('stuk','whole');he=at('goud','hey');eg=at('hicks','egg');br=at('hicks','brandy');ra=at('hicks','rat');ki=at('uitleg',"it's");hp=at('finish','and');fe=at('finish','while');ma=at('eind','and');vi=at('eind','fourth')
muziek([(0,'blij'),(ca-.1,'stil'),(a('start'),'speel'),(a('felix'),'speel'),(a('hond'),'jacht'),(a('stuk'),'mijn'),(jo-.1,'blij'),(a('goud'),'blij'),(he-.05,'stil'),(a('wait')-.1,'stil'),(a('hicks'),'mijn'),(ra-.05,'stil'),(a('uitleg'),'speel'),(a('finish'),'mijn'),(hp,'jacht'),(a('eind'),'blij')])
add(F,.02,pop(),.3);add(F,.1,cheer(2.6),.10);stap(0,pr-.1,3.4,.14);tuf(pr-.05,a('start')-pr,.17);toet(pr+.35);add(F,ca,klets(),.35);add(F,ca,plof(),.6);toet(ca+.25)
add(F,a('start')+.2,ding(76),.10);stap(du,a('fred')-du,9,.10);hijg(du,a('fred')-du,.05)
stap(a('fred'),cr-a('fred'),2.6,.16);[add(F,cr+j*.42,klets(),.22,(-1)**j*.3) for j in range(max(1,int((ho-cr)/.42)))];tuf(ho,a('felix')-ho,.17);toet(ho+.5);toet(ho+1.7,.08)
stap(a('felix'),hu-a('felix'),3.2,.15);[add(F,a('felix')+.3+j*.8,whoosh(.35),.05,-.4) for j in range(3)];[(add(F,hu+.4+j*.44,klets(),.20),add(F,hu+.62+j*.44,pop(),.10,.3)) for j in range(int((an-hu-.4)/.44))]
add(F,an+.25,fluit(.4,1100,350),.07);add(F,an+.62,plof(),.6);[snurk(an+.9+j*1.05,.09) for j in range(max(0,int((a('hond')-an-.9)/1.05)))]
D1=a('stuk')-a('hond');stap(a('hond'),D1,5,.15,.2);[blaf(a('hond')+.15+j*.31+.08*g.random(),.15,-.4+.3*(j%3),[330,250,410][j%3]) for j in range(int((D1-.2)/.31))];add(F,a('hond')+.4,gil(1.0,1),.05,.3)
s=a('stuk');tuf(s,.55,.18);[add(F,s+.55+j*.22,[boom(),clank(),plof()][j],[.45,.35,.5][j]) for j in range(3)];[add(F,s+1.0+j*.3,filt(nz(.25),lo=900,hi=5000)*np.exp(-9*tt(.25)),.07) for j in range(4)]
stap(jo,wi-.35-jo,2.7,.15);add(F,jo+.2,fluit(.3,1000,1300),.035);add(F,jo+.55,fluit(.3,1300,1000),.035);add(F,wi-.35,cheer(max(1.5,a('goud')-wi+.6)),.13)
add(F,a('goud')+.1,cheer(1.6),.05);[add(F,a('goud')+.5+j*.12,ding(79+[0,4,7,12][j]),.07) for j in range(4)];add(F,he,plof(),.6);add(F,he,gil(.8,2),.07);add(F,he+.45,gil(1.2,9),.04)
[add(F,a('wait')+j*.17,tik(),.12,.3) for j in range(8)];add(F,a('wait')+.1,ding(79),.10)
stap(a('hicks'),eg-.5-a('hicks'),2.4,.15);hijg(a('hicks'),eg-.5-a('hicks'),.08);[add(F,at('hicks','he')+.2+j*.3,pop(),.12) for j in range(3)]
[add(F,t,clank(),.16) or add(F,t,plof(),.4) for t in(eg+.05,br+.05)];add(F,ra,boom(),.55);add(F,ra,clank(),.3)
add(F,at('uitleg','worked'),pop(),.3);add(F,at('uitleg','worked')+.4,ding(84),.08);n=int((a('finish')-ki)*1.7)
[(add(F,ki+(j+.55)/1.7,clank(),.36),add(F,ki+(j+.55)/1.7,plof(),.6)) for j in range(n)]
add(F,a('finish'),fluit(1.3,500,900),.04,-.4);add(F,a('finish')+.6,fluit(1.3,900,420),.04,.4);stap(a('finish'),hp-a('finish'),2,.14);add(F,hp,cheer(2.2),.06);stap(hp,fe-hp,2,.15);[add(F,fe+j*.085,whoosh(.09,500,3000),.10,.3*(-1)**j) for j in range(int((a('eind')-fe)/.085))]
add(F,a('eind')+.1,cheer(1.7),.09);[add(F,a('eind')+.5+j*.1,ding(84+[0,4,7,12][j]),.08) for j in range(4)];[snurk(ma+.1+j*1.0,.09) for j in range(max(1,int((vi-ma-.6)/1.0)))]
add(F,vi-.35,cheer(1.8),.12);add(F,vi,plof(),.4);[add(F,vi+.05+j*.1,ding(79+[0,5,9,12][j]),.08) for j in range(4)]
klaar()
