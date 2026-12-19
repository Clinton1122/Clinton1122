# Listing submission: add an experience and send it for review (L0-L10), 11 Dec.
# Follows the live 4-step "Add Experience" form on app2 (we went through every step with our own
# test draft on 11 Dec, without submitting) and adds a review step and the states after submitting.
import os
D=os.path.dirname(os.path.abspath(__file__))
K={'__file__':os.path.join(D,'gen_kit.py')};exec(open(os.path.join(D,'gen_kit.py')).read(),K)
g=K.__getitem__
frame,phone,topbar,stepper,field,inp,area,sel,chips,cards,seg,upload,filerow,note,sec,footer,ic,page=[g(x) for x in 'frame phone topbar stepper field inp area sel chips cards seg upload filerow note sec footer ic page'.split()]
W={'__file__':os.path.join(D,'gen_wait.py')};exec(open(os.path.join(D,'gen_wait.py')).read().split('\nF=[]')[0],W)
dshell=W['shell'];CSSW=open(os.path.join(D,'gen_wait.py')).read().split("CSSW='''")[1].split("'''")[0]

NAMES=['Basics','Itinerary and price','What\'s included','Policies and booking','Review and submit']
SUBS=['Title, story, place, photos','Format, guests, your price','Inclusions, safety, FAQs','Cancellation, approval, add-ons','Send to our team']
def steps(now,done,err=()):
    st=[(t,s,'err' if i in err else ('done' if i in done else ('now' if i==now else 'next'))) for i,(t,s) in enumerate(zip(NAMES,SUBS),1)]
    n=len(done)
    head=f'<div class="ks-hd"><b>{n} of 5 done</b>Saved as a draft as you go. Travellers can\'t see it yet.</div><div class="ks-bar"><i style="width:{n*20}%"></i></div>'
    return stepper(st,head)
TB=lambda s='Saved 1 min ago':topbar('New experience · Tea country walk from Hatton',s,'Save and exit')

def lcard(price='US$220',sub='for up to 6 people · private',photo='pidurangala'):
    return f'''<div class="kpc"><img class="cv" style="height:180px" src="@img:{photo}:720" alt=""><div class="bd" style="padding-top:12px">
<div class="mt">Hatton · 4 hours · Private · English, Sinhala</div><h3 style="margin-top:4px">Tea country walk from Hatton, with breakfast on an estate</h3>
<div class="kbd"><span class="g">Free cancellation up to 7 days before</span><span>Pay later</span></div>
<p style="margin-top:12px"><b style="font-size:18px;color:var(--ink)">{price}</b> {sub}</p></div></div>'''
def checklist(items,title='This step'):
    h=f'<div class="kck"><h4>{title}</h4>'
    for t,state,meta in items:
        h+=f'<div class="kck-i {state}"><i>{"✓" if state=="ok" else ""}</i><span>{t}</span><em>{meta}</em></div>'
    return h+'</div>'
def right(items,price='US$220',sub='for up to 6 people · private'):
    return f'<div class="kp"><div class="kp-h">Preview<span>As travellers see it</span></div>{lcard(price,sub)}{checklist(items)}</div>'

def photos(n=6):
    ims=['pidurangala','ella-nine-arch','kandy-temple','adams-peak','sigiriya','galle-fort'][:n]
    h='<div class="lph">'
    for i,m in enumerate(ims):
        h+=f'<div class="lph-i"><img src="@img:{m}:300" alt="">{"<span>Cover</span>" if i==0 else ""}</div>'
    h+=f'<div class="lph-i add">{ic("plus")}<small>Add more</small></div></div>'
    return h

