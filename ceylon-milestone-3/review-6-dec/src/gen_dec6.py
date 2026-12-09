# Akila 6 Dec comments 01, 08, 09, 10, 11 and the WhatsApp question on price lines.
import os,re
D=os.path.dirname(os.path.abspath(__file__))
def load(fn,stop):
    ns={'__file__':os.path.join(D,fn)};exec(open(os.path.join(D,fn)).read().split(stop)[0],ns);return ns
A=load('gen_dash.py','\nhtml=')
Bk=load('gen_bk.py','\nhtml=')
N=load('gen_nav.py','G=[]')
F={re.search(r'id="(\w+)"',x).group(1):x for x in A['F'] if 'id="' in x}
frame=A['frame'];hd=A['hd'];pill=A['pill'];br=A['br']
OUT=[]
# ---- 01 + 10  P2.1 bookings: Calendar hidden, end of list ----
z2=F['z2'].replace('<div class="seg"><span class="on">List</span><span>Calendar</span></div>','<span class="btn sm"><svg class="i s"><use href="#cal"/></svg>Jump to a date</span>')
emma=br('5:30 AM','sigiriya','Emma Walsh','Sigiriya sunrise climb · 2 adults',pill('New message','info'),'300.17','Pickup Sigiriya 4:45 AM')
assert emma in z2
endl='''<div class="lend"><div><b>That's the next 7 days</b><span>14 bookings, Tue 22 to Mon 28 Sep. Search by name or booking reference to find anything further out.</span></div><div style="display:flex;gap:10px"><span class="btn sm"><svg class="i s"><use href="#cal"/></svg>Jump to a date</span><span class="btn sm d">Show the next 7 days</span></div></div>
<div class="lpg"><b>Past and Cancelled</b> use pages of 25: <span class="pgn"><span class="on">1</span><span>2</span><span>3</span><span>…</span><span>12</span><span>Next</span></span></div>'''
z2=z2.replace(emma,emma+endl).replace('id="z2"','id="e1"').replace('data-name="Partner · Bookings · Upcoming · desktop 1440"','data-name="P2.1 · Bookings · upcoming, next 7 days, end of list · Calendar hidden until the transport flow · desktop"')
OUT.append(z2)
# ---- 08  P6.1 messages: who said what, read receipts ----
z9=F['z9']
old=z9[z9.index('<div class="zbub">'):z9.index('<div class="zcomp">')]
new='''<div class="zbub">
    <span class="zsys">Booked Mon 7 Sep</span>
    <div class="mg them"><span class="av2">EW</span><div><span class="nm">Emma Walsh · traveller</span><div class="zb">Hi Arkam, we're so excited for the sunrise climb! 🌅</div><small class="rcpt">Mon 7 Sep, 6:02 PM</small></div></div>
    <div class="mg mine"><div><span class="nm">You · Arkam Sahdi Tours</span><div class="zb me2">Hi Emma, thanks for booking! Pickup is at 4:45 AM from your hotel. Bring a light jacket, it's cool before sunrise.</div><small class="rcpt">Mon 7 Sep, 6:40 PM · <b class="rd">✓✓ Read 6:52 PM</b></small></div></div>
    <span class="zsys">Today</span>
    <div class="mg them"><span class="av2">EW</span><div><span class="nm">Emma Walsh · traveller</span><div class="zb">Hi! Could you pick us up from our hotel in Dambulla instead of Sigiriya? We've changed our plans. It's the Amaya Lake hotel.</div></div></div>
    <div class="mg them cont"><span class="av2 sp"></span><div><div class="zb">Sorry for the late change!</div><small class="rcpt">7:19 AM</small></div></div>
    <div class="mg mine"><div><div class="zb me2">Let me check with Nuwan, our guide. I'll confirm in 10 minutes.</div><small class="rcpt">7:25 AM · <b>✓ Delivered</b></small></div></div>
   </div>
   '''
