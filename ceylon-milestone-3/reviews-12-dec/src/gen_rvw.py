# Review management (12 Dec): partner Reviews (P11), admin Reviews and removal requests (A9), traveller leaving a review (T7).
# Grounded in the live pages: partner "Manage Reviews" (avg rating, total, response rate, referral satisfaction, filters)
# and admin "Customer Reviews" + "Review Deletion Requests" (both empty on app2 today).
import os
D=os.path.dirname(os.path.abspath(__file__))
N={'__file__':os.path.join(D,'gen_nav.py')};exec(open(os.path.join(D,'gen_nav.py')).read().split('G=[]')[0],N)
K={'__file__':os.path.join(D,'gen_kit.py')};exec(open(os.path.join(D,'gen_kit.py')).read(),K)
g=K.__getitem__
field,inp,area,sel,chips,cards,seg,upload,filerow,note,ic,phone=[g(x) for x in 'field inp area sel chips cards seg upload filerow note ic phone'.split()]
nav,fr=N['nav'],N['fr']
PN=[('today','Today',''),'Work',('cal','Bookings',''),('back','Refunds',''),('chat','Messages','1'),'Your business',('compass','Listings',''),('star','Reviews','2'),('wallet','Money',''),('user','Account','')]
AN=[x if x!=('doc','Policies','3') else ('doc','Changes to review','7') for x in N['AN']]
AN.insert(AN.index(('list','Listings','1'))+1,('star','Reviews','4'))
PSIDE=lambda:nav(PN,'Reviews','Partner',('HW','Hill Country Walks'),'Business partner')
ASIDE=lambda:nav(AN,'Reviews','Admin',('AL','Akila Liyanage'),'Admin')
PTOP=N['topb'].format(t='10:20 AM').replace('Search bookings, partners, travellers','Search bookings and travellers')
ATOP=N['topb'].format(t='12:10 PM')

def stars(n,big=False):
    return f'<span class="rs{" big" if big else ""}">'+''.join(f'<i class="{"on" if k<n else ""}">★</i>' for k in range(5))+'</span>'
def pill(t,c):return f'<span class="rp {c}">{t}</span>'

def review(name,country,ini,n,when,listing,text,status,reply='',photos=(),extra='',open_reply=False):
    ph=''.join(f'<img src="@img:{p}:200" alt="">' for p in photos)
    ph=f'<div class="rph">{ph}</div>' if ph else ''
    rep=''
    if reply:rep=f'<div class="rrep"><b>Your reply · Mon 8 Dec</b><p>{reply}</p><span class="lnk sm2">Edit reply</span></div>'
    acts=''
    if status=='need':acts='<div class="ract"><span class="kb sm blk">Reply</span><span class="ract-m">'+ic('more')+'</span></div>'
    elif status=='done':acts=''
    return f'''<div class="rv{" hl" if open_reply else ""}"><div class="rv-h"><span class="av3">{ini}</span><div><b>{name}</b><small>{country} · trip {when}</small></div>{stars(n)}</div>
<div class="rv-l">{listing}</div><p class="rv-t">{text}</p>{ph}{extra}{rep}{acts}</div>'''

# ---------- P11.1 partner list
SUM=f'''<div class="rsum"><div class="rsum-a"><b>4.7</b>{stars(5,True)}<small>58 reviews</small></div>
<div class="rbars">{"".join(f'<div><span>{k} ★</span><i><em style="width:{w}%"></em></i><span>{c}</span></div>' for k,w,c in [(5,76,44),(4,16,9),(3,3,2),(2,3,2),(1,2,1)])}</div>
<div class="rsum-k"><div><small>Response rate</small><b>91%</b><span>Replied within 7 days</span></div><div><small>Needs a reply</small><b class="o">2</b><span>Oldest: 4 days</span></div><div><small>Referral guests</small><b>4.9 ★</b><span>12 reviews via your code</span></div></div></div>'''
FIL='<div class="rfl"><div class="kc">'+''.join(f'<span class="{"on" if a=="All" else ""}">{a} <em>{b}</em></span>' for a,b in [('All','58'),('Needs a reply','2'),('Replied','53'),('With our team','1'),('Removed','2')])+f'</div><span class="sp" style="flex:1"></span><div class="ki ksl" style="min-width:200px">All experiences{ic("dn","i s")}</div><div class="ki ksl" style="min-width:140px">All ratings{ic("dn","i s")}</div><div class="ki ksl" style="min-width:150px">Newest first{ic("dn","i s")}</div></div>'
R1=review('James Whitaker','United Kingdom','JW',2,'Thu 4 Dec','Kandy temple and tea country · CNE71230412','Pickup was 40 minutes late and nobody told us why. The tea estate part was lovely, but we lost the temple visit because of the delay. Our guide Nimal was kind and apologised.','need',extra='<div class="rdue">'+ic('clock','i s')+'Needs a reply · 3 days left to keep your response rate</div>')
R2=review('Aiko Tanaka','Japan','AT',4,'Sat 6 Dec','Tea country walk from Hatton · CNE71231190','Beautiful walk and the breakfast on the veranda was the highlight. It was a bit harder than "moderate" for my mother.','need')
R3=review('Sophie Laurent','France','SL',5,'Sat 29 Nov','Tea country walk from Hatton · CNE71228854','Nimal is a brilliant guide. He knew every family on the estate and we drank tea in a line house. The best morning of our trip.','done',reply='Merci Sophie! Nimal says hello. Come back in April for the flush season.',photos=('pidurangala','ella-nine-arch'))
R4=review('Mark Davies','Australia','MD',1,'Tue 2 Dec','Ella rock sunrise hike · CNE71230077','The hotel in Ella was dirty and the wifi didn\'t work. Would not recommend.','req',extra='<div class="rreq">'+pill('With our team','blue')+'<div><b>You asked us to remove this review · Wed 10 Dec</b><small>Reason: not about your experience. Decision by Fri 12 Dec. It stays visible until then.</small></div></div>')
P1=fr('p1','P11.1 · Reviews · list with what needs a reply · partner · desktop',PSIDE(),PTOP+f'''<div class="pg"><div class="pt"><h1>Reviews</h1><p>What guests say about your experiences. <b>2 reviews need a reply.</b></p></div>
{SUM}{FIL}<div class="rlist">{R1}{R2}{R4}{R3}</div><div class="rmore"><span>Showing 4 of 58</span><span class="kb">Show 10 more</span></div></div>''')

