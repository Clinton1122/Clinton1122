# 23 Dec: completing the availability calendar (P12) before the break, as Akila asked.
# New states: month view (P12.4), choose listings or vehicles (P12.5), edit a block (P12.6), remove a block (P12.7),
# days it runs and bookings a day, with one-date changes (P12.8); phone versions; an updated notes board.
import os
D=os.path.dirname(os.path.abspath(__file__))
A={'__file__':os.path.join(D,'gen_avail.py')};exec(open(os.path.join(D,'gen_avail.py')).read(),A)
hd,frame,phone,tb,cal_mini,opt,pbody,mhead=[A[k] for k in 'hd frame phone tb cal_mini opt pbody mhead'.split()]
C_HOLI,C_SERVICE,CSS,AVCSS,ICONS=A['C_HOLI'],A['C_SERVICE'],A['CSS'],A['AVCSS'],A['ICONS']
I=lambda n,c='i s':f'<svg class="{c}"><use href="#{n}"/></svg>'
CHIPS='<div class="zfil" style="margin:0"><span class="zchip on">Everything 6</span><span class="zchip">Experiences 4</span><span class="zchip">Transport vehicles 2</span><span class="zchip">Stays <small>coming soon</small></span></div>'
def top(mode='list',rng='21 Dec 2026 to 3 Jan 2027'):
    seg=f'<span class="avseg"><span{" class=on" if mode=="list" else ""}>By listing</span><span{" class=on" if mode=="month" else ""}>Month</span></span>'
    return f'''<div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px"><div><h1>Availability</h1><p>One calendar for everything you offer. Block dates when you can't take bookings, and your listings open again by themselves when the block ends.</p></div><span class="btn p">{I("plus")}Block dates</span></div>
<div class="avbar">{CHIPS}<div class="avnav">{seg}<span class="avarr">‹</span><b>{rng}</b><span class="avarr">›</span><span class="btn sm">Today</span></div></div>'''
def pg(body,extra=''):return hd('Availability')+f'<div class="px-p" style="padding-top:32px;padding-bottom:56px;position:relative">{body}</div>{extra}'
LISTPAGE=lambda blocks,cards:A['page'](blocks,cards)

# ---------------- P12.4 month view
BK={1:3,2:2,3:4,4:2,5:3,6:2,7:1,8:3,9:2,10:4,11:3,12:5,13:2,14:1,15:3,16:2,17:4,18:3,19:5,20:2,21:2,22:3,23:3,24:1,25:0,26:0,27:0,28:1,29:1,30:1,31:3}
FULL={12,19,22}
def mcell(d,cur=True,sel=False):
    if not cur:return f'<div class="amc out"><b>{d}</b></div>'
    cls=['amc'];bars=''
    if d<21:cls.append('past')
    if d==21:cls.append('td')
    if sel:cls.append('sel')
    if 24<=d<=27:
        cls.append('blk');bars+=f'<span class="amb{" s" if d==24 else ""}{" e" if d==27 else ""}">{"Family holiday" if d==24 else ""}</span>'
    if d in (29,30):
        bars+=f'<span class="amb part{" s" if d==29 else ""}{" e" if d==30 else ""}">{"In for service" if d==29 else ""}</span>'
    n=BK.get(d,0)
    bk=f'<span class="amk{" full" if d in FULL else ""}">{n} booking{"s" if n!=1 else ""}{" · 1 full" if d in FULL else ""}</span>' if n else ''
    if 24<=d<=27 and d==24:bk='<span class="amk keep">1 booking goes ahead</span>'
    elif 25<=d<=27:bk=''
    return f'<div class="{" ".join(cls)}"><b>{d}</b>{bars}{bk}</div>'
