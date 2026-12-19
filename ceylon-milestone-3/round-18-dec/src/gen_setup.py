# Business setup (partner joining, before submitting), 11 Dec. Akila asked for this before the next batch.
# Follows the live 5-step flow on app2 (welcome, basic information, business details, documents, payout, review)
# and fixes what we found when we went through it with two test accounts on 9 Dec.
import os
D=os.path.dirname(os.path.abspath(__file__))
K={'__file__':os.path.join(D,'gen_kit.py')};exec(open(os.path.join(D,'gen_kit.py')).read(),K)
g=K.__getitem__
frame,phone,topbar,stepper,field,inp,area,sel,chips,cards,seg,upload,filerow,note,sec,footer,ic,page=[g(x) for x in 'frame phone topbar stepper field inp area sel chips cards seg upload filerow note sec footer ic page'.split()]

NAMES=['Basic information','Business details','Documents','Payout details','Review and submit']
SUBS=['Private','Public','Private','Optional','Final check']
def steps(now,done,err=()):
    st=[]
    for i,(t,s) in enumerate(zip(NAMES,SUBS),1):
        st.append((t,s,'err' if i in err else ('done' if i in done else ('now' if i==now else 'next'))))
    n=len(done);pct=int(n*100/5)
    head=f'<div class="ks-hd"><b>{n} of 5 done</b>About 10 minutes in all. Everything saves as you go.</div><div class="ks-bar"><i style="width:{pct}%"></i></div>'
    return stepper(st,head)

def preview(name='Hill Country Walks',meta='Tour company · Kandy · 5 to 10 years',about='Small-group walks through tea estates, villages and the Knuckles range, led by guides who grew up here. We keep groups to eight, walk at an easy pace and stop for tea in a working line house. Hotel pickup in Kandy and Ella, and every walk ends with breakfast or lunch on an estate veranda, with tea from the hills.',langs=('English','Sinhala','German'),where='Kandy · Ella · Nuwara Eliya',badges=True,typing=False):
    b='<div class="kbd"><span class="g">✓ Registered business</span><span>SLTDA licensed</span></div>' if badges else ''
    cur='<span class="cur"></span>' if typing else ''
    return f'''<div class="kp"><div class="kp-h">What travellers see<span>Updates as you type</span></div><div class="kpc"><img class="cv" src="@img:ella-nine-arch:720" alt=""><img class="av" src="@img:kandy-temple:160" alt=""><div class="bd">
<h3>{name}</h3><div class="mt">{meta}</div><p>{about}{cur}</p><div class="kbd"><span>Speaks {", ".join(langs)}</span><span>{where}</span></div>{b}</div></div>
<div class="kpl">{ic("lock","i s")}Your phone, address, documents and bank details are never shown to travellers.</div></div>'''

def private_panel(lines):
    return f'''<div class="kp"><div class="kp-h">Who sees this</div><div class="kpc"><div class="bd" style="padding-top:20px"><h3 style="display:flex;gap:8px;align-items:center">{ic("lock")}Only you and our team</h3>
<p>Nothing on this step is shown to travellers.</p></div></div><div class="kck"><h4>Why we ask</h4>{"".join(f'<div class="kck-i ok"><i>✓</i><span style="color:var(--body)">{l}</span><em></em></div>' for l in lines)}</div></div>'''

def shell(title,body,saved='Saved just now'):
    return topbar(title,saved)+body

