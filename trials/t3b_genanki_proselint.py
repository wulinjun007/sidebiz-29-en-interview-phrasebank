# t3b：genanki 生成 .apkg 并解包核对；proselint 体检英文
import json, zipfile, sqlite3, tempfile, os, re, subprocess, datetime
import genanki
data=json.load(open("../data/corpus.json"))
SLOT=re.compile(r"\{([a-z0-9_]+)\}",re.I)
def render(t,it): return SLOT.sub(lambda m:(it.get("slots",{}).get(m.group(1)) or [m.group(0)])[0],t)
model=genanki.Model(1607392319,"EN Phrasebank",fields=[{"name":"Front"},{"name":"Back"},{"name":"Note"}],
  templates=[{"name":"Card 1","qfmt":"{{Front}}","afmt":"{{FrontSide}}<hr id=answer>{{Back}}<br><small>{{Note}}</small>"}])
deck=genanki.Deck(2059400110,"EN Interview Phrasebank (sample)")
for it in data["items"]:
    front=it["q"] if it["kind"]=="qa" else render(it["zh"],it)
    deck.add_note(genanki.Note(model=model,fields=[front,render(it["en"],it),it.get("note","")],tags=[it["scene"]]+[t.replace(" ","_") for t in it.get("tags",[])],guid=genanki.guid_for(it["id"])))
out="out/phrasebank-sample.apkg"; os.makedirs("out",exist_ok=True); genanki.Package(deck).write_to_file(out)
z=zipfile.ZipFile(out); names=z.namelist(); tmp=tempfile.mkdtemp(); z.extract("collection.anki2",tmp)
db=sqlite3.connect(os.path.join(tmp,"collection.anki2"))
notes=db.execute("select count(*) from notes").fetchone()[0]; cards=db.execute("select count(*) from cards").fetchone()[0]
tags=sorted({t for (s,) in db.execute("select tags from notes") for t in s.split()})
guids=db.execute("select count(distinct guid) from notes").fetchone()[0]
# 稳定 guid：再生成一次，guid 应一致（改了内容后 Anki 能更新而不是新建）
g2=[genanki.guid_for(it["id"]) for it in data["items"]]; stable=len(set(g2))==len(g2)
gen={"apkg_bytes":os.path.getsize(out),"zip_entries":names,"notes":notes,"cards":cards,"distinct_guid":guids,"guid_from_id":stable,"scene_tags":[t for t in tags if t in data["scenes"]]}
# proselint
txt="\n\n".join(render(it["en"],it) for it in data["items"])
open("out/corpus_en.txt","w").write(txt)
p=subprocess.run([".venv/bin/proselint","check","out/corpus_en.txt"],capture_output=True,text=True)
lines=[l for l in (p.stdout+p.stderr).splitlines() if l.strip()]
res={"test":"t3_genanki_proselint","at":datetime.datetime.now().isoformat(),"genanki":gen,"proselint":{"exit":p.returncode,"lines":lines[:60],"count":len(lines)}}
json.dump(res,open("t3b_result.json","w"),ensure_ascii=False,indent=1)
print(json.dumps(gen,ensure_ascii=False)); print("proselint exit",p.returncode,len(lines)); print("\n".join(lines[:40]))
