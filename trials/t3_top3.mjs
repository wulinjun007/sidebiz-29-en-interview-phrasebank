// t3：Top 3 实测（Fuse.js 检索对照 / write-good 英文体检 / PapaParse 导出回读）
import Fuse from "fuse.js"; import writeGood from "write-good"; import Papa from "papaparse";
import { createRequire } from "module"; import fs from "fs";
const require=createRequire(import.meta.url); const C=require("../lib/phrase-core.js"); const data=require("../data/corpus.json");
const items=data.items;
const Q=[["trade-off",["PF06","Q10"]],["tradeoff",["PF06","Q10"]],["timezone",["RM01","Q17"]],["timezne",["RM01","Q17"]],["salary range",["SA01","SA02","Q13"]],
["undo",["WT03","Q08"]],["disagree PM",["ST05","Q05"]],["share screen",["WT01"]],["contract",["SA07","Q16"]],["failure",["ST06","ST10","Q06"]],
["native speaker",["RM08"]],["blocked",["RM05"]],["薪资",["SA01","SA02","Q13"]],["异常",["WT04"]],["empty state",["WT03"]],["recording",["RM03"]]];
const fuse=new Fuse(items,{keys:["en","zh","note","q","qzh","frame","tags"],threshold:0.4,ignoreLocation:true,includeScore:true});
const rows=Q.map(([q,exp])=>{const core=C.search(items,q,"all").map(x=>x.id);const fz=fuse.search(q).map(r=>r.item.id);
 const h=(l)=>exp.some(e=>l.slice(0,5).includes(e));return {q,exp,core_top5:core.slice(0,5),core_n:core.length,core_hit5:h(core),fuse_top5:fz.slice(0,5),fuse_n:fz.length,fuse_hit5:h(fz)};});
const sum={core_hit5:rows.filter(r=>r.core_hit5).length,fuse_hit5:rows.filter(r=>r.fuse_hit5).length,total:rows.length,
 core_avg_n:+(rows.reduce((a,r)=>a+r.core_n,0)/rows.length).toFixed(1),fuse_avg_n:+(rows.reduce((a,r)=>a+r.fuse_n,0)/rows.length).toFixed(1)};
// write-good：渲染每条英文（默认槽值 + 每个候选各一遍）
const texts=[];for(const it of items){texts.push({id:it.id,text:C.render(it.en,{},it)});for(const k of Object.keys(it.slots||{}))for(const v of it.slots[k].slice(1))texts.push({id:it.id+"/"+k,text:C.render(it.en,{[k]:v},it)});}
const wg=[];for(const t of texts){for(const s of writeGood(t.text))wg.push({id:t.id,reason:s.reason,snip:t.text.substr(s.index,s.offset)});}
const byType={};for(const w of wg){const k=w.reason.replace(/^"[^"]*" /,"");byType[k]=(byType[k]||0)+1;}
// PapaParse 回读
const csv=C.toCSV(items);const parsed=Papa.parse(csv.replace(/^\ufeff/,""),{header:true,skipEmptyLines:true});
const pp={rows:parsed.data.length,errors:parsed.errors.length,first:parsed.data[0]?.id,quotes_ok:parsed.data.every((r,i)=>r.back===C.rowsFor(items)[i].back)};
const res={test:"t3_top3",at:new Date().toISOString(),versions:{fuse:"7.x(npm)",writegood:"1.x",papaparse:"5.x"},search:{sum,rows},writegood:{texts:texts.length,flags:wg.length,byType,sample:wg.slice(0,40)},papaparse:pp};
fs.writeFileSync(new URL("./t3_result.json",import.meta.url),JSON.stringify(res,null,1));
console.log(JSON.stringify({sum,wg:{texts:texts.length,flags:wg.length,byType},pp}));
for(const r of rows) if(!r.core_hit5||!r.fuse_hit5) console.log("MISS",JSON.stringify(r));
console.log(wg.map(w=>w.id+": "+w.reason).join("\n"));