# J5 welcome
J5=topbar('Set up your business','')+f'''<div style="max-width:960px;margin:0 auto;padding:48px 40px 64px">
<div class="kh"><div class="k2">Welcome, Dilani</div><h1>Let's set up your business on Ceylon Nooks</h1><p>Our team checks every partner before they go live. It takes about 10 minutes, everything saves as you go, and you can start drafting your first experience while we review.</p></div>
{sec('How do you operate?','This decides which documents we ask for. You can\'t change it later without our team.',cards([('Individual operator','You run experiences yourself, without a registered company. For independent guides, drivers and freelancers.','You\'ll need: your NIC or passport'),('Business or company','You operate as a registered business, from a small team to a tour company, safari operator or boat charter.','You\'ll need: your business registration (BR) certificate')],on=1))}
{sec('What will you offer?','Choose all that apply.','<div class="ko" style="grid-template-columns:repeat(3,1fr)"><div class="ko-c on"><span class="ko-r" style="border-radius:6px;border:2px solid var(--ink);background:var(--ink);color:#fff;font-size:12px;font-weight:900;display:grid;place-items:center">✓</span><b>Experiences</b><small>Tours, safaris, boat trips, classes and more</small><em style="color:#1F6B3D;font-weight:700">Open now</em></div><div class="ko-c"><span class="ko-r" style="border-radius:6px"></span><b>Stays</b><small>Hotels, villas, guesthouses and homestays</small><em>Coming soon · we\'ll tell you when</em></div><div class="ko-c"><span class="ko-r" style="border-radius:6px"></span><b>Transport</b><small>Vehicle hire, with or without a driver</small><em>Coming soon · we\'ll tell you when</em></div></div>')}
{sec('Have these ready','You can upload photos of documents from your phone.','<div class="krl"><div><b>1 · Your details</b><p class="kf-h">Mobile number and business address</p></div><div><b>2 · Documents</b><p class="kf-h">BR certificate for a business, or your NIC or passport. Individual operators can add a police clearance and a first aid certificate (recommended). Any licences or registrations, and insurance, if you have them.</p></div><div><b>3 · Bank details</b><p class="kf-h">Optional now. Needed before your first payout.</p></div></div>')}
<div class="kft" style="padding-bottom:0"><span class="kft-l" style="text-align:left">Already started? Everything you entered is saved. <span class="lnk">Continue where you left off</span></span><span class="kb pri">Start setup</span></div></div>'''

# J6 step 1
S1=f'''<div class="kh"><div class="k2">Step 1 of 5 · Private</div><h1>Basic information</h1><p>Used for your account and to reach you about bookings. Travellers never see this.</p></div>
{sec('About you','The person we contact about this account.',
'<div class="kr2" style="margin-top:0">'+field('First name',inp('Dilani'))+field('Last name',inp('Fernando'))+'</div>'+
'<div class="kr2">'+field('Your role',sel('Owner'),'So we know who we\'re talking to.')+field('Mobile number','<div class="ki" style="justify-content:flex-start"><b style="font-weight:700">+94</b><span style="color:var(--line)">|</span>77 123 4567</div>','For account security and urgent booking issues only. Travellers message you in Ceylon Nooks.')+'</div>'+
field('Email',inp('dilani@hillcountrywalks.lk <span class="kfr-s" style="margin-left:auto">✓ Verified</span>',cls='ro')))}
{sec('Business address','Where your business is based. Used for invoices and bank payouts.',
'<div class="kr3" style="margin-top:0">'+field('District',sel('Kandy'),'Central Province')+field('City or town',sel('Kandy'),'Towns in Kandy district. Not listed? Type it.')+field('Postal code',inp('20000'),'Filled in from the town. You can change it.')+'</div>'+field('Street address',inp('42 Peradeniya Road')))}
{footer(back=False,left='All done on this step',cta='Continue to business details')}'''
J6=shell('Set up your business','<div class="kw">'+steps(1,())+'<div>'+S1+'</div>'+private_panel(['Your mobile is for urgent booking issues and account security','Your address goes on your monthly statement and invoices','Your postal code is needed for bank payouts'])+'</div>')

