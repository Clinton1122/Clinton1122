# Admin screens not designed yet (13 Dec), from the Milestone 3 screen inventory:
# A10 Partners (all, pending approval, suspended; application review; partner page; suspend),
# A11 Listings directory, A12 Travellers (all, blocked; traveller page), A13 Coupons, A14 Settings (configs, team and roles).
# Desktop and phone for each. Live menu: All Providers, Pending Approval, Profile Edits, Suspended, All Travellers,
# Blocked Accounts, Coupons, Configs (Listing Types, Tour Categories, Vehicle Types).
import os
D=os.path.dirname(os.path.abspath(__file__))
R={'__file__':os.path.join(D,'gen_rvw.py')};exec(open(os.path.join(D,'gen_rvw.py')).read(),R)
P={'__file__':os.path.join(D,'gen_aph.py')};src=open(os.path.join(D,'gen_aph.py')).read();exec(src.split('# ---- A1.1')[0],P)
CSSX=src.split("CSSX='''")[1].split("'''")[0]
K=R['K'];N=R['N']
field,inp,area,sel,chips,cards,seg,upload,filerow,note,ic=[K[x] for x in 'field inp area sel chips cards seg upload filerow note ic'.split()]
nav,fr=N['nav'],N['fr'];AN=R['AN'];ATOP=R['ATOP'];dp=R['pill']
def side(on):return nav(AN,on,'Admin',('AL','Akila Liyanage'),'Admin')
T,dd,card,kv,pp,stats,h2,bar,B,money,scr,back=[P[x] for x in 'T dd card kv pill stats h2 bar B money scr back'.split()]
FD=[];FP=[]
def addD(fid,name,on,body):FD.append(fr(fid,name+' · desktop',side(on),ATOP+'<div class="pg">'+body+'</div>'))
def addP(fid,name,body):FP.append(K['phone'](fid,name+' · phone',body))
def tabs(items,on):return '<div class="rfl"><div class="kc">'+''.join(f'<span class="{"on" if a==on else ""}">{a} <em>{b}</em></span>' for a,b in items)+'</div><span class="sp" style="flex:1"></span>'
def sels(*xs):return ''.join(f'<div class="ki ksl" style="min-width:170px">{x}{ic("dn","i s")}</div>' for x in xs)+'</div>'
def table(head,rows):return '<div class="card2" style="padding:0;overflow:hidden;margin-top:16px"><table class="at auto"><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def who(ini,a,b):return f'<div class="ar1"><span class="av3">{ini}</span><div><b>{a}</b><small>{b}</small></div></div>'
def two(a,b):return f'<b>{a}</b><small>{b}</small>'
def kp(items):return '<div class="akp">'+''.join(f'<div><small>{a}</small><b>{b}</b><span>{c}</span></div>' for a,b,c in items)+'</div>'
def head(t,lead,crumb=''):return f'<div class="pt">{f"<p>{crumb}</p>" if crumb else ""}<h1{" style=margin-top:8px" if crumb else ""}>{t}</h1><p>{lead}</p></div>'
def rgrid(a,b):return f'<div class="rgrid"><div>{a}</div><div>{b}</div></div>'
def c2(t,body,sub=''):return f'<div class="card2" style="margin-top:16px"><h2 class="h2s">{t}</h2>{f"<p class=kf-h style=margin-top:4px>{sub}</p>" if sub else ""}<div style="margin-top:12px">{body}</div></div>'
def zb(t,body):return f'<div class="zbox" style="margin-bottom:16px"><h3>{t}</h3>{body}</div>'
def kvd(rows):return ''.join(f'<div class="kv"><span>{a}</span><b>{b}</b></div>' for a,b in rows)
def chk(items):return ''.join(f'<div class="kck-i {"ok" if s=="ok" else ("miss" if s=="miss" else "")}"><i>{"✓" if s=="ok" else ""}</i><span style="color:var(--body)">{t}</span><em>{m}</em></div>' for t,s,m in items)

# ================= A10 Partners
PARTNERS=[('AS','Arkam Sahdi Tours','Company · Sigiriya · since May 2026','12 live','4.8 ★ · 212','1.2%','Active','green'),
('HW','Hill Country Walks','Company · Kandy · since Mar 2026','4 live','4.7 ★ · 58','2.4%','Payouts held · bank change','amber'),
('TD','Trinco Dive Centre','Company · Trincomalee · since Jun 2026','3 live','4.9 ★ · 96','0.0%','Active','green'),
('LW','Lanka Wild Safaris','Company · Yala · since Apr 2026','6 live','4.5 ★ · 141','7.3%','Over 3% cancellations','red'),
('MP','Mahinda Percy Ranjapasksa','Individual · Tangalla · since Feb 2026','5 live','4.6 ★ · 33','0.0%','Payout failed','amber'),
('OW','Old Town Walks','Company · Galle · since Jul 2026','2 live','4.8 ★ · 74','0.0%','Active','green'),
('HR','Hill Country Rides','Company · Ella · since Aug 2026','0 live','–','6.1%','Suspended','grey')]
A101=head('Partners','<b>2 applications are waiting.</b> The oldest was submitted 2 days ago.')+kp([('Live partners','148','+9 this month'),('Applications waiting','2','Oldest 2 days · target 2 business days'),('Over 3% cancellations','2','Shown lower in search'),('Suspended','3','1 this month')])+\
tabs([('All','151'),('Applications','2'),('Needs changes','1'),('Active','148'),('Suspended','3')],'All')+sels('All types','All areas','Newest first')+\
table(['Partner','Listings','Rating','Cancellations after accepting','Status'],[[who(i,a,b),l,r,c,dp(s,k)] for i,a,b,l,r,c,s,k in PARTNERS])+'<div class="rmore"><span>Showing 7 of 151</span><span class="kb">Show 10 more</span></div>'
addD('d1','A10.1 · Partners · all, applications, suspended','Partners',A101)