# L1 Basics
S1=f'''<div class="kh"><div class="k2">Step 1 of 5</div><h1>Basics</h1><p>What travellers see first in search: the title, the story, where it happens and the photos.</p></div>
{sec('Title and type','',
field('Title',inp('Tea country walk from Hatton, with breakfast on an estate'),'Say what it is and where. Example: "Sunrise safari in Yala National Park".',cnt='56 / 80')+
field('Type of experience',sel('Tours and walks'),'Choose the closest match. Travellers browse by type.')+
field('Description',area('Start in Hatton at 7 AM and walk up through the Dunkeld estate with a guide who grew up here. Stop at a tea pickers\' line house for a cup and a chat, then walk the ridge with views over Castlereagh reservoir. Breakfast is served on the estate bungalow\'s veranda…',h=140),'What will guests see, do and taste? What makes it different?',cnt='<b style="color:#1F6B3D">612</b> of 400 minimum ✓')+
field('Highlights','<div class="lhl"><div class="ki">Walk through a working tea estate with a local guide '+ic('x','i s')+'</div><div class="ki">Breakfast on a planter\'s bungalow veranda '+ic('x','i s')+'</div><div class="ki">Views over Castlereagh reservoir '+ic('x','i s')+'</div><span class="kb sm">'+ic('plus','i s')+'Add a highlight</span></div>','3 to 6 short lines, shown as bullet points.')+
field('Search words',chips(['tea','hiking','breakfast','Hatton','+ Add'],on=('tea','hiking','breakfast','Hatton')),'Words travellers might search for. At least one.'))}
{sec('Where it happens','',
'<div class="kr2" style="margin-top:0">'+field('Starts at',inp('Hatton railway station '+ic('compass','i s')))+field('Ends at',inp('Hatton railway station '+ic('compass','i s'),cls='ro'))+'</div>'+
'<div class="kcb on" style="margin-top:12px"><i>✓</i><span>Ends where it starts</span></div>'+
field('Meeting point',area('Outside the station ticket office. Your guide wears a green Hill Country Walks shirt and holds a sign with your name.',h=80),'What guests look for when they arrive.',cnt='118 / 500'))}
{sec('Photos','At least 5. The first one is the cover in search.',photos()+
'<p class="kf-h"><b style="color:#1F6B3D">6 photos ✓</b> · Drag to reorder. JPG, PNG, WEBP or MP4, up to 50 MB each. Bright, wide photos of the real experience get the most bookings.</p>')}
{footer(back=False,left='All done on this step',cta='Continue to itinerary and price')}'''
L1=TB()+'<div class="kw">'+steps(1,())+'<div>'+S1+'</div>'+right([('Title','ok','56 / 80'),('Type','ok',''),('Description','ok','612 / 400 min'),('Highlights','ok','3'),('Search words','ok','4'),('Start and meeting point','ok',''),('Photos','ok','6 / 5 min')])+'</div>'

# L2 Itinerary and price
S2=f'''<div class="kh"><div class="k2">Step 2 of 5</div><h1>Itinerary and price</h1><p>How the experience runs, who can join and what it costs.</p></div>
{sec('Private or group?','',cards([('Private','Only the traveller\'s party. One price for the whole group.','Example: US$200 for up to 6 people'),('Group','Travellers join others on a set departure. Priced per person.','Example: US$40 per person')],on=0))}
{sec('Format','',cards([('One session','A set start time and length.','6-hour city tour at 9 AM'),('Several options','The same experience at different times or lengths.','Safari: 4, 6 or 8 hours'),('Multiple stops','A planned route with several stops, in one day or over several days.','Anuradhapura day trip, 20 stops')],on=0,cols=3)+
'<div class="kr2">'+field('Starts at',seg(['Sunrise','7:00 AM','Noon','Custom'],on=1))+field('Length',inp('4 hours'),'Ends at 11:00 AM.')+'</div>'+
field('What happens',area('7:00 Meet at Hatton station · 7:30 Walk through Dunkeld estate · 8:30 Tea at a line house · 9:30 Ridge walk · 10:15 Breakfast on the veranda · 11:00 Back at the station',h=88),cnt='164 / 1000')+
field('Food included',chips(['Breakfast','Lunch','Dinner','Snacks'],on=('Breakfast',)),opt='Optional'))}
{sec('Who can join','',chips(['Adults 13+','Children 5 to 12','Infants under 5'],on=('Adults 13+','Children 5 to 12'))+
'<div class="kr2">'+field('Smallest group',inp('1'))+field('Largest group',inp('6'))+'</div>')}
{sec('Your price','Enter what you want to earn before our commission. Don\'t include VAT.',
'<div class="kr2" style="margin-top:0">'+field('Price for the whole group',inp('200.00'),'One price for 1 to 6 people.')+field('Currency',sel('US$ · US dollar'),'Travellers see prices in their own currency.')+'</div>'+
field('How is it priced?',seg(['Same price for any size','Changes with group size','Per person'],on=0))+
'<div class="lpr"><div class="lpr-h">How this price works</div><div class="lpr-r"><span>Your price</span><b>US$200.00</b></div><div class="lpr-r"><span>Platform fee, paid by the traveller</span><b>+ US$20.00</b></div><div class="lpr-r"><span>VAT</span><b>Not registered</b></div><div class="lpr-r tot"><span>Travellers pay</span><b>US$220.00</b></div>'+
'<div class="lpr-r"><span>Your commission</span><b>− US$20.00</b></div><div class="lpr-r tot g"><span>You receive</span><b>US$180.00 <small>≈ LKR 54,180</small></b></div><p class="kf-h">Paid in LKR at the rate on payout day. Your commission rate is set in your partner agreement.</p></div>')}
{footer(left='All done on this step',cta='Continue to what\'s included')}'''
L2=TB()+'<div class="kw">'+steps(2,(1,))+'<div>'+S2+'</div>'+right([('Private or group','ok','Private'),('Format and times','ok','7 AM · 4 h'),('Who can join','ok','1 to 6'),('Price','ok','US$200')])+'</div>'

