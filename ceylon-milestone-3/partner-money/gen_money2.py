# Partner Money · Payouts and earnings (Akila 30 Nov: Tue/Fri, LKR first, per-currency transfers with references; no 'Ledger').
import os
D=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D,'gen_dash.py')).read().split('F=[]')[0])
from money_data import *
CSSM='''<style>
.pchips{display:flex;gap:6px;overflow:hidden;margin-top:12px}
.pchips span{flex:none;height:32px;padding:0 12px;border-radius:999px;border:1px solid var(--inp);font-size:13px;font-weight:700;display:flex;align-items:center;background:#fff}
.pchips span.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.mcards{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:14px}
.mcards>div{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px}
.mcards small{display:block;font-size:11.5px;font-weight:700;color:var(--mut)}.mcards b{display:block;font-family:var(--h);font-size:19px;margin-top:4px}.mcards span{font-size:12px;color:var(--mut)}
.mvat{margin-top:8px;padding:12px 14px;border-radius:14px;background:var(--warn-bg);border:1px solid #F1D79A}
.mvat b{display:block;font-size:13.5px;color:var(--ink)}.mvat span{font-size:12.5px;color:var(--body)}
.mrow{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin-top:8px}
.mrow.sel{border:2px solid var(--ink);padding:11px 13px}
.mrow b{display:block;font-size:14.5px}.mrow small{display:block;font-size:12px;color:var(--mut);margin-top:2px}.mrow .r{text-align:right}

.vatbox{display:flex;gap:12px;align-items:flex-start;margin-top:14px;padding:16px 18px;border-radius:16px;background:var(--warn-bg);border:1px solid #F1D79A;color:var(--warn)}
.vatbox b{color:var(--ink)}.vatbox p{margin:4px 0 0;font-size:14px;line-height:1.5;color:var(--body)}
.bars div.on i{background:var(--pri);border-color:var(--pri)}.bars div.on strong,.bars div.on em{color:var(--pri-t);font-weight:800}
.bars div{cursor:pointer}
.up{display:grid;grid-template-columns:1fr auto;gap:2px 10px;padding:14px 16px;border:1px solid var(--line);border-radius:14px;background:#fff;margin-top:8px}
.up.sel{border:2px solid var(--ink);padding:13px 15px}
.up b{font-size:15px}.up .a{font-weight:800;text-align:right}.up small{font-size:12.5px;color:var(--mut)}.up .s{font-size:12px;font-weight:800;color:var(--mut);text-align:right}
.est{display:inline-flex;height:22px;align-items:center;padding:0 8px;border-radius:6px;background:var(--neu-bg);color:var(--body);font-size:11.5px;font-weight:800}

.mg{display:grid;grid-template-columns:330px 1fr;gap:26px;margin-top:24px;align-items:start}
.ov{display:grid;grid-template-columns:1fr 1fr 1.6fr;gap:0;background:#fff;border:1px solid var(--line);border-radius:20px;margin-top:22px;overflow:hidden}
.ov>div{padding:20px 22px;border-left:1px solid var(--line)}.ov>div:first-child{border-left:0}
.ov small{display:block;font-size:12px;font-weight:800;color:var(--mut);letter-spacing:.3px;text-transform:uppercase}
.ov b{display:block;font-family:var(--h);font-size:28px;letter-spacing:-.5px;margin-top:6px}
.ov span{display:block;font-size:13px;color:var(--body);margin-top:4px}
.bars{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;align-items:end;height:92px;margin-top:10px}
.bars div{display:flex;flex-direction:column;justify-content:flex-end;height:100%}
.bars i{display:block;background:var(--tint);border:1px solid #F6D9C9;border-radius:6px 6px 2px 2px}
.bars em{font-style:normal;font-size:11.5px;font-weight:700;color:var(--mut);margin-top:6px;text-align:center}
.bars strong{font-size:11.5px;text-align:center;margin-bottom:4px;font-weight:800}
.pl2{display:flex;flex-direction:column;gap:8px}
.pi2{display:grid;grid-template-columns:1fr auto;gap:3px 12px;padding:14px 16px;border:1px solid var(--line);border-radius:16px;background:#fff}
.pi2 b{font-size:15px}.pi2 .a{font-weight:800;text-align:right}.pi2 small{font-size:12.5px;color:var(--mut)}.pi2 .s{text-align:right;font-size:12.5px;font-weight:800}
.pi2.sel{border:2px solid var(--ink);padding:13px 15px}
.pd2{background:#fff;border:1px solid var(--line);border-radius:22px;overflow:hidden}
.pd2 .top{padding:22px 24px;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;gap:16px;align-items:flex-start}
.pd2 .top h2{font-family:var(--h);font-size:24px;letter-spacing:-.4px}.pd2 .top p{font-size:13.5px;color:var(--mut);margin-top:4px}
.pd2 .big5{text-align:right}.pd2 .big5 b{display:block;font-family:var(--h);font-size:32px;letter-spacing:-.6px}.pd2 .big5 small{font-size:12.5px;color:var(--mut)}
.prog{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;padding:18px 24px 6px}
.prog div i{display:block;height:6px;border-radius:3px;background:var(--line)}
.prog div.d i{background:var(--ok)}.prog div.n i{background:var(--ink)}
.prog div b{display:block;font-size:13px;margin-top:8px}.prog div small{display:block;font-size:12px;color:var(--mut)}
.sec2{padding:16px 24px}
.sec2 h3{font-size:15px;font-weight:800;display:flex;justify-content:space-between}.sec2 h3 small{font-weight:600;color:var(--mut);font-size:13px}
table.tx{width:100%;border-collapse:collapse;margin-top:10px;font-size:14px}
table.tx th{text-align:right;font-size:12px;color:var(--mut);font-weight:700;padding:0 0 8px 10px;border-bottom:1px solid var(--line)}
table.tx th:first-child,table.tx td:first-child{text-align:left;padding-left:0}
table.tx td{text-align:right;padding:11px 0 11px 10px;border-bottom:1px solid var(--line);color:var(--body);font-variant-numeric:tabular-nums;vertical-align:top}
table.tx td b{color:var(--ink);white-space:nowrap}table.tx td small{display:block;font-size:12px;color:var(--mut)}
table.tx tr.t td{border-bottom:0;border-top:2px solid var(--ink);font-weight:800;color:var(--ink)}
table.tx .who{display:grid;grid-template-columns:40px 1fr;gap:10px;align-items:center;text-align:left}
table.tx .who img{width:40px;height:40px;border-radius:10px;object-fit:cover}
.cpill{display:inline-block;font-size:11.5px;font-weight:800;padding:2px 7px;border-radius:6px;background:var(--neu-bg);color:var(--body)}
.held{background:var(--warn-bg);color:var(--warn);border-radius:14px;padding:12px 14px;font-size:13.5px;line-height:1.5;margin-top:10px}
.held b{color:var(--warn)}
.foot{display:flex;justify-content:space-between;align-items:center;padding:16px 24px;border-top:1px solid var(--line);background:#FBFAF8;font-size:13.5px;color:var(--mut)}
.foot b{color:var(--ink)}
.trw{display:flex;justify-content:space-between;align-items:center;padding:12px 0;border-bottom:1px solid var(--line)}
.trw .l{display:flex;align-items:center;gap:10px}.trw .l b{font-size:15px}
.trw .r{text-align:right}.trw .r small{display:block;font-size:12px;color:var(--mut)}
</style>'''
bc=by_currency();order=['GBP','EUR','USD','AUD']
tl={c:r2(bc[c]*rate(c)) for c in order};TOT=r2(sum(tl.values()))
frm=' + '.join(f'{SYM[c]}{f(bc[c])}' for c in order)
trans=''.join(f'<tr><td><span class="cpill">{c}</span></td><td>{SYM[c]}{f(bc[c])}</td><td>1 {c} = {f(rate(c))}</td><td><b>LKR {f(tl[c])}</b></td><td><b>CN-P26-00172-{c}</b></td></tr>' for c in order)
trans+=f'<tr class="t"><td>Total</td><td></td><td></td><td>LKR {f(TOT)}</td><td>4 transfers</td></tr>'
bk=''
for n,t,d,a,p,c,img in B:
    L=lines(p);rc=cur(L['rec'],c)
    bk+=f'<tr><td><div class="who"><img src="@img:{img}:100" alt=""><span><b>{n}</b><small>{t} · {d} · {a} adult{"s" if a>1 else ""}</small></span></div></td><td><span class="cpill">{c}</span></td><td>{SYM[c]}{f(cur(p+L["vat"],c))}<small>price + VAT</small></td><td>−{SYM[c]}{f(r2(cur(p+L["vat"],c)-rc))}<small>commission + VAT fee</small></td><td><b>{SYM[c]}{f(rc)}</b></td><td><b>LKR {f(r2(rc*rate(c)))}</b></td></tr>'