z9=z9.replace(old,new).replace('id="z9"','id="e2"').replace('class="fig-frame screen"','class="fig-frame screen e2fix"').replace('data-name="Partner · Messages · desktop 1440"','data-name="P6.1 · Messages · who said what, and read receipts · desktop"')
OUT.append(z9)
# ---- 11  P8.3 statements: one year at a time ----
z10=F['z10']
z10=z10.replace('<div class="zst">\n  <div>','<div class="zst">\n  <div><div class="yrs"><span class="lb2">Year</span><span class="on">2026</span><span>2025</span><span>2024</span></div>',1)
z10=z10.replace('You joined in May 2026, so these are all your statements.','One year at a time: 12 statements at most, so there are no pages. Pick a year above for older statements.')
z10=z10.replace('<h3>2026 so far</h3>','<h3>2026 so far <small style="font-weight:600;color:var(--mut);font-size:12px">· follows the year you pick</small></h3>')
z10=z10.replace('id="z10"','id="e3"').replace('data-name="Partner · Money · Statements · desktop 1440"','data-name="P8.3 · Money · statements, one year at a time · desktop"')
OUT.append(z10)
# ---- 09  Admin booking page = partner booking page + admin panels ----
trip=Bk['trip'].replace('<span class="lockph"><svg class="i s"><use href="#lock"/></svg>Phone number shows Fri 25 Sep, 5:30 AM, 24 hours before the trip</span><span class="link lk">Message Emma</span>','<span>+353 87 123 4521<br>emma.walsh@example.com</span><span class="adm">Partner sees the phone from Fri 25 Sep, 5:30 AM</span>')
trip=trip.replace('<span>Add-ons</span><b>None</b>','<span>Add-ons</span><b>2, see below</b>').replace('<span>Paid with</span><b>Card, EUR</b>','<span>Paid with</span><b>Card, EUR, pay now</b>')
trip=trip.replace('Bring the spare head torches. Only you and your guides see this.','Bring the spare head torches. <span class="adm">Partner\'s team note</span>').replace(' · <span class="link" style="display:inline">Change</span>','')
def r(a,b,c='',cls=''):return f'<div class="mr {cls}"><span>{a}{f"<small>{c}</small>" if c else ""}</span><b>{b}</b></div>'
RV=r("VAT, the partner's",'15,183.00','€43.08')
money=f'''<div class="card" style="margin-top:16px"><div style="display:flex;justify-content:space-between;align-items:baseline"><h3>Money for this booking</h3><span class="admt">Admin only</span></div><p class="lead">Emma paid €306.33 by card. Shown in LKR at the booking-day rate (1 EUR = 352.46 LKR), with the EUR underneath. Partners see only their own part.</p>
<div class="m3">
 <div><div class="mh">Emma paid</div>{r('Experience price','84,350.00','€239.32')}{RV}{r('Platform fee','8,435.00','€23.93')}{r('Total paid','107,968.00','€306.33 · card ••4417','t')}</div>
 <div><div class="mh">Arkam Sahdi Tours receives</div>{r('Price + VAT','99,533.00')}{r('Commission, 10%','−8,435.00')}{r('VAT handling, 4.42% of VAT','−671.79')}{r('Payout','90,426.21','CN-P26-00175 · Tue 29 Sep, scheduled','t')}</div>
 <div><div class="mh">Ceylon Nooks keeps</div>{r('Commission','8,435.00')}{r('Platform fee','8,435.00')}{r('VAT handling fee','671.79')}{r('Card processing, est.','−1,512.00','Airwallex, 1.4%')}{r('Net','16,029.79','','t')}</div>
</div></div>
<div class="card" style="margin-top:16px"><div style="display:flex;justify-content:space-between;align-items:baseline"><h3>Activity</h3><span class="admt">Admin only</span></div>
<div class="act">
 <div><i></i><b>Pickup change asked by Emma</b><span>Tue 22 Sep, 7:18 AM · in Messages, partner hasn't replied</span></div>
 <div><i></i><b>Guide and vehicle set: Nuwan Perera, CAB-4521</b><span>Fri 18 Sep, 4:02 PM · by Arkam</span></div>
 <div><i></i><b>Accepted by the partner, card charged €306.33</b><span>Mon 7 Sep, 9:31 AM · 17 minutes after the request · Airwallex ref PI_7Q2K…81D</span></div>
 <div><i></i><b>Booked by Emma Walsh, card checked</b><span>Mon 7 Sep, 9:14 AM · web, Dublin · policy Moderate v1</span></div>
</div></div>'''
# ---- Akila 8 Dec on A8.1: add-ons as line items, paid-in currency + LKR (≈ USD at booking), every cost line even at 0, net margin %, internal notes ----
EUR=352.46;USDR=301.25
items=[('Sigiriya sunrise climb, 2 adults','Experience',84350.00),('Breakfast box × 2','Add-on',6000.00),('Return transfer to Dambulla','Add-on',9000.00)]
sub=sum(x[2] for x in items);vat=round(sub*.18,2);pf=round(sub*.10,2);tot=sub+vat+pf
com=round(sub*.10,2);vh=round(vat*.0442,2);rev=pf+com+vh;proc=round(tot*.014,2);net=rev-proc;part=sub+vat-com-vh
def e(x):return '€'+f'{x/EUR:,.2f}'
def l(x):return f'{x:,.2f}'
def u(x):return '≈ US$'+f'{x/USDR:,.2f}'
def ml(a,v,sub_='',cls='',neg=False,showu=False):
    sg='−' if neg else ''
    return f'<tr class="{cls}"><td>{a}{f"<small>{sub_}</small>" if sub_ else ""}</td><td>{sg}{e(v)}</td><td>{sg}{l(v)}</td><td class="usd">{u(v) if showu else ""}</td></tr>'
