# Partner phones, batch 1 (13 Dec): P2-P5 screens that only had a desktop or panel version.
# Same partner phone shell as P4.4: logo and notifications on top, bottom bar Today/Bookings/Refunds/Messages/More.
import os
D=os.path.dirname(os.path.abspath(__file__))
P={'__file__':os.path.join(D,'gen_aph.py')};src=open(os.path.join(D,'gen_aph.py')).read();exec(src.split('# ---- A1.1')[0],P)
CSSX=src.split("CSSX='''")[1].split("'''")[0]
K=P['K'];A=K['A']
field,inp,area,sel,chips,cards,seg,upload,filerow,note,ic,phone=[K[x] for x in 'field inp area sel chips cards seg upload filerow note ic phone'.split()]
T,dd,card,kv,pp,stats,h2,bar,B,money,back=[P[x] for x in 'T dd card kv pill stats h2 bar B money back'.split()]
HDR='<div class="ph2"><!--LOGO--><span class="sp4"></span><span class="ib">'+ic('bell')+'<em></em></span></div>'
def TB(on):return A['tb'](on)
def scr(body,on=None,foot=''):return HDR+f'<div class="pb">{body}</div>'+(foot if foot else (TB(on) if on else ''))
def task(body,foot=''):return f'<div class="ph3">{ic("lft","i")}<span class="sp4"></span><span class="ib">{ic("help","i s")}</span></div><div class="pb">{body}</div>'+foot
F=[]
def add(fid,name,body):F.append(phone(fid,name+' · phone',body))
def segs(items,on):return '<div class="opts2" style="margin-top:12px">'+''.join(f'<span class="{"on" if a==on else ""}">{a}</span>' for a in items)+'</div>'
def steps(items):return '<div class="tlm">'+''.join(f'<div class="{c}"><i>{"✓" if c=="done" else (n if c!="now" else "")}</i><span><b>{t}</b><br><small>{s}</small></span></div>' for n,(t,s,c) in enumerate(items,1))+'</div>'

# P2.2 decline, as a sheet over the bookings list
P22=scr(T('Bookings')+card('<div class="r1"><div><b>Laura Chen</b><small>Kandy temple and tea country · Fri 2 Oct, 6:30 PM</small></div>'+pp('New request','s-wait')+'</div>'),'Bookings')+f'''<div class="dim"></div><div class="sheet"><span class="grab"></span><div class="sh3"><b>Decline Laura's request?</b></div>
<p class="xn" style="margin-top:-8px">Kandy temple and tea country · Fri 2 Oct, 6:30 PM · 1 adult</p>
{note('Declining within 24 hours doesn\'t affect your ranking. Laura hasn\'t been charged, so she just gets a message and can pick another date.','blue')}
<div class="kf" style="margin-top:0"><div class="kf-l"><label>Why can't you take it?</label></div>{cards([('We\'re fully booked that day',''),('No guide available',''),('Weather or a closure that day',''),('Something else','')],on=0,cols=1)}</div>
<div class="kf" style="margin-top:0"><div class="kf-l"><label>Suggest another date</label><em class="kf-o">Optional</em></div><div class="opts2"><span class="on">Sat 3 Oct · 6:30 PM · 4 spots</span><span>Sun 4 Oct · 6:30 PM · 6 spots</span></div></div>
<div class="sbf"><span class="btn3">Back</span><span class="btn3 pri">Decline and suggest Sat 3 Oct</span></div></div>'''
add('a1','P2.2 · Booking request · decline with a reason · sheet',P22)

# P2.4 empty
add('a2','P2.4 · Bookings · no bookings yet',scr(T('Bookings','Booking requests and confirmed trips will appear here.')+f'<div class="emp">{ic("cal")}<b>No bookings yet</b><p>Your listing Sigiriya sunrise climb is live. Travellers usually book within the first two weeks. You\'ll get an email and a notification for each request, and you have 24 hours to accept.</p><span class="kb pri" style="width:100%">View your listing</span><span class="kb" style="width:100%">Turn on notifications</span></div>','Bookings'))

