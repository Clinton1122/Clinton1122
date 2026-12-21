# P14 · Add a transport listing (Akila's "My Transport" brief, updated 20 Dec), fitted to the approved
# "Add an experience" flow (L1-L5): same top bar, stepper, sections, fields, preview and footer.
import os,re
D=os.path.dirname(os.path.abspath(__file__))
def ns(f,cut=None):
    n={'__file__':os.path.join(D,f)};s=open(os.path.join(D,f)).read()
    exec(s if cut is None else s.split(cut)[0],n);return n
P3=ns('gen_pph3.py');LS=P3['LS'];K=LS['K']
field,inp,area,sel,seg,chips,sec,note,ic,frame,phone,cards,topbar,stepper,footer,filerow=[K[x] for x in 'field inp area sel seg chips sec note ic frame phone cards topbar stepper footer filerow'.split()]
TR=ns('gen_trp.py');veh=TR['veh'];TRCSS=TR['TRCSS'];pill=TR['pill']

# ---------- shared pieces
NAMES=['Core details','Vehicle and service','Logistics and policies','Pricing and availability','Review and submit']
SUBS={'sd':['Title, overview, base, photos','Your vehicle, mileage, fuel','Drivers, deposit, pick-up','Daily rate, extras, dates','Send to our team'],
      'tf':['Title, overview, base, photos','Vehicle tiers, features','Meeting points, booking','Route prices, extras','Send to our team'],
      'cd':['Title, overview, base, photos','Tiers, driver, meals','Pick-up zone, booking','Day rate, km, extras','Send to our team']}
TYPE={'sd':'Self-drive rental','tf':'Airport and private transfer','cd':'Car with driver'}
def steps(t,now,done,err=()):
    st=[(a,b,'err' if i in err else ('done' if i in done else ('now' if i==now else 'next'))) for i,(a,b) in enumerate(zip(NAMES,SUBS[t]),1)]
    n=len(done)
    head=f'<div class="ks-hd"><b>{n} of 5 done</b>Saved as a draft as you go. Travellers can\'t see it yet.</div><div class="ks-bar"><i style="width:{n*20}%"></i></div><div class="tx-ty">{ic("car","i s")}{TYPE[t]}<span class="tx-lk">{ic("lock","i s")}</span></div>'
    return stepper(st,head)
TITLE={'sd':'Toyota Aqua hybrid, automatic','tf':'Airport transfers, Colombo airport to Kandy and the hills','cd':'Van and driver by the day, you choose the route'}
TB=lambda t,s='Saved 1 min ago':topbar('New transport listing · '+TITLE[t],s,'Save and exit')
TAG={'live':('grn','Goes live instantly'),'rev':('amb','Needs review'),'lock':('red','Locked after approval')}
def T(k):c,t=TAG[k];return f'<span class="mt-tag {c} tx-et">{t}</span>'
def S(title,sub,body,tag=None,opt=''):
    h=sec(title,sub,body,tag=opt)
    if tag:h=h.replace('</h2>',' '+''.join(T(x) for x in tag.split())+'</h2>',1)
    return h
def head(n,t,p):return f'<div class="kh"><div class="k2">Step {n} of 5</div><h1>{t}</h1><p>{p}</p></div>'
PRICE={'sd':('US$38','per day · automatic · 5 seats'),'tf':('From US$49','per vehicle · Colombo airport to Kandy'),'cd':('US$85','per day · van, up to 9 · 150 km a day')}
KIND={'sd':('car','b'),'tf':('van','a'),'cd':('van','c')}
META={'sd':'Negombo · 5 seats · 2 large bags · automatic','tf':'Colombo airport · car, van or minibus · meet and greet','cd':'Colombo · van with driver · traveller picks the route'}
def tcard(t,price=None,sub=None,kind=None,title=None,meta=None):
    p,s=PRICE[t];p=price or p;s=sub or s;k,tone=kind or KIND[t];ttl=title or TITLE[t];mm=meta or META[t]
    return f'''<div class="kpc">{veh(k,tone)}<div class="bd" style="padding-top:12px">
<div class="mt">{mm}</div><h3 style="margin-top:4px">{ttl}</h3>
<div class="kbd"><span class="g">Free cancellation up to 72 hours before pick-up</span><span>Pay later</span></div>
<p style="margin-top:12px"><b style="font-size:18px;color:var(--ink)">{p}</b> {s}</p><p class="kf-h" style="margin-top:2px">Photos show the vehicle type. Travellers get the same or similar.</p></div></div>'''
def checklist(items,title='This step'):
    h=f'<div class="kck"><h4>{title}</h4>'
    for a,state,meta in items:h+=f'<div class="kck-i {state}"><i>{"✓" if state=="ok" else ""}</i><span>{a}</span><em>{meta}</em></div>'
    return h+'</div>'
def right(t,items,**k):return f'<div class="kp"><div class="kp-h">Preview<span>As travellers see it</span></div>{tcard(t,**k)}{checklist(items)}</div>'
def page_(t,now,done,body,items,err=(),saved='Saved 1 min ago',extra='',**k):
    return TB(t,saved)+'<div class="kw">'+steps(t,now,done,err)+'<div>'+body+'</div>'+right(t,items,**k)+'</div>'+extra
def earn(price,unit,fee,pay,com,rec,lkr):
    return f'''<div class="lpr"><div class="lpr-h">How this price works</div><div class="lpr-r"><span>Your price</span><b>US${price} {unit}</b></div><div class="lpr-r"><span>Platform fee, paid by the traveller</span><b>+ US${fee}</b></div><div class="lpr-r"><span>VAT</span><b>Not registered</b></div><div class="lpr-r tot"><span>Travellers pay</span><b>US${pay}</b></div>
<div class="lpr-r"><span>Your commission</span><b>− US${com}</b></div><div class="lpr-r tot g"><span>You receive</span><b>US${rec} <small>≈ LKR {lkr}</small></b></div><p class="kf-h">Paid to your Sri Lankan bank account in LKR, in the next Tuesday or Friday payout after the trip is completed. Your commission rate is set in your partner agreement.</p></div>'''
def vpick(rows):
    out='<div class="tx-vp">'
    for g,items in rows:
        out+=f'<div class="tx-vg">{g}</div>'
        for on,kind,n,p,s,st in items:
            out+=f'<div class="tx-vr{" on" if on else ""}"><i>{"✓" if on else ""}</i>{veh(kind,"g",True)}<div><b>{n}</b><small><span class="mt-plate">{p}</span> {s}</small></div>{st}</div>'
    return out+'</div>'
