"""Extra animaties: 'depth' (afdalen) en 'jump' (springen op andere werelden)."""
import numpy as np
from PIL import Image,ImageDraw
import ranking_maker as R
W,H,TOP=R.W,R.H,R.TOP
mix=lambda a,b,t:tuple(int(x+(y-x)*min(1,max(0,t))) for x,y in zip(a,b))
def grad(c1,c2):
    t=np.linspace(0,1,H)[:,None];return Image.fromarray(np.repeat(((1-t)*np.array(c1)+t*np.array(c2))[:,None],W,1).astype('uint8'))
def depth(cfg,it,seen,out):
    D,kind=it['depth'],it['kind'];n=round(it['dur']*R.FPS);p=R.enc(out);g=np.random.default_rng(D)
    TOT=7000;parts=[(g.uniform(0,W),g.uniform(0,TOT+H),g.uniform(4,26)) for _ in range(260)];cx,cy=690,1060
    for i in range(n):
        t=i/R.FPS;e=R.ease((t-.4)/(it['dur']*.72));m=D*e;off=TOT*e
        if kind=='rock':a=mix((120,82,52),(70,22,12),m/12000);b=mix((95,62,40),(120,30,8),m/12000)
        else:a=mix((40,165,215),(2,6,18),(m/1000)**.5);b=mix((15,110,180),(0,2,8),(m/1000)**.5)
        if kind=='pool':a,b=mix((90,215,235),(20,110,170),e),mix((50,180,215),(8,70,130),e)
        im=grad(a,b);d=ImageDraw.Draw(im)
        for x,y,r in parts:
            yy=y-off
            if not TOP-30<yy<H+30:continue
            if kind=='rock':d.polygon([(x-r*2,yy),(x-r*.4,yy-r),(x+r*1.8,yy-r*.3),(x+r,yy+r*.9),(x-r,yy+r)],fill=mix(a,(20,10,6),.35))
            else:
                q=r*.25 if kind=='sea' else r*.5;d.ellipse((x-q,yy-q,x+q,yy+q),fill=mix(a,(235,245,255),.35))
        if kind=='pool':
            for k in range(-1,14):
                y=k*180-(off%180);d.line((0,y,W,y),fill=mix(a,(255,255,255),.22),width=4)
        floor=cy+75+TOT-off
        if floor<H:
            f=(105,95,80) if kind!='rock' else (45,12,8);f=(210,235,240) if kind=='pool' else f
            xs=np.arange(0,W+40,40);d.polygon([(0,H)]+[(int(x),floor+(0 if kind=='pool' else 14*np.sin(x*.021)+8*np.sin(x*.05))) for x in xs]+[(W,H)],fill=f)
        if it.get('wreck') and floor<H+320:
            q=mix((62,48,42),(0,0,0),.1);y=floor+18
            d.polygon([(60,y-190),(150,y-150),(500,y-120),(560,y-60),(520,y+20),(130,y+20)],fill=q)
            d.rectangle((230,y-190,470,y-125),fill=mix(q,(255,255,255),.12))
            for x in(270,370):d.polygon([(x,y-185),(x+50,y-185),(x+42,y-290),(x-6,y-280)],fill=mix(q,(170,90,40),.35))
            for x in range(170,500,36):d.ellipse((x,y-95,x+13,y-82),fill=(20,18,18))
        if kind=='rock':  # boorgat of schacht
            d.rectangle((cx-34,TOP,cx+34,min(cy+60,H)),fill=(12,8,6));d.rectangle((cx-9,TOP,cx+9,cy),fill=(150,155,165))
            d.polygon([(cx-32,cy),(cx+32,cy),(cx,cy+62)],fill=(255,190,50));w=14*np.sin(t*30);d.line((cx-22,cy+12+w/4,cx+20,cy+22+w/4),fill=(120,80,10),width=6)
        elif kind=='pool':  # duiker
            k=10*np.sin(t*7);c=(20,25,35);d.line((cx-10,cy-60,cx+30+k,cy-150),fill=c,width=20);d.line((cx+10,cy-60,cx+50-k,cy-145),fill=c,width=20)
            d.polygon([(cx+20+k,cy-140),(cx+48+k,cy-150),(cx+52+k,cy-205),(cx+15+k,cy-200)],fill=(255,190,50));d.polygon([(cx+38-k,cy-138),(cx+66-k,cy-146),(cx+74-k,cy-200),(cx+36-k,cy-196)],fill=(255,190,50))
            d.rounded_rectangle((cx-28,cy-70,cx+26,cy+30),18,fill=c);d.ellipse((cx-24,cy+22,cx+24,cy+70),fill=(235,185,150));d.line((cx,cy+10,cx-60,cy+50),fill=c,width=16)
            for j in range(6):
                y=cy-40-((t*160+j*70)%420);q=6+j;d.ellipse((cx+90+12*np.sin(j+t*4)-q,y-q,cx+90+12*np.sin(j+t*4)+q,y+q),outline=(255,255,255),width=3)
        else:  # duikboot met lichtbundel
            l=Image.new('RGBA',(W,H));ld=ImageDraw.Draw(l);ld.polygon([(cx-30,cy+30),(cx+30,cy+30),(cx+230,cy+420),(cx-230,cy+420)],fill=(255,245,180,60));im.paste(l,(0,0),l);d=ImageDraw.Draw(im)
            d.rounded_rectangle((cx-105,cy-50,cx+105,cy+50),50,fill=(255,190,50));d.rectangle((cx-28,cy-85,cx+28,cy-45),fill=(230,160,30));d.ellipse((cx-34,cy-34,cx+34,cy+34),fill=(130,215,245),outline=(60,60,70),width=7)
            w=30*abs(np.sin(t*20));d.ellipse((cx+104,cy-w,cx+122,cy+w),fill=(190,190,200))
        for dm,lab in it.get('marks',[]):
            y=cy+(dm-m)/D*TOT
            if TOP+520<y<1330:
                d.line((40,y,W-40,y),fill=(255,255,255),width=4);R.text(d,(45,y-32),f'{lab} ({dm:,} m)',R.F(36),(255,255,255),'lm',5)
        if not it.get('intro'):R.text(d,(W-45,400),f'{int(round(m)):,} m',R.F(92),(255,255,255),'rm',9)
        R.overlay(im,cfg,it,seen,t);p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0
