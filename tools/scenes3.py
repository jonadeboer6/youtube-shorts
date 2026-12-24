"""Scene 'rock': asteroide op ware grootte boven de grond; de camera zoomt uit."""
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
import ranking_maker as R, scenes2 as S2
W,H,TOP=R.W,R.H,R.TOP;GY=1290
class Rock:
    def __init__(s,seed,col,rough,craters,n=760):
        g=np.random.default_rng(seed);w,h=1536,768;b=S2.fbm(w,h,seed,(4,9,20,45,100,200))*rough
        lat=np.linspace(np.pi/2,-np.pi/2,h)[:,None];lon=np.linspace(-np.pi,np.pi,w)[None]
        P=np.stack([np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)*np.ones_like(lon)],-1).astype('f4');alb=np.ones((h,w))
        for _ in range(craters):
            q=g.normal(size=3);q/=np.linalg.norm(q);rr=.035+.2*g.random()**4;d=np.arccos(np.clip(P@q.astype('f4'),-1,1))/rr
            b+=rr*1.1*(np.where(d<1,(d*d-1)*.75,0)+.45*np.exp(-((d-1)/.16)**2));alb+=.12*np.exp(-((d-1)/.2)**2)-.1*(d<.85)
        gy,gx=np.gradient(b);k=h/np.pi;s.gx=(gx*k/np.maximum(.2,np.cos(lat))).astype('f4');s.gy=(-gy*k).astype('f4')
        s.t=(np.array(col)*(alb*(.6+.8*S2.fbm(w,h,seed+5,(6,14,40,120))))[...,None]).astype('f4');s.w,s.h=w,h
        y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j].astype('f4');th=np.arctan2(y,x);a=np.arange(2,9);amp=g.normal(size=7)/a**1.1;ph=g.random(7)*6.28
        o=sum(A*np.cos(m*th+p) for A,m,p in zip(amp,a,ph));o/=abs(o).max();s.lim=.955+.04*o if craters<70 else .985+.0*o
        rr=np.sqrt(x*x+y*y)/s.lim;X,Y=x/s.lim,y/s.lim;z=np.sqrt(np.clip(1-rr*rr,0,1));s.X,s.Y,s.Z=X,-Y,z
        s.v=((.5-np.arcsin(np.clip(-Y,-1,1))/np.pi)*(h-1)).astype(int);s.lon=np.arctan2(X,z)/(2*np.pi)
        cl=np.maximum(.05,np.sqrt(np.clip(1-Y*Y,0,1)));s.e=(z/cl,-X/cl);s.nn=(-(-Y)*X/cl,cl,-(-Y)*z/cl);s.al=np.clip((1-rr)*n/2.6,0,1)*255
    def draw(s,rot,heat):
        u=((s.lon+rot)%1*(s.w-1)).astype(int);a,b=s.gx[s.v,u]*.8,s.gy[s.v,u]*.8;ex,ez=s.e;nx,ny,nz=s.nn
        N=[s.X-a*ex-b*nx,s.Y-b*ny,s.Z-a*ez-b*nz];q=1/np.sqrt(N[0]**2+N[1]**2+N[2]**2)
        l=np.clip((-.6*N[0]+.5*N[1]+.62*N[2])*q,0,1);un=np.clip(-N[1]*q,0,1)
        c=s.t[s.v,u]*(.07+1.25*l)[...,None]+(un**1.5*.55*heat)[...,None]*np.array((255,115,40))
        return Image.fromarray(np.dstack([np.clip(c,0,255),s.al]).astype('uint8'))