L_=lambda t:f'<span class="lnk">{t}</span>'
APP_DOCS=chk([('Name matches the NIC','ok','Kasun Bandara Jayasuriya'),('NIC front readable','ok','199116504312 · '+L_('View')),('NIC back readable','miss','Number can\'t be read · '+L_('View')),('Photos are their own','ok','Reverse image search: no matches'),('Introduction describes what they offer','ok','142 words'),('Police clearance','','Uploaded · '+L_('Check')),('First aid certificate','','Not added · recommended'),('SLTDA guide licence','','Not yet · fine for walks'),('Bank details','','Added · '+L_('Check'))])
APP_DOCS_V=APP_DOCS.replace('<i></i><span style="color:var(--body)">Police clearance</span><em>Uploaded · <span class="lnk">Check</span></em>','<i>✓</i><span style="color:var(--body)">Police clearance</span><em>Verified by Akila, 18 Dec</em>').replace('<div class="kck-i "><i>✓</i><span style="color:var(--body)">Police clearance','<div class="kck-i ok"><i>✓</i><span style="color:var(--body)">Police clearance')
# ---- 08: everything the partner entered in business setup, for the team only
def ga(t,rows):return f'<div class="bsa-g"><h4>{t}</h4>'+''.join(f'<div class="kv"><span>{a}</span><b>{b}</b></div>' for a,b in rows)+'</div>'
BSA=('<p class="bsa-n">'+ic('lock','i s')+'Only our team sees this. From business setup, J7 to J11.</p>'+
 ga('Basic information',[('Legal name','Kasun Bandara Jayasuriya'),('Mobile','+94 77 123 4567'),('Email','kasun.walks@gmail.com'),('Address','18 Temple Road, Kandy 20000')])+
 ga('Business details',[('Shown as','Kasun Jayasuriya'),('Type','Independent guide · 3 to 5 years'),('Languages','English, Sinhala'),('Where they operate','Kandy, Hatton'),('Website','<span class="lnk">kasunwalks.lk ↗</span>'),('Facebook','<span class="lnk">facebook.com/kasunwalks ↗</span>'),('Instagram','<span class="lnk">@kasun.walks ↗</span>'),('TripAdvisor','Not added')])+
 ga('Documents',[('ID','NIC 199116504312 · born 14 Jun 1991'),('Police clearance','Uploaded · <span class="lnk">Check</span>'),('First aid','Not added'),('SLTDA guide licence','Not yet')])+
 ga('Payout details',[('Bank','Commercial Bank · Kandy City'),('Account','Kasun B Jayasuriya · ••4471 · <span class="lnk">Check</span>')]))
A102=head('Kasun Jayasuriya applied to join','Individual operator · Kandy · submitted Tue 9 Dec, 5:14 PM · <b>decide by Thu 11 Dec</b>','<span class="lnk">Partners</span> / Applications')+\
rgrid(c2('What they sent','<div class="kpc" style="max-width:520px"><img class="cv" src="@img:ella-nine-arch:720" alt=""><img class="av" src="@img:kandy-temple:160" alt=""><div class="bd"><h3>Kasun Jayasuriya</h3><div class="mt">Independent guide · Kandy · 3 to 5 years · English, Sinhala</div><p>I grew up in the hills above Kandy and have guided walkers through the tea country for five years. Small groups, slow pace, lots of tea.</p></div></div>'+\
'<div class="kr2" style="margin-top:16px">'+filerow('nic-front.jpg','JPG · 1.1 MB')+filerow('nic-back.jpg','JPG · 0.9 MB','bad')+'</div>','Exactly what the partner sees on their profile (J8 to J12).')+\
c2('Your decision',cards([('Approve','Their profile goes live and they can publish experiences (J3).'),('Ask for changes','Send back only what needs fixing, with a note for each (J2).'),('Reject','For fake or unsafe applications. They can\'t reapply for 6 months.')],on=1,cols=3)+\
field('What needs fixing',area('<span><b>NIC photos</b> · "The back of your NIC is blurry and the number can\'t be read. Please upload a clearer photo."</span>',h=72),'One note per item. The partner sees each note next to the field (J2).')+\
'<div class="kft" style="padding-bottom:0"><span class="kft-l" style="text-align:left">Recorded with your name. The partner is emailed straight away.</span><span class="kb pri">Send back for changes</span></div>'),
zb('Checks',APP_DOCS)+zb('Account',kvd([('Email','Verified'),('Phone','+94 77 123 4567 · verified'),('Same NIC on another account','None'),('Same bank account elsewhere','None'),('Experience drafts','1 · Kandy temple and tea country')]))+zb('Business setup answers',BSA))
addD('d2','A10.2 · Partners · application review · ask for changes','Partners',A102)

# ---- 06: open and check an uploaded document (the same viewer for NIC, police clearance, first aid, BR, SLTDA, insurance)
CERT=('<div class="cert"><div class="cert-h"><b>SRI LANKA POLICE</b><small>Police Clearance Certificate</small></div>'
 '<div class="cert-r"><span>Name</span><b>Kasun Bandara Jayasuriya</b></div><div class="cert-r"><span>NIC</span><b>199116504312</b></div><div class="cert-r"><span>Address</span><b>18 Temple Road, Kandy</b></div>'
 '<div class="cert-r"><span>Issued</span><b>2 November 2026</b></div><div class="cert-r"><span>Reference</span><b>PCC/KDY/2026/18842</b></div><p>No criminal record was found against the above named person in the records of the Sri Lanka Police.</p><div class="cert-s">Officer in Charge · Kandy</div></div>')
DEC=lambda on,opts:'<div class="ckd">'+''.join(f'<span class="ckd-o{" on" if i==on else ""}"><i></i><b>{a}</b><small>{b}</small></span>' for i,(a,b) in enumerate(opts))+'</div>'
DOC_SIDE=('<h3 class="vw-t">What to check</h3>'+chk([('Name matches the NIC','ok','Kasun Bandara Jayasuriya'),('NIC number matches','ok','199116504312'),('Issued in the last 6 months','ok','2 Nov 2026'),('Issued by the Sri Lanka Police','ok','Kandy')])+
 '<h3 class="vw-t" style="margin-top:20px">Your check</h3>'+DEC(0,[('Verified','Shows on their profile as a badge.'),('Can\'t be read','Ask for a clearer copy.'),('Doesn\'t match','Name or number is different.')])+
 field('Note for the team',area('<span style="color:var(--mut)">Optional</span>',h=56))+'<!--SAVE-->'+
 '<p class="kf-h" style="margin-top:10px">The Checks list then shows "Verified by Akila, 18 Dec". Can\'t be read or Doesn\'t match adds a note to send back to the partner.</p>')
