"""Vindt zelf de knippunten ("Number four...") en knipt: python auto_knip.py opname config.json uit.json [tempo]"""
import sys,os,re,subprocess,json,whisper,torch
torch.set_num_threads(2)
a,c,o=sys.argv[1:4];t=(sys.argv[4:]or['1.08'])[0]
e=subprocess.run(['ffmpeg','-hide_banner','-i',a,'-af','silencedetect=n=-38dB:d=0.25','-f','null','-'],capture_output=True,text=True).stderr
s=[(float(x)+float(y))/2 for x,y in zip(re.findall(r'silence_start: ([\d.]+)',e),re.findall(r'silence_end: ([\d.]+)',e))]
r=whisper.load_model('small',download_root=os.environ['MODELS']+'/m').transcribe(a,fp16=False,beam_size=1,language='en',word_timestamps=True)
w=[x for g in r['segments'] for x in g['words']];print(r['text']);g=[]
for i,x in enumerate(w):
    if re.sub(r'\W','',x['word']).lower()=='number':
        b=w[i-1] if w[i-1]['word'].strip().lower().strip(',.')=='and' else x
        g.append(min(s,key=lambda q:abs(q-b['start'])))
n=len(json.load(open(c))['items']);assert len(g)==n and g==sorted(set(g)),f'verwacht {n} knippunten, vond {g}'
subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'knip.py'),a,c,o,t,*map(str,g)],check=True)
