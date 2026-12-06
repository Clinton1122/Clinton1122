# Akila 6 Dec, comments 03-05: provider documents in LKR only, one LKR total per payout, VAT responsibility made obvious.
import os
D=os.path.dirname(os.path.abspath(__file__))
R={'GBP':393.50,'EUR':328.10,'USD':301.25,'AUD':198.40}
SYM={'GBP':'£','EUR':'€','USD':'US$','AUD':'A$'}
def f(x,d=2):
    s=f'{abs(x):,.{d}f}';return ('−' if x<0 else '')+s
# bookings: ref, listing, date, guest, payout, currency, partner price in LKR
B=[('CNE71224410','Kandy temple and tea','8 Sep','Lena Fischer','00151','GBP',42294),
   ('CNE71225032','Galle Fort walk','12 Sep','Mark Silva','00158','EUR',15105),
   ('CNE71226118','Sigiriya sunrise climb','18 Sep','Lucas Martin','00165','USD',84448),
   ('CNE71228311','Kandy temple and tea','21 Sep','Sophie Martin','00172','EUR',42175),
   ('CNE71228102','Sigiriya sunrise climb','22 Sep','Arjun Mehta','00172','AUD',84350),
   ('CNE71230415','Pidurangala sunset hike','23 Sep','Daniel Okafor','00172','USD',30125),
   ('CNE71231977','Pidurangala sunset hike','27 Sep','Aiko Tanaka','00175','EUR',15060)]
def split(p):
    v=round(p*.18,2);c=round(p*.10,2);h=round(v*.0442,2);return v,c,h,round(p+v-c-h,2)
BK=[b+split(b[6]) for b in B]
# refunds: ref, who, what, payout taken, currency, share of you-receive, or explicit
def rec(ref):return [x for x in BK if x[0]==ref][0]
noah=split(84448)  # August booking, full refund after payout
RF=[('CNE71226118','Sigiriya · Lucas Martin','Cancelled inside policy, 50%','00165','USD',.5,rec('CNE71226118')),
    ('CNE71230415','Pidurangala · Daniel Okafor','You agreed 50%','00172','USD',.5,rec('CNE71230415')),
    ('CNE71225032','Galle Fort walk · Mark Silva','Our team, goodwill, 50%','00172','EUR',.5,rec('CNE71225032')),
    ('CNE71227290','Sigiriya · Noah Fernando','You cancelled, full refund (August trip)','00175','USD',1.0,('CNE71227290','','','','','USD',84448)+noah)]
def rparts(r):
    k=r[5];bk=r[6];p,v,c,h,y=bk[6],bk[7],bk[8],bk[9],bk[10]
    return round(p*k,2),round(v*k,2),round(c*k,2),round(h*k,2),round(y*k,2)
PAY=[('00151','Fri 11 Sep'),('00158','Tue 15 Sep'),('00165','Tue 22 Sep'),('00172','Fri 25 Sep'),('00175','Tue 29 Sep')]
def payout(pid):
    cur={}
    for b in BK:
        if b[4]==pid: cur.setdefault(b[5],[0,0,[] ,[]]);cur[b[5]][0]+=b[10];cur[b[5]][2].append(b[0])
    for r in RF:
        if r[3]==pid: cur.setdefault(r[4],[0,0,[],[]]);cur[r[4]][1]+=rparts(r)[4];cur[r[4]][3].append(r[0])
    return cur