def viewer(title,meta,left,right):
    return f'<div class="ovl"></div><div class="vwr"><div class="vwr-h"><div><b>{title}</b><small>{meta}</small></div><span class="vwr-x">{ic("x","i s")}</span></div><div class="vwr-b"><div class="vwr-l">{left}</div><div class="vwr-r">{right}</div></div></div>'
ZOOM='<div class="zoom"><span>−</span><b>100%</b><span>+</span><em></em><span class="lnk">Rotate</span><span class="lnk">Download</span></div>'
addD('d2a','A10.2a · Partners · application review · checking a document','Partners',A102+viewer('Police clearance certificate','police-clearance.pdf · PDF · 1 page · 420 KB · uploaded Tue 9 Dec','<div class="vdoc">'+CERT+'</div>'+ZOOM,DOC_SIDE.replace('<!--SAVE-->','<span class="kb pri" style="width:100%;margin-top:12px">Save check</span>')))
# ---- 07: check bank details (also used when they're added or changed after approval, from Changes to review)
BANK_L=(kvd([('Bank','Commercial Bank'),('Branch','Kandy City'),('Account holder name','Kasun B Jayasuriya'),('Account number','8001 2345 4471 · <span class="lnk">Hide</span>'),('SWIFT','CCEYLKLX')])+
 '<div class="bcmp"><div><small>Name on the bank account</small><b>Kasun B Jayasuriya</b></div><div><small>Name on the NIC</small><b>Kasun Bandara Jayasuriya</b></div><p>'+ic('alert','i s')+'Close match: the middle name is an initial. Usually fine.</p></div>'+
 '<div style="margin-top:14px">'+filerow('passbook.jpg','JPG · 1.4 MB · first page')+'</div>')
BANK_R=('<h3 class="vw-t">What to check</h3>'+chk([('Account name matches the NIC','ok','Close match'),('Passbook shows the same account','ok','••4471'),('Same account on another partner','ok','None'),('Bank and branch exist','ok','SWIFT CCEYLKLX')])+
 '<h3 class="vw-t" style="margin-top:20px">Your check</h3>'+DEC(0,[('Verified','Payouts can go to this account.'),('Doesn\'t match','Payouts stay held. We ask the partner to fix it.')])+
 field('Note for the team',area('Middle name shown as an initial on the account. Matches the passbook.',h=56))+'<!--SAVE-->'+
 '<div class="knote" style="margin-top:14px">'+ic('info','i s')+'<span><b>Added or changed later?</b> Bank details added after approval, or changed in Money, come to <b>Changes to review</b> as a bank details change, with this same view. Payouts are held until it\'s checked.</span></div>')
addD('d2b','A10.2b · Partners · application review · checking bank details','Partners',A102+viewer('Bank details','Payout details, step 4 · added Tue 9 Dec',BANK_L,BANK_R.replace('<!--SAVE-->','<span class="kb pri" style="width:100%;margin-top:12px">Save check</span>')))


A103=head('Hill Country Walks','Hill Country Walks (Pvt) Ltd · BR PV 00241517 · Kandy · partner since March 2026','<span class="lnk">Partners</span> / Hill Country Walks')+\
'<div class="hpills">'+dp('Active','green')+dp('Payouts held · bank change waiting','amber')+'</div>'+kp([('Live listings','4','1 with our team'),('Bookings, 90 days','186','US$31,240 booking value'),('Rating','4.7 ★','58 reviews · 91% replied'),('Cancellations after accepting','2.4%','Under 3%')])+\
rgrid(c2('Listings',table(['Listing','Status','Bookings, 90 days','Rating'],[[two('Kandy temple and tea country','Group · full day · US$75 pp'),dp('Live','green'),'92','4.8 ★'],[two('Ella rock sunrise hike','Private · 5 h · US$140'),dp('Live','green'),'54','4.5 ★'],[two('Nine Arch Bridge and Little Adam\'s Peak','Group · 4 h · US$48 pp'),dp('Live','green'),'40','4.8 ★'],[two('Tea country walk from Hatton','Private · 4 h · US$200'),dp('With our team','blue'),'–','–']]).replace('margin-top:16px','margin-top:0'))+\
c2('Activity',kvd([('Bank details change waiting · A4.3','Mon 21 Sep'),('Review removal request · removed','Fri 12 Dec'),('Reply held for contact details · first warning','Mon 8 Dec'),('Listing approved · Nine Arch Bridge','Thu 6 Aug')])),
zb('Business',kvd([('Owner','Dilani Fernando'),('Type','Company · not VAT registered'),('SLTDA','SLTDA/TA/2019/0418 · to Mar 2027'),('Insurance','Not added'),('Commission','10% · standard'),('Payout bank','Commercial Bank ••4471')])+'<p><span class="lnk">Open profile as travellers see it</span></p>')+\
zb('Warnings',kvd([('Off-platform contact','1 · Mon 8 Dec'),('Late replies to refunds','0')]))+zb('Actions','<div class="xbtns" style="margin-top:8px"><span class="kb">Message partner</span><span class="kb">Change commission</span><span class="kb">Suspend partner</span></div>'))
addD('d3','A10.3 · Partners · partner page','Partners',A103)

SUSP=f'''<div class="mdim"></div><div class="mdl"><div class="mdl-h"><div><h2>Suspend Lanka Wild Safaris?</h2><p>6 live listings · 14 upcoming bookings · 7.3% cancelled after accepting</p></div><span class="ract-m">{ic("x")}</span></div>
{note('<b>Suspending hides all their listings straight away.</b> Upcoming bookings are not cancelled automatically; choose what happens to them below.','warn')}
<div class="kf" style="margin-top:20px"><div class="kf-l"><label>Reason</label></div>{sel('Too many cancellations after accepting')}</div>
<div class="kf"><div class="kf-l"><label>The 14 upcoming bookings</label></div>{cards([('Keep them','The partner must still run them. Payouts continue for those trips.'),('Cancel and refund in full','Travellers are refunded in full and told why. Counts as partner cancellations.')],on=0,cols=1)}</div>
{field('Note to the partner',area('Your listings are hidden while we review 3 cancellations after accepting in the last 90 days. Please reply in Messages so we can talk it through.',h=72),'Emailed and shown in their dashboard.')}
<div class="mdl-f"><small>You can lift the suspension at any time. Recorded with your name.</small><span class="kb">Cancel</span><span class="kb pri">Suspend partner</span></div></div>'''
FD.append(fr('d4','A10.4 · Partners · suspend a partner · dialog · desktop',side('Partners'),ATOP+'<div class="pg" style="position:relative;min-height:1000px">'+A101.split('<div class="card2"')[0]+'</div>'+SUSP))

