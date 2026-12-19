# Admin on phones (13 Dec): a phone version of every admin desktop screen (A1-A9), same content as desktop.
# One admin phone shell: header with menu button, logo, "Admin", search and notifications (as A8.3).
import os
D=os.path.dirname(os.path.abspath(__file__))
K={'__file__':os.path.join(D,'gen_kit.py')};exec(open(os.path.join(D,'gen_kit.py')).read(),K)
g=K.__getitem__
field,inp,area,sel,chips,cards,seg,upload,filerow,note,ic,phone=[g(x) for x in 'field inp area sel chips cards seg upload filerow note ic phone'.split()]
CSSM=open(os.path.join(D,'gen_bmob.py')).read().split("CSSM='''")[1].split("'''")[0]

HD='<div class="ah"><span class="mb3"><i></i><i></i><i></i></span><!--LOGO--><span class="tag3">Admin</span><span class="sp4"></span><span class="ib"><svg class="i"><use href="#search"/></svg></span><span class="ib"><svg class="i"><use href="#bell"/></svg><em></em></span></div>'
def back(t):return f'<div class="xb">{ic("lft","i s")}<span>{t}</span></div>'
def T(t,lead=''):return f'<h1 class="t1">{t}</h1>'+(f'<p class="lead2">{lead}</p>' if lead else '')
def dd(t):return f'<div class="dd">{t}{ic("dn","i s")}</div>'
def card(body,cls=''):return f'<div class="xc {cls}">{body}</div>'
def kv(rows,cls=''):return '<div class="xkv '+cls+'">'+''.join(f'<div><span>{a}</span><b>{b}</b></div>' for a,b in rows)+'</div>'
def pill(t,c):return f'<span class="sp3 {c}">{t}</span>'
def stat(a,b,c=''):return f'<div class="xs"><small>{a}</small><b>{b}</b>{f"<span>{c}</span>" if c else ""}</div>'
def stats(items):return '<div class="xsg">'+''.join(stat(*i) for i in items)+'</div>'
def h2(t,s=''):return f'<h2 class="xh">{t}</h2>'+(f'<p class="xhs">{s}</p>' if s else '')
def bar(btns):return '<div class="mfb">'+''.join(btns)+'</div>'
def B(t,c=''):return f'<span class="kb {c}">{t}</span>'
def money(rows):
    h='<div class="xm">'
    for r in rows:
        a,b=r[0],r[1];c=r[2] if len(r)>2 else ''
        h+=f'<div class="{c}"><span>{a}</span><b>{b}</b></div>'
    return h+'</div>'
def scr(body,foot=''):return HD+f'<div class="pb">{body}</div>'+foot
F=[]
def add(fid,name,body):F.append(phone(fid,name+' · phone',body))

# ---- A1.1 Overview
OV=T('Overview','<b>7 refund requests are open;</b> 2 partners haven\'t replied in time. 4 payouts are waiting for review before Fri 25 Sep.')+'<div style="margin-top:16px">'+seg(['This week','September','90 days'],on=1)+'</div>'+stats([('Open refund requests','7','2 waiting on partners past their deadline'),('Refunded to travellers','US$6,412','+18% on August · 4.1% of booking value'),('Cancelled by partners after accepting','6','Ceylon Nooks lost US$412 in fees · +2 on August'),('Average decision time','1.6 days','Target 2 to 3 days · 0.4 faster'),('Bookings','612','US$148,930 booking value'),('Declined within 24 hours','23','3.6% of requests · no ranking effect'),('Cancelled by travellers, inside policy','41','5% fee kept: US$318'),('Owed to partners','LKR 18.4m','Estimate, across 4 wallets')])+\
h2('Needs a decision','All 7')+card('<div class="xr"><div><b>Sofia Ricci · partner didn\'t reply</b><small>Blue whale watching · Mirissa Ocean Co.</small></div>'+pill('Trip in 45 h','s-bad')+'</div><div class="xr"><div><b>Emma Walsh · partner agreed 50%</b><small>Sigiriya sunrise climb · Arkam Sahdi Tours</small></div>'+pill('Sat 26 Sep','s-neu')+'</div><div class="xr"><div><b>Hiro Sato · partner says it was their side</b><small>Pigeon Island snorkelling · Trinco Dive Centre</small></div>'+pill('Sun 27 Sep','s-neu')+'</div>')+\
h2('Partners to watch','Last 90 days · cancelled after accepting, and the rate')+''.join(card(f'<div class="xr"><div><b>{n}</b><small>Refunds agreed {r} · declined in 24 h {d} · reply time {t}</small></div>{pill(c,"s-bad" if red else "s-neu")}</div>','tight') for n,c,r,d,t,red in [('Lanka Wild Safaris','3 · 7.3%','2','5','1 h 40 m',True),('Arkam Sahdi Tours','1 · 2.6%','4','2','48 min',False),('Hill Country Rides','2 · 6.1%','1','9','3 h 05 m',True),('Old Town Walks','0 · 0.0%','3','1','35 min',False),('Trinco Dive Centre','0 · 0.0%','2','0','1 h 10 m',False)])+\
'<p class="xn">Red means more than 3% of accepted bookings cancelled: those partners show lower in relevant searches. No penalty fee for now.</p>'+\
h2('Refunds by week','US$, September')+card('<div class="xbars">'+''.join(f'<div><i style="height:{h}px"></i><small>{l}</small></div>' for h,l in [(40,'1–6'),(72,'7–13'),(56,'14–20'),(88,'21–now')])+'</div>')
add('o1','A1.1 · Overview · KPIs',scr(OV))

# ---- A1.3 Finance
FI=T('Finance','1 to 24 Sep, month to date, compared with 1 to 24 Aug.')+'<div class="ctl">'+dd('September')+dd('USD')+'</div>'+\
card('<div class="xr"><div><b>Money held vs money owed</b><small>Funds cover liabilities · target at least 1.05×</small></div><b class="xbig">1.12×</b></div>'+money([('Airwallex wallets, 6 currencies','US$71,240'),('Bank account, AUD','US$5,380'),('Held','US$76,620','tot'),('Partner payouts, trips not started','US$61,080'),('VAT due to the IRD','US$4,781'),('Refunds approved, not paid yet','US$2,140'),('Open disputes','US$410'),('Owed','US$68,411','tot')])+'<p class="xn">✓ Last reconciled Thu 24 Sep, 6:00 AM · 3 unmatched transactions · <span class="lnk">Open the ledger</span></p>')+\
stats([('Booking value','US$148,930','612 bookings · +11%'),('Ceylon Nooks revenue','US$26,564','+9% · 17.8% take rate'),('Refunded to travellers','US$6,412','4.1% of booking value'),('Owed to partners','US$61,080','LKR 18.4m · trips not started')])+\
h2('Revenue after costs','1–24 Sep, US$')+card(money([('Commission · 8.5%','12,621'),('Platform fee · 8.5%','12,621'),('VAT handling fee · 0.7%','1,004'),('Fees kept on refunds · 0.2%','318'),('Revenue · 17.8%','26,564','tot'),('Payment processing · 2.2%','−3,276'),('Net revenue · 15.6% net take rate','23,288','tot g')]))+\
h2('Needs action')+card('<div class="xr"><div><b>Payouts on hold</b><small>3 partners · missing or unverified bank details</small></div><b>LKR 412,800</b></div><div class="xr"><div><b>Oldest refund in the queue</b><small>Target: decided within 3 days</small></div><b class="hot2">6 days</b></div><div class="xr"><div><b>Top 5 partners\' share</b><small>Watch above 40% · limit 50%</small></div><b>41%</b></div>')+\
h2('Revenue by month','US$ · with take rate')+card('<div class="xbars">'+''.join(f'<div><i style="height:{h}px"></i><small>{l}</small></div>' for h,l in [(45,'Apr'),(51,'May'),(54,'Jun'),(66,'Jul'),(100,'Aug'),(85,'Sep')])+'</div>')+\
h2('What\'s coming next')+card(money([('Next 30 days · 688 trips','US$162,400'),('Next 60 days · 1,041 trips','US$248,900'),('Next 90 days · 1,262 trips','US$301,300'),('Payouts due in the next 14 days','LKR 9.8m')]))+\
h2('VAT payable')+card(money([('Next IRD filing','Thu 15 Oct 2026'),('Amount due, September','US$4,781 · LKR 1.44m','tot')]))
add('o2','A1.3 · Finance · platform health and money',scr(FI))