OK=pill('Checked','ok');WAIT=pill("We're checking",'info');DUE=lambda t:f'<span class="mt-d red"><i></i>{t}</span>'
def photos5(kind,tone,n=6,lab=None):
    names=lab or ['Front','Side','Inside, front','Inside, back','Boot','Dashboard'][:n]
    h='<div class="lph">'
    for i,nm in enumerate(names):h+=f'<div class="lph-i tx-pi">{veh(kind,tone,True)}<small>{nm}</small>{"<span>Cover</span>" if i==0 else ""}</div>'
    return h+f'<div class="lph-i add">{ic("plus")}<small>Add more</small></div></div>'
def addon(n,u,p,m):return f'<div class="lad"><div><b>{n}</b><small>{u} · {m}</small></div><b>US${p}</b><span class="lnk" style="font-size:13px">Edit</span></div>'
def addbtn(t):return f'<span class="kb sm" style="margin-top:12px">{ic("plus","i s")}{t}</span>'
CONF=lambda on:cards([('Instant','Bookings are confirmed as soon as they\'re paid or held. You do nothing.','Travellers book more often with instant confirmation'),('You accept each one','You have 24 hours to accept or decline. Unaccepted bookings cancel after 24 hours.','')],on=on)
CANC=lambda on:cards([('Flexible','Full refund up to 24 hours before pick-up.',''),('Moderate','Full refund up to 72 hours before pick-up.',''),('Strict','Full refund up to 7 days before pick-up.','')],on=on,cols=3)
def avail(n):return f'<div class="tx-av">{ic("cal","i s")}<div><b>Blocked dates</b><small>{n}</small></div><span class="lnk">Open Availability</span></div>'

# ---------- P14.1 type picker
def tcard3(k,kind,tone,t,s,ex,on=False):
    return f'<div class="tx-tc{" on" if on else ""}">{veh(kind,tone)}<span class="ko-r"></span><b>{t}</b><small>{s}</small><em>Example: {ex}</em></div>'
PICK=f'''<div class="tx-pk"><div class="kh" style="text-align:center"><div class="k2">New transport listing</div><h1>What kind of transport?</h1><p>Each type has its own form. You can save it and finish later.</p></div>
<div class="tx-tg">{tcard3('sd','car','b','Self-drive rental','The traveller drives one of your registered vehicles.','Toyota Aqua hybrid, automatic.',True)}
{tcard3('tf','van','a','Airport and private transfer','Point to point trips, priced per vehicle per route.','Colombo airport to Kandy hotels.')}
{tcard3('cd','minibus','c','Car with driver','A vehicle and driver by the day, with km included.','A van and driver for 6 days, the traveller choosing the route.')}</div>
<div class="tx-pn">{ic("lock","i s")}You can't change the transport type after your listing is approved.</div>
<div class="tx-pn mut">Have a fixed route or itinerary? <span class="lnk">List it as an experience</span>.</div>
<div class="tx-pf"><span class="kb">Cancel</span><span class="kb pri">Start a self-drive rental</span></div></div>'''
P141=topbar('New transport listing','','Save and exit').replace('<span class="kt-sv">','<span class="kt-sv" style="display:none">')+PICK

# ---------- STEP 1 (all types; self-drive shown, others in the review)
def s1(t,err=False):
    ov={'sd':'A 2021 Toyota Aqua hybrid, automatic, kept in top condition. Easy to park in Colombo and Kandy, and it uses very little fuel on long trips into the hills. We hand it over at the airport or our Negombo office, cleaned and with a full tank. Bluetooth audio, reversing camera and two USB chargers.',
        'tf':'Private transfers from Colombo airport to Kandy, Nuwara Eliya, Ella and Sigiriya. Your driver waits in arrivals with your name, helps with the bags and stops for tea on the way if you like. We watch your flight, so a late landing is no problem.',
        'cd':'A van and an experienced driver by the day. You decide where to go: tea country, the cultural triangle or the south coast. Your driver knows the roads, the good roadside stops and where to stay. Plans can change day by day.'}[t]
    if err:ov='A 2021 Toyota Aqua hybrid, automatic. For quick replies WhatsApp us on <u class="tx-bad">077 555 0142</u> or see more photos at <u class="tx-bad">arkamtours.lk/aqua</u>. Easy to park in Colombo and Kandy and uses very little fuel.'
    base={'sd':'Gampaha (Negombo)','tf':'Gampaha (Colombo airport)','cd':'Colombo'}[t]
    kind,tone=KIND[t]
    ph=photos5(kind,tone,4 if err else 6)
    return head(1,'Core details','What travellers see first in search: the title, the overview, where you\'re based and the photos.')+\
     ('<div class="kerr"><b>'+ic('alert')+'2 things to fix before you continue</b><ul><li><span>Overview</span>: remove phone numbers and links.</li><li><span>Photos</span>: add at least 1 more.</li></ul></div>' if err else '')+\
     S('Title and overview','',field('Title',inp(TITLE[t]),'Say what it is and where. Example: "Toyota Prius hybrid, Colombo airport pick-up".',cnt=f'{len(TITLE[t])} / 80')+
       field('Overview',area('<span style="display:block">'+ov+'</span>',h=120),'What is the vehicle or service like? What makes it worth booking?',cnt=f'{len(re.sub("<[^>]+>","",ov))} / 1,000',err='Remove phone numbers and links. Travellers message you through Ceylon Nooks.' if err else '')+
       field('Base district',sel(base),'Where the vehicles are kept. Travellers search by district.'),tag='rev')+\
     S('Photos','At least 5, of your own vehicles. The first is the cover in search.',ph+
       (f'<p class="kf-e">{ic("alert","i s")}4 of 5 photos. Add at least 1 more.</p>' if err else '<p class="kf-h"><b style="color:#1F6B3D">6 photos ✓</b> · Drag to reorder. JPG, PNG or WEBP, up to 50 MB each. Outside, inside and the boot get the most bookings.</p>'),tag='rev')+\
     footer(back=True,left=('<b style="color:var(--bad)">2 things to fix</b>' if err else 'All done on this step'),cta='Continue to vehicle and service')

# ---------- SELF-DRIVE
SD2=head(2,'Vehicle and service','Pick the registered vehicle travellers will drive, then set the mileage and fuel rules.')+\
 S('Your vehicle','Only vehicles we\'ve checked can go live. Travellers see the make and model, never the plate.',
   vpick([('Cars',[(True,'car','Toyota Aqua 2021','CAB-4512','Automatic · hybrid · 5 seats · 2 bags',OK),(False,'car','Toyota Prius 2020','CAB-7710','Automatic · hybrid · 3 seats · 2 bags',DUE('Licence expired'))]),('Vans',[(False,'van','Toyota KDH van 2019','CAB-4521','Manual · diesel · 9 seats · 6 bags',OK)])])+
   '<p class="kf-h" style="margin-top:10px">Not in the list? <span class="lnk">Add a vehicle first</span>. It opens in a panel and you come straight back here.</p>',tag='lock')+\
 S('Mileage','',seg(['Unlimited','Limited'],on=0)+'<p class="kf-h">Unlimited km is the most booked option for self-drive. Choose Limited to set km per day and a price for extra km.</p>',tag='rev')+\
 S('Fuel policy','',cards([('Full to full','Handed over full. The traveller returns it full.',''),('Same to same','Returned with the same amount as at pick-up.',''),('Pre-paid tank','The traveller pays for a full tank and returns it empty.','')],on=0,cols=3),tag='rev')+\
 footer(left='All done on this step',cta='Continue to logistics and policies')
