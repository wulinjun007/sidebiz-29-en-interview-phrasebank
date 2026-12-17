// t5：页面测试（Chromium）：练习器功能、朗读调用、导出、axe、390px、对外请求、麦克风
// 用法：node t5_page.mjs            本地（起一个静态服务器）
//      BASE=https://... node t5_page.mjs live
import { chromium } from "playwright-core"; import http from "http"; import fs from "fs"; import path from "path"; import os from "os";
const ROOT=path.resolve(new URL("..",import.meta.url).pathname); const live=process.argv[2]==="live";
const EXE=path.join(os.homedir(),".cache/ms-playwright/chromium-1259/chrome-linux64/chrome");
const AXE=fs.readFileSync(path.join(ROOT,"trials/node_modules/axe-core/axe.min.js"),"utf8");
let server,BASE=process.env.BASE;
if(!live){const types={".html":"text/html",".js":"text/javascript",".css":"text/css",".svg":"image/svg+xml",".json":"application/json",".md":"text/markdown",".jpg":"image/jpeg"};
 server=http.createServer((q,s)=>{let p=decodeURIComponent(q.url.split("?")[0]);if(p.endsWith("/"))p+="index.html";const f=path.join(ROOT,p);if(!f.startsWith(ROOT)||!fs.existsSync(f)){s.writeHead(404);s.end();return;}s.writeHead(200,{"content-type":types[path.extname(f)]||"application/octet-stream"});s.end(fs.readFileSync(f));});
 await new Promise(r=>server.listen(0,r)); BASE="http://127.0.0.1:"+server.address().port+"/";}