# ---- A1.4 period sheet
PS=scr(T('Finance','1 to 24 Sep, month to date.')+'<div class="ctl">'+dd('September')+dd('USD')+'</div>')+f'''<div class="dim"></div><div class="sheet"><span class="grab"></span><div class="sh3"><b>Period</b></div>
<div class="opts2">{"".join(f'<span class="{"on" if x=="Custom range" else ""}">{x}</span>' for x in ['This week','September','Last 90 days','Last 6 months','Last 12 months','This year, 2026','Last year, 2025','Custom range'])}</div>
<div class="fg2">{field('From',inp('1 Jul 2026'))}{field('To',inp('24 Sep 2026'))}</div>
<div class="kcb on"><i>✓</i><span>Compare with the same days last period: 1 Apr to 24 Jun</span></div>
<p class="xn">Comparisons always use the same number of days. A period that hasn't ended is labelled "to date".</p>
<div class="sbf"><span class="btn3">Cancel</span><span class="btn3 pri">Apply</span></div></div>'''
add('o3','A1.4 · Finance · more periods and a custom range · sheet',PS)

# ---- A1.5 menu
MENU=[('today','Overview',''),'Operations',('cal','Bookings',''),('back','Refunds and cancellations','7'),('chat','Messages','3'),'Partners and listings',('users','Partners','2'),('list','Listings',''),('star','Reviews','4'),('doc','Changes to review','7'),('car','Transport',''),'Money',('cash','Finance',''),('wallet','Payouts','4'),('bank','Wallets',''),'People',('user','Travellers',''),('gear','Settings','')]
mh=''
for it in MENU:
    if isinstance(it,str):mh+=f'<div class="xg">{it}</div>';continue
    i,n,c=it;mh+=f'<div class="xi{" on" if n=="Overview" else ""}">{ic(i)}<span>{n}</span>{f"<em>{c}</em>" if c else ""}</div>'
MN=f'<div class="xdr"><div class="xdr-h"><!--LOGO--><span class="tag3">Admin</span><span class="sp4"></span><span class="ib">{ic("x","i s")}</span></div>{mh}<div class="xwho"><span class="av3">AL</span><div><b>Akila Liyanage</b><small>Admin</small></div></div></div>'
add('o4','A1.5 · Admin menu · open',MN)

# ---- A2.1 refunds queue
def rq(n,when,li,st,cls,due=''):
    return card(f'<div class="r1"><div><b>{n}</b><small>{li}</small></div>{pill(when,cls)}</div><div class="hw2">{st}</div>')
A21=T('Refunds','<b>4 need a decision.</b> Sofia\'s trip starts first, in 45 hours.')+'<div class="ctl">'+dd('To decide · 4')+'<span class="fb">'+ic('filter','i s')+'Filters</span></div>'+\
note('<b>2 can be applied together.</b> The partner agreed or it was their side, no trip has started and nothing is flagged. <span class="lnk">Review 2</span>','blue')+'<div class="cards">'+\
rq('Sofia Ricci','Trip in 45 h','Blue whale watching · Mirissa Ocean Co.','Partner didn\'t reply in time · policy gives 50%','s-bad')+rq('Emma Walsh','Sat 26 Sep','Sigiriya sunrise climb · Arkam Sahdi','Partner agreed to 50% back','s-neu')+rq('Hiro Sato','Sun 27 Sep','Pigeon Island snorkelling · Trinco Dive Centre','Partner says it was on their side','s-neu')+rq('Ravi Menon','Mon 28 Sep','Galle Fort walk · Old Town Walks','Partner wants to keep the policy','s-neu')+'</div>'
add('r1','A2.1 · Refunds · to decide',scr(A21))

# ---- A2.2 decide Sofia (no reply)
A22=back('Refunds')+T('Sofia Ricci asked for a refund','Blue whale watching with Mirissa Ocean Co. · Thu 24 Sep, 9:30 AM · 2 adults · paid GBP 151.68 (USD 192.00) by card')+\
card('<div class="hw2"><b>Sofia says</b></div><p class="xq">“The coast road is closed after the landslide near Galle, and the bus company says it won\'t reopen before Friday. We can\'t get to Mirissa.”</p><span class="tg4">Road closed</span> <span class="lnk xs2">news.lk/landslide-galle</span>')+\
card(kv([('The policy gives','50% back'),('The partner','No reply'),('The traveller','First request')])+'<p class="xn">Custom v2, the version Sofia booked under (changed to v3 on Mon 14 Sep). The partner\'s 12 hour window closed today at 9:30 AM. 3 trips since March 2025, no refunds.</p>')+\
h2('Your decision')+card(field('Refund, % of the partner\'s price',seg(['Policy, 50%','Full','Other %'],on=1),'USD 150.00 price. VAT and service fee follow the same %.')+field('Processing fee, 5% of the refund',seg(['Standard, USD 9.60','Waived'],on=1))+field('Reason, for the record',sel('Medical or emergency'),'Needed when you go beyond the policy or waive the fee.'))+\
h2('Money','Admin only')+card(money([('Sofia gets back','USD 192.00','tot g'),('GBP 151.68 to her card',''),('Mirissa Ocean Co. now receives','USD 0.00'),('Not paid out yet, so nothing to recover',''),('Ceylon Nooks net','−USD 6.92','tot'),('Card fee as reported by Airwallex','−6.92')]))+'<p class="xn"><span class="lnk">Preview the emails</span></p>'
add('r2','A2.1 · Refunds · to decide · Sofia\'s request open, partner didn\'t reply',scr(A22,bar([B('Decline'),B('Refund USD 192.00','pri')])))

# ---- A2.3 partner agreed (Emma)  (desktop A2.2 panel)
A23=back('Refunds')+T('Arkam agreed to refund 50% of his price','“Happy to refund half. The permit is already paid.” · Strict policy gives no refund at this point · Emma paid AUD 541.18 (USD 358.40)')+\
note('<b>Partner agreed:</b> their answer is already filled in.','ok')+h2('Your decision')+card(field('Refund, % of the partner\'s price',seg(['Partner\'s 50%','Full','Other %'],on=0),'USD 280.00 price')+field('Processing fee, 5% of the refund',seg(['Standard, USD 8.96','Waived'],on=0))+field('Reason',sel('Partner agreed to it')))+\
h2('Money','Admin only')+card(money([('Emma gets back','USD 170.24','tot g'),('AUD 257.06 to her card',''),('Arkam Sahdi now receives','USD 150.09','tot'),('Price, 50%','140.00'),('VAT and service fee','39.20'),('Ceylon Nooks net','USD 25.59','tot'),('Service fee kept','14.00'),('Commission and VAT handling','15.11'),('Processing fee','8.96'),('Card fee, not returned','−12.48')]))+'<p class="xn">Can be applied in bulk.</p>'
add('r3','A2.2 · Decision · partner agreed',scr(A23,bar([B('Decline'),B('Refund USD 170.24','pri')])))

