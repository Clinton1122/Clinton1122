# Admin bookings list on phones (Akila, 10 Dec): no sideways scrolling. Each booking becomes a card; status and filters move into a sheet.
# Uses the 10 Dec type scale (whole sizes only) and #D4431A for white text on orange.
import os
D=os.path.dirname(os.path.abspath(__file__))
A={'__file__':os.path.join(D,'gen_dash.py')};exec(open(os.path.join(D,'gen_dash.py')).read().split('F=[]')[0],A)
ST={'wait':('s-wait','Waiting for the partner'),'acc':('s-ok','Accepted'),'auto':('s-ok','Accepted · instant'),'dec':('s-neu','Declined by the partner'),'exp':('s-neu','Expired, not answered'),'cp':('s-bad','Cancelled by the partner'),'ct':('s-warn','Cancelled by the traveller'),'ca':('s-warn','Cancelled by admin')}
R=[('Liam O\'Brien','CNE71240118','Kandy temple and tea country','Arkam Sahdi Tours','Fri 2 Oct, 6:30 PM','wait','2 h 10 m left to accept','€160.20','LKR 56,460','Card checked',''),
('Emma Walsh','CNE71232877','Sigiriya sunrise climb','Arkam Sahdi Tours','Sat 26 Sep, 5:30 AM','acc','Arkam · manually · 17 min','€360.80','LKR 127,168','Paid in full','Unanswered message'),
('Kenji Mori','CNE71239902','Pigeon Island snorkelling','Trinco Dive Centre','Sat 26 Sep, 8:00 AM','auto','System · instant booking','¥31,400','LKR 63,120','Paid in full',''),
('Grace Lee','CNE71237710','Ella rock sunrise hike','Hill Country Walks','Tue 29 Sep, 5:00 AM','dec','Hill Country Walks · manually · "Guide unavailable"','A$214.00','LKR 42,460','Never charged',''),
('Tom Becker','CNE71236644','Galle Fort walk','Old Town Walks','Mon 28 Sep, 4:00 PM','exp','System · not answered in 24 h','US$107.20','LKR 32,290','Check released','Partner response'),
('Noah Fernando','CNE71235521','Sigiriya sunrise climb','Arkam Sahdi Tours','Wed 23 Sep, 5:30 AM','cp','Arkam asked · Priya approved · weather','US$300.17','LKR 90,426','Refunded in full','Counts to 3%')]
def card(r):
    tr,ref,li,pa,dt,s,who,amt,lkr,pay,flag=r;cls,lab=ST[s]
    fl=f'<span class="fl2">{flag}</span>' if flag else ''
    return f'''<div class="bc"><div class="r1"><div><b>{tr}</b><small>{ref}</small></div><div class="am"><b>{amt}</b><small>≈ {lkr}</small></div></div>
<div class="r2"><span class="sp3 {cls}">{lab}</span><small class="hw2">{who}</small></div>
<div class="r3"><span>{li}</span><span>{pa}</span></div>
<div class="r4"><span>{dt}</span><span>{pay}{fl}</span></div></div>'''
HD='''<div class="ah"><span class="mb3"><i></i><i></i><i></i></span><!--LOGO--><span class="tag3">Admin</span><span class="sp4"></span><span class="ib"><svg class="i"><use href="#search"/></svg></span><span class="ib"><svg class="i"><use href="#bell"/></svg><em></em></span></div>'''
def page(cards,w):
    return HD+f'''<div class="pb"><h1 class="t1">Bookings</h1><p class="lead2"><b>6 waiting for partners</b>, the first expires <b class="hot2">in 2 h 10 m</b>.</p>
<div class="ctl"><span class="dd">All bookings · 1,284 <svg class="i s"><use href="#chev"/></svg></span><span class="fb"><svg class="i s"><use href="#filter"/></svg>Filters</span></div>
<div class="srch2"><svg class="i s"><use href="#search"/></svg>Traveller, reference or partner</div>
<div class="cards">{cards}</div>
<div class="more3"><span>Showing 6 of 1,284</span><span class="btn3">Show 10 more</span></div></div>'''
def ph(fid,name,body,w=390):
    return f'<div class="fig-frame phone ph{w}" id="{fid}" data-name="{name}" style="width:{w}px"><div class="sb"><span>9:41</span><span>●●● 4G</span></div>{body}</div>\n'
