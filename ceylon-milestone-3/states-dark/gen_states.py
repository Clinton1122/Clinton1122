# Items 6+7 (29 Nov call): loading skeletons, empty and error states, and dark mode.
import os,re
D=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D,'gen_dash.py')).read().split('F=[]')[0])
def rd(f): return open(os.path.join(D,f)).read()
STY={f:re.findall(r'<style>([\s\S]*?)</style>',rd(f)) for f in ['v2.html','partner.html','dash.html','bk.html','nav.html']}
def frames(f):
    s=rd(f);parts=re.split(r'(?=<div class="fig-frame)',s.split('<body>')[1].split('</body>')[0]);out={}
    for p in parts:
        m=re.match(r'<div class="fig-frame[^"]*" id="([^"]+)"',p)
        if m: out[m.group(1)]=p.strip()
    return out
FR={**frames('dash.html'),**frames('bk.html'),**frames('nav.html')}
# ---- dark tokens + automatic dark copy of every rule that hardcodes light colours
DARK='--pri:#F26A3D;--pri-t:#FF9C76;--tint:#3A2418;--deep:#0F0A07;--ink:#F4F0EA;--body:#D3CBC0;--mut:#A79E92;--line:#37322C;--inp:#4A443D;--page:#141210;--tray:#25211D;--sf:#1D1A17;--ok:#7FD4A3;--ok-bg:#16301F;--warn:#F0C46A;--warn-bg:#33290F;--bad:#FF8A7E;--bad-bg:#3A1714;--info:#93B8E8;--info-bg:#172638;--neu:#D3CBC0;--neu-bg:#2A2622;--on-ink:#141210'
LIGHT={'#fff':'var(--sf)','#FFF':'var(--sf)','#ffffff':'var(--sf)','#FFFFFF':'var(--sf)','white':'var(--sf)','#FBFAF8':'#211E1A','#F6D9C9':'#5A3424','#FFF1A8':'#4A3F00','#5C4A00':'#FFE88A','#F7F5F2':'var(--page)','#F0EDE8':'var(--tray)','#FDF1EA':'var(--tint)','#E7E2DB':'var(--line)'}
def darkify(css):
    out=[]
    for sel,body in re.findall(r'([^{}]+)\{([^{}]*)\}',re.sub(r'/\*[\s\S]*?\*/','',re.sub(r'@media[^{]*\{([^{}]*\{[^{}]*\})*[^{}]*\}','',css))):
        sel=sel.strip()
        if not sel or sel.startswith(':root') or sel.startswith('@') or sel in('body','html','*') : continue
        nb=[]
        ink_bg=re.search(r'background(-color)?:\s*var\(--(ink|pri|ok|bad)\)',body)
        for decl in body.split(';'):
            if ':' not in decl: continue
            k,v=decl.split(':',1);k=k.strip();v0=v
            if k in('background','background-color','border','border-color','border-top','border-bottom','border-left','fill','box-shadow'):
                for a,b in LIGHT.items(): v=re.sub(re.escape(a)+r'(?![0-9A-Za-z])',b,v)
                def lt(m):
                    h=m.group(1)
                    if len(h)==3: h=''.join(c*2 for c in h)
                    r,g,b_=(int(h[i:i+2],16) for i in (0,2,4))
                    L=(.2126*r+.7152*g+.0722*b_)/255
                    if L>.82: return '#2A2622' if 'border' in k else '#221F1B'
                    return m.group(0)
                v=re.sub(r'#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})(?![0-9A-Za-z])',lt,v)
            if k=='color' and ink_bg and re.search(r'#fff\b|#FFF\b|#FFFFFF',v) and 'ink' in ink_bg.group(0): v='var(--on-ink)'
            elif k=='color':
                for a in('#5C4A00',):
                    v=v.replace(a,LIGHT[a])
            if v!=v0: nb.append(f'{k}:{v}')
        if nb:
            out.append(','.join('.dk '+s.strip() for s in sel.split(','))+'{'+';'.join(nb)+'}')
    return '\n'.join(out)
