# Akila 7 Dec, A1.3 Finance: more periods, currency switch, clickable cards, money held vs owed, revenue after costs, currencies, what's coming, VAT payable, risk signals, take rate by month.
import os
D=os.path.dirname(os.path.abspath(__file__))
N={'__file__':os.path.join(D,'gen_nav.py')};exec(open(os.path.join(D,'gen_nav.py')).read().split('G=[]')[0],N)
nav=N['nav'];AN=N['AN'];topb=N['topb'];fr=N['fr']
months=[('Apr',14210,17.5),('May',15880,17.6),('Jun',16920,17.4),('Jul',20710,17.9),('Aug',31210,17.6),('Sep',26564,17.8)]
mx=max(v for _,v,_ in months)
bars=''.join(f'<div class="mb{" c" if m=="Sep" else ""}"><i style="height:{int(120*v/mx)}px"></i><b>{m}{" · to date" if m=="Sep" else ""}</b><span>{v:,}</span><em>{t}%</em></div>' for m,v,t in months)
cur=[('USD','US$28,410','US$41,200','301.25','+US$118'),('EUR','€14,880','€22,640','352.46','+US$64'),('GBP','£9,220','£11,900','393.50','−US$22'),('AUD','A$12,640','A$16,300','198.40','+US$41'),('CNY','¥18,300','¥24,000','41.60','+US$11'),('JPY','¥402,000','¥510,000','2.01','0')]
crow=''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>1 {a} = {d} LKR</td><td class="{"neg" if e.startswith("−") else ("pos" if e.startswith("+") else "")}">{e}</td></tr>' for a,b,c,d,e in cur)
def risk(tone,t,v,sub):return f'<div class="rk {tone}"><i></i><div><b>{t}</b><span>{sub}</span></div><strong>{v}</strong></div>'
body=topb.format(t='12:10 PM')+f'''<div class="pg">
 <div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end;gap:20px"><div><h1>Finance</h1><p><b>1 to 24 Sep, month to date</b>, compared with 1 to 24 Aug. Sample numbers.</p></div>
 <div style="display:flex;gap:10px;align-items:center"><div class="seg"><span>This week</span><span class="on">September</span><span>Last 90 days</span><span>More periods ▾</span></div><div class="seg cs"><span class="on">USD</span><span>AUD</span><span>LKR</span></div></div></div>
 <div class="hold">
  <div class="hl"><small>Money held vs money owed</small><div class="ratio">1.12×</div><span class="okt">Funds cover liabilities</span><p>Target: at least 1.05×. Shown in USD at today's rates; the money itself stays in its own currency.</p></div>
  <div class="hm"><div class="hbar"><div style="width:100%"><span>Held · US$76,620</span></div><div class="ow" style="width:89%"><span>Owed · US$68,411</span></div></div>
   <div class="hcols"><div><b>Held</b><div class="kv"><span>Airwallex wallets, 6 currencies</span><b>US$71,240</b></div><div class="kv"><span>Bank account, AUD</span><b>US$5,380</b></div></div>
   <div><b>Owed</b><div class="kv"><span>Partner payouts, trips not started</span><b>US$61,080</b></div><div class="kv"><span>VAT due to the IRD</span><b>US$4,781</b></div><div class="kv"><span>Refunds approved, not paid yet</span><b>US$2,140</b></div><div class="kv"><span>Open disputes</span><b>US$410</b></div></div></div>
   <div class="rec"><span>✓ Last reconciled Thu 24 Sep, 6:00 AM</span><span class="warn2">3 unmatched transactions</span><span class="link">Open the ledger</span></div></div>
 </div>
 <div class="kpis">
  <div class="kpi"><small>Booking value</small><b>US$148,930</b><span>612 bookings · <span class="dn">+11%</span> on 1–24 Aug</span></div>
  <div class="kpi act"><small>Ceylon Nooks revenue <em class="inch">In the chart</em></small><b>US$26,564</b><span><span class="dn">+9%</span> on 1–24 Aug · 17.8% take rate</span></div>
  <div class="kpi"><small>Refunded to travellers</small><b>US$6,412</b><span>4.1% of booking value</span></div>
  <div class="kpi"><small>Owed to partners</small><b>US$61,080</b><span>LKR 18.4m · trips not started · <span class="link">Payouts</span></span></div>
 </div>
 <p class="tip2">Tap a card to show it in the chart below. The selected card has a border and the "In the chart" label.</p>
 <div class="g2">
  <div style="display:flex;flex-direction:column;gap:16px">
   <div class="tbl"><div class="th3"><b>Revenue after costs</b><span>1–24 Sep, US$</span></div>
    <table class="at"><tr><th>Line</th><th>Amount</th><th>Of booking value</th></tr>
    <tr><td><b>Commission</b><small>on the partner's price</small></td><td>12,621</td><td>8.5%</td></tr>
    <tr><td><b>Platform fee</b><small>paid by travellers</small></td><td>12,621</td><td>8.5%</td></tr>
    <tr><td><b>VAT handling fee</b></td><td>1,004</td><td>0.7%</td></tr>
    <tr><td><b>Fees kept on refunds</b></td><td>318</td><td>0.2%</td></tr>
    <tr class="sumr"><td><b>Revenue</b></td><td><b>26,564</b></td><td><b>17.8%</b></td></tr>
    <tr><td><b>Payment processing</b><small>Airwallex card and wallet fees</small></td><td class="hot2">−3,276</td><td>2.2%</td></tr>
    <tr class="sumr"><td><b>Net revenue</b></td><td><b>23,288</b></td><td><b>15.6% net take rate</b></td></tr></table></div>
   <div class="tbl"><div class="th3"><b>Revenue by month, with take rate</b><span>US$ · revenue ÷ booking value</span></div><div class="mbars">{bars}</div>
    <p class="fn2">A flat take rate means growth came from more bookings. A rising one means a bigger cut per booking. A falling one means less per booking: discounts, commission changes or more refunds.</p></div>
  </div>
  <div style="display:flex;flex-direction:column;gap:16px">
   <div class="tbl"><div class="th3"><b>Needs action</b><span>Against target</span></div>
    {risk('bad','Payouts on hold','LKR 412,800','3 partners · missing or unverified bank details')}
    {risk('bad','Oldest refund in the queue','6 days','Target: decided within 3 days')}
    {risk('warn','Share of booking value from the top 5 partners','41%','Watch above 40% · limit 50%')}
    <div class="ontg"><b>On target</b><span>Chargeback ratio 0.0% (under 0.5%) · Disputes in progress 1, US$410 · Payment success at checkout 96.4% (over 95%) · Partners over 3% cancellations 2 (see Overview)</span></div></div>
   <div class="tbl"><div class="th3"><b>What's coming next</b><span>Confirmed bookings</span></div>
    <div class="nx"><div><small>Next 30 days</small><b>US$162,400</b><span>688 trips</span></div><div><small>Next 60 days</small><b>US$248,900</b><span>1,041 trips</span></div><div><small>Next 90 days</small><b>US$301,300</b><span>1,262 trips</span></div></div>
    <div class="kv" style="padding:12px 20px;border-top:1px solid var(--line)"><span>Payouts due in the next 14 days</span><b>LKR 9.8m · 4 payout days</b></div></div>
   <div class="tbl"><div class="th3"><b>VAT payable</b><span class="pill3">From when we register</span></div>
    <div class="kv" style="padding:12px 20px 4px"><span>Next IRD filing</span><b>Thu 15 Oct 2026</b></div><div class="kv" style="padding:4px 20px 14px"><span>Amount due, September</span><b>US$4,781 · LKR 1.44m</b></div>
    <p class="fn2" style="padding-top:0">VAT on our own fees only. VAT collected for partners is theirs to pay.</p></div>
  </div></div>
 <div class="tbl" style="margin-top:16px"><div class="th3"><b>Currencies</b><span>Held in each currency until it's transferred out. Never converted to USD first.</span></div>
  <table class="at"><tr><th>Currency</th><th>Held now</th><th>Transferred out, 1–24 Sep</th><th>Average rate used</th><th>FX gain or loss</th></tr>{crow}
  <tr class="sumr"><td><b>Total</b></td><td><b>US$71,240</b></td><td><b>US$118,960</b></td><td></td><td class="pos"><b>+US$212</b></td></tr></table>
  <p class="fn2">FX gain or loss compares the rate used for each transfer with the rate when the traveller paid. Each transfer's rate is in Payouts.</p></div>
</div>'''
G=[fr('f1','A1.3 · Finance · platform health and money · desktop',nav(AN,'Finance','Admin',('AL','Akila Liyanage'),'Admin'),body)]
G.append('''<div class="fig-frame pnf" id="f2" data-name="A1.4 · Finance · more periods and a custom range · menu" style="width:620px"><div class="pn2">
<div class="seg"><span>This week</span><span class="on">September</span><span>Last 90 days</span><span>More periods ▾</span></div>
<div class="menu2"><span>Last 6 months</span><span>Last 12 months</span><span>This year, 2026</span><span>Last year, 2025</span><span class="on">Custom range…</span></div>
<div class="cal2"><div class="rg"><div><small>From</small><b>1 Jul 2026</b></div><div><small>To</small><b>24 Sep 2026</b></div></div>
<div class="cmp"><span class="ck2 on"></span><span>Compare with the same days last period: <b>1 Apr to 24 Jun</b></span></div>
<div style="display:flex;gap:10px;justify-content:flex-end;margin-top:14px"><span class="btn sm">Cancel</span><span class="btn sm d">Apply</span></div></div>
<p class="fn2" style="padding:12px 0 0">Comparisons always use the same number of days. A period that hasn't ended is labelled "to date".</p>
</div></div>''')
CSSF='''<style>
.cs span{min-width:54px}
.hold{display:grid;grid-template-columns:300px 1fr;margin-top:22px;background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden}
.hl{background:#14261C;color:#fff;padding:22px 24px}.hl small{display:block;font-size:12.5px;font-weight:800;color:#B9D3C2}.hl .ratio{font-family:var(--h);font-size:56px;letter-spacing:-1px;margin-top:6px}.hl .okt{display:inline-block;background:#2E7D4F;padding:4px 10px;border-radius:999px;font-size:12.5px;font-weight:800}.hl p{font-size:12.5px;color:#B9D3C2;margin-top:12px;line-height:1.5}
.hm{padding:20px 24px}.hbar{display:flex;flex-direction:column;gap:6px}.hbar div{height:26px;border-radius:6px;background:#2E7D4F;display:flex;align-items:center;padding:0 10px}.hbar div.ow{background:#E7E1D8}.hbar span{font-size:12.5px;font-weight:800;color:#fff}.hbar .ow span{color:var(--ink)}
.hold .kv,.tbl .kv{display:flex;justify-content:space-between;gap:12px}.hold .kv span,.tbl .kv span{color:var(--body)}
.hcols{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:14px}.hcols>div>b{font-size:13px}.hcols .kv{font-size:13.5px;padding:6px 0}
.rec{display:flex;gap:18px;align-items:center;margin-top:12px;padding-top:12px;border-top:1px solid var(--line);font-size:13px;color:var(--ok);font-weight:700}.rec .warn2{color:#B45309}.rec .link{margin-left:auto}
.inch{font-style:normal;margin-left:8px;font-size:11px;font-weight:800;color:var(--pri);background:#FDF1EA;padding:2px 7px;border-radius:6px}
.tip2{font-size:12.5px;color:var(--mut);margin-top:8px}
.at tr.sumr td{border-top:1.5px solid var(--ink);color:var(--ink)}.hot2{color:var(--bad)!important}
.mbars{display:flex;align-items:flex-end;gap:10px;padding:16px 20px 6px;height:200px}.mb{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:3px;font-size:12px}.mb i{width:100%;background:var(--tint);border:1px solid #F6D9C9;border-radius:6px 6px 2px 2px}.mb.c i{background:repeating-linear-gradient(45deg,var(--pri),var(--pri) 6px,#F47C52 6px,#F47C52 12px);border-color:var(--pri)}.mb b{font-size:12px;margin-top:4px}.mb span{color:var(--body);font-variant-numeric:tabular-nums}.mb em{font-style:normal;font-weight:800;color:var(--ink)}
.fn2{font-size:12.5px;color:var(--mut);line-height:1.5;padding:10px 20px 16px}
.rk{display:grid;grid-template-columns:10px 1fr auto;gap:12px;align-items:center;padding:12px 20px;border-bottom:1px solid var(--line)}.rk i{width:10px;height:10px;border-radius:50%}.rk.bad i{background:var(--bad)}.rk.warn i{background:#D9A021}.rk b{display:block;font-size:14px}.rk span{font-size:12.5px;color:var(--mut)}.rk strong{font-size:15px}.rk.bad strong{color:var(--bad)}
.ontg{padding:12px 20px 14px;font-size:12.5px;color:var(--mut);line-height:1.5}.ontg b{display:block;color:var(--ok);font-size:13px}
.nx{display:grid;grid-template-columns:repeat(3,1fr);padding:14px 20px;gap:10px}.nx small{display:block;font-size:12px;color:var(--mut);font-weight:700}.nx b{display:block;font-family:var(--h);font-size:20px;margin-top:4px}.nx span{font-size:12px;color:var(--mut)}
.pill3{font-size:11.5px;font-weight:800;background:#FFF1A8;color:#5C4A00;padding:2px 8px;border-radius:6px}
td.pos{color:var(--ok)}td.neg{color:var(--bad)}
.pnf{background:var(--page)}.pn2{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px 24px}
.menu2{display:flex;flex-direction:column;width:240px;margin:8px 0 0 auto;border:1px solid var(--line);border-radius:12px;box-shadow:0 10px 30px rgba(0,0,0,.08);overflow:hidden}.menu2 span{padding:10px 14px;font-size:14px}.menu2 span.on{background:var(--tray);font-weight:800}
.cal2{margin-top:12px;border:1px solid var(--line);border-radius:14px;padding:14px 16px}.rg{display:grid;grid-template-columns:1fr 1fr;gap:10px}.rg div{border:1px solid var(--inp);border-radius:10px;padding:8px 12px}.rg small{display:block;font-size:11.5px;color:var(--mut)}.rg b{font-size:14.5px}
.cmp{display:flex;gap:10px;align-items:center;margin-top:12px;font-size:13.5px;color:var(--body)}.ck2{width:18px;height:18px;border-radius:4px;border:1.5px solid var(--inp)}.ck2.on{background:var(--ink);border-color:var(--ink)}
</style>'''
TODAY='<svg width="0" height="0" style="position:absolute"><symbol id="today" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></symbol></svg>'
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Finance</title><!--V2CSS--><!--PCSS-->'+N['CSS']+N['CSSN']+CSSF+'</head><body><!--SPRITE-->'+TODAY+''.join(G)+'</body></html>'
open(os.path.join(D,'fin.html'),'w').write(html);print('ok')
