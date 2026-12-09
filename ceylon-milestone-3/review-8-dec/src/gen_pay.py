# Akila 8 Dec: payouts. Grow A6.2 (7 currencies), what's in each payout, failed payouts, payout settings. Based on the live admin (CN-P26-00014).
import os
D=os.path.dirname(os.path.abspath(__file__))
N={'__file__':os.path.join(D,'gen_nav.py')};exec(open(os.path.join(D,'gen_nav.py')).read().split('G=[]')[0],N)
nav=N['nav'];AN=N['AN'];topb=N['topb'];fr=N['fr']
SY={'USD':'US$','EUR':'€','GBP':'£','AUD':'A$','CAD':'CA$','JPY':'¥','CNY':'CN¥','LKR':'LKR '}
def m(c,v,d=2):return SY[c]+f'{v:,.{d}f}'
SIDE=lambda on:nav(AN,on,'Admin',('AL','Akila Liyanage'),'Admin')
TB=topb.format(t='12:10 PM')
def tabs(on):
    T=[('Ready','4'),('On hold','5'),('Scheduled','1'),('Processing','11'),('Failed','5'),('Paid','4'),('Settings','')]
    return '<div class="ptabs">'+''.join(f'<span class="{"on" if a==on else ""}">{a}{f"<em>{b}</em>" if b else ""}</span>' for a,b in T)+'</div>'