SD3=head(3,'Logistics and policies','What the price covers, who can drive, the deposit, and where and when the car is collected.')+\
 S('Included in the price','Anything not ticked, travellers will assume they pay for.',chips(['Basic insurance','Roadside help 24/7','Unlimited km','Phone holder','Child seat','+ Add your own'],on=('Basic insurance','Roadside help 24/7','Unlimited km','Phone holder')),tag='rev')+\
 S('Who can drive','',
   '<div class="kr2" style="margin-top:0">'+field('Youngest driver',inp('23 years'))+field('Licence held for at least',inp('2 years'))+'</div>'+
   '<div class="tx-docs"><b>Documents travellers bring</b><small>Set by Ceylon Nooks for every self-drive rental, shown on your listing.</small><ul><li>Full driving licence from home</li><li>Passport</li><li>Sri Lankan temporary driving licence, issued at Colombo airport arrivals</li></ul></div>',tag='rev')+\
 S('Security deposit','Held at pick-up and returned when the car comes back as it left.',
   '<div class="kr2" style="margin-top:0">'+field('Deposit',inp('200.00'),'In US$. Shown on your listing.')+field('How you take it',chips(['Card block','Cash at pick-up'],on=('Card block','Cash at pick-up')),'Tick both to let the traveller choose.')+'</div>',tag='live')+\
 S('Pick-up and return','',
   '<div class="tx-loc"><div><b>Colombo airport arrivals</b><small>Bandaranaike International Airport, Katunayake · 6 AM to 10 PM</small></div><span class="lnk">Edit</span></div><div class="tx-loc"><div><b>Our office, Negombo</b><small>42 Lewis Place, Negombo · 8 AM to 6 PM</small></div><span class="lnk">Edit</span></div>'+addbtn('Add a location')+
   field('Return',seg(['Same place only','Any of these places'],on=1)),tag='rev')+\
 S('Booking confirmation','',CONF(0),tag='live')+S('Cancellation policy','Shown as real dates on the listing and at checkout.',CANC(1),tag='rev')+\
 footer(left='All done on this step',cta='Continue to pricing and availability')
SD4=head(4,'Pricing and availability','Your daily rate, extras and when the car can be booked. Enter prices in US$, without VAT.')+\
 S('Daily rate','A day is 24 hours from pick-up.',
   '<div class="kr2" style="margin-top:0">'+field('Price per day',inp('38.00'))+field('Shortest rental',inp('2 days'))+'</div>'+earn('38.00','per day','3.80','41.80','3.80','34.20','10,290'),tag='live')+\
 S('Extras','Travellers add these at checkout. Mandatory extras are added to the price travellers see.',
   addon('Child seat','Per day','5.00','optional')+addon('Extra driver','Per rental','10.00','optional')+addon('Airport delivery after 10 PM','Per trip','15.00','optional')+addbtn('Add an extra'),tag='live')+\
 S('Availability','',field('Advance notice',seg(['Same day','12 h','24 h','48 h'],on=2),'How far ahead travellers must book, in Sri Lanka time.')+avail('None set. The car is blocked automatically when it\'s booked on any listing.'),tag='live')+\
 footer(left='All done on this step',cta='Continue to review')

# ---------- TRANSFER
TF2=head(2,'Vehicle and service','Travellers book a tier, not a specific car. Tick your registered vehicles for each tier.')+\
 S('Vehicle tiers','Grouped by body type. A tier shows the smallest seat and bag count of its vehicles.',
   '<div class="tx-tier"><div class="tx-th"><b>Car, up to 3 people</b><small>1 vehicle · 2 large bags</small></div>'+vpick([('',[(True,'car','Toyota Prius 2020','CAB-7710','Automatic · 3 seats · 2 bags',DUE('Licence expired'))])])+'</div>'+
   '<div class="tx-tier"><div class="tx-th"><b>Van, up to 9 people</b><small>2 vehicles · 6 large bags</small></div>'+vpick([('',[(True,'van','Toyota KDH van 2019','CAB-4521','Manual · 9 seats · 6 bags',OK),(True,'van','Toyota KDH van 2020','CAB-6630','Manual · 9 seats · 6 bags',WAIT)])])+'</div>'+
   '<div class="tx-tier"><div class="tx-th"><b>Minibus, up to 14 people</b><small>1 vehicle · 10 large bags</small></div>'+vpick([('',[(True,'minibus','Toyota HiAce 2018','NC-2207','Manual · 14 seats · 10 bags',OK)])])+'</div>'+addbtn('Add a tier'),tag='rev')+\
 S('Service features','',chips(['Meet and greet','Flight monitoring','Child seats','Wi-Fi','Bottled water','Phone charger','+ Add your own'],on=('Meet and greet','Flight monitoring','Child seats','Bottled water')),tag='rev')+\
 S('Free waiting time','',
   '<div class="kr2" style="margin-top:0">'+field('At the airport',seg(['30 min','60 min','90 min'],on=1),'From the time the flight lands.')+field('Anywhere else',seg(['15 min','30 min'],on=0),'From the booked pick-up time.')+'</div>',tag='rev')+\
 footer(left='All done on this step',cta='Continue to logistics and policies')
def TF3(manual=False):
    w=note('<b>Airport pick-ups are often booked at short notice.</b> If you accept each booking, travellers wait for your answer, and bookings you haven\'t accepted cancel after 24 hours. Most transfer partners use instant confirmation.','warn') if manual else ''
    return head(3,'Logistics and policies','Where drivers meet travellers, what the price covers, and how bookings are confirmed.')+\
     S('Meeting points','',
       '<div class="tx-loc"><div><b>Colombo airport arrivals, in front of the Arrival Lounge</b><small>Preset for airport pick-ups. The driver holds a sign with the traveller\'s name.</small></div><span class="mt-tag grn">Airport</span></div>'+
       '<div class="tx-loc"><div><b>The traveller\'s hotel or address</b><small>For every other pick-up. Travellers give the address at checkout.</small></div><span class="lnk">Edit</span></div>'+addbtn('Add a meeting point'),tag='rev')+\
     S('Included in the price','',chips(['Driver','Fuel','Highway tolls','Parking','Meet and greet','+ Add your own'],on=('Driver','Fuel','Highway tolls','Parking','Meet and greet')),tag='rev')+\
     S('Booking confirmation','',CONF(1 if manual else 0)+w,tag='live')+S('Cancellation policy','Shown as real dates on the listing and at checkout.',CANC(0),tag='rev')+\
     footer(left='All done on this step',cta='Continue to pricing and availability')