# L3 What's included
S3=f'''<div class="kh"><div class="k2">Step 3 of 5</div><h1>What's included</h1><p>Set expectations: how guests join, what the price covers, and anything they should know first.</p></div>
{sec('How guests join you','Choose every option you offer. Guests pick one when they book.',chips(['Meeting point','Hotel pickup','Airport pickup'],on=('Meeting point','Hotel pickup'))+
field('Hotel pickup area',inp('Hotels in Hatton and Dickoya, up to 10 km'),'Shown at checkout. Guests give their hotel name.'))}
{sec('In the price, and not','Anything not listed, guests will assume they pay for.',
field('Included',chips(['Guide','Breakfast','Tea tasting','Entry fees','Transport','+ Add your own'],on=('Guide','Breakfast','Tea tasting')))+
field('Not included',chips(['Tips','Personal expenses','Travel insurance','Airfare','+ Add your own'],on=('Tips','Personal expenses')))+
field('What to bring',area('Walking shoes with grip, a light rain jacket, a water bottle.',h=64),opt='Optional',cnt='58 / 500'))}
{sec('Safety','Be honest here. Mismatches lead to refund requests.',
field('Fitness level',cards([('Easy','Little walking','',''),('Moderate','Some walking on uneven ground',''),('Hard','Steady effort for hours',''),('Very hard','Training or experience needed','')],on=1,cols=4))+
field('Public liability insurance for this experience?',seg(['Yes, I\'m covered','No, not right now'],on=0),'Shown on your listing. Answering no won\'t stop it going live.')+
field('Restrictions',area('Not suitable for wheelchairs. Not recommended in the third trimester of pregnancy.',h=64),opt='Optional',cnt='94 / 500'))}
{sec('Questions travellers ask','Optional. Answer them once here, rather than in messages.',
'<div class="lfq"><b>What if it rains?</b><p>We walk in light rain; the estate path is safe. In heavy rain we move breakfast earlier and shorten the ridge walk.</p></div><div class="lfq"><b>Can children join?</b><p>Yes, from 5 years. The walk is about 6 km with gentle climbs.</p></div><span class="kb sm" style="margin-top:12px">'+ic('plus','i s')+'Add a question</span>')}
{footer(left='All done on this step',cta='Continue to policies and booking')}'''
L3=TB()+'<div class="kw">'+steps(3,(1,2))+'<div>'+S3+'</div>'+right([('How guests join','ok','2 ways'),('Included and not','ok',''),('Fitness and insurance','ok',''),('FAQs','ok','2 · optional')])+'</div>'