# ---------- P11.2 replying
REPLY=f'''<div class="rcomp"><div class="kf-l"><label>Your reply</label><span class="kf-c">412 / 1000</span></div>
<div class="ki ka fo" style="min-height:140px">Thank you for telling us, James, and I'm sorry about the late pickup. Our driver was held at a road closure in Peradeniya, and we should have messaged you straight away. We've changed how we handle delays: the guide now messages guests in Ceylon Nooks as soon as we know. I hope you come back so we can show you the temple properly.</div>
<div class="rtips"><b>Replies that work</b><span>✓ Thank them</span><span>✓ Say what happened, briefly</span><span>✓ Say what you've changed</span><span>✗ No phone numbers, emails or links</span><span>✗ No offers to book outside Ceylon Nooks</span></div>
<div class="rcomp-f"><small>Public on your experience and profile. You can edit it for 7 days.</small><span class="kb">Cancel</span><span class="kb pri">Post reply</span></div></div>'''
R1o=review('James Whitaker','United Kingdom','JW',2,'Thu 4 Dec','Kandy temple and tea country · CNE71230412','Pickup was 40 minutes late and nobody told us why. The tea estate part was lovely, but we lost the temple visit because of the delay. Our guide Nimal was kind and apologised.','',extra=REPLY,open_reply=True)
BK=f'''<div class="zbox"><h3>About this booking</h3><div class="kv"><span>Booking</span><b>CNE71230412</b></div><div class="kv"><span>Trip</span><b>Thu 4 Dec, 7:00 AM</b></div><div class="kv"><span>Guests</span><b>2 adults</b></div><div class="kv"><span>Pickup</span><b>Hotel Suisse, Kandy</b></div><div class="kv"><span>Messages</span><b>3</b></div><p><span class="lnk">Open booking</span> · <span class="lnk">Open messages</span></p></div>
<div class="zbox" style="margin-top:16px"><h3>Why reply?</h3><p>Travellers read replies, especially on low ratings. A calm reply that says what changed often matters more than the rating.</p></div>'''
P2=fr('p2','P11.2 · Reviews · replying to a 2-star review · partner · desktop',PSIDE(),PTOP+f'''<div class="pg"><div class="pt"><p><span class="lnk">Reviews</span> / James Whitaker</p><h1 style="margin-top:8px">Reply to James</h1></div>
<div class="rgrid"><div>{R1o}</div><div>{BK}</div></div></div>''')