ROUTES=[('Kandy','About 3 h 30 min · 115 km','49','65','95'),('Nuwara Eliya','About 5 h · 170 km','85','110','150'),('Ella','About 6 h 30 min · 230 km','120','150','200'),('Sigiriya','About 4 h · 160 km','75','95','135')]
def rtable(rows,last_open=False):
    h='<div class="tx-rt"><div class="tx-rh"><span>Colombo airport to</span><span>Car, up to 3</span><span>Van, up to 9</span><span>Minibus, up to 14</span><span></span></div>'
    for a,b,c1,c2,c3 in rows:h+=f'<div class="tx-rr"><div><b>{a}</b><small>{b}</small></div><div class="ki">US$ {c1}</div><div class="ki">US$ {c2}</div><div class="ki">US$ {c3}</div><span class="lnk" style="font-size:13px">Remove</span></div>'
    return h+'</div>'
TF4=head(4,'Pricing and availability','One price per vehicle for each route, the whole way. Enter prices in US$, without VAT.')+\
 S('Route prices','Each price is one way, for the whole vehicle and everyone in it. Return trips are booked as two transfers.',
   rtable(ROUTES)+addbtn('Add a route')+'<div class="kr2">'+field('Lowest one-way price per vehicle',inp('49.00'),'No route can be priced lower. Shown as "From US$49" in search.')+field('Routes not in the list',seg(['Travellers ask you','Not offered'],on=0))+'</div>'+
   earn('49.00','per trip','4.90','53.90','4.90','44.10','13,270'),tag='live')+\
 S('Extras','',addon('Child seat','Per trip','5.00','optional')+addon('Extra stop on the way','Per stop','8.00','optional')+addbtn('Add an extra'),tag='live')+\
 S('Availability','',field('Advance notice',seg(['3 h','6 h','12 h','24 h'],on=1))+avail('Fri 25 Dec, all tiers. Vehicles are blocked automatically when booked.'),tag='live')+\
 footer(left='All done on this step',cta='Continue to review')

# ---------- CAR WITH DRIVER
CD2=head(2,'Vehicle and service','Choose the vehicles in each tier, who drives, and how the driver\'s meals and room are paid.')+\
 S('Vehicle tiers','Travellers book a tier, not a specific vehicle.',
   '<div class="tx-tier"><div class="tx-th"><b>Van, up to 9 people</b><small>2 vehicles · 6 large bags</small></div>'+vpick([('',[(True,'van','Toyota KDH van 2019','CAB-4521','Manual · 9 seats · 6 bags',OK),(True,'van','Toyota KDH van 2020','CAB-6630','Manual · 9 seats · 6 bags',WAIT)])])+'</div>'+addbtn('Add a tier'),tag='rev')+\
 S('Who drives','',cards([('Driver','A licensed, experienced driver.',''),('SLTDA chauffeur guide','A driver licensed by the tourist board to guide at sites.','Travellers pay more for a chauffeur guide')],on=1),tag='rev')+\
 S('Driver\'s meals and room','On trips of more than one day.',cards([('Included in the day rate','Travellers pay nothing extra.',''),('Traveller pays per night','A set amount per night away.','')],on=0),tag='rev')+\
 footer(left='All done on this step',cta='Continue to logistics and policies')
CD3=head(3,'Logistics and policies','Where trips can start, whether they end there, and what the day rate covers.')+\
 S('Pick-up zone','',field('Pick-ups from',chips(['Colombo','Colombo airport','Negombo','Kandy','Galle','+ Add an area'],on=('Colombo','Colombo airport','Negombo')))+
   field('Where the trip ends',seg(['Anywhere in Sri Lanka','Back where it started'],on=0),'If it ends elsewhere, the driver\'s trip home is included in the day rate.'),tag='rev')+\
 S('Included in the price','',chips(['Driver','Fuel','Highway tolls','Parking','Driver\'s meals and room','Bottled water','+ Add your own'],on=('Driver','Fuel','Highway tolls','Parking','Driver\'s meals and room')),tag='rev')+\
 S('Booking confirmation','',CONF(0),tag='live')+S('Cancellation policy','',CANC(2),tag='rev')+\
 footer(left='All done on this step',cta='Continue to pricing and availability')
CD4=head(4,'Pricing and availability','A price per vehicle per day, with km included. Enter prices in US$, without VAT.')+\
 S('Day rate per tier','',
   '<div class="tx-rt"><div class="tx-rh c4"><span>Tier</span><span>Price per day</span><span>Km included a day</span><span>Each extra km</span></div><div class="tx-rr c4"><div><b>Van, up to 9 people</b><small>2 vehicles</small></div><div class="ki">US$ 85.00</div><div class="ki">150 km</div><div class="ki">US$ 0.30</div></div></div>'+
   '<div class="kr2">'+field('Shortest hire',inp('1 day'))+field('Longest hire',inp('14 days'))+'</div>'+earn('85.00','per day','8.50','93.50','8.50','76.50','23,030'),tag='live')+\
 S('Extras','',addon('Child seat','Per day','4.00','optional')+addbtn('Add an extra'),tag='live')+\
 S('Availability','',field('Advance notice',seg(['12 h','24 h','48 h'],on=1))+avail('None set.'),tag='live')+\
 footer(left='All done on this step',cta='Continue to review')

# ---------- TWO-WHEELERS (self-drive variants)
SC2=head(2,'Vehicle and service','Pick the scooters travellers will ride. Identical scooters can share one listing.')+\
 S('Your scooters','Tick every identical scooter. Travellers see how many are free on their dates.',
   vpick([('Scooters',[(True,'scooter','Honda Dio 2022','BHK-3381','Automatic · 110 cc · top box',WAIT),(True,'scooter','Honda Dio 2022','BHK-3382','Automatic · 110 cc · top box',OK),(True,'scooter','Honda Dio 2022','BHK-3390','Automatic · 110 cc · top box',OK),(False,'scooter','Honda Dio 2022','BHK-3391','Automatic · 110 cc · no top box',OK)])])+
   '<p class="kf-h" style="margin-top:10px"><b style="color:var(--ink)">3 scooters</b> in this listing.</p>',tag='lock')+\
 S('Riding gear','',
   '<div class="kr2" style="margin-top:0">'+field('Helmets included',inp('2 per scooter'))+field('Pillion allowed',seg(['Yes','No'],on=0))+'</div>'+
   field('Also included',chips(['Rain covers','Phone holder','Gloves','Lock and chain','+ Add your own'],on=('Rain covers','Phone holder','Lock and chain'))),tag='rev')+\
 S('Mileage and fuel','',seg(['Unlimited','Limited'],on=0)+field('Fuel policy',seg(['Full to full','Same to same'],on=1)),tag='rev')+\
 note('<b>Licence rule shown to travellers:</b> their home licence must include a motorcycle category, plus the Sri Lankan temporary licence from Colombo airport arrivals.','blue')+\
 footer(left='All done on this step',cta='Continue to logistics and policies')