# P2.9 contact before / inside 24 h
P29=task(T('Emma Walsh · Sat 26 Sep','Sigiriya sunrise climb · CNE71232877')+h2('Contact','More than 24 hours before the trip')+card('<div class="r1"><div><b>Emma Walsh</b><small>From Ireland · speaks English</small></div></div><p class="xn" style="margin-top:0">Phone number shows Fri 25 Sep, 5:30 AM, 24 hours before the trip.</p>'+B('Message Emma','blk'))+\
h2('Contact','Inside 24 hours')+card('<div class="r1"><div><b>Emma Walsh</b><small>From Ireland · speaks English</small></div></div><div class="xr"><div><b>+353 87 123 4521</b><small>For the day of the trip</small></div></div>'+'<div class="xbtns two">'+B('Call')+B('Message Emma','blk')+'</div>'))
add('a3','P2.9 · Booking details · contact before and inside 24 hours',P29)

# P2.10 referral booking
P210=task(T('Emma Walsh · Sat 26 Sep','Sigiriya sunrise climb · booking CNE71232877 · booked Mon 7 Sep 2026, 9:14 AM')+'<div class="xtags" style="margin-top:12px">'+pp('Confirmed','s-ok')+pp('Paid in full','s-ok')+pp('Referral','s-wait')+pp('Unanswered message','s-warn')+'</div>'+\
note('<b>You earned an extra LKR 6,326.25 from your referral code.</b> Without it, you would have received LKR 90,426.21.','ok')+\
card('<small class="xhs" style="margin:0">You\'ll receive</small><b style="font-family:var(--h);font-size:28px;line-height:1.2">LKR 96,752.46</b><p class="xn" style="margin-top:0">US$321.17 · €274.51 · expected payout Tue 29 Sep 2026</p>')+\
note('<b>Pickup change asked, 3 hours ago:</b> “Could you pick us up from Amaya Lake hotel in Dambulla instead?” Reply in Messages, then update the pickup here.','warn')+\
h2('Trip')+card(kv([('When','Sat 26 Sep 2026 · starts 5:30 AM'),('Pickup','4:45 AM · Sigiriya Village Hotel'),('Guests','2 adults · Emma (lead), James'),('Guide','Nuwan Perera · English'),('Vehicle','Van, CAB-4521 · 7 seats')])+'<p class="xq">“James is vegetarian. We\'d love a photo stop at the Lion\'s Paw on the way down.”</p>')+\
h2('How we convert your payout')+card('<p class="xn" style="margin:0">Emma paid in EUR, so it converts straight from EUR to LKR, not through USD. The LKR amount is an estimate until the payout is released, then it\'s final.</p>')+\
h2('Cancellation policy: Moderate')+card(kv([('Full refund','until Sat 19 Sep, 5:30 AM'),('50% back','until Wed 23 Sep, 5:30 AM'),('No refund','after that')])+'<p class="xn">If Emma cancels now she gets 50% of your price back. It happens on its own.</p>')+\
'<div class="xbtns">'+B('Guest sheet')+B('Offer Emma another date')+B('Change pickup, guide or vehicle')+'</div><p class="xn" style="text-align:center">Can\'t run this booking? <span class="lnk">Cancel booking</span></p>',bar([B('Message Emma','pri')]))
add('a4','P2.10 · Booking details · referral booking',P210)

# P2.11 add-ons
P211=task(T('What Emma booked','Add-ons show as their own lines. Your earnings count every line.')+card(money([('Sigiriya sunrise climb, 2 adults','LKR 84,350.00'),('Breakfast box × 2 · add-on','LKR 6,000.00'),('Return transfer to Dambulla · add-on','LKR 9,000.00'),('Your price, all lines','LKR 99,350.00','tot')])+'<p class="xn">Emma paid €281.88 for these lines.</p>')+\
h2('What you receive')+card(money([('Your price','99,350.00'),('VAT, you pay this to the IRD','+17,883.00'),('Commission','−9,935.00'),('VAT handling fee','−790.43'),('You receive, estimate','LKR 106,507.57','tot g')])+'<p class="xn">€302.18. Lines that don\'t apply to this booking, such as a referral share, are hidden for partners.</p>'))
add('a5','P2.11 · Booking details · with add-ons',P211)

