import re,hashlib,base64
src=open('../../index.html',encoding='utf-8').read()
def csp(s):
    m=re.search(r'<script>(.*?)</script>',s,re.S); return base64.b64encode(hashlib.sha256(m.group(1).encode('utf-8')).digest()).decode()
old=re.search(r"script-src 'sha256-([^']+)'",src).group(1)
assert csp(src)==old, ('hash method mismatch',csp(src),old)
s=src
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep('<title>North Star</title>','<title>North Star preview</title>')
rep('family=Bebas+Neue&family=Caveat:wght@600;700&family=Manrope:wght@400;500;600;700&display=swap','family=Bebas+Neue&family=Caveat:wght@600;700&family=Figtree:wght@400;500;600;700&family=Manrope:wght@400;500;600;700&display=swap')
rep('</style>',open('ns2.css').read()+'</style>')
rep('</svg>NORTH STAR</h1>','</svg>North Star</h1>')
rep('<path d="M4 11l8-7 8 7v9H4z"/></svg>Subs</button>','<path d="M4 11l8-7 8 7v9H4z"/></svg>Today</button>')
rep('    <div class="tools" id="tools">','    <div id="todayBox" hidden></div>\n    <div class="tools" id="tools">')
rep('    <div id="feed"></div>','    <div id="discBox" hidden></div>\n    <div id="feed"></div>')
rep('    <div class="field"><label id="fontLbl">Polaroid font</label>','    <div class="field" id="lookBox"></div>\n    <div class="field" hidden><label id="fontLbl">Polaroid font</label>')
rep('<label class="check"><input type="checkbox" id="sway" checked> Cards swing when you scroll</label>','<label class="check" hidden><input type="checkbox" id="sway" checked> Cards swing when you scroll</label>')
rep('    renderLater(false); renderDigest(); renderTasteCard();','    renderLater(false); renderDigest(); renderTasteCard(); ns2Top();')
rep('timer = setTimeout(function () { timer = null; holdFired = true; toggleLater(v); }, 550);','timer = setTimeout(function () { timer = null; holdFired = true; if (ns2On()) ns2Hold(a, v); else toggleLater(v); }, 500);')
rep('    a.addEventListener("contextmenu", function (e) { e.preventDefault(); });','    a.addEventListener("contextmenu", function (e) { e.preventDefault(); if (ns2On() && !(e.target.closest && e.target.closest("button"))) ns2Hold(a, v); });')
rep('  var VERSION = 59;','  var VERSION = 60;')
assert s.rstrip().endswith('})();\n</script>\n</body>\n</html>')
i=s.rindex('})();\n</script>')
s=s[:i]+open('ns2.js').read().lstrip('\n')+s[i:]
s=s.replace("script-src 'sha256-"+old+"'","script-src 'sha256-"+csp(s)+"'")
open('../../preview.html','w',encoding='utf-8').write(s)
print('ok',len(s),csp(s))
