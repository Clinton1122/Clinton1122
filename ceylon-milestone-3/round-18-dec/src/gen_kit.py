# Shared form kit for the business setup (J5-J14) and listing submission (L0-L11) screens, 11 Dec.
# Akila's 9 Dec guideline: whole-pixel type sizes from his scale, 4px spacing, 44px touch targets,
# #D4431A behind white text, #C43D12 for orange text on white.
import os
D=os.path.dirname(os.path.abspath(__file__))
A={'__file__':os.path.join(D,'gen_dash.py')};exec(open(os.path.join(D,'gen_dash.py')).read().split('F=[]')[0],A)
frame=A['frame'];phone=A['phone']

def ic(n,c='i'):return f'<svg class="{c}"><use href="#{n}"/></svg>'

def topbar(title,saved='Saved just now',right='Save and finish later'):
    return f'''<div class="kt"><!--LOGO--><span class="kt-tag">Partner</span><span class="kt-ttl">{title}</span><span class="kt-sp"></span>
{f'<span class=kt-sv>'+ic('check','i s')+saved+'</span>' if saved else ''}<span class="kb ghost">{ic('help','i s')}Help</span><span class="kb">{right}</span></div>'''

def stepper(steps,head=''):
    # steps: (title, sub, state) state in done/now/next/err
    h=f'<div class="ks">{head}'
    for n,(t,s,st) in enumerate(steps,1):
        mark='✓' if st=='done' else ('!' if st=='err' else str(n))
        h+=f'<div class="ks-i {st}"><i>{mark}</i><div><b>{t}</b><small>{s}</small></div></div>'
    return h+'</div>'

def field(label,inner,hint='',opt='',err='',cnt=''):
    o=f'<em class="kf-o">{opt}</em>' if opt else ''
    c=f'<span class="kf-c">{cnt}</span>' if cnt else ''
    hn=f'<p class="kf-h">{hint}</p>' if hint else ''
    er=f'<p class="kf-e">{ic("alert","i s")}{err}</p>' if err else ''
    return f'<div class="kf{" bad" if err else ""}"><div class="kf-l"><label>{label}</label>{o}{c}</div>{inner}{er}{hn}</div>'

def inp(v='',ph='',cls=''):
    return f'<div class="ki {cls}">{v if v else f"<span class=ph>{ph}</span>"}</div>'
def area(v='',ph='',h=120,cls=''):
    return f'<div class="ki ka {cls}" style="min-height:{h}px">{v if v else f"<span class=ph>{ph}</span>"}</div>'
def sel(v,ph=False):
    return f'<div class="ki ksl">{f"<span class=ph>{v}</span>" if ph else v}{ic("dn","i s")}</div>'
def chips(items,on=()):
    return '<div class="kc">'+''.join(f'<span class="{"on" if x in on else ""}">{"✓ " if x in on else ""}{x}</span>' for x in items)+'</div>'
def cards(items,on=0,cols=2):
    # items: (title, text, extra)
    h=f'<div class="ko" style="grid-template-columns:repeat({cols},1fr)">'
    for n,it in enumerate(items):
        t,s=it[0],it[1];x=it[2] if len(it)>2 else ''
        h+=f'<div class="ko-c{" on" if n==on else ""}"><span class="ko-r"></span><b>{t}</b><small>{s}</small>{f"<em>{x}</em>" if x else ""}</div>'
    return h+'</div>'
def seg(items,on=0):
    return '<div class="kg">'+''.join(f'<span class="{"on" if n==on else ""}">{x}</span>' for n,x in enumerate(items))+'</div>'
def upload(t,s):
    return f'<div class="ku">{ic("plus")}<b>{t}</b><small>{s}</small></div>'
def filerow(name,meta,state='ok'):
    lab={'ok':'Uploaded','bad':'Can\'t be read','up':'Uploading 62%'}[state]
    return f'<div class="kfr {state}">{ic("doc")}<div><b>{name}</b><small>{meta}</small></div><span class="kfr-s">{lab}</span><span class="kfr-x">Replace</span></div>'
def note(t,tone=''):
    return f'<div class="kn {tone}"><span class="kn-i">i</span><div>{t}</div></div>'
