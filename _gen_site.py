# -*- coding: utf-8 -*-
# 生成 diagrams/*.svg、index.html、report.md。运行：python3 _gen_site.py
import json, os, html, datetime, re
from _content import *
H=html.escape
BT=chr(96)
def J(p,d=None):
    try: return json.load(open(p))
    except Exception: return d
corpus=J("data/corpus.json"); items=corpus["items"]; scenes=corpus["scenes"]
verified={r["full"]:r for r in J("samples/verified-repos.json",[])}
N_LIT=sum(1 for i in items if i.get("literal")); N_QA=sum(1 for i in items if i["kind"]=="qa")
CORPUS_KB=round(os.path.getsize("data/corpus.js")/1024)
t1=J("trials/t1_result.json",{}); t3=J("trials/t3_result.json",{}); t3b=J("trials/t3b_result.json",{}); t5=J("trials/t5_result.json"); t5l=J("trials/t5_live_result.json"); heads=J("trials/head_result.json")
rounds=J("iterations/rounds.json",[]); fr=J("trials/first_run_findings.json",{}); t4=J("trials/t4_result.json",{})
def sh(s): return s.replace("{N_LIT}",str(N_LIT)).replace("{KB}",str(CORPUS_KB))
def cdate(r):
    v=verified.get(r[0],{}); d=v.get("commit_date","")
    if not d: return "","",""
    t=datetime.datetime.fromisoformat(d.replace("Z","+00:00"))+datetime.timedelta(hours=8)
    return v.get("sha","")[:7], t.strftime("%Y-%m-%d"), v.get("stars","")
ranked=sorted(REPOS,key=lambda r:-(r[1]+r[2]+r[3]+r[4]))
def badge(s):
    c="b-ok" if s=="实测通过" else "b-lim" if s=="实测受限" else "b-doc"
    return f'<span class="badge {c}">{H(s)}</span>'
os.makedirs("diagrams",exist_ok=True)
def wrap(t,n):
    out=[];cur=""
    for ch in t:
        cur+=ch
        if len(cur)>=n: out.append(cur);cur=""
    if cur: out.append(cur)
    return out
def repo_svg(i,r):
    full,b,c,ru,m,st,mech,use,lim,cmd=r; sha,dt,stars=cdate(r); tot=b+c+ru+m
    W,Hh=640,250; red="#b01f2b"; navy="#1d3a82"
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}" role="img" aria-label="{H(full)} 评分与可移植机制">',
       f'<rect width="{W}" height="{Hh}" fill="#f6f9fc"/>',
       '<defs><pattern id="st" width="24" height="24" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="24" fill="#b01f2b"/><rect x="12" width="8" height="24" fill="#1d3a82"/></pattern></defs>',
       f'<rect x="0" y="0" width="{W}" height="8" fill="url(#st)"/><rect x="0" y="{Hh-8}" width="{W}" height="8" fill="url(#st)"/>',
       f'<text x="20" y="38" font-family="Courier New,monospace" font-size="13" fill="{red}">No.{i:02d} · {H(st)}</text>',
       f'<text x="20" y="62" font-family="Courier New,monospace" font-size="19" font-weight="700" fill="#17181c">{H(full)}</text>',
       f'<text x="20" y="82" font-family="Courier New,monospace" font-size="12" fill="#4a5260">commit {sha} · {dt}（上海） · ★{stars}</text>']
    y=104
    for lab,v,mx in [("业务适配",b,40),("本地远程协同",c,30),("运行追踪恢复",ru,20),("维护许可",m,10)]:
        s.append(f'<text x="20" y="{y+10}" font-size="12" fill="#17181c">{lab}</text><rect x="110" y="{y}" width="200" height="12" fill="#dfe8f3"/><rect x="110" y="{y}" width="{200*v/mx:.0f}" height="12" fill="{navy}"/><text x="318" y="{y+10}" font-family="Courier New,monospace" font-size="12">{v}/{mx}</text>')
        y+=22
    s.append(f'<circle cx="560" cy="70" r="46" fill="none" stroke="#141414" stroke-width="3"/><circle cx="560" cy="70" r="38" fill="none" stroke="#141414" stroke-width="1"/><text x="560" y="78" text-anchor="middle" font-family="Courier New,monospace" font-size="26" font-weight="700" fill="#141414">{tot}</text><text x="560" y="98" text-anchor="middle" font-size="10" fill="#141414">总分</text>')
    yy=104
    s.append(f'<text x="370" y="{yy+10}" font-size="12" fill="{red}">核心机制</text>');yy+=26
    for ln in wrap(mech,20)[:2]: s.append(f'<text x="370" y="{yy}" font-size="12" fill="#17181c">{H(ln)}</text>');yy+=16
    yy+=6;s.append(f'<text x="370" y="{yy}" font-size="12" fill="{red}">移植到本站</text>');yy+=16
    for ln in wrap(use,20)[:3]: s.append(f'<text x="370" y="{yy}" font-size="12" fill="#17181c">{H(ln)}</text>');yy+=16
    s.append('</svg>'); return "\n".join(s)