# ---------- P11.3 ask to remove (modal over list)
RSN=cards([('Not about your experience','For example, about a hotel, flight or driver you don\'t provide.'),('Abusive, hateful or threatening','Insults, slurs, threats, or sexual content.'),('Contains personal details','A phone number, email, address or someone\'s full name.'),('From someone with a conflict','A competitor, ex-employee, or someone who didn\'t take part.'),('Asks for something in return','The guest threatened a bad review unless you paid or refunded.')],on=0,cols=1)
MOD=f'''<div class="mdim"></div><div class="mdl"><div class="mdl-h"><div><h2>Ask us to remove this review</h2><p>Mark Davies · 1 ★ · Ella rock sunrise hike</p></div><span class="ract-m">{ic("x")}</span></div>
<p class="mdl-q">"The hotel in Ella was dirty and the wifi didn't work. Would not recommend."</p>
{note('<b>A low rating on its own isn\'t a reason.</b> We remove reviews only for the reasons below. If the review is fair but harsh, a reply usually works better.','blue')}
<div class="kf" style="margin-top:20px"><div class="kf-l"><label>Why should it be removed?</label></div>{RSN}</div>
{field('Tell our team more',area('We don\'t arrange hotels on this hike. The guest booked their own guesthouse in Ella; pickup was from there. The hike itself isn\'t mentioned.',h=88),cnt='142 / 500')}
{field('Evidence',upload('Add screenshots or files','Optional. Messages in Ceylon Nooks are checked automatically.'),opt='Optional')}
<div class="mdl-f"><small>The review stays visible while our team checks, usually within 2 business days. The guest isn't told you asked.</small><span class="kb">Cancel</span><span class="kb pri">Send to our team</span></div></div>'''
P3=fr('p3','P11.3 · Reviews · ask us to remove a review · partner · desktop',PSIDE(),PTOP+f'''<div class="pg" style="position:relative;min-height:1180px"><div class="pt"><h1>Reviews</h1><p>What guests say about your experiences.</p></div>{SUM}{FIL}<div class="rlist">{R1}{R2}</div></div>{MOD}''')

# ---------- P11.4 outcomes
OUT1=review('Mark Davies','Australia','MD',1,'Tue 2 Dec','Ella rock sunrise hike · CNE71230077','The hotel in Ella was dirty and the wifi didn\'t work. Would not recommend.','',extra='<div class="rreq ok">'+pill('Removed','green')+'<div><b>Removed by our team · Fri 12 Dec</b><small>"The review is about accommodation the partner doesn\'t provide." · Priya. It no longer counts toward your rating. Only you and our team can see it here.</small></div></div>')
OUT2=review('Ella Novak','Czechia','EN',2,'Sun 23 Nov','Kandy temple and tea country · CNE71226630','Too much time in the car and the lunch stop felt like a tourist trap. Guide was nice.','',extra='<div class="rreq no">'+pill('Kept','grey')+'<div><b>Our team kept this review · Thu 27 Nov</b><small>"It describes the guest\'s own experience of the itinerary. That\'s allowed, even when it\'s critical." · Priya. You can still reply.</small><span class="kb sm blk" style="margin-top:8px;align-self:flex-start">Reply</span></div></div>')
P4=fr('p4','P11.4 · Reviews · removal decided · removed or kept · partner · desktop',PSIDE(),PTOP+f'''<div class="pg"><div class="pt"><h1>Reviews</h1><p>Removal requests you've sent and what our team decided.</p></div>
<div class="rfl"><div class="kc">'''+''.join(f'<span class="{"on" if a=="Removal requests" else ""}">{a} <em>{b}</em></span>' for a,b in [('All','58'),('Needs a reply','2'),('Replied','53'),('Removal requests','3')])+f'''</div></div><div class="rlist">{OUT1}{OUT2}</div></div>''')

# ---------- P11.5 phone
def mcard(name,n,when,listing,text,tag=''):
    return f'<div class="rvm"><div class="rv-h"><span class="av3">{name[0]}{name.split()[1][0]}</span><div><b>{name}</b><small>trip {when}</small></div>{stars(n)}</div><div class="rv-l">{listing}</div><p class="rv-t">{text}</p>{tag}</div>'
PH=f'''<div class="mt3"><!--LOGO--><span class="sp"></span><span class="ib2">{ic("bell")}</span></div><div class="mb">
<h1 class="t1">Reviews</h1><div class="rsm"><div><b>4.7 ★</b><small>58 reviews</small></div><div><b>91%</b><small>replied</small></div><div><b class="o">2</b><small>need a reply</small></div></div>
<div class="ctl2"><div class="ki ksl" style="flex:1"><b>Needs a reply · 2</b>{ic("dn","i s")}</div><span class="kb sm" style="min-height:44px">{ic("filter","i s")}Filters</span></div>
{mcard('James Whitaker',2,'Thu 4 Dec','Kandy temple and tea country','Pickup was 40 minutes late and nobody told us why. The tea estate part was lovely, but we lost the temple visit…','<div class="rdue">'+ic('clock','i s')+'3 days left to reply</div><span class="kb sm blk" style="width:100%">Reply</span>')}
{mcard('Aiko Tanaka',4,'Sat 6 Dec','Tea country walk from Hatton','Beautiful walk and the breakfast on the veranda was the highlight. It was a bit harder than "moderate"…','<span class="kb sm blk" style="width:100%">Reply</span>')}
<div class="rmore" style="justify-content:center"><span class="kb">Show all 58</span></div></div>'''+N.get('tbx','')
P5=phone('p5','P11.5 · Reviews · needs a reply · partner · phone',PH)