# ---- A2.4 partner's side (Hiro)
A24=back('Refunds')+T('Trinco Dive Centre says it was on their side','“Rough seas forecast. All Sunday dives are cancelled.” · Hiro paid USD 220.00 · partner not registered for VAT')+\
note('<b>Full refund, no fee, locked.</b> Always full when it\'s the partner\'s side. No fee when it\'s the partner\'s or our side.','blue')+card(kv([('Refund','Full'),('Processing fee','None'),('Reason','Partner cancelled or at fault')]))+\
h2('Money','Admin only')+card(money([('Hiro gets back','USD 220.00','tot g'),('Trinco Dive Centre now receives','USD 0.00','tot'),('Would have received','184.00'),('Ceylon Nooks net','−USD 7.78','tot'),('Card fee, not returned','−7.78')]))+'<p class="xn">Can be applied in bulk.</p>'
add('r4','A2.3 · Decision · on the partner\'s side',scr(A24,bar([B('Refund USD 220.00','pri')])))

# ---- A2.5 decline (Ravi)
A25=back('Refunds')+T('Old Town Walks wants to keep the policy','“He booked the private guide for the whole morning; we turned away two groups.” · Moderate gives no refund · Ravi paid USD 115.20 · 2 earlier refunds in 12 months')+\
note('<b>Declining:</b> the booking stays on, with a calm note to the traveller.','warn')+card(field('Refund',seg(['No refund','Full','Other %'],on=0))+field('Reason',sel('Outside policy window'))+field('Note to Ravi',area('We\'re sorry, we can\'t refund this one: it\'s inside the no-refund period, and the guide has kept the morning for you. Your walk is still on for Mon 28 Sep at 8:00 AM, and you can move it to another date for free until Sun 27 Sep.',h=150)))+\
card(money([('Ravi gets back','USD 0.00'),('Old Town Walks receives','USD 96.48'),('Ceylon Nooks net, after card fee 4.27','USD 14.45'),('Booking','Still on','tot')]))+card('<b class="hw2">Email preview to Ravi</b><p class="xn">About your refund request for Galle Fort walk. We\'re sorry, we can\'t refund this one… Your walk is still on for Mon 28 Sep at 8:00 AM. <span class="lnk">Change the date</span></p>')
add('r5','A2.4 · Decision · decline, booking stays on',scr(A25,bar([B('Back'),B('Decline and tell Ravi','pri')])))

# ---- A3.1 waiting
A31=T('Refunds','<b>2 are with partners.</b> They come back here when the partner replies or the window closes.')+'<div class="ctl">'+dd('With partners · 2')+'</div><div class="cards">'+\
card('<div class="r1"><div><b>Chloe Martin</b><small>Nine Arch Bridge and Little Adam\'s Peak · Hill Country Walks</small></div>'+pill('Reply in 9 h 12 m','s-wait')+'</div><div class="hw2">Waiting for the partner · trip Sat 26 Sep</div>')+\
card('<div class="r1"><div><b>Hannah Becker</b><small>Sigiriya sunrise climb · Arkam Sahdi</small></div>'+pill('Accept by 9:00 AM','s-wait')+'</div><div class="hw2">Date offered, waiting for Hannah</div>')+'</div>'+\
h2('Chloe Martin','Paid EUR 104.63 (USD 115.20) · CNE71232051')+card(kv([('The partner has','9 h 12 m'),('The policy gives','No refund'),('The traveller','First request')])+'<p class="xq">“I missed my train from Kandy and the next one gets in after the walk starts. Could I move it or get something back?”</p><span class="tg4">Travel changed</span><p class="xn">To reply by 9:22 PM today. Reminder sent automatically at 3 hours left. Step in now only if it can\'t wait.</p>')+\
'<div class="xbtns">'+B('Send a reminder now')+B('Message the partner')+B('Decide now without waiting')+'</div>'
add('r6','A3.1 · Refunds · waiting on partners',scr(A31))

# ---- A3.2 apply together
A32=back('Refunds')+T('Apply 2 refunds together?','Only requests where the partner agreed or said it was their side, the trip hasn\'t started, the policy version matches and nothing is flagged.')+\
card('<div class="r1"><div><b>Emma Walsh</b><small>Sigiriya · Arkam Sahdi</small></div>'+pill('50%, partner agreed','s-ok')+'</div>'+money([('Traveller gets','USD 170.24'),('Partner now','150.09'),('Our net · standard fee','25.59')]))+\
card('<div class="r1"><div><b>Hiro Sato</b><small>Pigeon Island · Trinco Dive Centre</small></div>'+pill('Full, partner\'s side','s-ok')+'</div>'+money([('Traveller gets','USD 220.00'),('Partner now','0.00'),('Our net · no fee','−7.78')]))+\
card(money([('Travellers get','USD 390.24','tot g'),('Partners now','150.09'),('Our net','17.81','tot')]))+note('<b>Email and WhatsApp both sides.</b> Each traveller and partner gets their own outcome message.')
add('r7','A3.2 · Refunds · apply 2 together',scr(A32,bar([B('One by one'),B('Refund USD 390.24','pri')])))

# ---- A4.1 queue
def cq(kind,who,what,tags,age,risk=False):
    t=''.join(f'<span class="tg4{" red" if (risk and x=="Bank details") else ""}">{x}</span>' for x in tags)
    return card(f'<div class="r1"><div><b>{who}</b><small>{what}</small></div>{pill(age,"s-neu")}</div><div class="r2">{pill(kind,"s-wait")}<div class="xtags">{t}</div></div>')
A41=T('Changes to review','<b>7 waiting.</b> Live listings and profiles stay as they are until you approve.')+'<div class="ctl">'+dd('All · 7')+'</div>'+'<div class="cards">'+\
cq('Listing edit','Trinco Dive Centre','Pigeon Island snorkelling · live, 12 upcoming bookings',['Cancellation policy','Price','Photos'],'2 days')+cq('Profile edit','Hill Country Walks','Business profile · payouts held until approved',['Phone','Bank details'],'1 day',True)+\
cq('New listing','Hill Country Walks','Ella rock sunrise hike · 9 sections, all new',['Full review'],'1 day')+cq('Listing edit','Arkam Sahdi Tours','Sigiriya sunrise climb · live, 31 upcoming bookings',['Itinerary','Add-ons'],'6 hours')+\
cq('New listing','Old Town Walks','Galle Fort by night · 9 sections, all new',['Full review'],'5 hours')+cq('Profile edit','Mirissa Ocean Co.','Business profile',['Business name','Logo'],'3 hours')+cq('Listing edit','Lanka Wild Safaris','Yala leopard safari · live, 8 upcoming bookings',['Meeting point'],'2 hours')+'</div>'+\
'<p class="xn">Edits open on what changed. Red tag: a high-risk change.</p>'
add('c1','A4.1 · Changes to review · one queue',scr(A41))

