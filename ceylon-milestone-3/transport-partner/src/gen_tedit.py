# P15 · Editing an approved transport listing (Akila's My Transport brief): instant, needs review and locked
# sections, one pending change at a time, changes requested, paused with a resume date, saved and failed saves.
import os
D=os.path.dirname(os.path.abspath(__file__))
def ns(f):
    n={'__file__':os.path.join(D,f)};exec(open(os.path.join(D,f)).read(),n);return n
TR=ns('gen_trp.py')
hd,frame,phone,pill,veh,I,tb=TR['hd'],TR['frame'],TR['phone'],TR['pill'],TR['veh'],TR['I'],TR['tb']
def tag(k):c,t={'live':('grn','Goes live instantly'),'rev':('amb','Needs review'),'lock':('red','Locked after approval')}[k];return f'<span class="mt-tag {c}">{t}</span>'
def row(lab,val,act='Edit',cls=''):
    a=f'<span class="link">{act}</span>' if act else ''
    return f'<div class="ed-r {cls}"><span>{lab}</span><b>{val}</b>{a}</div>'
def grp(k,title,sub,rows,foot=''):
    return f'<div class="ed-g ed-{k}"><div class="ed-gh"><div><h2>{title}</h2><p>{sub}</p></div></div>{rows}{foot}</div>'
TOP=lambda chips,side='':f'''<div class="ed-top"><span class="link ed-bk">{I("arrow")} Listings</span>
<div class="ed-h">{veh("car","b",True)}<div><div class="mt-pl">{chips}</div><h1>Toyota Aqua hybrid, automatic</h1><small>TR-1038 · Self-drive rental · Toyota Aqua 2021 · CAB-4512 · <b>4.9</b> · 18 reviews · 3 upcoming bookings</small></div>
<div class="ed-ha"><span class="btn">Open live listing</span><span class="btn">Pause</span></div></div></div>'''
def inst(price='38.00',editing=False):
    pr=(f'<div class="ed-r ed-edit"><span>Price per day</span><div class="ed-ip"><div class="mt-in">US$ <b style="margin-left:6px">42.00</b></div><small>Travellers pay US$46.20 · you receive US$37.80</small></div><span class="ed-btns"><span class="btn sm">Cancel</span><span class="btn p sm">Save</span></span></div>' if editing
        else row('Price per day',f'US${price}'))
    return grp('live','Goes live instantly','Saved straight away. New bookings use the new value; bookings already made keep their terms.',
     pr+row('Shortest rental','2 days')+row('Extras','Child seat US$5.00 a day · Extra driver US$10.00 · Late airport delivery US$15.00')+row('Security deposit','US$200 · card block or cash at pick-up')+
     row('Booking confirmation','Instant')+row('Advance notice','24 hours')+row('Blocked dates','None set','Open Availability')+row('Pause and resume','Live','Pause'))
def review(changed=()):
    def r(k,lab,val):
        return row(lab,val,cls='chg' if k in changed else '') if k not in changed else f'<div class="ed-r chg"><span>{lab}</span><b>{val}</b><span class="ed-new">Changed</span></div>'
    return grp('rev','Needs review','Your changes are collected into one request and checked by our team. The live listing stays up meanwhile.',
     r('t','Title','Toyota Aqua hybrid, automatic' if 't' not in changed else 'Toyota Aqua hybrid, automatic, airport pick-up')+r('o','Overview','A 2021 Toyota Aqua hybrid, automatic, kept in top condition…')+
     r('p','Photos','6 photos' if 'p' not in changed else '8 photos, 2 new')+r('i','Included in the price','Basic insurance · roadside help 24/7 · unlimited km · phone holder')+r('w','Insurance wording','Third-party cover. Damage to the car above US$300 is paid by the driver.')+
     r('c','Cancellation policy','Moderate · full refund up to 72 hours before pick-up')+r('l','Pick-up and return','Colombo airport arrivals · Our office, Negombo')+r('v','Vehicles and drivers','Toyota Aqua 2021 · CAB-4512, checked'))
