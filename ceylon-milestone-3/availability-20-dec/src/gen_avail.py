# 20 Dec (Akila): one availability calendar per business profile. Block dates for everything or for chosen
# listings and vehicles; they open again by themselves. Partner side, same shell as the partner dashboard (gen_dash).
import os
D=os.path.dirname(os.path.abspath(__file__))
G=os.path.join(D,'..','..','partner-dashboard','gen_dash.py')  # shared partner shell
src=open(G).read()
NS={'__file__':G};exec(src.split('# ---------- assemble ----------')[0],NS)
frame,phone,pill,CSS,ICONS0=NS['frame'],NS['phone'],NS['pill'],NS['CSS'],src.split("ICONS='''")[1].split("'''")[0]
ON=' class="on"'
SIDE=[('today','Today',''),'Work',('cal','Bookings',''),('back','Refunds','2'),('chat','Messages','1'),'Your business',('compass','Listings',''),('clock','Availability',''),('wallet','Money',''),('user','Account','')]
def hd(on,time='10:20 AM'):
    h='<div class="side"><div class="lg2"><!--LOGO--><span>Partner</span></div>'
    for it in SIDE:
        if isinstance(it,str):h+=f'<div class="grp">{it}</div>';continue
        i,n,c=it;cl=ON if n==on else '';em=f'<em>{c}</em>' if c else ''
        h+=f'<a{cl}><svg class="i"><use href="#{i}"/></svg>{n}{em}</a>'
    h+='<div class="who4"><span class="me">AS</span><div><b>Arkam Sahdi Tours</b><small>Partner</small></div></div></div>'
    top=NS['hd']('x',time).split('<div class="mainc">',1)[1]
    return '<!--SHELL-->'+h+'<div class="mainc">'+top
tb=NS['tb']
# ---------------- data
DAYS=[('Mon',21),('Tue',22),('Wed',23),('Thu',24),('Fri',25),('Sat',26),('Sun',27),('Mon',28),('Tue',29),('Wed',30),('Thu',31),('Fri',1),('Sat',2),('Sun',3)]
ROWS=[('Experiences',[('Sigiriya sunrise climb','Up to 2 groups a day',{0:'1',1:'2 · full',2:'1',3:'1',4:'1',5:'2 · full',6:'1',8:'1',10:'2 · full',11:'1'}),
 ('Pidurangala sunset hike','1 group a day',{0:'1',2:'1',5:'1',9:'1',12:'1'}),
 ('Dambulla cave temple tour','Runs Tue to Sun',{1:'1',4:'1',5:'1',12:'1'},[0,7]),
 ('Minneriya elephant safari','1 jeep a day',{2:'1',5:'1',6:'1',11:'1',13:'1'})]),
 ('Transport · vehicles',[('Toyota KDH van · CAB-4521','Van with driver · 2 listings',{0:'1',1:'1',2:'1',10:'1',11:'1'}),
 ('Toyota Prius · CAB-7710','Airport transfers',{0:'2',2:'1',4:'1',7:'1',11:'2'})])]
def grid(blocks,hl=None):
    """blocks: list of (row_ids or 'all', start_idx, end_idx, label)."""
    head='<div class="avg-h"><div class="avg-c0"></div>'+''.join(f'<div class="avg-d{" we" if d in ("Sat","Sun") else ""}{" td" if i==0 else ""}"><small>{d}</small><b>{n}</b></div>' for i,(d,n) in enumerate(DAYS))+'</div>'
    body='';rid=0
    for g,rows in ROWS:
        body+=f'<div class="avg-g">{g}</div>'
        for r in rows:
            name,sub,bk=r[0],r[1],r[2];closed=r[3] if len(r)>3 else []
            cells=''
            for i in range(14):
                b=None
                for (who,s,e,lab) in blocks:
                    if (who=='all' or rid in who) and s<=i<=e:b=(s,e,lab)
                if b:
                    c='blk'+(' s' if i==b[0] else '')+(' e' if i==b[1] else '')
                    inner=f'<span class="bl">{b[2]}</span>' if i==b[0] else ''
                    if i in bk:inner+=f'<span class="bk keep" title="Booked before the block">{bk[i].split(" ")[0]}</span>'
                    cells+=f'<div class="avg-x {c}">{inner}</div>'
                elif i in closed:cells+='<div class="avg-x cl"><span>Closed</span></div>'
                elif i in bk:
                    full='full' in bk[i];cells+=f'<div class="avg-x"><span class="bk{" full" if full else ""}">{bk[i]}</span></div>'
                else:cells+='<div class="avg-x"></div>'
            body+=f'<div class="avg-r{" hl" if hl==rid else ""}"><div class="avg-c0"><b>{name}</b><small>{sub}</small></div>{cells}</div>';rid+=1
    return f'<div class="avg">{head}{body}</div>'
