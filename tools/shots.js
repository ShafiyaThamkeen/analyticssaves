const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{ const jobs=JSON.parse(fs.readFileSync(process.argv[2]));
 const b=await chromium.launch();
 for (const [dir,file,slug] of jobs){ const url='file://'+dir+'/'+file;
  for (const [w,tag] of [[1440,'desktop'],[390,'mobile']]){
   const p=await b.newPage({viewport:{width:w,height:900},deviceScaleFactor:2}); await p.goto(url); await p.waitForTimeout(300);
   const sw=await p.evaluate(()=>document.documentElement.scrollWidth); if(sw>w) console.log('OVERFLOW',slug,tag,sw);
   await p.screenshot({path:`${dir}/images/${slug}-page-${tag}.png`,fullPage:true});
   if(tag==='desktop'){ const s=p.locator('section:has(.stat4)').first(); if(await s.count()) await s.screenshot({path:`${dir}/images/${slug}-proven.png`}); else console.log('no stat4',slug);}
   await p.close(); }
  console.log('ok',slug);}
 await b.close();})();