for n,t,d,c,u,why,img in REF:
    bk+=f'<tr><td><div class="who"><img src="@img:{img}:100" alt=""><span><b>{n}</b><small>{t} · {d}</small><small style="color:var(--warn);font-weight:700">{why}</small></span></div></td><td><span class="cpill">{c}</span></td><td></td><td></td><td><b style="color:var(--bad)">−{SYM[c]}{f(-u)}</b></td><td><b style="color:var(--bad)">−LKR {f(r2(-u*rate(c)))}</b></td></tr>'
bk+=f'<tr class="t"><td>You receive</td><td></td><td></td><td></td><td></td><td>LKR {f(TOT)}</td></tr>'
VATLKR=r2(sum(r2(cur(lines(p)['vat'],c)*rate(c)) for n,t,d,a,p,c,img in B))
months=[('Oct',1184000),('Nov',942500),('Dec',610300),('Jan',305700),('Feb',120500)]
mx=max(v for _,v in months)
ONC=' class="on"'
def mkbars(sel=None): return ''.join(f'<div{ONC if m==sel else ""}><strong>{v/1000:,.0f}k</strong><i style="height:{int(60*v/mx)}px"></i><em>{m}</em></div>' for m,v in months)
bars=mkbars()
G=[]
G.append(frame('m1','Partner · Money · Payouts and earnings · desktop 1440',hd('Money','10:20 AM')+f'''
<div class="px-p" style="padding-top:32px;padding-bottom:64px">
 <div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px"><div><h1>Money</h1><p>Your next payout is on <b>Fri 25 Sep</b>: about <b>LKR {f(TOT,0)}</b>, paid in 4 currencies and sent to you as LKR.</p></div><div class="seg"><span class="on">Payouts</span><span>Statements</span><span>Bank details</span></div></div>
 <div class="ov"><div><small>Paid to you in September</small><b class="n">LKR 106,786</b><span>3 payouts so far</span></div><div><small>Next payout · Fri 25 Sep</small><b class="n">LKR {f(TOT,0)}</b><span>Estimate until it's released</span></div>
  <div><small>Coming up from confirmed bookings</small><div class="bars">{bars}</div><span>Released the first Tuesday or Friday after each trip starts. Estimates in LKR.</span></div></div>
 <div class="mg">
  <div class="pl2"><span class="lab" style="margin-bottom:2px">Payouts, every Tuesday and Friday</span>
   <div class="pi2 sel"><b>Fri 25 Sep</b><span class="a n">LKR {f(TOT)}</span><small>5 bookings · 1 refund · 4 currencies</small><span class="s" style="color:var(--info)">Scheduled</span></div>
   <div class="pi2"><b>Tue 22 Sep</b><span class="a n">LKR 45,267.14</span><small>1 booking · 1 refund</small><span class="s" style="color:var(--ok)">Paid</span></div>
   <div class="pi2"><b>Fri 18 Sep</b><span class="a n" style="color:var(--mut)">LKR 0.00</span><small>No trips started</small><span class="s" style="color:var(--mut)">Nothing to send</span></div>
   <div class="pi2"><b>Tue 15 Sep</b><span class="a n">LKR 16,176.48</span><small>1 booking</small><span class="s" style="color:var(--ok)">Paid</span></div>
   <div class="pi2"><b>Fri 11 Sep</b><span class="a n">LKR 45,342.19</span><small>1 booking</small><span class="s" style="color:var(--ok)">Paid</span></div>
   <span class="link" style="font-size:13.5px;margin-top:6px">Earlier payouts</span></div>
  <div class="pd2">
   <div class="top"><div><h2>Payout for Fri 25 Sep</h2><p>CN-P26-00172 · trips that started Tue 22 to Thu 24 Sep</p><p style="margin-top:6px">From {frm}</p></div><div class="big5"><b class="n">LKR {f(TOT)}</b><small>estimate, at the rates fixed when each booking was made</small></div></div>
   <div class="prog"><div class="d"><i></i><b>Trips started</b><small>Done · Tue 22 to Thu 24 Sep</small></div><div class="n"><i></i><b>Payout created</b><small>Fri 25 Sep</small></div><div><i></i><b>Sent to your bank</b><small>Fri 25 Sep</small></div><div><i></i><b>In your account</b><small>Within 1 business day</small></div></div>
   <div class="sec2"><h3>Transfers to your bank <small>one per currency your travellers paid in</small></h3><table class="tx"><tr><th>Currency</th><th>Amount</th><th>Rate, estimate</th><th>LKR</th><th>Reference on your bank statement</th></tr>{trans}</table></div>
   <div class="sec2"><h3>Bookings and refunds in this payout <small>in the currency each traveller paid</small></h3><table class="tx"><tr><th>Booking</th><th>Paid in</th><th>Booking value</th><th>Fees</th><th>You receive</th><th>LKR</th></tr>{bk}</table>
    <div class="held"><b>3 bookings are held</b> until their refund requests are settled: Daniel Okafor, Aisha Khan and Mei Tanaka. They go in the next payout after a decision.</div>
    <div class="vatbox"><svg class="i"><use href="#info"/></svg><div><b>VAT in this payout: LKR {f(VATLKR)}</b><p>This is VAT your travellers paid on your price. You're responsible for paying it to the Inland Revenue Department (IRD). Your monthly statement adds it up so you can file from one number.</p></div></div></div>
   <div class="foot"><span>To <b>Commercial Bank, ending 3307</b> · LKR is final once the payout is released</span><span class="link">Download as CSV</span></div>
  </div></div></div>'''))

