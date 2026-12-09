# Admin bookings list (9 Dec): status column says accepted or not, who declined or cancelled, automatic or manual.
import os
D=os.path.dirname(os.path.abspath(__file__))
N={'__file__':os.path.join(D,'gen_nav.py')};exec(open(os.path.join(D,'gen_nav.py')).read().split('G=[]')[0],N)
AN2=[x if x!=('doc','Policies','3') else ('doc','Changes to review','7') for x in N['AN']]
SIDE=N['nav'](AN2,'Bookings','Admin',('AL','Akila Liyanage'),'Admin');TB=N['topb'].format(t='12:10 PM')
ST={'wait':('info2','Waiting for the partner'),'acc':('ok','Accepted'),'auto':('ok','Accepted · instant'),'dec':('neu','Declined by the partner'),'exp':('neu','Expired, not answered'),'cp':('bad','Cancelled by the partner'),'ct':('warn','Cancelled by the traveller'),'ca':('warn','Cancelled by admin')}
rows=[('CNE71240118','Liam O\'Brien','Kandy temple and tea country','Arkam Sahdi Tours','Fri 2 Oct, 6:30 PM','wait','2 h 10 m left to accept','€160.20','≈ LKR 56,460','Card checked',''),
('CNE71232877','Emma Walsh','Sigiriya sunrise climb','Arkam Sahdi Tours','Sat 26 Sep, 5:30 AM','acc','Arkam · manually · 17 min','€360.80','≈ LKR 127,168','Paid in full','Unanswered message'),
('CNE71239902','Kenji Mori','Pigeon Island snorkelling','Trinco Dive Centre','Sat 26 Sep, 8:00 AM','auto','System · instant booking','¥31,400','≈ LKR 63,120','Paid in full',''),
('CNE71238415','Sofia Ricci','Blue whale watching','Mirissa Ocean Co.','Thu 24 Sep, 9:30 AM','acc','Mirissa Ocean Co. · manually · 2 h','£151.68','≈ LKR 59,690','Refund requested','Refund'),
('CNE71237710','Grace Lee','Ella rock sunrise hike','Hill Country Walks','Tue 29 Sep, 5:00 AM','dec','Hill Country Walks · manually · "Guide unavailable"','A$214.00','≈ LKR 42,460','Never charged',''),
('CNE71236644','Tom Becker','Galle Fort walk','Old Town Walks','Mon 28 Sep, 4:00 PM','exp','System · not answered in 24 h','US$107.20','≈ LKR 32,290','Check released','Partner response'),
('CNE71235521','Noah Fernando','Sigiriya sunrise climb','Arkam Sahdi Tours','Wed 23 Sep, 5:30 AM','cp','Arkam asked · Priya approved · weather','US$300.17','≈ LKR 90,426','Refunded in full','Counts to 3%'),
('CNE71234409','Maya Patel','Ella rock sunrise hike','Hill Country Walks','Tue 22 Sep, 1:48 PM','ct','Maya · inside the 50% period','US$54.72','≈ LKR 16,480','Refunded 50%',''),
('CNE71233390','Daniel Okafor','Pidurangala sunset hike','Arkam Sahdi Tours','Wed 23 Sep, 4:00 PM','acc','Arkam · manually · 3 h','US$107.20','≈ LKR 32,290','Paid in full','Refund'),
('CNE71231185','Ana Souza','Yala leopard safari','Lanka Wild Safaris','Sun 27 Sep, 5:00 AM','ca','Priya · "duplicate booking"','CA$245.10','≈ LKR 54,300','Refunded in full',''),
]
def row(r):
    ref,tr,li,pa,dt,s,who,amt,lkr,pay,flag=r;cls,lab=ST[s]
    fl=f'<span class="fl">{flag}</span>' if flag else ''
    return f'<tr><td><b>{tr}</b><small>{ref}</small></td><td><b class="n2">{li}</b><small>{pa}</small></td><td>{dt}</td><td style="text-align:left"><span class="zp {cls}">{lab}</span><small class="hw">{who}</small></td><td><b>{amt}</b><small>{lkr}</small></td><td style="text-align:left">{pay}{fl}</td></tr>'