# ---------- A9.1 admin list
def arow(r,ini,n,when,li,pa,txt,rep,st,stc):
    return f'<tr><td><div class="ar1"><span class="av3">{ini}</span><div><b>{r}</b><small>{when}</small>{stars(n)}</div></div></td><td><b class="n2">{li}</b><small>{pa}</small></td><td class="ac">{txt}</td><td>{rep}</td><td>{pill(st,stc)}</td></tr>'
ROWS=[('Mark Davies','MD',1,'Tue 2 Dec','Ella rock sunrise hike','Hill Country Walks','"The hotel in Ella was dirty and the wifi didn\'t work…"','None','Removal requested','blue'),
('Hill Country Walks (reply)','HW',5,'Reply · Mon 8 Dec','Tea country walk from Hatton','Hill Country Walks','"…next time WhatsApp me on 077 123 4567 for a better price"','Held','Held: contact details','amber'),
('James Whitaker','JW',2,'Thu 4 Dec','Kandy temple and tea country','Hill Country Walks','"Pickup was 40 minutes late and nobody told us why…"','Not yet · 3 days left','Published','green'),
('Lukas Weber','LW',1,'Mon 1 Dec','Yala leopard safari','Lanka Wild Safaris','"The jeep driver was rude and drove off-road near a leopard…"','Replied','Removal requested','blue'),
('Priya Nair','PN',5,'Sun 30 Nov','Blue whale watching','Mirissa Ocean Co.','"Saw three blue whales! Crew looked after my seasick son…"','Replied','Published','green'),
('Chen Wei','CW',3,'Sat 29 Nov','Sigiriya sunrise climb','Arkam Sahdi Tours','"Great view, but 120 people at the top at sunrise…"','Replied','Published','green'),
('Olivia Brown','OB',4,'Fri 28 Nov','Galle Fort walk','Old Town Walks','"Lovely stories about the Dutch period, finished a bit early…"','None','Published','green')]
KP='<div class="akp">'+''.join(f'<div><small>{a}</small><b>{b}</b><span>{c}</span></div>' for a,b,c in [('Average rating','4.6 ★','All live experiences'),('Reviews this month','312','+18% on November'),('Partners replying','74%','Within 7 days'),('Waiting on you','4','2 removal requests · 2 held')])+'</div>'
A1=fr('a1','A9.1 · Reviews · all reviews, removal requests, held · admin · desktop',ASIDE(),ATOP+f'''<div class="pg"><div class="pt"><h1>Reviews</h1><p><b>4 need a decision.</b> The oldest removal request is 2 days old.</p></div>{KP}
<div class="rfl"><div class="kc">'''+''.join(f'<span class="{"on" if a=="All reviews" else ""}">{a} <em>{b}</em></span>' for a,b in [('All reviews','4,816'),('Removal requests','2'),('Held before publishing','2'),('Low ratings, no reply','37'),('Removed','41')])+f'''</div><span class="sp" style="flex:1"></span><div class="ki ksl" style="min-width:180px">All partners{ic("dn","i s")}</div><div class="ki ksl" style="min-width:140px">All ratings{ic("dn","i s")}</div></div>
<div class="card2" style="padding:0;overflow:hidden"><table class="at"><thead><tr><th>Review</th><th>Experience and partner</th><th>What they said</th><th>Partner reply</th><th>Status</th></tr></thead><tbody>{"".join(arow(*r) for r in ROWS)}</tbody></table></div>
<div class="rmore"><span>Showing 7 of 4,816</span><span class="kb">Show 10 more</span></div></div>''')