LEG='<div class="avleg"><span><i class="lg-bk"></i>Booked, with the number of bookings</span><span><i class="lg-full"></i>Full</span><span><i class="lg-blk"></i>Blocked by you</span><span><i class="lg-cl"></i>Not running that day</span><span><i class="lg-keep"></i>Booked before the block, still goes ahead</span></div>'
SERVICE=([4],8,9,'In for service')
HOLI=('all',3,6,'Family holiday')
def blockcard(t,dates,who,opens,reason,extra=''):
    return f'<div class="avb"><div><b>{t}</b><small>{dates} · {who}</small><small class="ok">{opens}</small>{extra}</div><div class="avb-a"><span class="link">Edit</span><span class="link">Remove</span></div></div>'
def page(blocks,cards,toast=''):
    return f'''<div class="px-p" style="padding-top:32px;padding-bottom:56px;position:relative">
<div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px"><div><h1>Availability</h1><p>One calendar for everything you offer. Block dates when you can't take bookings, and your listings open again by themselves when the block ends.</p></div><span class="btn p"><svg class="i s"><use href="#plus"/></svg>Block dates</span></div>
<div class="avbar"><div class="zfil" style="margin:0"><span class="zchip on">Everything 6</span><span class="zchip">Experiences 4</span><span class="zchip">Transport vehicles 2</span><span class="zchip">Stays <small>coming soon</small></span></div>
<div class="avnav"><span class="avseg"><span class="on">By listing</span><span>Month</span></span><span class="avarr">‹</span><b>21 Dec 2026 to 3 Jan 2027</b><span class="avarr">›</span><span class="btn sm">Today</span></div></div>
{grid(blocks)}{LEG}
<div class="avlist"><h2>Your blocks</h2>{cards}<p class="sub2">Travellers see blocked dates as unavailable. They never see your reason.</p></div>{toast}</div>'''
C_SERVICE=blockcard('In for service','Tue 29 to Wed 30 Dec','Toyota KDH van · CAB-4521 and its 2 listings','Bookable again Thu 31 Dec','')
C_HOLI=blockcard('Family holiday','Thu 24 to Sun 27 Dec','Everything: 4 experiences, 2 vehicles','Bookable again Mon 28 Dec','','<small class="wn">1 booking was already made for these dates and still goes ahead: Emma Walsh, Thu 24 Dec</small>')
P121=hd('Availability')+page([SERVICE],C_SERVICE)
TOAST='<div class="avtoast"><svg class="i s"><use href="#check"/></svg><span><b>Blocked Thu 24 to Sun 27 Dec for everything.</b> Bookings open again on Mon 28 Dec. You don\'t need to do anything.</span><span class="link">Undo</span></div>'
P123=hd('Availability')+page([SERVICE,HOLI],C_HOLI+C_SERVICE,TOAST)
# ---------------- block dates panel
def cal_mini(sel=(24,27),mark=()):
    out='<div class="avcal"><div class="avcal-h"><span class="avarr">‹</span><b>December 2026</b><span class="avarr">›</span></div><div class="avcal-g">'+''.join(f'<span class="dw">{x}</span>' for x in ['Mo','Tu','We','Th','Fr','Sa','Su'])
    out+='<span></span>'
    for d in range(1,32):
        cls=[]
        if d<20:cls.append('past')
        if sel[0]<=d<=sel[1]:cls.append('in')
        if d==sel[0]:cls.append('st')
        if d==sel[1]:cls.append('en')
        if d in (29,30):cls.append('ob')
        out+=f'<span class="{" ".join(cls)}">{d}</span>'
    return out+'</div></div>'
