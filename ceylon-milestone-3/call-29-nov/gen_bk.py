# Partner booking page v2: useful trip details (Akila, 30 Nov) + his earnings layout (LKR first, USD and guest currency below).
import os
D=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D,'gen_dash.py')).read().split('F=[]')[0])
CSSB='''<style>
.bh{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;margin-top:12px}
.bh h1{font-family:var(--h);font-size:34px;letter-spacing:-.6px;line-height:1.1}
.bh p{font-size:14px;color:var(--mut);margin-top:6px}.bh p b{color:var(--ink)}
.bh .pills{display:flex;gap:8px;margin-top:10px}
.bg2{display:grid;grid-template-columns:1fr 380px;gap:24px;margin-top:22px;align-items:start}
.trip{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden}
.trip .tg{display:grid;grid-template-columns:repeat(4,1fr)}
.trip .tg>div{padding:18px 20px;border-left:1px solid var(--line)}
.trip .tg>div:first-child{border-left:0}
.trip small.l{display:block;font-size:12px;font-weight:800;color:var(--mut);letter-spacing:.3px;text-transform:uppercase}
.trip .tg b{display:block;font-size:17px;margin-top:6px}
.trip .tg span{display:block;font-size:13.5px;color:var(--body);margin-top:3px;line-height:1.45}
.trip .tg .lk{display:inline-block;margin-top:8px;font-size:13px}
.trip .row2{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--line)}
.trip .row2>div{padding:18px 20px}
.trip .row2>div+div{border-left:1px solid var(--line)}
.ppl{margin-top:8px}
.ppl div{display:flex;justify-content:space-between;font-size:14px;padding:6px 0;color:var(--body)}
.ppl div b{color:var(--ink);font-size:14px;display:inline;margin:0}
.fromg{background:var(--tint);border-radius:14px;padding:14px 16px;margin-top:8px;font-size:14.5px;line-height:1.55;color:var(--ink);quotes:"“" "”"}
.chg{display:flex;gap:10px;align-items:flex-start;background:var(--info-bg);color:var(--info);border-radius:12px;padding:12px 14px;margin-top:10px;font-size:13.5px;line-height:1.45}
.chg b{color:var(--info)}
.team{display:grid;grid-template-columns:1fr 1fr 1.4fr;gap:0}
.team>div{padding:16px 20px;border-left:1px solid var(--line)}.team>div:first-child{border-left:0}
.team b{display:block;font-size:15px;margin-top:6px}.team span{display:block;font-size:13px;color:var(--mut);margin-top:2px}
.earn{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;margin-top:16px}
.earn .eh{padding:20px 22px;border-bottom:1px solid var(--line)}
.earn .eh h3{font-size:19px;font-weight:800}.earn .eh p{font-size:13.5px;color:var(--mut);margin-top:4px}
.er{display:grid;grid-template-columns:1fr 50px 200px;gap:10px;align-items:start;padding:14px 22px;border-bottom:1px solid var(--line)}
.er:last-child{border-bottom:0}
.er .lb{font-size:15px}.er .lb small{display:block;font-size:12.5px;color:var(--mut);margin-top:2px}
.er .cur{font-size:13.5px;font-weight:700;color:var(--body);padding-top:2px}
.er .v{text-align:right;font-weight:800;font-size:16px;font-variant-numeric:tabular-nums}
.er .v sub{font-size:11px;vertical-align:baseline}
.er .v small{display:block;font-weight:500;font-size:12.5px;color:var(--mut);margin-top:3px}
.er.sum{background:#FBFAF8}.er.sum .lb{font-weight:800}
.er.tot{background:#FBFAF8;border-top:2px solid var(--ink)}.er.tot .lb{font-weight:800;font-size:16px}.er.tot .v{font-size:19px}
.er .neg{color:var(--bad)}.er .pos{color:var(--ok)}
.recv{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px}
.recv .k3{font-size:12px;font-weight:800;color:var(--mut);letter-spacing:.4px;text-transform:uppercase}
.recv .big4{font-family:var(--h);font-size:38px;font-weight:700;letter-spacing:-.8px;margin-top:6px;line-height:1}
.recv .big4 sub{font-size:18px;vertical-align:baseline}
.recv .alt{font-size:14px;color:var(--mut);margin-top:6px;font-weight:600}
.recv .kv3{display:flex;justify-content:space-between;font-size:14px;padding:10px 0;border-top:1px solid var(--line);color:var(--body)}
.recv .kv3 b{color:var(--ink)}
.recv .kv3:first-of-type{margin-top:16px}

.erfoot{padding:14px 22px;font-size:13px;color:var(--mut);background:var(--tray);border-top:1px solid var(--line)}
.vatbox{display:flex;gap:12px;align-items:flex-start;margin-top:12px;padding:16px 18px;border-radius:16px;background:var(--warn-bg);border:1px solid #F1D79A;color:var(--warn)}
.vatbox b{color:var(--ink)}.vatbox p{margin:4px 0 0;font-size:14px;line-height:1.5;color:var(--body)}
.lockph{display:flex;gap:6px;align-items:flex-start;margin-top:6px;font-size:12.5px;line-height:1.4;color:var(--mut)}
.lockph svg{flex:none;margin-top:1px}
.gs{width:794px;background:#fff;padding:48px 56px;font-size:14px;color:var(--ink)}
.gs .gh{display:flex;justify-content:space-between;align-items:flex-start;padding-bottom:18px;border-bottom:2px solid var(--ink)}
.gs h1{font-family:var(--h);font-size:28px;margin:6px 0 4px}
.gs .k{font-size:11.5px;font-weight:800;letter-spacing:.5px;text-transform:uppercase;color:var(--mut)}
.gs .g2{display:grid;grid-template-columns:1fr 1fr;gap:18px 28px;margin-top:22px}
.gs .g2 b{display:block;font-size:16px;margin-top:4px}.gs .g2 span{display:block;color:var(--body);margin-top:2px}
.gs table{width:100%;border-collapse:collapse;margin-top:10px}.gs td,.gs th{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);font-size:13.5px}.gs th{font-size:11.5px;color:var(--mut);text-transform:uppercase;letter-spacing:.4px}
.gs .box{margin-top:22px;padding:14px 16px;border:1px solid var(--line);border-radius:12px}
.gs .emg{margin-top:22px;padding:14px 16px;border-radius:12px;background:var(--bad-bg);color:var(--bad)}
.gs .emg b{color:var(--ink)}
.gs .ft{margin-top:28px;padding-top:12px;border-top:1px solid var(--line);font-size:11.5px;color:var(--mut);display:flex;justify-content:space-between}
.ctst{display:flex;gap:24px;padding:28px;background:var(--page)}
.ctst>div{width:260px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px}
.ctst small.l{display:block;font-size:11.5px;font-weight:800;letter-spacing:.5px;text-transform:uppercase;color:var(--mut)}
.ctst b{display:block;font-size:16px;margin-top:6px}.ctst span{display:block;font-size:13.5px;color:var(--body);margin-top:4px}
.ctst .t{font-size:12px;font-weight:800;color:var(--ink);margin-bottom:10px}
.refban{display:flex;flex-direction:column;gap:4px;margin-top:16px;padding:16px 18px;border-radius:16px;background:var(--tint);border:1px solid #F6D9C9}
.refban b{color:var(--pri-t);font-size:16px}.refban span{font-size:14px;color:var(--body)}
.refpill{display:inline-flex;vertical-align:middle;margin-left:8px;height:24px;align-items:center;padding:0 10px;border-radius:999px;background:var(--tint);color:var(--pri-t);font-size:12px;font-weight:800;font-family:var(--t)}
</style>'''
def er(lb,cur,lkr,usd,eur,cls='',sub='',vc=''):
    return f'<div class="er {cls}"><div class="lb">{lb}{f"<small>{sub}</small>" if sub else ""}</div><div class="cur {vc}">{cur}</div><div class="v {vc}">{lkr}<small>{usd} · {eur}</small></div></div>'
