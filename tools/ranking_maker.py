"""Ranking-Short maker (1080x1920). Gebruik: python ranking_maker.py config.json uit.mp4
Item: {"rank":1,"name":"..","clip":"pad.mp4","start":0,"dur":5,"note":".."}  of "star":[verhouding,[r,g,b]]
"order" = afspeelvolgorde; standaard geschud met #1 als laatste."""
import json,sys,os,random,subprocess,tempfile
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,TOP=1080,1920,30,300
HERE=os.path.dirname(os.path.abspath(__file__))
F=lambda s:ImageFont.truetype(os.path.join(HERE,'font.ttf'),s)
COL={1:(255,60,60),2:(255,150,30),3:(255,220,40),4:(90,220,110),5:(80,190,255),6:(170,130,255),7:(255,130,210)}
def fit(t,size,w):
    while F(size).getlength(t)>w:size-=2
    return F(size)
def ease(x):x=min(1,max(0,x));return x*x*(3-2*x)
def text(d,xy,t,f,c,a='mm',s=7):d.text(xy,t,font=f,fill=c,anchor=a,stroke_width=s,stroke_fill=(0,0,0))
def ball(n,col,seed):
    g=np.random.default_rng(seed);tex=np.zeros((n,n))
    for k,a in((5,.5),(14,.3),(45,.2)):
        im=Image.fromarray((g.random((k,k))*255).astype('uint8')).resize((n,n),3);tex+=a*np.asarray(im)/255
    y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j];r=np.sqrt(x*x+y*y);mu=np.sqrt(np.clip(1-r*r,0,1))
    l=(.35+.65*mu)*(.65+.75*tex);c=np.array(col)[None,None]*l[...,None]+70*(mu**2*tex)[...,None]
    al=np.clip((1-r)*n/3,0,1)*255
    return Image.fromarray(np.dstack([np.clip(c,0,255),al]).astype('uint8'))
def hole(n,col,seed):
    # zwart gat: schaduw met gloeiende ring, straal van de schaduw = 1/1.0 van de bal
    y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j];r=np.sqrt(x*x+y*y);a=np.arctan2(y,x)
    g=np.exp(-((r-.93)/.035)**2)*(.75+.35*np.sin(a+1))+.25*np.exp(-((r-.86)/.05)**2)
    c=np.array(col)[None,None]*g[...,None]*1.3+120*(g**3)[...,None]
    return Image.fromarray(np.dstack([np.clip(c,0,255),np.clip((1-r)*n/3,0,1)*255]).astype('uint8'))
def rgba(c,al):return Image.fromarray(np.dstack([np.clip(c,0,255),np.clip(al,0,1)*255]).astype('uint8'))
def galaxy(n,col,seed):
    y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j];yy=y*1.9+x*.35;r=np.sqrt(x*x+yy*yy);a=np.arctan2(yy,x)
    arm=.5+.5*np.cos(2*a-9*np.log(r+.06));g=np.random.default_rng(seed).random((n,n))
    b=np.exp(-r*2.6)*(.35+.9*arm)+1.3*np.exp(-(r/.13)**2)+(g>.992)*.5*np.exp(-r*2);b*=np.clip((1-r)*4,0,1)
    return rgba(np.array(col)*b[...,None]*1.5+110*np.exp(-(r/.16)**2)[...,None],b*1.6)