BK2=head(2,'Vehicle and service','Bicycles are counted, not registered. No plates, documents or licence.')+\
 S('Your bicycles','',
   cards([('Bicycle','Pedal only.',''),('E-bike','Electric assist.','')],on=0)+
   '<div class="kr2">'+field('Make and model',inp('Trek Marlin 5'),opt='Optional')+field('Number available',inp('12'),'Travellers see how many are free on their dates.')+'</div>'+
   field('Frame sizes',chips(['XS','S','M','L','XL'],on=('S','M','L')),'Travellers pick a size at checkout.'),tag='rev')+\
 S('Included and who can ride','',
   field('Included',chips(['Helmet','Lock','Lights','Repair kit','Water bottle holder','+ Add your own'],on=('Helmet','Lock','Lights')))+
   '<div class="kr2">'+field('Youngest rider',inp('12 years'),'Under 18s ride with an adult.')+field('Pricing',seg(['Per day'],on=0),'Hourly and half-day prices aren\'t available yet.')+'</div>',tag='rev')+\
 footer(left='All done on this step',cta='Continue to logistics and policies')

# ---------- REVIEW
def rv(t,s,cls='',miss=''):
    i={'':'✓','opt':'–','bad':'!'}[cls]
    m=f'<small class="tx-miss">{miss}</small>' if miss else ''
    return f'<div class="krv {cls}"><i>{i}</i><div><b>{t}</b><small>{s}</small>{m}</div><span class="lnk">Change</span></div>'
def review(t,rows,missing=0):
    btn=f'<span class="kb pri{" dis" if missing else ""}">Submit for review</span>'
    top=f'<div class="kerr" style="margin-bottom:16px"><b>{ic("alert")}{missing} answers are missing</b><p class="kf-h" style="margin:4px 0 0 28px">Add them and Submit for review turns on. Everything else is saved.</p></div>' if missing else ''
    return head(5,'Review and submit','Check it once as a traveller would, then send it to our team.')+top+'<div class="kx">'+''.join(rows)+'</div>'+\
     '<div class="kx"><div class="kx-h" style="margin-bottom:8px"><h2>What our team checks</h2><p>Usually takes 1 to 2 working days. We email and WhatsApp you either way.</p></div><ul class="lul"><li>Vehicles and documents are checked and in date</li><li>Photos are your own and match the vehicles</li><li>Prices, what\'s included and pick-up details are clear</li><li>Nothing asks travellers to pay or talk outside Ceylon Nooks</li></ul></div>'+\
     '<div class="kcb on"><i>✓</i><span>The vehicles are run by Arkam Sahdi Tours and the details are accurate. I agree to the <span class="lnk">listing rules</span>.</span></div>'+\
     f'<div class="kft"><span class="kb">Back</span><span class="kft-l">{"Add the missing answers to submit." if missing else "You can still edit it while it\'s with our team."}</span>{btn}</div>'
SDR=review('sd',[rv('Core details','Toyota Aqua hybrid, automatic · 312-character overview · based in Gampaha (Negombo) · 6 photos'),
 rv('Vehicle and service','Toyota Aqua 2021 · CAB-4512 · checked · unlimited km · full to full'),
 rv('Logistics and policies','Basic insurance, roadside help, unlimited km, phone holder · drivers 23+, licence 2 years · US$200 deposit, card block or cash · Colombo airport and Negombo, return to either · instant · Moderate, 72 hours'),
 rv('Pricing and availability','US$38 a day, 2 days minimum (travellers pay US$41.80) · 3 extras · book 24 hours ahead')])
TFR=review('tf',[rv('Core details','Airport transfers, Colombo airport to Kandy and the hills · 247-character overview · 6 photos'),
 rv('Vehicle and service','3 tiers, 4 vehicles · meet and greet, flight monitoring, child seats, water · 60 min free waiting at the airport','bad','Toyota Prius · CAB-7710: revenue licence expired. Renew it or untick it.'),
 rv('Logistics and policies','Colombo airport arrivals and the traveller\'s address · instant · Flexible, 24 hours','bad','Included in the price: tick at least one.'),
 rv('Pricing and availability','4 routes from US$49 · 2 extras · book 6 hours ahead')],missing=2)
CDR=review('cd',[rv('Core details','Van and driver by the day, you choose the route · 6 photos'),rv('Vehicle and service','1 tier: van, up to 9 · SLTDA chauffeur guide · meals and room included'),
 rv('Logistics and policies','Pick-ups from Colombo, the airport and Negombo · ends anywhere · instant · Strict, 7 days'),rv('Pricing and availability','US$85 a day with 150 km, then US$0.30 a km · 1 to 14 days · book 24 hours ahead')])
R_SIDE=lambda t,ok=True:f'<div class="kp"><div class="kp-h">Preview<span>As travellers see it</span></div>{tcard(t)}'+checklist([('All 4 steps done','ok' if ok else 'miss','' if ok else '2 missing'),('Your profile is approved','ok',''),('Vehicles checked','ok' if ok else 'miss','' if ok else '1 expired')],'Before you submit')+f'<span class="kb" style="width:100%;margin-top:16px">{ic("compass","i s")}Open full preview</span></div>'

# ---------- DRAFT SAVED + AFTER SUBMIT
TOAST='<div class="avtoast" style="position:absolute">'+ic('check','i s')+'<span><b>Draft saved.</b> Find it in Listings, Transport, under Drafts. Pick up where you left off any time.</span><span class="link">Go to Listings</span></div>'
SUB=TR['hd']('Listings')+TR['page'](TR['head']('<b>3 live</b>, 1 with our team, 1 draft, 1 paused. Manage your vehicles, rentals and transfer services.')+TR['types']()+
 '<div class="tx-sent">'+ic('check','i')+'<div><b>Sent for review. We usually check it within 1 to 2 working days.</b><small>"Toyota Aqua hybrid, automatic" is with our team. We\'ll email and WhatsApp you when it\'s live or if anything needs a change. You can still edit it.</small></div><span class="avx">×</span></div>'+
 '<div class="mt-row">'+TR['seg']('L')+'</div>'+TR['stats']('With our team',counts={'With our team':'1','Live':'3'})+TR['tools']()+'<div class="zlist">'+
 TR['card'](dict(TR['LISTINGS'][1],st=pill('With our team','info'),t='Toyota Aqua hybrid, automatic',code='TR-1066',sub='Toyota Aqua 2021 · CAB-4512 · 5 seats · 2 large bags',al=[],m1='Sent Mon 21 Dec',m2='Decision by Wed 23 Dec',menu='team'))+'</div>')

