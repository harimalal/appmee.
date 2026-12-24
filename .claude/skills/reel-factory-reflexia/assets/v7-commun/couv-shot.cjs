// usage: node couv-shot.cjs <cover.html> <outdir> [n=4]
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [f,out,n]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(let v=1;v<=(+n||4);v++){await p.goto('file://'+path.resolve(f)+'?v='+v);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:path.join(out,'option-'+v+'.png')});}
await b.close();})();
