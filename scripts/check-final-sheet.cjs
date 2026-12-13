const fs=require('node:fs'),path=require('node:path'),os=require('node:os'),http=require('node:http'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const {chromium}=require(path.join(os.homedir(),'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright'));
(async()=>{
 const server=http.createServer((req,res)=>{const p=path.join(root,decodeURIComponent(req.url.split('?')[0]));if(!p.startsWith(root)||!fs.existsSync(p)){res.writeHead(404);return res.end();}res.end(fs.readFileSync(p));});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));const browser=await chromium.launch({channel:'msedge',headless:true});
 try{
 const page=await browser.newPage({viewport:{width:1000,height:1200}}),errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port+'/formula-sheet-final.html');await page.evaluate(()=>document.fonts.ready);
 const report=await page.evaluate(()=>{const s=document.querySelector('.sheet'),r=s.getBoundingClientRect();return {pages:document.querySelectorAll('.sheet').length,columns:[...s.querySelectorAll('.column')].map(c=>({bottom:c.lastElementChild.getBoundingClientRect().bottom-r.top,width:c.clientWidth,scroll:c.scrollWidth})),wide:[...s.querySelectorAll('.katex-html')].filter(m=>{const r=m.getBoundingClientRect(),c=m.closest('.column').getBoundingClientRect();return r.right>c.right+1||r.left<c.left-1}).map(m=>m.textContent),height:r.height,mathErrors:s.querySelectorAll('.math-error').length};});
 console.log(JSON.stringify(report,null,2));
 await page.screenshot({path:path.join(root,'test-results/final-sheet-screen.png'),fullPage:true});
 await page.pdf({path:path.join(root,'downloads/FM9578A-final-one-side.pdf'),preferCSSPageSize:true,printBackground:true,displayHeaderFooter:false});
 assert.deepEqual(errors,[]);assert.equal(report.pages,1);assert.equal(report.mathErrors,0);assert.deepEqual(report.wide,[]);
 assert.equal(await page.locator('.sheet').evaluate(n=>getComputedStyle(n).color),'rgb(80, 80, 80)','Graphite gray text and inherited math');
 for(const c of report.columns){assert.ok(c.bottom<report.height-12,'Vertical overflow');assert.ok(c.scroll<=c.width+1,'Horizontal overflow');}
 const raw=fs.readFileSync(path.join(root,'formula-sheet-final.html'),'utf8');
 assert.equal(await page.locator('.math-inline,.math-display').count(),(raw.match(/\$\$[\s\S]+?\$\$|\$[^$\n]+?\$/g)||[]).length);
 assert.equal(await page.locator('section[data-source]').count(),16);assert.equal(await page.locator('pre').count(),0);
 const pen=await page.evaluate(()=>({marks:[...document.querySelectorAll('#final-sheet mark')].map(m=>m.style.backgroundImage),indents:[...document.querySelectorAll('#final-sheet p')].filter(p=>p.style.textIndent==='1.8px').length}));
 assert.ok(pen.marks.length>20&&pen.marks.every(x=>x.startsWith('url(')),'Every highlight uses a pen stroke');
 assert.equal(new Set(pen.marks).size,pen.marks.length,'Individual highlight strokes');assert.ok(pen.indents>0,'Occasional indents');
 assert.ok(await page.evaluate(()=>document.fonts.check('9px PersonalFinalPen')&&document.fonts.check('9px PersonalFinalAlternate')),'Both personal font variants loaded');
 assert.ok(await page.locator('#final-sheet .pen-letter').evaluateAll(ns=>ns.some(n=>n.style.getPropertyValue('--final-pen')==='PersonalFinalAlternate')),'Genuine alternate letters used');
 const audit=JSON.parse(fs.readFileSync(path.join(root,'downloads/final-page-audit.json'),'utf8'));
 assert.equal(audit.sources.reduce((n,s)=>n+s.pages.length,0),202);
 console.log('PASS: single-sided layout, 16 sourced sections, every formula rendered, no clipping or code blocks.');
 }finally{await browser.close();server.close();}
})().catch(e=>{console.error(e);process.exit(1)});