# ================= A11 Listings
LST=[('kandy-temple','Kandy temple and tea country','Hill Country Walks · Experience · group','Live','green','92','4.8 ★','US$75 pp'),
('pidurangala','Tea country walk from Hatton','Hill Country Walks · Experience · private','With our team','blue','–','–','US$200'),
('sigiriya','Sigiriya sunrise climb','Arkam Sahdi Tours · Experience · private','Live · edit waiting','blue','131','4.9 ★','US$140'),
('trincomalee','Pigeon Island snorkelling','Trinco Dive Centre · Experience · group','Live · edit waiting','blue','61','4.9 ★','US$60 pp'),
('mirissa-whale','Blue whale watching','Mirissa Ocean Co. · Experience · group','Live','green','148','4.7 ★','US$85 pp'),
('ella-nine-arch','Ella rock sunrise hike','Hill Country Walks · Experience · private','Paused by partner','grey','54','4.5 ★','US$140'),
('jaffna','Jaffna food walk','Northern Tastes · Experience · group','Hidden · partner suspended','red','12','4.2 ★','US$35 pp')]
def lrow(img,t,s,st,k,b,r,p):return [f'<div class="ar1" style="grid-template-columns:64px 1fr"><img src="@img:{img}:160" style="width:64px;height:48px;border-radius:8px;object-fit:cover" alt=""><div><b>{t}</b><small>{s}</small></div></div>',p,b,r,dp(st,k)]
A111=head('Listings','<b>412 live.</b> 2 new listings and 3 edits are waiting in <span class="lnk">Changes to review</span>.')+kp([('Live','412','Experiences only for now'),('Waiting for review','5','2 new · 3 edits'),('Paused by partners','18','Not bookable'),('Hidden','9','Partner suspended')])+\
'<div class="ztype" style="margin-top:24px"><span class="zchip on">All types</span><span class="zchip">Experiences 452</span><span class="zchip">Stays <small>coming soon</small></span><span class="zchip">Transport <small>coming soon</small></span></div>'+\
'<div style="display:flex;align-items:center;gap:12px;margin-top:10px;margin-bottom:16px"><div class="zfil" style="margin:0"><span class="zchip on">All 452</span><span class="zchip">Live 412</span><span class="zchip">With our team 5</span><span class="zchip">Drafts 8</span><span class="zchip">Paused 18</span><span class="zchip">Hidden 9</span></div><span style="flex:1"></span><div class="ki" style="width:300px;justify-content:flex-start;gap:8px;color:var(--mut)">'+ic('search','i s')+'Search partners or listings</div></div>'+\
table(['Listing','From','Bookings, 90 days','Rating','Status'],[lrow(*l) for l in LST])+'<div class="rmore"><span>Showing 7 of 452</span><span class="kb">Show 10 more</span></div>'
addD('e1','A11.1 · Listings · every listing, by status','Listings',A111)

# ================= A12 Travellers
TRV=[('EW','Emma Walsh','Ireland · joined Mar 2025','3','None','None','Active','green'),('SR','Sofia Ricci','United Kingdom · joined Mar 2025','4','1 open','None','Active','green'),
('JW','James Whitaker','United Kingdom · joined Nov 2026','1','None','None','Active','green'),('MD','Mark Davies','Australia · joined Oct 2026','2','None','None','Active','green'),
('XK','Alex Kovac','Croatia · joined Dec 2026','6 in 3 days','5','2','Blocked · card testing','red'),('RM','Ravi Menon','India · joined Jan 2026','5','3 · 1 declined','None','Watch · many refund requests','amber')]
A121=head('Travellers','<b>1 account was blocked automatically this week.</b> 18,240 travellers have booked at least once.')+kp([('Travellers','26,812','18,240 have booked'),('New this month','2,104','+12% on November'),('Blocked','14','2 this month'),('Chargebacks, 90 days','3','0.05% of payments')])+\
tabs([('All','26,812'),('Booked','18,240'),('Watch','6'),('Blocked','14')],'All')+sels('All countries','Newest first')+\
table(['Traveller','Bookings','Refund requests','Chargebacks','Status'],[[who(i,a,b),bk,rf,cb,dp(s,k)] for i,a,b,bk,rf,cb,s,k in TRV])+'<div class="rmore"><span>Showing 6 of 26,812</span><span class="kb">Show 10 more</span></div>'
addD('f1','A12.1 · Travellers · all, watch, blocked','Travellers',A121)

A122=head('Alex Kovac','Croatia · joined Wed 10 Dec · alex.k@example.com','<span class="lnk">Travellers</span> / Alex Kovac')+'<div class="hpills">'+dp('Blocked automatically · Thu 11 Dec, 3:12 AM','red')+'</div>'+\
rgrid(c2('Why it was blocked',chk([('6 bookings in 3 days, 5 different cards','miss','Card testing pattern'),('2 chargebacks opened','miss','US$412'),('Bookings cancelled within minutes','miss','5 of 6'),('Same device as a blocked account','miss','Fingerprint match')])+note('Blocked accounts can\'t log in or book. Open bookings were cancelled and refunded to the original cards.','warn'))+\
c2('Bookings',table(['Booking','Trip','Paid','Status'],[[two('CNE71240911','Blue whale watching'),'Sun 14 Dec','US$192.00',dp('Cancelled by admin','amber')],[two('CNE71240874','Sigiriya sunrise climb'),'Sat 13 Dec','US$300.17',dp('Chargeback','red')],[two('CNE71240702','Galle Fort walk'),'Fri 12 Dec','US$107.20',dp('Chargeback','red')]]).replace('margin-top:16px','margin-top:0')),
zb('Account',kvd([('Email','Verified'),('Phone','Not added'),('Bookings','6 · 0 completed'),('Refund requests','5'),('Chargebacks','2 · US$412'),('Reviews','None')]))+zb('Actions','<div class="xbtns" style="margin-top:8px"><span class="kb">Unblock</span><span class="kb">Message traveller</span><span class="kb">Export their data</span></div><p>Unblocking needs a note. Each action is recorded with your name.</p>'))
addD('f2','A12.2 · Travellers · traveller page · blocked automatically','Travellers',A122)