# L4 Policies and booking
TIERS='<div class="ltr"><div class="ltr-h"><span>If guests cancel at least</span><span>They get back</span><span></span></div>'+''.join(f'<div class="ltr-r"><div class="ki">{a}</div><div class="ki">{b}</div><span class="lnk" style="font-size:13px">Remove</span></div>' for a,b in [('7 days before','100%'),('3 days before','50%'),('Less than 3 days','No refund')])+'<span class="kb sm" style="margin-top:8px">'+ic('plus','i s')+'Add a tier</span></div>'
S4=f'''<div class="kh"><div class="k2">Step 4 of 5</div><h1>Policies and booking</h1><p>How bookings are confirmed, how late guests can book, and what happens if they cancel.</p></div>
{sec('How bookings are confirmed','',cards([('Instant','Bookings are confirmed as soon as they\'re paid or held. You do nothing.','Guests book more often with instant confirmation'),('You accept each one','You have 24 hours to accept or decline. Guests are charged only once you accept.','Needs a booking cutoff of at least 24 hours')],on=0)+
field('Booking cutoff',seg(['3 h','6 h','12 h','24 h','48 h'],on=3),'How close to the start guests can still book, in Sri Lanka time. Shown as "Book at least 24 hours ahead".'))}
{sec('Cancellation policy','What guests get back if they cancel. Shown as real dates on the listing and at checkout.',
cards([('Flexible','Full refund up to 48 hours before. No refund after.',''),('Moderate','Full refund up to 7 days before, 50% up to 3 days.',''),('Strict','Full refund up to 14 days before, 50% up to 7 days.',''),('Your own','Set your own tiers below. Our team checks it.','')],on=3,cols=4)+TIERS+
note('<b>Custom policies are checked by our team</b> with this listing. Ceylon Nooks\' standard terms still apply, including refunds when you cancel.','blue'))}
{sec('Add-ons','Optional extras guests can add at checkout.',
'<div class="lad"><div><b>Private transfer from Kandy</b><small>Per vehicle · up to 6 guests</small></div><b>US$45.00</b><span class="lnk" style="font-size:13px">Edit</span></div>'+
'<span class="kb sm" style="margin-top:12px">'+ic('plus','i s')+'Add an add-on</span><p class="kf-h">Enter your price before VAT. The platform fee and any VAT are added the same way as your main price.</p>',tag='Optional')}
{sec('Your own booking terms','Only what isn\'t covered by Ceylon Nooks\' standard terms.',field('Terms',area('',ph='Example: guests must be able to walk 6 km on uneven paths.',h=64),opt='Optional',cnt='0 / 300'))}
{footer(left='All done on this step',cta='Continue to review')}'''
L4=TB()+'<div class="kw">'+steps(4,(1,2,3))+'<div>'+S4+'</div>'+right([('Confirmation','ok','Instant'),('Booking cutoff','ok','24 h'),('Cancellation policy','ok','Your own'),('Add-ons','ok','1 · optional')])+'</div>'

# L5 Review and submit
def rv(t,s,cls=''):
    return f'<div class="krv {cls}"><i>{"✓" if cls!="opt" else "–"}</i><div><b>{t}</b><small>{s}</small></div><span class="lnk">Edit</span></div>'
S5=f'''<div class="kh"><div class="k2">Step 5 of 5</div><h1>Review and submit</h1><p>Check it once as a traveller would, then send it to our team.</p></div>
<div class="kx">{rv('Basics','Tea country walk from Hatton, with breakfast on an estate · Tours and walks · 612-word description · 3 highlights · starts and ends at Hatton railway station · 6 photos')}
{rv('Itinerary and price','Private · one session at 7:00 AM, 4 hours · adults and children 5+ · 1 to 6 people · US$200 for the group (travellers pay US$220)')}
{rv('What\'s included','Meeting point or hotel pickup · guide, breakfast, tea tasting · moderate fitness · insured · 2 FAQs')}
{rv('Policies and booking','Instant confirmation · book 24 h ahead · your own cancellation policy (7 days 100%, 3 days 50%) · 1 add-on')}</div>
<div class="kx"><div class="kx-h" style="margin-bottom:8px"><h2>What our team checks</h2><p>Usually within 1 business day. Decision by <b style="color:var(--ink)">Fri 12 Dec</b>; we email you either way.</p></div>
<ul class="lul"><li>Photos are your own and show the real experience</li><li>The price, what's included and the meeting point are clear</li><li>Your own cancellation policy is fair to guests</li><li>Nothing asks guests to pay or talk outside Ceylon Nooks</li></ul></div>
<div class="kcb on"><i>✓</i><span>This experience is run by Hill Country Walks, and the details are accurate. I agree to the <span class="lnk">listing rules</span>.</span></div>
<div class="kft"><span class="kb">Back</span><span class="kft-l">You can still edit it while it's with our team.</span><span class="kb pri">Submit for review</span></div>'''
L5=TB('Saved just now')+'<div class="kw">'+steps(5,(1,2,3,4))+'<div>'+S5+'</div>'+f'<div class="kp"><div class="kp-h">Preview<span>As travellers see it</span></div>{lcard()}<div class="kck"><h4>Before you submit</h4><div class="kck-i ok"><i>✓</i><span>All 4 steps done</span><em></em></div><div class="kck-i ok"><i>✓</i><span>Your profile is approved</span><em></em></div><div class="kck-i"><i></i><span style="color:var(--body)">Bank details</span><em class="lnko" style="font-style:normal">Add</em></div></div><span class="kb" style="width:100%;margin-top:16px">{ic("compass","i s")}Open full preview</span></div>'+'</div>'

