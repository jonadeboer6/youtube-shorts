"""python eigen_stem.py opname.mp3 script.json uitmap [snelheid] - ingesproken stem: pauzes korter, iets sneller, tijd per regel en woord"""
import sys,json,os,re,subprocess as sp,difflib,numpy as np,soundfile as sf
f,scr,o=sys.argv[1:4];v=float(sys.argv[4]) if len(sys.argv)>4 else 1.0;os.makedirs(o,exist_ok=True);sr=48000
raw=sp.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout;x=np.frombuffer(raw,'<f4').copy();x*=.7/abs(x).max()
h=sr//100;n=len(x)//h;e=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1));stil=e<.012;out=[];i=0;MAX=26   # langste pauze voor het versnellen: 0,26 s
while i<n:
    j=i
    while j<n and stil[j]==stil[i]:j+=1
    a=x[i*h:j*h]
    if stil[i] and j-i>MAX:
        k=(6 if i==0 else MAX)*h//2;a=np.concatenate([a[:k],a[-k:]]) if i else a[-k*2:]
        if i:w=min(240,k);a[k-w:k]*=np.linspace(1,0,w);a[k:k+w]*=np.linspace(0,1,w)
    out.append(a);i=j
y=np.concatenate(out+[np.zeros(int(.6*sr*v),'f4')]);sf.write(o+'/kort.wav',y,sr)
sp.run(['ffmpeg','-v','error','-y','-i',o+'/kort.wav','-af',f'rubberband=tempo={v}:formant=preserved:pitchq=quality' if v!=1 else 'anull','-ar',str(sr),o+'/stem.wav'],check=True)
import whisper
J={'nineteen oh four':'1904','nineteen twenty five':'1925','nineteen forty two':'1942','Seven thousand tons':'7,000 tons','Thirty two runners':'32 runners','nineteen eighty':'1980','nineteen seventy':'1970','sixteen twenty eight':'1628','nineteen thirty two':'1932','Three hundred and thirty three':'333','twenty five hundred':'2,500','Twenty thousand':'20,000','Thirty men':'30 men','thirty people':'30 people'}
def jr(s):
    for a,b in J.items():s=s.replace(a,b)
    return s
L=[(i,jr(s)) for i,s in json.load(open(scr))];m=whisper.load_model(os.environ.get('WHISPER','small.en'),download_root=os.environ['MODELS'])
r=m.transcribe(o+'/stem.wav',word_timestamps=True,fp16=False,condition_on_previous_text=False,initial_prompt=' '.join(s for _,s in L))
H=[(w['word'].strip(),float(w['start']),float(w['end'])) for g in r['segments'] for w in g['words']]
P=[(w,id) for id,s in L for w in s.split()];nm=lambda s:re.sub(r'\W','',s.lower())
T=[None]*len(P)
for a,b,c in difflib.SequenceMatcher(None,[nm(p[0]) for p in P],[nm(q[0]) for q in H],autojunk=False).get_matching_blocks():
    for k in range(c):T[a+k]=H[b+k][1:]
print('niet herkend:',[p[0] for p,t in zip(P,T) if t is None],'| gehoord:',' '.join(q[0] for q in H))
i=0
while i<len(P):
    if T[i] is None:
        j=i
        while j<len(P) and T[j] is None:j+=1
        a=T[i-1][1] if i else 0;b=T[j][0] if j<len(P) else a+.4*(j-i)
        for k in range(i,j):T[k]=(a+(b-a)*(k-i)/(j-i),a+(b-a)*(k-i+1)/(j-i))
        i=j
    i+=1
# begin van elke regel vastzetten op het echte begin van het geluid
z=sf.read(o+'/stem.wav')[0];q=len(z)//h;st=np.sqrt((z[:q*h].reshape(q,h)**2).mean(1))<.012;runs=[];i=0
while i<q:
    j=i
    while j<q and st[j]==st[i]:j+=1
    if st[i] and j-i>=13:runs.append((i/100,j/100))
    i=j
for k in range(1,len(P)):
    if P[k][1]!=P[k-1][1]:
        c=[r for r in runs if r[1]>T[k][0]-.35 and r[0]<T[k][0]+.7]
        if c:
            r=min(c,key=lambda r:abs(r[1]-T[k][0]));T[k]=(r[1]-.02,max(T[k][1],r[1]+.12));T[k-1]=(min(T[k-1][0],r[0]-.1),r[0]+.02)
            if k+1<len(P) and T[k+1][0]<T[k][1]:T[k+1]=(T[k][1],max(T[k+1][1],T[k][1]+.12))
W=[dict(w=p[0],l=p[1],a=round(t[0],3),b=round(t[1],3)) for p,t in zip(P,T)];D=len(sf.read(o+'/stem.wav')[0])/sr
Z=[dict(id=id,text=s,a=min(w['a'] for w in W if w['l']==id),b=max(w['b'] for w in W if w['l']==id)) for id,s in L];Z[0]['a']=min(Z[0]['a'],.1)
json.dump(dict(dur=round(D,3),lines=Z,words=W),open(o+'/tijden.json','w'));print(round(D,2),*[(z['id'],z['a'],z['b']) for z in Z])