def rock(cfg,it,seen,out):
    D=it['rock'];n=round(it['dur']*R.FPS);p=R.enc(out);intro=it.get('intro');heat=it.get('heat',1);space=D>1e5
    K=Rock(it['seed'],it['col'],it['rough'],it['craters']);g=np.random.default_rng(it['seed']);s1=600/D;s0=min(230,5200/D)
    yy=np.linspace(0,1,H)[:,None,None];sky=np.array(it['sky'][0])*(1-yy**1.5)+np.array(it['sky'][1])*yy**1.5;sky=np.repeat(sky,W,1)
    if not space:
        c=np.clip((S2.fbm(W,H,it['seed']+3,(3,8,18,40,90))-.5)*3,0,1)[...,None]*np.clip((yy-.2)*2.4,0,1);sky=sky*(1-.4*c)+np.array(it['sky'][1])*1.15*.4*c
    sky=Image.fromarray(np.clip(sky,0,255).astype('uint8'));d=ImageDraw.Draw(sky)
    if space:sky=S2.space(it['seed'])
    else:
        for _ in range(170):
            x,y=g.uniform(0,W),TOP+(700)*g.random()**1.5;v=int(120*(1-(y-TOP)/700))+60;d.ellipse((x-1.3,y-1.3,x+1.3,y+1.3),fill=(v+40,v+40,v+60))
    gc=np.array(it['ground']);tx=(.75+.5*S2.fbm(W,H,41,(12,40,110,240)))[...,None]*np.clip(1.25-1.1*(np.arange(H)-GY)/700,.25,1.3)[:,None,None]
    gr=Image.fromarray(np.clip(gc*tx,0,255).astype('uint8'));things=[]
    if D<100:things=[('tree',x,g.uniform(7,14)) for x in np.r_[g.uniform(-60,-3,18),g.uniform(4,140,60)]]
    elif D<2e4:things=[('house',x,40+190*g.random()**3) for x in (g.uniform(-1500,3000,170) if D<5e3 else g.uniform(-2500,15000,480))]
    hw,P,HO,_=S2.shape(it['ref'],it['refh']) if it['ref'] in('eiffel','everest') else (0,[],[],[]);RE=6.371e6
    glow=Image.new('L',(300,300));q=np.mgrid[-1:1:300j,-1:1:300j];qr=np.sqrt((q**2).sum(0));glow=Image.fromarray((np.clip(np.exp(-np.clip(qr-.62,0,9)/.1)*np.clip((1-qr)*6,0,1),0,1)*255).astype('uint8'))
    for i in range(n):
        t=i/R.FPS;e=R.ease((t-.5)/(it['dur']*.55));s=s0*(s1/s0)**e
        if intro:e=1;s=s1*(1+.05*t)
        r=D*s/2;px=130*(1-e)+95*e;gap=34+10*np.sin(t*2);cx=px+(90*(1-e)+(545-300)*e)+r
        if intro:cx=W/2;gap=90
        im=sky.copy();cy=GY-gap-r
        if space:
            Re=RE*s;yc=GY+Re;hh=[(x,yc-np.sqrt(max(0,Re*Re-(x-W/2)**2))) for x in range(0,W+20,20)]
            M=Image.new('L',(W,H));ImageDraw.Draw(M).polygon([(a,b-16) for a,b in hh]+[(W,H),(0,H)],fill=210);M=M.filter(ImageFilter.GaussianBlur(16));im.paste((80,165,255),(0,0),M)
            M=Image.new('L',(W,H));ImageDraw.Draw(M).polygon(hh+[(W,H),(0,H)],fill=255);im.paste(gr,(0,0),M.filter(ImageFilter.GaussianBlur(.8)))
        else:im.paste(gr.crop((0,GY,W,H)),(0,GY))
        N=2;y0=TOP;L=Image.new('RGBA',(W*N,(GY-y0+4)*N));d=ImageDraw.Draw(L)
        def pts(q,x0):return [(float(np.clip((x0+a*s)*N,-9e5,9e5)),float(np.clip((GY-b*s-y0)*N,-9e5,9e5))) for a,b in q]
        for kd,x,h in things:
            X=px+x*s
            if X<-400 or X>W+400 or h*s<1:continue
            if kd=='tree':
                for f,w in((0,.24),(.28,.19),(.55,.13)):d.polygon(pts([(-h*w,h*(f+.1)),(0,h*min(1,f+.52)),(h*w,h*(f+.1))],X),fill=(18,42,48))
                d.polygon(pts([(-h*.02,0),(-h*.02,h*.12),(h*.02,h*.12),(h*.02,0)],X),fill=(28,24,30))
            else:
                w=11+h*.07;v=int(20+(h*7)%16);d.polygon(pts([(-w,0),(-w,h),(w,h),(w,0)],X),fill=(v,v+4,v+20))
                if s*3>3:
                    for a in np.arange(-w+3,w-3,6):
                        for b in np.arange(4,h-4,7):
                            if (int(a*13+b*7+x*3)%5)<2:d.rectangle((*pts([(a,b+3)],X)[0],*pts([(a+2.6,b)],X)[0]),fill=(255,205,120))
        x0=px+hw*s*0
        for q in P:d.polygon(pts(q,x0),fill=tuple(it['refc']))
        for q in HO:d.polygon(pts(q,x0),fill=(0,0,0,0))
        for q in P[1:]:d.polygon(pts(q,x0),fill=tuple(it['refc']))
        if it['ref']=='you' and 1.75*s>12:S2.R_person(d,px*N,(GY-y0)*N,1.75*s*N)
        L=L.resize((W,GY-y0+4),1);im.paste(L,(0,y0),L)
        if heat:
            k=r*1.62
            if k<4000:
                b=max(2,int(2*k));Q=glow.resize((b,b),2) if b<2600 else None
                if Q:im.paste((255,110,35),(int(cx-k),int(cy-k+r*.05)),Q.point(lambda v:int(v*(.42+.05*np.sin(t*23))*heat)))
        R.paste(im,K.draw(.02*t+.1,heat),cx,cy,r);d=ImageDraw.Draw(im)
        if not intro:
            hp=it['refh']*s
            if hp<14:d.ellipse((px-4,GY-8,px+4,GY),fill=(255,90,60))
            R.text(d,(max(px,165 if len(it['refn'])>5 else 70),GY+34),it['refn'],R.F(32),(255,215,90),s=5)
            v=D*e;R.text(d,(W-45,400),(f'{v/1000:,.0f} km' if D>=5e3 else f'{v:,.0f} m'),R.F(92),(255,255,255),'rm',9);R.text(d,(W-45,478),'WIDE',R.F(42),(255,150,70),'rm',6)
        R.overlay(im,cfg,it,seen,t);p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0