upB=[('Laura Gomez','Kandy temple and tea country','Fri 2 Oct',1,150.09,'USD','kandy'),('Kenji Watanabe','Sigiriya sunrise climb','Sat 3 Oct',2,300.17,'USD','sigiriya')]
G.append(frame('m3','Partner · Money · Upcoming payouts · October selected · desktop 1440',hd('Money','10:20 AM')+f'''
<div class="px-p" style="padding-top:32px;padding-bottom:64px">
 <div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px"><div><h1>Money</h1><p>Showing <b>October</b>: payouts that will be created as these trips start. Every amount is an estimate until it's released.</p></div><div class="seg"><span class="on">Payouts</span><span>Statements</span><span>Bank details</span></div></div>
 <div class="ov"><div><small>Paid to you in September</small><b class="n">LKR 106,786</b><span>3 payouts so far</span></div><div><small>Next payout · Fri 25 Sep</small><b class="n">LKR {f(TOT,0)}</b><span>Estimate until it's released</span></div>
  <div><small>Coming up from confirmed bookings · tap a month</small><div class="bars">{mkbars('Oct')}</div><span>October selected. Released the first Tuesday or Friday after each trip starts.</span></div></div>
 <div class="mg">
  <div class="pl2"><span class="lab" style="margin-bottom:2px">October payouts, every Tuesday and Friday</span>
   <div class="up sel"><b>Fri 2 Oct</b><span class="a n">LKR 186,104</span><small>4 bookings</small><span class="s">Upcoming</span></div>
   <div class="up"><b>Tue 6 Oct</b><span class="a n">LKR 271,278</span><small>6 bookings</small><span class="s">Upcoming</span></div>
   <div class="up"><b>Fri 9 Oct</b><span class="a n">LKR 135,639</span><small>3 bookings</small><span class="s">Upcoming</span></div>
   <div class="up"><b>Tue 13 Oct</b><span class="a n">LKR 226,065</span><small>5 bookings</small><span class="s">Upcoming</span></div>
   <span class="link" style="font-size:13.5px;margin-top:6px">4 more in October</span><span class="link" style="font-size:13.5px;margin-top:6px">Back to recent payouts</span></div>
  <div class="pd2">
   <div class="top"><div><h2>Upcoming payout for Fri 2 Oct <span class="est">Estimate</span></h2><p>Trips starting Tue 29 Sep to Thu 1 Oct. Created when the trips start.</p></div><div class="big5"><b class="n">LKR 186,104</b><small>estimate, at the rates fixed when each booking was made</small></div></div>
   <div class="prog"><div class="n"><i></i><b>Trips start</b><small>Tue 29 Sep to Thu 1 Oct</small></div><div><i></i><b>Payout created</b><small>Fri 2 Oct</small></div><div><i></i><b>Sent to your bank</b><small>Fri 2 Oct</small></div><div><i></i><b>In your account</b><small>Within 1 business day</small></div></div>
   <div class="sec2"><h3>Bookings expected in this payout <small>confirmed bookings only</small></h3><table class="tx"><tr><th>Booking</th><th>Trip</th><th>Paid in</th><th>You receive, estimate</th></tr>
    <tr><td><div class="who"><img src="@img:pidurangala:100" alt=""><span><b>Sophie Martin</b><small>Pidurangala sunset hike · 2 adults</small></span></div></td><td>Tue 29 Sep</td><td><span class="cpill">EUR</span></td><td><b>LKR 30,213</b></td></tr>
    <tr><td><div class="who"><img src="@img:sigiriya:100" alt=""><span><b>Arjun Mehta</b><small>Sigiriya sunrise climb · 2 adults</small></span></div></td><td>Wed 30 Sep</td><td><span class="cpill">USD</span></td><td><b>LKR 90,426</b></td></tr>
    <tr><td><div class="who"><img src="@img:kandy-temple:100" alt=""><span><b>Chloe Dubois</b><small>Kandy temple and tea country · 1 adult</small></span></div></td><td>Wed 30 Sep</td><td><span class="cpill">EUR</span></td><td><b>LKR 45,215</b></td></tr>
    <tr><td><div class="who"><img src="@img:pidurangala:100" alt=""><span><b>Noah Williams</b><small>Pidurangala sunset hike · 1 adult</small></span></div></td><td>Thu 1 Oct</td><td><span class="cpill">AUD</span></td><td><b>LKR 20,250</b></td></tr>
    <tr class="t"><td>Expected total</td><td></td><td></td><td>LKR 186,104</td></tr></table>
    <div class="held">Estimates change if a booking is cancelled or refunded before its trip starts. Booking requests you haven't accepted yet aren't counted.</div></div>
  </div></div></div>'''))