allcss=''.join(c for f in STY for c in STY[f])
DKCSS='<style>.dk{'+DARK+';color:var(--ink);background:var(--page)!important}\n'+darkify(allcss)+'''
.dk .logo svg path,.dk .lg2 svg path{}
.dk .zneed.hot{background:var(--sf)}
.dk .btn.d{background:var(--ink)!important;border-color:var(--ink)!important;color:var(--on-ink)!important}
.dk .btn.p{background:var(--pri)!important;border-color:var(--pri)!important;color:#fff!important}
.phone.dk{background:var(--page)!important;border-color:#3A352F}.phone.dk .phd,.phone.dk .tb{background:var(--sf)!important;border-color:var(--line)}.phone.dk .sb{color:var(--ink);background:var(--page)}
.dk .me{background:var(--tray);color:var(--ink)}
.dk .sample{background:#4A3F00;color:#FFE88A}
.dk img{filter:brightness(.92)}
</style>'''
CSSS='''<style>
@keyframes shim{0%{background-position:-400px 0}100%{background-position:400px 0}}
.sk{display:block;border-radius:8px;background:linear-gradient(90deg,var(--tray) 0,#F7F4F0 50%,var(--tray) 100%);background-size:800px 100%;animation:shim 1.4s linear infinite}
.dk .sk{background:linear-gradient(90deg,#25211D 0,#2E2924 50%,#25211D 100%)}
.skc{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px;margin-bottom:12px;display:grid;grid-template-columns:1fr 200px;gap:18px;align-items:center}
.emp{background:#fff;border:1px solid var(--line);border-radius:22px;padding:48px 40px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:10px}
.emp .ic{width:56px;height:56px;border-radius:16px;background:var(--tint);color:var(--pri-t);display:grid;place-items:center;margin-bottom:6px}
.emp .ic svg{width:26px;height:26px}
.emp h3{font-family:var(--h);font-size:24px;letter-spacing:-.3px}
.emp p{font-size:15px;color:var(--body);max-width:460px;line-height:1.5}
.emp .acts{display:flex;gap:10px;margin-top:10px}
.err{display:flex;gap:14px;align-items:flex-start;background:var(--bad-bg);border:1px solid #F5C7C2;border-radius:16px;padding:16px 18px;color:var(--bad)}
.err b{display:block;color:var(--ink);font-size:15px}.err span{font-size:14px;color:var(--body)}
.err .btn{margin-left:auto;flex:none}
.stlab{display:inline-flex;height:24px;align-items:center;padding:0 10px;border-radius:999px;background:var(--ink);color:#fff;font-size:12px;font-weight:800;margin-bottom:12px}
.dkpair{display:flex;gap:0}
</style>'''
def nob(h): return re.sub(r'<em>\d+</em>','',h)
def sk(w,h=14,mt=0): return f'<span class="sk" style="width:{w};height:{h}px;margin-top:{mt}px"></span>'
G=[]
# e1 Today loading
skcard=f'<div class="skc"><div>{sk("110px",12)}{sk("60%",20,12)}{sk("80%",13,10)}</div><div style="display:flex;flex-direction:column;align-items:flex-end">{sk("120px",26)}{sk("150px",12,8)}{sk("160px",44,12)}</div></div>'
G.append(frame('e1','States · Partner · Today · loading · desktop 1440',hd('Today')+f'''<div class="pg px-p" style="padding-top:36px;padding-bottom:48px">
<span class="stlab">Loading</span>
<div class="pt"><h1>Good morning, Arkam</h1>{sk("420px",16,10)}</div>
<div class="zg"><div><div class="zh2">Needs you</div>{skcard*3}</div>
<div class="zside"><div class="zbox">{sk("90px",14)}{sk("200px",30,12)}{sk("80%",12,12)}</div><div class="zbox">{sk("90px",14)}{sk("100%",12,16)}{sk("100%",12,14)}{sk("100%",12,14)}</div></div></div></div>'''))
# e2 Today empty (all caught up)
G.append(frame('e2','States · Partner · Today · nothing needs you · desktop 1440',nob(hd('Today'))+'''<div class="pg px-p" style="padding-top:36px;padding-bottom:48px">
<span class="stlab">Empty</span>
<div class="pt"><h1>Good morning, Arkam</h1><p><b>Nothing needs you right now.</b> We'll show booking requests, refund requests and messages here as they come in.</p></div>
<div class="zg"><div><div class="zh2">Needs you</div>
<div class="emp"><span class="ic"><svg class="i"><use href="#today"/></svg></span><h3>You're all caught up</h3><p>Your next trip is Sigiriya sunrise climb, tomorrow at 5:30 AM with Emma Walsh and 1 more.</p><div class="acts"><span class="btn d">See tomorrow's trip</span><span class="btn">All bookings</span></div></div></div>
<div class="zside"><div class="zbox"><h3>Next payout</h3><div class="big2 n">LKR 373,012</div><p>Fri 25 Sep · 4 currencies · estimate until released.</p></div></div></div></div>'''))
# e3 Bookings empty (new partner) + e4 refunds empty
G.append(frame('e3','States · Partner · Bookings · no bookings yet · desktop 1440',hd('Bookings')+'''<div class="pg px-p" style="padding-top:36px;padding-bottom:48px">
<span class="stlab">Empty · new partner</span>
<div class="pt"><h1>Bookings</h1><p>Booking requests and confirmed trips will appear here.</p></div>
<div class="emp" style="margin-top:24px"><span class="ic"><svg class="i"><use href="#cal"/></svg></span><h3>No bookings yet</h3><p>Your listing <b>Sigiriya sunrise climb</b> is live. Travellers usually book within the first two weeks. You'll get an email and a notification for each request, and you have 24 hours to accept.</p><div class="acts"><span class="btn d">View your listing</span><span class="btn">Turn on notifications</span></div></div></div>'''))
G.append(frame('e4','States · Partner · Refunds · no requests · desktop 1440',re.sub(r'(Refunds)<em>2</em>',r'\1',hd('Refunds'))+'''<div class="pg px-p" style="padding-top:36px;padding-bottom:48px">
<span class="stlab">Empty</span>
<div class="pt"><h1>Refunds</h1><p>When a traveller asks for money back, you'll reply here first.</p></div>
<div class="emp" style="margin-top:24px"><span class="ic"><svg class="i"><use href="#back"/></svg></span><h3>No refund requests</h3><p>Nothing to reply to. Closed requests stay in <b>History</b>, with the refund amount taken from each payout.</p><div class="acts"><span class="btn">See history</span></div></div></div>'''))
# e5 Admin overview loading + error
side=re.search(r'<div class="side">[\s\S]*?</div></div></div>',FR['s2']).group(0)
G.append(f'''<div class="fig-frame screen" id="e5" data-name="States · Admin · Overview · loading, one card failed · desktop 1440" style="width:1440px;background:var(--page)"><div class="shell">{side}<div class="mainc"><div class="topb"><span class="srch"><svg class="i s"><use href="#search"/></svg>Search bookings, partners, travellers</span></div><div class="pg">
<span class="stlab">Loading and error</span>
<div class="pt"><h1>Overview</h1>{sk("520px",16,10)}</div>
<div class="kpis">'''+''.join(f'<div class="kpi">{sk("60%",12)}{sk("40%",28,12)}{sk("80%",12,10)}</div>' for _ in range(8))+f'''</div>
<div class="g2"><div class="tbl"><div class="th3"><b>Partners to watch</b></div><div style="padding:16px 20px">'''+''.join(f'<div style="display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:20px;padding:12px 0;border-bottom:1px solid var(--line)">{sk("70%",14)}{sk("40%",14)}{sk("40%",14)}{sk("40%",14)}</div>' for _ in range(5))+'''</div></div>
<div><div class="err"><svg class="i"><use href="#info"/></svg><div><b>Couldn't load refund decisions</b><span>The rest of the page is up to date. Try again, or open Refunds and cancellations.</span></div><span class="btn sm">Try again</span></div></div></div>
</div></div></div></div>
''')
# e6 phones: loading + empty
ph_sk=f'<div style="padding:16px">{sk("60%",22)}{sk("80%",13,10)}'+''.join(f'<div class="skc" style="grid-template-columns:1fr;margin-top:14px">{sk("40%",12)}{sk("80%",18,10)}{sk("60%",12,8)}{sk("100%",44,12)}</div>' for _ in range(2))+'</div>'
G.append('<div class="fig-frame phones" id="e6" data-name="States · Partner · Today · phone · loading and empty"><div class="ph-intro"><h2 style="font-family:var(--h);font-size:28px">Phone states</h2><p style="color:var(--body);margin-top:10px">Same rules as desktop: grey shapes in the place of the real content, then the content. Empty states say what will appear and give one next step.</p></div>'+
 '<div class="phone"><div class="sb"><span>9:41</span><span>●●● 4G</span></div><div class="phd"><!--LOGOSM--></div><div style="flex:1;overflow:hidden">'+ph_sk+'</div>'+tb('Today')+'</div>'+
 '<div class="phone"><div class="sb"><span>9:41</span><span>●●● 4G</span></div><div class="phd"><!--LOGOSM--></div><div style="flex:1;padding:16px"><h1 style="font-family:var(--h);font-size:26px">Good morning, Arkam</h1><div class="emp" style="margin-top:16px;padding:32px 20px"><span class="ic"><svg class="i"><use href="#today"/></svg></span><h3 style="font-size:20px">You\'re all caught up</h3><p style="font-size:14px">Next trip: Sigiriya sunrise climb, tomorrow at 5:30 AM.</p><div class="acts"><span class="btn d sm">See trip</span></div></div></div>'+nob(tb('Today'))+'</div></div>\n')