# ---- A4.2 listing edit
def lvp(a,b,lab='Live now',lab2='Proposed'):return f'<div class="xlv"><div><small>{lab}</small><b>{a}</b></div><div class="pr"><small>{lab2}</small><b>{b}</b></div></div>'
A42=back('Changes to review')+T('Trinco Dive Centre changed Pigeon Island snorkelling','Submitted Tue 22 Sep, 4:10 PM by Nadeesha Fernando · live since Mon 3 Aug · 12 upcoming bookings')+\
note('The live version stays on sale until you decide. The changes go live together when you approve.','blue')+'<p class="xn"><b>3 of 9 sections changed</b> · <span class="lnk">Version history (2)</span></p>'+\
h2('Price')+card(lvp('Adult US$60.00','US$72.00 · +20%')+lvp('Child, 4 to 11 US$40.00','US$40.00 · no change')+'<p class="xn">Within the usual range for snorkelling trips from Nilaveli (US$55 to 85). The 12 upcoming bookings keep their price.</p>')+\
h2('Photos')+card('<div class="xph">'+''.join(f'<img src="@img:{m}:200" alt="">' for m in ['trincomalee','mirissa-whale','galle-fort'])+'</div><p class="xn">Added 2 · removed 1 · unchanged 5. Check new photos are the partner\'s own and show the real boat and site.</p>')+\
h2('Cancellation policy')+card(lvp('v1 · 7+ days 100% · 2+ days 50% · then none','v2 · 14+ days 100% · 7+ days 50% · 3+ days 25% · then none')+'<p class="xn">✓ Refund goes down as the trip gets closer · ✓ 3 tiers, within the limit of 4 · ✓ 12 upcoming bookings keep v1</p><p class="xn wrn3">⚠ Stricter in the first week: cancelling 10 days before now gets 50%, not 100%</p><p class="xq">"Boat costs went up and we kept losing full boats to late cancellations. The 25% tier is for people who cancel because of rough seas forecasts."</p>')+\
'<p class="xn">6 sections unchanged: title and description · itinerary · what\'s included · meeting point · add-ons · FAQs</p>'
add('c2','A4.2 · Listing edit review · only what changed',scr(A42,bar([B('Send back with a note'),B('Approve and go live','pri')])))

# ---- A4.3 profile edit
A43=back('Changes to review')+T('Hill Country Walks changed their business profile','Submitted Mon 21 Sep, 8:47 PM by the account owner · partner since March 2026 · 4 live listings')+\
note('Payouts to this partner are held until you approve or reject the bank change.','warn')+h2('Bank details','Changed · high risk')+card(lvp('Commercial Bank of Ceylon','Sampath Bank','Bank, live','Proposed')+lvp('••4471 · Hill Country Walks (Pvt) Ltd','••9902 · S. Perera','Account, live','Proposed')+\
'<p class="xn">✓ Airwallex verified the account exists</p><p class="xn wrn3">⚠ Name on the account: S. Perera, business: Hill Country Walks (Pvt) Ltd</p><p class="xn wrn3">⚠ Changed together with the phone number</p><p class="xn">LKR 512,334 due Fri 25 Sep is held. Call the partner on their number from before the change to confirm it was them.</p>')+\
h2('Phone')+card(lvp('+94 77 341 2208','+94 71 990 5531','Business phone, live','Proposed')+'<p class="xn">Travellers see this 24 hours before a trip.</p>')+\
'<p class="xn">5 sections unchanged · <span class="lnk">Show the full profile</span></p>'+card(field('Note to the partner, needed if you reject',area('',ph='They see this in Account and by email.',h=72)))
add('c3','A4.3 · Profile edit review · bank details changed',scr(A43,bar([B('Reject'),B('Approve after the call','pri')])))

# ---- A4.4 new listing (19 Dec)
def kvp(rows):return ''.join(f'<p class="xn"><b>{a}</b> · {b}</p>' for a,b in rows)
def okp(*xs):return ''.join(f'<p class="xn{" wrn3" if x.startswith("!") else ""}">{"⚠ " if x.startswith("!") else "✓ "}{x.lstrip("!")}</p>' for x in xs)
A44=back('Changes to review')+T('Hill Country Walks sent a new listing: Ella Rock sunrise hike','Submitted Mon 21 Sep, 6:20 PM by Dilani Fernando · not live yet · decide by Wed 23 Sep')+\
card('<p class="xn"><b>Hill Country Walks</b> · approved partner since Mar 2026 · 4 live listings · 4.7 ★ from 58 reviews</p><span class="lnk">Partner page</span>')+\
note('Nothing is live yet. The partner sees "With our team" on their Listings page (P7.1) until you decide.','blue')+'<p class="xn"><b>9 of 9 sections new</b> · <span class="lnk">Preview as travellers see it</span></p>'+\
h2('1 · Basics')+card(kvp([('Title','Ella Rock sunrise hike, with breakfast at the top'),('Type','Hiking and nature · private')])+okp('Title says what it is and where','No phone numbers, emails or links'))+\
h2('2 · Photos')+card('<div class="xph">'+''.join(f'<img src="@img:{m}:200" alt="">' for m in ['ella-nine-arch','adams-peak','pidurangala'])+'</div>'+okp('6 photos, at least 5','Reverse image search: no matches','!Photo 3 shows Pidurangala, not Ella Rock'))+\
h2('3 · Itinerary')+card(kvp([('Format','One session · 4:30 AM · about 5 hours'),('Who can join','Adults and children 10+ · 1 to 4')])+okp('Times add up to the length'))+\
h2('4 · Price')+card(kvp([('Price','US$85.00 for 1 to 4 · travellers pay US$93.50'),('Add-on','Breakfast upgrade, US$8.00 per person')])+okp('Within the usual range in Ella (US$60 to 110)'))+\
h2("5 · What's included")+card(kvp([('Guests join by','Hotel pickup in Ella'),('Included','Guide, head torch, breakfast, water')])+okp('Fitness and insurance answers given'))+\
h2('6 · Meeting point')+card(kvp([('Pin','Ella Rock trail start, Kital Ella station')])+okp('Pin matches the address','Inside their operating area'))+\
h2('7 · Cancellation policy')+card(kvp([('Moderate','7+ days 100% · 3+ days 50% · then none'),('Booking cutoff','12 hours')])+okp('3 tiers, within the limit of 4'))+\
h2('8 · Availability')+card(kvp([('Runs','Every day, October to April')])+okp('At least 30 days open'))+\
h2('9 · Questions')+card(kvp([('3 questions','Cloudy mornings · children · toilet stop')])+okp('Answers match the listing'))+\
card(field('Note to the partner, needed if you send it back',area('<b>Photos</b> · "Photo 3 is from Pidurangala. Please swap it for one of Ella Rock."',h=72)))
add('c44','A4.4 · New listing review · every section',scr(A44,bar([B('Send back with a note'),B('Approve and go live','pri')])))

# ---- A5.1 checks
def ck(n,li,pol,when,amt,fee,cur,res,cls,extra=''):
    return card(f'<div class="r1"><div><b>{n}</b><small>{li}</small></div>{pill(res,cls)}</div>'+money([('Policy and tier',pol),('Cancelled',when),('Refunded · fee',f'{amt} · {fee}'),('Paid in',cur)])+extra)