# ---------- A9.2 removal request decision
FACT=''.join(f'<div class="kv"><span>{a}</span><b>{b}</b></div>' for a,b in [('Booking','CNE71230077'),('Trip','Tue 2 Dec, 4:30 AM · took place'),('Paid','US$118.80 in full'),('Refund requests','None'),('Hotel or stay booked with us','No'),('Messages about the hotel','None')])
CHK=''.join(f'<div class="kck-i {c}"><i>{"✓" if c=="ok" else ""}</i><span style="color:var(--body)">{t}</span><em>{m}</em></div>' for t,c,m in [('Not about the experience','ok','Matches'),('Abusive or hateful','','No'),('Personal details','','No'),('Conflict of interest','','No sign'),('Asks for something in return','','No')])
DEC=cards([('Remove the review','It disappears from the listing and profile and no longer counts in the rating.'),('Keep it','The review stays. The partner can still reply.'),('Hide part of it','Remove only the words you select, for example a phone number.')],on=0,cols=3)
A2=fr('a2','A9.2 · Reviews · removal request · one decision · admin · desktop',ASIDE(),ATOP+f'''<div class="pg"><div class="pt"><p><span class="lnk">Reviews</span> / Removal request</p><h1 style="margin-top:8px">Remove Mark's review?</h1><p>Hill Country Walks asked on Wed 10 Dec · <b>decide by Fri 12 Dec</b></p></div>
<div class="rgrid"><div>
<div class="card2"><div class="rv-h"><span class="av3">MD</span><div><b>Mark Davies</b><small>Australia · posted Thu 4 Dec</small></div>{stars(1)}</div><div class="rv-l">Ella rock sunrise hike · Hill Country Walks</div><p class="rv-t" style="font-size:16px">"The hotel in Ella was dirty and the wifi didn't work. Would not recommend."</p></div>
<div class="card2" style="margin-top:16px"><h2 class="h2s">What the partner says</h2><div class="rreq" style="margin-top:8px">{pill('Not about the experience','blue')}<div><small style="font-size:14px;color:var(--body)">"We don't arrange hotels on this hike. The guest booked their own guesthouse in Ella; pickup was from there. The hike itself isn't mentioned." · Dilani Fernando</small></div></div><p class="kf-h">No files attached. 2 earlier requests from this partner: 1 removed, 1 kept.</p></div>
<div class="card2" style="margin-top:16px"><h2 class="h2s">Your decision</h2><div style="margin-top:12px">{DEC}</div>
{field('Note to the partner',area('The review is about accommodation you don\'t provide, so we\'ve removed it.',h=64),hint='Shown on their review page.')}
{field('Note to the guest',area('Thanks for your review. We removed it because it\'s about a stay that wasn\'t part of this experience. You\'re welcome to review the hike itself.',h=64),hint='Sent by email. Leave the default unless there\'s more to say.')}
<div class="kft" style="padding-bottom:0"><span class="kft-l" style="text-align:left">One decision for the whole request. Recorded with your name.</span><span class="kb pri">Remove the review</span></div></div></div>
<div><div class="zbox"><h3>Booking facts</h3>{FACT}<p><span class="lnk">Open booking</span> · <span class="lnk">Open messages</span></p></div><div class="kck"><h4>Removal reasons</h4>{CHK}</div>
<div class="zbox" style="margin-top:16px"><h3>Activity</h3><div class="kv"><span>Requested · Dilani</span><b>Wed 10 Dec, 9:12 AM</b></div><div class="kv"><span>Opened · Priya</span><b>Thu 11 Dec, 2:40 PM</b></div></div></div></div></div>''')

# ---------- A9.3 held reply
A3=fr('a3','A9.3 · Reviews · reply held for contact details · admin · desktop',ASIDE(),ATOP+f'''<div class="pg"><div class="pt"><p><span class="lnk">Reviews</span> / Held before publishing</p><h1 style="margin-top:8px">A reply was held: it has a phone number</h1><p>Held automatically on Mon 8 Dec. The review itself is published; only the reply is waiting.</p></div>
<div class="rgrid"><div><div class="card2"><div class="rv-h"><span class="av3">SL</span><div><b>Sophie Laurent</b><small>France · 5 ★ review · Thu 4 Dec</small></div>{stars(5)}</div><div class="rv-l">Tea country walk from Hatton · Hill Country Walks</div><p class="rv-t">"Nimal is a brilliant guide. He knew every family on the estate and we drank tea in a line house…"</p>
<div class="rrep held"><b>Hill Country Walks replied · held</b><p>Merci Sophie! Next time <mark>WhatsApp me on 077 123 4567</mark> <mark>for a better price</mark>, no need to book on the website.</p></div></div>
<div class="card2" style="margin-top:16px"><h2 class="h2s">What should happen?</h2><div style="margin-top:12px">{cards([('Publish without the highlighted words','The reply goes live as: "Merci Sophie!"','The partner is told what was removed and why'),('Don\'t publish the reply','The partner can write a new one.',''),('Publish as written','Only if the flag is wrong.','')],on=0,cols=3)}</div>
{field('Note to the partner',area('We removed your phone number and the offer to book outside Ceylon Nooks. Replies are public, and bookings must stay on the platform under the Partner Terms.',h=64))}
<div class="kcb on" style="margin-top:16px"><i>✓</i><span>Add a warning to Hill Country Walks' account (first warning)</span></div>
<div class="kft" style="padding-bottom:0"><span class="kft-l" style="text-align:left">Checked for: phone numbers, emails, links, "book direct", "cash", "WhatsApp".</span><span class="kb pri">Publish without these words</span></div></div></div>
<div><div class="zbox"><h3>Hill Country Walks</h3><div class="kv"><span>Rating</span><b>4.7 ★ · 58 reviews</b></div><div class="kv"><span>Replies held before</span><b>None</b></div><div class="kv"><span>Warnings</span><b>None</b></div><p><span class="lnk">Open partner</span></p></div></div></div></div>''')