# P3.1 get help
def opt(t,s,b):return card(f'<b class="hw2" style="color:var(--ink);font-weight:700;font-size:15px">{t}</b><p class="xn" style="margin-top:0">{s}</p>{B(b)}','tight')
P31=task(T('What\'s the problem?','Emma Walsh, Sat 26 Sep · Sigiriya sunrise climb')+note('<b>Most problems can be fixed without cancelling.</b> Emma booked months ahead and is counting on this trip. Cancelling is the last option and our team checks every one.','blue')+'<div class="cards" style="margin-top:12px">'+\
opt('Move Emma to another date','Offer up to 3 dates. Emma picks one, or says no and our team helps. Nobody pays a fee.','Offer dates')+opt('Change the guide or vehicle','Swap who runs it. Emma is told automatically if her guide changes.','Change')+opt('Talk to Emma','Sort out the time, pickup or anything else directly.','Message')+\
opt('Bad weather on the day','Cancel the whole day for every booking at once. Everyone gets a full refund and it doesn\'t count against you.','Cancel a day')+opt('Ask our partner team','We can find another partner to run it, or help you decide. Phone or WhatsApp, 7 AM to 10 PM.','Contact us')+'</div>'+\
'<p class="xn" style="text-align:center;margin-top:16px">None of these work and you can\'t run this booking at all?<br><span class="lnk">Cancel this booking</span></p>')
add('a6','P3.1 · Get help with a booking · alternatives first',P31)

# P3.3 call us
P33=task(T('Call us to cancel this booking','Daniel\'s trip is tomorrow, so it can\'t be cancelled online.')+card('<p class="xn" style="margin:0">Daniel\'s trip starts in 30 hours. Bookings that start within 48 hours can only be cancelled by our partner team, so we can try to find someone else to run it first.</p>')+\
card(kv([('Partner team, phone','+94 11 234 5678'),('WhatsApp','+94 77 123 4567'),('Open','7 AM to 10 PM')]))+'<p class="xn">Bad weather? <span class="lnk">Cancel the whole day instead.</span> It works up to the start time.</p>',bar([B('Back'),B('Call the partner team','pri')]))
add('a7','P3.3 · Cancel a booking · trip within 48 h, call us',P33)

# P3.4 sent
P34=task(T('With our team','We\'ll check this within 2 hours')+card('<p class="xn" style="margin:0">Emma\'s booking is still on until we confirm. We may call you on +94 77 555 0142 to try another option first.</p>')+\
card(steps([('You asked to cancel','Tue 22 Sep, 10:42 AM. Reason: vehicle being repaired.','done'),('Our team checks','By 12:42 PM today. We look for another vehicle or partner first.','now'),('Emma is told and refunded','Only if we confirm the cancellation. You\'ll get WhatsApp and email.','next')])),bar([B('Withdraw my request'),B('Back to bookings','pri')]))
add('a8','P3.4 · Cancel a booking · sent',P34)

# P3.5 cancel a day
days=[('Wed','23','2'),('Thu','24','0'),('Fri','25','1'),('Sat','26','3'),('Sun','27','1'),('Mon','28','2'),('Tue','29','0')]
P35=task(T('Cancel all trips on Saturday 26 September?','3 trips, 7 travellers. Heavy rain is forecast for Sigiriya and the east coast.')+'<div class="dstrip">'+''.join(f'<div class="{"on" if d=="26" else ""}"><small>{w}</small><b>{d}</b><span>{n}</span></div>' for w,d,n in days)+'</div>'+\
''.join(card(f'<div class="r1"><div><b>{t}</b><small>{w}</small></div><div class="am"><b>{a}</b><small>you receive</small></div></div><div class="r4"><span>Pickup {p}</span><span>{n}</span></div>','tight') for t,w,a,p,n in [('Sigiriya sunrise climb','Emma Walsh and 1 more · Lucas Martin and 1 more','USD 600.34','4:30','4 travellers'),('Pigeon Island snorkelling','Hiro Sato and 1 more','USD 192.97','7:00','2 travellers'),('Pidurangala sunset hike','Mei Tanaka','USD 53.60','3:15','1 traveller')])+\
note('They all get everything back, with no fee, and we tell each of them for you with other dates to choose from.','blue')+card(money([('Travellers get back','USD 1,011.20'),('Your payout for these bookings','USD 846.91 → 0.00','tot')]))+\
card(field('Why can\'t the trips run?',cards([('Weather or sea',''),('Road closed',''),('Something else','')],on=0,cols=1))+field('Evidence',inp('meteo.gov.lk/warning-26-sep'),opt='Optional')+'<div class="kcb on" style="margin-top:16px"><i>✓</i><span>Stop new bookings for Sat 26 Sep. Open it again any time from Listings.</span></div>'),bar([B('Keep the trips'),B('Cancel 3 and refund','pri')]))
add('a9','P3.5 · Cancel a whole day (weather)',P35)

