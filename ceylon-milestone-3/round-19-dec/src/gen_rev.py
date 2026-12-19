# Akila 8 Dec: one queue for new listings, listing edits and profile edits; review opens on what changed. Replaces the separate Policies queue (A4).
import os
D=os.path.dirname(os.path.abspath(__file__))
N={'__file__':os.path.join(D,'gen_nav.py')};exec(open(os.path.join(D,'gen_nav.py')).read().split('G=[]')[0],N)
nav=N['nav'];topb=N['topb'];fr=N['fr']
AN=[('today','Overview',''),'Operations',('cal','Bookings',''),('back','Refunds and cancellations','7'),('chat','Messages','3'),'Partners and listings',('users','Partners',''),('list','Listings',''),('doc','Changes to review','7'),('car','Transport',''),'Money',('cash','Finance',''),('wallet','Payouts','4'),('bank','Wallets',''),'People',('user','Travellers',''),('gear','Settings','')]
SIDE=nav(AN,'Changes to review','Admin',('AL','Akila Liyanage'),'Admin');TB=topb.format(t='12:10 PM')
def tags(t):return ''.join(f'<span class="tg2{" hi" if x.startswith("!") else ""}">{x.lstrip("!")}</span>' for x in t)
Q=[('Listing edit','Trinco Dive Centre','Pigeon Island snorkelling · live, 12 upcoming bookings',['Cancellation policy','Price','Photos'],'2 days','sel'),
('Profile edit','Hill Country Walks','Business profile · payouts held until approved',['!Bank details','Phone'],'1 day',''),
('New listing','Hill Country Walks','Ella rock sunrise hike · 9 sections, all new',['Full review'],'1 day',''),
('Listing edit','Arkam Sahdi Tours','Sigiriya sunrise climb · live, 31 upcoming bookings',['Itinerary','Add-ons'],'6 hours',''),
('New listing','Old Town Walks','Galle Fort by night · 9 sections, all new',['Full review'],'5 hours',''),
('Profile edit','Mirissa Ocean Co.','Business profile',['Business name','Logo'],'3 hours',''),
('Listing edit','Lanka Wild Safaris','Yala leopard safari · live, 8 upcoming bookings',['Meeting point'],'2 hours','')]
TY={'Listing edit':'ed','Profile edit':'pr','New listing':'nw'}
q=''.join(f'<div class="qi {s}"><div class="qt"><span class="ty {TY[a]}">{a}</span><span class="wt">{e}</span></div><b>{b}</b><small>{c}</small><div class="tgs">{tags(d)}</div></div>' for a,b,c,d,e,s in Q)
QUEUE=f'''<div class="pt"><h1>Changes to review</h1><p><b>7 waiting.</b> Live listings and profiles stay as they are until you approve.</p></div>
<div class="seg" style="margin-top:16px"><span class="on">All 7</span><span>New listings 2</span><span>Listing edits 3</span><span>Profile edits 2</span></div>
<div class="ql">{q}</div>'''
def sec(title,state,body,acts=False,open_=True):
    st={'chg':'<span class="chg2">Changed</span>','new':'<span class="chg2 nw2">New</span>','risk':'<span class="chg2 rk2">Changed · high risk</span>'}[state]
    a='<div class="sa"><span class="btn sm">Send back with a note</span><span class="btn sm d">Approve section</span></div>' if acts else ''
    return f'<div class="sec2 {state}"><div class="sh2"><b>{title}</b>{st}</div>{body}{a}</div>'