SHEET='''<div class="dim"></div><div class="sheet"><span class="grab"></span><div class="sh3"><b>Filters</b><span class="lnk2">Reset</span></div>
<div class="fg"><span class="fl3">Status</span><div class="opts2"><span class="on">All · 1,284</span><span>Waiting for the partner · 6</span><span>Accepted · 1,102</span><span>Declined · 38</span><span>Expired · 21</span><span>Cancelled · 117</span></div></div>
<div class="fg"><span class="fl3">Who did it</span><div class="opts2"><span class="on">Anyone</span><span>Partner</span><span>Traveller</span><span>Admin</span><span>System</span></div></div>
<div class="fg"><span class="fl3">Trip date</span><div class="sel3">Next 30 days <svg class="i s"><use href="#chev"/></svg></div></div>
<div class="fg"><span class="fl3">Partner</span><div class="sel3">All partners <svg class="i s"><use href="#chev"/></svg></div></div>
<div class="fg2"><div><span class="fl3">Type</span><div class="sel3">Experiences <svg class="i s"><use href="#chev"/></svg></div></div><div><span class="fl3">Paid in</span><div class="sel3">Any <svg class="i s"><use href="#chev"/></svg></div></div></div>
<div class="sbf"><span class="btn3 ghost">Cancel</span><span class="btn3 pri">Show 1,284 bookings</span></div></div>'''
F=[]
F.append(ph('m1','A8.3 · Bookings · admin list · phone 390 · each booking is a card, no sideways scrolling',page(''.join(card(r) for r in R),390)))
F.append(ph('m2','A8.4 · Bookings · admin list · phone 320 · narrowest phone, same card',page(''.join(card(r) for r in R[:4]),320),320))
F.append(ph('m3','A8.5 · Bookings · filters sheet · phone 390 · status, who, date, partner',page(''.join(card(r) for r in R[:3]),390)+SHEET))
F.append(ph('m4','A8.6 · Bookings · filtered, with chips that wrap · phone 390',HD+f'''<div class="pb"><h1 class="t1">Bookings</h1><p class="lead2"><b>21 expired</b> this month without an answer.</p>
<div class="ctl"><span class="dd">Expired · 21 <svg class="i s"><use href="#chev"/></svg></span><span class="fb on"><svg class="i s"><use href="#filter"/></svg>Filters · 2</span></div>
<div class="chips3"><span>Who: System ×</span><span>Partner: Old Town Walks ×</span><span class="lnk2">Clear all</span></div>
<div class="cards">{card(R[4])}{card(('Ravi Menon','CNE71230512','Galle Fort by night','Old Town Walks','Sat 3 Oct, 7:00 PM','exp','System · not answered in 24 h','£62.00','LKR 24,400','Check released','Partner response'))}</div>
<div class="more3"><span>Showing 2 of 2</span></div></div>'''))
F.append('''<div class="fig-frame doc" id="m0" data-name="A8.7 · Notes · admin tables on phones: rows become cards" style="width:1440px">
<div class="k">Answer to Akila · 10 Dec</div><h1 style="font-size:40px">Admin tables on phones: each row becomes a card</h1>
<p class="lede">No sideways scrolling. On screens under 768px wide, the bookings table turns into a list of cards. Every column is still there, stacked in the order admin needs it.</p>
<div class="c2" style="margin-top:36px;gap:48px"><div><h2>What goes where</h2><ul class="ul2">
<li><b>Line 1:</b> traveller and reference on the left, amount paid with ≈ LKR on the right.</li>
<li><b>Line 2:</b> status, with who did it and how underneath. This is what admin scans for.</li>
<li><b>Line 3:</b> listing and partner. <b>Line 4:</b> trip date, payment state and any flag.</li>
<li>Text wraps instead of cutting off; long names take a second line (checked at 320px).</li>
<li>The whole card opens the booking page (A8.1).</li></ul></div>
<div><h2>Controls</h2><ul class="ul2">
<li>The status chips become one dropdown ("All bookings · 1,284") so nothing scrolls sideways.</li>
<li>Every other filter is in a bottom sheet, with the result count on its button.</li>
<li>Active filters show as chips that wrap onto a second line, with "Clear all".</li>
<li>Pages become "Show 10 more".</li>
<li>The same pattern works for the other admin tables: payouts, refunds, changes to review.</li>
<li>Uses the 10 Dec type scale (whole sizes only) and #D4431A for white text on orange.</li></ul></div></div></div>''')
CSSM='''<style>
.phone{height:auto!important;min-height:844px;background:#F7F5F2!important;position:relative;overflow:hidden}
.ah{display:flex;align-items:center;gap:8px;padding:8px 16px;background:#fff;border-bottom:1px solid var(--line)}.ah svg{height:20px;width:auto}.mb3{display:flex;flex-direction:column;gap:4px;width:20px;margin-right:4px}.mb3 i{height:2px;background:var(--ink);border-radius:2px}
.tag3{font-size:12px;font-weight:700;color:var(--mut);padding-left:8px;border-left:1px solid var(--line)}.sp4{flex:1}.ib{width:36px;height:36px;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center;position:relative}.ib em{position:absolute;top:7px;right:8px;width:8px;height:8px;border-radius:50%;background:#D4431A}
.pb{padding:16px}.t1{font-family:var(--h);font-size:28px;line-height:1.15;letter-spacing:-.01em}.lead2{font-size:14px;line-height:1.55;color:var(--body);margin-top:4px}.hot2{color:var(--bad)}
.ctl{display:flex;gap:8px;margin-top:16px}.dd{flex:1;min-height:44px;display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px 12px;border:1px solid var(--inp);border-radius:12px;background:#fff;font-size:14px;line-height:1.4;font-weight:700}
.fb{min-height:44px;display:flex;align-items:center;gap:6px;padding:8px 12px;border:1px solid var(--inp);border-radius:12px;background:#fff;font-size:14px;font-weight:700;white-space:nowrap}.fb.on{border:2px solid var(--ink)}
.srch2{display:flex;align-items:center;gap:8px;min-height:44px;margin-top:8px;padding:8px 12px;border:1px solid var(--inp);border-radius:12px;background:#fff;font-size:15px;line-height:1.4;color:var(--mut)}
.cards{display:flex;flex-direction:column;gap:8px;margin-top:12px}
.bc{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 16px;display:flex;flex-direction:column;gap:8px}
.r1{display:flex;justify-content:space-between;gap:12px;align-items:flex-start}.r1 b{display:block;font-size:15px;line-height:1.4}.r1 small{display:block;font-size:12px;line-height:1.55;color:var(--mut)}.am{text-align:right;white-space:nowrap}
.r2{display:flex;flex-direction:column;align-items:flex-start;gap:4px}.sp3{display:inline-block;font-size:12px;line-height:1;font-weight:700;padding:4px 8px;border-radius:999px}.s-wait{background:#EFF5FF;color:#1E4FA8}.s-ok{background:#E7F4EC;color:#1F6B3D}.s-neu{background:#F1EFEC;color:#44403C}.s-bad{background:#FDECEC;color:#B91C1C}.s-warn{background:#FEF3C7;color:#92400E}
.hw2{font-size:13px;line-height:1.55;color:var(--body)}
.r3,.r4{display:flex;justify-content:space-between;gap:12px;font-size:13px;line-height:1.55;color:var(--body)}.r3 span:first-child{font-weight:700;color:var(--ink)}.r3 span:last-child,.r4 span:last-child{text-align:right}.r4{padding-top:8px;border-top:1px solid var(--line)}
.fl2{display:inline-block;margin-left:4px;font-size:11px;line-height:1;font-weight:700;background:#FDF1EA;color:#C43D12;border-radius:4px;padding:4px 4px}
.more3{display:flex;flex-direction:column;align-items:center;gap:8px;margin:16px 0 24px;font-size:13px;color:var(--mut)}
.btn3{min-height:44px;display:inline-flex;align-items:center;justify-content:center;padding:8px 20px;border-radius:999px;border:1px solid var(--inp);background:#fff;font-size:14px;line-height:1.4;font-weight:700;color:var(--ink)}.btn3.pri{background:#D4431A;border-color:#D4431A;color:#fff;flex:1}.btn3.ghost{border-color:var(--line)}
.dim{position:absolute;inset:0;background:rgba(20,20,20,.45)}.sheet{position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:20px 20px 0 0;padding:8px 16px 16px;display:flex;flex-direction:column;gap:16px}
.grab{align-self:center;width:40px;height:4px;border-radius:4px;background:var(--inp)}.sh3{display:flex;justify-content:space-between;align-items:center}.sh3 b{font-size:20px;line-height:1.4}.lnk2{font-size:14px;font-weight:700;color:#C43D12;text-decoration:underline}
.fl3{display:block;font-size:13px;line-height:1.55;font-weight:700;color:var(--mut);margin-bottom:8px}.opts2{display:flex;flex-wrap:wrap;gap:8px}.opts2 span{min-height:36px;display:inline-flex;align-items:center;padding:4px 12px;border:1px solid var(--inp);border-radius:999px;font-size:14px;line-height:1.4}.opts2 span.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.sel3{min-height:44px;display:flex;align-items:center;justify-content:space-between;padding:8px 12px;border:1px solid var(--inp);border-radius:12px;font-size:15px;line-height:1.4}.fg2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.sbf{display:flex;gap:8px;padding-top:12px;border-top:1px solid var(--line)}
.chips3{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px;align-items:center}.chips3 span:not(.lnk2){min-height:32px;display:inline-flex;align-items:center;padding:4px 12px;border-radius:999px;background:#fff;border:1px solid var(--inp);font-size:13px;line-height:1.4;font-weight:700}
.ph320 .t1{font-size:28px}.ph320 .bc{padding:12px}
.ul2{margin-top:12px;padding-left:18px;font-size:15px;line-height:1.55;color:var(--body);display:flex;flex-direction:column;gap:10px}.ul2 b{color:var(--ink)}
</style>'''
ICONS='<svg width="0" height="0" style="position:absolute"><symbol id="chev" viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></symbol></svg>'
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Admin bookings on phones</title><!--V2CSS--><!--PCSS-->'+A['CSS']+CSSM+'</head><body><!--SPRITE-->'+ICONS+''.join(F)+'</body></html>'
open(os.path.join(D,'bmob.html'),'w').write(html);print('ok')