# P4.2 in progress
def rp(n,li,amt,sub,st,t):return card(f'<div class="r1"><div><b>{n}</b><small>{li}</small></div><div class="am"><b>{amt}</b><small>{sub}</small></div></div><div class="r2">{pp(st,"s-wait")}<small class="hw2">{t}</small></div><span class="lnk xs2">View or add a note</span>')
P42=scr(T('Refunds','3 requests are waiting on someone else. Nothing to do here unless you want to add a note.')+segs(['Needs reply 2','In progress 3','Closed 6'],'In progress 3')+'<div class="cards" style="margin-top:12px">'+\
rp('Hannah Becker','Sigiriya sunrise climb · Sun 4 Oct · 2 adults','LKR 90,426','≈ US$300.17','Waiting for the traveller','You offered Wed 7 Oct. Hannah has until 9:00 AM tomorrow. If she says no, it goes to our team.')+\
rp('Tom Reid','Kandy temple and tea country · Fri 25 Sep · 1 adult','LKR 22,606','≈ US$75.04 if approved','With our team','You agreed to 50% of your price. We aim to decide by Wed 23 Sep.')+\
rp('Mei Tanaka','Pidurangala sunset hike · Thu 24 Sep · 3 adults','LKR 48,441','≈ US$160.80, until we decide','With our team','Your reply window closed on Mon 21 Sep. We aim to decide by Thu 24 Sep.')+'</div>','Refunds')
add('b1','P4.2 · Refunds · in progress',P42)
add('b2','P4.6 · Refunds · no requests',scr(T('Refunds','When a traveller asks for money back, you\'ll reply here first.')+segs(['Needs reply 0','In progress 0','Closed 6'],'Needs reply 0')+f'<div class="emp">{ic("back")}<b>No refund requests</b><p>Nothing to reply to. Closed requests stay in History, with the refund amount taken from each payout.</p><span class="kb" style="width:100%">See history</span></div>','Refunds'))

# P5 reply screens
CLK='<div class="clk"><small>Reply within</small><b>{t}</b><span>By 8:05 PM today, Tue 22 Sep</span></div>'
REPL=[('Offer another date','Keep the booking and move it. Nobody pays a fee.'),('Agree a refund','Choose how much goes back to Daniel.'),('Keep my policy','No refund. Tell our team why.'),('It was on our side','Daniel gets everything back, with no fee.')]
HEAD5=T('Daniel\'s refund request','Pidurangala sunset hike · Wed 23 Sep · 2 adults')
P51=task(HEAD5+CLK.format(t='9 h 45 m')+card('<b class="hw2" style="color:var(--ink);font-weight:700;font-size:15px">Talk to Daniel first</b><p class="xn" style="margin-top:0">Agree a new date or an amount in Messages, then choose your reply below. It saves going back and forth.</p>'+B('Message Daniel','blk'))+h2('Your reply')+cards(REPL,on=-1,cols=1)+'<p class="xn">Whatever you and Daniel agree, our team confirms it before any money moves.</p>')
add('c1','P5.1 · Reply · talk to the traveller first',P51)
P54=task(HEAD5+CLK.format(t='7 h 51 m')+h2('Your reply')+cards(REPL,on=2,cols=1)+card(field('Why do you want to keep your policy?',area('',ph='Tell our team why in a sentence or two, then send.',h=96),err='Add a reason so our team can decide')+money([('Your payout stays','USD 107.20','tot')]))+'<p class="xn">Our team reads your reason before deciding.</p>',bar([B('Send to our team','pri dis')]))
add('c2','P5.4 · Reply · keep my policy, reason missing',P54)
P55=task(HEAD5+CLK.format(t='7 h 50 m')+h2('Your reply')+cards(REPL,on=3,cols=1)+card(money([('Daniel gets back','USD 128.00'),('Processing fee','None'),('Your payout','USD 107.20 → 0.00','tot')]))+note('This cancels the booking now, without waiting for our team, and the date opens up again. Daniel hears it from Ceylon Nooks straight away.','warn'),bar([B('Refund Daniel in full','pri')]))
add('c3','P5.5 · Reply · it was on our side',P55)
P57=task(HEAD5+'<div class="clk closed"><small>Reply window</small><b>Closed</b><span>At 8:05 PM, Tue 22 Sep</span></div>'+card('<p class="xn" style="margin:0">Our team is deciding now, without your reply. You can still add a note, and we\'ll read it before we decide.</p>')+card(field('Note for our team',area('',ph='For example, anything you\'ve already spent on this booking.',h=96))),bar([B('Send note','pri')]))
add('c4','P5.7 · Reply · window closed',P57)
P58=task(T('Tom\'s refund request','Kandy temple and tea country · Fri 25 Sep, 8:00 AM · 1 adult · CNE71228840')+'<div class="xtags" style="margin-top:12px">'+pp('With our team','s-wait')+'</div>'+note('We aim to decide by Wed 23 Sep. Nothing for you to do unless something changes.','blue')+\
h2('What\'s happened')+card(steps([('Tom asked for a refund','Sun 20 Sep, 6:10 PM · 4 days before the trip · Family emergency','done'),('You agreed to refund 50% of your price','Mon 21 Sep, 9:02 AM · 15 hours into your 24','done'),('Our team decides','We aim to decide by Wed 23 Sep. We usually go with what you agreed.','now'),('You both hear the outcome','By email, WhatsApp and here. Tom\'s money reaches his card within 10 working days.','next')])+'<p class="xq">“My father\'s been taken to hospital in Colombo and I need to stay with him this week.”</p><p class="xq">“Happy to give half. The tea factory tickets are already bought.” · you</p>')+\
h2('Money')+card(money([('Your price','USD 140.00'),('Refund, 50% of your price','USD 70.00'),('VAT and service fee, same 50%','USD 19.60'),('Processing fee, 5% of 89.60','−USD 4.48'),('Tom gets back','USD 85.12','tot'),('Your payout if approved','USD 150.09 → 75.04','tot g')]))+\
h2('Your policy for this booking: Strict')+card(kv([('Full refund','until Fri 11 Sep'),('50% back','until Fri 18 Sep'),('No refund','after that')])+'<p class="xn">Tom asked inside "no refund", Sun 6:10 PM.</p>')+'<div class="xbtns">'+B('Change my reply')+B('Add a note')+B('Message Tom')+'</div>')
add('c5','P5.8 · Request details · with our team',P58)

