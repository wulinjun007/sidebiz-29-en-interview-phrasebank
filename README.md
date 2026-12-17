# 方向 29｜英文作品集讲解与面试语料练习器

给准备外企、出海游戏厂或海外远程设计岗的设计师和产品经理。70 条自写英文语料（50 条句型 + 20 个问答），分作品集叙述、STAR 行为面试、作品走查、薪资沟通、远程协作 5 个场景；可以检索、换句型槽、用浏览器自带语音朗读（不开麦克风）、做中译英改写比对，导出 Anki 文本和 CSV。记录只存在浏览器 localStorage。

- 在线页面：https://wulinjun007.github.io/sidebiz-29-en-interview-phrasebank/
- 完整报告：report.md

## 目录

| 路径 | 内容 |
|---|---|
| index.html / app.js / styles.css | 页面和练习器 |
| data/corpus.json、corpus.js | 语料（自写） |
| lib/phrase-core.js | 纯函数：检索、句型渲染、改写比对、导出、校验 |
| samples/verified-repos.json | 仓库核验记录（commit、许可、star） |
| diagrams/ | 每个仓库一张 SVG，加三分支图 |
| trials/ | t1 核心、t3/t3b Top 3、t4 放大、t5 页面测试及结果 |
| iterations/ | 5 轮去 AI 味记录 |
| _corpus.py / _content.py / _gen_site.py | 生成语料、页面和 report.md |

## 重跑测试

```bash
cd trials
npm i fuse.js write-good papaparse playwright-core@1 axe-core
node t1_core.cjs && node t3_top3.mjs && node t4_scale.cjs
python3 -m venv .venv && .venv/bin/pip install genanki proselint && .venv/bin/python t3b_genanki_proselint.py
node t5_page.mjs
```

语料为作者自写，未经母语审校；没有使用付费课程、他人语料或公司内部资料。不代写作品集，不承诺任何面试结果。插图为 AI 生成（原图不进仓库，页面使用 assets/img-data.js 里的压缩版）。

代码 MIT 许可。