G.append(phone('m4','Partner · Money · payouts overview · phone 390',f'''<div class="phd"><!--LOGOSM--><span class="sp" style="flex:1"></span><span class="icb" style="width:36px;height:36px"><svg class="i s"><use href="#bell"/></svg></span></div>
<div class="zph" style="padding-bottom:20px"><div class="hi">Money</div>
<div class="pchips" style="margin-top:10px"><span class="on">Payouts</span><span>Statements</span><span>Bank details</span></div>
<div class="pchips" style="margin-top:8px"><span>Aug</span><span class="on">Sep</span><span>Oct · upcoming</span><span>Nov</span><span>Dec</span></div>
<div class="mcards"><div><small>Next payout · Fri 25 Sep</small><b class="n">LKR {f(TOT,0)}</b><span>Estimate</span></div><div><small>Paid in September</small><b class="n">LKR 106,786</b><span>3 payouts</span></div></div>
<div class="mvat"><b>VAT to pay the IRD · September</b><span>LKR 45,301 so far. It's included in your payouts.</span></div>
<div class="zh2" style="margin-top:16px">Payouts, every Tuesday and Friday</div>
<div class="mrow sel"><div><b>Fri 25 Sep</b><small>5 bookings · 1 refund · 4 currencies</small></div><div class="r"><b class="n">LKR {f(TOT,0)}</b><small style="color:var(--info)">Scheduled</small></div></div>
<div class="mrow"><div><b>Tue 22 Sep</b><small>1 booking · 1 refund</small></div><div class="r"><b class="n">LKR 45,267</b><small style="color:var(--ok)">Paid</small></div></div>
<div class="mrow"><div><b>Fri 18 Sep</b><small>No trips started</small></div><div class="r"><b class="n" style="color:var(--mut)">LKR 0</b><small>Nothing to send</small></div></div>
<div class="mrow"><div><b>Tue 15 Sep</b><small>1 booking</small></div><div class="r"><b class="n">LKR 16,176</b><small style="color:var(--ok)">Paid</small></div></div>
<div style="font-size:12.5px;color:var(--mut);margin-top:10px">Tap a payout to see each transfer and its bank reference.</div>
</div>'''+tb('More')))
G.append(phone('m2','Partner · Money · Payout detail · phone 390',f'''<div class="pgh"><svg class="i bkk"><use href="#arrow"/></svg>Payout for Fri 25 Sep</div>
<div class="zph"><span class="lab">Scheduled · estimate</span><div style="font-family:var(--h);font-size:32px;font-weight:700;letter-spacing:-.6px;margin-top:4px" class="n">LKR {f(TOT)}</div>
<div style="font-size:13px;color:var(--mut);margin-top:4px">From {frm}</div>
<div class="prog" style="padding:14px 0 4px;grid-template-columns:repeat(4,1fr)"><div class="d"><i></i><b style="font-size:11.5px">Started</b></div><div class="n"><i></i><b style="font-size:11.5px">Created</b></div><div><i></i><b style="font-size:11.5px">Sent</b></div><div><i></i><b style="font-size:11.5px">In account</b></div></div>
<div class="zh2" style="margin-top:14px">Transfers · reference on your bank statement</div>
'''+''.join(f'<div class="trw"><div class="l"><span class="cpill">{c}</span><b>LKR {f(tl[c])}</b></div><div class="r"><small>{SYM[c]}{f(bc[c])}</small><small>CN-P26-00172-{c}</small></div></div>' for c in order)+'''
<div class="held" style="font-size:12.5px"><b>3 bookings held</b> until their refunds are settled.</div>
</div>'''+tb('More')))
ICONS='''<svg width="0" height="0" style="position:absolute"><symbol id="today" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></symbol><symbol id="arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol><symbol id="hour" viewBox="0 0 24 24"><path d="M7 3h10M7 21h10M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9"/></symbol><symbol id="info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></symbol></svg>'''
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Money</title><!--V2CSS--><!--PCSS-->'+CSS+CSSM+'</head><body><!--SPRITE-->'+ICONS+''.join(G)+'</body></html>'
open(os.path.join(D,'money2.html'),'w').write(html);print('TOT',TOT)