def astro(d,x,y,s,air):
    # y = voeten, s = lichaamslengte in px
    c=(240,242,248);k=.0 if not air else .12;w=max(2,int(s*.13))
    for q in(-1,1):
        d.line((x+q*s*.07,y-s*.45,x+q*s*(.11+k),y-s*.2,x+q*s*(.11+k*.3),y),fill=c,width=w,joint='curve')
        d.line((x+q*s*.14,y-s*.72,x+q*s*(.27+k*.5),y-s*(.5 if not air else .88)),fill=c,width=max(2,int(s*.1)))
    d.rounded_rectangle((x-s*.17,y-s*.78,x+s*.17,y-s*.4),s*.07,fill=c);d.rectangle((x-s*.08,y-s*.66,x+s*.08,y-s*.54),fill=(255,90,60))
    d.ellipse((x-s*.17,y-s*1.06,x+s*.17,y-s*.72),fill=c);d.ellipse((x-s*.12,y-s*1.0,x+s*.12,y-s*.79),fill=(45,65,105))
def jump(cfg,it,seen,out):
    g,col,sky=it['jump'],it['ground'],it['sky'];n=round(it['dur']*R.FPS);p=R.enc(out);v=(2*9.81*.5)**.5;esc=g<.01
    h=v*v/2/g;air=2*v/g;px=150 if esc else min(270,830/(h+2.1));gy=1270;x0=600;rng=np.random.default_rng(int(g*1e6)+3)
    span=it['dur']-1.5;sp=1 if esc else max(1,air/span)
    stars=[(rng.integers(0,W),rng.integers(TOP,1300),rng.integers(1,4)) for _ in range(130)];cr=[(rng.uniform(0,W),rng.uniform(30,560),rng.uniform(30,110)) for _ in range(16)]
    base=grad(sky,mix(sky,(255,255,255),.1));d=ImageDraw.Draw(base)
    for x,y,r in stars:d.ellipse((x-r,y-r,x+r,y+r),fill=(225,225,235))
    for i in range(n):
        t=i/R.FPS;u=max(0,t-.8)*sp
        if esc:z=v*u
        else:
            u=u%(air+.7*sp);z=max(0,v*u-g*u*u/2);tt=min(u,air)
        im=base.copy();d=ImageDraw.Draw(im);cam=max(0,z*px-480) if esc else 0;G=gy+cam
        d.ellipse((-900,G-20,W+900,G+2600),fill=tuple(col))
        for x,y,r in cr:d.ellipse((x-r,G+y,x+r,G+y+r*.45),fill=mix(col,(0,0,0),.22))
        if not it.get('intro'):
            y=G-.5*px;
            if y<1500 and not esc:
                for x in range(420,W,44):d.line((x,y,x+24,y),fill=(120,220,255),width=6)
                R.text(d,(410,y),'JUMP ON EARTH',R.F(32),(120,220,255),'rm',5)
        s=1.75*px*(max(.22,1/(1+z*.1)) if esc else 1);astro(d,x0+(20*np.sin(u) if esc else 0),G-z*px,s,z>.02)
        if not it.get('intro'):
            R.text(d,(W-45,400),f'{z:.1f} m',R.F(92),(255,255,255),'rm',9)
            R.text(d,(W-45,490),'NOT COMING BACK' if esc and u>2 else f'AIR TIME {(u if esc else tt):.1f} s',R.F(40),(255,220,60),'rm',6)
            if sp>1.05:R.text(d,(W-45,550),f'{sp:.1f}x speed',R.F(32),(200,200,210),'rm',5)
        R.overlay(im,cfg,it,seen,t);p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0

