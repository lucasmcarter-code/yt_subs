
  // ---------- V60 preview: Daily edition look, Today page, press and hold, colors ----------
  var NS_T = [["Forest","#12382B","#1D4B3B","#F3F1E6","#B7CEC1","#F2CB57","#26230C"],["Cobalt","#FFFFFF","#EFF1F6","#14171F","#5A6170","#2340C7","#FFFFFF"],["Graphite","#1A1B1E","#292B30","#F4F3F0","#B0B3BA","#ECE8DF","#1A1B1E"],["Marigold","#FFC83D","#FFDA78","#2C2203","#5D4906","#2C2203","#FFE7A8"],["Ocean","#0C4A66","#175D7C","#F2FAFC","#BAD9E3","#FF9F78","#3B1606"],["Plum","#3A1B48","#4F2C60","#FBF1FA","#D6BDDD","#FF94B4","#3D0E24"],["Tomato","#FFFFFF","#F6F1F0","#241513","#6B5854","#CF3522","#FFFFFF"],["Sky","#B9DCFF","#D6EBFF","#0B2342","#32527A","#0B2342","#E4F1FF"],["Midnight","#101A3A","#1C2950","#EFF3FF","#B1BEE3","#92B6FF","#0E1938"],["Rust","#8E321B","#9E4029","#FFF4EC","#FBD9C9","#FFE0B8","#451809"],["Berry","#D9F2E6","#C3E7D6","#10352A","#3C6154","#A01A59","#FFECF4"],["Stone","#E3E1DB","#F3F2EE","#25241F","#5C5950","#25241F","#F3F2EE"]];
  var NS_BG = ["#12382B","#0C4A66","#101A3A","#3A1B48","#5A1F33","#8E321B","#1A1B1E","#FFFFFF","#E3E1DB","#FFC83D","#B9DCFF","#D9F2E6"];
  var NS_AC = ["#F2CB57","#FF9F78","#FF94B4","#C9A7FF","#92B6FF","#7FDCC0","#ECE8DF","#CF3522","#A01A59","#2340C7","#1F6B4A","#1A1B1E"];
  var ns2Edit = null, ns2Busy = false, ns2ChanOpen = null;
  function ns2Rgb(h) { return [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)]; }
  function ns2Hex(a) { return "#" + a.map(function (x) { var s = Math.round(x).toString(16); return s.length < 2 ? "0" + s : s; }).join(""); }
  function ns2Lum(h) { var c = ns2Rgb(h).map(function (x) { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; }
  function ns2Cr(a, b) { var x = ns2Lum(a), y = ns2Lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); }
  function ns2Mix(a, b, k) { var x = ns2Rgb(a), y = ns2Rgb(b); return ns2Hex(x.map(function (v, i) { return v + (y[i] - v) * k; })); }
  function ns2Text(b) { var l = ns2Mix("#FFFFFF", b, 0.05), d = ns2Mix("#0C0D10", b, 0.12); return ns2Cr(l, b) > ns2Cr(d, b) ? l : d; }
  function ns2Hexok(h) { return typeof h === "string" && /^#[0-9a-fA-F]{6}$/.test(h); }
  function ns2Make(b, a) {
    var ink = ns2Text(b), surf = ns2Mix(b, ink, 0.09), k = 0.32;
    while (k > 0 && ns2Cr(ns2Mix(ink, b, k), surf) < 4.6) k -= 0.02;
    return { name: "Your colors", bg: b, surf: surf, ink: ink, quiet: ns2Mix(ink, b, Math.max(k, 0)), acc: a, on: ns2Text(a) };
  }
  function ns2Named(n) { for (var i = 0; i < NS_T.length; i++) if (NS_T[i][0] === n) { var t = NS_T[i]; return { name: t[0], bg: t[1], surf: t[2], ink: t[3], quiet: t[4], acc: t[5], on: t[6] }; } return null; }
  function ns2Look() {
    var L = cfg.look && typeof cfg.look === "object" ? cfg.look : {};
    return { two: L.two !== false, when: L.when === 1 ? 1 : 0, day: L.day && typeof L.day === "object" ? L.day : { th: "Forest" }, night: L.night && typeof L.night === "object" ? L.night : { th: "Graphite" } };
  }
  function ns2Of(c, fallback) { if (c && ns2Hexok(c.pg) && ns2Hexok(c.ac)) return ns2Make(c.pg, c.ac); return ns2Named(c && c.th) || ns2Named(fallback); }
  function ns2IsNight(L) {
    if (!L.two) return false;
    if (L.when === 1) { var h = new Date().getHours(); return h >= 20 || h < 7; }
    try { return window.matchMedia("(prefers-color-scheme: dark)").matches; } catch (e) { return false; }
  }
  function ns2Theme() {
    var L = ns2Look(), slot = ns2Edit || (ns2IsNight(L) ? "night" : "day"), p = ns2Of(L[slot], slot === "night" ? "Graphite" : "Forest");
    var st = document.documentElement.style, dark = ns2Lum(p.bg) < 0.4;
    var v = { "--bg": p.bg, "--surface": p.surf, "--ink": p.ink, "--muted": p.quiet, "--line": ns2Mix(p.bg, p.ink, 0.18), "--accent": p.acc, "--accent-ink": p.on, "--paper": p.surf, "--pink": p.ink, "--pmuted": p.quiet, "--ns-nav": dark ? ns2Mix(p.bg, "#000000", 0.28) : p.surf };
    Object.keys(v).forEach(function (k) { st.setProperty(k, v[k]); });
    st.setProperty("color-scheme", dark ? "dark" : "light");
    var m = document.querySelector('meta[name="theme-color"]'); if (m) m.setAttribute("content", p.bg);
    return p;
  }
  function ns2LookSave(L) { cfg.look = { two: L.two, when: L.when, day: L.day, night: L.night }; save("sf_cfg", cfg); ns2Theme(); ns2LookDraw(); }
  function ns2LookDraw() {
    var box = $("lookBox"); if (!box) return;
    box.textContent = "";
    var L = ns2Look(), slot = L.two && ns2Edit === "night" ? "night" : "day", cur = L[slot], p = ns2Of(cur, slot === "night" ? "Graphite" : "Forest"), own = !!(cur && ns2Hexok(cur.pg) && ns2Hexok(cur.ac));
    box.appendChild(el("label", null, "Colors"));
    box.appendChild(el("div", "hint", "Pick a ready-made set or make your own. Follows you to your other devices when sync is on."));
    var lab = el("label", "check"), cb = el("input"); cb.type = "checkbox"; cb.checked = L.two;
    cb.addEventListener("change", function () { L.two = cb.checked; ns2Edit = null; ns2LookSave(L); });
    lab.appendChild(cb); lab.appendChild(document.createTextNode(" Different colors at night")); box.appendChild(lab);
    function chip(text, on, fn) { var b = el("button", "chip", text); b.type = "button"; b.setAttribute("aria-pressed", String(on)); b.addEventListener("click", fn); return b; }
    function setSlot(c) { L[slot] = c; ns2Edit = L.two ? slot : null; ns2LookSave(L); }
    if (L.two) {
      var r1 = el("div", "lk-row");
      r1.appendChild(chip("Day: " + ns2Of(L.day, "Forest").name, slot === "day", function () { ns2Edit = "day"; ns2Theme(); ns2LookDraw(); }));
      r1.appendChild(chip("Night: " + ns2Of(L.night, "Graphite").name, slot === "night", function () { ns2Edit = "night"; ns2Theme(); ns2LookDraw(); }));
      box.appendChild(r1);
      box.appendChild(el("div", "hint", "Switch to night"));
      var r2 = el("div", "lk-row");
      r2.appendChild(chip("When this device goes dark", L.when === 0, function () { L.when = 0; ns2LookSave(L); }));
      r2.appendChild(chip("Every night, 8 PM to 7 AM", L.when === 1, function () { L.when = 1; ns2LookSave(L); }));
      box.appendChild(r2);
    }
    box.appendChild(el("div", "lk-h", L.two ? "Ready-made for " + slot : "Ready-made"));
    var g = el("div", "lk-grid");
    NS_T.forEach(function (t) {
      var b = el("button", "lk-sw"), i = el("i", null, "Aa"), u = el("u"); b.type = "button";
      i.style.background = t[1]; i.style.color = t[3]; u.style.background = t[5]; i.appendChild(u);
      b.appendChild(i); b.appendChild(document.createTextNode(t[0]));
      b.setAttribute("aria-pressed", String(!own && p.name === t[0]));
      b.addEventListener("click", function () { setSlot({ th: t[0] }); });
      g.appendChild(b);
    });
    box.appendChild(g);
    box.appendChild(el("div", "lk-h", "Make your own"));
    box.appendChild(el("div", "hint", "Pick two colors. The text color adjusts so it stays easy to read. Faded ones are too hard to see on that page color."));
    function okPair(b, a) { return ns2Cr(b, a) >= 3; }
    function dots(title, list, curHex, isAcc) {
      box.appendChild(el("div", "hint", title));
      var d = el("div", "lk-dots");
      list.forEach(function (c, n) {
        var b = el("button", "lk-dot"); b.type = "button"; b.style.background = c;
        b.setAttribute("aria-label", title + " color " + (n + 1)); b.setAttribute("aria-pressed", String(c.toLowerCase() === String(curHex).toLowerCase()));
        if (isAcc && !okPair(p.bg, c)) b.disabled = true;
        b.addEventListener("click", function () {
          if (isAcc) setSlot({ pg: p.bg, ac: c });
          else { var a = okPair(c, p.acc) ? p.acc : NS_AC.filter(function (x) { return okPair(c, x); })[0]; setSlot({ pg: c, ac: a }); }
        });
        d.appendChild(b);
      });
      box.appendChild(d);
    }
    dots("Page", NS_BG, p.bg, false);
    dots("Buttons and highlights", NS_AC, p.acc, true);
  }

  function ns2On() { return !TV; }
  function ns2Close() { var w = $("nsHold"); if (w && w.parentNode) w.parentNode.removeChild(w); }
  function ns2After(ms) { setTimeout(function () { try { ns2Top(); if (ns2ChanOpen) ns2Chan(ns2ChanOpen); } catch (e) { logErr("ns2", e && e.message || e); } }, ms); }
  // Press and hold a video: Keep and Nah, plus the smaller choices that used to be buttons on the card.
  function ns2Hold(a, v) {
    if ($("nsHold")) return;
    var w = el("div", "ns-hold"); w.id = "nsHold"; w.setAttribute("role", "dialog"); w.setAttribute("aria-label", "Keep or nah");
    var veil = el("button", "ns-veil"); veil.type = "button"; veil.setAttribute("aria-label", "Close"); veil.addEventListener("click", ns2Close); w.appendChild(veil);
    var hc = el("div", "ns-hc"), card = el("div", "ns-hcard"), im = a.querySelector(".thumb img");
    if (im) { var pic = el("img"); pic.alt = ""; pic.referrerPolicy = "no-referrer"; pic.src = im.currentSrc || im.src; card.appendChild(pic); }
    card.appendChild(el("b", null, v.title)); card.appendChild(el("small", null, v.channel)); hc.appendChild(card);
    var acts = a.querySelectorAll(".acts .act-btn"), keepBtn = a.querySelector(".seen-toggle"), nahBtn = acts[1], favBtn = a.querySelector(".act-btn.fav"), moreBtn = a.querySelector('.act-btn[aria-label="More options"]');
    function big(cls, t, s, fn) { var b = el("button", "ns-big " + cls, t); b.type = "button"; b.appendChild(el("small", null, s)); b.addEventListener("click", function () { ns2Close(); fn(); }); return b; }
    var two = el("div", "ns-two"), isKept = seen[v.id] === 1;
    two.appendChild(big("k", isKept ? "Unkeep" : "Keep", isKept ? "Take back the keeper" : "More like this", function () { if (keepBtn) keepBtn.click(); ns2After(isKept ? 100 : 2400); }));
    two.appendChild(big("n", "Nah", "Take it off the page", function () { if (nahBtn) nahBtn.click(); ns2After(3000); }));
    hc.appendChild(two);
    var opts = el("div", "ns-opts");
    function opt(t, fn) { var b = el("button", "ns-opt", t); b.type = "button"; b.addEventListener("click", function () { ns2Close(); fn(); }); opts.appendChild(b); }
    opt(isSaved(v.id) ? "Remove from Watch later" : "Watch later", function () { toggleLater(v); });
    if (favBtn) opt(favCh[v.sid || v.chId] ? "Remove " + v.channel + " from favorites" : "Make " + v.channel + " a favorite", function () { favBtn.click(); ns2After(100); });
    if (moreBtn) opt("More choices", function () { moreBtn.click(); });
    hc.appendChild(opts); w.appendChild(hc); document.body.appendChild(w);
  }
  function ns2Fresh() {
    var mw = mutedWordList(), subIds = {}, now = Date.now(), favN = Object.keys(favCh).length;
    subs.forEach(function (s) { subIds[s.id] = 1; });
    var items = feed.items.filter(function (v) {
      if (!passes(v, false, mw, subIds) || seen[v.id]) return false;
      if (v.live && v.live !== "none") return false;
      if (now - new Date(v.at).getTime() > 3 * 864e5) return false;
      return !favN || !!favCh[v.sid || v.chId];
    }).sort(function (a, b) { return String(b.at).localeCompare(String(a.at)); });
    var by = {}, order = [];
    items.forEach(function (v) { var k = v.sid || v.chId; if (!by[k]) { by[k] = []; order.push(k); } by[k].push(v); });
    if (!favN) {
      var best = {}; order.forEach(function (k) { best[k] = Math.max.apply(null, by[k].map(function (v) { return affinity(v); })); });
      order.sort(function (a, b) { return best[b] - best[a]; }); order = order.slice(0, 6);
    }
    return { by: by, order: order, favN: favN };
  }
  function ns2Card(v, cls, n) {
    var a = row(v); a.classList.add(cls);
    if (n > 1) { var th = a.querySelector(".thumb"); if (th) th.appendChild(el("span", "ns-many", n + " videos")); }
    return a;
  }
  function ns2Head(title, moreLabel, fn) {
    var h = el("div", "ns-ph"); h.appendChild(el("h2", null, title));
    if (fn) { var b = el("button", "ns-more", "More"); b.type = "button"; b.setAttribute("aria-label", moreLabel); b.addEventListener("click", fn); h.appendChild(b); }
    return h;
  }
  var NS_PLAY = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 2.5l9 5.5-9 5.5z"/></svg>';
  function ns2ChanUrl(id) { return "https://www.youtube.com/channel/" + encodeURIComponent(id); }
  function ns2Today(tb) {
    var F = ns2Fresh(), by = F.by, order = F.order;
    tb.hidden = false;
    tb.appendChild(el("p", "ns-date", new Date().toLocaleDateString(undefined, { weekday: "long", month: "long", day: "numeric" })));
    if (order.length) {
      var faces = el("div", "ns-faces"); faces.setAttribute("aria-label", F.favN ? "Your favorites" : "Channels with new videos");
      order.forEach(function (k) {
        var name = by[k][0].channel, b = el("button", "ns-face"), i = el("i"); b.type = "button";
        b.setAttribute("aria-label", name + ", " + by[k].length + " new, open");
        i.appendChild(avatarEl(k, name, "ns-av")); i.appendChild(el("span", "ns-n", String(by[k].length))); b.appendChild(i);
        b.appendChild(el("span", "ns-fn", name));
        b.addEventListener("click", function () { ns2Chan(k); });
        faces.appendChild(b);
      });
      tb.appendChild(faces);
      tb.appendChild(ns2Card(by[order[0]][0], "ns-lead", by[order[0]].length));
      if (order.length > 1) {
        var grid = el("div", "ns-grid");
        order.slice(1, 5).forEach(function (k) { grid.appendChild(ns2Card(by[k][0], "ns-sm", by[k].length)); });
        tb.appendChild(grid);
      }
      tb.appendChild(el("p", "ns-hint", "Press and hold any video to keep it or say nah." + (F.favN ? "" : " You can also make its channel a favorite there.")));
    } else {
      tb.appendChild(el("p", "ns-end", F.favN ? "Nothing new from your favorites." : "Nothing new in the last three days."));
    }
    var ids = Object.keys(dpool && dpool.ch || {}).sort(function (a, b) { return (dpool.ch[b].s || 0) - (dpool.ch[a].s || 0); }).slice(0, 2);
    if (ids.length) {
      var pc = el("section", "ns-panel"); pc.appendChild(ns2Head("New channels", "More new channels, in Discover", function () { setTab("disc"); window.scrollTo(0, 0); }));
      ids.forEach(function (id) {
        var c = dpool.ch[id], r = el("div", "ns-r"), tx = el("div", "tx");
        r.appendChild(avatarEl(id, c.t, "ns-av sm"));
        tx.appendChild(el("b", null, c.t)); if (c.why) tx.appendChild(el("small", null, "Like " + c.why)); r.appendChild(tx);
        var f = el("a", "ns-pill", "Follow"); f.href = ns2ChanUrl(id); f.target = "_blank"; f.rel = "noopener"; f.setAttribute("aria-label", "Follow " + c.t + " on YouTube"); r.appendChild(f);
        pc.appendChild(r);
      });
      tb.appendChild(pc);
    }
    var jl = [];
    try { jl = jukeList().filter(function (v) { return !seen[v.id]; }).slice(0, 3); } catch (e) { logErr("ns2 juke", e && e.message || e); }
    if (jl.length) {
      var pm = el("section", "ns-panel"); pm.appendChild(ns2Head("New music", "More new music, in Jukebox", function () { setTab("juke"); window.scrollTo(0, 0); }));
      jl.forEach(function (v) {
        var r = el("div", "ns-r"), tx = el("div", "tx"), b = el("button", "ns-play"); b.type = "button"; b.innerHTML = NS_PLAY; b.setAttribute("aria-label", "Play " + v.title);
        tx.appendChild(el("b", null, v.title)); tx.appendChild(el("small", null, artistOf(v.channel))); r.appendChild(tx);
        b.addEventListener("click", function () { ns2Play(v); }); r.appendChild(b);
        pm.appendChild(r);
      });
      tb.appendChild(pm);
    }
    if (order.length) tb.appendChild(el("p", "ns-end", "That’s everything for today."));
    tb.appendChild(el("h2", "day", "All your subscriptions"));
    if (order.some(function (k) { return !(chInfo[k] && chInfo[k].t); }) && cfg.key && !ns2Today.asked) {
      ns2Today.asked = true;
      loadInfo().then(function (got) { if (got && tab === "subs") ns2Top(); }).catch(function () {});
    }
  }
  function ns2Play(v) {
    setTab("juke"); window.scrollTo(0, 0);
    setTimeout(function () { for (var i = 0; i < jkList.length; i++) if (jkList[i].id === v.id) { jkPlayAt(i); return; } }, 500);
  }
  // One favorite's new videos in a single list.
  function ns2Chan(k) {
    var old = $("nsOver"); if (old && old.parentNode) old.parentNode.removeChild(old);
    var F = ns2Fresh(), l = F.by[k]; ns2ChanOpen = null;
    if (!l || !l.length) return;
    ns2ChanOpen = k;
    var o = el("div", "ns-over"), inn = el("div"); o.id = "nsOver";
    function shut() { ns2ChanOpen = null; if (o.parentNode) o.parentNode.removeChild(o); ns2Top(); }
    var back = el("button", "ns-back", "‹ Today"); back.type = "button"; back.setAttribute("aria-label", "Back to Today"); back.addEventListener("click", shut); inn.appendChild(back);
    var oh = el("div", "ns-oh"), tx = el("div"); oh.appendChild(avatarEl(k, l[0].channel, "ns-av"));
    tx.appendChild(el("h2", null, l[0].channel)); tx.appendChild(el("small", null, l.length + (l.length === 1 ? " new video" : " new videos"))); oh.appendChild(tx); inn.appendChild(oh);
    var list = el("div", "list"); l.forEach(function (v) { list.appendChild(row(v)); }); inn.appendChild(list);
    var pg = el("button", "ns-pill ns-ghost", "Open the channel page"); pg.type = "button"; pg.style.marginTop = "28px"; pg.style.background = "var(--surface)";
    pg.addEventListener("click", function () { ns2ChanOpen = null; if (o.parentNode) o.parentNode.removeChild(o); tab = "follow"; save("sf_tab", tab); openChannel(k); });
    inn.appendChild(pg); o.appendChild(inn); document.body.appendChild(o);
  }
  // Discover: each suggested channel with its most popular video.
  function ns2PopOne(id) {
    function vids(j) { return (j.items || []).map(function (it) { return it.contentDetails && it.contentDetails.videoId; }).filter(Boolean); }
    function hard(e) { return e && (e.quota || e.status === 403 || e.status === 401); }
    function scan() {
      var all = [];
      function page(tok, n) {
        var q = { part: "contentDetails", maxResults: 50, playlistId: "UULF" + id.slice(2) }; if (tok) q.pageToken = tok;
        return api("playlistItems", q).then(function (j) { all = all.concat(vids(j)); if (j.nextPageToken && n < 3) return page(j.nextPageToken, n + 1); return all; });
      }
      return page("", 0);
    }
    return api("playlistItems", { part: "contentDetails", maxResults: 5, playlistId: "UULP" + id.slice(2) })
      .then(function (j) { var a = vids(j); if (!a.length) return scan(); return a; }, function (e) { if (hard(e)) throw e; return scan(); })
      .then(function (list) {
        var chunks = [], best = null; for (var i = 0; i < list.length; i += 50) chunks.push(list.slice(i, i + 50));
        return chunks.reduce(function (p, ch) {
          return p.then(function () {
            return api("videos", { part: "snippet,contentDetails,statistics", id: ch.join(","), maxResults: 50 }).then(function (j) {
              (j.items || []).forEach(function (it) {
                var views = it.statistics && it.statistics.viewCount != null ? +it.statistics.viewCount : 0, s = it.snippet || {}, t = s.thumbnails || {};
                if (!best || views > best.views) best = { id: it.id, title: s.title || "", at: s.publishedAt, dur: parseDur(it.contentDetails && it.contentDetails.duration), views: views, thumb: (t.medium || t.high || t["default"] || {}).url || ("https://i.ytimg.com/vi/" + it.id + "/mqdefault.jpg") };
              });
            });
          });
        }, Promise.resolve()).then(function () { return best; });
      });
  }
  function ns2PopFill(ids) {
    if (ns2Busy || !cfg.key || !ids.length) return;
    ns2Busy = true;
    var pop = load("sf_pop", {}), i = 0, got = 0;
    function next() {
      if (i >= ids.length || i >= 6) { ns2Busy = false; if (got && tab === "disc") ns2Top(); return; }
      var id = ids[i++];
      ns2PopOne(id).then(function (v) { pop[id] = { v: v, at: Date.now() }; save("sf_pop", pop); got++; next(); },
        function (e) { logErr("ns2 pop", e && e.message || e); if (e && (e.quota || e.status === 403 || e.status === 401)) { ns2Busy = false; return; } pop[id] = { v: null, at: Date.now() }; save("sf_pop", pop); next(); });
    }
    next();
  }
  function ns2Disc(db) {
    var ids = Object.keys(dpool && dpool.ch || {}).sort(function (a, b) { return (dpool.ch[b].s || 0) - (dpool.ch[a].s || 0); }).slice(0, 12);
    if (!ids.length) return;
    db.hidden = false;
    var pop = load("sf_pop", {}), need = [], groups = {}, order = [];
    ids.forEach(function (id) { var w = dpool.ch[id].why || ""; if (!groups[w]) { groups[w] = []; order.push(w); } groups[w].push(id); });
    order.forEach(function (w) {
      if (w) db.appendChild(el("div", "ns-because", "Because you watch " + w));
      groups[w].forEach(function (id) {
        var c = dpool.ch[id], sec = el("section", "ns-panel ns-chan"), pv = pop[id];
        if (pv && pv.v && pv.v.id && !hidden[pv.v.id]) {
          var v = pv.v; v.channel = c.t; v.chId = id; v.pool = 1; v.why = c.why || ""; v.live = "none"; v.det = 1;
          sec.appendChild(row(v));
        } else if (pv && (Date.now() - pv.at < 7 * 864e5)) {
          sec.appendChild(el("div", "ns-slot", pv.v ? "You said nah to their most popular video." : "Their most popular video could not be found."));
        } else { need.push(id); sec.appendChild(el("div", "ns-slot", cfg.key ? "Finding their most popular video" : "Add an API key to see their most popular video.")); }
        sec.appendChild(el("h3", null, c.t));
        sec.appendChild(el("p", null, fmtSubs(c.sc) + (c.dur ? ", videos about " + c.dur + " min" : "")));
        var bt = el("div", "ns-btns"), f = el("a", "ns-pill", "Follow on YouTube"), n = el("button", "ns-pill ns-ghost", "Nah"); f.href = ns2ChanUrl(id); f.target = "_blank"; f.rel = "noopener"; n.type = "button";
        n.addEventListener("click", function () {
          poolDrop(id); render();
          toast(c.t + " won't appear in Discover again.", "Undo", function () { delete dpool.block[id]; dpool.ch[id] = c; save("sf_pool", dpool); render(); });
        });
        bt.appendChild(f); bt.appendChild(n); sec.appendChild(bt); db.appendChild(sec);
      });
    });
    db.appendChild(el("h2", "day", "Recent videos from these channels"));
    ns2PopFill(need);
  }
  function ns2Top() {
    var tb = $("todayBox"), db = $("discBox"); if (!tb || !db) return;
    tb.textContent = ""; db.textContent = ""; tb.hidden = true; db.hidden = true;
    if (ns2Edit) { ns2Edit = null; ns2Theme(); }
    if (TV || LAND.matches) return;
    try {
      if (tab === "subs" && !$("search").value.trim() && !favOnly && !qfLen) ns2Today(tb);
      if (tab === "disc" && !discFind && !cfg.discOld) ns2Disc(db);
    } catch (e) { logErr("ns2", e && e.message || e); tb.hidden = true; db.hidden = true; }
  }
  ns2Theme(); ns2LookDraw();
  try { window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", ns2Theme); } catch (e) {}
  setInterval(function () { if (!ns2Edit) ns2Theme(); }, 60000);
  if ($("feedView") && !$("feedView").hidden) ns2Top();