def L(x):
    a,b=x.split('.');return f'{a}<sub>.{b}</sub>'
earn='''<div class="earn"><div class="eh"><h3>Your earnings</h3><p>In LKR, your payout currency, estimated at the rate on the day Emma booked. Underneath: your USD price and the EUR Emma paid in.</p></div>'''+\
 er('Your price','LKR',L('84,350.00'),'US$280.00','€239.32',sub='Sigiriya sunrise climb, 2 adults')+\
 er('VAT, you pay this to the IRD','LKR','+'+L('15,183.00'),'+US$50.40','+€43.08')+\
 er('Gross','LKR',L('99,533.00'),'US$330.40','€282.40',cls='sum')+\
 er('Commission, on your price','LKR','−'+L('8,435.00'),'−US$28.00','−€23.93',vc='neg')+\
 er('VAT handling fee','LKR','−'+L('671.79'),'−US$2.23','−€1.91',vc='neg')+\
 er('You receive','LKR',L('90,426.21'),'US$300.17','€256.56',cls='tot')+'''
 <div class="erfoot">Emma also paid a €23.93 (US$28.00) platform fee to Ceylon Nooks. It isn't taken from your earnings.</div></div>
<div class="vatbox"><svg class="i"><use href="#info"/></svg><div><b>About VAT</b><p><b>LKR 15,183.00</b> of this payout is VAT. You're responsible for paying it to the Inland Revenue Department (IRD). It's listed on your monthly statement so you can file from one number.</p></div></div>'''

