# Items 3+4 (29 Nov call): sidebar navigation option, admin overview with KPIs, admin payout review. Partner Today in the sidebar shell for comparison.
import os
D=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D,'gen_dash.py')).read().split('F=[]')[0])
CSSN='''<style>
.shell{display:grid;grid-template-columns:248px 1fr;min-height:100%}
.side{background:#fff;border-right:1px solid var(--line);padding:18px 14px;display:flex;flex-direction:column;gap:2px}
.side .lg2{display:flex;align-items:center;gap:10px;padding:4px 8px 16px}
.side .lg2 svg{height:24px;width:auto}
.side .lg2 span{font-size:12.5px;font-weight:700;color:var(--mut);padding-left:10px;border-left:1px solid var(--line)}
.side .grp{font-size:11.5px;font-weight:800;color:var(--mut);letter-spacing:.4px;text-transform:uppercase;padding:14px 10px 6px}
.side a{display:flex;align-items:center;gap:10px;height:40px;padding:0 10px;border-radius:10px;font-size:14.5px;font-weight:600;color:var(--body);text-decoration:none}
.side a svg{color:var(--mut)}
.side a.on{background:var(--tray);color:var(--ink);font-weight:800}
.side a.on svg{color:var(--pri)}
.side a em{margin-left:auto;font-style:normal;min-width:20px;height:20px;padding:0 6px;border-radius:999px;background:var(--pri);color:#fff;font-size:11px;font-weight:800;display:grid;place-items:center}
.side .who4{margin-top:auto;display:flex;align-items:center;gap:10px;padding:12px 8px 0;border-top:1px solid var(--line);font-size:13.5px}
.side .who4 b{display:block}.side .who4 small{display:block;color:var(--mut);font-size:12px}
.mainc{background:var(--page)}
.topb{height:64px;background:#fff;border-bottom:1px solid var(--line);display:flex;align-items:center;gap:12px;padding:0 32px}
.topb .srch{display:flex;align-items:center;gap:8px;height:40px;width:420px;padding:0 14px;border:1px solid var(--inp);border-radius:12px;font-size:14px;color:var(--mut)}
.pg{padding:28px 32px 48px}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:22px}
.kpi{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px 20px}
.kpi small{display:block;font-size:12.5px;font-weight:700;color:var(--mut)}
.kpi b{display:block;font-family:var(--h);font-size:30px;letter-spacing:-.5px;margin-top:6px}
.kpi span{display:block;font-size:13px;color:var(--body);margin-top:4px}
.kpi span span{display:inline;margin:0}
table.at td{white-space:nowrap}table.at td:first-child{white-space:normal}
.kpi .up{color:var(--bad);font-weight:700}.kpi .dn{color:var(--ok);font-weight:700}
.kpi.act{border:2px solid var(--pri);padding:17px 19px}
.g2{display:grid;grid-template-columns:1.5fr 1fr;gap:16px;margin-top:16px;align-items:start}
.tbl{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden}
.tbl .th3{padding:16px 20px;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;align-items:baseline}
.tbl .th3 b{font-size:16px}.tbl .th3 span{font-size:13px;color:var(--mut)}
table.at{width:100%;border-collapse:collapse;font-size:14px}
table.at th{text-align:right;font-size:12px;color:var(--mut);font-weight:700;padding:10px 14px;border-bottom:1px solid var(--line);background:#FBFAF8}
table.at th:first-child,table.at td:first-child{text-align:left}
table.at td{text-align:right;padding:12px 14px;border-bottom:1px solid var(--line);color:var(--body);font-variant-numeric:tabular-nums}
table.at td b{color:var(--ink)}table.at td small{display:block;font-size:12px;color:var(--mut)}
table.at td.hot{color:var(--bad);font-weight:800}
.queue div{display:grid;grid-template-columns:1fr auto;gap:2px 10px;padding:12px 20px;border-bottom:1px solid var(--line)}
.queue b{font-size:14.5px}.queue small{font-size:12.5px;color:var(--mut)}.queue .t{font-weight:800;text-align:right}
.trend{display:flex;align-items:flex-end;gap:6px;height:80px;padding:12px 20px 4px}
.trend i{flex:1;background:var(--tint);border:1px solid #F6D9C9;border-radius:4px 4px 1px 1px}
.trend i.c{background:var(--pri);border-color:var(--pri)}
.wal{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:20px}
.wal>div{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px}
.wal small{display:block;font-size:12.5px;font-weight:800;color:var(--mut)}
.wal b{display:block;font-family:var(--h);font-size:24px;margin-top:6px}
.wal .kv4{display:flex;justify-content:space-between;font-size:13px;color:var(--body);padding-top:6px}
.wal .kv4 b{font-family:var(--t);font-size:13px;margin:0;color:var(--ink)}
.pipe{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:16px}
.pipe div{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 14px}
.pipe div.on{border:2px solid var(--ink);padding:11px 13px}
.pipe b{display:block;font-size:14px}.pipe span{display:block;font-size:12.5px;color:var(--mut);margin-top:2px}
.pipe strong{display:block;font-family:var(--h);font-size:20px;margin-top:6px}
.sample{display:inline-flex;height:22px;align-items:center;padding:0 8px;border-radius:6px;background:#FFF1A8;color:#5C4A00;font-size:11.5px;font-weight:800}
</style>'''
def nav(items,on,portal,who,sub):
    h=f'<div class="side"><div class="lg2"><!--LOGO--><span>{portal}</span></div>'
    for it in items:
        if isinstance(it,str):h+=f'<div class="grp">{it}</div>';continue
        i,n,c=it;cl=' class="on"' if n==on else '';em=f'<em>{c}</em>' if c else '';h+=f'<a{cl}><svg class="i"><use href="#{i}"/></svg>{n}{em}</a>'
    return h+f'<div class="who4"><span class="me">{who[0]}</span><div><b>{who[1]}</b><small>{sub}</small></div></div></div>'