chips=[('All','1,284',True),('Waiting for the partner','6',False),('Accepted','1,102',False),('Declined','38',False),('Expired','21',False),('Cancelled','117',False)]
ch=''.join(f'<span class="{"on" if o else ""}">{a} <em>{b}</em></span>' for a,b,o in chips)
body=TB+f'''<div class="pg">
 <div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end"><div><h1>Bookings</h1><p><b>6 waiting for partners</b>, the first expires <b class="hot">in 2 h 10 m</b>. 21 expired this month without an answer.</p></div><span class="btn">Export CSV</span></div>
 <div class="bchips">{ch}</div>
 <div class="bfil"><span class="zsearch"><svg class="i s"><use href="#search"/></svg>Traveller, booking reference or partner</span><span class="fsel">Trip date: next 30 days ▾</span><span class="fsel">Partner: all ▾</span><span class="fsel">Type: experiences ▾</span><span class="fsel">Paid in: any ▾</span><span class="fsel">Who: anyone ▾</span></div>
 <div class="tbl" style="margin-top:12px"><table class="at bl"><tr><th>Traveller</th><th>Listing and partner</th><th>Trip</th><th style="text-align:left">Status · who and how</th><th>Paid</th><th style="text-align:left">Payment</th></tr>{"".join(row(r) for r in rows)}</table>
 <div class="pgb"><span>Showing 1 to 10 of 1,284</span><span class="pgn"><span class="on">1</span><span>2</span><span>3</span><span>…</span><span>129</span><span>Next</span></span></div></div>
 <div class="leg2"><b>Status says who and how:</b> "manually" means a person pressed the button; "System" means it happened on its own (instant booking, or nobody answered in 24 hours). The "Who" filter shows only partner, traveller, admin or system actions. <span class="sample">Sample numbers</span></div>
</div>'''
G=[N['fr']('b1','A8.0 · Bookings · admin list · status with who and how · desktop',SIDE,body)]
CSSB='''<style>
.bchips{display:flex;gap:6px;margin-top:20px;flex-wrap:wrap}.bchips span{height:38px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:#fff;display:flex;align-items:center;gap:6px;font-size:14px;font-weight:700}.bchips span.on{background:var(--ink);color:#fff;border-color:var(--ink)}.bchips em{font-style:normal;font-size:12px;color:var(--mut)}.bchips span.on em{color:#D4D4D8}
.bfil{display:flex;gap:8px;margin-top:12px;align-items:center}.bfil .zsearch{flex:1;max-width:none}.fsel{height:40px;display:flex;align-items:center;padding:0 12px;border:1px solid var(--inp);border-radius:12px;background:#fff;font-size:13.5px;font-weight:600;white-space:nowrap}
table.bl td{vertical-align:top;white-space:normal}table.bl th:nth-child(2),table.bl td:nth-child(2),table.bl th:nth-child(3),table.bl td:nth-child(3){text-align:left}table.bl td:first-child{min-width:150px}
table.bl td:nth-child(5){white-space:nowrap}table.bl td:nth-child(3){min-width:150px}
.hw{display:block;font-size:12px;color:var(--mut);margin-top:4px}.n2{font-weight:700}
.zp.info2{background:#EFF5FF;color:#1E4FA8}
.fl{display:inline-block;margin-left:6px;font-size:11px;font-weight:800;background:#FDF1EA;color:#B23A10;border-radius:5px;padding:1px 6px}
.pgb{display:flex;justify-content:space-between;align-items:center;padding:12px 16px;font-size:13px;color:var(--mut)}
.pgn{display:inline-flex;gap:4px}.pgn span{min-width:30px;height:30px;padding:0 8px;border:1px solid var(--line);border-radius:8px;display:grid;place-items:center;font-size:12.5px;font-weight:700;color:var(--body);background:#fff}.pgn span.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.leg2{margin-top:12px;font-size:13px;color:var(--body);display:flex;gap:8px;align-items:center;flex-wrap:wrap}.hot{color:var(--bad)}
</style>'''
TODAY='<svg width="0" height="0" style="position:absolute"><symbol id="today" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></symbol></svg>'
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Admin bookings</title><!--V2CSS--><!--PCSS-->'+N['CSS']+N['CSSN']+CSSB+'</head><body><!--SPRITE-->'+TODAY+''.join(G)+'</body></html>'
open(os.path.join(D,'blist.html'),'w').write(html);print('ok')
