# 29 Nov call changes: partner refunds (tabs, in progress, closed, talk first) and bookings (accept/decline), traveller notes.
import os
D=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D,'gen_refunds.py')).read().split('G=[]')[0])
CSS3='''<style>
.rtabs{display:flex;gap:8px;margin-top:22px}
.lst{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;margin-top:12px}
.lst .lh{padding:16px 22px;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;align-items:baseline}
.lst .lh b{font-family:var(--h);font-size:19px}
.lst .lh span{font-size:13.5px;color:var(--mut)}
.ipr{display:grid;grid-template-columns:52px 1fr 190px 150px;gap:16px;align-items:center;padding:16px 22px;border-bottom:1px solid var(--line)}
.ipr:last-child{border-bottom:0}
.ipr img{width:52px;height:52px;border-radius:12px;object-fit:cover}
.ipr b{display:block;font-size:15px}.ipr small{display:block;font-size:13px;color:var(--mut);margin-top:2px}
.ipr .amt{text-align:right;font-weight:800;font-size:15px}.ipr .amt s{color:var(--mut);font-weight:600;margin-right:6px}.ipr .amt small{font-weight:600}
.ipr .go{text-align:right}
table.cl{width:100%;border-collapse:collapse;font-size:14px}
table.cl th{text-align:left;font-size:12.5px;color:var(--mut);font-weight:700;padding:12px 16px;border-bottom:1px solid var(--line);background:#FBFAF8}
table.cl td{padding:14px 16px;border-bottom:1px solid var(--line);color:var(--body);vertical-align:top}
table.cl td b{color:var(--ink);display:block}
table.cl td small{display:block;font-size:12.5px;color:var(--mut);margin-top:2px}
table.cl td.n2{text-align:right;color:var(--ink);font-weight:700;white-space:nowrap}
table.cl th.r{text-align:right}
.talk{background:var(--info-bg);border-radius:16px;padding:16px 18px;margin-bottom:14px}
.talk b{display:block;font-size:15px;color:var(--info)}
.talk p{font-size:13.5px;color:var(--info);line-height:1.5;margin-top:4px}
.talk .btn{margin-top:12px}
.dlg3{background:#fff;border-radius:22px;overflow:hidden;border:1px solid var(--line)}
.dlg3 .h3{padding:22px 24px 0}
.dlg3 .h3 h2{font-family:var(--h);font-size:24px;letter-spacing:-.4px}
.dlg3 .h3 p{font-size:14px;color:var(--mut);margin-top:4px}
.dlg3 .b3{padding:16px 24px}
.dlg3 .f3{padding:16px 24px;border-top:1px solid var(--line);background:#FBFAF8;display:flex;gap:10px;justify-content:flex-end}
.rad{display:flex;align-items:center;gap:12px;padding:12px 14px;border:1px solid var(--inp);border-radius:12px;margin-top:8px;font-size:14.5px}
.rad i{width:18px;height:18px;border-radius:50%;border:2px solid var(--inp);flex:none}
.rad.on{border:2px solid var(--ink);padding:11px 13px}.rad.on i{border:6px solid var(--ink)}
.note2{border-left:3px solid #E5C400;background:#FFFBE0;padding:12px 14px;border-radius:0 10px 10px 0;font-size:13px;color:#5C4A00;line-height:1.5;margin-top:14px}
.note2 b{color:#3D3100}
</style>'''
TABS3=lambda on:'<div class="rtabs">'+''.join(f'<span class="zchip{" on" if n==on else ""}">{n} {c}</span>' for n,c in [('Needs your reply','2'),('In progress','3'),('Closed','6')])+'</div>'
H=[]
head='''<div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px"><div><h1>Refunds</h1><p>{sub}</p></div><span class="link">Your policies</span></div>'''
# R2 needs reply (tabs)
H.append(frame('r2','Partner · Refunds · Needs your reply (tabs) · desktop 1440',hd('Refunds')+'<div class="px-p" style="padding-top:32px;padding-bottom:64px">'+head.format(sub='<b>2 travellers</b> are waiting for your reply. Daniel\'s is due first, <span class="hot">in 9 h 45 m</span>.')+TABS3('Needs your reply')+
 rq(True,'pidurangala','Daniel Okafor','2 adults','Pidurangala sunset hike · <b>Wed 23 Sep, 4:00 PM</b>',"I've come down with a fever and the doctor says I should rest for three days. Could we have some of it back?",[('Illness',''),('doctor-note.pdf','f')],mod,'You receive about <b>LKR 32,294</b> · your price US$100.00','9','45','By 8:05 PM today','The trip is in under 3 days, so you have 12 hours instead of 24.','CNE71230415')+
 rq(False,'kandy-temple','Aisha Khan','2 adults','Kandy temple and tea country · <b>Wed 23 Sep, 6:30 PM</b>',"Our train from Ella was cancelled and we can't reach Kandy until Thursday. Is there anything you can do?",[('Travel changed',''),('train-notice.jpg','f')],flex,'You receive about <b>LKR 90,426</b> · your price US$280.00','11','20','By 9:40 PM today','After that, our team decides without your reply.','CNE71232190')+
 '</div>'))