# ---------- T7 traveller
TT=f'''<div class="mt3"><span class="ract-m">{ic("x")}</span><span class="sp"></span><b style="font-size:15px">Review your trip</b><span class="sp"></span><span style="width:36px"></span></div><div class="mb">
<div class="tvh"><img src="@img:pidurangala:300" alt=""><div><b>Tea country walk from Hatton</b><small>with Hill Country Walks · Sat 6 Dec</small></div></div>
<h2 class="h2p">How was it, Aiko?</h2>{stars(4,True).replace('class="rs big"','class="rs huge"')}<p class="kf-h" style="margin-top:4px">4 stars · Very good</p>
<div class="kf"><div class="kf-l"><label>What stood out?</label><em class="kf-o">Optional</em></div>{chips(['Great guide','As described','Good value','Well organised','Food','Beautiful views','Too hard','Too rushed'],on=('Great guide','Food','Beautiful views'))}</div>
{field('Tell other travellers',area('Beautiful walk and the breakfast on the veranda was the highlight. It was a bit harder than "moderate" for my mother.',h=112),cnt='128 / 1000',hint='At least 30 characters.')}
{field('Photos',upload('Add photos','Up to 10'),opt='Optional')}
<p class="kf-h">Shown as "Aiko T., Japan". Hill Country Walks can reply publicly. You can edit your review for 14 days.</p></div>
<div class="mfb"><span class="kb pri" style="flex:1">Post review</span></div>'''
T1=phone('t1','T7.1 · Traveller · review your trip · phone',TT)
TT2=f'''<div class="mt3"><span class="sp"></span><b style="font-size:15px">Review posted</b><span class="sp"></span></div><div class="mb" style="text-align:center;padding-top:48px">
<div class="okc">✓</div><h2 class="h2p">Thanks, Aiko</h2><p class="pp2" style="margin:8px 16px 0">Your review is on the Tea country walk page. We'll let you know if Hill Country Walks replies.</p>
<div class="card2" style="text-align:left;margin-top:24px"><b style="font-size:15px">Your review</b>{stars(4)}<p class="rv-t">Beautiful walk and the breakfast on the veranda was the highlight…</p><span class="lnk">Edit · 14 days left</span></div>
<span class="kb" style="width:100%;margin-top:16px">Back to my trips</span></div>'''
T2=phone('t2','T7.2 · Traveller · review posted · phone',TT2)

R0='''<div class="fig-frame doc" id="r0" data-name="P11.0 · Notes · review management for partners, admin and travellers" style="width:1440px;background:#fff"><div class="kdoc">
<div class="k">Reviews · partner, admin, traveller</div><h1>Review management</h1>
<p class="lede">Partners see what guests say, reply, and can ask us to remove a review for a set of reasons. Admin decides removal requests in one step and checks replies that break the rules. Both live pages (partner "Manage Reviews", admin "Customer Reviews" and "Review Deletion Requests") exist but are empty on app2, so these screens keep their data and add the missing flows.</p>
<div class="cols"><div><h2>Screens</h2><ul>
<li><b>P11.1 Partner list</b>: rating summary, response rate, what needs a reply, filters, review cards.</li>
<li><b>P11.2 Reply</b>, with booking facts and what makes a good reply.</li>
<li><b>P11.3 Ask us to remove</b>: five reasons only, a note and evidence.</li>
<li><b>P11.4 Decided</b>: removed or kept, with the team's note. <b>P11.5 Phone</b>.</li>
<li><b>A9.1 Admin list</b>: all reviews, removal requests, held replies, low ratings without a reply.</li>
<li><b>A9.2 Removal request</b>: booking facts, reasons checked, one decision with notes to both sides.</li>
<li><b>A9.3 Held reply</b>: a reply with a phone number and "book direct".</li>
<li><b>T7.1, T7.2 Traveller</b>: leave a review on a phone, then a confirmation.</li></ul></div>
<div><h2>Rules the screens assume</h2><ul>
<li><b>One review per booking</b>, only after the trip took place, open for 30 days.</li>
<li>Travellers can <b>edit for 14 days</b>; partners can edit a reply for 7 days.</li>
<li><b>Response rate</b> counts replies within 7 days. It isn't the booking response rate.</li>
<li>A <b>removal request</b> doesn't hide the review while it waits; the guest isn't told who asked.</li>
<li><b>Replies and reviews are checked</b> for phone numbers, emails, links and "book direct" before publishing, in line with keeping contact on the platform.</li>
<li><b>Referral guests</b>: rating from guests who booked with the partner's code (the live "Referral Satisfaction").</li></ul></div>
<div><h2>Questions for Akila</h2><ul>
<li>Are the five removal reasons right? Anything to add?</li>
<li>Should admin be able to hide part of a review (A9.2), or only keep or remove?</li>
<li>Do warnings for off-platform contact (A9.3) already exist anywhere?</li>
<li>The review window (30 days) and edit windows (14 and 7 days): OK?</li>
<li>Do you want sub-ratings (guide, value, as described), or keep one rating plus "what stood out"?</li></ul></div></div></div></div>'''

