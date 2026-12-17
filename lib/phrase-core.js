/* phrase-core.js — 纯函数：句型渲染、检索、改写比对、导出、校验。MIT。 */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.PhraseCore = factory();
})(typeof self !== "undefined" ? self : this, function () {
  var SLOT = /\{([a-z0-9_]+)\}/gi;
  function slotsOf(t) { var s = [], m; SLOT.lastIndex = 0; while ((m = SLOT.exec(t || ""))) if (s.indexOf(m[1]) < 0) s.push(m[1]); return s; }
  function render(t, values, item) {
    return String(t || "").replace(SLOT, function (all, k) {
      if (values && values[k] != null && String(values[k]).trim() !== "") return String(values[k]).trim();
      if (item && item.slots && item.slots[k] && item.slots[k].length) return item.slots[k][0];
      return all;
    });
  }
  function norm(s) { return String(s || "").toLowerCase().replace(/[’']/g, "'").replace(/[^a-z0-9'\u4e00-\u9fff]+/g, " ").trim(); }
  function tokens(s) { return norm(s).split(/\s+/).filter(Boolean); }
  // 编辑距离 ≤1 视为近似命中（容忍一个错字）
  function near(a, b) {
    if (a === b) return true; if (Math.abs(a.length - b.length) > 1 || a.length < 4) return false;
    var i = 0, j = 0, e = 0;
    while (i < a.length && j < b.length) {
      if (a[i] === b[j]) { i++; j++; continue; }
      if (++e > 1) return false;
      if (a.length > b.length) i++; else if (b.length > a.length) j++; else { i++; j++; }
    }
    return e + (a.length - i) + (b.length - j) <= 1;
  }
  function haystack(it) {
    var slotText = Object.keys(it.slots || {}).map(function (k) { return it.slots[k].join(" "); }).join(" ");
    return [it.en, it.zh, it.note, it.q, it.qzh, it.frame, (it.tags || []).join(" "), slotText, it.literal].filter(Boolean).join(" ");
  }
  function search(items, q, scene, kind) {
    var qt = tokens(q), out = [];
    items.forEach(function (it, idx) {
      if (scene && scene !== "all" && it.scene !== scene) return;
      if (kind && kind !== "all" && it.kind !== kind) return;
      if (!qt.length) { out.push({ item: it, score: 0, idx: idx }); return; }
      var hs = haystack(it), ht = tokens(hs), nh = norm(hs), score = 0, hit = 0;
      qt.forEach(function (w) {
        var cjk = /[\u4e00-\u9fff]/.test(w);
        if (cjk ? nh.indexOf(w) >= 0 : ht.indexOf(w) >= 0) { score += 2; hit++; }
        else if (!cjk && ht.some(function (h) { return h.indexOf(w) === 0 && w.length >= 3; })) { score += 1.5; hit++; }
        else if (!cjk && ht.some(function (h) { return near(w, h); })) { score += 1; hit++; }
      });
      if (hit === qt.length) out.push({ item: it, score: score, idx: idx });
    });
    out.sort(function (a, b) { return b.score - a.score || a.idx - b.idx; });
    return out.map(function (o) { return o.item; });
  }
  // 词级 LCS 比对：返回 [{t:'same'|'miss'|'extra', w}]
  function wordDiff(ref, attempt) {
    var a = tokens(ref), b = tokens(attempt), n = a.length, m = b.length, i, j;
    var dp = []; for (i = 0; i <= n; i++) { dp.push(new Array(m + 1).fill(0)); }
    for (i = n - 1; i >= 0; i--) for (j = m - 1; j >= 0; j--) dp[i][j] = a[i] === b[j] ? dp[i + 1][j + 1] + 1 : Math.max(dp[i + 1][j], dp[i][j + 1]);
    var out = []; i = 0; j = 0;
    while (i < n && j < m) {
      if (a[i] === b[j]) { out.push({ t: "same", w: a[i] }); i++; j++; }
      else if (dp[i + 1][j] >= dp[i][j + 1]) { out.push({ t: "miss", w: a[i] }); i++; }
      else { out.push({ t: "extra", w: b[j] }); j++; }
    }
    while (i < n) out.push({ t: "miss", w: a[i++] });
    while (j < m) out.push({ t: "extra", w: b[j++] });
    var same = out.filter(function (x) { return x.t === "same"; }).length;
    return { parts: out, recall: n ? same / n : 0, refLen: n, attemptLen: m };
  }
  function csvCell(v) { v = v == null ? "" : String(v); return /[",\n\r]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }
  function rowsFor(items, values) {
    return items.map(function (it) {
      var v = (values && values[it.id]) || {};
      return { id: it.id, scene: it.scene, kind: it.kind, front: it.kind === "qa" ? it.q : render(it.zh, v, it),
        back: render(it.en, v, it), note: it.note || "", frame: it.frame || "", tags: (it.tags || []).concat([it.scene]).join(" ") };
    });
  }
  function toCSV(items, values) {
    var head = ["id", "scene", "kind", "front", "back", "note", "frame", "tags"];
    var lines = [head.join(",")].concat(rowsFor(items, values).map(function (r) { return head.map(function (h) { return csvCell(r[h]); }).join(","); }));
    return "\ufeff" + lines.join("\r\n") + "\r\n";
  }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  // Anki「导入文本」格式：制表符分隔，文件头指令声明分隔符、HTML 与标签列
  function toAnki(items, values) {
    var lines = ["#separator:tab", "#html:true", "#tags column:3", "#notetype:Basic"];
    rowsFor(items, values).forEach(function (r) {
      var back = esc(r.back) + (r.note ? "<br><small>" + esc(r.note) + "</small>" : "") + (r.frame ? "<br><i>" + esc(r.frame) + "</i>" : "");
      lines.push([esc(r.front), back, r.tags].map(function (x) { return x.replace(/[\t\r\n]+/g, " "); }).join("\t"));
    });
    return lines.join("\n") + "\n";
  }
  function validateCorpus(data) {
    var errs = [], ids = {};
    var scenes = data && data.scenes ? Object.keys(data.scenes) : [];
    (data.items || []).forEach(function (it, i) {
      var where = it.id || "#" + i;
      if (!it.id) errs.push(where + ": 缺 id"); else if (ids[it.id]) errs.push(where + ": id 重复"); ids[it.id] = 1;
      if (scenes.indexOf(it.scene) < 0) errs.push(where + ": 未知场景 " + it.scene);
      if (["phrase", "qa"].indexOf(it.kind) < 0) errs.push(where + ": 未知类型");
      if (!it.en || !it.zh) errs.push(where + ": 缺 en 或 zh");
      if (it.kind === "qa" && (!it.q || !it.frame)) errs.push(where + ": 问答缺题目或框架");
      slotsOf(it.en).forEach(function (k) { if (!it.slots || !it.slots[k] || !it.slots[k].length) errs.push(where + ": 句型槽 {" + k + "} 没有候选"); });
      Object.keys(it.slots || {}).forEach(function (k) { if (slotsOf(it.en).indexOf(k) < 0) errs.push(where + ": 候选 " + k + " 在英文里没用到"); });
    });
    return errs;
  }
  function pickVoice(voices, pref) {
    var en = (voices || []).filter(function (v) { return /^en[-_]/i.test(v.lang || ""); });
    return en.filter(function (v) { return (v.lang || "").replace("_", "-").toLowerCase() === (pref || "en-us").toLowerCase(); })[0] || en[0] || null;
  }
  return { slotsOf: slotsOf, render: render, tokens: tokens, near: near, search: search, wordDiff: wordDiff, toCSV: toCSV, toAnki: toAnki, validateCorpus: validateCorpus, pickVoice: pickVoice, rowsFor: rowsFor };
});