def web(n,col,seed,edge=False):
    # kosmisch web: heldere draden tussen willekeurige knopen
    g=np.random.default_rng(seed);im=Image.new('L',(n,n));d=ImageDraw.Draw(im);m=420 if edge else 170
    q=np.sqrt(g.random(m))*.96;a=g.random(m)*6.283;P=np.c_[q*np.cos(a),q*np.sin(a)*(1 if edge else .62)]
    for i,p in enumerate(P):
        for j in np.argsort(((P-p)**2).sum(1))[1:4]:
            u,v=((p+1)*n/2),((P[j]+1)*n/2);d.line((*u,*v),fill=int(g.integers(50,130)),width=3)
    for p in P:
        u=(p+1)*n/2;k=g.uniform(2,8);d.ellipse((*(u-k),*(u+k)),fill=255)
    from PIL import ImageFilter
    v=np.asarray(im)/255.+1.6*np.asarray(im.filter(ImageFilter.GaussianBlur(9)))/255.
    y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j];rr=np.sqrt(x*x+y*y);al=v
    c=np.array(col)*v[...,None]*1.3
    if edge:
        ring=np.exp(-((rr-.975)/.012)**2);c=c+np.array((150,200,255))*ring[...,None];al=np.maximum(al,ring);c+=np.array((22,14,48));al=np.maximum(al,.9*(rr<.98))
    return rgba(c,al)
def jets(n,col,seed):
    # radiosterrenstelsel: kleine kern met twee stralen en lobben
    y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j];t=np.zeros((n,n));g=np.random.default_rng(seed)
    for k in(9,26,70):t+=np.asarray(Image.fromarray((g.random((k,k))*255).astype('uint8')).resize((n,n),3))/255/3
    u=x*.94+y*.34;v=-x*.34+y*.94;a=abs(u);w=.03+.2*np.clip(a-.35,0,1)
    b=np.exp(-(v/w)**2)*np.clip((.97-a)*7,0,1)*(.35+.9*np.clip(a-.2,0,1))*(.35+1.3*t);k=np.exp(-((u/.05)**2+(v/.09)**2))
    return rgba(np.array(col)*b[...,None]*1.5+np.array((255,240,210))*k[...,None],b*1.5+k)
def planet(n,col,seed,bands=0,ring=0):
    g=np.random.default_rng(seed);y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j];k=2.2 if ring else 1;X,Y=x*k,y*k;r=np.sqrt(X*X+Y*Y)
    z=np.sqrt(np.clip(1-r*r,0,1));t=1+(bands*.16*np.sin(Y*17+.5*np.sin(X*5))+bands*.09*np.sin(Y*41+1))
    l=np.clip(.12+1.0*(-.45*X-.35*Y+.8*z),.08,1.2);c=np.array(col)*(t*l)[...,None];al=np.clip((1-r)*n/3/k,0,1)
    if ring:
        q=np.sqrt(X*X+(Y*3.6-X*.9)**2);m=((q>1.25)&(q<2.1)&~((q>1.72)&(q<1.8)))*(.65+.25*np.sin(q*38));front=(Y*3.6-X*.9)>0
        f=m*np.where((r<1)&~front,0,1);c=c*(1-f)[...,None]+np.array((225,205,165))*f[...,None];al=np.maximum(al,f)
    return rgba(c,al)
def earth(n):
    b=ball(n,(70,130,235),4);t=np.asarray(ball(n,(255,255,255),12)).astype(float)[...,0]
    y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j];mu=np.sqrt(np.clip(1-x*x-y*y,0,1));land=(t/(.35+.65*mu)/255>1.13);a=np.asarray(b).astype(float).copy()
    a[...,:3]=np.where(land[...,None],np.array((70,165,80))*(.4+.7*mu)[...,None],a[...,:3]*.9);return Image.fromarray(np.clip(a,0,255).astype('uint8'))
def look(it,n=1100):
    R,c=it['star'];s=it['rank'];k=it.get('look') or('hole' if it.get('hole') else 'ball')
    return {'ball':ball,'hole':hole,'galaxy':galaxy,'web':web,'jets':jets}[k](n,c,s) if k in('ball','hole','galaxy','web','jets') else web(n,c,s,True) if k=='universe' else planet(n,c,s,it.get('bands',0),it.get('ring',0))