# J7 step 2 (public)
S2=f'''<div class="kh"><div class="k2">Step 2 of 5 · Public</div><h1>Business details</h1><p>This is your public profile. Watch the preview on the right as you type.</p></div>
{sec('Your public profile','',
field('Business name',inp('Hill Country Walks'),'As travellers should see it. Your registered name goes in documents.',cnt='18 / 60')+
'<div class="kr2">'+field('Logo or your photo',filerow('logo-hcw.png','PNG · 240 KB'))+field('Cover photo',filerow('knuckles-ridge.jpg','JPG · 2.1 MB · 2400 × 1350'),'Wide and bright. At least 1600 pixels across.')+'</div>'+
field('About your business',area('Small-group walks through tea estates, villages and the Knuckles range, led by guides who grew up here. We keep groups to eight, walk at an easy pace and stop for tea in a working line house. Hotel pickup in Kandy and Ella, and every walk ends with breakfast or lunch on an estate veranda, with tea from the hills.',h=120,cls='fo'),'At least 300 characters. 300 to 800 works best. Who you are, what you specialise in, why travellers should book you. Each experience has its own description.',cnt='<b style="color:#1F6B3D">314</b> / 300 minimum ✓'))}
{sec('Where and how you host','Travellers filter on these.',
field('Languages you host in',chips(['English','Sinhala','Tamil','German','French','Chinese','Russian','Hindi','Japanese','Italian','Spanish'],on=('English','Sinhala','German'))[:-6]+'<span class="koth">+ Other</span></div>','One of the strongest booking signals. Only choose languages your guides speak well. Not listed? Use Other.')+
field('Where you operate',chips(['All island','Colombo','Negombo','Sigiriya','Anuradhapura','Kandy','Nuwara Eliya','Ella','Yala','Mirissa','Galle','Trincomalee','Arugam Bay','Jaffna'],on=('Kandy','Nuwara Eliya','Ella'))[:-6]+'<span class="on">✓ Haputale <i class="kx-x">×</i></span><span class="koth">+ Other</span></div><div class="ki koin" style="margin-top:8px">Type a town or area<span class="ph" style="margin-left:auto">Add</span></div>','"Haputale" was added by you. Our team checks new places before travellers can filter on them.')+
'<div class="kr2">'+field('When did you start?','<div class="kr2" style="margin:0;gap:8px">'+sel('March')+sel('2017')+'</div>','Shown as "5 to 10 years".')+field('Team size',sel('2 to 5 people'),opt='Optional')+'</div>')}
{sec('Online presence','Only our team sees these. We use them to check your business and may feature you in campaigns. They are never shown on your profile.',
'<div class="kr2" style="margin-top:0">'+field('Website',inp('hillcountrywalks.lk'))+field('Facebook',inp('',ph='facebook.com/your-page'))+'</div>'+
'<div class="kr2">'+field('Instagram',inp('@hillcountrywalks'))+field('TripAdvisor',inp('',ph='Link to your TripAdvisor page'))+'</div>'+
field('Other',inp('',ph='Any other page about your business'))+'<p class="kpl" style="margin-top:12px">'+ic("lock","i s")+'Not shown to travellers.</p>',tag='Optional')}
{footer(left='All done on this step',cta='Continue to documents')}'''
J7=shell('Set up your business','<div class="kw">'+steps(2,(1,))+'<div>'+S2+'</div>'+preview(about='Small-group walks through tea estates, villages and the Knuckles range, led by guides who grew up here. We keep groups to eight, walk at an easy pace and stop for tea in a working line house. Hotel pickup in Kandy and Ella, and every walk ends with breakfast or lunch on an estate veranda, with tea from the hills.',badges=False,typing=True)+'</div>')

