// usage: node shot.cjs <cover.html relatif au repo> <outdir> <n> — sert le repo en http, rend en dpr 2 puis réduit à 1080×1920
const {chromium}=require('playwright');const path=require('path');const http=require('http');const fs=require('fs');const {execSync}=require('child_process');
const ROOT=path.resolve(__dirname,'../../..');
const types={'.html':'text/html','.js':'text/javascript','.png':'image/png','.jpg':'image/jpeg','.css':'text/css'};
const srv=http.createServer((q,r)=>{const f=path.join(ROOT,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':types[path.extname(f)]||'application/octet-stream'});r.end(d);});});
srv.listen(0,async()=>{const port=srv.address().port;const [f,out,n,only]=process.argv.slice(2);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:2});
p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text())});p.on('pageerror',e=>console.log('PAGEERR',e.message));
for(let v=1;v<=(+n||3);v++){if(only&&+only!==v)continue;
 await p.goto(`http://localhost:${port}/${f}?v=${v}`);await p.waitForFunction('window.READY===true',{timeout:180000});await p.waitForTimeout(300);
 const tmp=path.join(out,`_raw-${v}.png`);await p.screenshot({path:tmp});
 execSync(`python3 -c "from PIL import Image;Image.open('${tmp}').resize((1080,1920),Image.LANCZOS).save('${path.join(out,'option-'+v+'.png')}')"`);fs.unlinkSync(tmp);console.log('ok',v);}
await b.close();srv.close();});