def paste(im,b,x,y,r):
    # alleen het zichtbare deel schalen
    n=b.width;k=n/(2*r);x0,y0=max(0,x-r),max(TOP,y-r);x1,y1=min(W,x+r),min(H,y+r)
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1))
    if x1-x0<1 or y1-y0<1:return
    p=b.resize((x1-x0,y1-y0),2,box=(max(0,(x0-x+r)*k),max(0,(y0-y+r)*k),min(n,(x1-x+r)*k),min(n,(y1-y+r)*k)))
    im.paste(p,(x0,y0),p)
def overlay(im,cfg,it,seen,t):
    d=ImageDraw.Draw(im);d.rectangle((0,0,W,TOP),fill=(0,0,0))
    a,b=cfg['title'];f=fit(max(a,b,key=len),104,W-90)
    d.text((W/2,95),a,font=f,fill='white',anchor='mm');d.text((W/2,212),b,font=f,fill=tuple(cfg.get('color',(0,229,200))),anchor='mm')
    for i,x in enumerate(sorted(cfg['items'],key=lambda x:x['rank'])):
        r=x['rank'];y=375+i*88;text(d,(45,y),f'{r}.',F(62),COL[r],'lm')
        if r in seen or(r==it['rank'] and t>.5):
            text(d,(135,y),x['name'],F(int(46+14*max(0,1-(t-.5)*4)) if r==it['rank'] else 46),'white','lm',6)
    if it.get('intro'):
        k=.8+.2*ease(t*5)
        text(d,(W/2,880),"TODAY WE'RE RANKING",fit("TODAY WE'RE RANKING",int(84*k),W-110),'white',s=9)
        text(d,(W/2,1010),it['intro'].upper(),fit(it['intro'].upper(),int(124*k),W-110),tuple(cfg.get('color',(0,229,200))),s=11)
    if it.get('note') and t>1.6:
        for j,l in enumerate(it['note'].split('\n')):text(d,(W/2,1370+j*72),l,fit(l,58,W-110),'white')
def star(cfg,it,seen,out):
    R,col=it['star'];n=round(it['dur']*FPS);b=look(it);pad=2.2 if it.get('ring') else 1;ref=cfg.get('ref','sun');sun={'sun':lambda:ball(700,(255,205,70),99),'earth':lambda:earth(700),'milky':lambda:galaxy(700,(190,190,255),7)}[ref]()
    g=np.random.default_rng(it['rank']);bg=np.zeros((H,W,3),'uint8');ys,xs=g.integers(TOP,H,500),g.integers(0,W,500);bg[ys,xs]=g.integers(60,230,(500,1));bg=Image.fromarray(bg)
    p=enc(out)
    for i in range(n):
        t=i/FPS;e=ease((t-.5)/(it['dur']*.5));s=np.exp((1-e)*np.log(230)+e*np.log(420/R))
        im=bg.copy();sx=(1-e)*430+e*75;cy=1040;bx=sx+s*(1+R)+12
        if it.get('intro'):paste(im,b,W/2,960,(380+60*t)*(1.5 if pad>1 else 1));overlay(im,cfg,it,seen,t);p.stdin.write(im.tobytes());continue
        paste(im,b,bx,cy,s*R*pad*(1+.004*np.sin(t*5)));paste(im,sun,sx,cy,max(3,s))
        d=ImageDraw.Draw(im);ly=min(cy+max(3,s)+60,1285);text(d,(max(sx,135),ly),{'sun':'OUR SUN','earth':'EARTH','milky':'MILKY WAY'}[ref],F(38),(255,215,90),s=5)
        overlay(im,cfg,it,seen,t);p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0