# ================= A13 Coupons
CPN=[('WELCOME10','10% off a first booking','All experiences','612 of unlimited','Until 31 Dec 2026','Active','green'),('HILL5','Partner referral · 5% off','Hill Country Walks','12 used','No end date','Active','green'),
('MONSOON15','15% off, Jun to Sep trips','East coast experiences','210 of 300','Ended 30 Sep','Ended','grey'),('TEAM50','US$50 off for staff testing','All experiences','3 of 10','Until 31 Jan 2027','Paused','amber')]
A131=head('Coupons','<b>3 active codes.</b> Coupons cost US$1,840 in discounts this month, paid by Ceylon Nooks, never the partner.')+kp([('Active codes','3','1 partner referral code'),('Used this month','341','On 18% of bookings'),('Discount given','US$1,840','From our platform fee'),('Bookings with a code','US$29,410','Booking value')])+\
tabs([('All','4'),('Active','3'),('Partner referral','1'),('Ended','1')],'All')+'<span class="kb pri">'+ic('plus','i s')+'New coupon</span></div>'+\
table(['Code','Applies to','Used','Valid','Status'],[[two(c,d),a,u,v,dp(s,k)] for c,d,a,u,v,s,k in CPN])
addD('g1','A13.1 · Coupons · all codes','Coupons',A131)

A132=head('New coupon','Discounts come out of the Ceylon Nooks platform fee. Partners always get their full price.','<span class="lnk">Coupons</span> / New coupon')+\
rgrid(c2('Code',f'<div class="kr2" style="margin-top:0">{field("Code",inp("NEWYEAR12"),"Letters and numbers. Travellers type it at checkout.")}{field("What travellers see",inp("12% off trips in January"))}</div>'+\
field('Discount',seg(['Percent','Fixed amount'],on=0))+f'<div class="kr2">{field("Percent off",inp("12%"))}{field("Largest discount per booking",inp("US$40"),"Shown in the traveller\'s currency.")}</div>')+\
c2('Who and what',field('Applies to',seg(['All experiences','Some partners','Some listings'],on=0))+field('Who can use it',seg(['Anyone','First booking only','One per traveller'],on=2))+\
f'<div class="kr2">{field("Starts",inp("Thu 1 Jan 2027"))}{field("Ends",inp("Sat 31 Jan 2027"))}</div>'+field('Limit',inp('500 uses'),opt='Optional'))+\
'<div class="kft"><span class="kb">Cancel</span><span class="kft-l">Starts working at 12:00 AM Sri Lanka time on the start date.</span><span class="kb pri">Create coupon</span></div>',
zb('At checkout','<div class="kpc" style="margin-top:8px"><div class="bd" style="padding-top:16px"><div class="lpr" style="margin-top:0;background:#fff"><div class="lpr-r"><span>Sigiriya sunrise climb</span><b>US$330.00</b></div><div class="lpr-r"><span>NEWYEAR12 · 12% off</span><b style="color:#1F6B3D">− US$39.60</b></div><div class="lpr-r tot"><span>Total</span><b>US$290.40</b></div></div></div></div><p>The partner\'s price, commission and payout are unchanged. The discount is taken from our platform fee and shows on A1.3 Finance.</p>')+\
zb('Rules',kvd([('Combine with a referral code','No'),('Pay later bookings','Yes'),('Refunds','Discount is refunded in proportion')])))
addD('g2','A13.2 · Coupons · new coupon','Coupons',A132)

# ================= A14 Settings
CFG=[('Listing types','Experiences · Stays (coming soon) · Transport (coming soon)'),('Experience types','Tours and walks · Safaris · Boat trips · Classes and workshops · Food and drink · Wellness · Something else'),
('Tour categories','Adventure and nature · Culture and history · Religious and pilgrimage · Photography · Leisure and speciality · Wellness · Multi-day'),('Vehicle types','Car, up to 3 · Van, up to 7 · Mini coach, up to 18 · Coach, up to 40 · Tuk-tuk, up to 2'),('Languages','English · Sinhala · Tamil · German · French · Chinese · Russian · Hindi · Japanese · Italian · Spanish'),('Areas','All island · Colombo · Negombo · Sigiriya · Anuradhapura · Kandy · Nuwara Eliya · Ella · Yala · Mirissa · Galle · Trincomalee · Arugam Bay · Jaffna')]
def cfgcard(t,v):return f'<div class="lad" style="margin-top:8px;grid-template-columns:1fr auto"><div><b>{t}</b><small>{v}</small></div><span class="kb sm">Edit</span></div>'
A141=head('Settings','Lists partners choose from, and who on the team can do what. Every change is recorded.')+tabs([('Lists','6'),('Team and roles','5'),('Fees and rates',''),('Payouts','')],'Lists')+'</div>'+\
rgrid(c2('Lists partners choose from',''.join(cfgcard(t,v) for t,v in CFG),'Renaming an item updates every listing that uses it. An item in use can be hidden, not deleted.'),
zb('Recent changes',kvd([('Added "Wellness" to experience types · Priya','Mon 7 Dec'),('Hid "Customizable" from tour categories · Akila','Tue 1 Dec'),('Added "Tuk-tuk" to vehicle types · Akila','Fri 27 Nov')])))
addD('h1','A14.1 · Settings · lists partners choose from','Settings',A141)

ROLES=[('AL','Akila Liyanage','akila@ceylonnooks.com','Owner','Everything'),('PR','Priya Raman','priya@ceylonnooks.com','Partner team','Partners, listings, reviews, refunds'),('NF','Nimal Fonseka','finance@ceylonnooks.com','Finance','Finance, payouts, wallets, refunds'),('SS','Sara Silva','sara@ceylonnooks.com','Support','Bookings, messages, travellers'),('CA','Clinton Adeosun','design@ceylonnooks.com','View only','Sees everything, changes nothing')]
PERM=[('Approve partners and listings','','✓','','',''),('Decide refunds','✓','✓','✓','',''),('Release payouts','✓','','✓','',''),('Change payout settings and fees','✓','','','',''),('Block travellers','✓','✓','','✓',''),('Create coupons','✓','','✓','','')]
A142=head('Settings','Who on the team can do what.')+tabs([('Lists','6'),('Team and roles','5'),('Fees and rates',''),('Payouts','')],'Team and roles')+'<span class="kb pri">'+ic('plus','i s')+'Invite someone</span></div>'+\
table(['Person','Role','Can do'],[[who(i,a,b),dp(r,'blue' if r!='Owner' else 'green'),c] for i,a,b,r,c in ROLES])+\
c2('What each role can do',table(['','Owner','Partner team','Finance','Support','View only'],[[a]+[x or '–' for x in (b,c,d,e,f)] for a,b,c,d,e,f in [(p[0],'✓')+p[2:] for p in PERM]]).replace('margin-top:16px','margin-top:0'),'Owner can do everything. Money actions above LKR 1,000,000 need a second person from Finance or Owner.')
addD('h2','A14.2 · Settings · team and roles','Settings',A142)