def ov(lbl,o,n):return f'<div class="ovn"><span class="ol">{lbl}</span><div class="old"><small>Live now</small><span class="strk">{o}</span></div><div class="new"><small>Proposed</small>{n}</div></div>'
PRICE=sec('Price','chg',ov('Adult','US$60.00','US$72.00 <em class="up2">+20%</em>')+ov('Child, 4 to 11','US$40.00','US$40.00 <em class="same">no change</em>')+'<p class="sn">Within the usual range for snorkelling trips from Nilaveli (US$55 to 85). The 12 upcoming bookings keep their price.</p>')
def ph(n,cls=''):return f'<div class="th {cls}"><img src="@img:{n}:240" alt=""></div>'
PHOTOS=sec('Photos','chg','<div class="phr"><div><small>Added · 2</small><div class="ths">'+ph('trincomalee','add')+ph('mirissa-whale','add')+'</div></div><div><small>Removed · 1</small><div class="ths">'+ph('galle-fort','rem')+'</div></div><div><small>Unchanged · 5</small><div class="ths">'+ph('trincomalee','')+ph('pidurangala','')+'<div class="more2">+3</div></div></div></div><p class="sn">Check new photos are the partner\'s own and show the real boat and site.</p>')
POL=sec('Cancellation policy','chg','''<div class="pol2"><div class="pc"><div class="ph3"><b>Live now: v1</b><span>approved Mon 3 Aug</span></div><div class="bar3"><i style="flex:4;background:#2E7D4F"></i><i style="flex:1;background:#D9A021"></i><i style="flex:.5;background:#E4E4E7"></i></div><div class="tl"><span>100%<small>7+ days</small></span><span>50%<small>2+ days</small></span><span>None</span></div></div>
<div class="pc new"><div class="ph3"><b>Proposed: v2</b><span>3 tiers</span></div><div class="bar3"><i style="flex:3;background:#2E7D4F"></i><i style="flex:2;background:#D9A021"></i><i style="flex:1;background:#F0D27A"></i><i style="flex:.5;background:#E4E4E7"></i></div><div class="tl"><span>100%<small>14+ days</small></span><span>50%<small>7+ days</small></span><span>25%<small>3+ days</small></span><span>None</span></div></div></div>
<div class="chk"><span class="ok4">✓ Refund goes down as the trip gets closer</span><span class="ok4">✓ 3 tiers, within the limit of 4</span><span class="ok4">✓ 12 upcoming bookings keep v1</span><span class="wn4">⚠ Stricter in the first week: cancelling 10 days before now gets 50%, not 100%</span></div>
<div class="pn3"><small>Partner's reason</small>"Boat costs went up and we kept losing full boats to late cancellations. The 25% tier is for people who cancel because of rough seas forecasts."</div>''')
FOLD='<div class="fold"><b>6 sections unchanged</b><span>Title and description · Itinerary · What\'s included · Meeting point · Add-ons · Availability</span><span class="link">Show the full listing</span></div>'
LIVE='<div class="lvb"><b>The live version stays on sale until you decide.</b> Bookings made now get the live price and policy v1. The changes go live together when you approve.</div>'
G=[]
G.append(fr('r1','A4.1 · Changes to review · one queue for new listings, listing edits and profile edits · desktop',SIDE,TB+f'''<div class="pg"><div class="rg2"><div>{QUEUE}</div>
<div class="emp"><b>Open an item to review it</b><p>Edits open on what changed: each changed section shows the live version next to the proposed one. Unchanged sections are folded away. New listings open with every section, as today.</p>
<div class="leg"><span class="ty ed">Listing edit</span><span class="ty pr">Profile edit</span><span class="ty nw">New listing</span><span class="tg2 hi">Bank details</span><span style="font-size:12.5px;color:var(--mut)">Red tag: a high-risk change</span></div></div></div></div>'''))
G.append(fr('r2','A4.2 · Listing edit review · Pigeon Island snorkelling · only what changed · desktop',SIDE,TB+f'''<div class="pg"><div class="rg2"><div class="qcol2">{QUEUE}</div>
<div class="rv"><div class="rvh"><img src="@img:trincomalee:1200" alt=""><span class="sh"></span><div class="tx"><span class="ty ed">Listing edit</span><h2>Trinco Dive Centre changed Pigeon Island snorkelling</h2><p>Submitted Tue 22 Sep, 4:10 PM by Nadeesha Fernando · live since Mon 3 Aug · 12 upcoming bookings</p></div></div>
<div class="rvb">
<div class="sum3"><b>3 of 9 sections changed</b><span class="tgs">{tags(['Price','Photos','Cancellation policy'])}</span><span class="link">Version history (2)</span></div>
{LIVE}{PRICE}{PHOTOS}{POL}{FOLD}
<div class="note3"><small>Note to the partner, needed if you send it back. Say which sections to fix.</small><div class="ta6">They see this in Listings and by email.</div></div>
</div>
<div class="rvf"><span>3 sections changed · one decision for the whole edit</span><div style="display:flex;gap:10px"><span class="btn">Send back with a note</span><span class="btn p">Approve and go live</span></div></div></div></div></div>'''))
BANK=sec('Bank details','risk',ov('Bank','Commercial Bank of Ceylon','Sampath Bank')+ov('Account','••4471 · Hill Country Walks (Pvt) Ltd','••9902 · S. Perera')+'<div class="risk3"><b>Account name doesn\'t match the business name.</b> Payouts to Hill Country Walks are held until this is approved (LKR 512,334 due Fri 25 Sep). Call the partner on their number from before the change to confirm it was them.</div><div class="chk"><span class="ok4">✓ Airwallex verified the account exists</span><span class="wn4">⚠ Name on the account: S. Perera, business: Hill Country Walks (Pvt) Ltd</span><span class="wn4">⚠ Changed together with the phone number</span></div>')
PHONE=sec('Phone','chg',ov('Business phone','+94 77 341 2208','+94 71 990 5531')+'<p class="sn">Travellers see this 24 hours before a trip.</p>')
G.append(fr('r3','A4.3 · Profile edit review · Hill Country Walks · bank details changed · desktop',SIDE,TB+f'''<div class="pg"><div class="rg2"><div class="qcol2">{QUEUE.replace('class="qi sel"','class="qi"').replace('<div class="qi "><div class="qt"><span class="ty pr">','<div class="qi sel"><div class="qt"><span class="ty pr">',1)}</div>
<div class="rv"><div class="rvh2"><span class="ty pr">Profile edit</span><h2>Hill Country Walks changed their business profile</h2><p>Submitted Mon 21 Sep, 8:47 PM by the account owner · partner since March 2026 · 4 live listings</p></div>
<div class="rvb">
<div class="sum3"><b>2 of 7 sections changed</b><span class="tgs">{tags(['!Bank details','Phone'])}</span><span class="link">Profile history</span></div>
<div class="lvb"><b>The current profile stays as it is until you decide.</b> Payouts to this partner are held until you approve or reject the bank change.</div>
{BANK}{PHONE}
<div class="fold"><b>5 sections unchanged</b><span>Business name · Logo · Address · VAT registration · Team</span><span class="link">Show the full profile</span></div>
<div class="note3"><small>Note to the partner, needed if you reject</small><div class="ta6">They see this in Account and by email.</div></div>
</div>
<div class="rvf"><span>Bank details need a decision</span><div style="display:flex;gap:10px"><span class="btn">Reject, keep the old account</span><span class="btn p">Approve after the call</span></div></div></div></div></div>'''))
# 19 Dec (Akila): what an admin sees when they open a new listing. Built from A4.2: same panel, every section open, one decision.
def kvr(rows):return '<div class="kv4">'+''.join(f'<div><span>{a}</span><b>{b}</b></div>' for a,b in rows)+'</div>'
def ck(*items):return '<div class="chk">'+''.join(f'<span class="{"wn4" if x.startswith("!") else "ok4"}">{"⚠ " if x.startswith("!") else "✓ "}{x.lstrip("!")}</span>' for x in items)+'</div>'
N_BASICS=sec('1 · Basics','new',kvr([('Title','Ella Rock sunrise hike, with breakfast at the top · 52 / 80'),('Type','Hiking and nature · private'),('Highlights','Sunrise over Ella Gap · tea estates in the dark · breakfast on the summit')])+'<p class="sn">"We leave Ella at 4:30 AM and walk the railway line and tea paths to the top of Ella Rock in time for sunrise. Breakfast is packed by a family in Kital Ella…" · 640 characters</p>'+ck('Title says what it is and where','Description has no phone numbers, emails or links','Type matches the description'))
N_PHOTOS=sec('2 · Photos','new','<div class="ths">'+''.join(ph(m) for m in ['ella-nine-arch','adams-peak','pidurangala','kandy-temple','ella-nine-arch'])+'<div class="more2">+1</div></div>'+ck('6 photos, at least 5',"Reverse image search: no matches, so they're the partner's own",'!Photo 3 shows Pidurangala, not Ella Rock. Ask them to swap it'))
N_ITIN=sec('3 · Itinerary','new',kvr([('Format','One session · starts 4:30 AM · about 5 hours'),('What happens','4:30 Hotel pickup · 5:00 Railway line walk · 6:05 Sunrise at the top · 6:45 Breakfast · 8:30 Back at your hotel'),('Who can join','Adults and children 10+ · 1 to 4 people')])+ck('Times add up to the length','Start time suits a sunrise in October to April'))
N_PRICE=sec('4 · Price','new',kvr([('Price','US$85.00 for the whole group, 1 to 4 people'),('Travellers pay','US$93.50 with the platform fee · not VAT registered'),('Add-ons','Breakfast upgrade, US$8.00 per person')])+ck('Within the usual range for sunrise hikes from Ella (US$60 to 110)','Add-on price before VAT, charged per person'))
N_INC=sec("5 · What's included",'new',kvr([('Guests join by','Hotel pickup in Ella, up to 3 km'),('Included','Guide · head torch · packed breakfast · water'),('Not included','Tips · lunch'),('Fitness','Moderate · 2 hours uphill, some steep parts')])+ck('Pickup area is clear for checkout','Fitness level and insurance answers given'))
N_MEET=sec('6 · Meeting point','new','<div class="map4"><span class="pin4"></span><b>Ella Rock trail start, Kital Ella station</b><small>6.8642, 81.0421 · used if guests don\'t want hotel pickup</small></div>'+ck('Pin on the map matches the address','Within the area they said they operate in (Ella)'))
POLBAR='<div class="pol2"><div class="pc new" style="grid-column:1/-1"><div class="ph3"><b>Moderate</b><span>3 tiers · from the P7.2 presets</span></div><div class="bar3"><i style="flex:3;background:#2E7D4F"></i><i style="flex:2;background:#D9A021"></i><i style="flex:.5;background:#E4E4E7"></i></div><div class="tl"><span>100%<small>7+ days</small></span><span>50%<small>3+ days</small></span><span>None</span></div></div></div>'
N_POL=sec('7 · Cancellation policy and booking','new',POLBAR+kvr([('Booking cutoff','12 hours before the start'),('Pay later','Offered')])+ck('Refund goes down as the trip gets closer','3 tiers, within the limit of 4','Booking cutoff gives time to arrange a sunrise pickup'))
N_AVAIL=sec('8 · Availability','new',kvr([('Runs','Every day, October to April'),('Blocked','25 Dec, 1 Jan'),('Bookable from','Mon 5 Oct, once approved')])+ck('At least 30 days open'))
N_FAQ=sec('9 · Questions','new',kvr([('3 questions',"What if it's cloudy? · Can children join? · Is there a toilet stop?")])+ck('Answers match the rest of the listing'))
PART='<div class="ptn4"><span class="av4">HC</span><div><b>Hill Country Walks</b><small>Approved partner since Mar 2026 · 4 live listings · 4.7 ★ from 58 reviews · cancellations after accepting 2.4%</small></div><span class="link">Partner page</span></div>'
QSEL=QUEUE.replace('class="qi sel"','class="qi"').replace('<div class="qi "><div class="qt"><span class="ty nw">','<div class="qi sel"><div class="qt"><span class="ty nw">',1)
A44B=('<div class="pg"><div class="rg2"><div class="qcol2">'+QSEL+'</div>'
 '<div class="rv"><div class="rvh"><img src="@img:ella-nine-arch:1200" alt=""><span class="sh"></span><div class="tx"><span class="ty nw">New listing</span><h2>Hill Country Walks sent a new listing: Ella Rock sunrise hike</h2><p>Submitted Mon 21 Sep, 6:20 PM by Dilani Fernando · not live yet · decide by Wed 23 Sep</p></div></div>'
 '<div class="rvb">'+PART+'<div class="sum3"><b>9 of 9 sections new</b><span class="tgs">'+tags(['Full review'])+'</span><span class="link">Preview as travellers see it</span></div>'
 '<div class="lvb"><b>Nothing is live yet.</b> The partner sees "With our team" on their Listings page (P7.1) until you decide. Check each section, then make one decision for the whole listing.</div>'
 +N_BASICS+N_PHOTOS+N_ITIN+N_PRICE+N_INC+N_MEET+N_POL+N_AVAIL+N_FAQ+
 '<div class="note3"><small>Note to the partner, needed if you send it back. Say which sections to fix.</small><div class="ta6" style="color:var(--ink)"><b>Photos</b> · "Photo 3 is from Pidurangala. Please swap it for one of Ella Rock."</div></div></div>'
 '<div class="rvf"><span>8 sections ready · 1 to check · one decision for the whole listing</span><div style="display:flex;gap:10px"><span class="btn">Send back with a note</span><span class="btn p">Approve and go live</span></div></div></div></div></div>')
