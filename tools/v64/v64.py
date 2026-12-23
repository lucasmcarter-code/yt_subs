import re,hashlib,base64
p='/home/claude/yt_subs/index.html'; s=open(p,encoding='utf-8').read()
old=re.search(r"script-src 'sha256-([^']+)'",s).group(1)
js=lambda t: re.search(r'<script>(.*?)</script>',t,re.S).group(1)
h=lambda t: base64.b64encode(hashlib.sha256(js(t).encode('utf-8')).digest()).decode()
assert h(s)==old
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
css=open('/home/claude/nsb/v64.css').read()
i=s.index('</style>'); assert s.count('</style>')==1; s=s[:i]+css.lstrip('\n')+s[i:]
# Something new and New music leave Today
a=s.index('    var zone = big ? el("div", "ns-zone") : tb;'); e='    if (big && zone.children.length > 2) tb.appendChild(zone);\n'; b=s.index(e)+len(e); s=s[:a]+s[b:]
rep('''    var big = !TV && !DESK.matches;
    ns2At = ns2At || 0;''','''    var big = !TV && !DESK.matches;
    if (big) { tb.textContent = ""; ns2Scroll(tb, F); return; }
    ns2At = ns2At || 0;''')
NEW=r'''  // V64. Today on phones: a top band (date, circles), then one scroll of creators, newest day first.
  var ns2N = 6, ns2Gs = [];
  function ns2DayName(d) {
    var n = new Date(), a = new Date(n.getFullYear(), n.getMonth(), n.getDate()).getTime(), b = new Date(d.getFullYear(), d.getMonth(), d.getDate()).getTime(), k = Math.round((a - b) / 864e5);
    if (k <= 0) return "Today"; if (k === 1) return "Yesterday";
    if (k < 7) return d.toLocaleDateString(undefined, { weekday: "long" });
    return d.toLocaleDateString(undefined, { weekday: "long", month: "long", day: "numeric" });
  }
  function ns2Groups() {
    var mw = mutedWordList(), subIds = {}, days = {}, dord = [], out = [];
    subs.forEach(function (x) { subIds[x.id] = 1; });
    feed.items.filter(function (v) {
      if (!passes(v, false, mw, subIds)) return false;
      if (v.live && v.live !== "none") return false;
      if (isNaN(new Date(v.at).getTime())) return false;
      if (hideSeen && seen[v.id] && !kept[v.id]) return false;
      if (favOnly && !favCh[v.sid || v.chId]) return false;
      if (qfLen === "short" && !(v.dur > 0 && v.dur < 600)) return false;
      if (qfLen === "long" && !(v.dur > 1800)) return false;
      return true;
    }).sort(function (a, b) { return String(b.at).localeCompare(String(a.at)); }).forEach(function (v) {
      var d = new Date(v.at), dk = "d" + (d.getFullYear() * 10000 + d.getMonth() * 100 + d.getDate()), k = v.sid || v.chId;
      if (!days[dk]) { days[dk] = { name: ns2DayName(d), by: {}, order: [] }; dord.push(dk); }
      var D = days[dk]; if (!D.by[k]) { D.by[k] = []; D.order.push(k); } D.by[k].push(v);
    });
    dord.forEach(function (dk) {
      var D = days[dk], fav = D.order.filter(function (k) { return !!favCh[k]; }), rest = D.order.filter(function (k) { return !favCh[k]; });
      fav.concat(rest).forEach(function (k, i) { out.push({ k: k, list: D.by[k], day: i === 0 ? D.name : "", today: D.name === "Today" }); });
    });
    return out;
  }
  function ns2Group(g) {
    var v = g.list[0], k = g.k, col = ns2Col(k), sec = el("section", "ns-cg"), h = el("div", "ns-hero"), im = el("img", "ns-hpic"), bg = el("img", "ns-hbg"), pw = el("div", "ns-hpw"), held = false, t = null;
    sec.setAttribute("data-k", k); sec.style.setProperty("--chc", col);
    if (seen[v.id]) h.classList.add("ns-was");
    im.alt = ""; im.referrerPolicy = "no-referrer"; im.decoding = "async"; im.loading = "lazy";
    function small() { im.onerror = null; im.onload = null; im.src = v.thumb || jkThumbBig(v.id); }
    im.onerror = small; im.onload = function () { if (im.naturalWidth && im.naturalWidth < 400) small(); };
    im.src = "https://i.ytimg.com/vi/" + encodeURIComponent(v.id) + "/hq720.jpg";
    bg.alt = ""; bg.referrerPolicy = "no-referrer"; bg.decoding = "async"; bg.loading = "lazy"; bg.onerror = function () { bg.style.display = "none"; }; bg.src = v.thumb || jkThumb(v.id);
    pw.appendChild(im);
    if (v.dur) pw.appendChild(el("span", "ns-hdur", fmtDur(v.dur)));
    if (g.list.length > 1) pw.appendChild(el("span", "ns-many", g.list.length + (g.today ? " new today" : " videos")));
    h.appendChild(bg); h.appendChild(pw);
    var info = el("div", "ns-hinfo"), who = el("div", "ns-hwho"), av = avatarEl(k, v.channel, "ns-av xs");
    av.style.boxShadow = "0 0 0 2px var(--bg), 0 0 0 4px " + col;
    who.appendChild(av); who.appendChild(el("b", null, v.channel)); who.appendChild(el("span", null, ago(new Date(v.at).getTime())));
    info.appendChild(who); info.appendChild(el("h2", "ns-htitle", v.title)); h.appendChild(info);
    var card = row(v); card.style.display = "none"; card.setAttribute("aria-hidden", "true"); card.tabIndex = -1; h.appendChild(card);
    h.tabIndex = 0; h.setAttribute("role", "link"); h.setAttribute("aria-label", "Play " + v.title + ", from " + v.channel);
    function hold() { held = true; ns2Hold(card, v); }
    h.addEventListener("contextmenu", function (e) { e.preventDefault(); hold(); });
    h.addEventListener("touchstart", function () { held = false; t = setTimeout(function () { t = null; hold(); }, 500); }, { passive: true });
    ["touchend", "touchmove", "touchcancel"].forEach(function (n) { h.addEventListener(n, function () { if (t) { clearTimeout(t); t = null; } }, { passive: true }); });
    h.addEventListener("click", function (e) { if (e.target === card || card.contains(e.target)) return; if (held || $("nsHold")) { held = false; return; } card.click(); });
    h.addEventListener("keydown", function (e) { if (e.target === h && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); card.click(); } });
    sec.appendChild(h);
    if (g.list.length > 1) {
      var cl = el("div", "ns-cl");
      g.list.slice(1).forEach(function (x) { cl.appendChild(row(x)); });
      sec.appendChild(cl);
    }
    return sec;
  }
  function ns2More() {
    var sc = $("nsScroll"); if (!sc) return;
    var have = sc.querySelectorAll(".ns-cg").length, to = Math.min(ns2N, ns2Gs.length);
    for (var i = have; i < to; i++) {
      if (ns2Gs[i].day) sc.appendChild(el("h2", "ns-dayh", ns2Gs[i].day));
      sc.appendChild(ns2Group(ns2Gs[i]));
    }
    if (to >= ns2Gs.length && !sc.querySelector(".ns-end")) sc.appendChild(el("p", "ns-end", ns2Gs.length ? "That’s everything. Press and hold any video to keep it or say nah." : "Nothing to show here."));
  }
  function ns2Jump(k) {
    var gi = -1, i;
    for (i = 0; i < ns2Gs.length; i++) if (ns2Gs[i].k === k) { gi = i; break; }
    if (gi < 0) { ns2Chan(k); return; }
    if (gi >= ns2N) { ns2N = gi + 3; ns2More(); }
    var list = $("nsScroll").querySelectorAll(".ns-cg");
    if (list[gi]) window.scrollTo(0, Math.max(0, list[gi].getBoundingClientRect().top + window.pageYOffset - 76));
  }
  function ns2Scroll(tb, F) {
    var sc = $("nsScroll"), fd = $("feed");
    if (!sc) { sc = el("div"); sc.id = "nsScroll"; fd.parentNode.insertBefore(sc, fd); }
    document.body.classList.add("ns-sc"); sc.hidden = false;
    ns2Gs = ns2Groups();
    if ((window.pageYOffset || 0) < 50) ns2N = 6;
    var nToday = 0; ns2Gs.forEach(function (g) { if (g.today) nToday++; });
    var band = el("div", "ns-band");
    band.appendChild(el("p", "ns-date", new Date().toLocaleDateString(undefined, { weekday: "long", month: "long", day: "numeric" })));
    band.appendChild(el("h2", "ns-bh", nToday ? nToday + (nToday === 1 ? " creator" : " creators") + " posted today" : "Nothing new yet today"));
    if (F.order.length) {
      var faces = el("div", "ns-faces"); faces.setAttribute("aria-label", F.favN ? "Favorites with new videos" : "Channels with new videos");
      F.order.forEach(function (k) {
        var name = F.by[k][0].channel, b = el("button", "ns-face"), i = el("i"), col = ns2Col(k), av = avatarEl(k, name, "ns-av"), nb = el("span", "ns-n", String(F.by[k].length)); b.type = "button";
        b.setAttribute("aria-label", name + ", " + F.by[k].length + " new, jump to it");
        av.style.boxShadow = "0 0 0 3px var(--ns-nav), 0 0 0 5px " + col; nb.style.background = col; nb.style.color = "#1A1408";
        i.appendChild(av); i.appendChild(nb); b.appendChild(i); b.appendChild(el("span", "ns-fn", name));
        b.addEventListener("click", function () { ns2Jump(k); });
        faces.appendChild(b);
      });
      band.appendChild(faces);
    }
    tb.appendChild(band);
    ns2More();
    if (!ns2Scroll.on) {
      ns2Scroll.on = true;
      window.addEventListener("scroll", function () {
        var on = document.body.classList.contains("ns-sc") && tab === "subs" && !$("feedView").hidden, y = window.pageYOffset || 0;
        if (on && ns2N < ns2Gs.length && window.innerHeight + y > document.documentElement.scrollHeight - 1800) { ns2N += 6; ns2More(); }
      }, { passive: true });
    }
    if (ns2Gs.slice(0, ns2N).some(function (g) { return !(chInfo[g.k] && chInfo[g.k].t); }) && cfg.key && !ns2Today.asked) {
      ns2Today.asked = true;
      loadInfo().then(function (got) { if (got && tab === "subs") ns2Top(); }).catch(function () {});
    }
  }
  function ns2Today(tb) {'''
rep('  function ns2Today(tb) {',NEW)
rep('''    tb.textContent = ""; db.textContent = ""; tb.hidden = true; db.hidden = true;
    if (ns2Edit)''','''    tb.textContent = ""; db.textContent = ""; tb.hidden = true; db.hidden = true;
    var sc0 = $("nsScroll"); if (sc0) { sc0.textContent = ""; sc0.hidden = true; } document.body.classList.remove("ns-sc");
    if (ns2Edit)''')
rep('if (tab === "subs" && !$("search").value.trim() && !favOnly && !qfLen) ns2Today(tb);','if (tab === "subs" && !$("search").value.trim() && ((!TV && !DESK.matches) || (!favOnly && !qfLen))) ns2Today(tb);')
rep('var VERSION = 63;','var VERSION = 64;')
s=s.replace(old,h(s))
open(p,'w',encoding='utf-8').write(s); open('/home/claude/yt_subs/preview.html','w',encoding='utf-8').write(s.replace('<title>North Star</title>','<title>North Star preview</title>'))
open('/tmp/p.js','w').write(js(s)); print('ok')
