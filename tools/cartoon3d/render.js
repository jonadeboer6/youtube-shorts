// node render.js <uitvoer.mp4|map> [--beelden 10,200,...] [--deel i/n]   (TIJDEN=pad naar tijden.json)
const{chromium}=require('playwright'),fs=require('fs'),path=require('path'),{spawn,execFileSync}=require('child_process');
(async()=>{const D=__dirname,a=process.argv.slice(2),o=a[0],arg=k=>{const i=a.indexOf(k);return i<0?null:a[i+1]},still=arg('--beelden'),deel=arg('--deel');
const js=process.env.BUNDEL,T=JSON.parse(fs.readFileSync(process.env.TIJDEN));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();
p.on('pageerror',e=>{console.error('FOUT',e.message,e.stack);process.exit(1)});p.on('console',m=>{if(['error','warning'].includes(m.type())&&!/GPU stall|GL Driver/.test(m.text()))console.error(m.text().slice(0,600))});
const font=fs.readFileSync(D+'/font.ttf').toString('base64');await p.setContent(`<style>@font-face{font-family:F;src:url(data:font/ttf;base64,${font})}</style><p style="font-family:F">x`);await p.evaluate(()=>document.fonts.load('40px F'));
await p.evaluate(t=>{window.TIJDEN=t},T);await p.addScriptTag({path:js});const I=await p.evaluate(()=>window.INFO);
const get=async f=>Buffer.from((await p.evaluate(f=>window.FRAME(f),f)).split(',')[1],'base64');
if(still){fs.mkdirSync(o,{recursive:true});for(const f of still.split(',').map(Number)){const t=Date.now();fs.writeFileSync(`${o}/${String(f).padStart(4,'0')}.jpg`,await get(f));console.log(f,Date.now()-t+'ms')}}
else{const[i,n]=(deel||'0/1').split('/').map(Number),van=+(arg('--van')||0),tot=+(arg('--tot')||I.N),q=Math.ceil((tot-van)/n),x=van+i*q,y=Math.min(tot,x+q),f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-threads','1','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-color_range','tv','-vf','scale=out_range=tv',o],{stdio:['pipe','inherit','inherit']});
for(let k=x;k<y;k++){if(!f.stdin.write(await get(k)))await new Promise(r=>f.stdin.once('drain',r));if(k%30==0)console.log(k)}f.stdin.end();await new Promise(r=>f.on('close',r))}
if(!still&&!deel||a.includes('--info'))console.log(JSON.stringify(I));await b.close()})().catch(e=>{console.error(e);process.exit(1)});