A51=T('Automatic refund checks','Cancellations inside a policy are refunded straight away. Each week we pick 10 at random to check the system got it right.')+'<div class="ctl">'+dd('Week of Mon 21 Sep')+'</div>'+stats([('Automatic refunds','46'),('Picked','10'),('Checked','7'),('Flagged','1')])+'<div class="cards">'+\
ck('Liam O\'Brien','Kandy temple and tea · Arkam Sahdi · CNE71229410','Moderate · 100% tier','Fri 18 Sep, 8:41 AM','USD 170.24','8.96','GBP','Flagged','s-bad','<p class="xn wrn3">Full refund ended Fri 18 Sep, 8:00 AM. 41 minutes after the tier ended: should have been 50%. Time zone?</p>')+\
ck('Ana Souza','Sigiriya sunrise climb · Arkam Sahdi','Strict · 50% tier','Sat 19 Sep, 2:10 AM','USD 170.24','8.96','EUR','Right','s-ok')+\
ck('Maya Patel','Ella rock sunrise hike · Hill Country Walks','Moderate · 50% tier','Tue 22 Sep, 1:48 PM','USD 54.72','2.88','USD','To check','s-wait','<div class="xbtns two">'+B('Flag')+B('Mark right','blk')+'</div>')+'</div>'+\
'<p class="xn">Flagged refunds don\'t take money back from the traveller. They go to the finance team to look at the cause.</p>'
add('c4','A5.1 · Refunds · automatic refund checks',scr(A51))

# ---- A6.2 payouts
WAL=[('USD','US$41,280','US$33,940','LKR 12,435,600'),('EUR','€12,730','€10,490','LKR 4,487,000'),('GBP','£9,420','£7,760','LKR 3,603,800'),('AUD','A$18,950','A$15,610','LKR 3,767,800'),('CAD','CA$14,320','CA$11,800','LKR 3,150,400'),('CNY','CN¥21,600','CN¥17,810','LKR 901,200'),('JPY','¥412,000','¥339,700','LKR 829,500')]
def po(n,amt,b,cur,chk,cls,ref):return card(f'<div class="r1"><div><b>{n}</b><small>{ref}</small></div><div class="am"><b>{amt}</b><small>estimate</small></div></div><div class="r2">{pill(chk,cls)}<small class="hw2">{b} · {cur}</small></div>')
A62=T('Payouts','<b>4 ready to pay on Tue 8 Dec.</b> 5 failed need you.')+card('<small class="xhs" style="margin:0">Next automatic run</small><b style="font-family:var(--h);font-size:22px;line-height:1.3">Tue 8 Dec, 6:30 PM</b><p class="xn" style="margin-top:0">Every Tuesday and Friday · Sri Lanka time. Clean payouts go out on their own; only the exceptions wait here.</p><span class="lnk xs2">Payout settings</span>')+\
stats([('Ready to pay','LKR 802,400','4 payouts · 10 bookings'),('On hold','LKR 926,700','5 payouts · 13 bookings'),('Failed, needs action','LKR 1,694,100','5 payouts · 4 currencies'),('Paid in December','LKR 1,386,300','4 payouts · 9 bookings')])+\
h2('Wallets · 7 currencies','Held for trips that haven\'t started · LKR at today\'s rates')+card(''.join(f'<div class="xr"><div><b>{c}</b><small>Held {h} · owed {o}</small></div><b>{l}</b></div>' for c,h,o,l in WAL)+'<div class="xr tot"><div><b>Total</b></div><b>LKR 29,175,300</b></div>')+\
'<div class="ctl">'+dd('Ready · 4')+'</div><div class="cards">'+po('Mahinda Percy Ranjapasksa','LKR 1,121,300','7 bookings','USD · EUR · CNY','High value · over LKR 1m','s-warn','Tangalla · CN-P26-00005')+po('Mahinda Percy Ranjapasksa','LKR 411,650','1 booking','USD','Clean','s-ok','Tangalla · CN-P26-00027')+po('Mangala Samaraweera','LKR 25,890','1 booking','CNY','Clean','s-ok','Akurana · CN-P26-00028')+po('Mangala Samaraweera','LKR 19,160','1 booking','USD','Clean','s-ok','Akurana · CN-P26-00029')+'</div>'
add('y1','A6.2 · Payouts · 7 currency wallets, ready to pay',scr(A62,bar([B('Export'),B('Release 4 to schedule','pri')])))

# ---- A6.3 payout detail
def tr(cur,amt,rate,lkr,st,cls,why=''):return card(f'<div class="r1"><div><b>{cur} · {amt}</b><small>CN-P26-00014-{cur}</small></div>{pill(st,cls)}</div>'+money([('Rate',rate),('LKR',lkr)])+(f'<p class="xn wrn3">{why}</p>' if why else ''),'tight')
A63=back('Payouts · Failed')+T('CN-P26-00014 · Mahinda Percy Ranjapasksa','Tangalla · P-00412 · 8 bookings, trips started 18 Nov · released Mon 30 Nov by Akila Liyanage')+\
note('<b>Partly failed · 4 of 7 transfers need action.</b> 3 scheduled · LKR 1,823,974.70. Bank verified · Commercial Bank ••4471.','warn')+h2('Transfers','One per currency, each converted straight to LKR')+\
tr('USD','US$1,254.76','1 USD = 328.07','LKR 411,649.11','Sends Fri 11 Dec','s-ok')+tr('GBP','£1,063.06','1 GBP = 429.80','LKR 456,903.19','Sends Fri 11 Dec','s-ok')+tr('EUR','€2,656.46','1 EUR = 359.66','LKR 955,422.40','Sends Fri 11 Dec','s-ok')+\
tr('CAD','CA$1,858.33','–','–','Failed','s-bad','Airwallex didn\'t create the transfer. Usually temporary.')+tr('AUD','A$1,930.16','1 AUD = 218.49','LKR 421,720.66','Cancelled','s-neu','The rate quote expired before release. A new rate is quoted on retry.')+\
tr('JPY','¥206,923.48','–','–','Failed','s-bad','Purpose "Professional business services" not accepted. Change it in Settings.')+tr('CNY','CN¥10,240.00','–','–','Failed','s-bad','The payout journal was posted with a zero amount. A system fault: retrying won\'t fix it. Sent to the developer.')+\
h2('Bookings in this payout','Grouped by the currency the traveller paid in')+card('<div class="xr"><div><b>USD · 1 booking</b><small>✓ matches transfer CN-P26-00014-USD</small></div><b>US$1,254.76</b></div><div class="xr"><div><b>GBP · 1 booking</b><small>✓ matches transfer</small></div><b>£1,063.06</b></div><div class="xr"><div><b>EUR · 2 bookings</b><small>✓ matches transfer</small></div><b>€2,656.46</b></div><span class="lnk xs2">Show all 8 bookings</span>')
add('y2','A6.3 · Payout detail · CN-P26-00014',scr(A63,bar([B('Hold'),B('Retry CAD and AUD','pri')])))

# ---- A6.4 failed
def fl(n,ref,state,t,s,btn):return card(f'<div class="r1"><div><b>{n}</b><small>{ref}</small></div>{pill(state,"s-bad")}</div><b class="hw2" style="font-weight:700;color:var(--ink)">{t}</b><p class="xn" style="margin-top:0">{s}</p><div class="xbtns two">{B("Technical detail")}{B(btn,"blk")}</div>')
A64=T('Payouts','<b>5 failed payouts need you.</b> Money for failed transfers stays in its wallet; nothing is lost.')+'<div class="ctl">'+dd('Failed · 5')+'</div><div class="cards">'+\
fl('Mahinda Percy Ranjapasksa','Tangalla · CN-P26-00014','4 need action','3 of 7 transfers failed, 1 cancelled','CAD, JPY and CNY failed. AUD cancelled. USD, GBP and EUR are scheduled.','Open payout')+\
fl('Mangala Samaraweera','Akurana · CN-P26-00008, 00010, 00012','Fix, then retry','Transfer purpose not accepted','Airwallex rejected the purpose "Professional business services" for this bank. Change it to "Tourism services" in Settings, then retry all 3.','Retry 3')+\
fl('Mangala Samaraweera','Akurana · CN-P26-00009','Retry','Airwallex didn\'t create the transfer','Usually temporary. We retried once automatically at 7:32 PM. Retry again, or hold it until the next run.','Retry')+'</div>'+\
'<p class="xn">Failed payouts are grouped by reason, so one fix can retry several.</p>'
add('y3','A6.4 · Payouts · failed, with plain reasons',scr(A64))