# J8 step 3 company
S3=f'''<div class="kh"><div class="k2">Step 3 of 5 · Private</div><h1>Business documents</h1><p>So we can check your business is real. Only our team sees these.</p></div>
{sec('Business registration','Required for companies.',
'<div class="kr2" style="margin-top:0">'+field('Registered business name',inp('Hill Country Walks (Pvt) Ltd'),'Exactly as on your BR certificate.')+field('BR number',inp('PV 00241517'))+'</div>'+
field('BR certificate',filerow('BR-certificate.pdf','PDF · 1 page · 860 KB')),tag='Required')}
{sec('SLTDA registration','Sri Lanka Tourism Development Authority.',
field('Are you registered with the SLTDA?',seg(['Yes','Not yet'],on=0))+
'<div class="kr2">'+field('SLTDA registration number',inp('SLTDA/TA/2019/0418'))+field('Expiry date',inp('31 Mar 2027'),'We\'ll remind you 30, 14 and 3 days before.')+'</div>'+
field('SLTDA licence',filerow('SLTDA-licence-2026.jpg','JPG · 1.4 MB'))+
note('<b>Choosing "Not yet" is fine.</b> You can still join. Some experience types need SLTDA registration, and we\'ll tell you if yours does when you add it.'))}
{sec('Tax','',
field('Are you registered for VAT in Sri Lanka?',seg(['Yes','No'],on=1),'If you register later, update it in Account. VAT is then added to your prices for travellers.')+
field('Taxpayer Identification Number (TIN)',inp('104 552 318'),'Needed for companies. It\'s free to get online from the Inland Revenue Department.'),tag='Required')}
{sec('Insurance','Recommended. Shown to travellers as a badge.',
field('Public liability or agency travel insurance',upload('Upload your policy','PDF or photo, up to 20 MB'),'Add the expiry date after uploading and we\'ll remind you before it runs out.',opt='Recommended'),tag='Optional')}
{footer(left='All required documents added',cta='Continue to payout details')}'''
J8=shell('Set up your business','<div class="kw">'+steps(3,(1,2))+'<div>'+S3+'</div>'+preview()+'</div>')

# J9 step 3 individual
S3i=f'''<div class="kh"><div class="k2">Step 3 of 5 · Private</div><h1>Your ID</h1><p>So we can check you are who you say you are. Only our team sees these.</p></div>
{sec('Your legal name','',
'<div class="kr2" style="margin-top:0">'+field('Full name on your ID',inp('Kasun Bandara Jayasuriya'),'Exactly as printed, including middle names. It can be different from the name travellers see.')+field('Date of birth',inp('14 Jun 1991'))+'</div>')}
{sec('Your ID document','',
field('Which ID?',seg(['NIC','Passport'],on=0))+
field('NIC number',inp('199116504312'),'12 digits, or 9 digits and a V on older cards.')+
'<div class="kr2">'+field('Front of your NIC',filerow('nic-front.jpg','JPG · 1.1 MB'))+field('Back of your NIC',filerow('nic-back.jpg','JPG · 0.9 MB','bad'),err='We can\'t read the number. Retake it in good light, flat, with all four corners showing.')+'</div>',tag='Required')}
{sec('Police clearance and first aid','Optional, but travellers trust profiles that have them. Each one adds a badge to your profile.',
'<div class="kr2" style="margin-top:0">'+field('Police clearance certificate',filerow('police-clearance.pdf','PDF · 1 page · 420 KB'),'Issued by the Sri Lanka Police.')+field('First aid certificate',upload('Upload your certificate','PDF or photo, up to 20 MB'),'From a recognised first aid course.')+'</div>',tag='Recommended')}
{sec('Licences and registrations','We ask for the ones that match what you offer. You picked Experiences, so this is about guiding.',
field('Are you an SLTDA licensed guide?',seg(['Yes','Not yet'],on=1),'National or area guide. Licensed guides get a badge on their profile.')+note('<b>That\'s fine.</b> You can still join. Some experience types need a licensed guide, and we\'ll tell you if yours does when you add it.')+
'<div class="klic"><b>When you add other types</b><div><span>Transport</span><small>Your driving licence and tourist vehicle registration. We ask when you add your first vehicle.</small></div><div><span>Stays</span><small>SLTDA registration for your property. We ask when you add your first stay.</small></div></div>',tag='Optional')}
{footer(left='<b>1 thing left:</b> a readable photo of the back of your NIC',cta='Continue to payout details')}'''
PVi=preview(name='Kasun Jayasuriya',meta='Independent guide · Kandy · 3 to 5 years',about='I grew up in the hills above Kandy and have guided walkers through the tea country for five years. Small groups, slow pace, lots of tea.',langs=('English','Sinhala'),where='Kandy · Hatton',badges=False)
J9=shell('Set up your business','<div class="kw">'+steps(3,(1,2),err=(3,))+'<div>'+S3i+'</div>'+PVi+'</div>')