def locked():
    return grp('lock','Locked after approval','These shape the bookings already made, so they can\'t change on a live listing.',
     row('Transport type','Self-drive rental',None,'lk')+row('Pricing model','Per day (24 hours from pick-up)',None,'lk')+row('Vehicle make and model','Toyota Aqua',None,'lk')+row('Plate','CAB-4512 · checked by us',None,'lk'),
     f'<div class="ed-lf">{I("lock")}<span>Need a different type, model or pricing? Start a copy and send it for review. This one stays live until you archive it.</span><span class="btn">Duplicate as new listing</span></div>')
def side(box='',pend='None',lst='Live'):
    return f'''<div class="ed-side">{box}<div class="zbox"><h3>Status</h3><div class="zbox kv-l"></div>{"".join(f"<div class=kv><span>{a}</span><b>{b}</b></div>" for a,b in [("Listing",lst),("Pending changes",pend),("Upcoming bookings","3"),("Last approved","Fri 11 Dec")])}</div>
<div class="zbox"><h3>How editing works</h3><p><b class="ed-dot g"></b>Prices, extras and dates go live when you save.</p><p><b class="ed-dot a"></b>Words, photos and policies wait for our team. Only one request at a time.</p><p><b class="ed-dot r"></b>Type, pricing model and the vehicle can't change. Duplicate it instead.</p></div></div>'''''
PEND=lambda withdraw=True:f'''<div class="ed-pend"><div class="ed-ph">{I("clock")}<div><b>Changes with our team since Mon 21 Dec</b><small>Usually checked within 1 to 2 working days. Travellers still see the live version.</small></div>{'<span class="btn">Withdraw changes</span>' if withdraw else ''}</div>
<div class="ed-cmp"><div class="ed-ch"><span></span><span>Live now</span><span>Proposed</span></div>
<div class="ed-cr"><span>Title</span><div>Toyota Aqua hybrid, automatic</div><div class="pr">Toyota Aqua hybrid, automatic, <ins>airport pick-up</ins></div></div>
<div class="ed-cr"><span>Photos</span><div><div class="ed-th">{"".join(veh("car","b",True) for _ in range(3))}<em>6</em></div></div><div class="pr"><div class="ed-th">{"".join(veh("car","b",True) for _ in range(3))}<em class="nw">8 · 2 new</em></div></div></div></div></div>'''
REQ=f'''<div class="ed-pend bad"><div class="ed-ph">{I("alert")}<div><b>Our team sent your changes back · Tue 22 Dec</b><small>The live listing is untouched. Fix the change and send it again, or discard it.</small></div></div>
<div class="ed-note"><b>Priya, partner team</b><p>"Photo 7 shows a different car with a visible plate (CAB-9921). Please use photos of CAB-4512 only, and hide the plate."</p></div>
<div class="ed-cmp"><div class="ed-ch"><span></span><span>Live now</span><span>Proposed</span></div><div class="ed-cr"><span>Photos</span><div>6 photos</div><div class="pr bad">8 photos · <b>photo 7 needs a change</b></div></div><div class="ed-cr"><span>Title</span><div>Toyota Aqua hybrid, automatic</div><div class="pr">Approved, waiting with the photos</div></div></div>
<div class="ed-pa"><span class="btn">Discard changes</span><span class="btn p">Fix photo 7</span></div></div>'''
BAR=f'<div class="ed-bar"><span><b>2 changes ready to send:</b> title, photos</span><span class="link">Discard</span><span class="btn p">Submit changes for review</span></div>'
def page(chips,body,box='',extra='',pend='None'):
    return hd('Listings')+f'<div class="px-p" style="padding-top:24px;padding-bottom:64px;position:relative">{TOP(chips)}<div class="ed-w"><div class="ed-m">{body}</div>{side(box,pend,'Paused' if 'Paused' in chips else 'Live')}</div>{extra}</div>'
