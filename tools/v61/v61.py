import re,hashlib,base64
p='/home/claude/yt_subs/index.html'; s=open(p,encoding='utf-8').read()
def csp(x): return base64.b64encode(hashlib.sha256(re.search(r'<script>(.*?)</script>',x,re.S).group(1).encode('utf-8')).digest()).decode()
old=re.search(r"script-src 'sha256-([^']+)'",s).group(1); assert csp(s)==old
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
rep('.tab { font-size: 12px; height: 58px; color: var(--muted); }','.tab { color: var(--muted); }')
rep('.ns-grid .acts { display: none; }\n.ns-grid .vid { grid-template-columns: 1fr; }','body:not(.tv) .ns-grid .acts { display: none; }\nbody:not(.tv) .ns-grid .vid { grid-template-columns: 1fr; }')
rep('</style>',open('/home/claude/nsb/v61.css').read()+'</style>')
rep('''      card.appendChild(el("div", "f-meta", fMetric(s) || " "));''','''      card.appendChild(el("div", "f-meta", fMetric(s) || " "));
      var hb = el("span", "f-heart"); hb.innerHTML = HEART; hb.setAttribute("role", "button"); hb.setAttribute("tabindex", "0");
      function hset() { hb.setAttribute("aria-pressed", String(!!favCh[s.id])); hb.setAttribute("aria-label", (favCh[s.id] ? "Favorite, " : "Make a favorite, ") + s.title); }
      hset();
      hb.addEventListener("click", function (ev) { ev.stopPropagation(); if (favCh[s.id]) delete favCh[s.id]; else { favCh[s.id] = 1; bump(model.ch, s.id, 1.5); save("sf_model", model); } save("sf_favCh", favCh); hset(); });
      card.appendChild(hb);''')
rep('var keepB = el("button", "jk-keep", "✓");','var keepB = el("button", "jk-keep", "Keep");')
rep('var nah = el("button", "jk-nah", "✗");','var nah = el("button", "jk-nah", "Nah");')
rep('<button type="button" id="shUp" aria-label="Keeper, more like this">&#128077;</button>','<button type="button" id="shUp" aria-label="Keep, more like this"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5h10a1 1 0 0 1 1 1V20l-6-4-6 4V5.500a1 1 0 0 1 1-1z"/></svg></button>')
rep('<button type="button" id="shDn" aria-label="Nah, less like this">&#128078;</button>','<button type="button" id="shDn" aria-label="Nah, less like this"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/></svg></button>')
rep('swipe up for the next, 👍 keeps, 👎 hides.','swipe up for the next. Keep and Nah are at the side.')
rep('    if (TV || LAND.matches) return;','    if (LAND.matches) return;')
rep('  var VERSION = 60;','  var VERSION = 61;')
s=s.replace("script-src 'sha256-"+old+"'","script-src 'sha256-"+csp(s)+"'")
open(p,'w',encoding='utf-8').write(s)
open('/home/claude/yt_subs/preview.html','w',encoding='utf-8').write(s.replace('<title>North Star</title>','<title>North Star preview</title>'))
open('/tmp/p.js','w').write(re.search(r'<script>(.*?)</script>',s,re.S).group(1)); print('ok')
