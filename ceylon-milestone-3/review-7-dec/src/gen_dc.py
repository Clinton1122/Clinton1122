# Akila 7 Dec (WhatsApp): how each side hears about a date change and answers it; plus the checkout payment method changes (5 Dec) as Figma frames.
import os,re
D=os.path.dirname(os.path.abspath(__file__))
ns={'__file__':os.path.join(D,'gen_dash.py')};exec(open(os.path.join(D,'gen_dash.py')).read().split('F=[]')[0],ns)
CSS=ns['CSS'];pill=ns['pill'];ICONS=''
# payment marks from the Milestone 2 prototype
js=open('/home/user/Clinton1122/ceylon-milestone-2/src/base.js').read()
blk=js[js.index('const PAYMARK={'):]
blk=blk[:blk.index('\n};')]
PM={m.group(1):m.group(2) for m in re.finditer(r"^\s*(\w+):'(.*)',?\s*$",blk,re.M)}
def panel(fid,name,body,w=504):return f'<div class="fig-frame pnf" id="{fid}" data-name="{name}" style="width:{w}px"><div class="pn">{body}</div></div>\n'
def phone(fid,name,body):return f'<div class="fig-frame phone tvp" id="{fid}" data-name="{name}"><div class="sb"><span>9:41</span><span>●●● 4G</span></div>{body}</div>\n'
O=[]
# ---------- P10.0 notes: the three ways a date change starts ----------
rows=[('Traveller asks to move the date','Traveller dashboard, "Change date" (dashboard redesign, section 05). Offered before "Cancel", before or after the free cancellation period.','Partner','Today, "Needs you" card with a countdown · Bookings badge · email and WhatsApp · a line in the Messages thread','24 hours, or 12 hours before the trip if that comes first','The booking moves. Both get a confirmation email. The payout moves with the trip date.','The booking stays on its date. The traveller is told and can still cancel under the policy.'),
 ('Partner offers a date in reply to a refund request','Refunds, reply panel "Offer another date" (P5.3 desktop, P5.10 phone)','Traveller','Email · offer card on the request tracker (T5.2) · a line in the Messages thread','The time shown on the offer: 24 hours, or before the trip if sooner','The booking moves and the refund request closes.','Our team decides the refund, as today.'),
 ('Partner offers a date on the booking page','Booking page, "Offer Emma another date" (P2.5, P2.10). Opens "Talk to the traveller first" (P10.1), then the dates (P10.2).','Traveller','Email (T6.1) · offer card at the top of the booking (T6.2) · a line in the Messages thread','48 hours, or 24 hours before the trip if sooner','The booking moves (T6.3). Both get a confirmation email.','The booking stays on its date. If the partner really can\'t run it, they use "Can\'t run this booking?", our team takes over and the traveller gets a full refund.')]