earnR='''<div class="refban"><b>You earned an extra LKR 6,326.25 from your referral code</b><span>Emma booked with your code. Without it, you would have received LKR 90,426.21.</span></div>
<div class="earn"><div class="eh"><h3>Your earnings <span class="refpill">Referral booking</span></h3><p>Emma came to Ceylon Nooks through you, so we charge a lower commission and share the platform fee with you. In LKR, with your USD price and the EUR Emma paid underneath.</p></div>'''+\
 er('Your price','LKR',L('84,350.00'),'US$280.00','€239.32',sub='Sigiriya sunrise climb, 2 adults')+\
 er('VAT, you pay this to the IRD','LKR','+'+L('15,183.00'),'+US$50.40','+€43.08')+\
 er('Gross','LKR',L('99,533.00'),'US$330.40','€282.40',cls='sum')+\
 er('Commission, referral rate','LKR','−'+L('3,795.75'),'−US$12.60','−€10.77',vc='neg',sub='Normally LKR 8,435.00')+\
 er('VAT handling fee','LKR','−'+L('671.79'),'−US$2.23','−€1.91',vc='neg')+\
 er('Your share of the platform fee','LKR','+'+L('1,687.00'),'+US$5.60','+€4.79',vc='pos',sub='Only on referral bookings')+\
 er('You receive','LKR',L('96,752.46'),'US$321.17','€274.51',cls='tot')+'''
 <div class="erfoot">Emma got 5% off with your code, taken from the platform fee. It isn't taken from your earnings.</div></div>
<div class="vatbox"><svg class="i"><use href="#info"/></svg><div><b>About VAT</b><p><b>LKR 15,183.00</b> of this payout is VAT. You're responsible for paying it to the Inland Revenue Department (IRD).</p></div></div>'''
right='''<div class="zside">
 <div class="recv"><div class="k3">You'll receive</div><div class="big4 n">LKR 90,426<sub>.21</sub></div><div class="alt n">US$300.17 · €256.56</div>
  <div class="kv3"><span>Expected payout</span><b>Tue 29 Sep 2026</b></div><div class="kv3"><span>Emma's payment</span><b style="color:var(--ok)">Paid in full, Mon 7 Sep</b></div>
  <span class="btn" style="width:100%;margin-top:14px">Download invoice</span></div>
 <div class="zbox"><h3>How we convert your payout</h3><p>Emma paid in EUR, so it converts straight from EUR to LKR, not through USD. The LKR amount is an estimate until the payout is released, then it's final.</p></div>
 <div class="zbox"><h3>Booking actions</h3><div class="zrow" style="flex-direction:column;align-items:stretch"><span class="btn">Change pickup, guide or vehicle</span><span class="btn">Offer Emma another date</span></div>
  <div class="zcanc"><span>Can't run this booking?</span><span class="q3">Cancel booking</span></div></div>
</div>'''
trip='''<div class="trip">
 <div class="tg">
  <div><small class="l">When</small><b>Sat 26 Sep 2026</b><span>Starts 5:30 AM · about 3 hours<br>Sunrise 5:58 AM</span><span class="link lk">Add to calendar</span></div>
  <div><small class="l">Pickup</small><b>4:45 AM</b><span>Sigiriya Village Hotel,<br>Sigiriya</span><span class="link lk">Open in Maps</span></div>
  <div><small class="l">Guests</small><b>2 adults</b><span>Emma Walsh (lead)<br>James Walsh</span></div>
  <div><small class="l">Contact</small><b>Emma Walsh</b><span>From Ireland · speaks English</span><span class="lockph"><svg class="i s"><use href="#lock"/></svg>Phone number shows Fri 25 Sep, 5:30 AM, 24 hours before the trip</span><span class="link lk">Message Emma</span></div>
 </div>
 <div style="padding:0 20px 18px"><div class="chg"><svg class="i s" style="margin-top:2px;flex:none"><use href="#chat"/></svg><span><b>Pickup change asked, 3 hours ago:</b> “Could you pick us up from Amaya Lake hotel in Dambulla instead?” Reply in Messages, then update the pickup here.</span></div></div>
 <div class="row2">
  <div><small class="l">From Emma, at checkout</small><div class="fromg"><q>James is vegetarian. We'd love a photo stop at the Lion's Paw on the way down.</q></div></div>
  <div><small class="l">Booking</small><div class="ppl"><div><span>Reference</span><b>CNE71232877</b></div><div><span>Booked</span><b>Mon 7 Sep 2026, 9:14 AM</b></div><div><span>Paid with</span><b>Card, EUR</b></div><div><span>Add-ons</span><b>None</b></div></div></div>
 </div>
 <div style="border-top:1px solid var(--line)"><div class="team">
  <div><small class="l">Guide</small><b>Nuwan Perera</b><span>English · <span class="link" style="display:inline">Change</span></span></div>
  <div><small class="l">Vehicle</small><b>Van, CAB-4521</b><span>7 seats · <span class="link" style="display:inline">Change</span></span></div>
  <div><small class="l">Notes for your team</small><span style="color:var(--body);font-size:14px">Bring the spare head torches. Only you and your guides see this.</span></div>
 </div></div>
</div>'''
policy='''<div class="card" style="margin-top:16px"><h3>Cancellation policy for this booking: Moderate</h3><p class="lead">If Emma cancels now she gets 50% of your price back. It happens on its own.</p>'''+ptrack((60,'Today, Tue 22 Sep'))+'</div>'
B=[]
B.append(frame('k1','Partner · Booking details v2 · trip details and earnings · desktop 1440',hd('Bookings')+'''
<div class="px-p" style="padding-top:28px;padding-bottom:56px">
 <span class="zcrumb"><svg class="i s"><use href="#arrow"/></svg>Bookings</span>
 <div class="bh"><div><h1>Emma Walsh · Sat 26 Sep</h1><p>Sigiriya sunrise climb · booking <b>CNE71232877</b> · booked on Mon 7 Sep 2026, 9:14 AM</p><div class="pills">'''+pill('Confirmed','ok')+pill('Paid in full','neu')+pill('Unanswered message','info')+'''</div></div>
 <div style="display:flex;gap:10px"><span class="btn"><svg class="i s"><use href="#dl"/></svg>Guest sheet</span><span class="btn p"><svg class="i s"><use href="#chat"/></svg>Message Emma</span></div></div>
 <div class="bg2"><div>'''+trip+policy+earn+'</div>'+right+'</div></div>'))