PN=[('today','Today',''),'Work',('cal','Bookings','2'),('back','Refunds','2'),('chat','Messages','1'),'Your business',('compass','Listings',''),('wallet','Earnings and payouts',''),('user','Account','')]
AN=[('today','Overview',''),'Operations',('cal','Bookings',''),('back','Refunds and cancellations','7'),('chat','Messages','3'),'Partners and listings',('users','Partners',''),('list','Listings','1'),('doc','Policies','3'),('car','Transport',''),'Money',('cash','Finance',''),('wallet','Payouts','4'),('bank','Wallets',''),'People',('user','Travellers',''),('gear','Settings','')]
topb='<div class="topb"><span class="srch"><svg class="i s"><use href="#search"/></svg>Search bookings, partners, travellers</span><span class="sp" style="flex:1"></span><span class="slt"><svg class="i s"><use href="#clock"/></svg>Sri Lanka <b>{t}</b></span><span class="icb"><svg class="i"><use href="#bell"/></svg><span class="dot"></span></span></div>'
def fr(fid,name,side,body,h=None):
    return f'<div class="fig-frame screen" id="{fid}" data-name="{name}" style="width:1440px;background:var(--page)"><div class="shell">{side}<div class="mainc">{body}</div></div></div>\n'
G=[]
# S1 partner Today in sidebar shell
G.append(fr('s1','Navigation option B · Partner with a sidebar · Today · desktop 1440',nav(PN,'Today','Partner',('AS','Arkam Sahdi Tours'),'Partner'),topb.format(t='10:20 AM').replace('bookings, partners, travellers','bookings and travellers')+'''<div class="pg">
 <div class="pt"><h1>Good morning, Arkam</h1><p><b>4 things need you today.</b> Daniel's refund reply is due first, <span class="hot">in 9 h 45 m</span>.</p></div>
 <div class="zg" style="grid-template-columns:1fr 330px">
  <div><div class="zh2">Needs you</div>
   <div class="zneed hot"><div><span class="k2"><svg class="i s"><use href="#back"/></svg>Refund request</span><h3>Daniel Okafor asked for a refund</h3><p>Pidurangala sunset hike · Wed 23 Sep, 4:00 PM · 2 adults</p></div><div class="clk"><b>9 h 45 m</b><small>to reply, by 8:05 PM today</small><span class="btn p">Reply to Daniel</span></div></div>
   <div class="zneed"><div><span class="k2" style="color:var(--ink)"><svg class="i s"><use href="#cal"/></svg>New booking request</span><h3>Laura Gomez wants to book</h3><p>Kandy temple and tea country · Fri 2 Oct, 6:30 PM · 1 adult · about LKR 45,215</p></div><div class="clk"><b style="color:var(--ink)">10 h 45 m</b><small>to accept, by 9:05 PM today</small><span class="btn d">Accept or decline</span></div></div>
   <div class="zneed"><div><span class="k2"><svg class="i s"><use href="#back"/></svg>Refund request</span><h3>Aisha Khan asked for a refund</h3><p>Kandy temple and tea country · Wed 23 Sep, 6:30 PM · 2 adults</p></div><div class="clk"><b style="color:var(--ink)">11 h 20 m</b><small>to reply, by 9:40 PM today</small><span class="btn">Reply to Aisha</span></div></div>
   <div class="zneed"><div><span class="k2" style="color:var(--ink)"><svg class="i s"><use href="#chat"/></svg>Message</span><h3>Emma Walsh asked about pickup</h3><p>Sigiriya sunrise climb · Sat 26 Sep, 5:30 AM · "Can you collect us at 4:30 instead?"</p></div><div class="clk"><small>Sent 8:52 AM</small><span class="btn">Reply to Emma</span></div></div>
  </div>
  <div class="zside"><div class="zbox"><h3>Next payout</h3><div class="big2 n">LKR 373,012</div><p>Fri 25 Sep · 4 currencies · estimate until released.</p></div><div class="zbox"><h3>This week</h3><div class="kv"><span>Bookings</span><b>9</b></div><div class="kv"><span>Guests</span><b>21</b></div><div class="kv"><span>Rating</span><b>4.9 · 86 reviews</b></div></div></div>
 </div></div>'''))