# Dark versions
def dk(fid,newid,name):
    h=FR[fid];h=re.sub(r'class="fig-frame ([^"]*)" id="'+fid+'" data-name="[^"]*"',f'class="fig-frame \\1 dk" id="{newid}" data-name="{name}"',h,1);return h+'\n'
G.append(dk('z1','d1','Dark · Partner · Today · desktop 1440'))
G.append(dk('k1','d2','Dark · Partner · Booking details v2 · desktop 1440'))
G.append(dk('s2','d3','Dark · Admin · Overview with KPIs · desktop 1440'))
G.append(dk('z13','d4','Dark · Partner · Today · phone 390'))
G.append('''<div class="fig-frame doc" id="e7" data-name="Notes · Loading, empty, error and dark mode">
<div class="k">Notes · states and dark mode · 29 Nov call</div>
<h1 style="font-size:40px">Loading, empty and error states, and dark mode</h1>
<div class="c2" style="margin-top:36px;gap:48px">
<div><h2>Loading</h2><p class="sub" style="max-width:none">Show grey shapes (skeletons) where the real content will be, the same size and position, so nothing jumps when it loads. Page titles and navigation show straight away. Skip the skeleton if data arrives in under 300 ms. The shimmer moves left to right, 1.4 s, and stops for people who turn on reduced motion.</p></div>
<div><h2>Empty</h2><p class="sub" style="max-width:none">Say what will appear here and give one next step. Never a blank table. Today with nothing to do shows the next trip; Bookings for a new partner points to their listing; Refunds points to History.</p></div></div>
<div class="c2" style="margin-top:36px;gap:48px">
<div><h2>Error</h2><p class="sub" style="max-width:none">If one part fails, show the error in that card only, with "Try again". Keep the rest of the page working. Plain words, no error codes.</p></div>
<div><h2>Dark mode</h2><p class="sub" style="max-width:none">Same tokens, dark values: the Figma variable collection "Ceylon dashboard tokens" has a Light and a Dark mode, and CSS swaps the --cn-* values under [data-theme="dark"] or prefers-color-scheme. Orange stays the action colour; status colours get lighter so they pass contrast on dark. Photos are dimmed slightly.</p></div></div>
</div>''')
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>States and dark mode</title><!--V2CSS--><!--PCSS-->'+''.join('<style>'+c+'</style>' for f in ['dash.html','bk.html','nav.html'] for c in STY[f])+CSSS+DKCSS+'</head><body><!--SPRITE-->'+re.search(r'<svg width="0"[\s\S]*?</svg>',rd('nav.html')).group(0)+''.join(G)+'</body></html>'
open(os.path.join(D,'states.html'),'w').write(html);print('ok',len(G))