# J10 step 4 payout
S4=f'''<div class="kh"><div class="k2">Step 4 of 5 · Optional</div><h1>Payout details</h1><p>Where we send your earnings. You can add this later, but your first payout waits until you do.</p></div>
{sec('Bank account','Payouts are always in Sri Lankan rupees (LKR), sent by SLIPS.',
'<div class="kr2" style="margin-top:0">'+field('Bank',sel('Commercial Bank'))+field('Branch',sel('Kandy City'),opt='Optional',hint='Helps our team trace a payout.')+'</div>'+
field('Account holder name',inp('Hill Country Walks (Pvt) Ltd'),'Must match the name on your BR certificate. A different name is the most common reason payouts fail.')+
'<div class="kr2">'+field('Account number',inp('8001 2345 6789'))+field('Confirm account number',inp('8001 2345 6789 <span class="kfr-s" style="margin-left:auto">✓ Matches</span>'))+'</div>'+
field('SWIFT code',inp('CCEYLKLX',cls='ro'),'Filled in from your bank. Change it only if your bank tells you to.')+
field('Bank passbook or statement',upload('Upload a photo of the first page','Speeds up our check. JPG, PNG or PDF.'),opt='Optional')+
note('<b>How you get paid.</b> Travellers pay in their own currency. We convert to LKR when we pay you, after the experience has taken place. Each payout comes with a statement showing our commission and any VAT.','blue'))}
<div class="kft"><span class="kb">Back</span><span class="kft-l">All done on this step</span><span class="kb ghost">Add later</span><span class="kb pri">Continue to review</span></div>'''
J10=shell('Set up your business','<div class="kw">'+steps(4,(1,2,3))+'<div>'+S4+'</div>'+private_panel(['We only send money to an account in your business\'s name','Adding it now means your first payout isn\'t delayed','You can change it later in Money, with a check by our team'])+'</div>')

# J11 review and submit
def rv(t,s,cls=''):
    return f'<div class="krv {cls}"><i>{"✓" if cls!="opt" else "–"}</i><div><b>{t}</b><small>{s}</small></div><span class="lnk">Edit</span></div>'
S5=f'''<div class="kh"><div class="k2">Step 5 of 5 · Final check</div><h1>Review and submit</h1><p>Check everything once, then send it to our team.</p></div>
<div class="kx">{rv('Basic information','Dilani Fernando · Owner · +94 77 123 4567 · dilani@hillcountrywalks.lk · 42 Peradeniya Road, Kandy 20000')}
{rv('Business details','Hill Country Walks · logo and cover photo · 314-character introduction · English, Sinhala, German · Kandy, Nuwara Eliya, Ella · since 2017')}
{rv('Documents','BR PV 00241517 (certificate added) · TIN 104 552 318 · SLTDA SLTDA/TA/2019/0418, expires 31 Mar 2027 · Not VAT registered')}
{rv('Insurance','Not added. Recommended: it shows as a badge on your profile.','opt')}
{rv('Payout details','Commercial Bank · Hill Country Walks (Pvt) Ltd · account ending 6789')}</div>
<div class="kx"><div class="kx-h" style="margin-bottom:12px"><h2>What happens next</h2></div>
<div class="kck-i ok" style="grid-template-columns:20px 1fr"><i>1</i><span style="color:var(--body)"><b style="color:var(--ink)">Our team checks your profile by Mon 15 Dec.</b> We email you either way.</span></div>
<div class="kck-i ok" style="grid-template-columns:20px 1fr"><i>2</i><span style="color:var(--body)"><b style="color:var(--ink)">Meanwhile, draft your first experience.</b> It stays private until you're approved.</span></div>
<div class="kck-i ok" style="grid-template-columns:20px 1fr"><i>3</i><span style="color:var(--body)"><b style="color:var(--ink)">Once approved, publish it.</b> Our team checks each new experience before it goes live.</span></div></div>
<div class="kcb on"><i>✓</i><span>I confirm these details are accurate and I agree to the <span class="lnk">Partner Terms</span>, including the <span class="lnk">commission</span> and the <span class="lnk">standard cancellation policy</span>.</span></div>
{footer(left='',cta='Submit for review')}'''
J11=shell('Set up your business','<div class="kw">'+steps(5,(1,2,3,4))+'<div>'+S5+'</div>'+preview()+'</div>')