# S2 admin overview KPIs
rows=[('Lanka Wild Safaris','Yala, 41 bookings','3','2','5','1 h 40 m',''),('Arkam Sahdi Tours','Sigiriya, 38 bookings','1','4','2','48 min',''),('Hill Country Rides','Ella, 33 bookings','2','1','9','3 h 05 m',''),('Old Town Walks','Galle, 18 bookings','0','3','1','35 min',''),('Trinco Dive Centre','Trincomalee, 22 bookings','0','2','0','1 h 10 m','')]
def RT(b,c):
    n=int(re.search(r'(\d+) bookings',b).group(1));r=int(c)/n*100;return f'{c} · {r:.1f}%',('hot' if r>3 else '')
import re
tr=''.join(f'<tr><td><b>{a}</b><small>{b}</small></td><td class="{RT(b,c)[1]}">{RT(b,c)[0]}</td><td>{d}</td><td>{e}</td><td>{f}</td><td><span class="link">Open</span></td></tr>' for a,b,c,d,e,f,h in rows)
G.append(fr('s2','Admin · Overview with KPIs · sidebar · desktop 1440',nav(AN,'Overview','Admin',('AL','Akila Liyanage'),'Admin'),topb.format(t='12:10 PM')+'''<div class="pg">
 <div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end"><div><h1>Overview</h1><p><b>7 refund requests</b> are open; 2 partners haven't replied in time. <b>4 payouts</b> are waiting for review before Fri 25 Sep.</p></div><div class="seg"><span>This week</span><span class="on">September</span><span>Last 90 days</span></div></div>
 <div class="kpis">
  <div class="kpi act"><small>Open refund requests</small><b>7</b><span>2 waiting on partners past their deadline</span></div>
  <div class="kpi"><small>Refunded to travellers</small><b>US$6,412</b><span><span class="up">+18%</span> on August · 4.1% of booking value</span></div>
  <div class="kpi"><small>Cancelled by partners after accepting</small><b>6</b><span>Ceylon Nooks lost US$412 in fees · <span class="up">+2</span> on August</span></div>
  <div class="kpi"><small>Average decision time</small><b>1.6 days</b><span>Target 2 to 3 days · <span class="dn">0.4 faster</span></span></div>
  <div class="kpi"><small>Bookings</small><b>612</b><span>US$148,930 booking value</span></div>
  <div class="kpi"><small>Declined within 24 hours</small><b>23</b><span>3.6% of requests · no ranking effect</span></div>
  <div class="kpi"><small>Cancelled by travellers, inside policy</small><b>41</b><span>5% fee kept: US$318</span></div>
  <div class="kpi"><small>Owed to partners</small><b>LKR 18.4m</b><span>Estimate, across 4 wallets · <span class="link">Payouts</span></span></div>
 </div>
 <div class="g2">
  <div class="tbl"><div class="th3"><b>Partners to watch</b><span>Last 90 days · cancelled after accepting, and the rate</span></div>
   <table class="at"><tr><th>Partner</th><th>Cancelled after accepting</th><th>Refunds agreed</th><th>Declined in 24 h</th><th>Reply time</th><th></th></tr>'''+tr+'''</table>
   <div style="padding:12px 20px;font-size:13px;color:var(--mut)">Red means more than 3% of accepted bookings cancelled: those partners show lower in relevant searches. No penalty fee for now; policies may follow if it becomes a habit.</div></div>
  <div style="display:flex;flex-direction:column;gap:16px">
   <div class="tbl"><div class="th3"><b>Needs a decision</b><span class="link">All 7</span></div><div class="queue">
    <div><b>Sofia Ricci · partner didn't reply</b><span class="t" style="color:var(--bad)">Trip in 45 h</span><small>Blue whale watching · Mirissa Ocean Co.</small><small></small></div>
    <div><b>Emma Walsh · partner agreed 50%</b><span class="t">Trip Sat 26 Sep</span><small>Sigiriya sunrise climb · Arkam Sahdi Tours</small><small></small></div>
    <div><b>Hiro Sato · partner says it was their side</b><span class="t">Trip Sun 27 Sep</span><small>Pigeon Island snorkelling · Trinco Dive Centre</small><small></small></div></div></div>
   <div class="tbl"><div class="th3"><b>Refunds by week</b><span>US$, September</span></div><div class="trend"><i style="height:30%"></i><i style="height:45%"></i><i style="height:38%"></i><i class="c" style="height:72%"></i></div><div style="display:flex;justify-content:space-between;padding:0 20px 14px;font-size:12px;color:var(--mut)"><span>1 to 6 Sep</span><span>7 to 13</span><span>14 to 20</span><span>21 to now</span></div></div>
  </div></div>
 <div style="margin-top:14px"><span class="sample">Sample numbers for the design</span></div>
</div>'''))
# S3 admin payouts review
pay=[('Arkam Sahdi Tours','5 bookings · 1 refund · 3 held','GBP, EUR, USD, AUD','LKR 373,012','Ready'),('Lanka Wild Safaris','12 bookings · 2 refunds','USD, AUD','LKR 1,204,880','Ready'),('Hill Country Rides','7 bookings','EUR, GBP','LKR 512,334','Check: bank details changed Mon'),('Mirissa Ocean Co.','4 bookings · 1 held','USD','LKR 268,110','Ready')]
TONE=['ok','warn'];BT=['d','']
BL=['Release','Review first']
tp=''.join(f'<tr><td><b>{a}</b><small>{b}</small></td><td>{c}</td><td><b>{d}</b><small>estimate</small></td><td style="text-align:left"><span class="zp {TONE[e[:5]=="Check"]}">{e}</span></td><td><span class="btn sm {BT[e[:5]=="Check"]}">{BL[e[:5]=="Check"]}</span></td></tr>' for a,b,c,d,e in pay)
G.append(fr('s3','Admin · Payouts · review and release · sidebar · desktop 1440',nav(AN,'Payouts','Admin',('AL','Akila Liyanage'),'Admin'),topb.format(t='12:10 PM')+'''<div class="pg">
 <div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end"><div><h1>Payouts</h1><p><b>4 partner payouts</b> for Fri 25 Sep are waiting for review. Released payouts are sent on the payout day.</p></div><span class="btn d">Release all ready (3)</span></div>
 <div class="wal">
  <div><small>USD wallet</small><b>US$41,280</b><div class="kv4"><span>Owed to partners</span><b>US$33,940</b></div><div class="kv4"><span>Ceylon Nooks share</span><b>US$7,340</b></div></div>
  <div><small>AUD wallet</small><b>A$18,950</b><div class="kv4"><span>Owed to partners</span><b>A$15,610</b></div><div class="kv4"><span>Ceylon Nooks share</span><b>A$3,340</b></div></div>
  <div><small>GBP wallet</small><b>£9,420</b><div class="kv4"><span>Owed to partners</span><b>£7,760</b></div><div class="kv4"><span>Ceylon Nooks share</span><b>£1,660</b></div></div>
  <div><small>EUR wallet</small><b>€12,730</b><div class="kv4"><span>Owed to partners</span><b>€10,490</b></div><div class="kv4"><span>Ceylon Nooks share</span><b>€2,240</b></div></div>
 </div>
 <div style="font-size:13px;color:var(--mut);margin-top:8px">Each wallet holds money for trips that haven't started yet. Together that's about LKR 24.9m at today's rates; the LKR amount is final only when a payout is released. A CNY wallet is coming.</div>
 <div class="pipe"><div class="on"><b>To review</b><span>Created when trips start</span><strong>4</strong></div><div><b>Released</b><span>Approved, waiting for payout day</span><strong>9</strong></div><div><b>Scheduled</b><span>Fri 25 Sep</span><strong>9</strong></div><div><b>Sent</b><span>Tue 22 Sep</span><strong>14</strong></div></div>
 <div class="tbl" style="margin-top:16px"><div class="th3"><b>To review · Fri 25 Sep</b><span>Each payout is one transfer per currency, sent as LKR</span></div>
  <table class="at"><tr><th>Partner</th><th>Currencies</th><th>Payout</th><th style="text-align:left">Check</th><th></th></tr>'''+tp+'''</table></div>
 <div style="margin-top:14px"><span class="sample">Sample numbers for the design</span></div>
</div>'''))
G.append(fr('s5','Admin · Payouts · six currency wallets as a table · desktop 1440',nav(AN,'Payouts','Admin',('AL','Akila Liyanage'),'Admin'),topb.format(t='12:10 PM')+'''<div class="pg">
 <div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end"><div><h1>Payouts</h1><p><b>4 partner payouts</b> for Fri 25 Sep are waiting for review. Released payouts are sent on the payout day.</p></div><span class="btn d">Release all ready (3)</span></div>
 <div class="tbl" style="margin-top:20px"><div class="th3"><b>Wallets · 6 currencies</b><span>Held for trips that haven't started yet</span></div>
  <table class="at"><tr><th>Wallet</th><th>Held</th><th>Owed to partners</th><th>Ceylon Nooks share</th><th>About, in LKR</th></tr>
  <tr><td><b>USD</b> US dollar</td><td>US$41,280</td><td>US$33,940</td><td>US$7,340</td><td>LKR 12,435,600</td></tr>
  <tr><td><b>AUD</b> Australian dollar</td><td>A$18,950</td><td>A$15,610</td><td>A$3,340</td><td>LKR 3,767,800</td></tr>
  <tr><td><b>GBP</b> British pound</td><td>£9,420</td><td>£7,760</td><td>£1,660</td><td>LKR 3,603,800</td></tr>
  <tr><td><b>EUR</b> Euro</td><td>€12,730</td><td>€10,490</td><td>€2,240</td><td>LKR 4,487,000</td></tr>
  <tr><td><b>CNY</b> Chinese yuan</td><td>¥21,600</td><td>¥17,810</td><td>¥3,790</td><td>LKR 901,200</td></tr>
  <tr><td><b>JPY</b> Japanese yen</td><td>¥412,000</td><td>¥339,700</td><td>¥72,300</td><td>LKR 829,500</td></tr>
  <tr style="font-weight:800"><td><b>Total</b></td><td></td><td></td><td></td><td><b>LKR 26,024,900</b></td></tr></table>
  <div style="padding:12px 20px;font-size:13px;color:var(--mut)">Four or fewer wallets show as cards; five or more switch to this table. LKR amounts use today's rates and are final only when a payout is released.</div></div>
 <div class="pipe"><div class="on"><b>To review</b><span>Created when trips start</span><strong>4</strong></div><div><b>Released</b><span>Approved, waiting for payout day</span><strong>9</strong></div><div><b>Scheduled</b><span>Fri 25 Sep</span><strong>9</strong></div><div><b>Sent</b><span>Tue 22 Sep</span><strong>14</strong></div></div>
 <div class="tbl" style="margin-top:16px"><div class="th3"><b>To review · Fri 25 Sep</b><span>Each payout is one transfer per currency, sent as LKR</span></div>
  <table class="at"><tr><th>Partner</th><th>Currencies</th><th>Payout</th><th style="text-align:left">Check</th><th></th></tr>'''+tp+'''</table></div>
 <div style="margin-top:14px"><span class="sample">Sample numbers for the design</span></div>
</div>'''))