RUN='''<div class="runbar"><div><small>Next automatic run</small><b>Tue 8 Dec, 6:30 PM</b><span>Every Tuesday and Friday · Sri Lanka time</span></div><p>Clean payouts go out on their own. Only the exceptions wait here: first payouts, high value, bank details changed, open disputes or refunds.</p><span class="btn sm">Payout settings</span></div>'''
# ---------- wallets (7 currencies) ----------
W=[('USD','US dollar',41280,33940,7340,12435600),('EUR','Euro',12730,10490,2240,4487000),('GBP','British pound',9420,7760,1660,3603800),('AUD','Australian dollar',18950,15610,3340,3767800),('CAD','Canadian dollar',14320,11800,2520,3150400),('CNY','Chinese yuan',21600,17810,3790,901200),('JPY','Japanese yen',412000,339700,72300,829500)]
wr=''.join(f'<tr><td><b>{c}</b> {n}</td><td>{m(c,h,0)}</td><td>{m(c,o,0)}</td><td>{m(c,s,0)}</td><td>LKR {l:,}</td></tr>' for c,n,h,o,s,l in W)
tot=sum(x[5] for x in W)
STAT=[('Ready to pay','LKR 802,400','4 payouts · 10 bookings','ok'),('On hold','LKR 926,700','5 payouts · 13 bookings','warn'),('Failed, needs action','LKR 1,694,100','5 payouts · 4 currencies affected','bad'),('Paid in December','LKR 1,386,300','4 payouts · 9 bookings','')]
st=''.join(f'<div class="sc {t}"><small>{a}</small><b>{b}</b><span>{c}</span></div>' for a,b,c,t in STAT)
def chips(cs):return ''.join(f'<span class="cc">{c}</span>' for c in cs)
RDY=[('Mahinda Percy Ranjapasksa','Tangalla · CN-P26-00005',7,['USD','EUR','CNY'],'LKR 1,121,300','High value · over LKR 1m','warn'),('Mahinda Percy Ranjapasksa','Tangalla · CN-P26-00027',1,['USD'],'LKR 411,650','Clean','ok'),('Mangala Samaraweera','Akurana · CN-P26-00028',1,['CNY'],'LKR 25,890','Clean','ok'),('Mangala Samaraweera','Akurana · CN-P26-00029',1,['USD'],'LKR 19,160','Clean','ok')]
rr=''.join(f'<tr><td><span class="cb on"></span></td><td><b>{a}</b><small>{b}</small></td><td>{c}</td><td style="text-align:left">{chips(d)}</td><td><b>{e}</b><small>estimate</small></td><td style="text-align:left"><span class="zp {g}">{f}</span></td><td><span class="link">Open payout</span></td></tr>' for a,b,c,d,e,f,g in RDY)
G=[]
G.append(fr('q1','A6.2 · Payouts · 7 currency wallets, status tabs, ready to pay · desktop',SIDE('Payouts'),TB+f'''<div class="pg">
 <div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end"><div><h1>Payouts</h1><p><b>4 ready to pay</b> on Tue 8 Dec. <b class="hot">5 failed</b> need you.</p></div><div style="display:flex;gap:10px"><span class="btn">Export CSV</span><span class="btn d">Release 4 to schedule</span></div></div>
 {RUN}
 <div class="scs">{st}</div>
 <div class="tbl" style="margin-top:16px"><div class="th3"><b>Wallets · 7 currencies</b><span>Held for trips that haven't started yet · LKR at today's rates</span></div>
  <table class="at"><tr><th>Wallet</th><th>Held</th><th>Owed to partners</th><th>Ceylon Nooks share</th><th>About, in LKR</th></tr>{wr}
  <tr class="sumr"><td><b>Total</b></td><td></td><td></td><td></td><td><b>LKR {tot:,}</b></td></tr></table></div>
 {tabs('Ready')}
 <div class="tbl"><div class="th3"><b>Ready to pay · Tue 8 Dec</b><span>Each payout is one transfer per currency, all sent as LKR. Open a payout to see every booking in it.</span></div>
  <table class="at"><tr><th></th><th>Partner and payout</th><th>Bookings</th><th style="text-align:left">Currencies</th><th>Net payout</th><th style="text-align:left">Check</th><th></th></tr>{rr}</table></div>
 <div style="margin-top:12px"><span class="sample">Sample numbers for the design</span></div>
</div>'''))
# ---------- failed tab ----------
FL=[('Mahinda Percy Ranjapasksa','Tangalla · CN-P26-00014','3 of 7 transfers failed, 1 cancelled','CAD, JPY and CNY failed. AUD cancelled. USD, GBP and EUR are scheduled.','Open payout','bad','4 need action'),
('Mangala Samaraweera','Akurana · CN-P26-00008, 00010, 00012','Transfer purpose not accepted','Airwallex rejected the purpose "Professional business services" for this bank. Change the purpose to "Tourism services" in Settings, then retry all 3.','Retry 3','warn','Fix, then retry'),
('Mangala Samaraweera','Akurana · CN-P26-00009','Airwallex didn\'t create the transfer','Usually temporary. We retried once automatically at 7:32 PM. Retry again, or hold it until the next run.','Retry','warn','Retry')]
fl=''.join(f'<div class="fr"><div class="fi {t}">!</div><div><b>{a}</b><small>{b}</small><div class="fw">{c}</div><p>{d}</p><details-like><span class="tech">Technical detail</span></details-like></div><div class="fa"><span class="zp {t}">{g}</span><span class="btn sm {"d" if e!="Open payout" else ""}">{e}</span></div></div>' for a,b,c,d,e,t,g in FL)
G.append(fr('q2','A6.4 · Payouts · failed, with plain reasons and what to do · desktop',SIDE('Payouts'),TB+f'''<div class="pg">
 <div class="pt"><h1>Payouts</h1><p><b class="hot">5 failed payouts</b> need you. Money for failed transfers stays in its wallet; nothing is lost.</p></div>
 {tabs('Failed')}
 <div class="tbl">{fl}</div>
 <p class="fn3">Failed payouts are grouped by reason, so one fix can retry several. Each reason says what happened and what to do; the system message is under "Technical detail" for the developer.</p>
</div>'''))
# ---------- payout detail CN-P26-00014 ----------
BK=[('USD','CN-E26-B0P5-DXN0','18 Nov','Ash Max',1254.76,'',None),('GBP','CN-E26-3DK8-2XBS','18 Nov','Ash Max',1063.06,'',None),('EUR','CN-E26-TJYF-AE2K','18 Nov','Ash Max',1401.70,'2 add-ons',None),('EUR','CN-E26-DK71-FDZX','18 Nov','Ash Max',1254.76,'',None),('CAD','CN-E26-GB7B-GZFG','18 Nov','Ash Max',1858.33,'1 add-on',None),('AUD','CN-E26-X499-8RJX','18 Nov','Ash Max',1930.16,'',None),('JPY','CN-E26-G2K3-KQRZ','18 Nov','Ash Max',206923.48,'',None),('CNY','CN-E26-QR76-645S','18 Nov','Akila Liyanage',10240.00,'',None)]
K=1.18-0.10-0.18*0.0442
TR={'USD':('Scheduled','ok',328.07,'Fri 11 Dec'),'GBP':('Scheduled','ok',429.80,'Fri 11 Dec'),'EUR':('Scheduled','ok',359.66,'Fri 11 Dec'),'CAD':('Failed','bad',None,'Airwallex didn\'t create the transfer. Usually temporary.'),'AUD':('Cancelled','warn',218.49,'The rate quote expired before release. A new rate is quoted on retry.'),'JPY':('Failed','bad',None,'Purpose "Professional business services" not accepted. Change it in Settings.'),'CNY':('Failed','bad',None,'The payout journal was posted with a zero amount. A system fault: retrying won\'t fix it. Sent to the developer.')}
order=['USD','GBP','EUR','CAD','AUD','JPY','CNY']
RETRY='<span class="btn sm">Retry</span>';REPORT='<span class="link">Report</span>'
tr_rows='';tot_ok=0
for c in order:
    amt=sum(b[4] for b in BK if b[0]==c);s,t,rate,note=TR[c]
    lk=amt*rate if rate else None
    if s=='Scheduled':tot_ok+=lk
    ACT=RETRY if (s in('Failed','Cancelled') and c!='CNY') else (REPORT if c=='CNY' else '')
    tr_rows+=f'<tr><td><b>{c}</b></td><td>CN-P26-00014-{c}</td><td>{m(c,amt)}</td><td>{f"1 {c} = {rate:.2f}" if rate else "–"}</td><td>{"LKR "+f"{lk:,.2f}" if lk else "–"}</td><td style="text-align:left"><div class="stc"><span class="zp {t}">{s}</span><small class="tnote">{note if s!="Scheduled" else "Sends "+note}</small></div></td><td>{ACT}</td></tr>'