# ---------- frames
def L(fid,name,body,extra=''):return frame(fid,name,body,extra=extra)
DF=[L('p1','P14.1 · Add transport · choose a type · desktop',P141),
 L('p2','P14.2 · Add transport · self-drive · step 1 core details · desktop',page_('sd',1,(),s1('sd'),[('Title','ok','30 / 80'),('Overview','ok','312'),('Base district','ok',''),('Photos','ok','6 / 5 min')])),
 L('p3','P14.3 · Add transport · self-drive · step 2 vehicle and service · desktop',page_('sd',2,(1,),SD2,[('Vehicle','ok','CAB-4512'),('Mileage','ok','Unlimited'),('Fuel policy','ok','Full to full')])),
 L('p4','P14.4 · Add transport · self-drive · step 3 logistics and policies · desktop',page_('sd',3,(1,2),SD3,[('Included','ok','4'),('Drivers','ok','23+'),('Deposit','ok','US$200'),('Pick-up and return','ok','2 places'),('Confirmation','ok','Instant'),('Cancellation','ok','Moderate')])),
 L('p5','P14.5 · Add transport · self-drive · step 4 pricing and availability · desktop',page_('sd',4,(1,2,3),SD4,[('Daily rate','ok','US$38'),('Extras','ok','3 · optional'),('Advance notice','ok','24 h')])),
 L('p6','P14.6 · Add transport · self-drive · review and submit · desktop',TB('sd','Saved just now')+'<div class="kw">'+steps('sd',5,(1,2,3,4))+'<div>'+SDR+'</div>'+R_SIDE('sd')+'</div>'),
 L('p7','P14.7 · Add transport · transfer · step 2 vehicle tiers and features · desktop',page_('tf',2,(1,),TF2,[('Tiers','ok','3 · 4 vehicles'),('Features','ok','4'),('Free waiting','ok','60 min')])),
 L('p8','P14.8 · Add transport · transfer · step 3 meeting points and booking · desktop',page_('tf',3,(1,2),TF3(),[('Meeting points','ok','2'),('Included','ok','5'),('Confirmation','ok','Instant'),('Cancellation','ok','Flexible')])),
 L('p9','P14.9 · Add transport · transfer · step 4 route prices · desktop',page_('tf',4,(1,2,3),TF4,[('Routes','ok','4'),('Lowest price','ok','US$49'),('Extras','ok','2'),('Advance notice','ok','6 h')])),
 L('p10','P14.10 · Add transport · car with driver · step 2 tiers and driver · desktop',page_('cd',2,(1,),CD2,[('Tiers','ok','1 · 2 vehicles'),('Driver','ok','Chauffeur guide'),('Meals and room','ok','Included')])),
 L('p11','P14.11 · Add transport · car with driver · step 3 pick-up zone · desktop',page_('cd',3,(1,2),CD3,[('Pick-up zone','ok','3 areas'),('Ends','ok','Anywhere'),('Confirmation','ok','Instant'),('Cancellation','ok','Strict')])),
 L('p12','P14.12 · Add transport · car with driver · step 4 day rate and km · desktop',page_('cd',4,(1,2,3),CD4,[('Day rate','ok','US$85'),('Km a day','ok','150'),('Extra km','ok','US$0.30')])),
 L('p13','P14.13 · Add transport · car with driver · review and submit · desktop',TB('cd','Saved just now')+'<div class="kw">'+steps('cd',5,(1,2,3,4))+'<div>'+CDR+'</div>'+R_SIDE('cd')+'</div>'),
 L('p14','P14.14 · Add transport · transfer · review with missing answers · desktop',TB('tf','Saved just now')+'<div class="kw">'+steps('tf',5,(1,4),err=(2,3))+'<div>'+TFR+'</div>'+R_SIDE('tf',False)+'</div>'),
 L('p15','P14.15 · Add transport · self-drive scooters · step 2 · desktop',page_('sd',2,(1,),SC2,[('Scooters','ok','3'),('Helmets','ok','2 each'),('Mileage and fuel','ok','')],price='US$12',sub='per day · Honda Dio scooter · 110 cc',kind=('scooter','d'),title='Honda Dio scooters in Ella',meta='Ella · scooter · 110 cc · 2 helmets')),
 L('p16','P14.16 · Add transport · self-drive bicycles · step 2 · desktop',page_('sd',2,(1,),BK2,[('Type','ok','Bicycle'),('Number','ok','12'),('Sizes','ok','S to L'),('Youngest rider','ok','12')],price='US$8',sub='per day · mountain bike',kind=('bicycle','e'),title='Mountain bikes in Sigiriya',meta='Sigiriya · 12 bicycles · sizes S to L')),
 L('p17','P14.17 · Add transport · step 1 · errors on Continue, contact details blocked · desktop',page_('sd',1,(),s1('sd',True),[('Title','ok','30 / 80'),('Overview','miss','Has a phone number'),('Base district','ok',''),('Photos','miss','4 / 5 min')],err=(1,))),
 L('p18','P14.18 · Add transport · transfer · step 3 · accept each booking warning · desktop',page_('tf',3,(1,2),TF3(True),[('Meeting points','ok','2'),('Included','ok','5'),('Confirmation','ok','You accept'),('Cancellation','ok','Flexible')])),
 L('p19','P14.19 · Add transport · draft saved · desktop',page_('sd',2,(1,),SD2,[('Vehicle','ok','CAB-4512'),('Mileage','ok','Unlimited'),('Fuel policy','ok','Full to full')],saved='Saved just now',extra=TOAST),extra=';position:relative'),
 L('p20','P14.20 · Add transport · sent for review · Listings, with our team · desktop',SUB),
]
# ---------- phones
PB=P3['B'];bar=P3['bar']
def mtop():return LS['mtop']()
def mstep(n,t):return LS['mstep'](n,t)
def strip(h):return re.sub(r'<div class="kft">.*?</div>\s*$','',h,flags=re.S)
PDF=[]
def add(fid,name,body):PDF.append(phone(fid,name+' · phone',body))
def form(n,t,body,btns):return mtop()+mstep(n,t)+f'<div class="mb">{body}</div>'+bar(btns)
MPICK=f'''<div class="mb"><div class="kh"><div class="k2">New transport listing</div><h1 style="font-size:26px">What kind of transport?</h1><p>Each type has its own form.</p></div>
<div class="tx-tg m">{tcard3('sd','car','b','Self-drive rental','The traveller drives your registered vehicle.','Toyota Aqua hybrid.',True)}{tcard3('tf','van','a','Airport and private transfer','Point to point, per vehicle per route.','Colombo airport to Kandy.')}{tcard3('cd','minibus','c','Car with driver','A vehicle and driver by the day.','A van and driver for 6 days.')}</div>
<div class="tx-pn">{ic("lock","i s")}You can't change the type after approval.</div><div class="tx-pn mut">Have a fixed route? <span class="lnk">List it as an experience</span>.</div></div>'''
add('q1','P14.1 · Add transport · choose a type',mtop()+MPICK+bar([PB('Cancel'),PB('Start','pri')]))
add('q2','P14.17 · Add transport · step 1 · errors on Continue',form(1,'Core details',strip(s1('sd',True)),[PB('Back'),PB('Continue','pri')]))
add('q3','P14.3 · Add transport · self-drive · step 2 vehicle and service',form(2,'Vehicle and service',strip(SD2),[PB('Back'),PB('Continue','pri')]))
add('q4','P14.7 · Add transport · transfer · step 2 vehicle tiers',form(2,'Vehicle and service',strip(TF2),[PB('Back'),PB('Continue','pri')]))
add('q5','P14.12 · Add transport · car with driver · step 4 day rate',form(4,'Pricing and availability',strip(CD4),[PB('Back'),PB('Continue','pri')]))
add('q6','P14.14 · Add transport · transfer · review with missing answers',form(5,'Review and submit',strip(TFR).replace('<div class="kcb on">','<div class="kcb on" style="display:none">'),[PB('Back'),PB('Submit for review','pri dis')]))
add('q7','P14.20 · Add transport · sent for review',TR['pbody'](TR['mhead']('<b>3 live</b>, 1 with our team.')+TR['MTYPE']+'<div class="tx-sent m">'+ic('check','i')+'<div><b>Sent for review</b><small>We usually check it within 1 to 2 working days.</small></div></div>'+TR['mseg']('L')+TR['mstats']()+TR['mcard'](dict(TR['LISTINGS'][1],st=pill('With our team','info'),code='TR-1066',al=[],m1='Sent Mon 21 Dec',m2='Decision by Wed 23 Dec')))+TR['tb']('More'))