for i,r in enumerate(ranked,1):
    open(f"diagrams/repo-{i:02d}.svg","w").write(repo_svg(i,r))
branch='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 330" width="760" height="330" role="img" aria-label="语料入库流程三分支：正常、超时、人工退回">
<rect width="760" height="330" fill="#f6f9fc"/>
<g font-size="14" fill="#17181c">
<rect x="20" y="140" width="120" height="50" fill="#fff" stroke="#1d3a82" stroke-width="2"/><text x="80" y="170" text-anchor="middle">自写一条语料</text>
<rect x="180" y="140" width="140" height="50" fill="#fff" stroke="#1d3a82" stroke-width="2"/><text x="250" y="162" text-anchor="middle">工具初筛</text><text x="250" y="180" text-anchor="middle" font-size="11">write-good / proselint</text>
<rect x="360" y="140" width="130" height="50" fill="#fff" stroke="#1d3a82" stroke-width="2"/><text x="425" y="170" text-anchor="middle">母语审校</text>
<path d="M140 165H180M320 165H360" stroke="#1d3a82" stroke-width="2"/>
<path d="M490 165C540 165 540 60 580 60" stroke="#14532d" stroke-width="2.5" fill="none"/>
<rect x="580" y="30" width="165" height="60" fill="#fff" stroke="#14532d" stroke-width="2"/><text x="662" y="55" text-anchor="middle" fill="#14532d" font-weight="700">正常</text><text x="662" y="75" text-anchor="middle" font-size="12">通过 → 入付费包、可导出</text>
<path d="M490 165H580" stroke="#9a6700" stroke-width="2.5" stroke-dasharray="6 4"/>
<rect x="580" y="135" width="165" height="60" fill="#fff" stroke="#9a6700" stroke-width="2"/><text x="662" y="158" text-anchor="middle" fill="#9a6700" font-weight="700">超时</text><text x="662" y="178" text-anchor="middle" font-size="12">48 小时未回（建议值）</text><text x="662" y="192" text-anchor="middle" font-size="11">标「未审校」，只自用</text>
<path d="M490 165C540 165 540 270 580 270" stroke="#b01f2b" stroke-width="2.5" fill="none"/>
<rect x="580" y="240" width="165" height="60" fill="#fff" stroke="#b01f2b" stroke-width="2"/><text x="662" y="263" text-anchor="middle" fill="#b01f2b" font-weight="700">人工退回</text><text x="662" y="283" text-anchor="middle" font-size="12">写下退回原因</text>
<path d="M580 290C400 320 260 300 250 190" stroke="#b01f2b" stroke-width="2" fill="none" marker-end="url(#a)"/>
<text x="400" y="318" text-anchor="middle" font-size="12" fill="#b01f2b">改写后重新初筛</text>
<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#b01f2b"/></marker></defs>
<text x="20" y="40" font-family="Courier New,monospace" font-size="13" fill="#b01f2b">PIPELINE · 语料入库</text>
<text x="20" y="62" font-size="12" fill="#4a5260">工具初筛只决定「要不要人看」，</text><text x="20" y="80" font-size="12" fill="#4a5260">不决定「对不对」。</text>
</g></svg>'''
open("diagrams/three-branch.svg","w").write(branch)
POSTMARK='<svg class="pm" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="44" fill="none" stroke="#141414" stroke-width="3"/><circle cx="60" cy="60" r="36" fill="none" stroke="#141414" stroke-width="1"/><text x="60" y="52" text-anchor="middle" font-family="Courier New,monospace" font-size="11" fill="#141414">SHANGHAI</text><text x="60" y="68" text-anchor="middle" font-family="Courier New,monospace" font-size="12" font-weight="700" fill="#141414">17 DEC 26</text><text x="60" y="82" text-anchor="middle" font-family="Courier New,monospace" font-size="9" fill="#141414">DIR · 29</text><path d="M2 40q8-6 16 0t16 0M2 52q8-6 16 0t16 0" stroke="#141414" stroke-width="2" fill="none" transform="translate(84 10)"/></svg>'
def table(head,rows,cls=""):
    return f'<div class="tbl"><table class="{cls}"><thead><tr>'+"".join(f"<th scope=col>{H(h)}</th>" for h in head)+"</tr></thead><tbody>"+"".join("<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for r in rows)+"</tbody></table></div>"
def esc_rows(rows): return [[H(str(c)) for c in r] for r in rows]
def sec(id,no,title,lead,body): return f'<section id="{id}" aria-labelledby="h-{id}"><h2 id="h-{id}"><span class="no">{no}</span>{H(title)}</h2>'+(f'<p class="lead">{lead}</p>' if lead else "")+body+"</section>"
sc_counts={k:sum(1 for i in items if i["scene"]==k) for k in scenes}
hero=f'''<div class="hero air"><div><div class="kicker">Direction 29 · Airmail Phrasebank</div>
<h1>英文作品集讲解与面试语料：<br>70 条自写句型，能换、能读、能导出</h1>
<p>给准备外企、出海游戏厂或海外远程设计岗的设计师和产品经理。分作品集叙述、STAR 行为面试、作品走查、薪资沟通、远程协作 5 个场景，每条附中文说明，{N_LIT} 条附「直译 vs 自然」对照。</p>
<p>结论：值得做 7 天验证，但要先请人审校英文再上架（推断）。语料还没经过母语审校。</p>
<ul class="stats"><li><b>{len(items)}</b> 条语料</li><li><b>{N_QA}</b> 个问答</li><li><b>{len(scenes)}</b> 个场景</li><li><b>{len(REPOS)}</b> 个仓库核验</li></ul>
<p style="margin-top:14px"><a class="btn" href="#tool" style="text-decoration:none;display:inline-block">打开练习器 ↓</a></p></div>
<figure>{POSTMARK}<img id="img-hero" alt="淡蓝航空信封、打字机和几张写着字的卡片（AI 生成）" width="1100" height="619"><figcaption><span class="ai">AI 生成</span>插图。卡片上的「手写字」是生成出来的乱码，不是语料。</figcaption></figure></div>'''
scene_inputs='<label><input type="radio" name="pb-scene" value="all" checked><span>全部</span></label>'+"".join(f'<label><input type="radio" name="pb-scene" value="{k}"><span>{H(v)} {sc_counts[k]}</span></label>' for k,v in scenes.items())
tool=sec("tool","工具","语料检索与改写练习器","选场景 → 选一条 → 换句型槽 → 朗读跟读 → 看中文写英文比对 → 导出到 Anki 或表格。朗读用浏览器自带语音，不开麦克风；所有选择只存在这台设备的浏览器里。",
f'''<div class="sheet air"><div class="pb-top"><fieldset class="pb-scenes"><legend>场景</legend>{scene_inputs}</fieldset>
<label class="tw" style="font-size:13px">类型 <select id="pb-kind"><option value="all">句型 + 问答</option><option value="phrase">只看句型</option><option value="qa">只看问答</option></select></label>
<label class="tw" style="font-size:13px">检索 <input id="pb-q" type="search" placeholder="trade-off、timezone、薪资…" autocomplete="off"></label></div>
<div class="pb-body"><div class="pb-left"><p id="pb-count" aria-live="polite"></p><ul id="pb-list" aria-label="语料列表"></ul></div><div class="pb-detail" id="pb-detail"></div></div>
<div class="pb-foot"><label>导出范围 <select id="pb-scope"><option value="filter">当前筛选结果</option><option value="star">只导出收藏</option></select></label>
<button type="button" class="btn" id="pb-anki">导出 Anki 文本</button><button type="button" class="btn ghost" id="pb-csv">导出 CSV</button>
<span style="color:var(--mut);font-size:13px">Anki：文件 → 导入，选这个 .txt；文件头已写好分隔符和标签列。</span></div>
<p class="sr" id="pb-live" role="status" aria-live="polite"></p></div>''')
exp="".join(f'<div class="card"><h4>{i}. {H(q)}</h4><p>{H(a)}</p></div>' for i,(q,a) in enumerate(EXPERT,1))
brief=sec("brief","01","重写需求：专家 4 问，再按 ①–⑤ 给方案","结论先行：首发「作品集叙述 + STAR」两组，薪资、走查、远程放在同一包里；上架前先审校。",
 f'<h3>专家 4 问</h3><div class="grid2">{exp}</div><h3>重写后的需求</h3><div class="sheet"><p style="margin:0">{H(REWRITE)}</p></div>'
 +'<h3>和已有方向的分工</h3>'+table(["方向","它管什么","29 怎么接"],esc_rows(DIVISION))
 +'<h3>原需求没提、先定下来的 6 件事</h3>'+table(["事项","决定","原因 / 证据"],esc_rows(DECIDE))
 +'<h3>① 三类买家：语言困难和付费触发点</h3>'+table(["买家","什么时候会买","具体语言困难","付费意愿","怎么处理"],esc_rows(BUYERS))
 +'<h3>② MVP 和不做清单</h3><div class="grid2"><div>'+table(["模块","内容"],esc_rows([(a,sh(b)) for a,b in MVP]))+'</div><div class="card"><h4>不做</h4><ul class="tight">'+"".join(f"<li>{H(x)}</li>" for x in NOTDO)+'</ul><p class="mark">英文质量怎么校对：工具初筛 → 人工判定 → 母语审校 → 退回原因记录（见 03 三分支图）。</p></div></div>'
 +'<h3>③ 定价阶梯（全部是建议值）和售后边界</h3>'+table(["档位","内容","价格","对照"],esc_rows(PRICE))+'<ul class="tight">'+"".join(f"<li>{H(x)}</li>" for x in AFTER)+'</ul><p class="mark">对照样本来自任务书：第三方榜单口径的「累计已售」，不是月销量，也不能乘出收入。</p>'
 +'<h3>④ 7 天验证</h3>'+table(["天","做什么","产出"],esc_rows(PLAN))+table(["线","标准"],esc_rows(LINES))
 +'<h3>⑤ 标题、样稿结构、风险</h3><div class="grid3"><div class="card"><h4>3 条标题</h4><ol class="tight">'+"".join(f"<li>{H(x)}</li>" for x in TITLES)+'</ol></div><div class="card"><h4>样稿展示结构</h4><ol class="tight">'+"".join(f"<li>{H(x)}</li>" for x in DEMO)+'</ol></div><div class="card"><h4>风险避坑</h4><ul class="tight">'+"".join(f"<li>{H(x)}</li>" for x in RISK5)+'</ul></div></div>'
 +'<h3>需要你本人确认</h3><ul class="tight">'+"".join(f"<li>{H(x)}</li>" for x in CONFIRM)+"</ul>")
tiers=sec("tiers","02","年薪四档各自怎么用 AI（全部是推断）","同一套语料，在不同层级要回答的问题不一样。",
 table(["年薪档","角色视角","评估闭环","对抗检查","目标函数"],esc_rows(TIERS)))
rows=[]
for i,r in enumerate(ranked,1):
    sha,dt,stars=cdate(r); tot=r[1]+r[2]+r[3]+r[4]
    rows.append([str(i),f'<a href="https://github.com/{H(r[0])}">{H(r[0])}</a>',f'<code>{sha}</code>',dt,str(stars),H(str(verified.get(r[0],{}).get("license"))),f'<span class="score">{tot}</span><br><small>{r[1]}/{r[2]}/{r[3]}/{r[4]}</small>',badge(r[5]),H(r[6]),H(r[8])])
ts=sorted(v.get("checked_at","") for v in verified.values())
def sht(x):
    try: return (datetime.datetime.fromisoformat(x.replace("Z","+00:00"))+datetime.timedelta(hours=8)).strftime("%Y-%m-%d %H:%M:%S")
    except Exception: return x
s3=t3.get("search",{}).get("sum",{}); wg=t3.get("writegood",{}); pp=t3.get("papaparse",{}); ga=t3b.get("genanki",{}); pl=t3b.get("proselint",{})
top3=[["krisk/Fuse 7.5.0",f"16 个检索词（含错字 timezne、中文「薪资」）分别给 Fuse 和本站 phrase-core，看期望条目是否在前 5",f"前 5 命中：本站 {s3.get('core_hit5')}/{s3.get('total')}，Fuse {s3.get('fuse_hit5')}/{s3.get('total')}；平均返回条数本站 {s3.get('core_avg_n')}、Fuse {s3.get('fuse_avg_n')}。Fuse 在「empty state」上没把 WT03 排进前 5；本站要求每个词都命中，结果少而准，但多词查询里一个词对不上就会漏",badge("实测通过")],
 ["btford/write-good 1.0.8",f"把 70 条语料按每个候选槽值渲染成 {wg.get('texts')} 句，逐句体检",f"首轮 {fr['writegood']['flags']} 条提示：被动 11、弱化词 10、模糊词 4、啰嗦 4、模糊兼弱化 1。人工判定只有 Q11 的 very small 值得改（改成 tight，见 09 第 1 轮），改后 {wg.get('flags')} 条；hourly 被当成弱化词、口语里的 is done 被当成被动，都是误报",badge("实测通过")],
 ["kerrickstaley/genanki 0.13.1",f"语料导出 .apkg，解包读 SQLite",f"{ga.get('notes')} 条笔记、{ga.get('cards')} 张卡、{ga.get('distinct_guid')} 个不同 guid，guid 由 id 派生可复现；{ga.get('apkg_bytes')} 字节。Anki 桌面版导入：受限（本机未安装）",badge("实测通过")]]
extra=[["mholt/PapaParse 5.7.2","回读页面同款 CSV 导出",f"{pp.get('rows')} 行，错误 {pp.get('errors')}，含引号逗号的字段逐条一致：{pp.get('quotes_ok')}",badge("实测通过")],
 ["amperser/proselint 0.16.0","整份英文语料体检",f"首轮 {fr['proselint']['flags']} 条：very（同 write-good，已改）和把 from 12:00 to 13:30 当成日期区间（误报）；改后 {pl.get('count')} 条，剩下的是那条误报",badge("实测通过")],
 ["LanguageTool-org/languagetool","想做语法检查","本机没有 Java，未运行；命令见上表",badge("实测受限")]]
repo_imgs="".join(f'<figure style="margin:0"><img src="diagrams/repo-{i:02d}.svg" alt="{H(r[0])}：总分 {r[1]+r[2]+r[3]+r[4]}，{H(r[6])}" loading="lazy" width="640" height="250"></figure>' for i,r in enumerate(ranked,1))
cmds="".join(f"<li><b>{H(r[0])}</b>：<code>{H(r[9])}</code></li>" for r in ranked)
repos=sec("repos","03",f"GitHub 项目（{len(REPOS)} 个，逐个核验最新 commit 和许可）",
 f"核验时间 {sht(ts[0]) if ts else ''} – {sht(ts[-1]) if ts else ''}（上海时间），通过 GitHub 连接器读 commit 和仓库信息，每次调用间隔 1 秒以上。评分：业务适配 40 / 本地远程协同 30 / 运行追踪恢复 20 / 维护许可 10。",
 table(["#","仓库","commit","日期（上海）","★","许可","分","状态","核心机制","局限"],rows)
 +'<h3>Top 3 实测（另加 3 项补充）</h3>'+table(["项目","做了什么","结果","状态"],top3+extra)
 +'<h3>首轮失败与修复</h3>'+table(["测试","首轮发现","原因","处理","类型"],esc_rows(FIRSTRUN))
 +f'<h3>最值得移植的机制</h3><div class="sheet"><p style="margin:0">{H(PORT)}</p></div>'
 +'<h3>三分支：语料入库的正常 / 超时 / 人工退回</h3><img src="diagrams/three-branch.svg" alt="自写语料经过工具初筛和母语审校：通过则入付费包；审校 48 小时未回标未审校只自用；退回则写原因、改写后重新初筛" width="760" height="330" style="max-width:100%;height:auto;background:#fff;border:1px solid var(--line)">'
 +f'<h3>每个仓库一张图</h3><div class="repo-grid">{repo_imgs}</div>'
 +'<h3>没有纳入</h3>'+table(["仓库","原因"],esc_rows(EXCLUDED))
 +f'<details><summary>复现命令（逐个仓库）</summary><ul class="tight">{cmds}</ul></details>')
first=sec("first","04","第一性原理 7 问","",
 '<ol class="steps">'+"".join(f"<li><b>{H(q)}</b> {H(a)}</li>" for q,a in FIRST)+'</ol><h3>结论和行动</h3><div class="sheet"><ul class="tight">'+"".join(f"<li>{H(x)}</li>" for x in CONCL)+"</ul></div>")
site=sec("site","05","这个网站本身","",
 f'''<div class="grid2"><div class="card"><h3 class="ch">文件</h3><ul class="tight"><li><code>data/corpus.json</code>：70 条语料（{CORPUS_KB} KB 的 corpus.js 内联给页面）</li><li><code>lib/phrase-core.js</code>：检索、句型渲染、改写比对、导出、校验的纯函数</li><li><code>app.js</code>：练习器界面</li><li><code>trials/</code>：t1 核心单测、t3 / t3b Top 3、t5 页面测试</li><li><code>_corpus.py / _content.py / _gen_site.py</code>：生成本页和 report.md</li></ul><p><a href="report.md">完整报告 report.md</a> · <a href="{REPO}">仓库</a></p></div>