li=''.join(f'<div class="li"><span>{n}<small>{k}</small></span><b>{e(v)}<small>LKR {l(v)}</small></b></div>' for n,k,v in items)
listing=f'''<div class="card" style="margin-top:16px"><div style="display:flex;justify-content:space-between;align-items:baseline"><h3>What Emma booked</h3><span class="admt" style="background:#FDF1EA;color:var(--pri)">Experience</span></div>
<div class="lis">{li}<div class="li tot"><span>Base price, all line items</span><b>{e(sub)}<small>LKR {l(sub)}</small></b></div></div>
<div class="kvg"><div><span>Payment option</span><b>Pay now</b></div><div><span>Card</span><b>Visa ••4417, EUR</b></div><div><span>Rates at booking</span><b>Commission 10% · platform fee 10% · VAT 18%</b></div><div><span>Listing version</span><b>v4, Moderate policy v1</b></div></div></div>'''
money=f'''<div class="card" style="margin-top:16px"><div style="display:flex;justify-content:space-between;align-items:baseline"><h3>Money for this booking</h3><span class="admt">Admin only</span></div>
<p class="lead">In EUR, the currency Emma paid in, and LKR. Listing priced in USD; EUR converted straight to LKR at checkout (1 EUR = 352.46 LKR, Mon 7 Sep, 9:14 AM). USD is shown beside totals only, as the value at booking.</p>
<table class="mt"><tr><th></th><th>EUR, paid</th><th>LKR</th><th>USD at booking</th></tr>
<tr class="sh"><td colspan="4">Emma paid</td></tr>{ml('Base price','sub' and sub,'3 line items, see above')}{ml('VAT collected for the partner, 18%',vat)}{ml('Platform fee, 10%',pf)}{ml('Total paid',tot,'',cls='t',showu=True)}
<tr class="sh"><td colspan="4">Our revenue</td></tr>{ml('Platform fee, 10%',pf)}{ml('Commission, 10%',com)}{ml('VAT handling fee, 4.42% of VAT',vh)}{ml('Revenue',rev,'',cls='t',showu=True)}
<tr class="sh"><td colspan="4">Our costs <small>every line shows, even at 0</small></td></tr>{ml('Payment processing, est.',proc,'Airwallex, 1.4%, final when settled',neg=True)}{ml('Coupon or guest pass',0)}{ml('Affiliate payout',0)}{ml('Partner referral share',0,'Starts with the partner referral programme')}{ml('Our VAT',0,'0% today, until we register')}
<tr class="nm"><td>Net margin <span class="mpill">{net/sub*100:.1f}% of base price</span><small>Revenue minus costs, divided by the base price</small></td><td>{e(net)}</td><td>{l(net)}</td><td class="usd">{u(net)}</td></tr>
<tr class="sh"><td colspan="4">Arkam Sahdi Tours receives</td></tr>{ml('Base price + VAT',sub+vat)}{ml('Commission',com,neg=True)}{ml('VAT handling fee',vh,neg=True)}
<tr class="t"><td>Payout, estimate at booking<small>CN-P26-00175 · Tue 29 Sep · settled amount replaces it, with the difference shown</small></td><td>{e(part)}</td><td>{l(part)}</td><td class="usd">{u(part)}</td></tr>
<tr><td>Settled at payout</td><td></td><td><span class="pend">Pending</span></td><td></td></tr></table></div>
<div class="card" style="margin-top:16px"><div style="display:flex;justify-content:space-between;align-items:baseline"><h3>Internal notes</h3><span class="admt">Admin only</span></div>
<div class="note2"><b>Priya, Tue 22 Sep, 9:02 AM</b>Emma asked support about the pickup change too. Told her Arkam will confirm in Messages.</div>
<div class="ta5">Add a note for the team…</div><div style="display:flex;justify-content:flex-end;margin-top:10px"><span class="btn sm d">Save note</span></div></div>
<div class="card" style="margin-top:16px"><div style="display:flex;justify-content:space-between;align-items:baseline"><h3>Activity</h3><span class="admt">Admin only</span></div>
<div class="act">
 <div><i></i><b>Pickup change asked by Emma</b><span>Tue 22 Sep, 7:18 AM · in Messages, partner hasn't replied</span></div>
 <div><i></i><b>Guide and vehicle set: Nuwan Perera, CAB-4521</b><span>Fri 18 Sep, 4:02 PM · by Arkam</span></div>
 <div><i></i><b>Accepted by the partner, card charged {e(tot)}</b><span>Mon 7 Sep, 9:31 AM · 17 minutes after the request · Airwallex ref PI_7Q2K…81D</span></div>
 <div><i></i><b>Booked by Emma Walsh, card checked</b><span>Mon 7 Sep, 9:14 AM · web, Dublin · policy Moderate v1</span></div>
</div></div>'''
money=listing+money