NOTES='''<div class="fig-frame doc" id="p0" data-name="P14.0 · Notes · adding a transport listing" style="width:1440px;background:#fff"><div class="kdoc">
<div class="k">Partner · Akila's My Transport brief</div><h1>Add a transport listing</h1>
<p class="lede">The brief's Add Transport flow, built on the approved Add an experience screens (L1 to L5): same top bar, stepper, sections, preview and footer, so the two share components. A type picker comes first, then 4 steps and Review and submit.</p>
<div class="cols"><div><h2>Screens</h2><ul>
<li><b>P14.1</b> Choose a type, from New listing, Transport (P7.3).</li>
<li><b>Self-drive</b> P14.2 to P14.6, steps 1 to 4 and review. Step 1 is the same for every type.</li>
<li><b>Transfer</b> P14.7 to P14.9, then P14.14 review with missing answers.</li>
<li><b>Car with driver</b> P14.10 to P14.13.</li>
<li><b>Two-wheelers</b> P14.15 scooters, P14.16 bicycles.</li>
<li><b>States</b> P14.17 errors and contact details blocked, P14.18 accept-each-booking warning, P14.19 draft saved, P14.20 after submitting.</li></ul></div>
<div><h2>How the brief fits</h2><ul>
<li><b>Edit-rule tags</b> on every section: Goes live instantly (green), Needs review (amber), Locked after approval (red).</li>
<li><b>Prices in US$ without VAT.</b> The price box shows what travellers pay and what the partner receives in amounts, the same as experiences, with the payout line from the brief.</li>
<li><b>Vehicles come from the register.</b> Only checked vehicles can go live; an expired document shows in red in the picker.</li>
<li><b>Self-drive documents</b> are fixed and shown, not edited: home licence, passport and the Sri Lankan temporary licence, with no fee mentioned.</li>
<li><b>Blocked dates</b> link to Availability (P12) instead of a second calendar.</li>
<li><b>Stepper</b> has 5 steps like experiences, so phone reads "Step 2 of 5".</li></ul></div>
<div><h2>Decisions designed with the brief's recommendation</h2><ul>
<li>Deposit: card block or cash, the partner's choice.</li><li>Several identical scooters, motorbikes or bicycles in one listing.</li><li>Bicycles priced per day only.</li><li>Transfers default to instant confirmation, with a warning if the partner switches.</li><li>Car with driver included as open-ended hire by the day.</li></ul></div></div></div></div>'''
CSS='''<style>
.mt-ph{display:flex!important;align-items:center;justify-content:center}.mt-ph .mt-v{margin:0 auto;flex:none}.tx-pk .kh p{max-width:none;text-align:center;margin-left:auto;margin-right:auto}
.tx-ty{display:flex;align-items:center;gap:8px;margin:14px 0 6px;padding:10px 12px;border-radius:12px;background:var(--tray);font-size:13px;font-weight:700;color:var(--ink)}.tx-lk{margin-left:auto;color:var(--mut)}
.tx-et{margin-left:8px;vertical-align:middle}.kx-h h2 .mt-tag{font-family:var(--t)}
.kpc .mt-ph{height:180px}.kpc .mt-ph:after{display:none}
.tx-pk{max-width:1040px;margin:0 auto;padding:48px 0 64px}.tx-pk .kh h1{font-size:40px}
.tx-tg{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:28px}.tx-tc{position:relative;border:1px solid var(--line);border-radius:18px;background:#fff;overflow:hidden;padding:0 0 18px}.tx-tc.on{border:2px solid var(--pri);background:var(--tint)}
.tx-tc .mt-ph{height:140px}.tx-tc .mt-ph:after{display:none}.tx-tc b{display:block;font-size:17px;margin:14px 18px 0;color:var(--ink)}.tx-tc small{display:block;font-size:14px;line-height:1.5;color:var(--body);margin:4px 18px 0}.tx-tc em{display:block;font-style:normal;font-size:13px;color:var(--mut);margin:10px 18px 0}
.tx-tc .ko-r{position:absolute;right:14px;top:14px;width:22px;height:22px;border-radius:50%;border:2px solid var(--inp);background:#fff;z-index:2}.tx-tc.on .ko-r{border:7px solid var(--pri)}
.tx-pn{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:20px;font-size:14px;font-weight:600;color:var(--ink)}.tx-pn.mut{margin-top:8px;font-weight:400;color:var(--mut)}
.tx-pf{display:flex;justify-content:flex-end;gap:10px;margin-top:28px;padding-top:20px;border-top:1px solid var(--line)}
.tx-tg.m{grid-template-columns:1fr;gap:10px;margin-top:16px}.tx-tg.m .tx-tc{display:grid;grid-template-columns:88px 1fr;padding:12px;column-gap:12px}.tx-tg.m .mt-ph{height:64px;width:88px;border-radius:10px;grid-row:span 3}.tx-tg.m .mt-v{width:72px;height:40px}.tx-tg.m b,.tx-tg.m small,.tx-tg.m em{margin:0;padding-right:24px}.tx-tg.m b{font-size:15px}.tx-tg.m small{font-size:13px}.tx-tg.m em{font-size:12px;margin-top:4px}
.mb .tx-pn{font-size:13px;justify-content:flex-start}
.tx-pi{background:transparent}.tx-pi .mt-ph.sm{width:100%;height:100%;border-radius:0}.tx-pi .mt-ph.sm .mt-v{width:70%;height:60%}.tx-pi small{position:absolute;left:8px;bottom:6px;font-size:11.5px;font-weight:700;color:var(--ink)}
.tx-vp{display:flex;flex-direction:column;gap:8px}.tx-vg{font-size:12px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;color:var(--mut);margin-top:4px}
.tx-vr{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:14px;padding:10px 12px;background:#fff}.tx-vr.on{border-color:var(--ink);box-shadow:0 0 0 1px var(--ink)}.tx-vr>i{width:22px;height:22px;border-radius:6px;border:2px solid var(--inp);display:grid;place-items:center;font-style:normal;font-size:13px;color:#fff;flex:none}.tx-vr.on>i{background:var(--ink);border-color:var(--ink)}
.tx-vr>div{flex:1;min-width:0}.tx-vr b{display:block;font-size:14.5px;color:var(--ink)}.tx-vr small{display:block;font-size:12.5px;color:var(--mut);margin-top:2px}
.tx-tier{border:1px solid var(--line);border-radius:16px;padding:14px;margin-top:12px;background:#FAFAF9}.tx-tier:first-child{margin-top:0}.tx-th{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px}.tx-th b{font-size:15px;color:var(--ink)}.tx-th small{font-size:13px;color:var(--mut)}
.tx-docs{margin-top:16px;border-radius:14px;background:#FAFAF9;border:1px solid var(--line);padding:14px 16px}.tx-docs b{display:block;font-size:14px;color:var(--ink)}.tx-docs small{display:block;font-size:13px;color:var(--mut);margin-top:2px}.tx-docs ul{margin:8px 0 0 18px;font-size:14px;line-height:1.6;color:var(--body)}
.tx-loc{display:flex;justify-content:space-between;align-items:center;gap:12px;border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin-bottom:8px}.tx-loc b{display:block;font-size:14.5px;color:var(--ink)}.tx-loc small{display:block;font-size:13px;color:var(--mut)}
.tx-av{display:flex;align-items:center;gap:12px;margin-top:16px;border:1px solid var(--line);border-radius:12px;padding:12px 16px}.tx-av div{flex:1}.tx-av b{display:block;font-size:14px;color:var(--ink)}.tx-av small{font-size:13px;color:var(--mut)}
.tx-rt{border:1px solid var(--line);border-radius:14px;overflow:hidden}.tx-rh,.tx-rr{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr 60px;gap:10px;align-items:center;padding:10px 14px}.tx-rh.c4,.tx-rr.c4{grid-template-columns:1.5fr 1fr 1fr 1fr}
.tx-rh{background:#FAFAF9;font-size:12.5px;font-weight:700;color:var(--mut)}.tx-rr{border-top:1px solid var(--line)}.tx-rr b{display:block;font-size:14px;color:var(--ink)}.tx-rr small{display:block;font-size:12px;color:var(--mut)}.tx-rr .ki{height:40px;font-size:14px}
.tx-bad{color:var(--bad);text-decoration:none;background:#FEECEB;border-radius:4px;padding:0 3px}
.krv.bad i{background:#FEECEB;color:var(--bad)}.tx-miss{display:block;color:var(--bad)!important;font-weight:600;margin-top:4px}
.tx-sent{display:flex;align-items:center;gap:14px;margin-top:20px;padding:16px 18px;border-radius:16px;background:var(--ok-bg);border:1px solid #BFE3CC}.tx-sent>svg{width:36px;height:36px;padding:7px;border-radius:50%;background:#fff;color:var(--ok);flex:none}.tx-sent div{flex:1}.tx-sent b{display:block;font-size:15px;color:var(--ink)}.tx-sent small{display:block;font-size:13.5px;color:var(--body);margin-top:2px}.tx-sent .avx{background:#fff}
.tx-sent.m{margin-top:12px;padding:12px}.tx-sent.m b{font-size:14px}.tx-sent.m small{font-size:12.5px}
.kn.warn{background:var(--warn-bg);border-color:#F1D79A}.kn.warn .kn-i{background:#D9A021;color:#fff}
.mb .kr2{grid-template-columns:1fr}.mb .tx-rh,.mb .tx-rr{grid-template-columns:1fr 1fr 1fr;row-gap:6px}.mb .tx-rh span:first-child,.mb .tx-rr>div:first-child{grid-column:1/-1}.mb .tx-rh span:last-child:empty,.mb .tx-rr>.lnk{display:none}
.mb .tx-vr small{white-space:normal}.mb .tx-vr{display:grid;grid-template-columns:22px 60px 1fr;column-gap:10px;row-gap:6px}.mb .tx-vr .mt-ph.sm{width:60px;height:44px;grid-row:span 2}.mb .tx-vr .mt-ph.sm .mt-v{width:50px;height:28px}.mb .tx-vr>i{grid-row:span 2}.mb .tx-vr>.zp,.mb .tx-vr>.mt-d{grid-column:3;justify-self:start}.tx-tg.m .ko-r{left:auto;right:12px;top:12px}.mb .lph{grid-template-columns:repeat(3,1fr)}.mb .tx-et{display:inline-flex;margin:6px 0 0}.mb .kx-h h2{display:flex;flex-wrap:wrap;align-items:center;column-gap:6px}
</style>'''
AVCSS=TR['AVCSS']
open(os.path.join(D,'taddd.html'),'w').write(K['page']('Add transport',[NOTES]+DF,LS['EX']+TRCSS+AVCSS+CSS+TR['CSS']))
html=open(os.path.join(D,'pph3.html')).read()
hd_=html.split('<body>')[0].replace('</head>',TRCSS+AVCSS+CSS+'</head>')
pre=html.split('<body>')[1].split('<div class="fig-frame')[0]
open(os.path.join(D,'taddp.html'),'w').write(hd_+'<body>'+pre+''.join(PDF)+'</body></html>')
print('ok',len(DF),len(PDF))