# ================= Phones
def cardrow(ini,a,b,right,pl,k,foot=''):return card(f'<div class="r1"><div style="display:flex;gap:12px;align-items:center"><span class="av3">{ini}</span><div><b>{a}</b><small>{b}</small></div></div></div><div class="r2">{pp(pl,k)}<small class="hw2">{right}</small></div>{foot}')
K2={'green':'s-ok','amber':'s-warn','red':'s-bad','grey':'s-neu','blue':'s-wait'}
P101=T('Partners','<b>2 applications are waiting.</b> The oldest was submitted 2 days ago.')+stats([('Live partners','148','+9 this month'),('Applications','2','Oldest 2 days')])+'<div class="ctl">'+dd('All · 151')+'<span class="fb">'+ic('filter','i s')+'Filters</span></div><div class="cards">'+\
''.join(cardrow(i,a,b,f'{l} · {r} · {c} cancelled',s,K2[k]) for i,a,b,l,r,c,s,k in PARTNERS[:5])+'</div><div class="more3"><span>Showing 5 of 151</span><span class="btn3">Show 10 more</span></div>'
addP('q1','A10.1 · Partners · all, applications, suspended',scr(P101))
P102=back('Applications')+T('Kasun Jayasuriya applied to join','Individual operator · Kandy · submitted Tue 9 Dec, 5:14 PM · <b>decide by Thu 11 Dec</b>')+\
card('<div class="kpc" style="border:0"><img class="cv" src="@img:ella-nine-arch:600" alt=""><img class="av" src="@img:kandy-temple:160" alt=""><div class="bd" style="padding:8px 0 0"><h3>Kasun Jayasuriya</h3><div class="mt">Independent guide · Kandy · English, Sinhala</div><p>I grew up in the hills above Kandy and have guided walkers through the tea country for five years.</p></div></div>')+\
h2('Checks')+card('<div class="kck" style="margin:0;border:0;padding:0">'+APP_DOCS+'</div>'+filerow('nic-back.jpg','JPG · 0.9 MB','bad'))+\
h2('Business setup answers')+card(BSA)+\
h2('Your decision')+card(cards([('Approve','Their profile goes live.'),('Ask for changes','Send back only what needs fixing.'),('Reject','Fake or unsafe. No reapplying for 6 months.')],on=1,cols=1)+field('What needs fixing',area('<span><b>NIC photos</b> · "The back of your NIC is blurry and the number can\'t be read. Please upload a clearer photo."</span>',h=96)))
addP('q2','A10.2 · Partners · application review · ask for changes',scr(P102,bar([B('Send back for changes','pri')])))

