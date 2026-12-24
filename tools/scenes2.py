"""Mooiere scenes: 'orbit' (rondjes om de aarde) en 'tall' (hoogtes vergelijken)."""
import json,os
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import ranking_maker as R
W,H,TOP=R.W,R.H,R.TOP;HERE=os.path.dirname(os.path.abspath(__file__))
def fbm(w,h,seed,ks=(4,9,20,45,100)):
    g=np.random.default_rng(seed);t=np.zeros((h,w));a=1;s=0
    for k in ks:
        q=g.random((k,k*w//h+1));q[:,-1]=q[:,0];t+=a*np.asarray(Image.fromarray((q*255).astype('uint8')).resize((w,h),3))/255;s+=a;a*=.55
    return t/s
def space(seed=1):
    n=fbm(W//2,H//2,seed,(3,6,13,30));m=fbm(W//2,H//2,seed+9,(3,7,15))
    c=np.array((5,7,18))+np.clip(n-.48,0,1)[...,None]*np.array((90,60,170))*1.3+np.clip(m-.52,0,1)[...,None]*np.array((20,110,150))*1.3
    im=Image.fromarray(np.clip(c,0,255).astype('uint8')).resize((W,H),3);d=ImageDraw.Draw(im);g=np.random.default_rng(seed)
    for _ in range(520):
        x,y,q=g.uniform(0,W),g.uniform(TOP,H),g.random();b=int(90+165*q);r=.8+1.6*(q>.93);d.ellipse((x-r,y-r,x+r,y+r),fill=(b,b,min(255,b+15)))
    return im
def glow_ball(im,x,y,r,col,k=1.35,a=.8):
    n=int(r*2*k);n+=n%2;q=np.mgrid[-k:k:n*1j,-k:k:n*1j];d=np.sqrt((q**2).sum(0));m=np.where(d<1,1,np.exp(-(d-1)/.09))*a*(d<k)
    im.paste(Image.new('RGB',(n,n),col),(int(x-n/2),int(y-n/2)),Image.fromarray((m*255).astype('uint8')))
class Globe:
    def __init__(s,r):
        w,h=2048,1024;m=Image.new('L',(w,h));d=ImageDraw.Draw(m)
        for f in json.load(open(HERE+'/land.geojson'))['features']:
            G=f['geometry'];ps=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
            for p in ps:d.polygon([((a+180)/360*w,(90-b)/180*h) for a,b,*_ in p[0]],fill=255)
        L=np.asarray(m)/255.;lat=np.abs(np.linspace(90,-90,h))[:,None];n=fbm(w,h,3);dry=np.exp(-((lat-23)/11)**2)
        land=np.array((52,112,54))*(1-dry[...,None])+np.array((190,160,100))*dry[...,None];land=land*(.65+.7*n)[...,None]
        ice=np.clip((lat-66+14*(n-.5))/6,0,1)*np.ones((h,w));land=land*(1-ice[...,None])+240*ice[...,None]
        c=np.array((12,52,120))*(.8+.4*n)[...,None]*(1-L[...,None])+land*L[...,None]
        cl=np.clip((fbm(w,h,21,(6,14,30,70,150))-.53)*5.5,0,.9);s.t=(c*(1-cl[...,None])+250*cl[...,None]).astype('f4');s.r=r
        n2=2*r;y,x=np.mgrid[-1:1:n2*1j,-1:1:n2*1j].astype('f4');q=x*x+y*y;z=np.sqrt(np.clip(1-q,0,1));tl=.38
        Y=y*np.cos(tl)-z*np.sin(tl);Z=y*np.sin(tl)+z*np.cos(tl);s.v=((np.arcsin(np.clip(Y,-1,1))/np.pi+.5)*(h-1)).astype(int);s.lon=np.arctan2(x,Z)/(2*np.pi)
        li=np.clip(-.55*x-.35*y+.72*z,0,1)**.8;s.sh=(.05+1.1*li)[...,None];s.rim=(np.exp(-z*5)*(.25+.9*li))[...,None]*np.array((90,160,255))
        s.sp=(np.clip(-.33*x-.21*y+.92*z,0,1)**60*60)[...,None];s.al=Image.fromarray((np.clip((1-np.sqrt(q))*r,0,1)*255).astype('uint8'))
    def draw(s,im,x,y,rot):
        u=((s.lon+rot)%1*2047).astype(int);c=s.t[s.v,u]*s.sh+s.rim+s.sp;im.paste(Image.fromarray(np.clip(c,0,255).astype('uint8')),(x-s.r,y-s.r),s.al)
def orbit(cfg,it,seen,out):
    """orbit = rondjes per uur; 1 seconde video = 1 uur."""
    f,col=it['orbit'],tuple(it['col']);n=round(it['dur']*R.FPS);p=R.enc(out);bg=space(3);cx,cy,rr=540,1010,275
    glow_ball(bg,cx,cy,rr,(60,130,255),1.5,.75);G=Globe(rr);A,B,tl=430,150,-.32
    def pos(a):x,y=A*np.cos(a),B*np.sin(a);return cx+x*np.cos(tl)-y*np.sin(tl),cy+x*np.sin(tl)+y*np.cos(tl),np.sin(a)
    st=.9
    for i in range(n):
        t=i/R.FPS;h=max(0,t-st) if not it.get('intro') else t+1;laps=f*h;a1=2*np.pi*laps+2.2;im=bg.copy()
        arc=min(2*np.pi,2*np.pi*min(laps,f*(1.0 if f<2 else .35)));full=arc>=2*np.pi-.01;m=max(2,int(arc/.035))
        lay=[Image.new('L',(W,H)) for _ in(0,1)];ds=[ImageDraw.Draw(q) for q in lay];an=np.linspace(a1-arc,a1,m+1)
        for j in range(m):
            x0,y0,z0=pos(an[j]);x1,y1,_=pos(an[j+1]);v=255 if full else int(255*((j+1)/m)**1.5);q=int(z0>0)
            w=7 if z0>0 else 5;ds[q].line((x0,y0,x1,y1),fill=v,width=w);ds[q].ellipse((x0-w/2,y0-w/2,x0+w/2,y0+w/2),fill=v)
        x,y,z=pos(a1);r=13 if z>0 else 10
        if not full:ds[int(z>0)].ellipse((x-r,y-r,x+r,y+r),fill=255)
        for q in(0,1):
            if q:G.draw(im,cx,cy,.02*t+.05)
            k=lay[q];sm=k.resize((W//4,H//4),2);b=sm.filter(ImageFilter.GaussianBlur(7)).resize((W,H),2).point(lambda v:min(255,int(v*1.9)))
            pu=(.85+.15*np.sin(t*40)) if full else 1;im.paste(col,(0,0),b.point(lambda v:int(v*.8*pu)));im.paste(R_mix(col),(0,0),k.filter(ImageFilter.GaussianBlur(.8)))
        d=ImageDraw.Draw(im)
        if not it.get('intro'):
            R.text(d,(W-45,400),f'{laps:,.2f}' if f<2 else f'{laps:,.0f}',R.F(88),(255,255,255),'rm',9);R.text(d,(W-45,480),'LAPS',R.F(44),col,'rm',6);R.text(d,(W/2,1545),'1 second = 1 hour',R.F(38),(190,200,225),s=5)
        R.overlay(im,cfg,it,seen,t);p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0
def R_mix(c):return tuple(int(v+(255-v)*.75) for v in c)
def shape(kind,h):
    """Geeft (halve breedte, omtrek-polygonen, gaten, details) in meters, y omhoog."""
    g=np.random.default_rng(7)
    if kind=='pyramid':return 115,[[(-115,0),(0,h),(115,0)]],[],[[(18,0),(0,h),(115,0)]]
    if kind=='eiffel':
        ys=np.linspace(0,h,70);wd=np.maximum(1.6,62*np.exp(-ys/88)-1.2);out=[(-w,y) for w,y in zip(wd,ys)]+[(w,y) for w,y in zip(wd[::-1],ys[::-1])]
        arch=[(37*np.cos(a),44*np.sin(a)) for a in np.linspace(0,np.pi,30)];up=[(-17,64),(-7,108),(7,108),(17,64)]
        pl=[[(-37,56),(37,56),(37,62),(-37,62)],[(-21,113),(21,113),(21,119),(-21,119)],[(-8,274),(8,274),(8,281),(-8,281)]]
        holes=[arch,up]+[[(-w*.45,y),(0,y+dy*.8),(w*.45,y)] for y,dy in((125,26),(156,26),(187,26),(218,24)) for w in[62*np.exp(-y/88)]];return 62,[out]+pl,holes,[]
    if kind=='burj':
        P=[];w=62
        for i in range(17):
            y0=i*36;P.append([(-w,0),(-w,y0+(60 if i%2 else 36)),(w,y0+(36 if i%2 else 60)),(w,0)]);w*=.868
        P.append([(-7,0),(-5,640),(-1.6,h),(1.6,h),(5,640),(7,0)]);return 62,P,[],[]
    hw=(1.0 if kind=='everest' else 1.25)*h;xs=np.linspace(-hw,hw,121);u=np.abs(xs)/hw
    base=h*(1-u)**(1.18 if kind=='everest' else 1.35);j=np.interp(np.arange(121),np.arange(0,121,3),g.normal(size=41))+.45*g.normal(size=121);ys=base+h*.022*j*np.minimum(1,u*12)*(1-u)
    if kind=='everest':ys+=h*.10*np.exp(-((xs/hw+.42)/.07)**2)+h*.09*np.exp(-((xs/hw-.36)/.08)**2)
    ys=np.clip(ys,0,h);ys[60]=h;out=[(-hw,0)]+list(zip(xs,ys))+[(hw,0)]
    yy=np.linspace(h,0,24);rx=np.cumsum(np.r_[0,g.normal(size=23)])*h*.012+np.linspace(0,.1*h,24);sh=[(x,y) for x,y in zip(rx,yy)]+[(hw,0)]+[(a,b) for a,b in list(zip(xs,ys))[:60:-1]]+[(0,h)]
    return hw,[out],[],[sh]
def tall(cfg,it,seen,out):
    h,kind=it['tall'],it['kind'];n=round(it['dur']*R.FPS);p=R.enc(out);hw,P,HO,DE=shape(kind,h);mt=kind in('everest','kea');c1,c2=[np.array(c) for c in it['cols']]
    s1=min(730/h,880/(2*hw));s0=235;gy=1300;N=2;t0=TOP+480;yy=np.linspace(0,1,H)[:,None];top=np.array(it['sky'][0]);bot=np.array(it['sky'][1]);
    sky=np.repeat((top*(1-yy**1.3)+bot*yy**1.3)[:,None],W,1);cl=np.clip((fbm(W,H,5+it['rank'],(3,7,16,36,80))-.53)*3.6,0,1)*np.clip((yy-.2)*3,0,1);cx=np.asarray(Image.fromarray((cl*255).astype('uint8')))/255.;sky=sky*(1-.55*cx[...,None])+255*.55*cx[...,None]
    sky=Image.fromarray(np.clip(sky,0,255).astype('uint8'));wide=Image.new('RGB',(W+240,H));wide.paste(sky.resize((W+240,H)),(0,0))
    xg=np.linspace(0,1,W)[None];tx=(1-.45*xg)[...,None]*c1*(.8+.4*fbm(W,H,11,(10,24,60,130)))[...,None];tex=Image.fromarray(np.clip(np.broadcast_to(tx,(H,W,3)),0,255).astype('uint8'))
    dark=Image.fromarray(np.clip(np.asarray(tex)*.55,0,255).astype('uint8'));gl=np.linspace(0,1,H)[:,None,None];gr=Image.fromarray(np.broadcast_to(np.clip(np.array(it['ground'])*(1.25-.9*gl),0,255),(H,W,3)).astype('uint8'));fn=fbm(W,H,77,(12,40,110))
    y0=TOP;SH=1320-y0
    for i in range(n):
        t=i/R.FPS;e=R.ease((t-.5)/(it['dur']*.55));s=s0*(s1/s0)**e
        if it.get('intro'):s=s1*(1.05-.03*t);e=1
        px=210*(1-e)+80*e;xc=px+(150*(1-e)+34*e)+s*hw
        if it.get('intro'):xc=W/2
        im=wide.crop((int(14*t),0,int(14*t)+W,H));M=Image.new('L',(W*N,SH*N));d=ImageDraw.Draw(M)
        tr=lambda q:[(float(np.clip((xc+x*s)*N,-9e6,9e6)),float(np.clip((gy-y*s-y0)*N,-9e6,9e6))) for x,y in q]
        for q in P:d.polygon(tr(q),fill=255)
        for q in HO:d.polygon(tr(q),fill=0)
        if kind=='eiffel':
            for q in P[1:]:d.polygon(tr(q),fill=255)
        m=M.resize((W,SH),1);full=Image.new('L',(W,H));full.paste(m,(0,y0));im.paste(tex,(0,0),full)
        for q in DE:
            D=Image.new('L',(W*N,SH*N));ImageDraw.Draw(D).polygon(tr(q),fill=255);dd=Image.new('L',(W,H));dd.paste(ImageChops.multiply(D.resize((W,SH),1),m),(0,y0));im.paste(dark,(0,0),dd)
        if kind=='burj':
            L=Image.new('L',(W,H));ld=ImageDraw.Draw(L);st=6
            while st*s<9:st*=2
            y=st
            while y<h*.75:
                Y=gy-y*s
                if Y<TOP:break
                ld.line((0,Y,W,Y),fill=95,width=max(1,int(st*s*.22)));y+=st
            im.paste((225,240,255),(0,0),ImageChops.multiply(L,full))
        if mt:  # sneeuw of zee
            Y=np.arange(H)[:,None]
            if kind=='everest':
                al=np.clip(((gy-Y)/s/h-.52+(fn-.5)*.42)*14,0,1);im.paste(Image.composite(Image.new('RGB',(W,H),(246,250,255)),Image.new('RGB',(W,H),(175,195,225)),ImageChops.invert(dd)),(0,0),ImageChops.multiply(Image.fromarray((al*235).astype('uint8')),full))
            else:
                sea=gy-6003*s
                if sea>TOP-5000:
                    a=np.zeros((H,W));a[max(TOP,int(sea)):int(gy)+1]=.62;im.paste((18,95,165),(0,0),Image.fromarray((a*255).astype('uint8')))
                    if sea>TOP:
                        w=ImageDraw.Draw(im);X=np.arange(0,W+8,8);w.line([(int(x),sea+3*np.sin(x*.05+t*3)) for x in X],fill=(215,240,255),width=4)
                        if e>.9:R.text(w,(W-40,sea-30),'SEA LEVEL',R.F(34),(215,240,255),'rm',5)
        im.paste(gr,(0,gy),None if False else Image.new('L',(W,H),255).crop((0,0,W,H))) if False else im.paste(gr.crop((0,gy,W,H)),(0,gy))
        d=ImageDraw.Draw(im)
        if not it.get('intro'):
            u=1.75*s
            if u>14:
                k=Image.new('RGBA',(int(u*N*.9)+8,int(u*N*1.15)+8));kd=ImageDraw.Draw(k);R_person(kd,k.width/2,k.height-4,u*N);k=k.resize((k.width//N,k.height//N),1);im.paste(k,(int(px-k.width/2),int(gy-k.height+2)),k);d=ImageDraw.Draw(im)
            else:d.ellipse((px-4,gy-8,px+4,gy),fill=(255,90,60))
            R.text(d,(max(px,75),gy+(34 if it.get('note') and t<1.6 else 34)),'YOU',R.F(38),(255,215,90),s=5)
            R.text(d,(W-45,400),f'{h*e:,.0f} m',R.F(92),(255,255,255),'rm',9)
        R.overlay(im,cfg,it,seen,t);p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0
def R_person(d,x,y,s):
    sk,sh,tr=(236,188,150),(255,90,60),(45,60,110);w=int(s*.1)
    for q in(-1,1):d.line((x+q*s*.05,y-s*.47,x+q*s*.07,y-w/2),fill=tr,width=w);d.ellipse((x+q*s*.07-w*.55,y-w*.7,x+q*s*.07+w*.8,y),fill=(30,30,35))
    for q in(-1,1):d.line((x+q*s*.11,y-s*.77,x+q*s*.17,y-s*.45),fill=sk,width=int(s*.065))
    d.rounded_rectangle((x-s*.13,y-s*.82,x+s*.13,y-s*.44),s*.05,fill=sh);d.ellipse((x-s*.085,y-s*1.0,x+s*.085,y-s*.81),fill=sk);d.pieslice((x-s*.09,y-s*1.02,x+s*.09,y-s*.83),180,360,fill=(70,45,30))