# R3 in progress
def ipr(img,name,trip,status,amt,go):
    return f'<div class="ipr"><img src="@img:{img}:120" alt=""><div><b>{name}</b><small>{trip}</small>{status}</div><div class="amt n">{amt}</div><div class="go"><span class="link">{go}</span></div></div>'
H.append(frame('r3','Partner · Refunds · In progress · desktop 1440',hd('Refunds')+'<div class="px-p" style="padding-top:32px;padding-bottom:64px">'+head.format(sub='<b>3 requests</b> are waiting on someone else. Nothing to do here unless you want to add a note.')+TABS3('In progress')+
 '<div class="lst"><div class="lh"><b>Waiting for the traveller</b><span>You offered another date. The traveller accepts or says no.</span></div>'+
 ipr('sigiriya','Hannah Becker','Sigiriya sunrise climb · Sun 4 Oct · 2 adults','<div class="st info"><svg class="i s"><use href="#cal"/></svg>You offered Wed 7 Oct. Hannah has until 9:00 AM tomorrow. If she says no, it goes to our team.</div>','LKR 90,426<small>≈ US$300.17, unchanged if she accepts</small>','View')+'</div>'+
 '<div class="lst" style="margin-top:16px"><div class="lh"><b>With our team</b><span>Our team decides, aiming for 2 to 3 days.</span></div>'+
 ipr('kandy-temple','Tom Reid','Kandy temple and tea country · Fri 25 Sep · 1 adult','<div class="st warn"><svg class="i s"><use href="#hour"/></svg>You agreed to 50% of your price. We aim to decide by Wed 23 Sep.</div>','<s>45,215</s>LKR 22,606<small>≈ US$75.04 if approved</small>','View or add a note')+
 ipr('pidurangala','Mei Tanaka','Pidurangala sunset hike · Thu 24 Sep · 3 adults','<div class="st warn"><svg class="i s"><use href="#hour"/></svg>Your reply window closed on Mon 21 Sep. We aim to decide by Thu 24 Sep.</div>','LKR 48,441<small>≈ US$160.80, until we decide</small>','View or add a note')+'</div></div>'))
# R4 closed
rows=[('Lucas Martin','Sigiriya sunrise climb · Fri 18 Sep','Cancelled inside your policy, 50%','Automatic','US$170.24','−45,212','Payout Tue 22 Sep'),
('Mark Silva','Galle Fort walk · Sat 12 Sep','Refunded 50%, goodwill','Our team, Mon 21 Sep','US$30.40','−8,074','Payout Fri 25 Sep'),
('Ana Costa','Pidurangala sunset hike · Thu 17 Sep','No refund. You kept your policy','Our team agreed, Tue 15 Sep','US$0.00','0','–'),
('Ben Clarke','Kandy temple and tea · Sun 13 Sep','Moved to Sat 19 Sep','Ben accepted your date','US$0.00','0','–'),
('Sara Lind','Sigiriya sunrise climb · Wed 9 Sep','Cancelled inside your policy, full','Automatic','US$340.48','Not paid out','–'),
('Omar Haddad','Galle Fort walk · Mon 7 Sep','Cancelled inside your policy, full','Automatic','US$60.80','Not paid out','–')]
tr=''.join(f'<tr><td><b>{a}</b><small>{b}</small></td><td><b>{c}</b><small>{d}</small></td><td class="n2 n">{e}</td><td class="n2 n">{f}</td><td><small style="margin:0">{g}</small></td><td style="text-align:right"><span class="link">View</span></td></tr>' for a,b,c,d,e,f,g in rows)
H.append(frame('r4','Partner · Refunds · Closed (history) · desktop 1440',hd('Refunds')+'<div class="px-p" style="padding-top:32px;padding-bottom:64px">'+head.format(sub='Every refund and cancellation that\'s finished, newest first.')+TABS3('Closed')+
 '<div class="zfil" style="margin-top:16px"><span class="zchip on">Last 30 days</span><span class="zchip">This year</span><span class="zchip"><svg class="i s"><use href="#filter"/></svg>All listings</span><span class="zchip">All outcomes</span><span class="zsearch"><svg class="i s"><use href="#search"/></svg>Name or booking reference</span></div>'+
 '<div class="zst" style="grid-template-columns:1fr 340px"><div class="lst" style="margin-top:0"><table class="cl"><tr><th>Traveller and trip</th><th>Outcome</th><th class="r">Back to traveller</th><th class="r">Your payouts, LKR</th><th>Taken from</th><th></th></tr>'+tr+'</table></div>'+
 '<div class="zside"><div class="rc"><h3>Last 30 days</h3><div class="ln"><span>Closed requests</span><span class="dl"></span><span class="v n">6</span></div><div class="ln"><span>Refunded to travellers</span><span class="dl"></span><span class="v n">US$601.92</span></div><div class="ln sum"><span>Taken from your payouts</span><span class="dl"></span><span class="v n">−LKR 53,286</span></div><div class="ft">Bookings not yet paid out simply aren\'t paid. Line by line on your statement. <span class="link">See statement</span></div></div></div></div></div>'))