tr=''.join(f'<tr><td><b>{a}</b><small>{b}</small></td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td><td>{g}</td></tr>' for a,b,c,d,e,f,g in rows)
O.append(f'''<div class="fig-frame doc" id="n0" data-name="P10.0 · Date changes · who is told, how, and what happens next" style="width:1440px">
<div class="k">Date changes · answer to Akila, 7 Dec</div><h1 style="font-size:40px">Every date change: who starts it, who is told, and what happens next</h1>
<p class="lede">A date change is always an offer the other side accepts or declines. Nothing moves until they accept. Every offer appears in three places: an email, a card on the booking with Accept and Decline, and a line in the Messages thread so the conversation keeps the history.</p>
<table class="dct"><tr><th>Who starts it</th><th>Who is told</th><th>How they hear</th><th>Reply by</th><th>If they accept</th><th>If they decline or don't reply</th></tr>{tr}</table>
<div class="c2" style="margin-top:40px;gap:48px"><div><h2>Talk first</h2><p class="sub" style="max-width:none">When the partner starts a date change from the booking page, the first step asks them to message the traveller before sending dates (P10.1), the same as "talk to the traveller first" for refunds. Travellers shouldn't be surprised by an offer.</p></div>
<div><h2>Same price, no fee</h2><p class="sub" style="max-width:none">Moving a date never changes the price or adds a fee, for either side. Up to 3 dates per offer. The partner can withdraw an offer until it's answered. One open offer per booking at a time.</p></div></div>
</div>''')
# ---------- P10.1 talk first ----------
O.append(panel('n1','P10.1 · Offer another date · from the booking page · talk to Emma first',f'''
<div class="ph2"><span class="bk2">✕</span><b>Offer Emma another date</b></div>
<div class="stp"><span class="on">1 Talk to Emma</span><span>2 Choose dates</span></div>
<h3 class="h3">Have you talked to Emma about this?</h3>
<p class="p2">Travellers accept a new date far more often when they hear why first. Send a quick message, then choose the dates once you've agreed what works.</p>
<div class="rsn"><span class="lb3">Why does the date need to move?</span><div class="chips"><span class="on">Weather</span><span>Guide or driver unwell</span><span>Vehicle problem</span><span>Road or site closed</span><span>Other</span></div></div>
<div class="msgd"><span class="lb3">Message to Emma</span><div class="ta4">Hi Emma, heavy rain is forecast for Saturday morning, so the sunrise won't be visible from the rock. Could we move your climb to Sunday 27 or Monday 28 Sep, same time? Let me know what suits you.</div></div>
<div class="acts2"><span class="btn p" style="flex:1">Send message to Emma</span></div>
<div class="acts2"><span class="link2">We've already talked, choose dates</span></div>
'''))
# ---------- P10.2 choose dates ----------
O.append(panel('n2','P10.2 · Offer another date · choose up to 3 dates and send',f'''
<div class="ph2"><span class="bk2">←</span><b>Offer Emma another date</b></div>
<div class="stp"><span class="done">1 Talk to Emma ✓</span><span class="on">2 Choose dates</span></div>
<div class="was"><span>Booked for</span><b>Sat 26 Sep, 5:30 AM · 2 adults</b></div>
<span class="lb3" style="margin-top:16px">Dates to offer, up to 3</span>
<div class="dts"><div class="on"><b>Sun 27 Sep</b><span>5:30 AM · 4 seats left</span></div><div class="on"><b>Mon 28 Sep</b><span>5:30 AM · 6 seats left</span></div><div class="add">+ Add a date</div></div>
<div class="rsn"><span class="lb3">Reason</span><div class="chips"><span class="on">Weather</span></div></div>
<div class="msgd"><span class="lb3">Note to Emma, shown with the offer</span><div class="ta4">As we discussed, Sunday or Monday should be clear. Same pickup and time.</div></div>
<div class="inf2"><b>Emma has until Thu 24 Sep, 10:20 AM to answer.</b> Same price, no fee for either of you. If she says no or doesn't answer, the booking stays on Saturday.</div>
<div class="acts2"><span class="btn" >Back</span><span class="btn p" style="flex:1">Send the offer to Emma</span></div>
'''))
# ---------- P10.3 booking page states ----------
def st(tone,title,txt,btn):return f'<div class="bst {tone}"><div><b>{title}</b><span>{txt}</span></div>{btn}</div>'
NOANS=st('no',"Emma didn't answer in time",'The booking stays on Sat 26 Sep. If you really can\'t run it, use "Can\'t run this booking?" and our team takes over.','<span class="btn sm">Get help</span>')
O.append(panel('n3','P10.3 · Booking page · date change banner, every state',f'''
<span class="lb3">Shown at the top of the partner's booking page (P2.5) and in the Today list</span>
<div class="sth">Waiting</div>{st('wait','New date offered · waiting for Emma','You offered Sun 27 or Mon 28 Sep. Emma answers by Thu 24 Sep, 10:20 AM.','<span class="btn sm">Withdraw offer</span>')}
<div class="sth">Accepted</div>{st('ok','Emma accepted Sun 27 Sep, 5:30 AM','The booking has moved. Your guide, vehicle and payout moved with it. We emailed you both.','<span class="btn sm">View booking</span>')}
<div class="sth">Declined</div>{st('no','Emma said no to the new dates','"We fly out on Sunday, so Saturday is our only day." The booking stays on Sat 26 Sep.','<span class="btn sm">Message Emma</span>')}
<div class="sth">No answer</div>{NOANS}
''',w=620))
# ---------- P10.4 traveller asked to move (partner side) ----------
O.append(panel('n4','P10.4 · Traveller asked to change the date · partner answers',f'''
<div class="ph2"><span class="bk2">✕</span><b>Hiro asked to change the date</b></div>
<div class="clk2"><b>18 h 40 m</b><span>to answer, by 5:00 AM Wed 23 Sep</span></div>
<div class="was"><span>Booked for</span><b>Wed 23 Sep, 5:30 AM · Sigiriya sunrise climb · 2 adults</b></div>
<div class="was"><span>Hiro would like</span><b>Fri 25 Sep, 5:30 AM <em class="ok2">3 seats left</em></b></div>
<div class="quote">"Our train from Kandy is delayed by a day. Could we come on Friday instead? Sorry for the trouble!"</div>
<div class="opts">
 <div class="on"><b>Accept Fri 25 Sep</b><span>The booking moves. Hiro gets a confirmation email.</span></div>
 <div><b>Suggest another date</b><span>Pick up to 3 dates. Hiro accepts or declines.</span></div>
 <div><b>Can't move it</b><span>The booking stays on Wed 23 Sep. Tell Hiro why. It doesn't affect your ranking.</span></div>
</div>
<div class="acts2"><span class="btn">Message Hiro</span><span class="btn p" style="flex:1">Accept Fri 25 Sep</span></div>
<p class="fn">If you don't answer in time, the booking stays on its date and Hiro can still cancel under your policy.</p>
'''))
# ---------- P10.5 notifications to the partner + Messages line ----------
O.append(panel('n5','P10.5 · How the partner hears · email, WhatsApp and the Messages thread',f'''
<div class="sth" style="margin-top:0">Email</div>
<div class="mail"><span class="mh2">From Ceylon Nooks · to Arkam Sahdi Tours</span><b>Hiro Sato asked to move Wed 23 Sep to Fri 25 Sep</b><p>Sigiriya sunrise climb · 2 adults · CNE71229913. Please answer by 5:00 AM on Wed 23 Sep. If you don't, the booking stays on its date.</p><span class="btn sm p">Answer in your dashboard</span></div>
<div class="sth">WhatsApp</div>
<div class="wa">Ceylon Nooks: Hiro Sato asked to move his Sigiriya sunrise climb from Wed 23 Sep to Fri 25 Sep. Answer by 5:00 AM Wed 23 Sep: ceylonnooks.com/p/b/CNE71229913</div>
<div class="sth">Messages thread (both sides see it)</div>
<div class="sysc"><span class="ic">📅</span><div><b>Hiro asked to move the date to Fri 25 Sep</b><span>Tue 22 Sep, 10:20 AM · waiting for Arkam</span></div><span class="btn sm">Answer</span></div>
<div class="sysc"><span class="ic">📅</span><div><b>Arkam offered Sun 27 or Mon 28 Sep</b><span>To Emma Walsh · accepted Sun 27 Sep, Tue 22 Sep 6:14 PM</span></div></div>
<p class="fn">Partners also see it on Today under "Needs you", with the countdown, and as a badge on Bookings.</p>
''',w=620))
# ---------- T6.1 email to the traveller ----------
O.append(f'''<div class="fig-frame pnf" id="t1" data-name="T6.1 · Email to the traveller · the host offered a new date" style="width:640px"><div class="em">
<div class="emh"><!--LOGO--></div>
<h2>Arkam Sahdi Tours offered a new date</h2>
<p>Hi Emma, heavy rain is forecast for Saturday morning, so Arkam would like to move your Sigiriya sunrise climb.</p>
<div class="emc"><div class="was"><span>Booked for</span><b>Sat 26 Sep, 5:30 AM</b></div><div class="was"><span>Offered</span><b>Sun 27 Sep or Mon 28 Sep, 5:30 AM</b></div><div class="was"><span>Price</span><b>Same, no fee</b></div></div>
<div class="quote">"As we discussed, Sunday or Monday should be clear. Same pickup and time." · Arkam</div>
<span class="btn p" style="width:100%;margin-top:18px">Choose a date or say no</span>
<p class="fn" style="text-align:left">Please answer by Thu 24 Sep, 10:20 AM (Sri Lanka time). If you say no or don't answer, your booking stays on Saturday as planned. Questions? Reply to Arkam in your Ceylon Nooks messages.</p>
</div></div>''')
# ---------- T6.2 traveller booking with the offer ----------
TOP='<div class="tvh"><span>←</span><b>Your booking</b><span></span></div>'
O.append(phone('t2','T6.2 · Traveller dashboard · booking with a new date offered · phone',TOP+f'''<div class="tvb">
<div class="tvimg"><img src="@img:sigiriya:600" alt=""></div>
<b class="tvt">Sigiriya sunrise climb</b><span class="tvs">with Arkam Sahdi Tours · 2 adults</span>
<div class="ofr"><span class="lb3">New date offered · answer by Thu 24 Sep, 10:20 AM</span>
<p class="p2" style="margin-top:4px">Heavy rain is forecast for Sat 26 Sep. Same price, no fee.</p>
<div class="dopt on"><b>Sun 27 Sep, 5:30 AM</b><span>Same pickup</span></div><div class="dopt"><b>Mon 28 Sep, 5:30 AM</b><span>Same pickup</span></div>
<span class="btn p" style="width:100%;margin-top:10px">Accept Sun 27 Sep</span>
<div style="display:flex;gap:8px;margin-top:8px"><span class="btn" style="flex:1">Keep Sat 26 Sep</span><span class="btn" style="flex:1">Message Arkam</span></div></div>
<div class="kv"><span>Booked for</span><b>Sat 26 Sep, 5:30 AM</b></div><div class="kv"><span>Pickup</span><b>Sigiriya Village Hotel</b></div>
</div>'''))
O.append(phone('t3','T6.3 · Traveller dashboard · new date accepted · phone',TOP+f'''<div class="tvb">
<div class="okb"><b>✓ Your booking moved to Sun 27 Sep</b><span>We've told Arkam and emailed you the new voucher.</span></div>
<div class="tvimg"><img src="@img:sigiriya:600" alt=""></div>
<b class="tvt">Sigiriya sunrise climb</b><span class="tvs">with Arkam Sahdi Tours · 2 adults</span>
<div class="kv"><span>Date</span><b>Sun 27 Sep, 5:30 AM <s>Sat 26 Sep</s></b></div><div class="kv"><span>Pickup</span><b>4:45 AM, Sigiriya Village Hotel</b></div><div class="kv"><span>Price</span><b>Same, nothing to pay</b></div>
<div class="kv"><span>Free cancellation</span><b>Until Mon 21 Sep</b></div>
<p class="fn" style="text-align:left;margin-top:12px">Your cancellation policy stays the same, counted from your original booking.</p>
<span class="btn" style="width:100%;margin-top:10px">Download voucher</span>
</div>'''))
# ---------- Checkout payment method (5 Dec) ----------
def mk(*k):return ''.join(PM[x].replace('class="pmk"','class="pmk"') for x in k)
def pay(fid,name,sel,device,cardnum='',brand='',dim=False):
    w='gpay' if device=='android' else 'apay'
    wn='Google Pay' if w=='gpay' else 'Apple Pay'
    note='You\'ll confirm with Google Pay in the next window.' if w=='gpay' else 'You\'ll confirm with Face ID or Touch ID.'
    r=lambda on:'<span class="rad2'+(' on' if on else '')+'"></span>'
    marks=''.join(f'<span class="{ "dimm" if (brand and k!=brand) else ""}">{PM[k]}</span>' for k in ['VISA','MASTERCARD','AMEX','UNIONPAY'])
    card=f'''<div class="pmr2">{r(sel=='card')}<span class="pml2"><b>Credit or debit card</b><small>All major cards accepted</small></span><span class="lp">{marks}</span><span class="more">+ more</span></div>'''
    if sel=='card':
        ic=PM[brand] if brand else PM['CARD']
        card+=f'''<div class="cbox2"><div class="cfm"><div class="cnum {'fill' if cardnum else ''}"><span>{cardnum or 'Card number'}</span><span class="ic">{ic}</span></div><div class="crow"><span>MM / YY</span><span>Security code</span></div></div><p class="cn2">Your card is checked today but not charged. We'll email you 3 days before the charge on Mon 19 Oct.</p></div>'''
    wal=f'<div class="pmr2">{r(sel=="w")}<b>{wn}</b><span class="lp" style="margin-left:auto">{PM[w]}</span></div>'+(f'<p class="cn2" style="padding:0 20px 14px 54px">{note}</p>' if sel=='w' else '')
    return f'''<div class="fig-frame pnf" id="{fid}" data-name="{name}" style="width:640px"><div class="pay">
<div class="pyh"><span class="n4">4</span><b>Payment method</b></div>
<p class="sec">🔒 All transactions are secure and encrypted.</p>
<div class="pbox">{wal}{card}<div class="pmr2">{r(False)}<b>Alipay</b><span class="lp" style="margin-left:auto">{PM['alipay']}</span></div></div>
<div class="agr"><span class="cbk"></span><span>I agree to the Moderate cancellation policy, the <u>booking terms</u> and the <u>privacy policy</u>, and I authorise Ceylon Nooks to charge USD 251.80 on Mon 19 Oct.</span></div>
<span class="btn p" style="width:100%;margin-top:14px;height:52px">Reserve now, pay later</span>
</div></div>'''
O.append(pay('c1','T2.4 · Checkout · payment method · Android or Chrome: Google Pay first and chosen','w','android'))
O.append(pay('c2','T2.5 · Checkout · payment method · iPhone, iPad or Mac: Apple Pay first and chosen','w','ios'))
O.append(pay('c3','T2.6 · Checkout · card chosen · before the number is typed','card','android'))
O.append(pay('c4','T2.7 · Checkout · card brand detected from the number (Diners Club)','card','android','3600 0700 0001','DINERS'))
O.append(pay('c5','T2.8 · Checkout · card brand detected (UnionPay)','card','ios','6250 9460 0000 0016','UNIONPAY'))
C2='''<style>
.pnf{background:var(--page);padding:0}
.pn{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px 24px 24px;margin:0;display:flex;flex-direction:column;gap:12px}
.ph2{display:flex;align-items:center;gap:12px;font-size:17px}.ph2 b{font-size:18px}.bk2{width:32px;height:32px;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center;font-size:14px;color:var(--mut)}
.stp{display:flex;gap:8px}.stp span{flex:1;font-size:12.5px;font-weight:800;color:var(--mut);padding-top:8px;border-top:3px solid var(--line)}.stp span.on{color:var(--ink);border-color:var(--pri)}.stp span.done{color:var(--ok);border-color:var(--ok)}
.h3{font-size:19px;font-weight:800;margin-top:6px}.p2{font-size:14px;color:var(--body);line-height:1.5}
.lb3{display:block;font-size:12px;font-weight:800;color:var(--mut);letter-spacing:.2px;margin-bottom:6px}
.chips{display:flex;flex-wrap:wrap;gap:6px}.chips span{padding:7px 12px;border:1px solid var(--line);border-radius:999px;font-size:13px;font-weight:700;color:var(--body)}.chips span.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.ta4{border:1px solid var(--inp);border-radius:12px;padding:12px 14px;font-size:14px;line-height:1.5;color:var(--ink);min-height:84px}
.acts2{display:flex;gap:10px;align-items:center;justify-content:center}.link2{font-size:14px;font-weight:700;text-decoration:underline;color:var(--ink)}
.was{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid var(--line);font-size:14px}.was span{color:var(--mut)}.was b{text-align:right}
.dts{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}.dts div{border:1px solid var(--line);border-radius:12px;padding:10px 12px}.dts div.on{border:2px solid var(--ink);padding:9px 11px}.dts b{display:block;font-size:14px}.dts span{font-size:12px;color:var(--mut)}.dts .add{display:grid;place-items:center;font-size:13px;font-weight:700;color:var(--mut);border-style:dashed}
.inf2{background:var(--page);border-radius:12px;padding:12px 14px;font-size:13px;color:var(--body);line-height:1.5}.inf2 b{color:var(--ink)}
.sth{font-size:12px;font-weight:800;color:var(--mut);text-transform:uppercase;letter-spacing:.4px;margin-top:8px}
.bst{display:flex;justify-content:space-between;align-items:center;gap:14px;border-radius:14px;padding:14px 16px;border:1px solid}.bst b{display:block;font-size:14.5px}.bst span{display:block;font-size:13px;color:var(--body);margin-top:2px}
.bst.wait{background:#EFF5FF;border-color:#C9DBF7}.bst.ok{background:#EEF7F1;border-color:#CBE6D5}.bst.no{background:#FAF7F2;border-color:var(--line)}
.clk2{display:flex;align-items:baseline;gap:10px}.clk2 b{font-family:var(--h);font-size:28px;color:var(--bad)}.clk2 span{font-size:13px;color:var(--mut)}
.ok2{font-style:normal;font-size:12px;color:var(--ok);margin-left:6px}
.quote{background:var(--page);border-radius:12px;padding:12px 14px;font-size:14px;color:var(--body);font-style:italic;line-height:1.5}
.opts{display:flex;flex-direction:column;gap:8px}.opts div{border:1px solid var(--line);border-radius:12px;padding:12px 14px}.opts div.on{border:2px solid var(--ink);padding:11px 13px}.opts b{display:block;font-size:14.5px}.opts span{font-size:13px;color:var(--mut)}
.fn{font-size:12.5px;color:var(--mut);line-height:1.5;text-align:center}
.mail{border:1px solid var(--line);border-radius:12px;padding:14px 16px;display:flex;flex-direction:column;gap:6px;align-items:flex-start}.mail .mh2{font-size:12px;color:var(--mut)}.mail b{font-size:15px}.mail p{font-size:13.5px;color:var(--body);line-height:1.5}
.wa{background:#DCF8C6;border-radius:12px 12px 12px 2px;padding:10px 12px;font-size:13.5px;line-height:1.5;color:#111;max-width:440px}
.sysc{display:flex;align-items:center;gap:12px;border:1px dashed var(--inp);border-radius:12px;padding:10px 14px;background:#FCFBF9}.sysc .ic{font-size:20px}.sysc div{flex:1}.sysc b{display:block;font-size:14px}.sysc span{font-size:12.5px;color:var(--mut)}
.em{background:#fff;border:1px solid var(--line);border-radius:16px;padding:28px 32px}.emh svg{height:26px;width:auto}.em h2{font-family:var(--h);font-size:24px;margin-top:18px}.em>p{font-size:15px;color:var(--body);margin-top:8px;line-height:1.55}.emc{margin-top:14px;border:1px solid var(--line);border-radius:12px;padding:4px 14px}.emc .was:last-child{border:0}.em .quote{margin-top:12px}.em .fn{margin-top:14px}
.tvp{background:#F7F7F8!important}.tvh{display:flex;justify-content:space-between;align-items:center;padding:12px 16px;background:#fff;border-bottom:1px solid var(--line);font-size:16px}
.tvb{padding:14px 16px;display:flex;flex-direction:column;gap:8px}.tvimg img{width:100%;height:120px;object-fit:cover;border-radius:14px;display:block}
.tvt{font-size:18px;font-family:var(--h)}.tvs{font-size:13px;color:var(--mut);margin-top:-6px}
.ofr{background:#fff;border:2px solid var(--ink);border-radius:16px;padding:14px;margin:4px 0}
.dopt{border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin-top:8px;display:flex;justify-content:space-between;align-items:center}.dopt.on{border:2px solid var(--pri);background:#FDF1EA}.dopt b{font-size:14.5px}.dopt span{font-size:12.5px;color:var(--mut)}
.tvb .kv{background:#fff;padding:10px 12px;border-radius:10px;display:flex;justify-content:space-between;gap:10px;font-size:13.5px}.tvb .kv span{color:var(--mut)}.tvb .kv s{color:var(--mut);font-weight:500;margin-left:6px}
.okb{background:#EEF7F1;border:1px solid #CBE6D5;border-radius:14px;padding:12px 14px}.okb b{display:block;color:var(--ok);font-size:15px}.okb span{font-size:13px;color:var(--body)}
.dct{width:100%;border-collapse:collapse;margin-top:36px;font-size:14px}.dct th{text-align:left;font-size:12.5px;color:var(--mut);padding:10px 12px;border-bottom:1.5px solid var(--ink)}.dct td{padding:14px 12px;border-bottom:1px solid var(--line);vertical-align:top;color:var(--body);line-height:1.5}.dct td b{display:block;color:var(--ink)}.dct td small{display:block;color:var(--mut);font-size:12.5px;margin-top:4px}
.pay{background:#fff;border:1px solid #E8E8EB;border-radius:24px;padding:24px 26px}.pyh{display:flex;align-items:center;gap:14px}.pyh b{font-size:22px;color:#18181B}.n4{width:32px;height:32px;border-radius:50%;background:#18181B;color:#fff;display:grid;place-items:center;font-weight:800}
.sec{font-weight:500;font-size:13.5px;color:#71717A;margin:14px 0 12px 46px}.pbox{margin-left:46px;border:1px solid #E8E8EB;border-radius:16px;overflow:hidden}
.pmr2{display:flex;align-items:center;gap:14px;padding:16px 18px;font-size:15px;color:#18181B}.pmr2+.pmr2,.cbox2+.pmr2,.pmr2+.cn2+.pmr2,.pmr2+.cbox2{border-top:1px solid #E8E8EB}
.rad2{width:20px;height:20px;border-radius:50%;border:1.5px solid #A1A1AA;flex:none}.rad2.on{border:6px solid #F15623}
.pml2 b{display:block}.pml2 small{font-size:12.5px;color:#71717A}.lp{display:inline-flex;gap:4px;align-items:center}.lp .pmk{height:24px;width:auto;display:block}.lp .dimm{opacity:.22}.more{font-size:12.5px;font-weight:700;color:#71717A;white-space:nowrap}
.cbox2{padding:4px 18px 16px 52px}.cfm{border:1px solid #D4D4D8;border-radius:12px;overflow:hidden}.cfm .cnum{display:flex;justify-content:space-between;align-items:center;padding:12px 14px;font-size:15px;color:#A1A1AA;border-bottom:1px solid #D4D4D8}.cfm .cnum.fill{color:#18181B;border:2px solid #18181B;border-radius:12px 12px 0 0}.cfm .cnum .pmk{height:22px;width:auto;display:block}
.cfm .crow{display:grid;grid-template-columns:1fr 1fr}.cfm .crow span{padding:12px 14px;font-size:15px;color:#A1A1AA}.cfm .crow span+span{border-left:1px solid #D4D4D8}
.cn2{font-size:13px;color:#71717A;margin-top:10px;line-height:1.5}
.agr{display:flex;gap:10px;margin:16px 0 0 46px;font-size:13px;color:#3F3F46;line-height:1.5}.cbk{width:18px;height:18px;border:1.5px solid #A1A1AA;border-radius:4px;flex:none;margin-top:2px}
.pay .btn.p{margin-left:46px;width:calc(100% - 46px)!important}
</style>'''
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Date changes and payment</title><!--V2CSS--><!--PCSS-->'+CSS+C2+'</head><body><!--SPRITE-->'+ICONS+''.join(O)+'</body></html>'
open(os.path.join(D,'dc.html'),'w').write(html);print('ok',len(O),list(PM))