<figure class="card" style="margin:0"><img id="img-cards" alt="系着红蓝细绳的一叠淡蓝卡片，旁边是印章和耳机（AI 生成）" width="720" height="540" style="width:100%;height:auto"><figcaption><span class="ai">AI 生成</span>插图，示意「卡片 + 跟读」，不是实物产品照。</figcaption></figure></div>''')
scale=sec("scale","06","放大 100 倍：不改代码，会先坏在哪","只分析，没有改代码。",
 table(["放大什么","会怎样","以后怎么改"],esc_rows([(a,sh(b),c) for a,b,c in SCALE])))
risks=sec("risks","07","20 项风险，对照 HMI 求职主线","这条副业的底线是：不拖慢你转 HMI 的主线。",
 table(["#","风险","对 HMI 主线的影响","处理"],[[str(i),H(a),H(b),H(c)] for i,(a,b,c) in enumerate(RISKS,1)]))
models=sec("models","08","20 个思维模型 + 补充","",
 '<div class="grid2">'+table(["#","模型","在本方向的用法"],[[str(i),H(a),H(b)] for i,(a,b) in enumerate(MODELS[:10],1)])+table(["#","模型","在本方向的用法"],[[str(i),H(a),H(b)] for i,(a,b) in enumerate(MODELS[10:],11)])+'</div><h3>补充模型</h3>'+table(["模型","用法"],esc_rows(EXTRA))
 +'<figure class="card" style="margin:16px 0 0;max-width:560px"><img id="img-desk" alt="清晨的书桌：笔记本电脑上是车载仪表线框图，旁边有双时区时钟和钉在软木板上的航空信封（AI 生成）" width="720" height="540" style="width:100%;height:auto"><figcaption><span class="ai">AI 生成</span>插图：远程协作场景。屏幕上的仪表线框是生成的示意，不是真实车型。</figcaption></figure>')
rr="".join(f'<div class="round"><b>第 {i} 轮 · {H(r["title"])}</b><p style="margin:4px 0"><b>发现：</b>{H(r["found"])}</p><p style="margin:4px 0"><b>改动：</b>{H(r["fix"])}</p><p style="margin:4px 0" class="tw"><b>检查：</b>{H(r["check"])}</p></div>' for i,r in enumerate(rounds,1))
rounds_sec=sec("rounds","09","去 AI 味：5 轮，每轮修一个真问题","完整记录在 iterations/ROUND_LOG.md。",rr or "<p>（待完成）</p>")
vr=[]
if t1: vr.append(["t1 核心单测（node）",f"{t1.get('pass')} 通过 / {t1.get('fail')} 失败"])
if s3: vr.append(["t3 检索对照",f"本站前 5 命中 {s3.get('core_hit5')}/{s3.get('total')}"])
if ga: vr.append(["t3b .apkg",f"{ga.get('notes')} 笔记 / {ga.get('cards')} 卡"])
if t4: vr.append(["t4 放大 100 倍检索（node）",f"{t4.get('items')} 条，每次最多 {t4.get('max_ms'):.0f} ms"])
if t5:
    vr.append(["t5 页面测试（本地，Chromium）",f"{t5.get('pass')} 通过 / {t5.get('fail')} 失败"])
    vr.append(["axe（多个状态）",f"违规 {t5.get('axe_total')} 处"])
    vr.append(["390px 宽度横向溢出",f"{t5.get('overflow_390')}"])
    vr.append(["麦克风调用 / 对外请求",f"{t5.get('mic_calls')} 次 / {t5.get('external_requests')} 次"])
if t5l: vr.append(["t5 线上页面重跑",f"{t5l.get('pass')} 通过 / {t5l.get('fail')} 失败；axe {t5l.get('axe_total')}；390px 溢出 {t5l.get('overflow_390')}"])
if heads: vr.append(["curl HEAD（线上全部文件）",f"{heads.get('ok')}/{heads.get('total')} 返回 200（{heads.get('at')}，上海时间）"])
verify=sec("verify","10","验证","这一节只放验证结果：数字来自 trials/ 下的结果文件，生成页面时读取。",
 table(["检查","结果"],esc_rows(vr),"vt")+'<p class="mark">没有验证的：语料的英文自然度（未审校）、Anki 桌面版导入、真实设备上的语音效果、任何销售数据（没有）。</p>')
nav=[("tool","练习器"),("brief","01 需求"),("tiers","02 四档"),("repos","03 仓库"),("first","04 七问"),("site","05 本站"),("scale","06 放大"),("risks","07 风险"),("models","08 模型"),("rounds","09 去AI味"),("verify","10 验证")]
page=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>方向 29｜英文作品集讲解与面试语料练习器</title><meta name="description" content="70 条自写英文语料：作品集叙述、STAR、作品走查、薪资沟通、远程协作。检索、句型替换、浏览器朗读、改写比对、导出 Anki / CSV。">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 16 16%22%3E%3Crect width=%2216%22 height=%2216%22 fill=%22%23eaf1f8%22/%3E%3Ccircle cx=%228%22 cy=%228%22 r=%225%22 fill=%22none%22 stroke=%22%23141414%22 stroke-width=%221.5%22/%3E%3C/svg%3E"><link rel="stylesheet" href="styles.css"></head><body><a class="skip" href="#main">跳到正文</a>
<header class="top"><nav aria-label="页面目录"><span class="par">PAR AVION · 29</span>{"".join(f'<a href="#{a}">{H(b)}</a>' for a,b in nav)}</nav></header>
<main id="main">{hero}{tool}{brief}{tiers}{repos}{first}{site}{scale}{risks}{models}{rounds_sec}{verify}</main>
<footer>语料为作者自写，未经母语审校；不代写作品集，不承诺任何面试结果。价格、阈值是建议值，判断标「推断」。时间均为上海时间。插图标「AI 生成」。代码 MIT。· 生成于 {datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}（上海时间）</footer>
<script src="lib/phrase-core.js"></script><script src="data/corpus.js"></script><script src="app.js"></script><script src="assets/img-data.js"></script>
<script>(function(){{var m={{"img-hero":"hero-airmail","img-cards":"cards-stack","img-desk":"remote-desk"}};for(var k in m){{var e=document.getElementById(k);if(e&&window.IMG)e.src=window.IMG[m[k]];}}}})();</script>
</body></html>'''
open("index.html","w").write(page)
def mt(head,rows): return "| "+" | ".join(head)+" |\n|"+"---|"*len(head)+"\n"+"".join("| "+" | ".join(str(c).replace("|","\\|").replace("\n"," ") for c in r)+" |\n" for r in rows)+"\n"
strip=lambda s: re.sub(r"<[^>]+>","",s)
md=[f"# 方向 29｜外企与海外远程求职：英文作品集表达与面试语料库 — 完整报告\n\n在线页面：{URL}\n仓库：{REPO}\n\n> 70 条语料全部自写，未经母语审校。价格、阈值为建议值；判断标推断。时间均为上海时间。\n",
 "## 01 重写需求\n\n### 专家 4 问\n\n"+"".join(f"{i}. **{q}** {a}\n" for i,(q,a) in enumerate(EXPERT,1)),
 f"\n### 重写后的需求\n\n{REWRITE}\n\n### 和已有方向的分工\n\n"+mt(["方向","它管什么","29 怎么接"],DIVISION)+"### 先定下来的 6 件事\n\n"+mt(["事项","决定","原因 / 证据"],DECIDE),
 "### ① 三类买家\n\n"+mt(["买家","什么时候会买","具体语言困难","付费意愿","怎么处理"],BUYERS),
 "### ② MVP 和不做清单\n\n"+mt(["模块","内容"],[(a,sh(b)) for a,b in MVP])+"不做：\n\n"+"".join(f"- {x}\n" for x in NOTDO)+"\n校对流程：工具初筛 → 人工判定 → 母语审校 → 退回原因记录。\n\n",
 "### ③ 定价（建议值）与售后\n\n"+mt(["档位","内容","价格","对照"],PRICE)+"".join(f"- {x}\n" for x in AFTER),
 "\n### ④ 7 天验证\n\n"+mt(["天","做什么","产出"],PLAN)+mt(["线","标准"],LINES),
 "### ⑤ 标题、样稿结构、风险\n\n标题：\n\n"+"".join(f"{i}. {x}\n" for i,x in enumerate(TITLES,1))+"\n样稿结构：\n\n"+"".join(f"{i}. {x}\n" for i,x in enumerate(DEMO,1))+"\n风险：\n\n"+"".join(f"- {x}\n" for x in RISK5)+"\n### 需要你本人确认\n\n"+"".join(f"- {x}\n" for x in CONFIRM),
 "\n## 02 年薪四档的 AI 思维（推断）\n\n"+mt(["年薪档","角色视角","评估闭环","对抗检查","目标函数"],TIERS),
 f"## 03 GitHub 项目\n\n核验时间 {sht(ts[0]) if ts else ''} – {sht(ts[-1]) if ts else ''}（上海时间）。评分：业务适配 40 / 本地远程协同 30 / 运行追踪恢复 20 / 维护许可 10。\n\n"
 +mt(["#","仓库","commit","日期","★","许可","分","状态","核心机制","移植","局限","复现命令"],[[i,r[0],cdate(r)[0],cdate(r)[1],cdate(r)[2],verified.get(r[0],{}).get("license"),r[1]+r[2]+r[3]+r[4],r[5],r[6],r[7],r[8],BT+r[9]+BT] for i,r in enumerate(ranked,1)])
 +"### Top 3 实测与补充\n\n"+mt(["项目","做了什么","结果","状态"],[[strip(c) for c in r] for r in top3+extra])+"### 首轮失败与修复\n\n"+mt(["测试","首轮发现","原因","处理","类型"],FIRSTRUN)+f"### 最值得移植的机制\n\n{PORT}\n\n三分支图：diagrams/three-branch.svg；每个仓库一张图：diagrams/repo-01.svg … repo-{len(ranked):02d}.svg\n\n### 没有纳入\n\n"+mt(["仓库","原因"],EXCLUDED),
 "## 04 第一性原理 7 问\n\n"+"".join(f"{i}. **{q}** {a}\n" for i,(q,a) in enumerate(FIRST,1))+"\n结论和行动：\n\n"+"".join(f"- {x}\n" for x in CONCL),
 "\n## 05 网站\n\n- 页面："+URL+"\n- 风格：航空信封（淡蓝信纸、红蓝斜纹边、黑色邮戳、打字机字体点缀）\n- 交互工具：语料检索与改写练习器（index.html#tool）\n- AI 生成插图 3 张：media/ai/hero-airmail.jpg、cards-stack.jpg、remote-desk.jpg（页面内联压缩版 assets/img-data.js）\n- 部署：main 和 gh-pages 两个分支，Pages 从 gh-pages 分支发布，不用 Actions\n",
 "\n## 06 放大 100 倍（只分析，不改代码）\n\n"+mt(["放大什么","会怎样","以后怎么改"],[(a,sh(b),c) for a,b,c in SCALE]),
 "## 07 20 项风险（对照 HMI 主线）\n\n"+mt(["#","风险","对 HMI 主线的影响","处理"],[[i,a,b,c] for i,(a,b,c) in enumerate(RISKS,1)]),
 "## 08 20 个思维模型 + 补充\n\n"+mt(["#","模型","用法"],[[i,a,b] for i,(a,b) in enumerate(MODELS,1)])+"补充：\n\n"+mt(["模型","用法"],EXTRA),
 "## 09 去 AI 味 5 轮\n\n见 iterations/ROUND_LOG.md。\n\n"+"".join(f"- 第 {i} 轮 {r['title']}：{r['fix']}\n" for i,r in enumerate(rounds,1)),
 "\n## 10 验证\n\n"+mt(["检查","结果"],vr)+"没有验证的：语料的英文自然度（未审校）、Anki 桌面版导入、真实设备上的语音效果、任何销售数据（没有）。\n"]
open("report.md","w").write("\n".join(md))
print("ok",len(page),"lit",N_LIT,"kb",CORPUS_KB,"repos",len(ranked))

log=["# 去 AI 味 5 轮记录\n\n每轮先找出一个真实问题，再改，再检查。时间均为上海时间（2026-12-17）。\n"]
for i,r in enumerate(rounds,1):
    log.append(f"## R{i} {r['title']}\n\n- 发现：{r['found']}\n- 改动：{r['fix']}\n- 检查：{r['check']}\n")
open("iterations/ROUND_LOG.md","w").write("\n".join(log))
