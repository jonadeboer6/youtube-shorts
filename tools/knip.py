"""Knipt een ingesproken opname in stukken: python knip.py opname config.json uit.json tempo grens1 grens2 ...
Grenzen (sec) staan tussen intro en items, in afspeelvolgorde."""
import sys,json,os,subprocess
a,c,o,tempo,*g=sys.argv[1:];d=json.load(open(c));o=os.path.abspath(o);g=[0]+[float(x) for x in g]+[None]
it={i['rank']:i for i in d['items']};seq=[d['intro']]+[it[r] for r in d['order']];assert len(g)==len(seq)+1
d['intro']['rank']=0
for i,s,e in zip(seq,g,g[1:]):
    w=f"{o}.{i['rank']}.wav";trim=f"atrim={s}"+(f":{e}" if e else "")
    sil="silenceremove=start_periods=1:start_threshold=-40dB"
    subprocess.run(['ffmpeg','-v','error','-y','-i',a,'-af',f"{trim},asetpts=N/SR/TB,{sil},areverse,{sil},areverse,atempo={tempo}",'-ac','1','-ar','44100',w],check=True)
    n=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',w]))
    i['voice']=w;i['dur']=round(n+(.4 if i['rank'] else .3)+(.4 if i['rank']==1 else 0),2);print(i['rank'],i['dur'])
json.dump(d,open(o,'w'))