tot_price=sum(b[6] for b in BK);tot_vat=sum(b[7] for b in BK);tot_com=sum(b[8] for b in BK);tot_vh=sum(b[9] for b in BK);tot_rec=sum(b[10] for b in BK)
rv=[rparts(r) for r in RF]
ref_rec=sum(x[4] for x in rv);ref_vat=sum(x[1] for x in rv);ref_com=sum(x[2] for x in rv);ref_vh=sum(x[3] for x in rv)
vat_net=tot_vat-ref_vat
paid=0;carry=0;PROWS=''
for pid,dt in PAY:
    cur=payout(pid);net=sum(a-b for a,b,_,_ in cur.values())
    tags=''.join(f'<span class="cur">{k}</span>' for k in cur)
    refs='<br>'.join(f'CN-P26-{pid}-{k}' for k,v in cur.items() if v[0]-v[1]>0) or '–'
    rft=sum(v[1] for v in cur.values())
    if net<0: PROWS+=f'<tr><td><b>CN-P26-{pid}</b><small>{dt}</small></td><td>{tags}</td><td class="rf">{f(-rft)}</td><td>0.00<small>{f(net)} carried to October</small></td><td>–</td></tr>';carry=net
    else: PROWS+=f'<tr><td><b>CN-P26-{pid}</b><small>{dt}</small></td><td>{tags}</td><td class="{"rf" if rft else ""}">{f(-rft) if rft else "–"}</td><td><b>{f(net)}</b></td><td class="refs">{refs}</td></tr>';paid+=net
print('paid',paid,'carry',carry,'vat',vat_net)
LOGO='<!--LOGO-->'
CO='<div class="co">Ceylon Nooks Pty Ltd<br>ABN 27 687 045 101<br>Toowoomba QLD 4350, Australia<br>support@ceylonnooks.com · ceylonnooks.com</div>'
def top(title,badge,meta):
    m=''.join(f'<span>{a}</span><b>{b}</b>' for a,b in meta)
    bd=f'<span class="badge">{badge}</span>' if badge else ''
    return f'<div class="bar"></div><div class="dh">{LOGO}{CO}</div><div class="tt"><div><h1>{title}</h1>{bd}</div><div class="meta">{m}</div></div>'