def stp(t,s_,cls):return f'<div class="sp2 {cls}"><i></i><b>{t}</b><span>{s_}</span></div>'
STATUS=f'''<div class="stc2"><div class="stl"><small>Booking status</small><b>Accepted by the partner</b><span>Arkam accepted it himself, 17 minutes after the request. Card charged straight away.</span></div>
<div class="sps">{stp('Requested','Mon 7 Sep, 9:14 AM · Emma','done')}{stp('Accepted','9:31 AM · by Arkam, manually','done')}{stp('Charged','9:31 AM · €360.80','done')}{stp('Trip','Sat 26 Sep, 5:30 AM','')}</div></div>'''
side=f'''<div class="zside">
 <div class="zbox"><h3>Partner</h3><b>Arkam Sahdi Tours</b><small class="sm2">P-00418 · Sigiriya · since May 2026</small>
  <div class="kv"><span>Phone</span><b>+94 77 412 9930</b></div><div class="kv"><span>Cancellations after accepting</span><b>1.2%</b></div><div class="kv"><span>Refund requests, 90 days</span><b>6</b></div><div class="kv"><span>Reply time</span><b>48 min</b></div>
  <div class="zrow" style="margin-top:12px"><span class="btn sm" style="flex:1">Message partner</span><span class="btn sm" style="flex:1">Open partner</span></div></div>
 <div class="zbox"><h3>Traveller</h3><b>Emma Walsh</b><small class="sm2">Ireland · joined Mar 2025</small>
  <div class="kv"><span>Trips</span><b>3</b></div><div class="kv"><span>Refunds</span><b>None</b></div><div class="kv"><span>Chargebacks</span><b>None</b></div>
  <div class="zrow" style="margin-top:12px"><span class="btn sm" style="flex:1">Message Emma</span><span class="btn sm" style="flex:1">Open traveller</span></div></div>
 <div class="zbox"><h3>Payment</h3>
  <div class="kv"><span>Processor</span><b>Airwallex</b></div><div class="kv"><span>Payment ref</span><b>PI_7Q2K…81D</b></div><div class="kv"><span>Card</span><b>Visa ••4417, EUR</b></div><div class="kv"><span>Paid</span><b>€360.80 · Mon 7 Sep</b></div><div class="kv"><span>Refunds</span><b>None yet</b></div><div class="kv"><span>Invoices</span><b class="link">Receipt · Partner invoice</b></div></div>
 <div class="zbox"><h3>Admin actions</h3><div class="zrow" style="flex-direction:column;align-items:stretch"><span class="btn">Change date, pickup or guests</span><span class="btn">Refund Emma</span><span class="btn">Add an internal note</span></div>
  <div class="zcanc"><span>Partner can't run it?</span><span class="q3">Cancel for the partner</span></div></div>
</div>'''
AN2=[x if x!=('doc','Policies','3') else ('doc','Changes to review','7') for x in N['AN']]
side_nav=N['nav'](AN2,'Bookings','Admin',('AL','Akila Liyanage'),'Admin')
topb=N['topb'].format(t='12:10 PM')
pol=Bk['policy'].replace('50% of your price back','50% of the partner\'s price back')
body=f'''<div class="shell">{side_nav}<div class="mainc">{topb}<div class="px-p" style="padding-top:28px;padding-bottom:56px">
 <span class="zcrumb"><svg class="i s"><use href="#arrow"/></svg>Bookings</span>
 <div class="bh"><div><h1>Emma Walsh · Sat 26 Sep</h1><p>Sigiriya sunrise climb with <b>Arkam Sahdi Tours</b> · booking <b>CNE71232877</b> · booked on Mon 7 Sep 2026, 9:14 AM</p><div class="pills">{pill('Accepted by the partner','ok')+pill('Paid in full','neu')+pill('Unanswered message','info')}</div></div>
 <div style="display:flex;gap:10px"><span class="btn"><svg class="i s"><use href="#dl"/></svg>Guest sheet</span><span class="btn"><svg class="i s"><use href="#chat"/></svg>Open the conversation</span></div></div>
 <div class="bg2"><div>{STATUS}{trip}{pol}{money}</div>{side}</div></div></div></div>'''