def enc(out):return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-threads','1','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
def clip(cfg,it,seen,out):
    h=H-TOP;n=round(it['dur']*FPS)
    q=subprocess.Popen(['ffmpeg','-v','error','-ss',str(it.get('start',0)),'-i',it['clip'],'-vf',f'fps={FPS},scale={W}:{h}:force_original_aspect_ratio=increase,crop={W}:{h},tpad=stop=-1:stop_mode=clone','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    p=enc(out)
    for i in range(n):
        raw=q.stdout.read(W*h*3);assert len(raw)==W*h*3,'clip onleesbaar: '+it['clip']
        im=Image.new('RGB',(W,H));im.paste(Image.frombytes('RGB',(W,h),raw),(0,TOP));overlay(im,cfg,it,seen,i/FPS);p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0;assert q.wait()==0
def job(a):
    import scenes,scenes2,scenes3
    next(f for k,f in(('star',star),('depth',scenes.depth),('jump',scenes.jump),('moon',scenes.moon),('orbit',scenes2.orbit),('tall',scenes2.tall),('rock',scenes3.rock),('clip',clip)) if k in a[1])(*a)
def audio(cfg,items,path):
    sr=44100;parts=[]
    for it in items:
        n=round(it['dur']*sr);t=np.arange(n)/sr;a=np.zeros(n)
        if 'clip' in it:
            r=subprocess.run(['ffmpeg','-v','error','-ss',str(it.get('start',0)),'-i',it['clip'],'-t',str(it['dur']),'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
            x=np.frombuffer(r,'f4')[:n];a[:len(x)]=.8*x
        else:
            a+=.10*np.sin(2*np.pi*55*t)+.07*np.sin(2*np.pi*82.4*t)*(1+.4*np.sin(3*t))
            ns=np.cumsum(np.random.default_rng(1).normal(size=n));ns-=np.convolve(ns,np.ones(400)/400,'same');ns/=abs(ns).max()
            a+=.35*ns*np.exp(-((t-1.3)/.6)**2)
            h=it['dur']*.5+.3;u=np.clip(t-h,0,None);a+=(t>h)*.6*np.sin(2*np.pi*(38*u+9*(1-np.exp(-6*u))))*np.exp(-2.5*u)
        u=np.clip(t-.5,0,None);a+=(t>.5)*.22*np.sin(2*np.pi*880*u)*np.exp(-14*u)
        if it.get('voice'):
            r=subprocess.run(['ffmpeg','-v','error','-i',it['voice'],'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout
            v=np.frombuffer(r,'f4');o=int(.25*sr);v=v[:n-o];a*=.3;a[o:o+len(v)]+=.9*v/max(.01,abs(v).max())
        f=np.minimum(1,np.minimum(t,t[::-1])/.02);parts.append(a*f)
    x=np.clip(np.concatenate(parts),-1,1);(x*30000).astype('<i2').tofile(path)
def main(c,out):
    cfg=json.load(open(c));its={x['rank']:x for x in cfg['items']}
    if 'order' not in cfg:o=[r for r in its if r!=1];random.shuffle(o);cfg['order']=o+[1]
    assert sorted(cfg['order'])==sorted(its),'order klopt niet met de items'
    seq=[its[r] for r in cfg['order']];print('volgorde',cfg['order'])
    k=0
    if cfg.get('intro'):
        # intro gebruikt het beeld van het eerste item (clip) of van #1 (animatie)
        b=seq[0] if 'clip' in seq[0] else its[1]
        seq.insert(0,{**{x:b[x] for x in('clip','start','star','hole','depth','kind','jump','ground','sky','look','bands','ring','moon','col','orbit','tall','cols','rock','seed','rough','craters','ref','refh','refc','refn','heat') if x in b},'dur':2.5,**cfg['intro'],'rank':0,'name':'','intro':cfg['intro']['text']});k=1
    with tempfile.TemporaryDirectory() as T:
        fs=[f'{T}/{i}.mp4' for i in range(len(seq))]
        with ProcessPoolExecutor(4) as p:list(p.map(job,[(cfg,it,set(cfg['order'][:max(0,i-k)]),fs[i]) for i,it in enumerate(seq)]))
        open(T+'/l','w').write(''.join(f"file '{f}'\n" for f in fs));audio(cfg,seq,T+'/a')
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',T+'/l','-f','s16le','-ar','44100','-ac','1','-i',T+'/a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','44100','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True)
if __name__=='__main__':main(*sys.argv[1:3])