# J12 step 2, tried to continue with things missing
S2e=f'''<div class="kh"><div class="k2">Step 2 of 5 · Public</div><h1>Business details</h1><p>This is your public profile. Watch the preview on the right as you type.</p></div>
<div class="kerr"><b>{ic("alert")}2 things to finish before you continue</b><ul><li><span>Cover photo</span>: add one wide photo</li><li><span>About your business</span>: 188 more characters (at least 300)</li></ul><p class="kf-h" style="margin-left:28px">Or <span class="lnk">save and finish later</span>. Nothing you entered is lost.</p></div>
{sec('Your public profile','',
field('Business name',inp('Hill Country Walks'),cnt='18 / 60')+
'<div class="kr2">'+field('Logo or your photo',filerow('logo-hcw.png','PNG · 240 KB'))+field('Cover photo',upload('Add a cover photo','Wide and bright, at least 1600 pixels across'),err='Add a cover photo')+'</div>'+
field('About your business',area('Small-group walks through tea estates, villages and the Knuckles range.',h=120),'At least 300 characters. 300 to 800 works best.',err='Write at least 300 characters. 188 to go.',cnt='112 / 300 minimum'))}
{footer(left='<b>2 left:</b> cover photo, about your business',cta='Continue to documents')}'''
J12=shell('Set up your business','<div class="kw">'+steps(2,(1,))+'<div>'+S2e+'</div>'+preview(about='Small-group walks through tea estates, villages and the Knuckles range.',badges=False)+'</div>')

# phones
def mtop(t):return f'<div class="mt3"><!--LOGO--><span class="sp"></span><span class="sv">✓ Saved</span><span class="kb sm">Finish later</span></div>'
def mstep(n,t,done):
    return f'<div class="mst"><b>Step {n} of 5 · {t}</b><small>{done} of 5 done</small><div class="ks-bar"><i style="width:{done*20}%"></i></div></div>'
P1=mtop('')+mstep(2,'Business details',1)+f'''<div class="mb"><div class="mpv">{ic("user","i s")}See what travellers see<span>Preview</span></div>
{sec('Your public profile','This is what travellers see.',
field('Business name',inp('Hill Country Walks'),cnt='18 / 60')+field('Logo or your photo',filerow('logo-hcw.png','PNG · 240 KB'))+field('Cover photo',upload('Add a cover photo','Wide, at least 1600 px'))+
field('About your business',area('Small-group walks through tea estates, villages and the Knuckles range, led by guides who grew up here.',h=120),cnt='128 / 300 min'))}
{sec('Where and how you host','',field('Languages',chips(['English','Sinhala','Tamil','German','French','More'],on=('English','Sinhala','German'))[:-6]+'<span class="koth">+ Other</span></div>')+field('Where you operate',chips(['All island','Kandy','Ella','Nuwara Eliya','Galle','More'],on=('Kandy','Ella','Nuwara Eliya'))[:-6]+'<span class="koth">+ Other</span></div>'))}</div>
<div class="mfb"><span class="kb">Back</span><span class="kb pri">Continue</span></div>'''
P2=mtop('')+mstep(3,'Documents',2)+f'''<div class="mb">
{sec('Business registration','Required for companies.',field('Registered business name',inp('Hill Country Walks (Pvt) Ltd'))+field('BR number',inp('PV 00241517'))+field('BR certificate',filerow('BR-certificate.pdf','PDF · 860 KB'))+'<div class="kr2" style="grid-template-columns:1fr 1fr">'+'<span class="kb sm">'+ic('plus','i s')+'Take photo</span><span class="kb sm">Choose file</span></div>',tag='Required')}
{sec('SLTDA registration','',field('Registered with the SLTDA?',seg(['Yes','Not yet'],on=1))+note('<b>That\'s fine.</b> Some experience types need it, and we\'ll tell you if yours does.'))}
{sec('Tax','',field('Registered for VAT?',seg(['Yes','No'],on=1))+field('TIN',inp('',ph='9 digits'),'Needed for companies. Free from the Inland Revenue Department.'),tag='Required')}</div>
<div class="mfb"><span class="kb">Back</span><span class="kb pri">Continue</span></div>'''