CSSW=open(os.path.join(D,'gen_wait.py')).read().split("CSSW='''")[1].split("'''")[0]
CSSR='''<style>
.rreq .rp{flex-shrink:0}.at{table-layout:fixed}.at th,.at td{text-align:left!important;white-space:normal!important}.at th:nth-child(1){width:24%}.at th:nth-child(2){width:22%}.at th:nth-child(3){width:30%}.at th:nth-child(4){width:12%}.at th:nth-child(5){width:12%}.at td .rp{white-space:normal;line-height:1.3}.rv .ract:only-child{display:none}
.rs{display:inline-flex;gap:2px;font-size:15px;line-height:1;color:#D6D3D1}.rs i{font-style:normal}.rs i.on{color:#C47F00}.rs.big{font-size:20px}.rs.huge{font-size:40px;gap:8px;margin-top:12px}
.rp{display:inline-block;font-size:12px;line-height:1;font-weight:700;padding:4px 8px;border-radius:999px;white-space:nowrap}.rp.blue{background:#EFF5FF;color:#1E4FA8}.rp.green{background:#E7F4EC;color:#1F6B3D}.rp.amber{background:#FEF3C7;color:#92400E}.rp.grey{background:#F1EFEC;color:#44403C}
.rsum{display:grid;grid-template-columns:180px 1fr 1.4fr;gap:32px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px;margin-top:20px}
.rsum-a b{display:block;font-family:var(--h);font-size:46px;line-height:1}.rsum-a small{display:block;font-size:13px;color:var(--mut);margin-top:8px}.rsum-a .rs{margin-top:8px}
.rbars div{display:grid;grid-template-columns:32px 1fr 28px;gap:8px;align-items:center;font-size:13px;line-height:1.55;color:var(--body)}.rbars i{height:8px;border-radius:4px;background:var(--tray);overflow:hidden;display:block}.rbars em{display:block;height:100%;background:#C47F00}
.rsum-k{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.rsum-k div{border-left:1px solid var(--line);padding-left:16px}.rsum-k small{display:block;font-size:13px;color:var(--mut)}.rsum-k b{display:block;font-family:var(--h);font-size:28px;line-height:1.2;margin-top:4px}.rsum-k b.o,.rsm b.o{color:#C43D12}.rsum-k span{display:block;font-size:12px;color:var(--mut)}
.rfl{display:flex;align-items:center;gap:12px;margin-top:20px;flex-wrap:wrap}.rfl .kc em{font-style:normal;color:var(--mut);margin-left:4px;font-size:13px}.rfl .kc span.on em{color:#D6D3D1}
.rlist{display:flex;flex-direction:column;gap:12px;margin-top:16px}
.rv,.rvm{background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px 24px;display:flex;flex-direction:column;gap:8px}.rv.hl{border:2px solid var(--ink)}
.rv-h{display:grid;grid-template-columns:40px 1fr auto;gap:12px;align-items:center}.av3{width:40px;height:40px;border-radius:50%;background:#EAE6E1;display:grid;place-items:center;font-size:13px;font-weight:800;color:#44403C}.rv-h b{display:block;font-size:15px;line-height:1.4}.rv-h small{display:block;font-size:13px;line-height:1.4;color:var(--mut)}
.rv-l{font-size:13px;line-height:1.55;font-weight:700;color:var(--body)}.rv-t{font-size:15px;line-height:1.55;color:var(--ink)}
.rph{display:flex;gap:8px}.rph img{width:96px;height:72px;border-radius:12px;object-fit:cover}
.rrep{background:#F7F5F2;border-radius:12px;padding:12px 16px;border-left:3px solid var(--ink)}.rrep b{font-size:13px;line-height:1.4}.rrep p{font-size:14px;line-height:1.55;color:var(--body);margin-top:4px}.rrep .lnk{font-size:13px;display:inline-block;margin-top:4px}
.rrep.held{border-left-color:#B45309;background:#FFFBEB;margin-top:8px}mark{background:#FDE68A;color:var(--ink);padding:0 2px;border-radius:4px}
.ract{display:flex;gap:8px;align-items:center;justify-content:flex-end}.ract-m{width:36px;height:36px;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center}
.rdue{display:flex;align-items:center;gap:8px;font-size:13px;line-height:1.55;font-weight:700;color:#B45309}
.rreq{display:flex;gap:12px;align-items:flex-start;background:#F3F7FF;border-radius:12px;padding:12px 16px}.rreq b{display:block;font-size:14px;line-height:1.4}.rreq small{display:block;font-size:13px;line-height:1.55;color:var(--body);margin-top:4px}.rreq>div{display:flex;flex-direction:column}
.rreq.ok{background:#F0F8F3}.rreq.no{background:#F5F3F0}
.rmore{display:flex;align-items:center;justify-content:space-between;margin-top:16px;font-size:13px;color:var(--mut)}
.rgrid{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:24px;margin-top:20px;align-items:start}
.rcomp{margin-top:8px;padding-top:16px;border-top:1px solid var(--line)}.rtips{display:flex;flex-wrap:wrap;gap:8px 16px;margin-top:12px;font-size:13px;line-height:1.55;color:var(--body)}.rtips b{width:100%;font-size:13px;color:var(--ink)}
.rcomp-f{display:flex;align-items:center;gap:8px;margin-top:16px}.rcomp-f small{flex:1;font-size:13px;color:var(--mut)}
.mdim{position:absolute;inset:0;z-index:5;background:rgba(20,20,20,.45)}.mdl{z-index:6;position:absolute;top:96px;left:50%;transform:translateX(-50%);width:640px;background:#fff;border-radius:24px;padding:28px;box-shadow:0 24px 60px rgba(0,0,0,.25)}
.mdl-h{display:flex;justify-content:space-between;gap:16px}.mdl-h h2{font-size:24px;line-height:1.2;font-family:var(--h)}.mdl-h p{font-size:13px;color:var(--mut);margin-top:4px}.mdl-q{font-size:15px;line-height:1.55;font-style:italic;color:var(--body);margin-top:16px;padding-left:12px;border-left:3px solid var(--line)}
.mdl .ko-c{padding:12px 12px 12px 44px}.mdl .ko-c.on{padding:11px 11px 11px 43px}.mdl .ko-r{top:14px;left:14px}.mdl-f{display:flex;align-items:center;gap:8px;margin-top:24px;padding-top:16px;border-top:1px solid var(--line)}.mdl-f small{flex:1;font-size:13px;line-height:1.55;color:var(--mut)}
.akp{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:20px}.akp div{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 20px}.akp small{display:block;font-size:13px;color:var(--mut)}.akp b{display:block;font-family:var(--h);font-size:28px;margin-top:4px}.akp span{font-size:12px;color:var(--mut)}
.at{width:100%;border-collapse:collapse}.at th{text-align:left;font-size:12px;line-height:1.4;font-weight:700;color:var(--mut);text-transform:uppercase;letter-spacing:.04em;padding:12px 16px;border-bottom:1px solid var(--line);background:#FAFAF9}.at td{padding:16px;border-bottom:1px solid var(--line);vertical-align:top;font-size:14px;line-height:1.55;color:var(--body)}.at td b{display:block;font-size:14px;color:var(--ink)}.at td small{display:block;font-size:13px;color:var(--mut)}
.at td.ac{max-width:320px;color:var(--ink)}.ar1{display:grid;grid-template-columns:40px 1fr;gap:12px}
.h2s{font-size:18px;line-height:1.4;font-weight:800}.card2 .h2s+p{margin-top:4px}
.ib2{width:36px;height:36px;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center}.t1{font-family:var(--h);font-size:28px;line-height:1.15}
.rsm{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px}.rsm div{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px}.rsm b{display:block;font-size:20px;line-height:1.2;font-family:var(--h)}.rsm small{font-size:12px;color:var(--mut)}
.ctl2{display:flex;gap:8px;margin:12px 0}.rvm{padding:16px;border-radius:16px;margin-bottom:8px}.rvm .rv-t{font-size:14px}
.tvh{display:grid;grid-template-columns:64px 1fr;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px}.tvh img{width:64px;height:48px;border-radius:8px;object-fit:cover}.tvh b{display:block;font-size:14px}.tvh small{font-size:12px;color:var(--mut)}
.h2p{font-family:var(--h);font-size:24px;line-height:1.2;margin-top:20px}.pp2{font-size:14px;line-height:1.55;color:var(--body)}
.okc{width:64px;height:64px;border-radius:50%;background:var(--ok);color:#fff;display:grid;place-items:center;font-size:28px;font-weight:900;margin:0 auto}
.lnk.sm2{font-size:13px}
</style>'''
F=[R0,P1,P2,P3,P4,P5,A1,A2,A3,T1,T2]
STAR='<svg width="0" height="0" style="position:absolute"><symbol id="star" viewBox="0 0 24 24"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></symbol></svg>'
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Review management</title><!--V2CSS--><!--PCSS-->'+N['CSS']+N['CSSN']+K['CSSK']+CSSW+CSSR+'</head><body><!--SPRITE-->'+K['UPI']+STAR+''.join(F)+'</body></html>'
open(os.path.join(D,'rvw.html'),'w').write(html);print('ok')