PARTNER='<div><span class="lab">Partner</span><b>Arkam Sahdi Tours (Pvt) Ltd</b><br>VAT Reg. No. 114582367-7000<br>No. 12, Sigiriya Road, Dambulla 21100, Sri Lanka</div>'
def foot(name,page):return f'<div class="pf"><span>{name} · Arkam Sahdi Tours · P-00418</span><span>{page}</span></div>'
VATBOX=lambda amt,when:f'''<div class="vat"><div class="vi">!</div><div><span class="lab">Your VAT · {when}</span><div class="va">LKR {f(amt)}</div><p><b>You must declare this VAT and pay it to the Inland Revenue Department (IRD).</b> Travellers paid it to you through Ceylon Nooks, under your own VAT registration. We collect it as your payment agent and pass it on in full in your payouts. We don't pay it to the IRD for you.</p></div></div>'''
CSS='''<style>
.doc4{width:900px;min-height:1273px;background:#fff;color:#1D1D1F;padding:0 64px 56px;position:relative;font-size:13px;display:flex;flex-direction:column}
.doc4 .bar{height:8px;background:var(--pri);margin:0 -64px 40px}
.doc4 .dh{display:flex;justify-content:space-between;align-items:flex-start}
.doc4 .dh svg{height:28px;width:auto}
.doc4 .co{text-align:right;font-size:11.5px;color:#71717A;line-height:1.55}
.doc4 .tt{display:flex;justify-content:space-between;align-items:flex-start;margin-top:40px;padding-bottom:22px;border-bottom:1px solid #E7E5E4}
.doc4 h1{font-family:var(--h);font-size:30px;letter-spacing:-.5px}
.doc4 .badge{display:inline-block;margin-top:8px;background:var(--pri);color:#fff;font-size:11px;font-weight:800;letter-spacing:.3px;padding:4px 9px;border-radius:4px;text-transform:uppercase}
.doc4 .meta{display:grid;grid-template-columns:auto auto;gap:6px 36px;font-size:12.5px;text-align:right}
.doc4 .meta span{color:#71717A;text-align:left}
.doc4 .lab{display:block;font-size:10.5px;font-weight:800;letter-spacing:.5px;text-transform:uppercase;color:#71717A;margin-bottom:4px}
.doc4 .who2{display:grid;grid-template-columns:1fr 1fr;gap:24px;padding:18px 0;border-bottom:1px solid #E7E5E4;line-height:1.55}
.doc4 h2{font-size:15px;font-weight:800;margin-top:26px}
.doc4 .sub{font-size:12px;color:#71717A;margin-top:3px;line-height:1.5}
.doc4 .sum5{display:grid;grid-template-columns:repeat(5,1fr);margin-top:22px;border-top:3px solid var(--pri);background:#FDF3EE}
.doc4 .sum5 div{padding:14px 14px 16px}
.doc4 .sum5 span{display:block;font-size:11px;color:#71717A;font-weight:700}
.doc4 .sum5 b{display:block;font-size:16px;margin-top:6px;font-variant-numeric:tabular-nums}
.doc4 .sum5 div.k{background:#1D1D1F;color:#fff}.doc4 .sum5 div.k span{color:#D4D4D8}
.doc4 .vat{display:grid;grid-template-columns:40px 1fr;gap:14px;margin-top:20px;padding:18px 20px;border:2px solid #B45309;background:#FFFBEB;border-radius:10px}
.doc4 .vat .vi{width:32px;height:32px;border-radius:50%;background:#B45309;color:#fff;font-weight:900;display:grid;place-items:center;font-size:17px}
.doc4 .vat .lab{color:#92400E}
.doc4 .vat .va{font-size:24px;font-weight:800;font-variant-numeric:tabular-nums;color:#1D1D1F}
.doc4 .vat p{font-size:12.5px;color:#44403C;line-height:1.55;margin-top:6px}
.doc4 .vat p b{color:#1D1D1F}
.doc4 table{width:100%;border-collapse:collapse;margin-top:10px;font-size:12.5px;font-variant-numeric:tabular-nums}
.doc4 th{text-align:right;font-size:11px;font-weight:800;color:#1D1D1F;background:#FDF3EE;padding:9px 8px;border-bottom:1.5px solid var(--pri)}
.doc4 td{text-align:right;padding:9px 8px;border-bottom:1px solid #EEECEA;vertical-align:top;color:#3F3F46}
.doc4 th:first-child,.doc4 td:first-child{text-align:left}
.doc4 td b{color:#1D1D1F}.doc4 td small{display:block;font-size:11px;color:#71717A;margin-top:1px}
.doc4 td.rf{color:#B91C1C}
.doc4 td.refs{font-size:11px;color:#52525B;line-height:1.6}
.doc4 tr.tot td{border-bottom:0;border-top:1.5px solid #1D1D1F;font-weight:800;color:#1D1D1F}
.doc4 .cur{display:inline-block;font-size:10.5px;font-weight:800;padding:2px 6px;border-radius:4px;background:#F4F4F5;color:#3F3F46;margin-left:3px}
.doc4 .note{margin-top:22px;padding:14px 16px;border-left:3px solid var(--pri);background:#FAFAF9;font-size:11.5px;color:#57534E;line-height:1.6}
.doc4 .note b{color:#1D1D1F}
.doc4 .kvl{margin-top:8px}
.doc4 .kvl div{display:grid;grid-template-columns:220px 1fr;padding:9px 0;border-bottom:1px solid #EEECEA;font-size:12.5px}
.doc4 .kvl span{color:#71717A}
.doc4 .pf{margin-top:auto;padding-top:14px;border-top:1px solid #E7E5E4;display:flex;justify-content:space-between;font-size:10.5px;color:#A1A1AA}
.doc4 .xch{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:10px}
.doc4 .xch div{border:1px solid #E7E5E4;border-radius:8px;padding:12px 14px}
.doc4 .xch b{display:block;font-size:15px;margin-top:4px}
.doc4 .xch small{display:block;font-size:11px;color:#71717A;margin-top:3px}
.doc4 .rt{display:flex;justify-content:flex-end;gap:40px;margin-top:6px;font-size:12.5px}
</style>'''
F=[]
# D1 statement page 1
F.append(f'''<div class="fig-frame doc4" id="d1" data-name="P8.6 · Monthly statement PDF · page 1 · LKR only, VAT box">
{top('Monthly statement','',[('Period','1 to 30 Sep 2026'),('Issued','1 Oct 2026'),('Statement','ST-2609-00418'),('Currency','LKR')])}
<div class="who2">{PARTNER}<div><span class="lab">This month</span><b>{len(BK)} completed bookings</b><br>{len(RF)} refunds · 4 payouts sent<br>LKR {f(-carry)} carried to October</div></div>
<div class="sum5"><div><span>Your prices</span><b>{f(tot_price)}</b></div><div><span>VAT collected for you</span><b>{f(tot_vat)}</b></div><div><span>Commission and VAT handling</span><b>{f(-(tot_com+tot_vh))}</b></div><div><span>Refunds, your share</span><b>{f(-ref_rec)}</b></div><div class="k"><span>Paid to your bank</span><b>{f(paid)}</b></div></div>
{VATBOX(vat_net,'September 2026')}
<h2>Payouts in September</h2>
<p class="sub">One line per payout, in LKR. Each payout can combine several currencies, depending on what travellers paid in. Each currency is converted straight to LKR and sent as its own transfer, with its own reference. Open the payout in your dashboard, or its remittance, to see each conversion.</p>
<table><tr><th>Payout</th><th>Travellers paid in</th><th>Refunds taken, LKR</th><th>Paid to your bank, LKR</th><th>Reference on your bank statement</th></tr>{PROWS}
<tr class="tot"><td>Paid to your bank in September</td><td></td><td></td><td>{f(paid)}</td><td></td></tr></table>
<div class="note"><b>How it adds up.</b> Your prices LKR {f(tot_price)} + VAT LKR {f(tot_vat)} − commission (10% of your price) LKR {f(tot_com)} − VAT handling (4.42% of the VAT) LKR {f(tot_vh)} − your share of refunds LKR {f(ref_rec)} = LKR {f(tot_rec-ref_rec)}. Paid LKR {f(paid)}; LKR {f(-carry)} is still to come off October's first payout. There's no transfer fee. This statement isn't a tax invoice: our commission and VAT handling fee are on invoice INV-2609-00418.</div>
{foot('Monthly statement ST-2609-00418','Page 1 of 2')}</div>''')
brow=''.join(f'<tr><td><b>{b[0]}</b><small>{b[1]} · {b[2]} · {b[3]}</small></td><td><span class="cur">{b[5]}</span></td><td>{b[4]}</td><td>{f(b[6])}</td><td>+{f(b[7])}</td><td>{f(-b[8])}</td><td>{f(-b[9])}</td><td><b>{f(b[10])}</b></td></tr>' for b in BK)
rrow=''.join(f'<tr><td><b>{r[0]}</b><small>{r[1]}</small></td><td><span class="cur">{r[4]}</span></td><td style="text-align:left">{r[2]}</td><td>CN-P26-{r[3]}</td><td>{f(-x[1])}</td><td class="rf">{f(-x[4])}</td></tr>' for r,x in zip(RF,rv))
F.append(f'''<div class="fig-frame doc4" id="d2" data-name="P8.6 · Monthly statement PDF · page 2 · bookings and refunds in LKR">
<div class="bar"></div><div class="dh">{LOGO}<div class="co"><b style="color:#1D1D1F">Monthly statement · September 2026</b><br>ST-2609-00418 · Arkam Sahdi Tours · P-00418</div></div>
<h2 style="margin-top:34px">Bookings in September</h2>
<p class="sub">In LKR, as converted for your payout. "Paid in" is the currency the traveller paid. Shortened to 7 bookings for this example.</p>
<table><tr><th>Booking</th><th>Paid in</th><th>Payout</th><th>Your price</th><th>VAT, yours to pay</th><th>Commission</th><th>VAT handling</th><th>You receive</th></tr>{brow}
<tr class="tot"><td>Total</td><td></td><td></td><td>{f(tot_price)}</td><td>+{f(tot_vat)}</td><td>{f(-tot_com)}</td><td>{f(-tot_vh)}</td><td>{f(tot_rec)}</td></tr></table>
<h2>Refunds and cancellations</h2>
<p class="sub">Your share of each refund: the part of your price and its VAT that went back to the traveller, less the commission and VAT handling on that part. Taken from the payout shown. The VAT refunded lowers the VAT you owe.</p>
<table><tr><th>Booking</th><th>Paid in</th><th>What happened</th><th>Taken in</th><th>VAT refunded</th><th>Your share, LKR</th></tr>{rrow}
<tr class="tot"><td>Refunds and cancellations</td><td></td><td></td><td></td><td>{f(-ref_vat)}</td><td>{f(-ref_rec)}</td></tr></table>
<h2>Your VAT for September</h2>
<div class="kvl"><div><span>VAT collected on bookings</span><b>LKR {f(tot_vat)}</b></div><div><span>Less VAT refunded to travellers</span><b>− LKR {f(ref_vat)}</b></div><div><span>VAT to declare and pay the IRD</span><b>LKR {f(vat_net)}</b></div></div>
<div class="note"><b>You must declare and pay this VAT to the IRD.</b> Use this page for your VAT return. Travellers also paid a 10% platform fee to Ceylon Nooks; it isn't taken from your earnings. An annual summary is issued each January for your income tax return. Questions? Message us from your partner dashboard and quote ST-2609-00418.</div>
{foot('Monthly statement ST-2609-00418','Page 2 of 2')}</div>''')
# D3 remittance for 00172
pid='00172';cur=payout(pid)
bk72=[b for b in BK if b[4]==pid];rf72=[(r,x) for r,x in zip(RF,rv) if r[3]==pid]
xch=''
for k,(a,b,_,_) in cur.items():
    n=a-b;xch+=f'<div><span class="lab">{k} transfer · CN-P26-{pid}-{k}</span><b>LKR {f(n)}</b><small>{SYM[k]}{f(n/R[k])} at 1 {k} = {R[k]:.2f} LKR</small></div>'
