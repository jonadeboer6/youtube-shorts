"""python stem.py script.json uitmap  -> stem.wav + tijden.json (regels en woorden). Nodig: MODELS=map met kokoro-bestanden"""
import sys,json,os,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
M=os.environ['MODELS'];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
L=json.load(open(sys.argv[1]));o=sys.argv[2];os.makedirs(o,exist_ok=True);x=[np.zeros(int(.08*24000))];t=.08;out=[]
def trim(a):
    i=np.where(abs(a)>.012)[0];return a[max(0,i[0]-300):i[-1]+900]
for id,s in L:
    a,sr=k.create(s,voice=os.environ.get('STEM','am_michael'),speed=1.2,lang='en-us');a=trim(a);d=len(a)/sr
    out.append(dict(id=id,text=s,a=round(t,3),b=round(t+d,3)));gap=.30 if id in('wait','shallow','leave','wider') else .13
    x+=[a,np.zeros(int(gap*sr))];t+=d+gap
x.append(np.zeros(int(.7*sr)));x=np.concatenate(x);sf.write(o+'/stem.wav',x,sr)
import whisper
m=whisper.load_model(os.environ.get('WHISPER','base.en'),download_root=M);r=m.transcribe(o+'/stem.wav',word_timestamps=True,fp16=False,initial_prompt=' '.join(s for _,s in L))
W=[dict(w=w['word'].strip(),a=round(float(w['start']),3),b=round(float(w['end']),3)) for g in r['segments'] for w in g['words']]
json.dump(dict(dur=round(len(x)/sr,3),lines=out,words=W),open(o+'/tijden.json','w'),indent=0);print(len(x)/sr);[print(l['id'],l['a'],l['b']) for l in out];print(' '.join(f"{w['w']}@{w['a']}" for w in W))