B.append(frame('k5','Partner · Booking details · referral booking · desktop 1440',hd('Bookings')+'''
<div class="px-p" style="padding-top:28px;padding-bottom:56px">
 <span class="zcrumb"><svg class="i s"><use href="#arrow"/></svg>Bookings</span>
 <div class="bh"><div><h1>Emma Walsh · Sat 26 Sep</h1><p>Sigiriya sunrise climb · booking <b>CNE71232877</b> · booked on Mon 7 Sep 2026, 9:14 AM</p><div class="pills">'''+pill('Confirmed','ok')+pill('Paid in full','neu')+pill('Unanswered message','info')+pill('Referral','warn')+'''</div></div>
 <div style="display:flex;gap:10px"><span class="btn"><svg class="i s"><use href="#dl"/></svg>Guest sheet</span><span class="btn p"><svg class="i s"><use href="#chat"/></svg>Message Emma</span></div></div>
 <div class="bg2"><div>'''+trip+policy+earnR+'</div>'+right.replace('LKR 90,426<sub>.21</sub>','LKR 96,752<sub>.46</sub>').replace('US$300.17 · €256.56','US$321.17 · €274.51')+'</div></div>'))
B.append(phone('k2','Partner · Booking details v2 · top of page · phone 390','''<div class="pgh"><svg class="i bkk"><use href="#arrow"/></svg>Emma Walsh · Sat 26 Sep</div>
<div class="zph" style="padding-top:12px">
<div style="display:flex;gap:6px">'''+pill('Confirmed','ok')+pill('Paid in full','neu')+'''</div>
<div class="zbox" style="margin-top:10px;padding:14px 16px"><div class="ppl" style="margin:0">
<div><span>When</span><b>Sat 26 Sep, 5:30 AM</b></div><div><span>Pickup</span><b>4:45 AM, Sigiriya Village Hotel</b></div><div><span>Guests</span><b>2 adults</b></div><div><span>Guide · vehicle</span><b>Nuwan · CAB-4521</b></div></div>
<div style="display:flex;gap:8px;margin-top:10px"><span class="btn sm" style="flex:1">Open in Maps</span><span class="btn sm p" style="flex:1">Message Emma</span></div></div>
<div class="chg" style="font-size:12.5px"><svg class="i s" style="margin-top:2px;flex:none"><use href="#chat"/></svg><span><b>Pickup change asked:</b> Amaya Lake hotel, Dambulla. Reply in Messages.</span></div>
<div class="zh2" style="margin-top:14px;margin-bottom:6px">From Emma, at checkout</div><div class="fromg" style="margin-top:0;font-size:13.5px"><q>James is vegetarian. We'd love a photo stop at the Lion's Paw on the way down.</q></div>
<div class="recv" style="margin-top:12px;padding:16px"><div class="k3">You'll receive</div><div class="big4 n" style="font-size:30px">LKR 90,426<sub>.21</sub></div><div class="alt n" style="font-size:13px">US$300.17 · €256.56</div><div class="kv3" style="margin-top:10px"><span>Expected payout</span><b>Tue 29 Sep</b></div></div>
</div>'''+tb('Bookings')))

