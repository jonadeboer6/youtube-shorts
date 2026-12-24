"""Maakt voice-over per item: python stem.py config.json uit.json [stem]"""
import sys,json,os,soundfile as sf
from kokoro_onnx import Kokoro
M=os.environ['MODELS'];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
c=json.load(open(sys.argv[1]));o=os.path.abspath(sys.argv[2])
if c.get('intro'):c['intro']['rank']=0
for i in ([c['intro']] if c.get('intro') else [])+c['items']:
    a,sr=k.create(i['say'],voice=(sys.argv[3:]or['am_michael'])[0],speed=1.12 if i['rank'] else 1.25,lang='en-us')
    i['voice']=f"{o}.{i['rank']}.wav";sf.write(i['voice'],a,sr);i['dur']=round(max(4.5 if i['rank'] else 1.5,len(a)/sr+(.6 if i['rank'] else .4)),2);print(i['rank'],i['dur'])
json.dump(c,open(o,'w'))