def opt(t,s,on):return f'<label class="avo{" on" if on else ""}"><i></i><span><b>{t}</b><small>{s}</small></span></label>'
def cbx(t,s,on=True):return f'<label class="avcb{" on" if on else ""}"><i>{"✓" if on else ""}</i><span><b>{t}</b><small>{s}</small></span></label>'
FORM=f'''<div class="avf">
<div class="avf-s"><h3>Dates</h3><div class="avr2"><div class="ki2"><small>From</small><b>Thu 24 Dec</b></div><div class="ki2"><small>To</small><b>Sun 27 Dec</b></div></div>{cal_mini()}
<div class="zfil" style="margin-top:10px"><span class="zchip">Today</span><span class="zchip">This weekend</span><span class="zchip">Next 7 days</span></div></div>
<div class="avf-s"><h3>What to block</h3>{opt('Everything','All 4 experiences and both vehicles',True)}{opt('Choose listings or vehicles','For example, one van in for service',False)}</div>
<div class="avf-s"><h3>Reason <small>Optional · only you see it</small></h3><div class="ki2"><b>Family holiday</b></div></div>
<div class="avnote ok"><svg class="i s"><use href="#check"/></svg><span><b>Opens again by itself on Mon 28 Dec.</b> Your listings stay live. Travellers just can't pick these dates. Nothing to switch back on.</span></div>
<div class="avnote wn"><svg class="i s"><use href="#info"/></svg><span><b>1 booking is already in these dates.</b> Emma Walsh · Sigiriya sunrise climb · Thu 24 Dec, 5:00 AM · 2 adults. Blocking doesn't cancel it, so it still goes ahead. If you can't run it, <span class="link">open the booking</span>.</span></div>
</div>'''
PANEL=f'<div class="avdim"></div><div class="avpanel"><div class="avp-h"><div><h2>Block dates</h2><p>New bookings stop for these dates.</p></div><span class="avx">×</span></div>{FORM}<div class="avp-f"><span class="btn">Cancel</span><span class="btn p">Block 4 days</span></div></div>'
P122=hd('Availability')+page([SERVICE],C_SERVICE)+PANEL
# ---------------- phones
def mhead():return '<div class="avm-h"><h1>Availability</h1><span class="btn p sm"><svg class="i s"><use href="#plus"/></svg>Block dates</span></div><p class="avm-p">One calendar for everything you offer. Blocked dates open again by themselves.</p>'
def mcal(blk=False):
    out='<div class="avm-cal"><div class="avcal-h"><span class="avarr">‹</span><b>December 2026</b><span class="avarr">›</span></div><div class="avcal-g">'+''.join(f'<span class="dw">{x}</span>' for x in ['Mo','Tu','We','Th','Fr','Sa','Su'])+'<span></span>'
    bk={21:2,22:3,23:3,24:1,25:2,26:4,27:2,28:1,29:1,30:1,31:3}
    for d in range(1,32):
        cls=[]
        if d<21:cls.append('past')
        if blk and 24<=d<=27:cls.append('blk')
        if d in (29,30):cls.append('part')
        if d==24:cls.append('sel')
        dots='<em>'+'•'*min(bk.get(d,0),3)+'</em>' if d in bk else ''
        out+=f'<span class="{" ".join(cls)}">{d}{dots}</span>'
    return out+'</div><div class="avleg sm"><span><i class="lg-dot">•</i>Bookings</span><span><i class="lg-blk"></i>Blocked</span><span><i class="lg-part"></i>Some listings blocked</span></div></div>'
