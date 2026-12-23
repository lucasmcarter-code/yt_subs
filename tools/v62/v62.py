import re,hashlib,base64
p='/home/claude/yt_subs/index.html'; s=open(p,encoding='utf-8').read()
def csp(x): return base64.b64encode(hashlib.sha256(re.search(r'<script>(.*?)</script>',x,re.S).group(1).encode('utf-8')).digest()).decode()
old=re.search(r"script-src 'sha256-([^']+)'",s).group(1); assert csp(s)==old
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
rep('</style>',open('/home/claude/nsb/v62.css').read()+'</style>')
# --- Today: faces, hero, next up
i=s.index('    if (order.length) {\n      var faces = el("div", "ns-faces");'); j=s.index('    } else {\n      tb.appendChild(el("p", "ns-end", F.favN ? "Nothing new from your favorites."')
NEW='''    var big = !TV && !DESK.matches;
    ns2At = ns2At || 0; if (ns2At >= order.length) ns2At = 0;
    var cur = big ? ns2At : 0;
    if (big) tb.textContent = "";
    if (order.length) {
      var faces = el("div", "ns-faces"); faces.setAttribute("aria-label", F.favN ? "Your favorites" : "Channels with new videos");
      order.forEach(function (k, idx) {
        var name = by[k][0].channel, b = el("button", "ns-face"), i = el("i"), col = ns2Col(k), av = avatarEl(k, name, "ns-av"), nb = el("span", "ns-n", String(by[k].length)); b.type = "button";
        b.setAttribute("aria-label", name + ", " + by[k].length + " new" + (big ? ", show" : ", open"));
        av.style.boxShadow = "0 0 0 3px var(--bg), 0 0 0 " + (big && idx === cur ? 7 : 5) + "px " + col; nb.style.background = col; nb.style.color = "#1A1408";
        i.appendChild(av); i.appendChild(nb); b.appendChild(i);
        b.appendChild(el("span", "ns-fn", name));
        b.addEventListener("click", function () { if (big) { ns2At = idx; ns2Top(); window.scrollTo(0, 0); } else ns2Chan(k); });
        faces.appendChild(b);
      });
      if (big) {
        tb.appendChild(ns2Hero(by[order[cur]], order, cur));
        faces.style.paddingTop = "22px"; tb.appendChild(faces);
        if (order.length > 1) {
          tb.appendChild(el("h2", "ns-h2", "Next up"));
          var ups = el("div", "ns-ups");
          order.forEach(function (k, idx) { if (idx !== cur) ups.appendChild(ns2Card(by[k][0], "ns-up", by[k].length)); });
          tb.appendChild(ups);
        }
      } else {
        tb.appendChild(faces);
        tb.appendChild(ns2Card(by[order[0]][0], "ns-lead", by[order[0]].length));
        if (order.length > 1) {
          var grid = el("div", "ns-grid");
          order.slice(1, 5).forEach(function (k) { grid.appendChild(ns2Card(by[k][0], "ns-sm", by[k].length)); });
          tb.appendChild(grid);
        }
      }
      tb.appendChild(el("p", "ns-hint", "Press and hold any video to keep it or say nah." + (F.favN ? "" : " You can also make its channel a favorite there.")));
'''
s=s[:i]+NEW+s[j:]
rep('''    var ids = Object.keys(dpool && dpool.ch || {}).sort(function (a, b) { return (dpool.ch[b].s || 0) - (dpool.ch[a].s || 0); }).slice(0, 2);
    if (ids.length) {
      var pc = el("section", "ns-panel");''','''    var zone = big ? el("div", "ns-zone") : tb;
    if (big) { zone.appendChild(el("h2", null, "Something new")); zone.appendChild(el("p", null, "Picked from what you already like.")); }
    var ids = Object.keys(dpool && dpool.ch || {}).sort(function (a, b) { return (dpool.ch[b].s || 0) - (dpool.ch[a].s || 0); }).slice(0, 2);
    if (ids.length && big) {
      var need1 = []; zone.appendChild(ns2ChanCard(ids[0], load("sf_pop", {}), need1)); ns2PopFill(need1);
    } else if (ids.length) {
      var pc = el("section", "ns-panel");''')