# ---- A6.5 settings
A65=back('Payouts')+T('Payout settings','Settings apply to the next run. Every change is logged with who made it.')+\
h2('Schedule','Sri Lanka time')+card(field('Run days',seg(['Mon & Thu','Tue & Fri'],on=1))+field('Run time',inp('6:30 PM'),'Transfers are created at this time')+field('A booking can be paid out',seg(['At start','+24 h','+48 h'],on=1),'After its trip starts, plus a short wait for problems to be reported')+field('Smallest payout',inp('LKR 1,000'),'Smaller amounts carry over to the next run'))+\
h2('Approve automatically','Clean payouts only')+card('<div class="kcb on"><i>✓</i><span>Auto-approve clean payouts: verified bank, no open dispute or refund, under the limit</span></div>'+field('Limit per partner per run',inp('LKR 1,000,000'),'Above this, a payout waits for review'))+\
h2('Always hold for review')+card(''.join(f'<div class="kcb on" style="margin-top:8px"><i>✓</i><span>{x}</span></div>' for x in ['A partner\'s first payout','An open dispute or a pending refund','Bank details not verified','Bank details changed in the last 7 days']))+\
h2('Transfer details')+card(field('Payout currency',inp('LKR',cls='ro'),'Every partner is paid in LKR')+field('Transfer purpose',sel('Tourism services'),'Some banks reject other purposes')+field('Who pays the bank fees',seg(['Ceylon Nooks','Partner'],on=0))+'<div class="kcb on" style="margin-top:16px"><i>✓</i><span>Remittance email: the payout remittance PDF (P8.9) goes to the partner once it is sent</span></div>')+\
h2('When a transfer fails')+card('<div class="kcb on"><i>✓</i><span>Retry automatically, once, an hour later, for temporary errors only</span></div>'+field('Tell the finance team',inp('finance@ceylonnooks.com'),'Email when a transfer fails twice')+field('Other transfers in the same payout',seg(['Keep sending','Hold them all'],on=0)))+\
h2('Changes')+card('<div class="xr"><div><b>Run days changed from Mon & Thu to Tue & Fri</b><small>Akila Liyanage · Mon 30 Nov, 9:12 AM</small></div></div><div class="xr"><div><b>Auto-approve limit changed from LKR 500 to LKR 1,000,000</b><small>Akila Liyanage · Mon 30 Nov, 9:12 AM</small></div></div>')
add('y4','A6.5 · Payouts · settings',scr(A65,bar([B('Cancel'),B('Save settings','pri')])))

# ---- A8.1 booking page
A81=back('Bookings')+T('Emma Walsh · Sat 26 Sep','Sigiriya sunrise climb with Arkam Sahdi Tours · CNE71232877 · booked Mon 7 Sep 2026, 9:14 AM')+\
'<div class="xtags" style="margin-top:12px">'+pill('Accepted by the partner','s-ok')+pill('Paid in full','s-ok')+pill('Unanswered message','s-warn')+'</div>'+\
h2('Booking status')+card('<div class="tlm"><div class="done"><i>✓</i>Requested · Mon 7 Sep, 9:14 AM · Emma</div><div class="done"><i>✓</i>Accepted · 9:31 AM · by Arkam, manually</div><div class="done"><i>✓</i>Charged · 9:31 AM · €360.80</div><div class="now"><i></i>Trip · Sat 26 Sep, 5:30 AM</div></div><p class="xn">Arkam accepted it himself, 17 minutes after the request. Card charged straight away.</p>')+\
note('<b>Pickup change asked, 3 hours ago:</b> “Could you pick us up from Amaya Lake hotel in Dambulla instead?” Reply in Messages, then update the pickup here.','warn')+\
h2('Trip')+card(kv([('When','Sat 26 Sep 2026 · starts 5:30 AM'),('Pickup','4:45 AM · Sigiriya Village Hotel'),('Guests','2 adults · Emma and James Walsh'),('Guide','Nuwan Perera · English'),('Vehicle','Van, CAB-4521 · 7 seats')])+'<p class="xq">“James is vegetarian. We\'d love a photo stop at the Lion\'s Paw on the way down.”</p>')+\
h2('Partner and traveller')+card(kv([('Partner','Arkam Sahdi Tours · P-00418'),('Cancellations after accepting','1.2%'),('Reply time','48 min'),('Traveller','Emma Walsh · Ireland'),('Trips · refunds · chargebacks','3 · none · none')])+'<div class="xbtns two">'+B('Message partner')+B('Message Emma')+'</div>')+\
h2('What Emma booked')+card(money([('Sigiriya sunrise climb, 2 adults','€239.32'),('Breakfast box × 2','€17.02'),('Return transfer to Dambulla','€25.53'),('Base price, all line items','€281.88 · LKR 99,350.00','tot')])+'<p class="xn">Card, pay now · Visa ••4417, EUR · commission 10% · platform fee 10% · VAT 18% · listing v4, Moderate policy v1</p>')+\
h2('Money for this booking','Admin only · 1 EUR = 352.46 LKR at checkout')+card(money([('Total paid','€360.80 · LKR 127,168.00','tot'),('Base price','€281.88'),('VAT collected for the partner, 18%','€50.74'),('Platform fee, 10%','€28.19'),('Revenue','€58.62 · LKR 20,660.43','tot'),('Commission, 10%','€28.19'),('VAT handling fee, 4.42% of VAT','€2.24'),('Payment processing, est.','−€5.05'),('Coupon · affiliate · referral share · our VAT','€0.00'),('Net margin · 19.0% of base price','€53.57 · LKR 18,880.08','tot g'),('Arkam Sahdi Tours receives, estimate','€302.18 · LKR 106,507.57','tot')])+'<p class="xn">CN-P26-00175 · Tue 29 Sep · settled amount replaces it, with the difference shown.</p>')+\
h2('Cancellation policy: Moderate')+card(kv([('Full refund','until Sat 19 Sep, 5:30 AM'),('50% back','until Wed 23 Sep, 5:30 AM'),('No refund','after that')])+'<p class="xn">If Emma cancels now she gets 50% of the partner\'s price back. It happens on its own.</p>')+\
h2('Internal notes','Admin only')+card('<p class="xn" style="margin-top:0"><b>Priya, Tue 22 Sep, 9:02 AM</b><br>Emma asked support about the pickup change too. Told her Arkam will confirm in Messages.</p>'+area('',ph='Add a note for the team…',h=64))+\
h2('Admin actions')+'<div class="xbtns">'+B('Change date, pickup or guests')+B('Refund Emma')+B('Cancel for the partner')+'</div>'
add('b1','A8.1 · Bookings · booking page, admin version',scr(A81))