LIVE=pill('Live','ok');TEAM=pill('Changes with our team','info');BACK=pill('Changes need fixing','bad');PAUSED=pill('Paused by you','neu')
TOAST=lambda t,bad=False:f'<div class="avtoast{" bad" if bad else ""}">{I("alert" if bad else "check")}<span>{t}</span>{"<span class=link>Try again</span>" if bad else "<span class=link>Undo</span>"}</div>'
P1=page(LIVE,inst()+review()+locked())
P2=page(LIVE,inst(editing=True)+review()+locked())
P3=page(LIVE,inst('42.00')+review()+locked(),extra=TOAST('<b>Live now.</b> New bookings pay from US$46.20 a day. The 3 bookings already made keep their original terms.'))
P4=page(LIVE,inst()+review(('t','p'))+locked(),extra=BAR)
P5=page(LIVE+TEAM,PEND()+inst()+review()+locked(),pend='1, with our team')
P6=page(LIVE+BACK,REQ+inst()+review()+locked(),pend='1, sent back')
PAUSE_PANEL=f'''<div class="avdim"></div><div class="avpanel"><div class="avp-h"><div><h2>Pause this listing</h2><p>New bookings stop. Travellers can't find it in search.</p></div><span class="avx">×</span></div><div class="avf">
<div class="avf-s"><h3>Open again on <small>Optional</small></h3><div class="ki2"><small>Date</small><b>Mon 4 Jan 2027</b></div><p class="sub2">It opens again by itself on this date. Leave it empty to pause until you resume it.</p></div>
<div class="avf-s"><h3>Reason <small>Optional · only you see it</small></h3><div class="ki2"><b>Car in for a major service</b></div></div>
<div class="avnote wn">{I("info")}<span><b>3 bookings are already made</b> (Wed 23 Dec, Sat 26 Dec, Tue 29 Dec). Pausing doesn't cancel them, so they still go ahead.</span></div>
<div class="avnote ok">{I("check")}<span>Only want to stop a few dates? <b>Block dates in Availability</b> instead. The listing stays in search.</span></div></div>
<div class="avp-f"><span class="btn">Cancel</span><span class="btn p">Pause until Mon 4 Jan</span></div></div>'''
P7=page(LIVE,inst()+review()+locked(),extra=PAUSE_PANEL)
PB=f'<div class="ed-pend neu"><div class="ed-ph">{I("clock")}<div><b>Paused until Mon 4 Jan. It opens again by itself.</b><small>Travellers can\'t book it meanwhile. The 3 bookings already made still go ahead.</small></div><span class="btn">Change date</span><span class="btn p">Resume now</span></div></div>'
P8=page(PAUSED,PB+inst().replace(row('Pause and resume','Live','Pause'),row('Pause and resume','Paused until Mon 4 Jan','Resume now'))+review()+locked()).replace('<span class="btn">Pause</span>','<span class="btn">Resume</span>')
APPR=f'<div class="ed-pend ok"><div class="ed-ph">{I("check")}<div><b>Your changes are live · Wed 23 Dec</b><small>New title and 8 photos. 3 upcoming bookings keep the terms they were made under; new bookings get the new version.</small></div><span class="avx">×</span></div></div>'
P9=page(LIVE,APPR+inst()+review()+locked())
P10=page(LIVE,inst(editing=True)+review()+locked(),extra=TOAST('<b>Couldn\'t save the price.</b> Check your connection and try again. Nothing has changed on your listing.',True))
# phones
def mtop(chips):return f'''<div class="pgh"><svg class="i bkk"><use href="#arrow"/></svg>Edit listing</div><div class="avm ed-mb"><div class="mt-pl">{chips}</div><h1 class="ed-mh">Toyota Aqua hybrid, automatic</h1><small class="ed-ms">TR-1038 · Self-drive · CAB-4512</small>'''
def mg(k,title,rows):return f'<div class="ed-g ed-{k} m"><div class="ed-gh"><h2>{title}</h2></div>{rows}</div>'
MI=mg('live','Goes live instantly',row('Price per day','US$38.00')+row('Extras','3 extras')+row('Deposit','US$200')+row('Confirmation','Instant'))
MR=mg('rev','Needs review',row('Title','Toyota Aqua hybrid, automatic')+row('Photos','6 photos')+row('Cancellation','Moderate, 72 hours'))
ML=mg('lock','Locked after approval',row('Type','Self-drive rental',None,'lk')+row('Vehicle','Toyota Aqua · CAB-4512',None,'lk'))
Q1=mtop(LIVE)+MI+MR+ML+'</div>'+tb('More')
Q2=mtop(LIVE+TEAM)+PEND(False).replace('class="ed-pend"','class="ed-pend m"')+MI+'</div>'+'<div class="mt-sticky"><span class="btn" style="flex:1">Withdraw changes</span></div>'
Q3=mtop(LIVE+BACK)+REQ.replace('class="ed-pend bad"','class="ed-pend bad m"')+'</div>'
Q4=mtop(LIVE)+MI+MR+'</div>'+tb('More')+'<div class="avtoast m">'+I('check')+'<span><b>Live now.</b> New bookings pay from US$46.20. Existing bookings keep their terms.</span></div>'
MPS=f'<div class="scrim"></div><div class="msheet mt-msh"><div class="grab"></div><div class="avp-h"><div><h2>Pause this listing</h2><p>New bookings stop until you resume it.</p></div><span class="avx">×</span></div><div class="mt-f"><label>Open again on <span class="mt-tag grn">Optional</span></label><div class="mt-in">Mon 4 Jan 2027</div></div><div class="avnote wn">{I("info")}<span>3 bookings already made still go ahead.</span></div><div class="avp-f"><span class="btn">Cancel</span><span class="btn p">Pause</span></div></div>'
Q5=mtop(LIVE)+MI+MR+'</div>'+tb('More')+MPS
NOTES='''<div class="fig-frame doc" id="e0" data-name="P15.0 · Notes · editing an approved transport listing">
<div class="k">Akila · My Transport brief</div><h1 style="font-size:40px">Editing an approved listing</h1>
<p class="lede">An approved listing opens on an edit page, not back in the 4-step form. Editing never takes it off the site: prices and dates go live at once, content waits for our team while the current version stays up, and a few things are locked.</p>
<div class="c2" style="margin-top:32px;gap:48px"><div><h2>How it works</h2><ul class="nl">
<li><b>Three kinds of section</b>, each tagged the same way as the add flow: Goes live instantly, Needs review, Locked after approval.</li>
<li><b>Instant changes</b> save in place with a confirmation that says what new bookings pay and that bookings already made keep their terms.</li>
<li><b>Review changes</b> collect into one request with "Submit changes for review". Only one request at a time; while it waits, Live and Proposed show side by side, with Withdraw changes.</li>
<li><b>Sent back</b>: the box turns red with the reviewer's note and Discard changes. The live listing is untouched.</li>
<li><b>Locked</b>: type, pricing model, the self-drive vehicle's make and model, verified plates. A one-line reason and Duplicate as new listing.</li>
<li><b>Pause</b> takes an optional date to open again by itself; bookings already made still go ahead. Blocking a few dates points to Availability.</li>
<li><b>Status and pending changes are separate</b>, so a listing can be Live with "Changes with our team".</li></ul></div>
<div><h2>Screens</h2><ul class="nl"><li><b>P15.1</b> Nothing pending. <b>P15.2</b> Editing the price. <b>P15.3</b> Saved, live now.</li><li><b>P15.4</b> Review changes ready to send. <b>P15.5</b> Changes with our team, Live and Proposed.</li><li><b>P15.6</b> Changes sent back, reviewer's note.</li><li><b>P15.7</b> Pause with a date. <b>P15.8</b> Paused.</li><li><b>P15.9</b> Changes approved, bookings keep their terms. <b>P15.10</b> Save failed.</li><li>Phone: the edit page, pending, sent back, saved, and the pause sheet.</li></ul>
<h2 style="margin-top:28px">Rejected first submissions</h2><p class="nl" style="padding:0">A listing that was never approved shows as Not approved on Listings (P13.1) and opens back in the form (P14) to fix and resubmit, not on this page.</p></div></div></div>'''
F=[NOTES,frame('e1','P15.1 · Edit listing · nothing pending · desktop',P1),frame('e2','P15.2 · Edit listing · changing the price · desktop',P2),
 frame('e3','P15.3 · Edit listing · instant change saved, live now · desktop',P3,extra=';position:relative'),frame('e4','P15.4 · Edit listing · review changes ready to send · desktop',P4,extra=';position:relative'),
 frame('e5','P15.5 · Edit listing · changes with our team, live and proposed · desktop',P5),frame('e6','P15.6 · Edit listing · changes sent back, reviewer note · desktop',P6),
 frame('e7','P15.7 · Edit listing · pause until a date · desktop',P7,extra=';position:relative'),frame('e8','P15.8 · Edit listing · paused, opens again by itself · desktop',P8),
 frame('e9','P15.9 · Edit listing · changes approved, bookings keep their terms · desktop',P9),frame('e10','P15.10 · Edit listing · save failed · desktop',P10,extra=';position:relative'),
 phone('f1','P15.1 · Edit listing · phone',Q1),phone('f5','P15.5 · Edit listing · changes with our team · phone',Q2),phone('f6','P15.6 · Edit listing · changes sent back · phone',Q3),
 phone('f3','P15.3 · Edit listing · saved, live now · phone',Q4),phone('f7','P15.7 · Edit listing · pause sheet · phone',Q5)]