# L6 submitted: listings page
def lrow(img,t,meta,pill,pcls,act,sub=''):
    return f'<div class="lr"><img src="@img:{img}:200" alt=""><div><b>{t}</b><small>{meta}</small>{f"<small class=lr-s>{sub}</small>" if sub else ""}</div><span class="pill4 {pcls}">{pill}</span><span class="kb sm">{act}</span>{ic("more")}</div>'
L6=dshell(f'''<div class="px-p" style="padding-top:28px;padding-bottom:56px">
<div class="hero"><div><span class="pill4">With our team</span><h1>Sent. We'll check your experience by Fri 12 Dec.</h1><p>"Tea country walk from Hatton" is with our team. We'll email you when it's live, or if anything needs a change. You can still edit it; edits don't move it back in the queue.</p></div>
{W['tl']([("Submitted","Thu 11 Dec, 2:40 PM","done"),("In review","By Fri 12 Dec","now"),("Live","Travellers can book","next")])}</div>
<div class="card2" style="margin-top:20px"><div class="ch"><div><h2>Your experiences</h2><p>3 experiences · 1 live · 1 with our team · 1 draft</p></div><span class="kb pri sm">{ic("plus","i s")}New experience</span></div>
{lrow('pidurangala','Tea country walk from Hatton, with breakfast on an estate','Private · 4 hours · US$200 per group','With our team','','Edit','Submitted Thu 11 Dec · decision by Fri 12 Dec')}
{lrow('kandy-temple','Kandy temple and tea country','Group · full day · US$75 per person','Live','grn','Edit','42 bookings · 4.9 ★')}
{lrow('adams-peak','Adam\'s Peak night climb','Private · 9 hours','Draft','gry','Continue','Step 2 of 5 · last edited Mon 8 Dec')}
</div></div>''',locked=False)

# L7 needs changes
S7=f'''<div class="kerr" style="border-color:#F5DFA3"><b>{ic("alert")}Our team asked for 2 changes · Fri 12 Dec</b><ul><li><span>Photos</span>: "Photo 4 is a stock image of Adam's Peak. Please use your own photos of this walk." · Priya</li><li><span>Cancellation policy</span>: "Less than 3 days gives no refund. Please give 25% back up to 24 hours before, to match similar walks." · Priya</li></ul>
<p class="kf-h" style="margin-left:28px">Everything else is approved. Fix these two and send it back; resubmitted experiences are checked first.</p></div>
<div class="kh"><div class="k2">Step 1 of 5</div><h1>Basics</h1></div>
{sec('Photos','At least 5. The first one is the cover in search.',photos()+'<div class="kfr bad" style="margin-top:12px">'+ic('alert')+'<div><b>Photo 4 · adams-peak.jpg</b><small>"Please use your own photos of this walk." · Priya, partner team</small></div><span class="kfr-s">Needs a change</span><span class="kfr-x">Replace</span></div>')}
<div class="kft"><span class="kb">Back</span><span class="kft-l"><b>0 of 2 fixed</b></span><span class="kb pri dis">Send back for review</span></div>'''
L7=TB('Saved just now')+'<div class="kw">'+steps(1,(2,3,5),err=(1,4))+'<div>'+S7+'</div>'+f'<div class="kp"><div class="kp-h">Preview<span>As travellers see it</span></div>{lcard()}<div class="kck"><h4>To fix</h4><div class="kck-i miss"><i></i><span style="color:var(--body)">Photo 4</span><em>Step 1</em></div><div class="kck-i miss"><i></i><span style="color:var(--body)">Cancellation policy</span><em>Step 4</em></div></div><div class="kck"><h4>Questions?</h4><p class="kf-h" style="margin-top:4px">Reply to Priya about this experience.</p><span class="kb sm" style="width:100%;margin-top:12px">Message Priya</span></div></div>'+'</div>'