def mday(blk):
    items=''
    if blk:items+='<div class="avm-i blk"><b>Blocked · Family holiday</b><small>Everything, until Sun 27 Dec · bookable again Mon 28 Dec</small></div>'
    items+=f'<div class="avm-i"><b>Emma Walsh · 2 adults</b><small>Sigiriya sunrise climb · 5:00 AM{" · booked before the block, still goes ahead" if blk else ""}</small></div>'
    if not blk:items+='<div class="avm-i"><b>Open for bookings</b><small>3 experiences and both vehicles</small></div>'
    return f'<div class="avm-day"><h3>Thu 24 Dec</h3>{items}</div>'
def mblocks(cards):return '<div class="avm-day"><h3>Your blocks</h3>'+cards+'</div>'
PH1=mhead()+'<div class="zfil avm-f"><span class="zchip on">Everything</span><span class="zchip">Experiences</span><span class="zchip">Vehicles</span></div>'+mcal()+mday(False)+mblocks(C_SERVICE)
PH3=mhead()+'<div class="zfil avm-f"><span class="zchip on">Everything</span><span class="zchip">Experiences</span><span class="zchip">Vehicles</span></div>'+mcal(True)+mday(True)+mblocks(C_HOLI+C_SERVICE)
MSHEET=f'<div class="scrim"></div><div class="msheet avm-sh"><div class="grab"></div><div class="avp-h"><div><h2>Block dates</h2><p>New bookings stop for these dates.</p></div><span class="avx">×</span></div>{FORM}<div class="avp-f"><span class="btn">Cancel</span><span class="btn p">Block 4 days</span></div></div>'
MTOAST='<div class="avtoast m"><svg class="i s"><use href="#check"/></svg><span><b>Blocked 24 to 27 Dec.</b> Bookable again Mon 28 Dec.</span><span class="link">Undo</span></div>'
def pbody(b):return f'<div class="avm">{b}</div>'
# ---------------- notes
NOTES='''<div class="fig-frame doc" id="v0" data-name="P12.0 · Notes · availability calendar">
<div class="k">Akila · 20 Dec</div><h1 style="font-size:40px">Availability: one calendar for everything a partner offers</h1>
<p class="lede">Partners block dates instead of pausing a listing and remembering to switch it back on. One calendar per business profile covers experiences now, and transport vehicles and stays when they open.</p>
<div class="c2" style="margin-top:32px;gap:48px"><div><h2>How it works</h2><ul class="nl">
<li><b>One calendar per business profile.</b> Every experience and every vehicle is a row. Stays add their rooms when they open. "Availability" sits under Your business, next to Listings.</li>
<li><b>Block dates.</b> Pick a date range, then Everything or chosen listings and vehicles, and an optional reason only the partner sees.</li>
<li><b>Opens again by itself.</b> The listing stays live. Travellers can't pick the blocked dates, and the day after the block ends it takes bookings again. Nothing to switch back on.</li>
<li><b>Bookings already made go ahead.</b> Blocking never cancels a booking. The panel lists any booking in the range, with a link to it if the partner needs to cancel through the normal rules.</li>
<li><b>Transport.</b> A vehicle booked on one listing is busy on every listing that uses it, so it can't be double-booked. Blocking a vehicle (for example, in for service) closes those dates on all its listings.</li>
<li><b>Goes live straight away.</b> Blocks don't need our team's review (the Transport brief lists blocked dates as instant).</li>
<li><b>Pause stays</b> for stopping a listing with no end date.</li></ul></div>
<div><h2>Screens</h2><ul class="nl"><li><b>P12.1</b> Calendar by listing and vehicle, two weeks, with a vehicle in for service.</li><li><b>P12.2</b> Block dates: dates, what to block, reason, when it opens again, and the booking already in those dates.</li><li><b>P12.3</b> After blocking: the block across every row, the booking that still goes ahead, and Undo.</li><li>Phone: month view with a day list, and the same panel as a sheet.</li></ul>
<h2 style="margin-top:28px">Questions for Akila</h2><ul class="nl"><li>Is there a longest block, for example 90 days?</li><li>Can partners block dates inside their booking cutoff, for example tomorrow?</li><li>Should our team see blocks (for example on the partner page) when a traveller asks why dates are closed?</li><li>For stays later: block per room, or per property?</li></ul></div></div></div>'''
F=[NOTES,frame('v1','P12.1 · Availability · calendar by listing and vehicle · desktop',hd('Availability')+page([SERVICE],C_SERVICE)),
 frame('v2','P12.2 · Availability · block dates · desktop',P122,extra=';position:relative'),
 frame('v3','P12.3 · Availability · blocked, opens again by itself · desktop',P123),
 phone('w1','P12.1 · Availability · calendar · phone',pbody(PH1)+tb('More')),
 phone('w2','P12.2 · Availability · block dates · phone',pbody(PH1)+tb('More')+MSHEET),
 phone('w3','P12.3 · Availability · blocked, opens again by itself · phone',pbody(PH3)+tb('More')+MTOAST)]