rep('      tb.appendChild(pc);\n    }\n    var jl = [];','      zone.appendChild(pc);\n    }\n    var jl = [];')
rep('      tb.appendChild(pm);\n    }\n    if (order.length) tb.appendChild(el("p", "ns-end", "That’s everything for today."));','      zone.appendChild(pm);\n    }\n    if (big && zone.children.length > 2) tb.appendChild(zone);\n    if (order.length) tb.appendChild(el("p", "ns-end", "That’s everything for today."));')
rep('''  function ns2Card(v, cls, n) {
    var a = row(v); a.classList.add(cls);''','''  function ns2Col(id) {
    var P = ["#F2CB57", "#FF9F78", "#8FE0C2", "#C9A7FF", "#92C5FF", "#FFB3C7", "#B8E986", "#FFD6A5"], m = cfg.chCol && cfg.chCol[id];
    if (ns2Hexok(m)) return m;
    var f = Object.keys(favCh).sort(), i = f.indexOf(id);
    return P[(i >= 0 ? i : hash(String(id))) % P.length];
  }
  function ns2WhyCol(name) { for (var i = 0; i < subs.length; i++) if (subs[i].title === name) return ns2Col(subs[i].id); return "var(--accent)"; }
  // The big picture at the top of Today: one favorite's newest video, with Watch and Next.
  function ns2Hero(list, order, cur) {
    var v = list[0], k = v.sid || v.chId, col = ns2Col(k), box = el("div"), h = el("div", "ns-hero"), im = el("img"), held = false, t = null;
    im.alt = ""; im.referrerPolicy = "no-referrer"; im.decoding = "async";
    function small() { im.onerror = null; im.onload = null; im.src = v.thumb || jkThumbBig(v.id); }
    im.onerror = small; im.onload = function () { if (im.naturalWidth && im.naturalWidth < 400) small(); };
    im.src = "https://i.ytimg.com/vi/" + encodeURIComponent(v.id) + "/hq720.jpg";
    h.appendChild(im); h.appendChild(el("div", "ns-scrim"));
    var segs = el("div", "ns-segs");
    order.forEach(function (id, i) { var sp = el("span"); if (i === cur) sp.style.background = col; else if (i < cur) sp.className = "done"; segs.appendChild(sp); });
    if (order.length > 1) h.appendChild(segs);
    var info = el("div", "ns-hinfo"), who = el("div", "ns-hwho"), av = avatarEl(k, v.channel, "ns-av xs");
    av.style.boxShadow = "0 0 0 2px var(--bg), 0 0 0 4px " + col;
    who.appendChild(av); who.appendChild(el("b", null, v.channel)); who.appendChild(el("span", null, ago(new Date(v.at).getTime())));
    info.appendChild(who); info.appendChild(el("h2", "ns-htitle", v.title)); h.appendChild(info);
    var card = row(v); card.style.display = "none"; card.setAttribute("aria-hidden", "true"); card.tabIndex = -1; h.appendChild(card);
    function hold() { held = true; ns2Hold(card, v); }
    h.addEventListener("contextmenu", function (e) { e.preventDefault(); hold(); });
    h.addEventListener("touchstart", function () { held = false; t = setTimeout(function () { t = null; hold(); }, 500); }, { passive: true });
    ["touchend", "touchmove", "touchcancel"].forEach(function (n) { h.addEventListener(n, function () { if (t) { clearTimeout(t); t = null; } }, { passive: true }); });
    h.addEventListener("click", function (e) { if (e.target === card || card.contains(e.target)) return; if (held || $("nsHold")) { held = false; return; } card.click(); });
    box.appendChild(h);
    var bt = el("div", "ns-hbtn"), w = el("button", "ns-pill ns-watch"), nx = el("button", "ns-pill ns-next", "Next"); w.type = "button"; nx.type = "button";
    w.innerHTML = NS_PLAY; w.appendChild(document.createTextNode("Watch" + (v.dur ? ", " + fmtDur(v.dur) : "")));
    w.addEventListener("click", function () { card.click(); });
    nx.setAttribute("aria-label", "Next favorite, skip this for now");
    nx.addEventListener("click", function () { ns2At = (cur + 1) % order.length; ns2Top(); });
    bt.appendChild(w); if (order.length > 1) bt.appendChild(nx); box.appendChild(bt);
    if (list.length > 1) { var all = el("button", "ns-hmore", "See all " + list.length + " new from " + v.channel); all.type = "button"; all.addEventListener("click", function () { ns2Chan(k); }); box.appendChild(all); }
    else box.appendChild(el("p", "ns-hmore", "The only new one from " + v.channel));
    return box;
  }
  function ns2Card(v, cls, n) {
    var a = row(v); a.classList.add(cls); a.style.setProperty("--chc", ns2Col(v.sid || v.chId));''')