# L8 approved and live
L8=dshell(f'''<div class="px-p" style="padding-top:28px;padding-bottom:56px">
<div class="hero grn"><div><span class="pill4 grn">Live</span><h1>Your experience is live. Travellers can book it now.</h1><p>Approved Fri 12 Dec, 10:05 AM. It shows in search for Hatton, Nuwara Eliya and tea walks. New bookings appear in Bookings, and we email you each one.</p></div>
{W['tl']([("Submitted","Thu 11 Dec","done"),("Approved","Fri 12 Dec","done"),("Live","Since 10:05 AM","done")])}</div>
<div class="wg"><div><div class="card2"><div class="ch"><div><h2>Tea country walk from Hatton</h2><p>Private · 4 hours · US$200 per group · instant confirmation</p></div></div>
<div class="dr big"><img src="@img:pidurangala:300" alt=""><div><b>ceylonnooks.com/e/tea-walk-hatton</b><small>Share it with past guests, or on your own site and social media.</small></div><span class="kb sm">Copy link</span></div>
<div style="display:flex;gap:8px;margin-top:16px"><span class="kb">View as a traveller</span><span class="kb">Edit</span><span class="kb">Pause</span></div>
{note('<b>Editing a live experience.</b> Small changes (photos order, FAQs, what to bring) go live straight away. Changes to the price, policy or itinerary are checked by our team first; the current version stays bookable meanwhile.')}</div></div>
<div class="zside"><div class="zbox"><h3>Next steps</h3><div class="kck-i ok" style="grid-template-columns:20px 1fr"><i>✓</i><span>Profile approved</span></div><div class="kck-i ok" style="grid-template-columns:20px 1fr"><i>✓</i><span>First experience live</span></div><div class="kck-i" style="grid-template-columns:20px 1fr auto"><i></i><span style="color:var(--body)">Add bank details</span><em class="lnko" style="font-style:normal">Add</em></div><div class="kck-i" style="grid-template-columns:20px 1fr auto"><i></i><span style="color:var(--body)">Add a second experience</span><em class="lnko" style="font-style:normal">Start</em></div></div></div></div></div>''',locked=False)

def relabel(h):
    return h.replace('<a class="on"><svg class="i"><use href="#today"/>','<a><svg class="i"><use href="#today"/>').replace('<a><svg class="i"><use href="#compass"/></svg>Listings','<a class="on"><svg class="i"><use href="#compass"/></svg>Listings').replace('<span class="me">CA</span>','<span class="me">HW</span>').replace('<b>Clinton Adeosun</b><small>Individual partner</small>','<b>Hill Country Walks</b><small>Business partner</small>')