G.append(fr('r4','A4.4 · New listing review · Ella rock sunrise hike · every section · desktop',SIDE,TB+A44B))
G.append('''<div class="fig-frame doc" id="r0" data-name="A4.0 · Notes · changes to review: how it matches the live process" style="width:1440px">
<div class="k">Answer to Akila · 8 Dec</div><h1 style="font-size:40px">Changes to review: one queue, and every review opens on what changed</h1>
<p class="lede">The policy belongs to the listing, so there's no separate policy queue. New listings, listing edits and profile edits share one queue. An edit opens on the sections that changed, with the live version next to the proposed one, so nobody has to walk the whole listing to find the change.</p>
<div class="c2" style="margin-top:36px;gap:48px">
<div><h2>How it works</h2><ul class="ul2"><li><b>The queue says what changed.</b> Each item has tags for its changed sections. High-risk changes, like bank details, are red.</li>
<li><b>Changed sections only.</b> Old and new side by side, with checks for that section: tiers for a policy, the price difference for a price, added and removed photos.</li>
<li><b>Unchanged sections fold away.</b> "Show the full listing" opens everything for a full compliance check. New listings always open in full.</li>
<li><b>Live stays live.</b> Until the admin decides, travellers book the live version. Approved sections go live together.</li></ul></div>
<div><h2>One decision per edit</h2><ul class="ul2"><li>As the current code does (Akila, 9 Dec): the whole edit is approved or sent back. The note says which sections to fix.</li>
<li><b>Bank details changed</b> holds payouts (see A6.5) until approved, and asks the admin to confirm with the partner on their old number.</li>
<li>The list of fields that need review again stays as it is in the product today.</li></ul></div></div></div>''')
CSSR='''<style>
.kv4{display:grid;margin-top:4px}.kv4>div{display:grid;grid-template-columns:140px 1fr;gap:12px;padding:7px 0;border-top:1px solid var(--line);font-size:13.5px}.kv4>div:first-child{border-top:0}.kv4 span{color:var(--mut)}.kv4 b{font-weight:500;color:var(--ink)}
.ptn4{display:grid;grid-template-columns:40px 1fr auto;gap:12px;align-items:center;padding:12px 14px;border:1px solid var(--line);border-radius:12px;margin-bottom:14px}.ptn4 b{display:block;font-size:14.5px}.ptn4 small{font-size:12.5px;color:var(--mut)}.av4{width:40px;height:40px;border-radius:50%;background:#EADFD6;color:#7A4A2A;display:grid;place-items:center;font-weight:700;font-size:13px}
.map4{position:relative;border-radius:12px;background:#E8EEE6;padding:64px 16px 14px;overflow:hidden}.map4 b{display:block;font-size:14px}.map4 small{font-size:12.5px;color:var(--mut)}.pin4{position:absolute;left:50%;top:18px;width:22px;height:22px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#D4431A;margin-left:-11px}
.rg2{display:grid;grid-template-columns:400px 1fr;gap:28px;align-items:start}
.ql{display:flex;flex-direction:column;gap:8px;margin-top:14px}.qi{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 16px}.qi.sel{border:2px solid var(--ink);padding:13px 15px}.qi b{display:block;font-size:15px;margin-top:6px}.qi small{display:block;font-size:12.5px;color:var(--mut)}
.qt{display:flex;justify-content:space-between;align-items:center}.wt{font-size:12.5px;font-weight:700;color:var(--body)}
.ty{font-size:11px;font-weight:800;padding:3px 8px;border-radius:6px}.ty.ed{background:#EFF5FF;color:#1E4FA8}.ty.pr{background:#F3EEFF;color:#6D28D9}.ty.nw{background:#EEF7F1;color:#1F6B3D}
.tgs{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px}.tg2{font-size:11.5px;font-weight:700;padding:3px 8px;border-radius:999px;background:#FDF1EA;color:#B23A10}.tg2.hi{background:#FDECEC;color:#B91C1C;border:1px solid #F5C2C2}
.emp{background:#fff;border:1px dashed var(--inp);border-radius:22px;padding:40px;margin-top:4px}.emp b{font-size:20px}.emp p{font-size:15px;color:var(--body);margin-top:8px;line-height:1.55;max-width:560px}.leg{display:flex;gap:8px;align-items:center;margin-top:18px;flex-wrap:wrap}
.qcol2 .pt h1{font-size:30px}
.rv{background:#fff;border:1px solid var(--line);border-radius:22px;overflow:hidden}
.rvh{position:relative;height:170px}.rvh img{width:100%;height:100%;object-fit:cover;display:block}.rvh .sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.05),rgba(0,0,0,.65))}.rvh .tx{position:absolute;left:24px;right:24px;bottom:18px;color:#fff}.rvh h2{font-family:var(--h);font-size:24px;margin-top:8px}.rvh p{font-size:13px;opacity:.9;margin-top:2px}
.rvh2{padding:22px 24px 8px}.rvh2 h2{font-family:var(--h);font-size:24px;margin-top:10px}.rvh2 p{font-size:13px;color:var(--mut);margin-top:2px}
.rvb{padding:18px 24px;display:flex;flex-direction:column;gap:14px}
.sum3{display:flex;align-items:center;gap:12px}.sum3 b{font-size:15px}.sum3 .tgs{margin:0}.sum3 .link{margin-left:auto;font-size:13px}
.lvb{background:#EFF5FF;border:1px solid #C9DBF7;border-radius:12px;padding:10px 14px;font-size:13.5px;color:var(--body)}.lvb b{color:var(--ink)}
.sec2{border:1px solid var(--line);border-left:4px solid var(--pri);border-radius:14px;padding:14px 16px}.sec2.risk{border-left-color:var(--bad)}
.sh2{display:flex;align-items:center;gap:10px;margin-bottom:10px}.sh2 b{font-size:16px}.chg2{font-size:11px;font-weight:800;padding:3px 8px;border-radius:6px;background:#FDF1EA;color:#B23A10}.chg2.rk2{background:#FDECEC;color:#B91C1C}
.ovn{display:grid;grid-template-columns:150px 1fr 1fr;gap:10px;align-items:stretch;margin-top:6px;font-size:14px}.ol{font-size:13px;color:var(--mut);padding-top:10px}.ovn .old,.ovn .new{border-radius:10px;padding:8px 12px}.ovn small{display:block;font-size:11px;font-weight:800;color:var(--mut)}.ovn .old{background:#F4F4F5;color:var(--body)}.strk{text-decoration:line-through;text-decoration-color:#A1A1AA}.ovn .new{background:#FDF1EA;color:var(--ink);font-weight:700}
.up2{font-style:normal;font-size:12px;color:#B23A10;margin-left:6px}.same{font-style:normal;font-size:12px;color:var(--mut);font-weight:500;margin-left:6px}
.sn{font-size:13px;color:var(--mut);margin-top:8px}
.sa{display:flex;justify-content:flex-end;gap:8px;margin-top:12px;padding-top:10px;border-top:1px dashed var(--line)}
.phr{display:grid;grid-template-columns:auto auto 1fr;gap:20px}.phr small{display:block;font-size:11.5px;font-weight:800;color:var(--mut);margin-bottom:6px}.ths{display:flex;gap:6px}.th{width:84px;height:62px;border-radius:8px;overflow:hidden;border:2px solid transparent}.th img{width:100%;height:100%;object-fit:cover;display:block}.th.add{border-color:#2E7D4F}.th.rem{border-color:var(--bad);opacity:.55}.more2{width:62px;height:62px;border-radius:8px;background:var(--tray);display:grid;place-items:center;font-weight:800;color:var(--mut)}
.pol2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.pc{border:1px solid var(--line);border-radius:12px;padding:12px 14px}.pc.new{border:2px solid var(--ink)}.ph3{display:flex;justify-content:space-between;font-size:13px}.ph3 span{color:var(--mut)}.bar3{display:flex;gap:4px;margin:14px 0 8px}.bar3 i{height:6px;border-radius:3px}.tl{display:flex;justify-content:space-between;font-size:13px;font-weight:800}.tl small{display:block;font-weight:500;color:var(--mut);font-size:12px}
.chk{display:flex;flex-direction:column;gap:6px;margin-top:12px;font-size:13.5px}.ok4{color:var(--ok)}.wn4{color:#B45309;font-weight:700}
.pn3{margin-top:12px;background:var(--page);border-radius:12px;padding:10px 14px;font-size:13.5px;color:var(--body);font-style:italic}.pn3 small{display:block;font-style:normal;font-size:11.5px;font-weight:800;color:var(--mut);margin-bottom:2px}
.fold{display:flex;align-items:center;gap:14px;border:1px dashed var(--inp);border-radius:14px;padding:12px 16px;font-size:13.5px}.fold span{color:var(--mut)}.fold .link{margin-left:auto;color:var(--ink);white-space:nowrap}
.note3 small{display:block;font-size:12.5px;font-weight:700;color:var(--mut);margin-bottom:6px}.ta6{border:1px solid var(--inp);border-radius:12px;padding:12px 14px;min-height:64px;font-size:14px;color:var(--mut)}
.rvf{display:flex;justify-content:space-between;align-items:center;padding:16px 24px;border-top:1px solid var(--line);background:#FBFAF8;font-size:13.5px;color:var(--mut);font-weight:700}
.risk3{margin-top:10px;background:#FDECEC;border:1px solid #F5C2C2;border-radius:12px;padding:10px 14px;font-size:13.5px;color:#7F1D1D;line-height:1.5}
.ul2{margin-top:12px;padding-left:18px;font-size:15px;line-height:1.55;color:var(--body);display:flex;flex-direction:column;gap:10px}.ul2 b{color:var(--ink)}
</style>'''
TODAY='<svg width="0" height="0" style="position:absolute"><symbol id="today" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></symbol></svg>'
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Changes to review</title><!--V2CSS--><!--PCSS-->'+N['CSS']+N['CSSN']+CSSR+'</head><body><!--SPRITE-->'+TODAY+''.join(G)+'</body></html>'
open(os.path.join(D,'rev.html'),'w').write(html);print('ok')