CSSP='''<style>
.ph2{display:flex;align-items:center;gap:8px;padding:8px 16px;background:#fff;border-bottom:1px solid var(--line);min-height:56px}.ph2>svg{height:22px;width:auto}
.ph3{display:flex;align-items:center;gap:8px;padding:8px 16px;background:#fff;border-bottom:1px solid var(--line);min-height:56px}
.emp{display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center;background:#fff;border:1px solid var(--line);border-radius:20px;padding:32px 20px;margin-top:20px}.emp svg{width:40px;height:40px;color:var(--mut)}.emp b{font-size:18px;line-height:1.4}.emp p{font-size:14px;line-height:1.55;color:var(--body);margin-bottom:8px}
.clk{background:#fff;border:2px solid #D4431A;border-radius:16px;padding:12px 16px;margin-top:16px}.clk small{display:block;font-size:13px;color:var(--mut)}.clk b{display:block;font-family:var(--h);font-size:32px;line-height:1.2;color:#B91C1C}.clk span{font-size:13px;color:var(--body)}.clk.closed{border-color:var(--line)}.clk.closed b{color:var(--ink)}
.tlm div{align-items:flex-start!important}.tlm i{margin-top:2px}.tlm span{font-size:14px;line-height:1.4}.tlm small{font-size:13px;color:var(--mut);font-weight:400}
.dstrip{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;margin:16px 0 8px}.dstrip div{background:#fff;border:1px solid var(--line);border-radius:12px;padding:8px 0;text-align:center}.dstrip small{display:block;font-size:12px;color:var(--mut)}.dstrip b{display:block;font-size:16px}.dstrip span{font-size:12px;color:var(--mut)}.dstrip .on{border:2px solid var(--ink);background:#FFFBEB}
.sheet .kn{margin-top:0}
</style>'''
STAR='<svg width="0" height="0" style="position:absolute"><symbol id="star" viewBox="0 0 24 24"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></symbol></svg>'
def write(nm,frames):
    open(os.path.join(D,nm+'.html'),'w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Partner phones</title><!--V2CSS--><!--PCSS-->'+A['CSS']+K['CSSK']+P['CSSM']+'<style>'+CSSX.replace('<style>','').replace('</style>','')+'</style>'+CSSP+'</head><body><!--SPRITE-->'+K['UPI']+STAR+''.join(frames)+'</body></html>')
if __name__=='__main__' or True:
    write('pph1',F);print('ok',len(F))
