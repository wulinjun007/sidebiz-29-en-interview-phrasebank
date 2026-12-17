/* 方向 29 练习器：检索、句型替换、朗读（浏览器 TTS）、改写比对、导出。数据只存在本机。 */
(function () {
  var C = window.PhraseCore, data = window.CORPUS, items = data.items, SC = data.scenes;
  var LS = "pb29:v1";
  var st = { scene: "all", kind: "all", q: "", sel: null, vals: {}, star: [], rate: 0.9 };
  try { var saved = JSON.parse(localStorage.getItem(LS) || "{}"); st.vals = saved.vals || {}; st.star = saved.star || []; st.rate = saved.rate || 0.9; } catch (e) {}
  function save() { try { localStorage.setItem(LS, JSON.stringify({ vals: st.vals, star: st.star, rate: st.rate })); } catch (e) {} }
  function $(s, r) { return (r || document).querySelector(s); }
  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    for (var k in attrs || {}) { if (k === "text") n.textContent = attrs[k]; else if (k.slice(0, 2) === "on") n.addEventListener(k.slice(2), attrs[k]); else n.setAttribute(k, attrs[k]); }
    (kids || []).forEach(function (c) { if (c != null) n.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
    return n;
  }
  function byId(id) { for (var i = 0; i < items.length; i++) if (items[i].id === id) return items[i]; }
  function vals(it) { return st.vals[it.id] || {}; }
  function results() { return C.search(items, st.q, st.scene, st.kind); }
  var list = $("#pb-list"), detail = $("#pb-detail"), count = $("#pb-count"), live = $("#pb-live");
  function say(msg) { live.textContent = ""; setTimeout(function () { live.textContent = msg; }, 30); }

  function renderList() {
    var rs = results();
    count.textContent = rs.length + " 条" + (st.q ? "（检索：" + st.q + "）" : "");
    list.innerHTML = "";
    if (!rs.length) { list.appendChild(el("li", { class: "pb-empty", text: "没有匹配的语料。换个词，或者把场景切回「全部」。" })); return; }
    rs.forEach(function (it) {
      var b = el("button", { type: "button", class: "pb-item", "data-id": it.id, "aria-pressed": String(st.sel === it.id), onclick: function () { select(it.id); } }, [
        el("span", { class: "pb-tag", text: it.id + " · " + SC[it.scene] + (it.kind === "qa" ? " · 问答" : "") }),
        el("span", { class: "pb-en", lang: "en", text: it.kind === "qa" ? it.q : C.render(it.en, vals(it), it) }),
        st.star.indexOf(it.id) >= 0 ? el("span", { class: "pb-star", "aria-label": "已收藏", text: "★" }) : null
      ]);
      list.appendChild(el("li", {}, [b]));
    });
  }
  function select(id) { st.sel = id; renderList(); renderDetail(); }

  function slotControl(it, k) {
    var opts = it.slots[k] || [], cur = vals(it)[k], custom = cur != null && opts.indexOf(cur) < 0;
    var wrap = el("span", { class: "pb-slot" });
    var sel = el("select", { "aria-label": "替换 " + k, "data-slot": k });
    opts.forEach(function (o) { var op = el("option", { value: o, text: o }); if (!custom && (cur ? cur === o : opts[0] === o)) op.selected = true; sel.appendChild(op); });
    var oc = el("option", { value: "__custom", text: "自己填…" }); if (custom) oc.selected = true; sel.appendChild(oc);
    var inp = el("input", { type: "text", "aria-label": "自定义 " + k, "data-custom": k, placeholder: "输入你的内容", class: "pb-custom" });
    if (custom) inp.value = cur; else inp.hidden = true;
    sel.addEventListener("change", function () {
      var v = st.vals[it.id] = st.vals[it.id] || {};
      if (sel.value === "__custom") { inp.hidden = false; inp.focus(); v[k] = inp.value || ""; } else { inp.hidden = true; v[k] = sel.value; }
      save(); refreshSay(it);
    });
    inp.addEventListener("input", function () { (st.vals[it.id] = st.vals[it.id] || {})[k] = inp.value; save(); refreshSay(it); });
    wrap.appendChild(sel); wrap.appendChild(inp); return wrap;
  }
  function refreshSay(it) {
    $("#pb-say").textContent = C.render(it.en, vals(it), it);
    $("#pb-zh").textContent = C.render(it.zh, vals(it), it);
    var li = list.querySelector('[data-id="' + it.id + '"] .pb-en'); if (li && it.kind !== "qa") li.textContent = C.render(it.en, vals(it), it);
  }

  function renderDetail() {
    var it = byId(st.sel); detail.innerHTML = "";
    if (!it) { detail.appendChild(el("p", { class: "pb-hint", text: "从左边选一条语料。选中后可以换句型槽、朗读、做改写练习。" })); return; }
    var head = el("div", { class: "pb-dhead" }, [el("span", { class: "pb-stamp", text: it.id }), el("span", { text: SC[it.scene] + (it.kind === "qa" ? " · 问答" : " · 句型") })]);
    detail.appendChild(head);
    if (it.kind === "qa") {
      detail.appendChild(el("h3", { lang: "en", class: "pb-q", text: it.q }));
      detail.appendChild(el("p", { class: "pb-qzh", text: it.qzh }));
      detail.appendChild(el("p", { class: "pb-frame" }, [el("b", { text: "回答框架：" }), it.frame]));
    }
    var slots = C.slotsOf(it.en);
    if (slots.length) {
      var row = el("div", { class: "pb-slots" }, [el("span", { class: "pb-lab", text: "换句型槽" })]);
      slots.forEach(function (k) { row.appendChild(el("label", { class: "pb-slotlab" }, [el("span", { class: "pb-k", text: "{" + k + "}" }), slotControl(it, k)])); });
      detail.appendChild(row);
    }
    detail.appendChild(el("p", { class: "pb-say", id: "pb-say", lang: "en" }));
    detail.appendChild(el("p", { class: "pb-zh", id: "pb-zh" }));
    if (it.note) detail.appendChild(el("p", { class: "pb-note" }, [el("b", { text: "用法：" }), it.note]));
    if (it.literal) detail.appendChild(el("div", { class: "pb-lit" }, [el("span", { class: "pb-x", text: "直译版" }), el("s", { lang: "en", text: it.literal }), el("span", { class: "pb-why", text: it.why || "" })]));
    var starOn = st.star.indexOf(it.id) >= 0;
    var bar = el("div", { class: "pb-bar" }, [
      el("button", { type: "button", class: "btn", id: "pb-speak", onclick: function () { speak(C.render(it.en, vals(it), it)); } }, ["▶ 朗读"]),
      el("label", { class: "pb-rate" }, ["语速 ", (function () { var s = el("select", { id: "pb-rate" }); [0.75, 0.9, 1].forEach(function (r) { var o = el("option", { value: String(r), text: r + "×" }); if (r === st.rate) o.selected = true; s.appendChild(o); }); s.addEventListener("change", function () { st.rate = +s.value; save(); }); return s; })()]),
      el("button", { type: "button", class: "btn ghost", id: "pb-starbtn", "aria-pressed": String(starOn), onclick: function () { var i = st.star.indexOf(it.id); if (i >= 0) st.star.splice(i, 1); else st.star.push(it.id); save(); renderList(); renderDetail(); say(i >= 0 ? "已取消收藏" : "已收藏 " + it.id); } }, [starOn ? "★ 已收藏" : "☆ 收藏"])
    ]);
    detail.appendChild(bar);
    detail.appendChild(el("p", { class: "pb-tts", id: "pb-tts", role: "status" }));
    var ta = el("textarea", { id: "pb-try", rows: "3", lang: "en", placeholder: "看上面的中文，用英文写一遍，不要偷看英文" });
    var out = el("div", { id: "pb-diff", class: "pb-diff", "aria-live": "polite" });
    detail.appendChild(el("div", { class: "pb-rw" }, [el("label", { for: "pb-try", class: "pb-lab", text: "改写练习：看中文写英文" }), ta,
      el("button", { type: "button", class: "btn", id: "pb-check", onclick: function () {
        var d = C.wordDiff(C.render(it.en, vals(it), it), ta.value); out.innerHTML = "";
        if (!ta.value.trim()) { out.appendChild(el("p", { text: "先写一句再比对。" })); return; }
        var p = el("p", { class: "pb-dl", lang: "en" });
        d.parts.forEach(function (x) { p.appendChild(el(x.t === "same" ? "span" : x.t === "miss" ? "ins" : "del", { class: "d-" + x.t, title: x.t === "miss" ? "参考句里有，你没写" : x.t === "extra" ? "你写了，参考句里没有" : "一致" , text: x.w })); p.appendChild(document.createTextNode(" ")); });
        out.appendChild(p);
        var miss = d.parts.filter(function (x) { return x.t === "miss"; }).length, extra = d.parts.filter(function (x) { return x.t === "extra"; }).length;
        out.appendChild(el("p", { class: "pb-sum", text: "和参考句对上 " + Math.round(d.recall * 100) + "% 的词（漏 " + miss + " 个，多 " + extra + " 个）。这只是用词对照，不是对错判定：意思对、说法不同也完全可以。" }));
      } }, ["比对"]), out]));
    refreshSay(it);
  }

  function speak(text) {
    var msg = $("#pb-tts");
    if (!("speechSynthesis" in window) || typeof SpeechSynthesisUtterance === "undefined") { msg.textContent = "这个浏览器不支持朗读。可以复制英文句子到系统自带的朗读功能。"; return; }
    var go = function () {
      var v = C.pickVoice(speechSynthesis.getVoices(), "en-US");
      if (!v) { msg.textContent = "这台设备没有找到英文语音。可以在系统设置里添加英文语音后刷新页面。"; return; }
      var u = new SpeechSynthesisUtterance(text); u.voice = v; u.lang = v.lang; u.rate = st.rate;
      speechSynthesis.cancel(); speechSynthesis.speak(u); msg.textContent = "朗读中：" + v.name + "（" + v.lang + "），浏览器自带语音，只作跟读参考。";
    };
    if (speechSynthesis.getVoices().length) go();
    else { var done = false; var h = function () { if (!done) { done = true; go(); } }; speechSynthesis.addEventListener("voiceschanged", h, { once: true }); setTimeout(h, 1200); }
  }

  function download(name, text, type) {
    var url = URL.createObjectURL(new Blob([text], { type: type })), a = el("a", { href: url, download: name });
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
  }
  function scopeItems() { var s = $("#pb-scope").value; return s === "star" ? items.filter(function (it) { return st.star.indexOf(it.id) >= 0; }) : results(); }
  $("#pb-csv").addEventListener("click", function () { var xs = scopeItems(); if (!xs.length) { say("没有可导出的条目"); return; } download("phrasebank-" + xs.length + ".csv", C.toCSV(xs, st.vals), "text/csv;charset=utf-8"); say("已导出 CSV，" + xs.length + " 条"); });
  $("#pb-anki").addEventListener("click", function () { var xs = scopeItems(); if (!xs.length) { say("没有可导出的条目"); return; } download("phrasebank-anki-" + xs.length + ".txt", C.toAnki(xs, st.vals), "text/plain;charset=utf-8"); say("已导出 Anki 文本，" + xs.length + " 条"); });
  Array.prototype.forEach.call(document.querySelectorAll('input[name="pb-scene"]'), function (r) { r.addEventListener("change", function () { st.scene = r.value; renderList(); }); });
  $("#pb-kind").addEventListener("change", function (e) { st.kind = e.target.value; renderList(); });
  var t; $("#pb-q").addEventListener("input", function (e) { clearTimeout(t); t = setTimeout(function () { st.q = e.target.value.trim(); renderList(); }, 120); });
  renderList(); renderDetail();
  window.__pb = st;
})();