# S6 admin finance / platform health (Akila, 5 Dec: separate screen so the overview stays about operations)
G.append(fr('s6','Admin · Finance · platform health and money · sidebar · desktop 1440',nav(AN,'Finance','Admin',('AL','Akila Liyanage'),'Admin'),topb.format(t='12:10 PM')+'''<div class="pg">
 <div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end"><div><h1>Finance</h1><p>Platform health for <b>September</b>: what travellers paid, what Ceylon Nooks earned, and where the money is now.</p></div><div class="seg"><span>This week</span><span class="on">September</span><span>Last 90 days</span></div></div>
 <div class="kpis">
  <div class="kpi"><small>Booking value</small><b>US$148,930</b><span>612 bookings · price plus VAT</span></div>
  <div class="kpi act"><small>Ceylon Nooks revenue</small><b>US$26,564</b><span><span class="dn">+9%</span> on August · 17.8% of booking value</span></div>
  <div class="kpi"><small>Refunded to travellers</small><b>US$6,412</b><span>4.1% of booking value · 0 chargebacks</span></div>
  <div class="kpi"><small>Owed to partners</small><b>LKR 18.4m</b><span>Held for trips not started yet · <span class="link">Payouts</span></span></div>
 </div>
 <div class="g2">
  <div style="display:flex;flex-direction:column;gap:16px">
   <div class="tbl"><div class="th3"><b>Where revenue comes from</b><span>September, US$</span></div>
    <table class="at"><tr><th>Source</th><th>Paid by</th><th>Amount</th><th>Share</th></tr>
    <tr><td><b>Commission</b><small>on the partner's price</small></td><td>Partner</td><td>US$12,621</td><td>48%</td></tr>
    <tr><td><b>Platform fee</b><small>added at checkout</small></td><td>Traveller</td><td>US$12,621</td><td>48%</td></tr>
    <tr><td><b>VAT handling fee</b><small>on VAT collected for partners</small></td><td>Partner</td><td>US$1,004</td><td>4%</td></tr>
    <tr><td><b>Processing fees kept on refunds</b><small>5% of the amount refunded</small></td><td>Traveller</td><td>US$318</td><td>1%</td></tr>
    <tr style="font-weight:800"><td><b>Total revenue</b></td><td></td><td><b>US$26,564</b></td><td></td></tr></table></div>
   <div class="tbl"><div class="th3"><b>Revenue by month</b><span>US$</span></div><div class="trend" style="height:110px"><i style="height:58%"></i><i style="height:71%"></i><i style="height:84%"></i><i class="c" style="height:92%"></i></div><div style="display:flex;justify-content:space-between;padding:0 20px 14px;font-size:12px;color:var(--mut)"><span>Jun 16,920</span><span>Jul 20,710</span><span>Aug 24,380</span><span>Sep 26,564</span></div></div>
  </div>
  <div style="display:flex;flex-direction:column;gap:16px">
   <div class="tbl"><div class="th3"><b>VAT</b><span>September</span></div><div class="queue">
    <div><b>Collected for partners</b><span class="t">US$22,718</span><small>Passed on in payouts. Each partner pays it to the IRD.</small><small></small></div>
    <div><b>VAT on our own fees</b><span class="t">US$4,781</span><small>Ceylon Nooks pays this to the IRD.</small><small></small></div></div></div>
   <div class="tbl"><div class="th3"><b>Payouts this month</b><span class="link">Open Payouts</span></div><div class="queue">
    <div><b>Sent</b><span class="t">LKR 31.2m</span><small>8 payout days · 142 transfers</small><small></small></div>
    <div><b>Scheduled · Fri 25 Sep</b><span class="t">LKR 2.36m</span><small>4 waiting for review</small><small></small></div>
    <div><b>Failed</b><span class="t" style="color:var(--ok)">0</span><small>Nothing to retry</small><small></small></div></div></div>
   <div class="tbl"><div class="th3"><b>Health</b><span>September</span></div><div class="queue">
    <div><b>Refund rate</b><span class="t">4.1%</span><small>Of booking value</small><small></small></div>
    <div><b>Partner cancellations after accepting</b><span class="t" style="color:var(--bad)">2 partners over 3%</span><small>Shown lower in relevant searches</small><small></small></div>
    <div><b>Chargebacks</b><span class="t" style="color:var(--ok)">0</span><small>Travellers asked us first</small><small></small></div></div></div>
  </div></div>
 <div style="margin-top:14px;display:flex;gap:10px;align-items:center"><span class="sample">Sample numbers for the design</span><span style="font-size:13px;color:var(--mut)">This is a summary, not the ledger. The full ledger stays as it is for now.</span></div>
</div>'''))
# S4 notes: compare
G.append('''<div class="fig-frame doc" id="s4" data-name="Notes · Navigation options and the admin overview">
<div class="k">Notes · navigation and admin · 29 Nov call</div>
<h1 style="font-size:40px">Two navigation options, and what the admin overview shows</h1>
<p class="lede">Akila wasn't sure the top tabs could hold everything, especially on admin. Option A keeps the top tabs (all current screens). Option B moves navigation into a sidebar with groups. Pick one per dashboard; the page content stays the same.</p>
<div class="c2" style="margin-top:36px;gap:48px">
<div><h2>Option A · top tabs</h2><p class="sub" style="max-width:none">Partner: 7 tabs fit, and phones use the bottom bar. Good for partners, who mostly use Today, Bookings and Refunds. Admin: 8 tabs already fill the row, and Transport, Wallets, Travellers and more won't fit without a "More" menu.</p></div>
<div><h2>Option B · sidebar (recommended for admin)</h2><p class="sub" style="max-width:none">Groups make admin easy to scan: Operations, Partners and listings, Money, People. Room for new areas (Transport, Wallets, CNY wallet) without redesign. For partners it also works, with Bookings and Refunds badges always visible. Phones keep the bottom bar in both options.</p></div></div>
<div class="c2" style="margin-top:36px;gap:48px">
<div><h2>Admin overview</h2><p class="sub" style="max-width:none">KPIs for decisions: open refund requests, money refunded, partner cancellations after accepting (and fees lost), decision time, bookings, declines within 24 hours, traveller cancellations inside policy, and what's owed to partners. "Partners to watch" lists who cancels or refunds most, for the ranking strategy Akila described. Numbers are samples.</p></div>
<div><h2>Admin payouts</h2><p class="sub" style="max-width:none">Payouts are created when trips start, reviewed, released, scheduled for Tuesday or Friday, then sent. Wallet cards show what's held per currency, owed to partners and Ceylon Nooks' share. This is the payout transparency Akila asked for; the full ledger stays on hold.</p></div></div>
</div>''')
ICONS='''<svg width="0" height="0" style="position:absolute"><symbol id="today" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></symbol><symbol id="arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol><symbol id="hour" viewBox="0 0 24 24"><path d="M7 3h10M7 21h10M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9"/></symbol><symbol id="info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></symbol></svg>'''
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Navigation and admin</title><!--V2CSS--><!--PCSS-->'+CSS+CSSN+'</head><body><!--SPRITE-->'+ICONS+''.join(G)+'</body></html>'
open(os.path.join(D,'nav.html'),'w').write(html);print('ok')