CSS='''<style>
.ed-top{margin-bottom:20px}.ed-bk{display:inline-flex;align-items:center;gap:6px;font-size:14px;text-decoration:none}.ed-bk svg{transform:rotate(180deg)}
.ed-h{display:flex;align-items:center;gap:16px;margin-top:14px}.ed-h .mt-ph.sm{width:96px;height:72px;border-radius:14px}.ed-h>div:nth-child(2){flex:1}.ed-h h1{font-family:var(--h);font-size:32px;margin-top:6px}.ed-h small{display:block;font-size:13.5px;color:var(--mut);margin-top:4px}.ed-ha{display:flex;gap:10px}
.ed-w{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:24px;align-items:start}
.ed-g{background:#fff;border:1px solid var(--line);border-radius:20px;padding:18px 22px 8px;margin-bottom:16px;border-left-width:4px}.ed-live{border-left-color:#1F6B44}.ed-rev{border-left-color:#D9A021}.ed-lock{border-left-color:#C8321F}
.ed-gh{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;margin-bottom:6px}.ed-gh h2{font-size:18px}.ed-gh p{font-size:13.5px;color:var(--mut);margin-top:2px}
.ed-r{display:grid;grid-template-columns:200px 1fr auto;gap:16px;align-items:center;padding:12px 0;border-top:1px solid var(--line);font-size:14px}.ed-r>span:first-child{color:var(--mut);font-weight:600}.ed-r b{font-weight:600;color:var(--ink)}
.ed-r.lk b{color:var(--body)}.ed-r.chg{background:#FFF8E6;margin:0 -22px;padding:12px 22px}.ed-new{font-size:12px;font-weight:800;color:#7A5200;background:#FFF0C7;border-radius:6px;padding:3px 8px}
.ed-edit{background:var(--tint);margin:0 -22px;padding:14px 22px;align-items:start}.ed-ip .mt-in{width:220px}.ed-ip small{display:block;font-size:12.5px;color:var(--body);margin-top:6px}.ed-btns{display:flex;gap:8px}.btn.sm{height:36px;padding:0 14px;font-size:13.5px}
.ed-lf{display:flex;align-items:center;gap:12px;margin:8px -22px 0;padding:14px 22px;border-top:1px solid var(--line);background:#FAFAF9;border-radius:0 0 18px 18px;font-size:13.5px;color:var(--body)}.ed-lf span:nth-child(2){flex:1}
.ed-side{display:flex;flex-direction:column;gap:16px}.ed-side .zbox p{display:flex;gap:10px;align-items:flex-start}.ed-dot{width:10px;height:10px;border-radius:50%;flex:none;margin-top:5px}.ed-dot.g{background:#1F6B44}.ed-dot.a{background:#D9A021}.ed-dot.r{background:#C8321F}.kv-l{display:none}
.ed-pend{background:var(--info-bg);border:1px solid #C9D8EE;border-radius:20px;padding:16px 20px;margin-bottom:16px}.ed-pend.bad{background:var(--bad-bg);border-color:#F4C7C3}.ed-pend.ok{background:var(--ok-bg);border-color:#BFE3CC}.ed-pend.neu{background:var(--tray);border-color:var(--line)}
.ed-ph{display:flex;gap:12px;align-items:center}.ed-ph>svg{width:36px;height:36px;padding:8px;border-radius:50%;background:#fff;flex:none;color:var(--info)}.ed-pend.bad .ed-ph>svg{color:var(--bad)}.ed-pend.ok .ed-ph>svg{color:var(--ok)}.ed-ph div{flex:1}.ed-ph b{display:block;font-size:15px;color:var(--ink)}.ed-ph small{display:block;font-size:13.5px;color:var(--body);margin-top:2px}.ed-ph .avx{background:#fff}
.ed-cmp{margin-top:14px;background:#fff;border-radius:14px;border:1px solid var(--line);overflow:hidden}.ed-ch,.ed-cr{display:grid;grid-template-columns:120px 1fr 1fr;gap:14px;padding:10px 14px;align-items:center}.ed-ch{background:#FAFAF9;font-size:12px;font-weight:800;color:var(--mut)}.ed-cr{border-top:1px solid var(--line);font-size:14px;color:var(--body)}.ed-cr>span{font-weight:700;color:var(--ink);font-size:13.5px}
.ed-cr .pr{color:var(--ink)}.ed-cr ins{text-decoration:none;background:#E4F4EA;color:#1F6B44;border-radius:4px;padding:0 3px}.ed-cr .pr.bad{color:var(--bad)}
.ed-th{display:flex;gap:4px;align-items:center}.ed-th .mt-ph.sm{width:44px;height:32px;border-radius:6px}.ed-th .mt-ph.sm .mt-v{width:34px;height:20px}.ed-th em{font-style:normal;font-size:12.5px;color:var(--mut);margin-left:6px}.ed-th em.nw{color:#1F6B44;font-weight:700}
.ed-note{margin-top:12px;background:#fff;border-radius:12px;padding:12px 14px;border:1px solid #F4C7C3}.ed-note b{font-size:13px;color:var(--ink)}.ed-note p{font-size:14px;color:var(--body);margin-top:4px;line-height:1.5}
.ed-pa{display:flex;justify-content:flex-end;gap:10px;margin-top:12px}
.ed-bar{position:absolute;left:40px;right:40px;bottom:20px;display:flex;align-items:center;gap:16px;background:#1C1A17;color:#fff;border-radius:16px;padding:12px 14px 12px 20px;box-shadow:0 20px 40px -16px rgba(0,0,0,.4);font-size:14.5px}.ed-bar span:first-child{flex:1}.ed-bar b{color:#fff}.ed-bar .link{color:#FFB898}
.avtoast.bad svg{color:#FF9C8F}
.ed-mb{overflow:hidden}.ed-mh{font-family:var(--h);font-size:24px;line-height:1.2;margin-top:8px}.ed-ms{display:block;font-size:12.5px;color:var(--mut);margin:4px 0 12px}
.ed-g.m{padding:12px 14px 4px;border-radius:16px;margin-bottom:10px}.ed-g.m .ed-gh{align-items:center}.ed-g.m h2{font-size:15px}.ed-g.m .ed-r{grid-template-columns:1fr auto;gap:2px 10px;padding:8px 0;font-size:13px}.ed-g.m .ed-r>span:first-child{grid-column:1}.ed-g.m .ed-r b{grid-column:1;font-size:13.5px}.ed-g.m .ed-r .link{grid-column:2;grid-row:1/span 2}
.ed-pend.m{padding:12px;border-radius:16px}.ed-pend.m .ed-ph b{font-size:14px}.ed-pend.m .ed-ph small{font-size:12.5px}.ed-pend.m .ed-ch,.ed-pend.m .ed-cr{grid-template-columns:1fr 1fr;row-gap:4px;font-size:12.5px}.ed-pend.m .ed-ch span:first-child{display:none}.ed-pend.m .ed-cr>span{grid-column:1/-1}.ed-pend.m .ed-pa{flex-direction:column}.ed-pend.m .ed-pa .btn{justify-content:center}
</style>'''
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Edit transport</title><!--V2CSS--><!--PCSS-->'+TR['CSS']+TR['AVCSS']+TR['TRCSS']+CSS+'</head><body><!--SPRITE-->'+TR['ICONS']+''.join(F)+'</body></html>'
open(os.path.join(D,'tedit.html'),'w').write(html);print('ok',len(F))