addP('q2a','A10.2a · Partners · application review · checking a document',scr(back('Kasun Jayasuriya')+T('Police clearance certificate','police-clearance.pdf · 1 page · 420 KB · uploaded Tue 9 Dec')+'<div class="vph">'+'<div class="vdoc sm">'+CERT+'</div>'+ZOOM+card(DOC_SIDE)+'</div>',bar([B('Save check','pri')])))
addP('q2b','A10.2b · Partners · application review · checking bank details',scr(back('Kasun Jayasuriya')+T('Bank details','Payout details, step 4 · added Tue 9 Dec')+'<div class="vph">'+card(BANK_L)+card(BANK_R)+'</div>',bar([B('Save check','pri')])))
P103=back('Partners')+T('Hill Country Walks','Hill Country Walks (Pvt) Ltd · Kandy · since March 2026')+'<div class="xtags" style="margin-top:12px">'+pp('Active','s-ok')+pp('Payouts held · bank change','s-warn')+'</div>'+\
stats([('Live listings','4','1 with our team'),('Bookings, 90 days','186','US$31,240'),('Rating','4.7 ★','58 reviews'),('Cancellations','2.4%','Under 3%')])+\
h2('Listings')+card('<div class="xr"><div><b>Kandy temple and tea country</b><small>92 bookings · 4.8 ★</small></div>'+pp('Live','s-ok')+'</div><div class="xr"><div><b>Ella rock sunrise hike</b><small>54 bookings · 4.5 ★</small></div>'+pp('Live','s-ok')+'</div><div class="xr"><div><b>Tea country walk from Hatton</b><small>New</small></div>'+pp('With our team','s-wait')+'</div><span class="lnk xs2">All 5 listings</span>')+\
h2('Business')+card(kv([('Owner','Dilani Fernando'),('SLTDA','to Mar 2027'),('Commission','10% · standard'),('Payout bank','Commercial ••4471'),('Warnings','1 · off-platform contact')]))+\
'<div class="xbtns">'+B('Message partner')+B('Change commission')+B('Suspend partner')+'</div>'
addP('q3','A10.3 · Partners · partner page',scr(P103))
P104=scr(T('Partners','')+'<div class="cards">'+cardrow('LW','Lanka Wild Safaris','Company · Yala','6 live · 7.3% cancelled','Over 3% cancellations','s-bad')+'</div>')+f'''<div class="dim"></div><div class="sheet"><span class="grab"></span><div class="sh3"><b>Suspend Lanka Wild Safaris?</b></div>
{note('<b>Hides all 6 listings straight away.</b> The 14 upcoming bookings aren\'t cancelled automatically.','warn')}{field('Reason',sel('Too many cancellations after accepting'))}
{cards([('Keep the 14 bookings','They must still run them.'),('Cancel and refund in full','Counts as partner cancellations.')],on=0,cols=1)}{field('Note to the partner',area('Your listings are hidden while we review 3 cancellations after accepting in the last 90 days.',h=72))}
<div class="sbf"><span class="btn3">Cancel</span><span class="btn3 pri">Suspend partner</span></div></div>'''
addP('q4','A10.4 · Partners · suspend a partner · sheet',P104)
P111=T('Listings','<b>412 live.</b> 5 waiting in Changes to review.')+'<div class="ki" style="justify-content:flex-start;gap:8px;color:var(--mut);margin-bottom:12px">'+ic('search','i s')+'Search partners or listings</div><div class="ztype" style="flex-wrap:nowrap;overflow:hidden"><span class="zchip on">All types</span><span class="zchip">Experiences 452</span><span class="zchip">Stays <small>soon</small></span></div><div class="zfil" style="margin-top:8px;flex-wrap:nowrap;overflow:hidden"><span class="zchip on">All</span><span class="zchip">Live 412</span><span class="zchip">With our team 5</span><span class="zchip">More</span></div><div class="cards" style="margin-top:12px">'+\
''.join(card(f'<div class="r1" style="align-items:center"><div style="display:flex;gap:12px;align-items:center"><img src="@img:{img}:160" style="width:64px;height:48px;border-radius:8px;object-fit:cover" alt=""><div><b>{t}</b><small>{s.split(" · ")[0]}</small></div></div></div><div class="r2">{pp(st,K2[k])}<small class="hw2">{p} · {b} bookings · {r}</small></div>') for img,t,s,st,k,b,r,p in LST[:5])+'</div>'
addP('q5','A11.1 · Listings · every listing, by status',scr(P111))
P121=T('Travellers','<b>1 account was blocked automatically this week.</b>')+stats([('Travellers','26,812','18,240 have booked'),('Blocked','14','2 this month')])+'<div class="ctl">'+dd('All · 26,812')+'<span class="fb">'+ic('filter','i s')+'Filters</span></div><div class="cards">'+\
''.join(cardrow(i,a,b,f'{bk} bookings · refunds {rf} · chargebacks {cb}',s,K2[k]) for i,a,b,bk,rf,cb,s,k in TRV)+'</div>'
addP('q6','A12.1 · Travellers · all, watch, blocked',scr(P121))
P122=back('Travellers')+T('Alex Kovac','Croatia · joined Wed 10 Dec')+'<div class="xtags" style="margin-top:12px">'+pp('Blocked automatically · Thu 11 Dec','s-bad')+'</div>'+\
h2('Why it was blocked')+card('<div class="kck" style="margin:0;border:0;padding:0">'+chk([('6 bookings in 3 days, 5 different cards','miss','Card testing'),('2 chargebacks opened','miss','US$412'),('5 of 6 cancelled within minutes','miss',''),('Same device as a blocked account','miss','')])+'</div>')+\
note('Blocked accounts can\'t log in or book. Open bookings were cancelled and refunded to the original cards.','warn')+h2('Bookings')+card('<div class="xr"><div><b>Sigiriya sunrise climb</b><small>CNE71240874 · Sat 13 Dec</small></div>'+pp('Chargeback','s-bad')+'</div><div class="xr"><div><b>Galle Fort walk</b><small>CNE71240702 · Fri 12 Dec</small></div>'+pp('Chargeback','s-bad')+'</div><div class="xr"><div><b>Blue whale watching</b><small>CNE71240911 · Sun 14 Dec</small></div>'+pp('Cancelled by admin','s-warn')+'</div>')+\
'<div class="xbtns">'+B('Unblock')+B('Message traveller')+B('Export their data')+'</div>'
addP('q7','A12.2 · Travellers · traveller page · blocked automatically',scr(P122))
P131=T('Coupons','<b>3 active codes.</b> Discounts come from our platform fee, never the partner.')+stats([('Used this month','341','18% of bookings'),('Discount given','US$1,840','From our fee')])+'<div class="cards" style="margin-top:16px">'+\
''.join(card(f'<div class="r1"><div><b>{c}</b><small>{d}</small></div>{pp(s,K2[k])}</div><div class="r4"><span>{a}</span><span>{u}</span></div>') for c,d,a,u,v,s,k in CPN)+'</div>'
addP('q8','A13.1 · Coupons · all codes',scr(P131,bar([B('New coupon','pri')])))
P132=back('Coupons')+T('New coupon','Discounts come out of the platform fee. Partners always get their full price.')+card(field('Code',inp('NEWYEAR12'))+field('What travellers see',inp('12% off trips in January'))+field('Discount',seg(['Percent','Fixed amount'],on=0))+field('Percent off',inp('12%'))+field('Largest discount per booking',inp('US$40')))+\
card(field('Applies to',sel('All experiences'))+field('Who can use it',sel('One per traveller'))+'<div class="fg2">'+field('Starts',inp('1 Jan 2027'))+field('Ends',inp('31 Jan 2027'))+'</div>'+field('Limit',inp('500 uses'),opt='Optional'))+\
card(money([('Sigiriya sunrise climb','US$330.00'),('NEWYEAR12 · 12% off','− US$39.60'),('Total at checkout','US$290.40','tot')])+'<p class="xn">The partner\'s price, commission and payout are unchanged.</p>')
addP('q9','A13.2 · Coupons · new coupon',scr(P132,bar([B('Cancel'),B('Create coupon','pri')])))
P141=T('Settings','Lists partners choose from. Every change is recorded.')+'<div class="ctl">'+dd('Lists · 6')+'</div><div class="cards">'+''.join(card(f'<div class="r1"><div><b>{t}</b><small>{v}</small></div><span class="kb sm">Edit</span></div>') for t,v in CFG)+'</div>'
addP('q10','A14.1 · Settings · lists partners choose from',scr(P141))
P142=T('Settings','Who on the team can do what.')+'<div class="ctl">'+dd('Team and roles · 5')+'</div><div class="cards">'+''.join(cardrow(i,a,b,c,r,'s-ok' if r=='Owner' else 's-wait') for i,a,b,r,c in ROLES)+'</div><p class="xn">Money actions above LKR 1,000,000 need a second person from Finance or Owner.</p>'
addP('q11','A14.2 · Settings · team and roles',scr(P142,bar([B('Invite someone','pri')])))