rep('var ns2Edit = null, ns2Busy = false, ns2ChanOpen = null;','var ns2Edit = null, ns2Busy = false, ns2ChanOpen = null, ns2At = 0;')
# channel overlay: color picker
rep('''    inn.appendChild(pg); o.appendChild(inn); document.body.appendChild(o);''','''    inn.appendChild(pg);
    var cr = el("div", "ns-colrow"); cr.appendChild(el("div", "hint", "This channel’s color")); var dots = el("div", "lk-dots");
    ["#F2CB57", "#FF9F78", "#8FE0C2", "#C9A7FF", "#92C5FF", "#FFB3C7", "#B8E986", "#FFD6A5"].forEach(function (c, n) {
      var d = el("button", "lk-dot"); d.type = "button"; d.style.background = c; d.setAttribute("aria-label", "Color " + (n + 1)); d.setAttribute("aria-pressed", String(ns2Col(k) === c));
      d.addEventListener("click", function () { if (!cfg.chCol || typeof cfg.chCol !== "object") cfg.chCol = {}; cfg.chCol[k] = c; save("sf_cfg", cfg); ns2Chan(k); });
      dots.appendChild(d);
    });
    dots.style.gridTemplateColumns = "repeat(8, 1fr)"; cr.appendChild(dots); inn.appendChild(cr);
    o.appendChild(inn); document.body.appendChild(o);''')
# Discover
i=s.index('  function ns2Disc(db) {'); j=s.index('  function ns2Top() {')
s=s[:i]+'''  function ns2ChanCard(id, pop, need) {
    var c = dpool.ch[id], sec = el("section", "ns-panel ns-chan"), pv = pop[id];
    if (pv && pv.v && pv.v.id && !hidden[pv.v.id]) {
      var v = pv.v; v.channel = c.t; v.chId = id; v.pool = 1; v.why = c.why || ""; v.live = "none"; v.det = 1;
      sec.appendChild(row(v));
    } else if (pv && (Date.now() - pv.at < 7 * 864e5)) {
      sec.appendChild(el("div", "ns-slot", pv.v ? "You said nah to their most popular video." : "Their most popular video could not be found."));
    } else { need.push(id); sec.appendChild(el("div", "ns-slot", cfg.key ? "Finding their most popular video" : "Add an API key to see their most popular video.")); }
    if (c.why) { var lk = el("div", "ns-like"), dot = el("i"); dot.style.background = ns2WhyCol(c.why); lk.appendChild(dot); lk.appendChild(document.createTextNode("Like " + c.why)); sec.appendChild(lk); }
    sec.appendChild(el("h3", null, c.t));
    sec.appendChild(el("p", null, fmtSubs(c.sc) + (c.dur ? ", videos about " + c.dur + " min" : "")));
    var bt = el("div", "ns-btns"), f = el("a", "ns-pill", "Follow on YouTube"), n = el("button", "ns-pill ns-ghost", "Nah"); f.href = ns2ChanUrl(id); f.target = "_blank"; f.rel = "noopener"; n.type = "button";
    n.addEventListener("click", function () {
      poolDrop(id); render();
      toast(c.t + " won't appear in Discover again.", "Undo", function () { delete dpool.block[id]; dpool.ch[id] = c; save("sf_pool", dpool); render(); });
    });
    bt.appendChild(f); bt.appendChild(n); sec.appendChild(bt);
    return sec;
  }
  function ns2Disc(db) {
    var ids = Object.keys(dpool && dpool.ch || {}).sort(function (a, b) { return (dpool.ch[b].s || 0) - (dpool.ch[a].s || 0); }).slice(0, 12);
    if (!ids.length) return;
    db.hidden = false;
    var pop = load("sf_pop", {}), need = [];
    db.appendChild(el("p", "ns-date", "Channels picked from what you already like."));
    ids.forEach(function (id) { db.appendChild(ns2ChanCard(id, pop, need)); });
    db.appendChild(el("h2", "day", "Recent videos from these channels"));
    ns2PopFill(need);
  }
'''+s[j:]
rep('  var VERSION = 61;','  var VERSION = 62;')
s=s.replace("script-src 'sha256-"+old+"'","script-src 'sha256-"+csp(s)+"'")
open(p,'w',encoding='utf-8').write(s)
open('/home/claude/yt_subs/preview.html','w',encoding='utf-8').write(s.replace('<title>North Star</title>','<title>North Star preview</title>'))
open('/tmp/p.js','w').write(re.search(r'<script>(.*?)</script>',s,re.S).group(1)); print('ok')