def month(sel=24):
    h='<div class="amg"><div class="amh">'+''.join(f'<span>{x}</span>' for x in ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'])+'</div><div class="amd">'
    h+=mcell(30,False)
    for d in range(1,32):h+=mcell(d,sel=(d==sel))
    for d in (1,2,3):h+=mcell(d,False)
    return h+'</div></div>'
DAYP=f'''<div class="amp"><div class="amp-h"><div><small>Thursday</small><h3>24 December</h3></div><span class="avx">×</span></div>
<div class="avm-i blk"><b>Blocked · Family holiday</b><small>Everything, Thu 24 to Sun 27 Dec. Bookable again Mon 28 Dec.</small><div class="amp-a"><span class="link">Edit</span><span class="link">Remove</span></div></div>
<h4>Booked before the block</h4><div class="avm-i"><b>Emma Walsh · 2 adults</b><small>Sigiriya sunrise climb · 5:00 AM · still goes ahead</small><span class="link" style="font-size:13px;display:inline-block;margin-top:6px">Open booking</span></div>
<h4>After the block</h4><div class="avm-i"><b>Mon 28 Dec</b><small>Everything bookable again. 1 booking so far.</small></div>
<span class="btn" style="width:100%;justify-content:center;margin-top:14px">{I("plus")}Block more dates</span></div>'''
LEGM='<div class="avleg"><span><i class="lg-blk"></i>Blocked for everything</span><span><i class="lg-part"></i>Some listings or vehicles blocked</span><span><i class="lg-full"></i>A listing is full</span><span><i class="lg-cl"></i>Past</span></div>'
P124=pg(top('month','December 2026')+f'<div class="amw">{month()}{DAYP}</div>{LEGM}')

# ---------------- P12.5 choose listings or vehicles
def ck(t,s,on,sub=False):return f'<label class="avcb amc2{" on" if on else ""}{" sub" if sub else ""}"><i>{"✓" if on else ""}</i><span><b>{t}</b><small>{s}</small></span></label>'
def form5():
    return f'''<div class="avf">
<div class="avf-s"><h3>Dates</h3><div class="avr2" style="margin:0"><div class="ki2"><small>From</small><b>Tue 29 Dec</b></div><div class="ki2"><small>To</small><b>Wed 30 Dec</b></div></div></div>
<div class="avf-s"><h3>What to block</h3>{opt('Everything','All 4 experiences and both vehicles',False)}{opt('Choose listings or vehicles','For example, one van in for service',True)}
<div class="amsel"><div class="amsh"><b>Transport vehicles</b><span class="link">Select all</span></div>
{ck('Toyota KDH van · CAB-4521','Used by 2 listings: Airport transfers, Van and driver by the day',True)}
{ck('Toyota Prius · CAB-7710','Used by 1 listing: Colombo city transfers',False)}
<div class="amsh"><b>Experiences</b><span class="link">Select all</span></div>
{ck('Sigiriya sunrise climb','Up to 2 groups a day',False)}{ck('Pidurangala sunset hike','1 group a day',False)}{ck('Dambulla cave temple tour','Runs Tue to Sun',False)}{ck('Minneriya elephant safari','1 jeep a day',False)}</div>
<div class="avnote ok">{I("check")}<span><b>Blocking a vehicle closes it on every listing that uses it.</b> Your other listings stay bookable on these dates.</span></div></div>
<div class="avf-s"><h3>Reason <small>Optional · only you see it</small></h3><div class="ki2"><b>In for service</b></div></div>
<div class="avnote ok">{I("check")}<span><b>Opens again by itself on Thu 31 Dec.</b> No bookings in these dates for this van.</span></div></div>'''
def panel(title,sub,form,btns):return f'<div class="avdim"></div><div class="avpanel"><div class="avp-h"><div><h2>{title}</h2><p>{sub}</p></div><span class="avx">×</span></div>{form}<div class="avp-f">{btns}</div></div>'
P125=pg(top()+A['grid']([])+A['LEG']+'<div class="avlist"><h2>Your blocks</h2><p class="sub2">No blocks yet.</p></div>',panel('Block dates','New bookings stop for these dates.',form5(),'<span class="btn">Cancel</span><span class="btn p">Block 2 days for 1 vehicle</span>'))

# ---------------- P12.6 edit a block
def form6():
    return f'''<div class="avf">
<div class="avf-s"><h3>Dates</h3><div class="avr2"><div class="ki2"><small>From</small><b>Thu 24 Dec</b></div><div class="ki2 on2"><small>To</small><b>Sat 26 Dec</b></div></div>{cal_mini((24,26))}</div>
<div class="avf-s"><h3>What to block</h3>{opt('Everything','All 4 experiences and both vehicles',True)}{opt('Choose listings or vehicles','For example, one van in for service',False)}</div>
<div class="avf-s"><h3>Reason <small>Optional · only you see it</small></h3><div class="ki2"><b>Family holiday</b></div></div>
<div class="avnote ok">{I("check")}<span><b>Now opens again on Sun 27 Dec, a day earlier.</b> Sun 27 Dec becomes bookable as soon as you save.</span></div>
<div class="avnote wn">{I("info")}<span><b>1 booking is still in these dates.</b> Emma Walsh · Thu 24 Dec. It still goes ahead.</span></div></div>'''
P126=pg(top()+A['grid']([([4],8,9,'In for service'),('all',3,6,'Family holiday')])+A['LEG']+'<div class="avlist"><h2>Your blocks</h2>'+C_HOLI+C_SERVICE+'</div>',
        panel('Edit block','Family holiday · everything','<span class="amrm">'+form6()+'</span>','<span class="link amdel">Remove block</span><span style="flex:1"></span><span class="btn">Cancel</span><span class="btn p">Save changes</span>'))
# fix: grid labels for the two blocks
P126=P126
# ---------------- P12.7 remove a block (confirm)
DLG=f'''<div class="avdim"></div><div class="amdlg"><h2>Remove "Family holiday"?</h2><p>Thu 24 to Sun 27 Dec open for bookings again straight away, for all 4 experiences and both vehicles.</p>
<div class="avnote ok" style="margin-top:14px">{I("check")}<span>Emma Walsh's booking on Thu 24 Dec isn't affected.</span></div>
<div class="amdf"><span class="btn">Keep it</span><span class="btn bad">Remove block</span></div></div>'''
P127=pg(top()+A['grid']([([4],8,9,'In for service'),('all',3,6,'Family holiday')])+A['LEG']+'<div class="avlist"><h2>Your blocks</h2>'+C_HOLI+C_SERVICE+'</div>',DLG)

# ---------------- P12.8 days it runs and bookings a day
def wk(on):return '<div class="amwk">'+''.join(f'<span class="{"on" if d in on else ""}">{d}</span>' for d in ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'])+'</div>'
def form8():
    return f'''<div class="avf">
<div class="avf-s"><h3>Days it runs</h3>{wk(['Tue','Wed','Thu','Fri','Sat','Sun'])}<p class="sub2">Travellers can't pick the days it doesn't run. Shown as "Closed" on your calendar.</p></div>
<div class="avf-s"><h3>Bookings a day</h3><div class="amst"><div><b>Groups a day</b><small>Each private group books the whole tour</small></div><span class="step"><button>−</button><output>1</output><button>+</button></span></div></div>
<div class="avf-s"><h3>Change one date <small>Optional</small></h3>
<div class="amov"><div><b>Thu 31 Dec</b><small>2 groups this day, New Year's Eve</small></div><span class="link">Remove</span></div>
<span class="btn sm" style="margin-top:8px">{I("plus")}Change another date</span></div>
<div class="avnote ok">{I("check")}<span><b>Goes live as soon as you save.</b> Bookings already made aren't changed. Start times and the itinerary are edited in the listing, and those go to our team.</span></div></div>'''
P128=pg(top()+A['grid']([([4],8,9,'In for service')],hl=2)+A['LEG']+'<div class="avlist"><h2>Your blocks</h2>'+C_SERVICE+'</div>',
        panel('Dambulla cave temple tour','When it runs and how many bookings it takes','<span>'+form8()+'</span>','<span class="btn">Cancel</span><span class="btn p">Save</span>'))

# ---------------- phones
def msheet(title,sub,form,btns):return f'<div class="scrim"></div><div class="msheet avm-sh"><div class="grab"></div><div class="avp-h"><div><h2>{title}</h2><p>{sub}</p></div><span class="avx">×</span></div>{form}<div class="avp-f">{btns}</div></div>'
PH1=A['PH3']
W5=pbody(PH1)+tb('More')+msheet('Block dates','New bookings stop for these dates.',form5(),'<span class="btn">Cancel</span><span class="btn p">Block 2 days</span>')
W6=pbody(PH1)+tb('More')+msheet('Edit block','Family holiday · everything',form6().replace(cal_mini((24,26)),''),'<span class="btn">Cancel</span><span class="btn p">Save changes</span>').replace('<div class="avp-f">','<div class="amdel-m"><span class="link amdel">Remove block</span></div><div class="avp-f">')
W8=pbody(PH1)+tb('More')+msheet('Dambulla cave temple tour','When it runs and how many it takes',form8(),'<span class="btn">Cancel</span><span class="btn p">Save</span>')

NOTES='''<div class="fig-frame doc" id="v0" data-name="P12.0 · Notes · availability calendar">
<div class="k">Akila · 20 and 23 Dec</div><h1 style="font-size:40px">Availability: one calendar for everything a partner offers</h1>
<p class="lede">Partners block dates instead of pausing a listing and remembering to switch it back on. One calendar per business profile covers experiences and transport vehicles now, and stays when they open.</p>
<div class="c2" style="margin-top:32px;gap:48px"><div><h2>How it works</h2><ul class="nl">
<li><b>One calendar per business profile.</b> Every experience and every vehicle is a row. "Availability" sits under Your business, next to Listings.</li>
<li><b>Two views.</b> By listing (two weeks, a row each) and Month (every day, with a day panel).</li>
<li><b>Block dates</b> for everything, or for chosen listings and vehicles, with an optional reason only the partner sees.</li>
<li><b>Opens again by itself.</b> The listing stays live; travellers can't pick blocked dates, and they open again the day after the block ends.</li>
<li><b>Bookings already made go ahead.</b> Blocking, editing or removing a block never cancels a booking.</li>
<li><b>Edit or remove a block</b> at any time. Removing reopens the dates straight away.</li>
<li><b>Days it runs and bookings a day</b> are set from the calendar, with a change for one date. They go live straight away; start times and the itinerary stay in the listing and go to our team.</li>
<li><b>Transport.</b> Blocking a vehicle closes it on every listing that uses it, so it can't be double-booked.</li>
<li><b>Travellers</b> see blocked and closed dates crossed out in the date picker, the same as sold-out dates today. They never see the reason.</li></ul></div>
<div><h2>Screens</h2><ul class="nl"><li><b>P12.1</b> By listing, two weeks. <b>P12.2</b> Block dates. <b>P12.3</b> Blocked, opens again by itself.</li>
<li><b>P12.4</b> Month view with the day panel.</li><li><b>P12.5</b> Block chosen listings or vehicles.</li><li><b>P12.6</b> Edit a block. <b>P12.7</b> Remove a block.</li><li><b>P12.8</b> Days it runs, bookings a day, change one date.</li><li>Phone: month view, day list, and the same panels as sheets.</li></ul>
<h2 style="margin-top:28px">Questions for Akila</h2><ul class="nl"><li>Is there a longest block, for example 90 days?</li><li>Can partners block dates inside their booking cutoff, for example tomorrow?</li><li>For stays later: block per room, or per property?</li></ul></div></div></div>'''
F=[NOTES,frame('v4','P12.4 · Availability · month view, day panel · desktop',P124),
 frame('v5','P12.5 · Availability · block chosen listings or vehicles · desktop',P125,extra=';position:relative;min-height:1180px'),
 frame('v6','P12.6 · Availability · edit a block · desktop',P126,extra=';position:relative'),
 frame('v7','P12.7 · Availability · remove a block · desktop',P127,extra=';position:relative'),
 frame('v8','P12.8 · Availability · days it runs and bookings a day · desktop',P128,extra=';position:relative'),
 phone('w5','P12.5 · Availability · block chosen listings or vehicles · phone',W5),
 phone('w6','P12.6 · Availability · edit a block · phone',W6),
 phone('w8','P12.8 · Availability · days it runs and bookings a day · phone',W8)]
AM='''<style>
.amw{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:20px;margin-top:16px;align-items:start}
.amg{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden}.amh{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));background:var(--page);border-bottom:1px solid var(--line)}.amh span{padding:8px 10px;font-size:12px;font-weight:700;color:var(--mut)}
.amd{display:grid;grid-template-columns:repeat(7,minmax(0,1fr))}.amc{min-height:104px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);padding:8px 0 6px;display:flex;flex-direction:column;gap:6px;position:relative}.amc:nth-child(7n){border-right:0}
.amc b{font-size:14px;color:var(--ink);padding:0 10px}.amc.out b,.amc.past b{color:#BDB6AD}.amc.td b{display:inline-grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--ink);color:#fff;margin-left:6px;padding:0}
.amc.blk{background:#FDF1EA}.amc.sel{box-shadow:inset 0 0 0 2px var(--ink)}
.amb{display:block;height:22px;margin:0 -1px;background:#F6CDB6;color:#9E300D;font-size:11.5px;font-weight:700;line-height:22px;white-space:nowrap;overflow:visible;padding-left:10px;position:relative;z-index:1}.amb.s{margin-left:6px;border-radius:6px 0 0 6px}.amb.e{margin-right:6px;border-radius:0 6px 6px 0}
.amb.part{background:repeating-linear-gradient(135deg,#FBE3D6 0 6px,#F6CDB6 6px 8px)}
.amk{font-size:12px;color:#1F6B44;font-weight:600;padding:0 10px}.amk.full{color:#1F6B44}.amk.keep{color:#1F6B44;font-weight:700}.amc.past .amk{color:var(--mut);font-weight:500}.amc.past{background:#FBFAF8}
.amp{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px}.amp-h{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:12px}.amp-h small{font-size:12.5px;color:var(--mut)}.amp-h h3{font-size:20px;color:var(--ink)}
.amp h4{font-size:12px;font-weight:800;color:var(--mut);letter-spacing:.04em;text-transform:uppercase;margin:16px 0 8px}.amp .avm-i+.avm-i{margin-top:8px}.amp-a{display:flex;gap:14px;margin-top:8px;font-size:13.5px}
.amsel{margin-top:10px;border:1px solid var(--line);border-radius:12px;padding:6px 10px 10px}.amsh{display:flex;justify-content:space-between;align-items:center;padding:8px 2px 6px;font-size:12.5px}.amsh b{font-weight:800;color:var(--mut);letter-spacing:.03em;text-transform:uppercase;font-size:11.5px}
.avcb.amc2{border:0;padding:8px 2px;border-radius:0;border-top:1px solid var(--line)}.avcb.amc2 i{width:18px;height:18px;border-radius:5px;border:2px solid var(--inp);display:grid;place-items:center;font-style:normal;font-size:11px;color:#fff;margin-top:2px}.avcb.amc2.on i{background:var(--ink);border-color:var(--ink)}
.ki2.on2{border-color:var(--ink);box-shadow:0 0 0 1px var(--ink)}
.amdel{color:var(--bad)!important;align-self:center;font-size:14px}.avp-f .amdel{margin-right:auto}
.amdlg{position:absolute;left:50%;top:260px;width:480px;margin-left:-240px;background:#fff;border-radius:20px;padding:24px;z-index:9;box-shadow:0 30px 60px -20px rgba(0,0,0,.35)}.amdlg h2{font-size:22px}.amdlg p{font-size:14.5px;color:var(--body);margin-top:6px;line-height:1.5}.amdf{display:flex;justify-content:flex-end;gap:10px;margin-top:18px}
.amwk{display:flex;gap:6px}.amwk span{flex:1;text-align:center;height:40px;line-height:40px;border:1px solid var(--inp);border-radius:10px;font-size:13px;font-weight:700;color:var(--mut)}.amwk span.on{background:var(--ink);border-color:var(--ink);color:#fff}
.amst{display:flex;justify-content:space-between;align-items:center;gap:12px}.amst b{display:block;font-size:14px;color:var(--ink)}.amst small{font-size:12.5px;color:var(--mut)}
.step{display:inline-flex;align-items:center;gap:10px}.step button{width:34px;height:34px;border-radius:50%;border:1px solid var(--inp);background:#fff;font-size:18px;color:var(--ink)}.step output{min-width:20px;text-align:center;font-weight:700;font-size:15px;color:var(--ink)}
.amov{display:flex;justify-content:space-between;align-items:center;border:1px solid var(--line);border-radius:12px;padding:10px 12px}.amov b{display:block;font-size:14px;color:var(--ink)}.amov small{font-size:12.5px;color:var(--mut)}
.avg-r.hl{background:#FFF8E6}
.amdel-m{padding:10px 0 0;text-align:center}
.avm-sh .amsel{max-height:none}
</style>'''
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Availability states</title><!--V2CSS--><!--PCSS-->'+CSS+AVCSS+AM+'</head><body><!--SPRITE-->'+ICONS+''.join(F)+'</body></html>'
open(os.path.join(D,'avail2.html'),'w').write(html);print('ok',len(F))