# notes
J5N='''<div class="fig-frame doc" id="s0" data-name="J5 · Notes · business setup, before submitting" style="width:1440px;background:#fff"><div class="kdoc">
<div class="k">Partner joining · business setup</div><h1>Business setup: from sign-up to "Submit for review"</h1>
<p class="lede">These screens follow the live 5-step flow on app2, so the fields and order stay the same for development. We went through it with an individual and a company test account on 9 Dec. The changes fix what got in the way, and the last step hands over to J1 (under review).</p>
<div class="cols"><div><h2>Screens</h2><ul>
<li><b>J6 Welcome</b>: individual or company, what you'll offer, and what to have ready.</li>
<li><b>J7 Basic information</b> (private), with a "who sees this" panel.</li>
<li><b>J8 Business details</b> (public), with a live profile preview.</li>
<li><b>J9 Documents, company</b>: BR, SLTDA (Yes or Not yet), VAT and TIN, insurance.</li>
<li><b>J10 ID, individual</b>: name as on the ID, NIC or passport, a photo that can't be read.</li>
<li><b>J11 Payout details</b> (optional), <b>J12 Review and submit</b>.</li>
<li><b>J13 What's missing</b>: the state after pressing Continue with gaps.</li>
<li><b>J14, J15 Phone</b>: business details and documents.</li></ul></div>
<div><h2>What changes from the live flow</h2><ul>
<li><b>Progress counts steps done</b> ("3 of 5 done"). Live shows 75% on the last step even when everything is filled in.</li>
<li><b>"Not yet" for SLTDA works.</b> Live returns "Could not save profile" because <i>sltda_registration_number</i> can't be empty in <i>tour_agency_profiles</i>. Needs a backend fix.</li>
<li><b>Limits shown before, not after</b>: "164 of 150 minimum ✓" while typing, instead of red errors after pressing Continue.</li>
<li><b>One summary of what's missing</b> at the top, with links to each field, and "save and finish later".</li>
<li><b>SWIFT filled in from the bank</b>; the account number is typed twice; the account name must match the BR or ID.</li>
<li><b>Expiry dates</b> for SLTDA and insurance, with reminders.</li>
<li><b>"Saved just now"</b> in the header instead of a separate save button.</li></ul></div>
<div><h2>Questions for Akila</h2><ul>
<li><b>Payout days.</b> Live onboarding says Monday and Thursday; the admin payouts page says Tuesday and Friday. The design says "after the experience" until this is settled.</li>
<li><b>Role and team size</b> (step 1 and 2) are new and optional. Keep or drop?</li>
<li><b>Date of birth</b> for individuals: useful for ID checks. Do you collect it?</li>
<li><b>Decision date.</b> "By Mon 15 Dec" assumes 2 business days. Is that the target?</li></ul></div></div></div></div>'''

F=[J5N,
frame('s1','J6 · Business setup · welcome · how you operate · desktop',J5),
frame('s2','J7 · Business setup · step 1 basic information · private · desktop',J6),
frame('s3','J8 · Business setup · step 2 business details · public, live preview · desktop',J7),
frame('s4','J9 · Business setup · step 3 documents · company · BR, SLTDA, VAT, insurance · desktop',J8),
frame('s5','J10 · Business setup · step 3 ID · individual · photo can\'t be read · desktop',J9),
frame('s6','J11 · Business setup · step 4 payout details · optional · desktop',J10),
frame('s7','J12 · Business setup · step 5 review and submit · desktop',J11),
frame('s8','J13 · Business setup · what\'s missing after Continue · desktop',J12),
phone('s9','J14 · Business setup · step 2 business details · phone',P1),
phone('s10','J15 · Business setup · step 3 documents · phone',P2)]
EX='<style>.cur{display:inline-block;width:2px;height:16px;background:#D4431A;vertical-align:-3px;margin-left:2px}</style>'
open(os.path.join(D,'setup.html'),'w').write(page('Business setup',F,EX));print('ok')