CSSE='<style>.bsa-n{display:flex;gap:8px;align-items:center;font-size:13px;color:var(--mut);margin:-2px 0 6px}.bsa-g h4{font-size:12.5px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--mut);margin:14px 0 2px}.bsa-g .kv{display:flex;justify-content:space-between;gap:12px;font-size:14px;line-height:1.5;padding:7px 0;border-top:1px solid var(--line);color:var(--body)}.bsa-g .kv b{text-align:right;font-weight:600;color:var(--ink)}#d2a,#d2b{position:relative}.ovl{position:absolute;inset:0;background:rgba(20,18,16,.55)}.vwr{position:absolute;top:72px;left:200px;width:1040px;background:#fff;border-radius:18px;box-shadow:0 30px 80px -20px rgba(0,0,0,.45);overflow:hidden}.vwr-h{display:flex;justify-content:space-between;align-items:flex-start;padding:18px 24px;border-bottom:1px solid var(--line)}.vwr-h b{display:block;font-size:18px;color:var(--ink)}.vwr-h small{font-size:13px;color:var(--mut)}.vwr-x{width:36px;height:36px;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center}.vwr-b{display:grid;grid-template-columns:1fr 380px}.vwr-l{padding:24px;background:#F3F1EE;border-right:1px solid var(--line)}.vwr-r{padding:24px}.vwr .kv,.vph .kv{display:flex;justify-content:space-between;gap:16px;font-size:14px;line-height:1.55;padding:8px 0;border-top:1px solid var(--line);color:var(--body)}.vwr .kv b,.vph .kv b{color:var(--ink);text-align:right}.ckd-o small{display:block}.vw-t{font-size:15px;font-weight:700;color:var(--ink);margin:0 0 6px}.vdoc{background:#e9e6e1;border-radius:12px;padding:24px;display:grid;place-items:center}.vdoc.sm{padding:12px;margin-top:12px}.vph .card2,.vph>div+div{margin-top:12px}.cert{width:100%;max-width:420px;background:#fffdf8;border:1px solid #d9d2c6;box-shadow:0 8px 24px -10px rgba(0,0,0,.25);padding:22px 24px;font-size:12.5px;color:#3b352d}.cert-h{text-align:center;border-bottom:1px solid #d9d2c6;padding-bottom:10px;margin-bottom:12px}.cert-h b{display:block;letter-spacing:.12em;font-size:13px}.cert-h small{font-size:12px;color:#6b645c}.cert-r{display:grid;grid-template-columns:90px 1fr;gap:8px;padding:3px 0}.cert-r span{color:#6b645c}.cert p{margin-top:12px;line-height:1.5}.cert-s{margin-top:18px;text-align:right;font-style:italic;color:#6b645c}.zoom{display:flex;align-items:center;gap:12px;justify-content:center;margin-top:12px;font-size:13px}.zoom>span:not(.lnk){width:32px;height:32px;border-radius:50%;border:1px solid var(--line);background:#fff;display:grid;place-items:center;font-weight:700}.zoom em{width:1px;height:20px;background:var(--line)}.ckd{display:grid;gap:8px}.ckd-o{display:grid;grid-template-columns:20px 1fr;column-gap:10px;align-items:start;border:1px solid var(--line);border-radius:12px;padding:10px 12px}.ckd-o.on{border-color:var(--ink);box-shadow:0 0 0 1px var(--ink)}.ckd-o i{grid-row:span 2;width:18px;height:18px;border-radius:50%;border:2px solid var(--line);margin-top:2px}.ckd-o.on i{border:6px solid var(--ink)}.ckd-o b{font-size:14px;color:var(--ink)}.ckd-o small{font-size:12.5px;color:var(--mut)}.bcmp{margin-top:16px;border:1px solid var(--line);border-radius:12px;padding:14px;background:#fff;display:grid;grid-template-columns:1fr 1fr;gap:12px}.bcmp small{display:block;font-size:12.5px;color:var(--mut)}.bcmp b{font-size:14px;color:var(--ink)}.bcmp p{grid-column:1/-1;display:flex;gap:8px;align-items:center;font-size:13px;color:#6B4600}.knote{display:flex;gap:10px;align-items:flex-start;background:#E4ECF7;color:#244a7a;border-radius:12px;padding:12px 14px;font-size:13px;line-height:1.5}.knote .i{flex:none;margin-top:2px}.at.auto{table-layout:auto}.at.auto th{width:auto!important}.at.auto td .rp{white-space:nowrap}.card2 .kv{display:flex;justify-content:space-between;gap:16px;font-size:14px;line-height:1.55;padding:8px 0;border-top:1px solid var(--line);color:var(--body)}.card2 .kv b{color:var(--ink);text-align:right;white-space:nowrap}.hpills{display:flex;gap:8px;margin:4px 0 0}.lpr{margin-top:20px;border:1px solid var(--line);border-radius:16px;padding:16px;background:#FAFAF9}.lpr-h{font-size:14px;line-height:1.4;font-weight:800;margin-bottom:8px}.lpr-r{display:flex;justify-content:space-between;gap:12px;font-size:14px;line-height:1.55;color:var(--body);padding:4px 0}.lpr-r b{color:var(--ink);text-align:right}.lpr-r b small{display:block;font-size:12px;color:var(--mut);font-weight:600}.lpr-r.tot{border-top:1px solid var(--line);margin-top:4px;padding-top:8px;font-weight:700;color:var(--ink)}.lpr-r.g b{color:#1F6B3D}.lad{display:grid;grid-template-columns:1fr auto auto;gap:16px;align-items:center;border:1px solid var(--line);border-radius:12px;padding:12px 16px}.lad b{font-size:15px;line-height:1.4}.lad small{display:block;font-size:13px;line-height:1.55;color:var(--mut)}.akp+.rfl{margin-top:20px}.at td .ar1 img{display:block}.zbox p{margin-top:8px}.zbox .xbtns .kb{width:100%}.xbtns{display:flex;flex-direction:column;gap:8px}</style>'
CSSM=P['CSSM']
def write(nm,frames,ph=False):
    base=(K['A']['CSS']+K['CSSK']+CSSM) if ph else (N['CSS']+N['CSSN']+K['CSSK']+R['CSSW']+R['CSSR'])
    h='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Admin</title><!--V2CSS--><!--PCSS-->'+base+'<style>'+CSSX.replace('<style>','').replace('</style>','')+'</style>'+CSSE+'</head><body><!--SPRITE-->'+K['UPI']+R['STAR']+''.join(frames)+'</body></html>'
    open(os.path.join(D,nm+'.html'),'w').write(h)
write('adm2d',FD);write('adm2p',FP,True);print('ok',len(FD),len(FP))