B.append(f'''<div class="fig-frame panel-frame" id="k3" data-name="Partner · Guest sheet · printable, for the guide" style="width:794px"><div class="gs">
<div class="gh"><div><div class="k">Guest sheet · for your guide</div><h1>Sigiriya sunrise climb</h1><div style="color:var(--body)">Sat 26 Sep 2026 · starts 5:30 AM · about 3 hours</div></div><div style="text-align:right"><!--LOGO--><div class="k" style="margin-top:8px">Booking CNE71232877</div></div></div>
<div class="g2">
 <div><div class="k">Pickup</div><b>4:45 AM · Sigiriya Village Hotel</b><span>Change asked: Amaya Lake hotel, Dambulla. Check Messages before you leave.</span></div>
 <div><div class="k">Your team</div><b>Nuwan Perera (guide) · Van CAB-4521</b><span>Bring the spare head torches.</span></div>
</div>
<div class="k" style="margin-top:24px">Guests · 2 adults</div>
<table><tr><th>Name</th><th>Type</th><th>Language</th><th>Notes</th></tr>
<tr><td><b>Emma Walsh</b> (lead)</td><td>Adult</td><td>English</td><td>Photo stop at the Lion's Paw on the way down</td></tr>
<tr><td><b>James Walsh</b></td><td>Adult</td><td>English</td><td><b>Vegetarian</b></td></tr></table>
<div class="box"><div class="k">Contacting the guests</div><div style="margin-top:6px">Lead guest's phone: <b>+353 87 123 4521</b> <span style="color:var(--mut)">(shown from Fri 25 Sep, 5:30 AM, 24 hours before the trip)</span>. Before that, message Emma in Ceylon Nooks.</div></div>
<div class="emg"><b>If something goes wrong on the day</b><div style="margin-top:4px;color:var(--body)">Call the Ceylon Nooks partner line, open 24/7: <b>+94 11 2 000 000</b> (placeholder). For a medical emergency, call 1990 (Suwa Seriya ambulance) first.</div></div>
<div class="ft"><span>Printed Fri 25 Sep 2026, 6:10 PM · page 1 of 1</span><span>Only share this sheet with your team.</span></div>
</div></div>
''')
B.append('''<div class="fig-frame panel-frame" id="k4" data-name="Partner · Booking details · contact column, before and inside 24 hours" style="width:620px"><div class="ctst">
<div><div class="t">More than 24 hours before the trip</div><small class="l">Contact</small><b>Emma Walsh</b><span>From Ireland · speaks English</span><span class="lockph"><svg class="i s"><use href="#lock"/></svg>Phone number shows Fri 25 Sep, 5:30 AM, 24 hours before the trip</span><span class="link lk" style="margin-top:8px">Message Emma</span></div>
<div><div class="t">Inside 24 hours</div><small class="l">Contact</small><b>Emma Walsh</b><span>+353 87 123 4521</span><span>From Ireland · speaks English</span><span class="link lk" style="margin-top:8px">Message Emma</span></div>
</div></div>
''')
ICONS='''<svg width="0" height="0" style="position:absolute"><symbol id="lock" viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></symbol><symbol id="today" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></symbol><symbol id="arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol><symbol id="hour" viewBox="0 0 24 24"><path d="M7 3h10M7 21h10M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9"/></symbol><symbol id="info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></symbol></svg>'''
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Booking page v2</title><!--V2CSS--><!--PCSS-->'+CSS+CSSB+'</head><body><!--SPRITE-->'+ICONS+''.join(B)+'</body></html>'
open(os.path.join(D,'bk.html'),'w').write(html);print('ok')