L6=relabel(L6);L8=relabel(L8)
# phones
def mtop():return f'<div class="mt3"><!--LOGO--><span class="sp"></span><span class="sv">✓ Saved</span><span class="kb sm">Save and exit</span></div>'
def mstep(n,t):return f'<div class="mst"><b>Step {n} of 5 · {t}</b><small>{n-1} of 5 done</small><div class="ks-bar"><i style="width:{(n-1)*20}%"></i></div></div>'
P1=mtop()+mstep(1,'Basics')+f'''<div class="mb"><div class="mpv">{ic("compass","i s")}See it as travellers do<span>Preview</span></div>
{sec('Title and type','',field('Title',area('Tea country walk from Hatton, with breakfast on an estate',h=64),cnt='56 / 80')+field('Type',sel('Tours and walks'))+field('Description',area('Start in Hatton at 7 AM and walk up through the Dunkeld estate with a guide who grew up here…',h=96),cnt='<b style="color:#1F6B3D">612</b> / 400 min ✓'))}
{sec('Photos','At least 5. The first is the cover.','<div class="lph m">'+''.join(f'<div class="lph-i"><img src="@img:{m}:200" alt="">{"<span>Cover</span>" if i==0 else ""}</div>' for i,m in enumerate(['pidurangala','ella-nine-arch','kandy-temple','sigiriya']))+'<div class="lph-i add">'+ic('plus')+'<small>Add</small></div></div><p class="kf-h"><b style="color:#B45309">4 of 5 photos.</b> Add 1 more.</p><div class="kr2" style="grid-template-columns:1fr 1fr;margin-top:12px"><span class="kb sm">Take photo</span><span class="kb sm">Choose photos</span></div>')}</div>
<div class="mfb"><span class="kb">Back</span><span class="kb pri">Continue</span></div>'''
P2=mtop()+mstep(2,'Itinerary and price')+f'''<div class="mb">
{sec('Private or group?','',cards([('Private','One price for the whole group.'),('Group','Priced per person.')],on=0,cols=1))}
{sec('Your price','Before our commission. No VAT.',field('Price for the whole group',inp('200.00'))+field('Currency',sel('US$ · US dollar'))+
'<div class="lpr"><div class="lpr-r"><span>Your price</span><b>US$200.00</b></div><div class="lpr-r"><span>Platform fee</span><b>+ US$20.00</b></div><div class="lpr-r tot"><span>Travellers pay</span><b>US$220.00</b></div><div class="lpr-r"><span>Commission</span><b>− US$20.00</b></div><div class="lpr-r tot g"><span>You receive</span><b>US$180.00</b></div><p class="kf-h">≈ LKR 54,180, paid in LKR on payout day.</p></div>')}</div>
<div class="mfb"><span class="kb">Back</span><span class="kb pri">Continue</span></div>'''

L0='''<div class="fig-frame doc" id="l0" data-name="L0 · Notes · adding an experience and sending it for review" style="width:1440px;background:#fff"><div class="kdoc">
<div class="k">Partner · listing submission</div><h1>Add an experience and send it for review</h1>
<p class="lede">These screens follow the live 4-step "Add Experience" form, so the fields stay the same for development. We filled in every step on 11 Dec with our own test draft (not submitted). The changes make the requirements visible before Continue, add a review step, and cover what happens after submitting.</p>
<div class="cols"><div><h2>Screens</h2><ul>
<li><b>L1 Basics</b>: title, type, description, highlights, search words, start and meeting point, photos.</li>
<li><b>L2 Itinerary and price</b>: private or group, format, start and length, who can join, price with what travellers pay and what you receive.</li>
<li><b>L3 What's included</b>: how guests join, inclusions, fitness, insurance, FAQs.</li>
<li><b>L4 Policies and booking</b>: instant or accept each one, booking cutoff, cancellation (presets or your own tiers), add-ons, terms.</li>
<li><b>L5 Review and submit</b>, <b>L6 With our team</b>, <b>L7 Needs changes</b>, <b>L8 Live</b>.</li>
<li><b>L9, L10 Phone</b>: basics with photos, and price.</li></ul></div>
<div><h2>What changes from the live form</h2><ul>
<li><b>Limits shown up front.</b> Live says "Minimum 5 photos recommended", then blocks with "Upload at least 5 files"; the 400-character description minimum only appears as an error.</li>
<li><b>Price in the price step.</b> Live sets the price in Itinerary, then currency and payment in "Pricing". Currency now sits next to the price, with "Travellers pay" and "You receive".</li>
<li><b>Step 4 is renamed</b> "Policies and booking", and the custom cancellation tiers sit inside "Your own" instead of a text box plus a separate card.</li>
<li><b>Booking cutoff</b> (from P7.2) next to the approval choice; "accept each one" needs 24 h.</li>
<li><b>A review step</b> with a preview, what our team checks and a decision date. Live submits straight from step 4.</li>
<li><b>Paid promotion</b> ("Highlight this listing for $20/month") moves out of the form to after the listing is live.</li></ul></div>
<div><h2>Questions for Akila</h2><ul>
<li><b>LKR as a listing currency.</b> Travellers can't pay in LKR. Should partners still be able to price in LKR (shown converted)?</li>
<li><b>Editing while in review.</b> The design keeps the place in the queue. Does the backend allow edits to a submitted listing?</li>
<li><b>Editing a live listing.</b> Which changes need review? Suggested: price, policy and itinerary.</li>
<li><b>Review time.</b> "Within 1 business day" is assumed.</li>
<li><b>Admin side.</b> The new-listing review can reuse Changes to review (A4.2) with the whole listing marked as new.</li></ul></div></div></div></div>'''