OUT.append(f'<div class="fig-frame screen" id="e4" data-name="A8.1 · Bookings · booking page, admin version of P2.5 · desktop" style="width:1440px;background:var(--page)">{body}</div>\n')

li2=''.join(f'<div class="li"><span>{n}<small>{k}</small></span><b>LKR {l(v)}<small>{e(v)}</small></b></div>' for n,k,v in items)
OUT.append(f'''<div class="fig-frame" id="e6" data-name="P2.11 · Booking details · with add-ons · partner view · panel" style="width:640px;background:var(--page)"><div class="card" style="margin:0">
<h3>What Emma booked</h3><p class="lead">Add-ons show as their own lines. Your earnings count every line.</p>
<div class="lis">{li2}<div class="li tot"><span>Your price, all lines</span><b>LKR {l(sub)}<small>{e(sub)}</small></b></div></div>
<table class="mt" style="margin-top:16px"><tr><th></th><th>LKR</th><th>EUR, Emma paid</th></tr>
<tr><td>Your price</td><td>{l(sub)}</td><td>{e(sub)}</td></tr><tr><td>VAT, you pay this to the IRD</td><td>+{l(vat)}</td><td>+{e(vat)}</td></tr><tr><td>Commission</td><td>−{l(com)}</td><td>−{e(com)}</td></tr><tr><td>VAT handling fee</td><td>−{l(vh)}</td><td>−{e(vh)}</td></tr>
<tr class="t"><td>You receive, estimate</td><td>{l(part)}</td><td>{e(part)}</td></tr></table>
<p class="fn2" style="padding:10px 0 0;font-size:12.5px;color:var(--mut)">Lines that don't apply to this booking, such as a referral share, are hidden for partners. Admin sees every line.</p></div></div>''')

def stp(t,s_,cls):return f'<div class="sp2 {cls}"><i></i><b>{t}</b><span>{s_}</span></div>'
STATUS=f'''<div class="stc2"><div class="stl"><small>Booking status</small><b>Accepted by the partner</b><span>Arkam accepted it himself, 17 minutes after the request. Card charged straight away.</span></div>
<div class="sps">{stp('Requested','Mon 7 Sep, 9:14 AM · Emma','done')}{stp('Accepted','9:31 AM · by Arkam, manually','done')}{stp('Charged','9:31 AM · €360.80','done')}{stp('Trip','Sat 26 Sep, 5:30 AM','')}</div></div>'''
def vr(tone,title,who,detail):return f'<div class="vr"><div class="vh"><span class="zp {tone}">{title}</span><span class="who">{who}</span></div><p>{detail}</p></div>'
VARS=(vr('info','Waiting for the partner',"Partner hasn't answered yet",'Request sent Mon 7 Sep, 9:14 AM. Arkam has <b>14 h 20 m</b> left to accept. The card is checked, not charged.')+
 vr('ok','Accepted by the partner','Manually · Arkam Sahdi, 9:31 AM','Accepted 17 minutes after the request. Card charged €360.80.')+
 vr('ok','Accepted automatically','Instant booking · system','This listing uses instant booking, so it was confirmed straight away. Card charged €360.80.')+
 vr('neu','Declined by the partner','Manually · Arkam Sahdi, Mon 7 Sep, 2:05 PM','Reason: "Guide unavailable that day." Offered Sun 27 Sep instead; Emma didn\'t take it. Card never charged. No effect on ranking.')+
 vr('neu','Expired, not answered','Automatically · system, Tue 8 Sep, 9:14 AM','Arkam didn\'t answer within 24 hours. The request closed and the card check was released. Counts towards the partner\'s response rate.')+
 vr('bad','Cancelled by the partner after accepting','Requested by Arkam, approved by Priya (admin), Thu 24 Sep','Reason: heavy rain closed the rock. Emma refunded in full. Counts towards the 3% cancellation rate.')+
 vr('warn','Cancelled by the traveller','Emma, Mon 21 Sep, 6:40 PM','Inside the 50% refund period: Emma got half of €360.80 back, €171.38 after the 5% fee. Refund done automatically.')+
 vr('warn','Cancelled by admin','Priya (admin), Wed 23 Sep, 10:02 AM','Reason recorded: "Duplicate booking, traveller asked us." Full refund.'))
