import re,hashlib,base64
p='/home/claude/yt_subs/index.html'; s=open(p,encoding='utf-8').read()
old=re.search(r"script-src 'sha256-([^']+)'",s).group(1)
js=lambda t: re.search(r'<script>(.*?)</script>',t,re.S).group(1)
h=lambda t: base64.b64encode(hashlib.sha256(js(t).encode('utf-8')).digest()).decode()
assert h(s)==old
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a)); s=s.replace(a,b)
rep(""".ns-hero { position: relative; margin: 0 -18px; height: min(118vw, 470px); background: #000; overflow: hidden; cursor: pointer; }
.ns-hero > img { width: 100%; height: 100%; object-fit: cover; display: block; }
.ns-scrim { position: absolute; inset: 0; background: linear-gradient(to bottom, rgba(0, 0, 0, 0.5), transparent 24%), linear-gradient(to top, var(--bg) 6%, transparent 64%); }
.ns-segs { position: absolute; left: 18px; right: 18px; top: 12px; display: flex; gap: 5px; }""",
""".ns-hero { position: relative; margin: 0 -18px; padding: 34px 18px 0; overflow: hidden; cursor: pointer; }
.ns-hbg { position: absolute; left: -40px; top: -40px; width: calc(100% + 80px); height: 80%; object-fit: cover; display: block; filter: blur(36px) saturate(1.5); opacity: 0.62; -webkit-mask-image: linear-gradient(#000 45%, transparent); mask-image: linear-gradient(#000 45%, transparent); pointer-events: none; }
.ns-hpic { position: relative; display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 20px; background: var(--surface); }
.ns-segs { position: absolute; left: 18px; right: 18px; top: 14px; display: flex; gap: 5px; }""")
rep(".ns-hinfo { position: absolute; left: 18px; right: 18px; bottom: 0; color: var(--ink); }",".ns-hinfo { position: relative; margin-top: 16px; color: var(--ink); }")
rep("""  .jk-win { display: block; padding: 0 0 18px; overflow: hidden; }
  .jk-cv { width: 100%; }
  .jk-cover { aspect-ratio: 16 / 9; border-radius: 0; }""",
"""  .jk-win { display: block; position: relative; padding: 18px 0; overflow: hidden; }
  .jk-win::before { content: ""; position: absolute; left: -40px; right: -40px; top: -40px; height: 80%; background: var(--jkbg, none) center / cover no-repeat; filter: blur(36px) saturate(1.5); opacity: 0.62; -webkit-mask-image: linear-gradient(#000 45%, transparent); mask-image: linear-gradient(#000 45%, transparent); pointer-events: none; }
  .jk-win > * { position: relative; }
  .jk-cv { width: auto; margin: 0 18px; }
  .jk-cover { aspect-ratio: 16 / 9; border-radius: 18px; }""")
rep('h.appendChild(im); h.appendChild(el("div", "ns-scrim"));',
    'im.className = "ns-hpic"; var bg = el("img", "ns-hbg"); bg.alt = ""; bg.referrerPolicy = "no-referrer"; bg.decoding = "async"; bg.onerror = function () { bg.style.display = "none"; }; bg.src = v.thumb || jkThumb(v.id);\n    h.appendChild(bg); h.appendChild(im);')
rep('u.cover.appendChild(ci);','u.cover.appendChild(ci); try { u.cover.parentNode.parentNode.style.setProperty("--jkbg", "url(\\"" + jkThumb(v.id) + "\\")"); } catch (e2) {}')
rep('var VERSION = 62;','var VERSION = 63;')
s=s.replace(old,h(s))
open(p,'w',encoding='utf-8').write(s); open('/home/claude/yt_subs/preview.html','w',encoding='utf-8').write(s.replace('<title>North Star</title>','<title>North Star preview</title>'))
open('/tmp/p.js','w').write(js(s)); print('ok')