def sec(title,sub,body,tag=''):
    tg=f'<span class="ktag {tag.lower()}">{tag}</span>' if tag else ''
    return f'<div class="kx"><div class="kx-h"><div><h2>{title}{tg}</h2><p>{sub}</p></div></div>{body}</div>'
def footer(back=True,left='',cta='Continue',dis=False):
    b='<span class="kb">Back</span>' if back else '<span></span>'
    return f'<div class="kft">{b}<span class="kft-l">{left}</span><span class="kb pri{" dis" if dis else ""}">{cta}</span></div>'

CSSK='''<style>
.kt{display:flex;align-items:center;gap:12px;height:64px;padding:0 32px;background:#fff;border-bottom:1px solid var(--line)}.kt>svg{height:24px;width:auto}
.kt-tag{font-size:12px;line-height:1;font-weight:700;color:var(--mut);padding-left:12px;border-left:1px solid var(--line)}.kt-ttl{font-size:15px;line-height:1.4;font-weight:700;margin-left:8px}.kt-sp{flex:1}
.kt-sv{display:flex;align-items:center;gap:4px;font-size:13px;line-height:1.4;color:var(--ok);font-weight:700}
.kb{min-height:44px;display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:8px 20px;border-radius:999px;border:1px solid var(--inp);background:#fff;font-size:14px;line-height:1.4;font-weight:700;color:var(--ink);white-space:nowrap}
.kb.pri{background:#D4431A;border-color:#D4431A;color:#fff}.kb.ghost{border-color:transparent}.kb.dis{background:#E7E5E4;border-color:#E7E5E4;color:#78716C}.kb.sm{min-height:36px;padding:4px 16px;font-size:13px}.kb.blk{background:var(--ink);border-color:var(--ink);color:#fff}
.kw{display:grid;grid-template-columns:240px minmax(0,1fr) 360px;gap:32px;padding:32px 40px 0;align-items:start}.kw.two{grid-template-columns:240px minmax(0,1fr)}
.kh{margin-bottom:24px}.kh .k2{font-size:13px;line-height:1.4;font-weight:700;color:#C43D12;letter-spacing:.04em;text-transform:uppercase}.kh h1{font-family:var(--h);font-size:32px;line-height:1.15;letter-spacing:-.01em;margin-top:4px}.kh p{font-size:15px;line-height:1.55;color:var(--body);margin-top:8px;max-width:640px}
.ks{display:flex;flex-direction:column;gap:4px;position:sticky;top:0}.ks-hd{font-size:13px;line-height:1.4;color:var(--mut);margin-bottom:8px}.ks-hd b{display:block;font-size:15px;color:var(--ink)}
.ks-bar{height:6px;border-radius:3px;background:var(--tray);overflow:hidden;margin:8px 0 16px}.ks-bar i{display:block;height:100%;background:var(--ok)}
.ks-i{display:grid;grid-template-columns:28px 1fr;gap:12px;align-items:center;padding:8px 12px;border-radius:12px}.ks-i i{width:28px;height:28px;border-radius:50%;border:2px solid var(--inp);display:grid;place-items:center;font-style:normal;font-size:13px;font-weight:800;color:var(--mut);background:#fff}
.ks-i b{display:block;font-size:14px;line-height:1.4}.ks-i small{display:block;font-size:12px;line-height:1.4;color:var(--mut)}
.ks-i.done i{background:var(--ok);border-color:var(--ok);color:#fff}.ks-i.now{background:#fff;border:1px solid var(--line)}.ks-i.now i{border-color:#D4431A;background:#D4431A;color:#fff}.ks-i.next b{color:var(--mut)}.ks-i.err i{background:#FEF3C7;border-color:#F59E0B;color:#92400E}
.kx{background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px;margin-bottom:16px}.kx-h{margin-bottom:16px}.kx-h h2{font-size:20px;line-height:1.4;font-weight:800;display:flex;align-items:center;gap:8px}.kx-h p{font-size:14px;line-height:1.55;color:var(--mut);margin-top:4px}
.ktag{font-size:12px;line-height:1;font-weight:700;padding:4px 8px;border-radius:999px;background:#F1EFEC;color:#44403C}.ktag.public{background:#EFF5FF;color:#1E4FA8}.ktag.optional{background:#F1EFEC;color:#57534E}.ktag.required{background:#FDF1EA;color:#C43D12}.ktag.recommended{background:#EAF6EE;color:#1F6B44}.klic{margin-top:16px;border-top:1px solid var(--line);padding-top:14px;display:grid;gap:10px}.klic>b{font-size:13px;font-weight:700;color:var(--ink)}.klic>div{display:grid;grid-template-columns:96px 1fr;gap:12px;align-items:baseline}.klic span{font-size:13px;font-weight:600;color:var(--ink)}.klic small{font-size:13px;line-height:1.5;color:var(--mut)}
.kf{margin-top:20px}.kf:first-child{margin-top:0}.kf-l{display:flex;align-items:baseline;gap:8px;margin-bottom:8px}.kf-l label{font-size:14px;line-height:1.4;font-weight:700}.kf-o{font-style:normal;font-size:12px;line-height:1.4;color:var(--mut)}.kf-c{margin-left:auto;font-size:12px;line-height:1.4;color:var(--mut)}
.kf-h{font-size:13px;line-height:1.55;color:var(--mut);margin-top:8px}.kf-e{display:flex;align-items:center;gap:4px;font-size:13px;line-height:1.55;color:#B45309;font-weight:700;margin-top:8px}
.ki{min-height:44px;display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px 12px;border:1px solid var(--inp);border-radius:12px;background:#fff;font-size:15px;line-height:1.4;color:var(--ink)}.ki .ph{color:#78716C}.ka{align-items:flex-start;line-height:1.55}
.kf.bad .ki{border:2px solid #F59E0B;background:#FFFDF5}.ki.fo{border:2px solid var(--ink)}.ki.ro{background:#FAFAF9;color:var(--body)}
.kr2{display:grid;grid-template-columns:1fr 1fr;gap:16px}.kr3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px}.kr2 .kf,.kr3 .kf{margin-top:20px}
.kc{display:flex;flex-wrap:wrap;gap:8px}.kc span{min-height:36px;display:inline-flex;align-items:center;padding:4px 12px;border:1px solid var(--inp);border-radius:999px;font-size:14px;line-height:1.4;background:#fff}.kc span.on{background:var(--ink);color:#fff;border-color:var(--ink);font-weight:700}
.ko{display:grid;gap:12px}.ko-c{position:relative;border:1px solid var(--inp);border-radius:16px;padding:16px 16px 16px 48px;background:#fff}.ko-c.on{border:2px solid var(--ink);padding:15px 15px 15px 47px;background:#FAFAF9}
.ko-r{position:absolute;left:16px;top:18px;width:20px;height:20px;border-radius:50%;border:2px solid var(--inp)}.ko-c.on .ko-r{border:6px solid var(--ink)}.ko-c b{display:block;font-size:15px;line-height:1.4}.ko-c small{display:block;font-size:13px;line-height:1.55;color:var(--body);margin-top:4px}.ko-c em{display:block;font-style:normal;font-size:12px;line-height:1.4;color:var(--mut);margin-top:8px}
.kg{display:inline-flex;border:1px solid var(--inp);border-radius:12px;overflow:hidden}.kg span{white-space:nowrap;min-height:44px;display:flex;align-items:center;padding:8px 20px;font-size:14px;line-height:1.4;font-weight:700;border-left:1px solid var(--inp)}.kg span:first-child{border-left:0}.kg span.on{background:var(--ink);color:#fff}
.ku{border:2px dashed var(--inp);border-radius:16px;padding:20px;display:flex;flex-direction:column;align-items:center;gap:4px;text-align:center;background:#FAFAF9}.ku svg{width:24px;height:24px;color:var(--mut)}.ku b{font-size:14px;line-height:1.4}.ku small{font-size:13px;line-height:1.55;color:var(--mut)}
.kfr{display:grid;grid-template-columns:24px 1fr auto auto;gap:12px;align-items:center;border:1px solid var(--line);border-radius:12px;padding:12px;margin-top:8px}.kfr svg{color:var(--mut)}.kfr b{display:block;font-size:14px;line-height:1.4}.kfr small{display:block;font-size:12px;line-height:1.4;color:var(--mut)}
.kfr-s{font-size:12px;line-height:1;font-weight:700;padding:4px 8px;border-radius:999px;background:#E7F4EC;color:#1F6B3D}.kfr.bad{border-color:#F59E0B;background:#FFFDF5}.kfr.bad .kfr-s{background:#FEF3C7;color:#92400E}.kfr.up .kfr-s{background:#EFF5FF;color:#1E4FA8}.kfr-x{font-size:13px;line-height:1.4;font-weight:700;text-decoration:underline}
.kn{display:grid;grid-template-columns:20px 1fr;gap:8px;padding:12px 16px;border-radius:12px;background:#F5F3F0;font-size:13px;line-height:1.55;color:var(--body);margin-top:16px}.kn-i{width:20px;height:20px;border-radius:50%;border:2px solid currentColor;display:grid;place-items:center;font-size:11px;font-weight:900;font-style:normal;color:var(--mut);margin-top:1px}.kn.warn .kn-i{color:#B45309}.kn.ok .kn-i{color:var(--ok)}.kn.blue .kn-i{color:#1E4FA8}.kn b{color:var(--ink)}
.kn.warn{background:#FFFBEB;border:1px solid #F5DFA3}.kn.warn svg{color:#B45309}.kn.ok{background:#F0F8F3;border:1px solid #CBE6D5}.kn.ok svg{color:var(--ok)}.kn.blue{background:#F3F7FF;border:1px solid #D6E3FA}.kn.blue svg{color:#1E4FA8}
.kft{position:sticky;bottom:0;display:flex;align-items:center;gap:16px;padding:16px 0 40px;margin-top:8px}.kft-l{flex:1;text-align:right;font-size:13px;line-height:1.55;color:var(--mut)}.kft-l b{color:var(--ink)}
.kp{position:sticky;top:0}.kp-h{display:flex;justify-content:space-between;align-items:center;font-size:12px;line-height:1.4;font-weight:700;color:var(--mut);letter-spacing:.04em;text-transform:uppercase;margin-bottom:8px}.kp-h span{text-transform:none;letter-spacing:0;font-weight:600}
.kpc{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden}.kpc .cv{height:120px;background:#EAE6E1;display:block;width:100%;object-fit:cover}.kpc .av{margin:-32px 0 0 20px;width:64px;height:64px;border-radius:50%;border:3px solid #fff;object-fit:cover;background:#D6D3D1;display:block}
.kpc .bd{padding:8px 20px 20px}.kpc h3{font-size:18px;line-height:1.4;font-weight:800}.kpc .mt{font-size:13px;line-height:1.55;color:var(--mut)}.kpc p{font-size:13px;line-height:1.55;color:var(--body);margin-top:8px}
.kbd{display:flex;flex-wrap:wrap;gap:4px;margin-top:12px}.kbd span{font-size:12px;line-height:1;font-weight:700;padding:4px 8px;border-radius:999px;background:#F1EFEC;color:#44403C}.kbd span.g{background:#E7F4EC;color:#1F6B3D}
.kpl{display:flex;align-items:center;gap:8px;font-size:13px;line-height:1.55;color:var(--mut);margin-top:12px;padding:12px 16px;border-radius:12px;background:#F5F3F0}
.kck{background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px;margin-top:16px}.kck h4{font-size:15px;line-height:1.4;font-weight:800}.kck-i{display:grid;grid-template-columns:20px 1fr auto;gap:8px;align-items:center;font-size:13px;line-height:1.55;padding:8px 0;border-top:1px solid var(--line);color:var(--body)}.kck-i:first-of-type{border-top:0}
.kck-i i{width:20px;height:20px;border-radius:50%;border:2px solid var(--inp);display:grid;place-items:center;font-style:normal;font-size:11px;font-weight:900;color:#fff}.kck-i.ok i{background:var(--ok);border-color:var(--ok)}.kck-i.ok span{color:var(--mut)}.kck-i em{font-style:normal;font-size:12px;color:var(--mut)}.kck-i.miss em{color:#B45309;font-weight:700}
.kcb{display:grid;grid-template-columns:24px 1fr;gap:12px;align-items:start;font-size:14px;line-height:1.55;color:var(--body)}.kcb i{width:24px;height:24px;border-radius:6px;border:2px solid var(--inp);display:grid;place-items:center;font-style:normal;color:#fff;font-size:13px;font-weight:900}.kcb.on i{background:var(--ink);border-color:var(--ink)}
.krv{display:grid;grid-template-columns:28px 1fr auto;gap:12px;align-items:start;padding:16px 0;border-top:1px solid var(--line)}.krv:first-child{border-top:0;padding-top:0}.krv i{width:28px;height:28px;border-radius:50%;background:var(--ok);color:#fff;display:grid;place-items:center;font-style:normal;font-size:13px;font-weight:900}.krv.opt i{background:#F1EFEC;color:#57534E}
.krv b{display:block;font-size:15px;line-height:1.4}.krv small{display:block;font-size:13px;line-height:1.55;color:var(--body);margin-top:4px}.krv .lnk{font-size:14px;font-weight:700;text-decoration:underline}
.lnk{color:var(--ink);font-weight:700;text-decoration:underline}.lnko{color:#C43D12;font-weight:700;text-decoration:underline}
.kerr{border:1px solid #F5DFA3;background:#FFFBEB;border-radius:16px;padding:16px 20px;margin-bottom:16px}.kerr b{display:flex;align-items:center;gap:8px;font-size:15px;line-height:1.4}.kerr svg{color:#B45309}.kerr ul{margin:8px 0 0 28px;font-size:14px;line-height:1.55;color:var(--body);display:flex;flex-direction:column;gap:4px}.kerr li span{text-decoration:underline;font-weight:700;color:var(--ink)}
.kdoc{padding:64px 80px 80px}.kdoc .k{font-size:13px;line-height:1.4;font-weight:700;color:#C43D12;letter-spacing:.04em;text-transform:uppercase}.kdoc h1{font-family:var(--h);font-size:40px;line-height:1.15;margin-top:8px}.kdoc .lede{font-size:18px;line-height:1.55;color:var(--body);margin-top:16px;max-width:900px}
.kdoc .cols{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;margin-top:40px}.kdoc h2{font-size:20px;line-height:1.4;font-weight:800}.kdoc ul{margin-top:12px;padding-left:20px;font-size:15px;line-height:1.55;color:var(--body);display:flex;flex-direction:column;gap:8px}.kdoc ul b{color:var(--ink)}
.kdoc table{width:100%;border-collapse:collapse;margin-top:12px;font-size:14px;line-height:1.55}.kdoc td,.kdoc th{text-align:left;padding:8px 12px 8px 0;border-top:1px solid var(--line);vertical-align:top;color:var(--body)}.kdoc th{font-size:12px;color:var(--mut);text-transform:uppercase;letter-spacing:.04em;border-top:0}.kdoc td b{color:var(--ink)}
.phone{height:auto!important;min-height:844px;background:#F7F5F2!important;position:relative;overflow:hidden}
.mt3{display:flex;align-items:center;gap:8px;padding:8px 16px;background:#fff;border-bottom:1px solid var(--line);min-height:56px}.mt3>svg{height:20px;width:auto}.mt3 .sp{flex:1}.mt3 .sv{font-size:12px;line-height:1.4;color:var(--ok);font-weight:700}
.mst{padding:12px 16px;background:#fff;border-bottom:1px solid var(--line)}.mst b{font-size:14px;line-height:1.4}.mst small{font-size:12px;line-height:1.4;color:var(--mut);margin-left:4px}.mst .ks-bar{margin:8px 0 0}
.mb{padding:16px}.mb .kx{padding:16px;border-radius:16px}.mb .kx-h h2{font-size:18px}.mb .kr2{grid-template-columns:1fr}
.mfb{position:static;margin-top:auto;display:flex;gap:8px;padding:12px 16px 24px;background:#fff;border-top:1px solid var(--line)}.mfb .kb{flex:1}.mfb .kb:first-child{flex:0 0 auto}
.mpv{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:44px;padding:8px 12px;border-radius:12px;background:#EFF5FF;color:#1E4FA8;font-size:14px;line-height:1.4;font-weight:700;margin-bottom:12px}
</style>'''
UPI='<svg width="0" height="0" style="position:absolute"><symbol id="today" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></symbol><symbol id="dn" viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></symbol><symbol id="lft" viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></symbol></svg>'
def page(title,F,extra=''):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>'+title+'</title><!--V2CSS--><!--PCSS-->'+A['CSS']+CSSK+extra+'</head><body><!--SPRITE-->'+UPI+''.join(F)+'</body></html>'
