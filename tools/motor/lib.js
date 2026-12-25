// Tekenhulp voor alle video's (canvas 2D)
const W=1080,H=1920,TAU=Math.PI*2;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ease=x=>{x=clamp(x);return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k,outBack=x=>{x=clamp(x);const c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const rgb=(c,a=1)=>`rgba(${c[0]|0},${c[1]|0},${c[2]|0},${a})`;
const cache={};const memo=(k,f)=>cache[k]??=f();
function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c}
function noiseField(w,h,seed,ks=[4,9,20,44,96]){ // fbm, naadloos in x
 const o=new Float32Array(w*h);let a=1,s=0;for(const k of ks){const r=rng(seed*97+k),ky=Math.max(2,Math.round(k*h/w)),g=new Float32Array(k*(ky+1)).map(r);s+=a;
 for(let y=0;y<h;y++){const v=y/h*ky,j=Math.min(ky-1,v|0),fy=ease(v-j);for(let x=0;x<w;x++){const u=x/w*k,i=u|0,fx=ease(u-i),i2=(i+1)%k;o[y*w+x]+=a*mix(mix(g[j*k+i],g[j*k+i2],fx),mix(g[(j+1)*k+i],g[(j+1)*k+i2],fx),fy)}}a*=.55}
 for(let i=0;i<o.length;i++)o[i]/=s;return o}
function texture(key,fn,seed=1,w=1024,h=512,ks){return memo('t'+key,()=>{const n=noiseField(w,h,seed,ks),d=new Uint8ClampedArray(w*h*3);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const c=fn(x/w,y/h,n[y*w+x],n[y*w+(x+311)%w]);const i=(y*w+x)*3;d[i]=c[0];d[i+1]=c[1];d[i+2]=c[2]}return{d,w,h}})}
function sphere(g,tex,x,y,R,rot,{tilt=0,light=[-.55,-.4,.73],amb=.05,rim=null,emis=0,q=1}={}){ // gedraaide, belichte bol
 const r=Math.max(4,Math.min(420,Math.round(R*q))),n=2*r;const c=memo('sc'+r,()=>off(n,n,()=>{})),k=c.getContext('2d'),im=k.createImageData(n,n),D=im.data,ct=Math.cos(tilt),st=Math.sin(tilt);
 for(let j=0;j<n;j++){const Y=(j+.5)/r-1;for(let i=0;i<n;i++){const X=(i+.5)/r-1,q2=X*X+Y*Y;if(q2>1.01)continue;const Z=Math.sqrt(Math.max(0,1-q2)),a=X*ct+Y*st,b=-X*st+Y*ct;
 let u=(Math.atan2(a,Z)/TAU+rot)%1;if(u<0)u++;const v=Math.asin(clamp(b,-1,1))/Math.PI+.5,p=((v*(tex.h-1)|0)*tex.w+(u*tex.w|0))*3,l=emis?emis*(.45+.55*Z):amb+1.12*Math.max(0,X*light[0]+Y*light[1]+Z*light[2]),e=(j*n+i)*4,f=rim?Math.pow(1-Z,3)*(emis?1:.25+.9*Math.max(0,X*light[0]+Y*light[1]+Z*light[2])):0;
 D[e]=tex.d[p]*l+(rim?rim[0]*f:0);D[e+1]=tex.d[p+1]*l+(rim?rim[1]*f:0);D[e+2]=tex.d[p+2]*l+(rim?rim[2]*f:0);D[e+3]=255*clamp((1-Math.sqrt(q2))*r+.5)}}
 k.putImageData(im,0,0);g.imageSmoothingQuality='high';g.drawImage(c,x-R,y-R,2*R,2*R)}
