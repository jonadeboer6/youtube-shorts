"""python schat.py script.json tijden.json - geschatte tijden zonder opname, alleen voor proefbeelden"""
import json,sys
J={'nineteen oh four':'1904','nineteen twenty five':'1925','nineteen forty two':'1942','Seven thousand tons':'7,000 tons','Thirty two':'32'}
t=0;L=[];W=[]
for i,s in json.load(open(sys.argv[1])):
    for a,b in J.items():s=s.replace(a,b)
    a=t
    for w in s.split():
        d=.11+.042*len(w)+(.35 if w[-1] in '.?!' else .15 if w[-1]==',' else 0)*0;W.append(dict(w=w,l=i,a=round(t,3),b=round(t+d,3)));t+=d+(.32 if w[-1] in '.?!' else .16 if w[-1]==',' else 0)
    L.append(dict(id=i,text=s,a=round(a,3),b=round(t-.3,3)))
json.dump(dict(dur=round(t+.5,3),lines=L,words=W),open(sys.argv[2],'w'));print(t)
