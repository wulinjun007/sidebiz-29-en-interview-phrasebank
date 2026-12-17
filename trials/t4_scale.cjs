// t4：放大分析的实测部分（不改产品代码）：语料复制 100 倍，测检索耗时和数据体积
const C=require("../lib/phrase-core.js");const data=require("../data/corpus.json");const fs=require("fs");
const big=[];for(let k=0;k<100;k++)for(const it of data.items)big.push(Object.assign({},it,{id:it.id+"_"+k}));
const qs=["trade-off","timezne","salary range","undo","薪资","disagree PM","native speaker","empty state"];
const t=[];for(const q of qs){const s=process.hrtime.bigint();let n=0;for(let r=0;r<5;r++)n=C.search(big,q,"all").length;t.push({q,ms:Number(process.hrtime.bigint()-s)/5e6,n});}
const jsBytes=Buffer.byteLength("window.CORPUS="+JSON.stringify({items:big})+";");
const s2=process.hrtime.bigint();const csv=C.toCSV(big);const csvMs=Number(process.hrtime.bigint()-s2)/1e6;
const res={test:"t4_scale",at:new Date().toISOString(),items:big.length,search:t,max_ms:Math.max(...t.map(x=>x.ms)),corpus_js_bytes_100x:jsBytes,csv_ms:csvMs,csv_bytes:Buffer.byteLength(csv),note:"node 单线程，box 机器；手机浏览器会更慢（推断）"};
fs.writeFileSync(__dirname+"/t4_result.json",JSON.stringify(res,null,1));console.log(JSON.stringify(res));