# R5 phone needs reply with tabs
H.append(phone('r5','Partner · Refunds · Needs your reply (tabs) · phone 390','''<div class="phd"><!--LOGOSM--><span class="sp" style="flex:1"></span><span class="icb" style="width:36px;height:36px"><svg class="i s"><use href="#bell"/></svg><span class="dot"></span></span></div>
<div class="zph"><div class="hi">Refunds</div><div class="rtabs" style="margin-top:12px;gap:6px"><span class="zchip on" style="height:34px;padding:0 12px;font-size:12.5px">Needs reply 2</span><span class="zchip" style="height:34px;padding:0 12px;font-size:12.5px">In progress 3</span><span class="zchip" style="height:34px;padding:0 12px;font-size:12.5px">Closed 6</span></div>
<div class="prq" style="margin-top:14px"><div class="top"><div><b>Daniel Okafor</b><small>Pidurangala sunset hike · Wed 23 Sep</small></div><div class="t">9 h 45 m<small>by 8:05 PM</small></div></div><q>I've come down with a fever and the doctor says I should rest…</q><span class="btn p">Reply to Daniel</span></div>
<div class="prq q2"><div class="top"><div><b>Aisha Khan</b><small>Kandy temple and tea · Wed 23 Sep</small></div><div class="t" style="color:var(--ink)">11 h 20 m<small>by 9:40 PM</small></div></div><q>Our train from Ella was cancelled and we can't reach Kandy…</q><span class="btn">Reply to Aisha</span></div>
</div>'''+tb('Refunds')))
# R6 phone closed
pc=''.join(f'<div class="prow"><img src="@img:{i}:100" alt=""><div><b>{a}</b><small>{c}</small></div><span class="a n">{e}</span></div>' for i,(a,b,c,d,e,f,g) in zip(['sigiriya','galle-fort','pidurangala','kandy-temple','sigiriya','galle-fort'],rows))
H.append(phone('r6','Partner · Refunds · Closed (history) · phone 390','''<div class="phd"><!--LOGOSM--><span class="sp" style="flex:1"></span></div>
<div class="zph"><div class="hi">Refunds</div><div class="rtabs" style="margin-top:12px;gap:6px"><span class="zchip" style="height:34px;padding:0 12px;font-size:12.5px">Needs reply 2</span><span class="zchip" style="height:34px;padding:0 12px;font-size:12.5px">In progress 3</span><span class="zchip on" style="height:34px;padding:0 12px;font-size:12.5px">Closed 6</span></div>
<div class="zh2" style="margin-top:16px">Last 30 days · back to traveller</div>'''+pc+'</div>'+tb('Refunds')))
# R7 reply panel, talk first
H.append(f'''<div class="fig-frame panel-frame" id="r7" data-name="Partner · Reply panel · Talk to the traveller first">
<div class="pcap">Top of the reply panel on Daniel's request</div>
<div class="zbox" style="padding:22px"><span class="lab">Reply within</span><div style="font-family:var(--h);font-size:40px;font-weight:700;color:var(--bad);letter-spacing:-.8px;line-height:1.1">9 h 45 m</div><div style="font-size:14px;font-weight:800;margin-top:4px">By 8:05 PM today, Tue 22 Sep</div></div>
<div class="zbox" style="padding:20px 22px;margin-top:12px"><div class="talk"><b>Talk to Daniel first</b><p>Agree a new date or an amount in Messages, then choose your reply below. It saves going back and forth.</p><span class="btn sm"><svg class="i s"><use href="#chat"/></svg>Message Daniel</span></div>
<div class="lab" style="margin:6px 0 2px">Your reply</div>
<div class="cc"><span class="r"></span><div><b>Offer another date</b><small>Keep the booking and move it. Nobody pays a fee.</small></div></div>
<div class="cc"><span class="r"></span><div><b>Agree a refund</b><small>Choose how much goes back to Daniel.</small></div></div>
<div class="cc"><span class="r"></span><div><b>Keep my policy</b><small>No refund. Tell our team why.</small></div></div>
<div class="cc"><span class="r"></span><div><b>It was on our side</b><small>Daniel gets everything back, with no fee.</small></div></div>
<div class="info n" style="margin-top:14px"><svg class="i s" style="margin-top:2px"><use href="#info"/></svg><span>Whatever you and Daniel agree, our team confirms it before any money moves.</span></div></div></div>
''')
# B2 accept/decline panel
H.append(f'''<div class="fig-frame panel-frame" id="b2" data-name="Partner · New booking request · decline with a reason" style="width:620px">
<div class="pcap">Opened from "Decline" on a new booking request</div>
<div class="dlg3"><div class="h3"><h2>Decline Laura's request?</h2><p>Kandy temple and tea country · Fri 2 Oct, 6:30 PM · 1 adult</p></div>
<div class="b3"><div class="info n"><svg class="i s" style="margin-top:2px"><use href="#info"/></svg><span>Declining within 24 hours doesn't affect your ranking. Laura hasn't been charged, so she just gets a message and can pick another date.</span></div>
<div class="lab" style="margin-top:16px">Why can't you take it?</div>
<div class="rad on"><i></i>We're fully booked that day</div><div class="rad"><i></i>No guide available</div><div class="rad"><i></i>Weather or a closure that day</div><div class="rad"><i></i>Something else</div>
<div class="lab" style="margin-top:16px">Suggest another date <span style="font-weight:500">(optional)</span></div>
<div class="dates" style="margin-top:8px"><div class="dt on"><b>Sat 3 Oct</b>6:30 PM · 4 spots</div><div class="dt"><b>Sun 4 Oct</b>6:30 PM · 6 spots</div></div></div>
<div class="f3"><span class="btn">Back</span><span class="btn d">Decline and suggest Sat 3 Oct</span></div></div></div>
''')
# B5 phone booking request
H.append(phone('b5','Partner · New booking request · phone 390','''<div class="pgh"><svg class="i bkk"><use href="#arrow"/></svg>New booking request</div>
<div class="zph"><div class="zpn" style="border-color:var(--ink)"><span class="k2" style="color:var(--ink)">Accept within</span><div style="font-family:var(--h);font-size:30px;font-weight:700;color:var(--bad);letter-spacing:-.5px">10 h 45 m</div><small style="font-size:12.5px;color:var(--mut)">By 9:05 PM today</small></div>
<div class="zbox" style="margin-top:12px;padding:16px"><b style="font-size:17px">Laura Gomez</b><div style="font-size:13.5px;color:var(--mut);margin-top:2px">Kandy temple and tea country</div><div class="kv"><span>Date</span><b>Fri 2 Oct, 6:30 PM</b></div><div class="kv"><span>Guests</span><b>1 adult</b></div><div class="kv"><span>You'd receive</span><b>USD 150.09</b></div></div>
<div class="info n" style="margin-top:12px;font-size:13px"><svg class="i s" style="margin-top:2px"><use href="#info"/></svg><span>Laura isn't charged until you accept. Declining now doesn't affect your ranking. Cancelling more than 3% of accepted bookings lowers it.</span></div>
</div><div class="sbar2" style="display:flex;gap:10px"><span class="btn" style="flex:1;height:52px">Decline</span><span class="btn d" style="flex:2;height:52px">Accept booking</span></div>'''))
# T1 traveller: request a refund step, ask here not your bank
H.append(f'''<div class="fig-frame panel-frame" id="t1" data-name="Traveller · Request a refund · ask here, not your bank" style="width:560px">
<div class="pcap">Traveller dashboard, Request a refund, step 1 (addition)</div>
<div class="dlg3"><div class="h3"><h2>Request a refund</h2><p>Pidurangala sunset hike · Wed 23 Sep, 4:00 PM</p></div>
<div class="b3"><div class="info i"><svg class="i s" style="margin-top:2px"><use href="#info"/></svg><span><b>Ask here, not through your bank.</b> Your host replies within 24 hours and you can message them to agree a new date. A dispute through your bank can take months and puts the booking on hold. <span class="tcf">To confirm with Akila</span></span></div>
<div class="lab" style="margin-top:16px">Why are you asking?</div><div class="rad on"><i></i>Illness or injury</div><div class="rad"><i></i>Travel changed</div><div class="rad"><i></i>Something else</div></div>
<div class="f3"><span class="btn"><svg class="i s"><use href="#chat"/></svg>Message the host first</span><span class="btn p">Continue</span></div></div></div>
''')
# T2 traveller checkout: charged once partner accepts
H.append(f'''<div class="fig-frame panel-frame" id="t2" data-name="Traveller · Checkout and confirmation · charged once the host accepts" style="width:560px">
<div class="pcap">Traveller checkout, payment section, and the confirmation page (addition)</div>
<div class="zbox"><h3>When you're charged</h3><p>Your card is checked now but <b style="color:var(--ink)">charged only once your host accepts</b>, within 24 hours. If they can't take it, you aren't charged. <span class="tcf">To confirm with Akila</span></p></div>
<div class="zbox" style="margin-top:12px"><span class="zp info">Waiting for your host</span><h3 style="margin-top:10px">Booking requested</h3><p>Sigiriya sunrise climb · Sat 3 Oct, 5:30 AM · 2 adults. Your host has until <b style="color:var(--ink)">6:20 AM tomorrow</b> to accept. We'll email and WhatsApp you either way.</p></div></div>
''')
# N1 notes
H.append('''<div class="fig-frame doc" id="n1" data-name="Notes · What changed after the 29 Nov call">
<div class="k">Notes · partner refunds and bookings · 29 Nov call</div>
<h1 style="font-size:40px">What changed after the 29 Nov call</h1>
<p class="lede">Akila couldn't tell where settled refunds live, what "Waiting on someone else" meant, or where a partner cancels. These screens fix that, and add the 24-hour accept or decline step he described.</p>
<div class="c2" style="margin-top:36px;gap:48px">
<div><h2>Refunds</h2><p class="sub" style="max-width:none">1. Three tabs on Refunds: Needs your reply, In progress, Closed.<br>2. In progress is split into "Waiting for the traveller" (a date offer) and "With our team".<br>3. Closed is the history: outcome, money back to the traveller, the effect on payouts and which payout it came from.<br>4. The reply panel starts with "Talk to Daniel first" and Message Daniel, before the four replies.<br>5. Travellers are asked to request refunds here, not through their bank.</p></div>
<div><h2>Bookings</h2><p class="sub" style="max-width:none">1. New booking requests sit at the top of Bookings and on Today, with Accept and Decline and a countdown to 24 hours.<br>2. Declining asks for a reason and can suggest another date; it doesn't affect ranking.<br>3. The booking page now has a visible "Can't run this booking? Cancel booking" link under the actions. It still goes through the alternatives and the form.<br>4. The cancel form says cancelling after accepting affects ranking. The made-up "3 cancellations" rule is gone.</p></div></div>
<div class="c2" style="margin-top:36px;gap:48px">
<div><h2>To confirm with Akila</h2><p class="sub" style="max-width:none">1. Payouts go out on Mondays, once the trip has started.<br>2. Partners are paid in LKR, or from each currency wallet?<br>3. Checkout says "charged once your host accepts".<br>4. The bank-dispute wording for travellers.<br>5. Penalty for cancelling after accepting. Answered 2 Dec: no fee for now; more than 3% of accepted bookings cancelled lowers the partner in relevant searches. Policies may follow if it becomes a habit.</p></div>
<div><h2>Where to find them</h2><p class="sub" style="max-width:none">Partner cancellation, section 0: Refunds tabs, desktop and phone, and the reply panel. Partner dashboard, sections 1 to 3: Today, Bookings with requests, the booking page and the cancel form. Traveller cancellation, new section: the refund request note and checkout timing.</p></div></div>
</div>''')
ICONS='''<svg width="0" height="0" style="position:absolute"><symbol id="today" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></symbol><symbol id="arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol><symbol id="hour" viewBox="0 0 24 24"><path d="M7 3h10M7 21h10M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9"/></symbol><symbol id="info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></symbol></svg>'''
CSSD=open(os.path.join(D,'gen_dash.py')).read()
import re
extra=re.search(r"\.zreq\{[\s\S]*?\.tcf\{[^}]*\}",CSSD).group(0)
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Call changes</title><!--V2CSS--><!--PCSS-->'+CSS+CSS2+CSS3+'<style>'+extra+'</style></head><body><!--SPRITE-->'+ICONS+''.join(H)+'</body></html>'
open(os.path.join(D,'v3.html'),'w').write(html);print('frames',len(H))