net72=sum(a-b for a,b,_,_ in cur.values())
v72=sum(b[7] for b in bk72)-sum(x[1] for r,x in rf72)
b72=''.join(f'<tr><td><b>{b[0]}</b><small>{b[1]} · {b[2]} · {b[3]}</small></td><td><span class="cur">{b[5]}</span></td><td>{f(b[6])}</td><td>+{f(b[7])}</td><td>{f(-b[8])}</td><td>{f(-b[9])}</td><td><b>{f(b[10])}</b></td></tr>' for b in bk72)
b72+=''.join(f'<tr><td><b>{r[0]}</b><small>Refund · {r[1]}</small></td><td><span class="cur">{r[4]}</span></td><td>{f(-x[0])}</td><td>{f(-x[1])}</td><td>+{f(x[2])}</td><td>+{f(x[3])}</td><td class="rf">{f(-x[4])}</td></tr>' for r,x in rf72)
F.append(f'''<div class="fig-frame doc4" id="d3" data-name="P8.9 · Payout remittance PDF · one payout, three currency transfers, VAT line">
{top('Payout remittance','Transfer sent',[('Payout','CN-P26-00172'),('Transfer date','Fri 25 Sep 2026'),('Partner ID','P-00418'),('Bookings','3 and 2 refunds')])}
<div class="who2">{PARTNER}<div><span class="lab">Bank details</span><b>Commercial Bank of Ceylon, account ending 4471</b><br>Paid in LKR · local transfer, no fee<br>3 transfers, one per currency</div></div>
<h2>Transfers to your bank</h2>
<p class="sub">Each currency travellers paid in is converted straight to LKR and sent as its own transfer. The reference shows on your bank statement.</p>
<div class="xch">{xch}</div>
<div class="rt"><span>Total paid to your bank</span><b style="font-size:16px">LKR {f(net72)}</b></div>
<h2>Bookings and refunds in this payout, LKR</h2>
<table><tr><th>Booking</th><th>Paid in</th><th>Your price</th><th>VAT, yours to pay</th><th>Commission</th><th>VAT handling</th><th>You receive</th></tr>{b72}
<tr class="tot"><td>Total</td><td></td><td></td><td>+{f(v72)}</td><td></td><td></td><td>{f(net72)}</td></tr></table>
{VATBOX(v72,'in this payout')}
<div class="note">Bookings are paid out once the trip has started. Payouts run every Tuesday and Friday. Commission and VAT handling are on your monthly invoice, so you can claim them as a business expense. No tax has been withheld from this payout.</div>
{foot('Payout remittance CN-P26-00172','Page 1 of 1')}</div>''')
# D4 invoice
F.append(f'''<div class="fig-frame doc4" id="d4" data-name="P8.10 · Commission invoice PDF · our fees only, VAT line">
{top('Invoice','Paid by deduction',[('Invoice','INV-2609-00418'),('Issued','1 Oct 2026'),('Period','1 to 30 Sep 2026'),('Partner ID','P-00418')])}
<div class="who2"><div><span class="lab">From</span><b>Ceylon Nooks Pty Ltd</b><br>ABN 27 687 045 101<br>Toowoomba QLD 4350, Australia</div><div><span class="lab">To</span><b>Arkam Sahdi Tours (Pvt) Ltd</b><br>VAT Reg. No. 114582367-7000<br>No. 12, Sigiriya Road, Dambulla 21100, Sri Lanka</div></div>
<h2>Our fees for September</h2>
<table><tr><th>Description</th><th style="text-align:left">Basis</th><th>Amount, LKR</th></tr>
<tr><td>Commission, {len(BK)} bookings</td><td style="text-align:left">10% of your prices, LKR {f(tot_price)}</td><td>{f(tot_com)}</td></tr>
<tr><td>VAT handling fee</td><td style="text-align:left">4.42% of VAT collected, LKR {f(tot_vat)}</td><td>{f(tot_vh)}</td></tr>
<tr><td>Less fees on refunds, {len(RF)} refunds</td><td style="text-align:left">Returned with your share of each refund</td><td class="rf">{f(-(ref_com+ref_vh))}</td></tr>
<tr><td>Tax on these fees</td><td style="text-align:left">Placeholder, to confirm with our accountant</td><td>0.00</td></tr>
<tr class="tot"><td>Invoice total</td><td></td><td>{f(tot_com+tot_vh-ref_com-ref_vh)}</td></tr>
<tr><td></td><td style="text-align:right">Already deducted from your payouts</td><td>{f(-(tot_com+tot_vh-ref_com-ref_vh))}</td></tr>
<tr><td></td><td style="text-align:right"><b>Balance due</b></td><td><b>0.00</b></td></tr></table>
<div class="vat" style="margin-top:26px"><div class="vi">!</div><div><span class="lab">Not on this invoice · your VAT for September</span><div class="va">LKR {f(vat_net)}</div><p><b>This invoice covers our fees only. The VAT travellers paid on your bookings is yours: you must declare it and pay it to the IRD.</b> The amount is on your monthly statement ST-2609-00418.</p></div></div>
<div class="note">No payment is needed. These fees were deducted from payouts CN-P26-00151, 00158, 00165 and 00172. Keep this invoice as evidence of a business expense.</div>
{foot('Invoice INV-2609-00418','Page 1 of 1')}</div>''')
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Partner documents</title><!--V2CSS--><!--PCSS-->'+CSS+'</head><body><!--SPRITE-->'+''.join(F)+'</body></html>'
open(os.path.join(D,'docs.html'),'w').write(html);print('ok')