function glow(g,x,y,r,c,a=1){const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,rgb(c,a));q.addColorStop(.35,rgb(c,a*.38));q.addColorStop(1,rgb(c,0));g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r)}
function vgrad(g,st,y0=0,y1=H){const q=g.createLinearGradient(0,y0,0,y1);st.forEach(([p,c])=>q.addColorStop(p,c));g.fillStyle=q;g.fillRect(0,y0,W,y1-y0)}
function nebula(key,base,cols,seed,stars=420){return memo('n'+key,()=>off(W,H,(g)=>{const w=270,h=480,a=noiseField(w,h,seed,[3,6,13,28]),b=noiseField(w,h,seed+5,[3,7,15,30]);const s=off(w,h,k=>{const im=k.createImageData(w,h);for(let i=0;i<w*h;i++){const p=Math.max(0,a[i]-.46)*2.6,q=Math.max(0,b[i]-.48)*2.6;for(let z=0;z<3;z++)im.data[i*4+z]=base[z]+cols[0][z]*p+cols[1][z]*q;im.data[i*4+3]=255}k.putImageData(im,0,0)});g.imageSmoothingQuality='high';g.drawImage(s,0,0,W,H);const r=rng(seed);for(let i=0;i<stars;i++){const v=r();g.fillStyle=`rgba(255,255,255,${.25+.75*v*v})`;g.beginPath();g.arc(r()*W,r()*H,.7+1.7*v**6,0,TAU);g.fill()}}))}
function T(g,s,x,y,z,c='#fff',{a='center',o=.13,max=W-80,alpha=1}={}){g.save();g.globalAlpha*=alpha;g.font=z+'px F';const w=g.measureText(s).width;if(w>max){z*=max/w;g.font=z+'px F'}g.textAlign=a;g.textBaseline='middle';g.lineJoin='round';if(o){g.strokeStyle='rgba(0,0,0,.92)';g.lineWidth=z*o*2;g.strokeText(s,x,y)}g.fillStyle=c;g.fillText(s,x,y);g.restore()}
function rr(g,x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
const nf=n=>Math.round(n).toLocaleString('en-US');
const RC=['','#ff4b4b','#ff9a2e','#ffdc32','#5fe07a','#55c0ff'];
// kop + lijst in verschillende vormen
function head(g,V,style){const[a,b]=V.title;if(style=='bar'){g.fillStyle='#000';g.fillRect(0,0,W,300);T(g,a,W/2,100,104,'#fff',{o:0});T(g,b,W/2,215,104,V.accent,{o:0})}
 else if(style=='card'){g.fillStyle=V.accent;rr(g,50,70,W-100,240,46);g.fill();T(g,a,W/2,140,86,V.ink||'#111',{o:0,max:W-180});T(g,b,W/2,240,100,'#fff',{max:W-180,o:.1})}
 else if(style=='fade'){vgrad(g,[[0,'rgba(0,0,0,.85)'],[.7,'rgba(0,0,0,.55)'],[1,'rgba(0,0,0,0)']],0,400);T(g,a,W/2,120,100,'#fff');T(g,b,W/2,232,112,V.accent)}
 else{T(g,a,W/2,120,100,'#fff',{o:.16});T(g,b,W/2,235,112,V.accent,{o:.16})}}
function list(g,V,it,seen,t,style){const on=r=>seen.has(r)||(it&&it.rank==r&&t>.45),pop=r=>it&&it.rank==r?outBack((t-.45)*3):1;const by=r=>V.items.find(x=>x.rank==r);
 if(style=='list')for(let r=1;r<=5;r++){const y=385+(r-1)*88;T(g,r+'.',45,y,62,RC[r],{a:'left'});if(on(r))T(g,by(r).name,132,y,47*(.7+.3*pop(r)),'#fff',{a:'left',max:600})}
 else if(style=='chips')for(let r=5;r>=1;r--){const x=W/2+(3-r)*-196*-1*-1,y=395,c=it&&it.rank==r;g.fillStyle=on(r)?RC[r]:'rgba(0,0,0,.45)';g.strokeStyle=RC[r];g.lineWidth=5;rr(g,x-84,y-46-(c?6:0),168,92+(c?12:0),30);g.fill();g.stroke();T(g,'#'+r,x,y,50,on(r)?'#111':RC[r],{o:0})}
 else if(style=='side')for(let r=1;r<=5;r++){const y=470+(r-1)*128,c=it&&it.rank==r;g.beginPath();g.arc(82,y,c?50:42,0,TAU);g.fillStyle=on(r)?RC[r]:'rgba(0,0,0,.5)';g.fill();g.strokeStyle=RC[r];g.lineWidth=5;g.stroke();T(g,''+r,82,y,52,on(r)?'#111':RC[r],{o:0});if(on(r)&&!c)T(g,by(r).name,142,y,33,'#fff',{a:'left',max:300})}
 else if(style=='badge'){for(let r=1;r<=5;r++){g.beginPath();g.arc(W/2+(r-3)*62,345,it&&it.rank==r?20:15,0,TAU);g.fillStyle=on(r)?RC[r]:'rgba(255,255,255,.25)';g.fill();g.lineWidth=4;g.strokeStyle='rgba(0,0,0,.7)';g.stroke()}if(it&&t>.45){const k=pop(it.rank);g.save();g.translate(135,470);g.rotate((1-k)*-1.5);g.scale(k,k);g.beginPath();for(let i=0;i<6;i++)g.lineTo(88*Math.cos(i*TAU/6+.52),88*Math.sin(i*TAU/6+.52));g.closePath();g.fillStyle=RC[it.rank];g.fill();g.lineWidth=10;g.strokeStyle='#000';g.stroke();T(g,''+it.rank,0,4,110,'#fff');g.restore();T(g,it.name,250,470,78,'#fff',{a:'left',max:W-290})}return}
 if(style!='list'&&it&&t>.45&&!it.intro)T(g,'#'+it.rank+'  '+it.name,W/2,V.nameY||510,78*(.6+.4*pop(it.rank)),RC[it.rank],{max:W-(style=='side'?330:90)})}
function notes(g,V,it,t){if(!it.note||t<1.5)return;const k=ease((t-1.5)*3);it.note.split('\n').forEach((l,i)=>T(g,l,W/2,(V.noteY||1380)+i*74+(1-k)*30,56,'#fff',{alpha:k,max:W-110}))}
function frame(g,V,seg,t){g.save();g.clearRect(0,0,W,H);const it=seg.it;V.draw(g,it,t,seg.dur,!!seg.intro);g.restore();head(g,V,V.head||'bar');list(g,V,seg.intro?null:it,new Set(seg.seen),t,V.list||'list');
 if(seg.intro){const k=outBack(t*3.5);T(g,"TODAY WE'RE RANKING",W/2,V.introY||930,80*(.7+.3*k),'#fff',{o:.16});T(g,V.intro.toUpperCase(),W/2,(V.introY||930)+130,122*(.7+.3*k),V.accent,{o:.16,max:W-90})}else notes(g,V,it,t);
 if(t<.22&&!seg.first){g.fillStyle=`rgba(255,255,255,${.5*(1-t/.22)})`;g.fillRect(0,0,W,H)}}
function segs(V){const o=[{it:V.items.find(x=>x.rank==1),dur:1.8,intro:1,seen:[],first:1}];V.order.forEach((r,i)=>o.push({it:V.items.find(x=>x.rank==r),dur:V.items.find(x=>x.rank==r).dur||(r==1?7.6:5.4),seen:V.order.slice(0,i)}));return o}