const R={test:live?"t5_live":"t5_page",base:BASE,at:new Date().toISOString(),pass:0,fail:0,failures:[],axe:{}};
const ok=(c,n,info)=>{if(c)R.pass++;else{R.fail++;R.failures.push(n+(info!==undefined?" → "+JSON.stringify(info):""));}};
const browser=await chromium.launch({executablePath:EXE});
function stub(voices){return "("+function(voices){window.__spoken=[];window.__mic=0;
  if(navigator.mediaDevices){navigator.mediaDevices.getUserMedia=function(){window.__mic++;return Promise.reject(new Error("blocked"));};}
  var ss={_v:voices,getVoices:function(){return this._v;},speak:function(u){window.__spoken.push({text:u.text,lang:u.lang,rate:u.rate,voice:u.voice&&u.voice.name});},cancel:function(){},addEventListener:function(){},removeEventListener:function(){}};
  Object.defineProperty(window,"speechSynthesis",{value:ss,configurable:true});
  window.SpeechSynthesisUtterance=function(t){this.text=t;};
}+")("+JSON.stringify(voices)+")";}
async function axe(page,label){await page.addScriptTag({content:AXE});const r=await page.evaluate(async()=>{const x=await axe.run(document,{resultTypes:["violations"]});return x.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,t:v.nodes.slice(0,2).map(n=>n.target.join(" "))}));});R.axe[label]=r;return r;}
async function overflow(page){return page.evaluate(()=>document.documentElement.scrollWidth-window.innerWidth);}
const ext=[]; 
const ctx=await browser.newContext({acceptDownloads:true,viewport:{width:1280,height:900}});
await ctx.addInitScript(stub([{name:"Fake FR",lang:"fr-FR"},{name:"Fake US",lang:"en-US"},{name:"Fake GB",lang:"en-GB"}]));
const page=await ctx.newPage(); const errs=[];
page.on("pageerror",e=>errs.push(String(e))); page.on("console",m=>{if(m.type()==="error")errs.push(m.text());});
page.on("request",q=>{const u=q.url();if(!u.startsWith(BASE)&&!u.startsWith("data:")&&!u.startsWith("blob:"))ext.push(u);});
await page.goto(BASE,{waitUntil:"load"});
ok(await page.title()!=="","title");
const cnt=async()=>page.locator("#pb-list .pb-item").count();
ok(await cnt()===70,"全部 70 条",await cnt());
ok(await page.locator("#img-hero").evaluate(e=>e.naturalWidth>0),"AI 图加载");
ok(await page.locator(".ai").count()>=3,"AI 生成标注 ≥3");
await page.locator('label:has(input[value="salary"])').click(); ok(await cnt()===14,"薪资 14 条",await cnt());
await page.selectOption("#pb-kind","qa"); ok(await cnt()===4,"薪资问答 4",await cnt());
await page.selectOption("#pb-kind","all"); await page.locator('label:has(input[value="all"])').click();
await page.fill("#pb-q","timezne"); await page.waitForTimeout(300);
ok(await page.locator('#pb-list [data-id="RM01"]').count()===1,"错字检索 timezne → RM01");
await page.fill("#pb-q","zzqqxx"); await page.waitForTimeout(300); ok(await page.locator(".pb-empty").count()===1,"无结果提示");
await page.fill("#pb-q",""); await page.waitForTimeout(300);
R.axe_total=0; let a=await axe(page,"初始"); R.axe_total+=a.reduce((s,v)=>s+v.n,0);
// 句型替换
await page.click('#pb-list [data-id="PF02"]');
const say0=await page.textContent("#pb-say"); ok(say0.startsWith("My role was lead interaction designer"),"默认槽值",say0);
await page.selectOption('select[data-slot="role"]',"the only UX designer on a 12-person team");
ok((await page.textContent("#pb-say")).includes("the only UX designer"),"换槽后句子更新");
ok((await page.textContent('#pb-list [data-id="PF02"] .pb-en')).includes("the only UX designer"),"列表同步更新");
await page.selectOption('select[data-slot="scope"]',"__custom"); await page.fill('input[data-custom="scope"]',"the cockpit climate panel");
ok((await page.textContent("#pb-say")).includes("I owned the cockpit climate panel"),"自填槽值");
ok((await page.textContent("#pb-zh")).includes("the cockpit climate panel"),"中文同步");
// 直译对照
ok(await page.locator(".pb-lit s").count()===1,"直译对照显示");
// 朗读
await page.selectOption("#pb-rate","0.75"); await page.click("#pb-speak");
const sp=await page.evaluate(()=>window.__spoken);
ok(sp.length===1&&sp[0].lang==="en-US"&&sp[0].voice==="Fake US"&&sp[0].rate===0.75,"朗读：英文语音、语速",sp);
ok(sp[0]&&sp[0].text.includes("the cockpit climate panel"),"朗读内容=当前句子");
// 收藏
await page.click("#pb-starbtn"); ok(await page.locator('#pb-list [data-id="PF02"] .pb-star').count()===1,"收藏标记");
// 改写比对
await page.fill("#pb-try","My role was the only UX designer, I owned the climate panel");
await page.click("#pb-check");
ok(await page.locator("#pb-diff ins").count()>0&&await page.locator("#pb-diff .d-same").count()>5,"比对显示漏词和一致词");
ok(/对上 \d+% 的词/.test(await page.textContent("#pb-diff")),"比对百分比");
a=await axe(page,"选中句型"); R.axe_total+=a.reduce((s,v)=>s+v.n,0);
// 问答
await page.click('#pb-list [data-id="Q13"]'); ok((await page.textContent(".pb-q"))==="What are your salary expectations?","问答题目"); ok(await page.locator(".pb-frame").count()===1,"回答框架");
a=await axe(page,"选中问答"); R.axe_total+=a.reduce((s,v)=>s+v.n,0);
// 导出
await page.locator('label:has(input[value="remote"])').click();
let [dl]=await Promise.all([page.waitForEvent("download"),page.click("#pb-csv")]);
let txt=fs.readFileSync(await dl.path(),"utf8"); ok(txt.charCodeAt(0)===0xfeff,"CSV BOM"); ok(txt.trim().split("\r\n").length===15,"CSV 远程 14 行+表头",txt.trim().split("\r\n").length); ok(dl.suggestedFilename()==="phrasebank-14.csv","CSV 文件名",dl.suggestedFilename());
await page.selectOption("#pb-scope","star");
[dl]=await Promise.all([page.waitForEvent("download"),page.click("#pb-anki")]);
txt=fs.readFileSync(await dl.path(),"utf8"); const al=txt.trim().split("\n");
ok(al[0]==="#separator:tab"&&al.length===5,"Anki 收藏 1 条",al.length); ok(al[4].includes("the cockpit climate panel"),"导出带自填槽值");
ok(await page.locator("body > a[download]").count()===0,"下载链接已移除");
// 持久化
await page.reload({waitUntil:"load"}); await page.click('#pb-list [data-id="PF02"]');
ok((await page.textContent("#pb-say")).includes("the cockpit climate panel"),"刷新后保留槽值");
ok(await page.locator('#pb-list [data-id="PF02"] .pb-star').count()===1,"刷新后保留收藏");
ok(errs.length===0,"无脚本错误",errs);
R.mic_calls=await page.evaluate(()=>window.__mic); ok(R.mic_calls===0,"没有调用麦克风");
// 无英文语音
const ctx2=await browser.newContext(); await ctx2.addInitScript(stub([{name:"Fake ZH",lang:"zh-CN"}]));
const p2=await ctx2.newPage(); await p2.goto(BASE); await p2.click('#pb-list [data-id="SA01"]'); await p2.click("#pb-speak");
ok((await p2.textContent("#pb-tts")).includes("没有找到英文语音"),"无英文语音提示"); ok((await p2.evaluate(()=>window.__spoken.length))===0,"无英文语音不朗读");
await ctx2.close();
// 390px
const ctx3=await browser.newContext({viewport:{width:390,height:844},deviceScaleFactor:2}); await ctx3.addInitScript(stub([{name:"Fake US",lang:"en-US"}]));
const m=await ctx3.newPage(); await m.goto(BASE,{waitUntil:"load"});
const ov=[]; ov.push(await overflow(m)); await m.click('#pb-list [data-id="PF03"]'); ov.push(await overflow(m));
await m.selectOption('select[data-slot="pain"]',"looking away from the road for several seconds"); ov.push(await overflow(m));
await m.fill("#pb-try","Drivers couldn't adjust the climate while driving"); await m.click("#pb-check"); ov.push(await overflow(m));
await m.click('#pb-list [data-id="Q02"]'); ov.push(await overflow(m));
R.overflow_390=Math.max(...ov)>0?"有（"+Math.max(...ov)+"px）":"无（5 个状态）"; ok(Math.max(...ov)<=0,"390px 无横向溢出",ov);
const wide=await m.evaluate(()=>[...document.querySelectorAll("body *")].filter(e=>{const r=e.getBoundingClientRect();return r.right>window.innerWidth+1&&!e.closest(".tbl")&&!e.closest("header.top nav")&&getComputedStyle(e).position!=="fixed";}).slice(0,5).map(e=>e.tagName+"."+e.className));
ok(wide.length===0,"390px 无元素越界（表格和顶部目录是横向滚动容器，除外）",wide);
fs.mkdirSync(path.join(ROOT,"screenshots"),{recursive:true});
const sd=path.join(ROOT,"screenshots",live?"live":""); fs.mkdirSync(sd,{recursive:true});
await m.locator("#tool").screenshot({path:path.join(sd,"m-tool.png")});
a=await axe(m,"390px"); R.axe_total+=a.reduce((s,v)=>s+v.n,0);
await ctx3.close();
await page.goto(BASE+"#tool"); await page.click('#pb-list [data-id="PF06"]'); await page.locator("#tool").screenshot({path:path.join(sd,"d-tool.png")});
await page.screenshot({path:path.join(sd,"d-hero.png")});
await page.goto(BASE+"#repos"); await page.waitForTimeout(400); await page.screenshot({path:path.join(sd,"d-repos.png")});
a=await axe(page,"整页滚到仓库"); R.axe_total+=a.reduce((s,v)=>s+v.n,0);
R.external_requests=ext.length; R.external_sample=ext.slice(0,5); ok(ext.length===0,"对外请求 0",ext.slice(0,3));
await browser.close(); if(server)server.close();
fs.writeFileSync(path.join(ROOT,"trials",(live?"t5_live":"t5")+"_result.json"),JSON.stringify(R,null,1));
console.log(JSON.stringify({pass:R.pass,fail:R.fail,failures:R.failures,axe_total:R.axe_total,axe:Object.fromEntries(Object.entries(R.axe).map(([k,v])=>[k,v.map(x=>x.id+"("+x.impact+")x"+x.n+" "+x.t.join(" | "))])),overflow:R.overflow_390,ext:R.external_requests}));