F=[L0,frame('l1','L1 · Add an experience · step 1 basics · desktop',L1),frame('l2','L2 · Add an experience · step 2 itinerary and price · desktop',L2),
frame('l3','L3 · Add an experience · step 3 what\'s included · desktop',L3),frame('l4','L4 · Add an experience · step 4 policies and booking · desktop',L4),
frame('l5','L5 · Add an experience · step 5 review and submit · desktop',L5),frame('l6','L6 · Experience sent · with our team · listings · desktop',L6),
frame('l7','L7 · Experience needs changes · reviewer notes · desktop',L7),frame('l8','L8 · Experience approved · live · desktop',L8),
phone('l9','L9 · Add an experience · basics and photos · phone',P1),phone('l10','L10 · Add an experience · price · phone',P2)]
EX='<style>'+CSSW.replace('<style>','').replace('</style>','')+'''
.lph{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.lph.m{grid-template-columns:repeat(3,1fr)}.lph-i{position:relative;aspect-ratio:4/3;border-radius:12px;overflow:hidden;background:#EAE6E1}.lph-i img{width:100%;height:100%;object-fit:cover;display:block}
.lph-i span{position:absolute;left:8px;top:8px;font-size:12px;line-height:1;font-weight:700;background:#fff;border-radius:999px;padding:4px 8px}.lph-i.add{border:2px dashed var(--inp);background:#FAFAF9;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;color:var(--mut)}.lph-i.add small{font-size:13px}
.lhl{display:flex;flex-direction:column;gap:8px;align-items:flex-start}.lhl .ki{width:100%}
.lpr{margin-top:20px;border:1px solid var(--line);border-radius:16px;padding:16px;background:#FAFAF9}.lpr-h{font-size:14px;line-height:1.4;font-weight:800;margin-bottom:8px}.lpr-r{display:flex;justify-content:space-between;gap:12px;font-size:14px;line-height:1.55;color:var(--body);padding:4px 0}.lpr-r b{color:var(--ink);text-align:right}.lpr-r b small{display:block;font-size:12px;color:var(--mut);font-weight:600}
.lpr-r.tot{border-top:1px solid var(--line);margin-top:4px;padding-top:8px;font-weight:700;color:var(--ink)}.lpr-r.g b{color:#1F6B3D}
.lfq{border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin-top:8px}.lfq b{font-size:14px;line-height:1.4}.lfq p{font-size:13px;line-height:1.55;color:var(--body);margin-top:4px}
.ltr{margin-top:16px;display:flex;flex-direction:column;gap:8px;align-items:flex-start}.ltr-h,.ltr-r{display:grid;grid-template-columns:1fr 160px 64px;gap:12px;width:100%;align-items:center}.ltr-h span{font-size:13px;line-height:1.4;font-weight:700;color:var(--mut)}
.lad{display:grid;grid-template-columns:1fr auto auto;gap:16px;align-items:center;border:1px solid var(--line);border-radius:12px;padding:12px 16px}.lad b{font-size:15px;line-height:1.4}.lad small{display:block;font-size:13px;line-height:1.55;color:var(--mut)}
.lul{margin:0 0 0 20px;font-size:14px;line-height:1.55;color:var(--body);display:flex;flex-direction:column;gap:4px}
.lr{display:grid;grid-template-columns:88px 1fr auto auto 24px;gap:16px;align-items:center;padding:16px 0;border-top:1px solid var(--line)}.lr img{width:88px;height:64px;border-radius:12px;object-fit:cover}.lr b{display:block;font-size:15px;line-height:1.4}.lr small{display:block;font-size:13px;line-height:1.55;color:var(--mut)}.lr small.lr-s{color:var(--body)}
.pill4.gry{background:#F1EFEC;color:#44403C}
</style>'''
open(os.path.join(D,'lst.html'),'w').write(page('Add an experience',F,EX));print('ok')