OUT.append(f'''<div class="fig-frame" id="e7" data-name="A8.2 · Booking status · accepted or not, and who declined or cancelled · every state · panel" style="width:760px;background:var(--page)"><div class="card" style="margin:0">
<h3>Booking status on the admin booking page</h3><p class="lead">Shown at the top of A8.1 and as a column in the admin booking list. Admin doesn't answer requests; it only needs to see what happened, who did it, and whether it was automatic.</p>
<div class="vrs">{VARS}</div></div></div>''')
# ---- WhatsApp: price lines by pricing type ----
def box(title,sub,lines,price,fee,vat,note):
    ln=''.join(f'<div class="pl"><span>{a}</span><b>{b}</b></div>' for a,b in lines)
    tot=price+fee+vat
    return f'''<div class="pcase"><div class="pk">{title}</div><p class="ps">{sub}</p><div class="bbx">{ln}<div class="pl sub"><span>Price</span><b>US${price:,.2f}</b></div><div class="pl"><span>Platform fee</span><b>US${fee:,.2f}</b></div><div class="pl"><span>VAT, 18% of the price</span><b>US${vat:,.2f}</b></div><div class="pl tot"><span>Total</span><b>US${tot:,.2f}</b></div></div><p class="pn">{note}</p></div>'''
cases=box('Per person, adults only','The common case today.',[('2 adults × US$100.00','US$200.00')],200,20,36,'One line: count × price each, then the amount.')+\
 box('Per person, with age prices','The partner sets a price for each age band.',[('2 adults × US$100.00','US$200.00'),('3 children, 4 to 11 × US$87.00','US$261.00'),('1 infant, under 4','Free')],461,46.10,82.98,'One line per age band. The age range shows once, on the line. A free band still shows, as "Free", so the guest count adds up.')+\
 box('Private group, one price','The price covers the whole group up to a limit.',[('Private group, up to 6','US$600.00'),('4 guests: 3 adults, 1 child','')],600,60,108,'The group line names the limit. Guests are listed under it with no price, because they don\'t change it.')+\
 box('Private group, extra guests','A base group price, then a price for each extra guest.',[('Private group, up to 4','US$400.00'),('2 extra guests × US$80.00','US$160.00')],560,56,100.80,'Extra guests read like per-person lines, so both models use the same pattern.')