def moon(cfg,it,seen,out):
    """Een hemellichaam op de plek van de maan. moon = middellijn in maan-middellijnen; >300 = de zon."""
    k,c=it['moon'],it['col'];n=round(it['dur']*R.FPS);p=R.enc(out);MP=26;rng=np.random.default_rng(5)
    base=grad((4,7,24),(38,52,98));d=ImageDraw.Draw(base)
    for _ in range(190):
        x,y,r=rng.integers(0,W),rng.integers(TOP,1250),rng.integers(1,4);d.ellipse((x-r,y-r,x+r,y+r),fill=(215,220,240))
    fg=Image.new('RGBA',(W,H));f=ImageDraw.Draw(fg);xs=np.arange(0,W+20,20)
    f.polygon([(0,H)]+[(int(x),1330-90*abs(np.sin(x*.006+1))-40*np.sin(x*.017)) for x in xs]+[(W,H)],fill=(17,24,46,255))
    f.polygon([(0,H)]+[(int(x),1530+25*np.sin(x*.008)) for x in xs]+[(W,H)],fill=(8,12,24,255))
    f.polygon([(150,1535),(150,1440),(225,1385),(300,1440),(300,1535)],fill=(5,8,16,255));f.rectangle((205,1462,245,1500),fill=(255,205,90,255))
    for x,h in((60,150),(350,190),(880,230),(980,170)):f.polygon([(x-48,1550),(x,1550-h),(x+48,1550)],fill=(4,9,16,255))
    m=R.ball(300,(215,215,210),31);b=m if it.get('intro') else (R.ball(1000,c,2) if k>300 else R.planet(1000,c,it['rank'],it.get('bands',0),it.get('ring',0)));pad=2.2 if it.get('ring') else 1
    for i in range(n):
        t=i/R.FPS;im=base.copy();cx,cy=640,960
        if it.get('intro'):R.paste(im,m,cx,1130,60+8*t)
        else:
            e=R.ease((t-.5)/(1.6 if k<300 else it['dur']*.62));q=np.exp(e*np.log(k));rad=MP/2*q
            R.paste(im,b if e>.02 else m,cx-60*e,cy,rad*(pad if e>.02 else 1))
        if k>300 and not it.get('intro'):
            im=Image.blend(im,Image.new('RGB',(W,H),(255,120,20)),.45*e);d=ImageDraw.Draw(im)
        im.paste(fg,(0,0),fg);d=ImageDraw.Draw(im)
        if k>300 and not it.get('intro') and e>.75:im=Image.blend(im,Image.new('RGB',(W,H),(255,190,60)),min(.8,(e-.75)*3.4));d=ImageDraw.Draw(im)
        if not it.get('intro'):R.text(d,(W-45,400),'OUR MOON' if e<.02 else f'{q:,.0f}x' if q>=10 else f'{q:.1f}x',R.F(80),(255,255,255),'rm',9)
        R.overlay(im,cfg,it,seen,t);p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0