# ---- A8.2 status variants
def stv(t,cls,who,s):return card(f'{pill(t,cls)}<b class="hw2" style="display:block;margin-top:8px;color:var(--ink);font-weight:700">{who}</b><p class="xn" style="margin-top:4px">{s}</p>','tight')
A82=back('Booking')+T('Booking status','Shown at the top of the booking page and on each card in the bookings list. Admin doesn\'t answer requests; it sees what happened, who did it, and whether it was automatic.')+'<div class="cards">'+\
stv('Waiting for the partner','s-wait','Partner hasn\'t answered yet','Request sent Mon 7 Sep, 9:14 AM. Arkam has 14 h 20 m left to accept. The card is checked, not charged.')+\
stv('Accepted by the partner','s-ok','Manually · Arkam Sahdi, 9:31 AM','Accepted 17 minutes after the request. Card charged €360.80.')+\
stv('Accepted automatically','s-ok','Instant booking · system','This listing uses instant booking, so it was confirmed straight away. Card charged €360.80.')+\
stv('Declined by the partner','s-neu','Manually · Arkam Sahdi, Mon 7 Sep, 2:05 PM','Reason: "Guide unavailable that day." Offered Sun 27 Sep instead; Emma didn\'t take it. Card never charged. No effect on ranking.')+\
stv('Expired, not answered','s-neu','Automatically · system, Tue 8 Sep, 9:14 AM','Arkam didn\'t answer within 24 hours. The request closed and the card check was released. Counts towards the partner\'s response rate.')+\
stv('Cancelled by the partner after accepting','s-bad','Requested by Arkam, approved by Priya (admin), Thu 24 Sep','Reason: heavy rain closed the rock. Emma refunded in full. Counts towards the 3% cancellation rate.')+\
stv('Cancelled by the traveller','s-warn','Emma, Mon 21 Sep, 6:40 PM','Inside the 50% refund period: Emma got half of €360.80 back, €171.38 after the 5% fee. Refund done automatically.')+\
stv('Cancelled by admin','s-warn','Priya (admin), Wed 23 Sep, 10:02 AM','Reason recorded: "Duplicate booking, traveller asked us." Full refund.')+'</div>'
add('b2','A8.2 · Booking status · every state',scr(A82))

# ---- A9.1 reviews
def rs(n):return '<span class="xst">'+''.join(f'<i class="{"on" if k<n else ""}">★</i>' for k in range(5))+'</span>'
def rvc(n,stars,when,li,pa,txt,rep,st,cls):return card(f'<div class="r1"><div><b>{n}</b><small>{when}</small></div>{rs(stars)}</div><div class="r3"><span>{li}</span><span>{pa}</span></div><p class="xq" style="margin:0">{txt}</p><div class="r4"><span>Reply: {rep}</span>{pill(st,cls)}</div>')
A91=T('Reviews','<b>4 need a decision.</b> The oldest removal request is 2 days old.')+stats([('Average rating','4.6 ★','All live experiences'),('Reviews this month','312','+18% on November'),('Partners replying','74%','Within 7 days'),('Waiting on you','4','2 removal requests · 2 held')])+\
'<div class="ctl">'+dd('All reviews · 4,816')+'<span class="fb">'+ic('filter','i s')+'Filters</span></div><div class="cards">'+\
rvc('Mark Davies',1,'Tue 2 Dec','Ella rock sunrise hike','Hill Country Walks','"The hotel in Ella was dirty and the wifi didn\'t work…"','none','Removal requested','s-wait')+\
rvc('Hill Country Walks (reply)',5,'Reply · Mon 8 Dec','Tea country walk from Hatton','Hill Country Walks','"…next time WhatsApp me on 077 123 4567 for a better price"','held','Held: contact details','s-warn')+\
rvc('James Whitaker',2,'Thu 4 Dec','Kandy temple and tea country','Hill Country Walks','"Pickup was 40 minutes late and nobody told us why…"','not yet · 3 days left','Published','s-ok')+\
rvc('Lukas Weber',1,'Mon 1 Dec','Yala leopard safari','Lanka Wild Safaris','"The jeep driver was rude and drove off-road near a leopard…"','replied','Removal requested','s-wait')+'</div>'+\
'<div class="more3"><span>Showing 4 of 4,816</span><span class="btn3">Show 10 more</span></div>'
add('v1','A9.1 · Reviews · all reviews, removal requests, held',scr(A91))

# ---- A9.2 removal
A92=back('Reviews')+T('Remove Mark\'s review?','Hill Country Walks asked on Wed 10 Dec · <b>decide by Fri 12 Dec</b>')+\
card(f'<div class="r1"><div><b>Mark Davies</b><small>Australia · posted Thu 4 Dec</small></div>{rs(1)}</div><div class="r3"><span>Ella rock sunrise hike</span><span>Hill Country Walks</span></div><p class="xq" style="margin:0">"The hotel in Ella was dirty and the wifi didn\'t work. Would not recommend."</p>')+\
h2('What the partner says')+card(pill('Not about the experience','s-wait')+'<p class="xq">"We don\'t arrange hotels on this hike. The guest booked their own guesthouse in Ella; pickup was from there. The hike itself isn\'t mentioned." · Dilani Fernando</p><p class="xn">No files attached. 2 earlier requests from this partner: 1 removed, 1 kept.</p>')+\
h2('Booking facts')+card(kv([('Booking','CNE71230077'),('Trip','Tue 2 Dec, 4:30 AM · took place'),('Paid','US$118.80 in full'),('Refund requests','None'),('Hotel or stay booked with us','No'),('Messages about the hotel','None')]))+\
h2('Your decision')+card(cards([('Remove the review','It disappears from the listing and profile and no longer counts in the rating.'),('Keep it','The review stays. The partner can still reply.'),('Hide part of it','Remove only the words you select, for example a phone number.')],on=0,cols=1)+\
field('Note to the partner',area('The review is about accommodation you don\'t provide, so we\'ve removed it.',h=72),'Shown on their review page.')+field('Note to the guest',area('Thanks for your review. We removed it because it\'s about a stay that wasn\'t part of this experience. You\'re welcome to review the hike itself.',h=96),'Sent by email.'))+\
'<p class="xn">One decision for the whole request. Recorded with your name. Requested by Dilani Wed 10 Dec, 9:12 AM · opened by Priya Thu 11 Dec, 2:40 PM.</p>'
add('v2','A9.2 · Reviews · removal request, one decision',scr(A92,bar([B('Remove the review','pri')])))

# ---- A9.3 held
A93=back('Reviews')+T('A reply was held: it has a phone number','Held automatically on Mon 8 Dec. The review itself is published; only the reply is waiting.')+\
card(f'<div class="r1"><div><b>Sophie Laurent</b><small>France · 5 ★ review · Thu 4 Dec</small></div>{rs(5)}</div><div class="r3"><span>Tea country walk from Hatton</span><span>Hill Country Walks</span></div><p class="xq" style="margin:0">"Nimal is a brilliant guide. He knew every family on the estate…"</p>'+\
'<div class="xheld"><b>Hill Country Walks replied · held</b><p>Merci Sophie! Next time <mark>WhatsApp me on 077 123 4567</mark> <mark>for a better price</mark>, no need to book on the website.</p></div>')+\
h2('What should happen?')+card(cards([('Publish without the highlighted words','The reply goes live as: "Merci Sophie!"'),('Don\'t publish the reply','The partner can write a new one.'),('Publish as written','Only if the flag is wrong.')],on=0,cols=1)+\
field('Note to the partner',area('We removed your phone number and the offer to book outside Ceylon Nooks. Replies are public, and bookings must stay on the platform under the Partner Terms.',h=120))+'<div class="kcb on" style="margin-top:16px"><i>✓</i><span>Add a warning to Hill Country Walks\' account (first warning)</span></div>')+\
card(kv([('Partner rating','4.7 ★ · 58 reviews'),('Replies held before','None'),('Warnings','None')]))+'<p class="xn">Checked for: phone numbers, emails, links, "book direct", "cash", "WhatsApp".</p>'
add('v3','A9.3 · Reviews · reply held for contact details',scr(A93,bar([B('Publish without these words','pri')])))