OUT.append(f'''<div class="fig-frame doc" id="e5" data-name="T0.2 · Price lines by pricing type · booking box breakdown (Akila, WhatsApp 6 Dec)" style="width:1440px">
<div class="k">Answer to Akila · WhatsApp 6 Dec</div><h1 style="font-size:40px">How the price lines read for each pricing type</h1>
<p class="lede">Your guess is right, with two additions: group prices name their limit, and free age bands still show. These lines appear when the traveller taps the total in the booking box, at checkout, on the receipt and in the partner's booking page. Prices in the currency the listing is shown in.</p>
<div class="pgrid">{cases}</div>
<div class="c2" style="margin-top:40px;gap:48px"><div><h2>One rule for every line</h2><p class="sub" style="max-width:none">What, how many, × price each, then the amount on the right. Lines without a price (guests inside a group) have no amount. The platform fee and VAT always come after "Price", so the total reads the same everywhere.</p></div>
<div><h2>What developers need from the listing</h2><p class="sub" style="max-width:none">Pricing type (per person or private group), the age bands with their ages and prices (a price of 0 shows "Free"), the group limit, and the price per extra guest if allowed. Partners see the same lines on the booking page, above "Your price".</p></div></div>
</div>''')
CSS6='''<style>
.lis{margin-top:10px;border:1px solid var(--line);border-radius:14px;padding:4px 16px}.li{display:flex;justify-content:space-between;gap:16px;padding:10px 0;border-bottom:1px dashed var(--line);font-size:14px}.li small{display:block;font-size:12px;color:var(--mut);font-weight:500}.li b{text-align:right;white-space:nowrap}.li.tot{border-bottom:0;border-top:1.5px solid var(--ink);font-weight:800}
.kvg{display:grid;grid-template-columns:1fr 1fr;gap:10px 24px;margin-top:14px}.kvg span{display:block;font-size:12px;color:var(--mut);font-weight:700}.kvg b{font-size:14px}
table.mt{width:100%;border-collapse:collapse;margin-top:12px;font-size:13.5px;font-variant-numeric:tabular-nums}table.mt th{text-align:right;font-size:12px;color:var(--mut);padding:6px 0 8px 10px;border-bottom:1px solid var(--line)}table.mt td{text-align:right;padding:7px 0 7px 10px;color:var(--body);border-bottom:1px dashed var(--line)}table.mt td:first-child{text-align:left;padding-left:0}table.mt td small{display:block;font-size:11.5px;color:var(--mut)}
table.mt tr.sh td{font-size:11.5px;font-weight:800;letter-spacing:.4px;text-transform:uppercase;color:var(--pri);padding-top:16px;border-bottom:0}table.mt tr.sh td small{display:inline;text-transform:none;letter-spacing:0;font-weight:600;margin-left:6px}
table.mt tr.t td{font-weight:800;color:var(--ink);border-top:1.5px solid var(--ink);border-bottom:0}table.mt td.usd{color:var(--mut);font-size:12.5px;font-weight:600}
table.mt tr.nm td{background:#EEF7F1;font-weight:800;color:#14532D;padding:12px 10px;border:0}table.mt tr.nm td:first-child{padding-left:12px;border-radius:10px 0 0 10px}table.mt tr.nm td:last-child{border-radius:0 10px 10px 0;padding-right:12px}
.mpill{display:inline-block;margin-left:8px;font-size:12px;background:#fff;border:1px solid #CBE6D5;border-radius:999px;padding:2px 9px;color:#14532D}
.pend{font-size:12px;font-weight:800;color:#B45309;background:#FFF7ED;padding:3px 9px;border-radius:999px}
.note2{background:var(--page);border-radius:12px;padding:10px 14px;font-size:13.5px;color:var(--body);margin-top:10px}.note2 b{display:block;font-size:12.5px;color:var(--ink)}.ta5{margin-top:10px;border:1px solid var(--inp);border-radius:12px;padding:12px 14px;min-height:60px;font-size:14px;color:var(--mut)}
.stc2{display:grid;grid-template-columns:300px 1fr;gap:20px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 20px;margin-bottom:16px}.stl small{display:block;font-size:11.5px;font-weight:800;color:var(--mut);text-transform:uppercase;letter-spacing:.4px}.stl b{display:block;font-size:17px;color:var(--ok);margin-top:2px}.stl span{font-size:13px;color:var(--body)}
.sps{display:grid;grid-template-columns:repeat(4,1fr);gap:0}.sp2{position:relative;padding-top:18px;font-size:12.5px}.sp2 i{position:absolute;top:0;left:0;width:12px;height:12px;border-radius:50%;background:#fff;border:2px solid var(--inp)}.sp2:not(:last-child)::after{content:"";position:absolute;top:5px;left:16px;right:4px;height:2px;background:var(--inp)}.sp2.done i{background:var(--ok);border-color:var(--ok)}.sp2.done::after{background:var(--ok)}.sp2 b{display:block;font-size:13px}.sp2 span{color:var(--mut)}
.vrs{display:flex;flex-direction:column;gap:8px;margin-top:14px}.vr{border:1px solid var(--line);border-radius:12px;padding:10px 14px}.vh{display:flex;justify-content:space-between;align-items:center;gap:10px}.vh .who{font-size:12.5px;font-weight:700;color:var(--ink);text-align:right}.vr p{font-size:13px;color:var(--body);margin-top:6px;line-height:1.5}
.lend{display:flex;justify-content:space-between;align-items:center;gap:20px;margin-top:18px;padding:18px 20px;border:1px dashed var(--inp);border-radius:16px;background:#fff}
.lend b{display:block;font-size:15px}.lend span{font-size:13.5px;color:var(--mut)}
.lpg{margin-top:12px;font-size:13px;color:var(--mut);display:flex;align-items:center;gap:8px}.lpg b{color:var(--ink)}
.pgn{display:inline-flex;gap:4px}.pgn span{min-width:30px;height:30px;padding:0 8px;border:1px solid var(--line);border-radius:8px;display:grid;place-items:center;font-size:12.5px;font-weight:700;color:var(--body);background:#fff}.pgn span.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.e2fix .zbub{overflow:hidden;justify-content:flex-end;min-height:0;flex:1 1 0}.e2fix .zthr{min-height:0;overflow:hidden}.e2fix .zbub>*{flex:none}
.mg{display:flex;gap:10px;align-items:flex-end;width:82%}
.mg.mine{align-self:flex-end;justify-content:flex-end;text-align:right}
.mg .zb{max-width:100%;display:inline-block;text-align:left;align-self:auto}
.mg .nm{display:block;font-size:12px;font-weight:800;color:var(--mut);margin:0 4px 4px}
.mg>div{flex:1;min-width:0}
.mg .rcpt{display:block;font-size:11.5px;color:var(--mut);margin:4px 4px 0}
.mg .rcpt b{font-weight:700;color:var(--mut)}.mg .rcpt b.rd{color:#2563EB}
.mg.cont{margin-top:-6px}
.av2{width:32px;height:32px;border-radius:50%;background:#E4ECF7;color:#244A7A;font-size:12px;font-weight:800;display:grid;place-items:center;flex:none}.av2.sp{background:transparent}
.yrs{display:flex;align-items:center;gap:6px;margin-bottom:14px}.yrs .lb2{font-size:13px;font-weight:700;color:var(--mut);margin-right:4px}
.yrs span:not(.lb2){height:34px;padding:0 14px;border:1px solid var(--line);border-radius:999px;display:grid;place-items:center;font-size:13.5px;font-weight:700;background:#fff}.yrs span.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.adm{display:inline-block;margin-top:6px;font-size:11.5px;font-weight:700;color:#6D28D9;background:#F3EEFF;border-radius:6px;padding:2px 7px}
.admt{font-size:11.5px;font-weight:800;color:#6D28D9;background:#F3EEFF;border-radius:6px;padding:3px 8px}
.m3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:14px}
.m3>div{border:1px solid var(--line);border-radius:14px;padding:14px 16px}
.m3 .mh{font-size:13px;font-weight:800;margin-bottom:6px}
.mr{display:flex;justify-content:space-between;gap:10px;padding:7px 0;font-size:13px;color:var(--body);border-bottom:1px dashed var(--line);font-variant-numeric:tabular-nums}
.mr small{display:block;font-size:11.5px;color:var(--mut)}.mr b{color:var(--ink);white-space:nowrap}
.mr.t{border-bottom:0;border-top:1.5px solid var(--ink);margin-top:4px;font-weight:800}
.act{margin-top:12px;border-left:2px solid var(--line);padding-left:18px;display:flex;flex-direction:column;gap:14px}
.act div{position:relative}.act i{position:absolute;left:-24px;top:4px;width:10px;height:10px;border-radius:50%;background:var(--pri);border:2px solid #fff}
.act b{display:block;font-size:14px}.act span{font-size:12.5px;color:var(--mut)}
.sm2{display:block;font-size:12.5px;color:var(--mut);margin:2px 0 8px}
.pgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:40px}
.pcase .pk{font-size:16px;font-weight:800}.pcase .ps{font-size:13.5px;color:var(--mut);margin-top:4px;min-height:38px}
.bbx{margin-top:12px;border:1px solid var(--line);border-radius:16px;padding:14px 16px;background:#fff;box-shadow:0 6px 20px rgba(0,0,0,.05)}
.pl{display:flex;justify-content:space-between;gap:10px;padding:7px 0;font-size:14px;color:var(--body);font-variant-numeric:tabular-nums}.pl b{color:var(--ink);white-space:nowrap}
.pl.sub{border-top:1px solid var(--line);margin-top:4px;padding-top:10px;font-weight:700}
.pl.tot{border-top:1.5px solid var(--ink);margin-top:4px;padding-top:10px;font-weight:800;font-size:15px}
.pn{font-size:13px;color:var(--body);margin-top:12px;line-height:1.5}
</style>'''
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Akila 6 Dec</title><!--V2CSS--><!--PCSS-->'+A['CSS']+Bk['CSSB']+N['CSSN']+CSS6+'</head><body><!--SPRITE-->'+A['ICONS']+''.join(OUT)+'</body></html>'
open(os.path.join(D,'dec6.html'),'w').write(html);print('ok',len(OUT))