AVCSS='''<style>
.avbar{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-top:20px}
.avnav{display:flex;align-items:center;gap:12px;font-size:14px}.avnav b{color:var(--ink)}
.avseg{display:inline-flex;border:1px solid var(--line);border-radius:10px;overflow:hidden}.avseg span{padding:7px 12px;font-size:13px;font-weight:600;color:var(--mut)}.avseg .on{background:var(--ink);color:#fff}
.avarr{width:32px;height:32px;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center;font-size:16px;color:var(--ink);background:#fff}
.avg{margin-top:16px;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden}
.avg-h,.avg-r{display:grid;grid-template-columns:250px repeat(14,minmax(0,1fr))}
.avg-h{border-bottom:1px solid var(--line);background:var(--page)}.avg-d{text-align:center;padding:8px 0}.avg-d small{display:block;font-size:11px;color:var(--mut)}.avg-d b{font-size:15px;color:var(--ink)}.avg-d.we small,.avg-d.we b{color:var(--mut)}.avg-d.td b{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--ink);color:#fff}
.avg-g{padding:10px 16px 6px;font-size:12px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--mut);border-top:1px solid var(--line);background:var(--page)}
.avg-r{border-top:1px solid var(--line);min-height:60px}.avg-c0{padding:10px 16px;border-right:1px solid var(--line)}.avg-c0 b{display:block;font-size:14px;color:var(--ink);font-weight:600}.avg-c0 small{font-size:12px;color:var(--mut)}
.avg-x{position:relative;border-right:1px solid var(--line);display:flex;align-items:center;justify-content:center;padding:4px}.avg-x:last-child{border-right:0}
.avg-x .bk{display:inline-flex;align-items:center;justify-content:center;min-width:28px;height:26px;padding:0 6px;border-radius:8px;background:#EAF6EE;color:#1F6B44;font-size:12px;font-weight:700;white-space:nowrap}
.avg-x .bk.full{background:#1F6B44;color:#fff;font-size:11px}
.avg-x.cl{background:repeating-linear-gradient(135deg,#F3F1EE 0 6px,#ECE9E4 6px 7px)}.avg-x.cl span{font-size:10.5px;color:var(--mut)}
.avg-x.blk{background:#FDF1EA;border-right-color:#FDF1EA}.avg-x.blk.e{border-right-color:var(--line)}
.avg-x.blk:before{content:"";position:absolute;left:0;right:0;top:50%;height:4px;margin-top:-2px;background:#D4431A;opacity:.35}
.avg-x.blk.s:before{left:6px;border-radius:2px 0 0 2px}.avg-x.blk.e:before{right:6px}
.avg-x .bl{position:absolute;left:8px;top:6px;font-size:11px;font-weight:700;color:#9E300D;white-space:nowrap;z-index:2}
.avg-x .bk.keep{position:relative;z-index:2;background:#fff;color:#1F6B44;border:1.5px dashed #1F6B44}
.avleg{display:flex;flex-wrap:wrap;gap:8px 20px;margin-top:12px;font-size:12.5px;color:var(--mut)}.avleg span{display:inline-flex;align-items:center;gap:8px}
.avleg i{width:18px;height:12px;border-radius:4px;display:inline-block;flex:none;box-sizing:border-box}.avleg i.lg-bk{background:#EAF6EE;border:1px solid #1F6B44}.avleg i.lg-full{background:#1F6B44}.avleg i.lg-blk{background:#FDF1EA;border:1px solid #D4431A}.avleg i.lg-cl{background:repeating-linear-gradient(135deg,#F3F1EE 0 4px,#DDD8D1 4px 5px)}.avleg i.lg-keep{background:#fff;border:1.5px dashed #1F6B44}.avleg i.lg-part{background:linear-gradient(135deg,#FDF1EA 50%,#fff 50%);border:1px solid #D4431A}.avleg i.lg-dot{width:auto;height:auto;font-style:normal;color:#1F6B44;font-size:16px;line-height:1}
.avlist{margin-top:28px}.avlist h2{font-size:20px;margin-bottom:10px}.sub2{font-size:13px;color:var(--mut);margin-top:10px}
.avb{display:flex;justify-content:space-between;gap:16px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px}.avb+.avb{margin-top:10px}
.avb b{display:block;font-size:15px;color:var(--ink)}.avb small{display:block;font-size:13px;color:var(--mut);margin-top:2px}.avb small.ok{color:#1F6B44;font-weight:600}.avb small.wn{color:#6B4600}
.avb-a{display:flex;gap:16px;font-size:13.5px;align-items:flex-start}
.avtoast{position:absolute;left:50%;bottom:24px;width:720px;margin-left:-360px;display:flex;align-items:center;gap:12px;background:#1C1A17;color:#fff;border-radius:14px;padding:14px 18px;font-size:14px;box-shadow:0 20px 40px -16px rgba(0,0,0,.4)}.avtoast b{color:#fff}.avtoast .link{color:#FFB898;margin-left:auto;white-space:nowrap}.avtoast svg{flex:none;color:#7FD4A3}
.avtoast.m{left:12px;right:12px;width:auto;margin-left:0;bottom:90px;font-size:13px;padding:12px 14px}
.avdim{position:absolute;inset:0;background:rgba(28,26,23,.45);z-index:8}
.avpanel{position:absolute;top:0;right:0;bottom:0;width:480px;background:#fff;z-index:9;display:flex;flex-direction:column;box-shadow:-20px 0 40px -20px rgba(0,0,0,.3)}
.avp-h{display:flex;justify-content:space-between;align-items:flex-start;padding:24px 24px 12px}.avp-h h2{font-size:22px}.avp-h p{font-size:14px;color:var(--mut);margin-top:2px}.avx{width:36px;height:36px;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center;font-size:20px;color:var(--ink)}
.avf{padding:0 24px;flex:1}.avf-s{padding:14px 0;border-top:1px solid var(--line)}.avf-s h3{font-size:15px;color:var(--ink);margin-bottom:10px}.avf-s h3 small{font-weight:400;color:var(--mut);font-size:12.5px;margin-left:6px}
.avr2{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:10px}.ki2{border:1px solid var(--inp,#D9D2C8);border-radius:10px;padding:8px 12px}.ki2 small{display:block;font-size:11.5px;color:var(--mut)}.ki2 b{font-size:14.5px;font-weight:500;color:var(--ink)}
.avcal{border:1px solid var(--line);border-radius:12px;padding:10px}.avcal-h,.avm-cal .avcal-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px}.avcal-h b{font-size:14px;color:var(--ink)}
.avcal-g{display:grid;grid-template-columns:repeat(7,1fr);gap:2px 0;text-align:center;font-size:13px}.avcal-g span{height:32px;display:grid;place-items:center;color:var(--ink)}.avcal-g .dw{height:22px;font-size:11px;color:var(--mut)}
.avcal-g .past{color:#BDB6AD}.avcal-g .in{background:#FDF1EA}.avcal-g .st,.avcal-g .en{background:#D4431A;color:#fff;font-weight:700}.avcal-g .st{border-radius:10px 0 0 10px}.avcal-g .en{border-radius:0 10px 10px 0}.avcal-g .ob{text-decoration:line-through;color:var(--mut)}
.avo,.avcb{display:grid;grid-template-columns:20px 1fr;gap:10px;align-items:start;border:1px solid var(--line);border-radius:12px;padding:10px 12px}.avo+.avo{margin-top:8px}.avo.on{border-color:var(--ink);box-shadow:0 0 0 1px var(--ink)}
.avo i{width:18px;height:18px;border-radius:50%;border:2px solid var(--line);margin-top:2px}.avo.on i{border:6px solid var(--ink)}.avo b,.avcb b{display:block;font-size:14px;color:var(--ink)}.avo small,.avcb small{font-size:12.5px;color:var(--mut)}
.avnote{display:flex;gap:10px;align-items:flex-start;border-radius:12px;padding:12px 14px;font-size:13px;line-height:1.5;margin-top:12px}.avnote svg{flex:none;margin-top:2px}.avnote.ok{background:#EAF6EE;color:#1F6B44}.avnote.wn{background:#FFF4DB;color:#6B4600}.avnote b{color:inherit}
.avp-f{display:flex;justify-content:flex-end;gap:10px;padding:16px 24px;border-top:1px solid var(--line)}
.avm{flex:1;min-height:0;overflow:hidden;padding:8px 16px 16px}.avm-h{display:flex;justify-content:space-between;align-items:center;margin-top:8px}.avm-h h1{font-size:26px}.avm-p{font-size:14px;color:var(--mut);margin-top:4px}.avm-f{margin-top:12px;flex-wrap:nowrap;overflow:hidden}
.avm-cal{margin-top:12px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px}.avm-cal .avcal-g span{height:44px;flex-direction:column;gap:0;font-size:14px;border-radius:10px}.avm-cal .avcal-g em{font-style:normal;color:#1F6B44;font-size:10px;line-height:.6;letter-spacing:1px}
.avm-cal .avcal-g .blk{background:#FDF1EA;color:#9E300D}.avm-cal .avcal-g .part{background:linear-gradient(135deg,#FDF1EA 50%,#fff 50%)}.avm-cal .avcal-g .sel{box-shadow:inset 0 0 0 2px var(--ink);font-weight:700}.avleg.sm{font-size:11.5px;gap:6px 14px;margin-top:8px}
.avm-day{margin-top:16px}.avm-day h3{font-size:16px;color:var(--ink);margin-bottom:8px}.avm-i{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px}.avm-i+.avm-i{margin-top:8px}.avm-i b{display:block;font-size:14.5px;color:var(--ink)}.avm-i small{font-size:13px;color:var(--mut)}.avm-i.blk{background:#FDF1EA;border-color:#F6D9C9}.avm-i.blk b{color:#9E300D}
.avm-day .avb{flex-direction:column}.avm-day .avb-a{justify-content:flex-start}
.avm-sh{padding-bottom:20px;top:56px;max-height:none;overflow:hidden;display:flex;flex-direction:column}.avm-sh .avf{flex:1;min-height:0;overflow:hidden}.avm-sh .avp-f{flex:none;background:#fff}.avm-sh .avp-f .btn{flex:1;justify-content:center}.avm-sh .avp-h{padding:4px 0 10px}.avm-sh .avf{padding:0}.avm-sh .avp-f{padding:12px 0 0}
.nl{margin:0;padding-left:18px;font-size:14.5px;line-height:1.55;color:var(--body)}.nl li+li{margin-top:8px}.nl b{color:var(--ink)}
</style>'''
ICONS=ICONS0.replace('</svg>','<symbol id="clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></symbol></svg>') if 'id="clock"' not in ICONS0 else ICONS0
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Availability</title><!--V2CSS--><!--PCSS-->'+CSS+AVCSS+'</head><body><!--SPRITE-->'+ICONS+''.join(F)+'</body></html>'
open(os.path.join(D,'avail.html'),'w').write(html);print('ok',len(F))