CSSX='''<style>
.xb{display:flex;align-items:center;gap:4px;font-size:14px;font-weight:700;color:var(--body);margin-bottom:8px}.xb svg{transform:none}
.xc{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px;margin-top:12px;display:flex;flex-direction:column;gap:8px}.xc.tight{gap:4px}.cards .xc{margin-top:0}
.xh{font-size:18px;line-height:1.4;font-weight:800;margin-top:24px}.xhs{font-size:13px;line-height:1.55;color:var(--mut)}
.xn{font-size:13px;line-height:1.55;color:var(--body);margin-top:8px}.xn.wrn3,.wrn3{color:#B45309;font-weight:700}.xs2{font-size:13px}
.xq{font-size:14px;line-height:1.55;font-style:italic;color:var(--ink);margin-top:4px}
.xkv div{display:flex;justify-content:space-between;gap:12px;font-size:14px;line-height:1.55;padding:8px 0;border-top:1px solid var(--line);color:var(--body)}.xkv div:first-child{border-top:0;padding-top:0}.xkv b{color:var(--ink);text-align:right}
.xsg{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:16px}.xs{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px}.xs small{display:block;font-size:12px;line-height:1.4;color:var(--mut)}.xs b{display:block;font-family:var(--h);font-size:20px;line-height:1.3;margin-top:4px}.xs span{display:block;font-size:12px;line-height:1.4;color:var(--mut);margin-top:4px}
.xr{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;padding:8px 0;border-top:1px solid var(--line)}.xr:first-child{border-top:0;padding-top:0}.xr b{font-size:14px;line-height:1.4;text-align:right}.xr div b{text-align:left;display:block}.xr small{display:block;font-size:12px;line-height:1.55;color:var(--mut)}.xr.tot b{font-weight:800}.xbig{font-family:var(--h);font-size:28px!important}
.xm div{display:flex;justify-content:space-between;gap:12px;font-size:14px;line-height:1.55;color:var(--body);padding:4px 0}.xm b{color:var(--ink);text-align:right;white-space:nowrap}.xm .tot{border-top:1px solid var(--line);margin-top:4px;padding-top:8px;font-weight:700;color:var(--ink)}.xm .g b{color:#1F6B3D}
.xbars{display:flex;align-items:flex-end;gap:12px;height:120px;padding-top:8px}.xbars div{flex:1;display:flex;flex-direction:column;align-items:center;gap:4px}.xbars i{display:block;width:100%;background:#D4431A;border-radius:6px 6px 0 0}.xbars div:last-child i{background:#2B1A10}.xbars small{font-size:12px;color:var(--mut)}
.tg4{display:inline-block;font-size:12px;line-height:1;font-weight:700;padding:4px 8px;border-radius:6px;background:#F1EFEC;color:#44403C;margin:0 4px 4px 0}.tg4.red{background:#FDECEC;color:#B91C1C}.xtags{display:flex;flex-wrap:wrap;gap:4px}
.xbtns{display:flex;flex-direction:column;gap:8px;margin-top:16px}.xbtns .kb{width:100%}.xbtns.two{flex-direction:row}.xbtns.two .kb{flex:1;width:auto;padding:8px 12px}
.xlv{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:8px 0;border-top:1px solid var(--line)}.xlv:first-child{border-top:0;padding-top:0}.xlv div{background:#F5F3F0;border-radius:12px;padding:8px 12px}.xlv .pr{background:#FDF1EA}.xlv small{display:block;font-size:12px;color:var(--mut)}.xlv b{font-size:14px;line-height:1.4}
.xph{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.xph img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:8px}
.xst{display:inline-flex;gap:2px;font-size:15px;line-height:1;color:#D6D3D1}.xst i{font-style:normal}.xst i.on{color:#C47F00}
.xheld{background:#FFFBEB;border-left:3px solid #B45309;border-radius:12px;padding:12px}.xheld b{font-size:13px}.xheld p{font-size:14px;line-height:1.55;color:var(--body);margin-top:4px}mark{background:#FDE68A;color:var(--ink);border-radius:4px;padding:0 2px}
.tlm{margin:0;display:flex;flex-direction:column;gap:8px;font-size:14px}.tlm div{display:flex;align-items:center;gap:8px;color:var(--mut)}.tlm i{width:18px;height:18px;border-radius:50%;border:2px solid var(--inp);display:grid;place-items:center;font-style:normal;font-size:10px;color:#fff;flex-shrink:0}.tlm .done{color:var(--ink)}.tlm .done i{background:var(--ok);border-color:var(--ok)}.tlm .now{color:var(--ink);font-weight:700}.tlm .now i{border:5px solid #D4431A}
.av3{width:40px;height:40px;border-radius:50%;background:#EAE6E1;display:grid;place-items:center;font-size:13px;font-weight:800;color:#44403C}
.xdr{min-height:844px;background:#fff;padding:0 0 24px}.xdr-h{display:flex;align-items:center;gap:8px;padding:12px 16px;border-bottom:1px solid var(--line)}.xdr-h svg{height:20px;width:auto}.xdr-h .ib svg{height:16px}
.xg{font-size:12px;line-height:1.4;font-weight:700;color:var(--mut);text-transform:uppercase;letter-spacing:.04em;padding:16px 16px 4px}.xi{display:flex;align-items:center;gap:12px;min-height:44px;padding:8px 16px;font-size:15px;line-height:1.4}.xi.on{background:#F5F3F0;font-weight:700}.xi em{margin-left:auto;font-style:normal;font-size:12px;font-weight:800;color:#fff;background:#D4431A;border-radius:999px;min-width:22px;height:22px;display:grid;place-items:center;padding:0 6px}
.xwho{display:flex;gap:12px;align-items:center;margin:24px 16px 0;padding-top:16px;border-top:1px solid var(--line)}.xwho b{display:block;font-size:14px}.xwho small{font-size:12px;color:var(--mut)}
.phone .kn{margin-top:12px}.phone .kf{margin-top:16px}.phone .kg{display:flex;width:100%}.phone .kg span{flex:1;justify-content:center;padding:8px 8px;font-size:13px;white-space:normal;text-align:center}
.phone .ko-c{padding:12px 12px 12px 44px}.phone .ko-c.on{padding:11px 11px 11px 43px}.phone .ko-r{left:14px;top:14px}
.mfb .kb.pri{flex:1}
.phone .sp3{white-space:nowrap;flex-shrink:0}.xr>b{white-space:nowrap}.r1 .am{flex-shrink:0}
</style>'''
STAR='<svg width="0" height="0" style="position:absolute"><symbol id="star" viewBox="0 0 24 24"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></symbol></svg>'
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Admin on phones</title><!--V2CSS--><!--PCSS-->'+K['A']['CSS']+K['CSSK']+CSSM+CSSX+'</head><body><!--SPRITE-->'+K['UPI']+STAR+''.join(F)+'</body></html>'
open(os.path.join(D,'aph.html'),'w').write(html);print('ok',len(F))
for nm,part in (('apha',F[:12]),('aphb',F[12:])):
    open(os.path.join(D,nm+'.html'),'w').write(html.split('<!--SPRITE-->')[0]+'<!--SPRITE-->'+K['UPI']+STAR+''.join(part)+'</body></html>')