bk_rows=''
for c in order:
    g=[b for b in BK if b[0]==c]
    for cur,ref,dt,gu,net,ad,_ in g:
        p=net/K;v=p*.18;cm=p*.10;vh=v*.0442
        bk_rows+=f'<tr><td><b>{ref}</b><small>5-Day Cultural Triangle and Hill Country · {dt} · {gu}{" · "+ad if ad else ""}</small></td><td>{m(cur,p)}</td><td>+{m(cur,v)}</td><td>−{m(cur,cm)}</td><td>−{m(cur,vh)}</td><td>–</td><td><b>{m(cur,net)}</b></td></tr>'
    s=sum(b[4] for b in g)
    bk_rows+=f'<tr class="grp2"><td>{c} subtotal <span class="ok3">✓ matches transfer CN-P26-00014-{c}</span></td><td></td><td></td><td></td><td></td><td></td><td><b>{m(c,s)}</b></td></tr>'
HIS=[('Tue 1 Dec, 6:32 PM','System','CNY transfer failed: zero-amount journal. Sent to the developer.','bad'),('Tue 1 Dec, 6:32 PM','System','JPY transfer failed: purpose not accepted.','bad'),('Tue 1 Dec, 6:32 PM','System','CAD transfer failed: not created. Retried once at 7:32 PM, failed again.','bad'),('Tue 1 Dec, 6:31 PM','System','AUD rate quote expired, transfer cancelled.','warn'),('Tue 1 Dec, 6:30 PM','System','USD, GBP, EUR transfers approved, scheduled for Fri 11 Dec.','ok'),('Mon 30 Nov, 4:12 PM','Akila Liyanage','Released to schedule.','ok'),('Wed 18 Nov, 11:00 PM','System','Created: 8 bookings whose trips started on 18 Nov.','')]
his=''.join(f'<div class="h {t}"><i></i><b>{c}</b><span>{a} · {b}</span></div>' for a,b,c,t in HIS)
G.append(fr('q3','A6.3 · Payout detail · CN-P26-00014 · every transfer and booking in it · desktop',SIDE('Payouts'),TB+f'''<div class="pg">
 <span class="zcrumb"><svg class="i s"><use href="#arrow"/></svg>Payouts · Failed</span>
 <div class="bh2"><div><h1>CN-P26-00014 · Mahinda Percy Ranjapasksa</h1><p>Tangalla · P-00412 · 8 bookings, trips started 18 Nov · released Mon 30 Nov by Akila Liyanage</p>
 <div class="pills"><span class="zp bad">Partly failed · 4 of 7 transfers need action</span><span class="zp ok">3 scheduled · LKR {tot_ok:,.2f}</span><span class="zp neu">Bank verified · Commercial Bank ••4471</span></div></div>
 <div style="display:flex;gap:10px"><span class="btn">Remittance</span><span class="btn">Hold</span><span class="btn d">Retry CAD and AUD</span></div></div>
 <div class="tbl" style="margin-top:18px"><div class="th3"><b>Transfers to the partner's bank</b><span>One per currency, each converted straight to LKR · the reference shows on their bank statement</span></div>
  <table class="at"><tr><th>Currency</th><th>Reference</th><th>Amount</th><th>Rate</th><th>LKR</th><th style="text-align:left">Status</th><th></th></tr>{tr_rows}</table></div>
 <div class="tbl" style="margin-top:16px"><div class="th3"><b>Bookings in this payout</b><span>Grouped by the currency the traveller paid in · each group adds up to its transfer</span></div>
  <table class="at"><tr><th>Booking</th><th>Price, with add-ons</th><th>VAT</th><th>Commission</th><th>VAT handling</th><th>Refunds</th><th>Net</th></tr>{bk_rows}</table>
  <div style="padding:12px 20px"><span class="link">Open these 8 bookings in Reservations</span></div></div>
 <div class="g2" style="grid-template-columns:1.4fr 1fr">
  <div class="tbl"><div class="th3"><b>History</b><span>Who, when and why</span></div><div class="hist">{his}</div></div>
  <div class="tbl"><div class="th3"><b>Partner is told</b></div><div class="queue">
   <div><b>Scheduled transfers</b><span class="t">Email, Tue 1 Dec</span><small>"LKR 1,823,976 is on its way, arriving Fri 11 Dec."</small><small></small></div>
   <div><b>Delayed transfers</b><span class="t">Not yet</span><small>Sent automatically if a transfer misses a second payout day.</small><small></small></div></div></div>
 </div>
</div>'''))
# ---------- settings ----------
def tg(on=True):return f'<span class="tgl {"on" if on else ""}"><i></i></span>'
def srow(t,s,ctl):return f'<div class="sr"><div><b>{t}</b><small>{s}</small></div><div>{ctl}</div></div>'
G.append(fr('q4','A6.5 · Payouts · settings · schedule, auto-approve, holds, failures · desktop',SIDE('Payouts'),TB+f'''<div class="pg">
 <div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end"><div><h1>Payouts</h1><p>Settings apply to the next run. Every change is logged with who made it.</p></div><div style="display:flex;gap:10px"><span class="btn">Cancel</span><span class="btn d">Save settings</span></div></div>
 {tabs('Settings')}
 <div class="sg">
 <div class="tbl"><div class="th3"><b>Schedule</b><span>Sri Lanka time</span></div>
  {srow('Run days','Payouts go out on these days','<div class="seg"><span>Mon & Thu</span><span class="on">Tue & Fri</span></div>')}
  {srow('Run time','Transfers are created at this time','<span class="inp">6:30 PM</span>')}
  {srow('A booking can be paid out','After its trip starts, plus a short wait for problems to be reported','<div class="seg"><span>At start</span><span class="on">+24 h</span><span>+48 h</span></div>')}
  {srow('Smallest payout','Smaller amounts carry over to the next run','<span class="inp">LKR 1,000</span>')}</div>
 <div class="tbl"><div class="th3"><b>Approve automatically</b><span>Clean payouts only</span></div>
  {srow('Auto-approve clean payouts','Verified bank, no open dispute or refund, under the limit',tg())}
  {srow('Limit per partner per run','Above this, a payout waits for review','<span class="inp">LKR 1,000,000</span>')}
  <div class="th3" style="border-top:1px solid var(--line)"><b>Always hold for review</b><span></span></div>
  {srow("A partner's first payout",'',tg())}{srow('An open dispute or a pending refund','',tg())}{srow('Bank details not verified','',tg())}{srow('Bank details changed in the last 7 days','New',tg())}</div>
 <div class="tbl"><div class="th3"><b>When a transfer fails</b><span>New</span></div>
  {srow('Retry automatically','Once, an hour later, for temporary errors only',tg())}
  {srow('Tell the finance team','Email when a transfer fails twice','<span class="inp">finance@ceylonnooks.com</span>')}
  {srow('Tell the partner','If a transfer misses a second payout day',tg())}
  {srow('Other transfers in the same payout','Keep sending the currencies that worked','<div class="seg"><span class="on">Keep sending</span><span>Hold them all</span></div>')}</div>
 <div class="tbl"><div class="th3"><b>Transfer details</b><span>Sent to Airwallex</span></div>
  {srow('Payout currency','Every partner is paid in','<span class="inp">LKR</span>')}
  {srow('Transfer purpose','Some banks reject other purposes','<span class="inp">Tourism services ▾</span>')}
  {srow('Transfer fees','Who pays the bank fees','<div class="seg"><span class="on">Ceylon Nooks</span><span>Partner</span></div>')}
  {srow('Remittance email','The payout remittance PDF (P8.9) goes to the partner once it is sent',tg())}</div>
 </div>
 <div class="tbl" style="margin-top:16px"><div class="th3"><b>Changes</b><span>Latest</span></div><div class="queue">
  <div><b>Run days changed from Mon & Thu to Tue & Fri</b><span class="t">Akila Liyanage</span><small>Mon 30 Nov, 9:12 AM</small><small></small></div>
  <div><b>Auto-approve limit changed from LKR 500 to LKR 1,000,000</b><span class="t">Akila Liyanage</span><small>Mon 30 Nov, 9:12 AM</small><small></small></div></div></div>
</div>'''))
# ---------- notes ----------
G.append('''<div class="fig-frame doc" id="q0" data-name="A6.0 · Notes · payouts: what the live admin does today and what changes" style="width:1440px">
<div class="k">Payouts · from the live admin, 8 Dec</div><h1 style="font-size:40px">Payouts: what's live today, and what the design changes</h1>
<p class="lede">I looked at the live Payouts page and payout CN-P26-00014 under Failed (view only, nothing released, held or retried). The building blocks are there: tabs by status, smart select, Airwallex transfers per currency, payout rules. These are the gaps.</p>
<div class="c2" style="margin-top:36px;gap:48px">
<div><h2>What's hard today</h2><ul class="ul2">
<li><b>One status for seven transfers.</b> CN-P26-00014 is "Failed", but USD, GBP and EUR are scheduled, AUD was cancelled and only CAD, JPY and an LKR transfer failed.</li>
<li><b>An LKR transfer that shouldn't exist.</b> Travellers can't pay in LKR (Akila, 9 Dec), so the LKR "source" on this payout is test data or a bug. In the design the seventh transfer is CNY.</li>
<li><b>Reasons are system messages.</b> "Cannot post zero-amount payout journal", "professional_business_services". Nothing says what to do.</li>
<li><b>Bookings don't add up to the transfers.</b> The JPY booking nets ¥1,254.76 but the JPY transfer is ¥206,923.48. There's no VAT column, and FX rate and LKR allocated are empty.</li>
<li><b>History has no time, person or reason.</b> "Failed by System" repeats 12 times.</li>
<li><b>Summary cards list up to 7 currencies in a row.</b> "Paid in December" shows an amount with "0 providers, 0 bookings".</li>
<li><b>Run days disagree.</b> The top bar says Mon & Thu, the page says Tue & Fri.</li>
<li><b>Rules cover approval only.</b> Nothing for failures, retries, minimum payout, transfer purpose or telling the partner.</li></ul></div>
<div><h2>What the design does</h2><ul class="ul2">
<li><b>A6.2</b> grows to 7 currency wallets, one LKR figure per status card, and a list where every payout opens.</li>
<li><b>A6.3</b> is the payout itself: each currency transfer with its own status, rate and LKR, then every booking grouped by currency with price, VAT, commission, VAT handling and refunds, and a check that each group matches its transfer. History says who, when and why.</li>
<li><b>A6.4</b> shows failed payouts grouped by reason, each with what happened and what to do. The system message stays under "Technical detail".</li>
<li><b>A6.5</b> settings: schedule, when a booking can be paid, smallest payout, auto-approve and holds, what happens on failure, transfer purpose and fees, and a log of changes.</li>
<li>Transfers that worked keep going when others in the same payout fail, so partners aren't kept waiting for money that's fine.</li></ul></div></div>
</div>''')
CSSP='''<style>
.runbar{display:grid;grid-template-columns:260px 1fr auto;gap:24px;align-items:center;margin-top:20px;background:#1D1D1F;color:#fff;border-radius:18px;padding:18px 22px}.runbar small{display:block;font-size:11.5px;font-weight:800;color:#A1A1AA;text-transform:uppercase;letter-spacing:.4px}.runbar b{display:block;font-family:var(--h);font-size:22px;margin-top:2px}.runbar span{font-size:12.5px;color:#D4D4D8}.runbar p{font-size:13.5px;color:#E4E4E7;line-height:1.5}.runbar .btn{background:#fff;color:#1D1D1F}
.scs{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:16px}.sc{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 18px}.sc small{display:block;font-size:12.5px;font-weight:800;color:var(--mut)}.sc b{display:block;font-family:var(--h);font-size:24px;margin-top:4px}.sc span{font-size:12.5px;color:var(--body)}.sc.bad{border:2px solid var(--bad);padding:15px 17px}.sc.bad b{color:var(--bad)}
.ptabs{display:flex;gap:6px;margin:20px 0 12px}.ptabs span{height:38px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:#fff;display:flex;align-items:center;gap:8px;font-size:14px;font-weight:700}.ptabs span.on{background:var(--ink);color:#fff;border-color:var(--ink)}.ptabs em{font-style:normal;font-size:11.5px;background:var(--tray);color:var(--ink);border-radius:999px;padding:1px 7px}.ptabs span.on em{background:#3F3F46;color:#fff}.ptabs span:last-child{margin-left:auto}
#q1 .at td:nth-child(2),#q1 .at th:nth-child(2){text-align:left}
.cc{display:inline-block;font-size:11px;font-weight:800;background:var(--tray);border-radius:5px;padding:2px 6px;margin-right:4px}
.cb{display:inline-block;width:18px;height:18px;border-radius:4px;border:1.5px solid var(--inp)}.cb.on{background:var(--pri);border-color:var(--pri)}
.at tr.sumr td{border-top:1.5px solid var(--ink);color:var(--ink)}
.fr{display:grid;grid-template-columns:36px 1fr auto;gap:14px;padding:18px 20px;border-bottom:1px solid var(--line)}.fi{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;font-weight:900;color:#fff}.fi.bad{background:var(--bad)}.fi.warn{background:#D9A021}.fr b{font-size:15px}.fr small{display:block;font-size:12.5px;color:var(--mut)}.fw{margin-top:8px;font-size:14.5px;font-weight:800}.fr p{font-size:13.5px;color:var(--body);margin-top:2px;line-height:1.5;max-width:720px}.tech{display:inline-block;margin-top:6px;font-size:12px;color:var(--mut);text-decoration:underline}.fa{display:flex;flex-direction:column;gap:8px;align-items:flex-end}
.fn3{font-size:12.5px;color:var(--mut);margin-top:10px}
.bh2{display:flex;justify-content:space-between;align-items:flex-start;gap:20px;margin-top:10px}.bh2 h1{font-family:var(--h);font-size:26px;letter-spacing:-.5px}.bh2 p{font-size:14px;color:var(--body);margin-top:4px}.bh2 .pills{display:flex;gap:6px;margin-top:10px}
.stc{display:flex;flex-direction:column;align-items:flex-start;gap:4px;white-space:normal}.stc .zp{height:auto}.tnote{display:block;font-size:12px;color:var(--mut);margin-top:4px;max-width:300px;white-space:normal;line-height:1.4}
.at tr.grp2 td{background:#FBFAF8;font-weight:700;color:var(--ink)}.ok3{font-size:12px;font-weight:700;color:var(--ok);margin-left:8px}
.hist{padding:12px 20px 16px;display:flex;flex-direction:column;gap:12px;border-left:2px solid var(--line);margin:12px 20px 16px 30px}.h{position:relative}.h i{position:absolute;left:-26px;top:4px;width:10px;height:10px;border-radius:50%;background:var(--inp);border:2px solid #fff}.h.bad i{background:var(--bad)}.h.ok i{background:var(--ok)}.h.warn i{background:#D9A021}.h b{display:block;font-size:13.5px}.h span{font-size:12px;color:var(--mut)}
.sg{display:grid;grid-template-columns:1fr 1fr;gap:16px}.sr{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:12px 20px;border-bottom:1px solid var(--line)}.sr b{display:block;font-size:14px}.sr small{display:block;font-size:12.5px;color:var(--mut)}
.tgl{display:inline-block;width:40px;height:24px;border-radius:999px;background:var(--inp);position:relative}.tgl i{position:absolute;top:3px;left:3px;width:18px;height:18px;border-radius:50%;background:#fff}.tgl.on{background:var(--ok)}.tgl.on i{left:19px}
.inp{display:inline-block;border:1px solid var(--inp);border-radius:10px;padding:8px 12px;font-size:14px;font-weight:600;white-space:nowrap}
.ul2{margin-top:12px;padding-left:18px;font-size:15px;line-height:1.55;color:var(--body);display:flex;flex-direction:column;gap:10px}.ul2 b{color:var(--ink)}
.hot{color:var(--bad)}
</style>'''
TODAY='<svg width="0" height="0" style="position:absolute"><symbol id="today" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></symbol><symbol id="arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol></svg>'
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Payouts</title><!--V2CSS--><!--PCSS-->'+N['CSS']+N['CSSN']+CSSP+'</head><body><!--SPRITE-->'+TODAY+''.join(G)+'</body></html>'
open(os.path.join(D,'pay.html'),'w').write(html);print('ok')
