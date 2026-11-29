# Refunds list (partner), desktop + phone. Reuses helpers/CSS from gen_dash.py.
import os,re
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gen_dash.py')).read()
src=src.split('F=[]')[0]  # helpers + CSS only
exec(src)
CSS2='''<style>
.rq{display:grid;grid-template-columns:1fr 300px;background:#fff;border:1px solid var(--line);border-radius:22px;overflow:hidden;margin-top:12px}
.rq.hot{border:2px solid var(--pri)}
.rq .m{padding:22px 26px}
.rq .who3{display:grid;grid-template-columns:64px 1fr;gap:16px;align-items:center}
.rq .who3 img{width:64px;height:64px;border-radius:14px;object-fit:cover}
.rq .who3 b{display:block;font-size:18px}
.rq .who3 small{display:block;font-size:14px;color:var(--mut);margin-top:2px}
.rq .who3 small b{display:inline;font-size:14px;color:var(--ink)}
.rq q{display:block;font-size:17px;line-height:1.5;margin-top:14px;quotes:"“" "”"}
.rq .tags{display:flex;gap:8px;margin-top:10px}
.rq .tags span{height:30px;padding:0 12px;border-radius:999px;font-size:13px;font-weight:700;display:flex;align-items:center;gap:6px;background:var(--neu-bg);color:var(--body)}
.rq .tags span.f{background:#fff;border:1px solid var(--inp);color:var(--ink)}
.rq .ftr2{display:flex;justify-content:space-between;align-items:center;margin-top:18px;padding-top:16px;border-top:1px solid var(--line);font-size:14px;color:var(--body)}
.rq .ftr2 b{color:var(--ink)}
.rq .side2{border-left:2px dashed var(--line);padding:22px 24px;display:flex;flex-direction:column;background:#FBFAF8}
.rq .side2 .lab{margin-bottom:4px}
.rq .side2 .big3{font-family:var(--h);font-size:44px;font-weight:700;letter-spacing:-1px;line-height:1;color:var(--bad)}
.rq .side2 .big3 small{font-size:20px;font-weight:600;margin:0 4px 0 2px}
.rq .side2 .by{font-size:14.5px;font-weight:800;margin-top:10px}
.rq .side2 .why3{font-size:13px;color:var(--mut);line-height:1.45;margin-top:4px}
.rq .side2 .btn{margin-top:auto;width:100%}
.ws{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden}
.ws .r3{display:grid;grid-template-columns:52px 1fr 170px;gap:14px;align-items:center;padding:16px 20px;border-bottom:1px solid var(--line)}
.ws .r3 img{width:52px;height:52px;border-radius:12px;object-fit:cover}
.ws .r3 b{display:block;font-size:15px}
.ws .r3 small{display:block;font-size:13px;color:var(--mut);margin-top:2px}
.ws .r3 .amt{text-align:right;font-weight:800;font-size:15px}
.ws .r3 .amt s{color:var(--mut);font-weight:600;margin-right:6px}
.ws .r3 .amt small{font-weight:600}
.ws .more{display:flex;justify-content:space-between;align-items:center;padding:14px 20px;font-size:14px;color:var(--body)}
.prq{background:#fff;border:2px solid var(--pri);border-radius:18px;padding:14px 16px;margin-top:10px}
.prq.q2{border:1px solid var(--line)}
.prq .top{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}
.prq b{display:block;font-size:16px}
.prq small{display:block;font-size:12.5px;color:var(--mut);margin-top:2px}
.prq .t{text-align:right;font-family:var(--h);font-size:22px;font-weight:700;color:var(--bad);line-height:1}
.prq .t small{font-family:var(--t);font-size:11.5px;font-weight:700;color:var(--mut);margin-top:4px}
.prq q{display:block;font-size:14px;line-height:1.45;margin-top:8px;quotes:"“" "”";color:var(--ink)}
.prq .btn{width:100%;margin-top:12px;height:44px}
.prow{display:grid;grid-template-columns:40px 1fr auto;gap:10px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line)}
.prow img{width:40px;height:40px;border-radius:10px;object-fit:cover}
.prow b{display:block;font-size:14px}.prow small{display:block;font-size:12px;color:var(--mut);margin-top:1px}
.prow .a{font-weight:800;font-size:13.5px;text-align:right}
</style>'''
INK=' style="color:var(--ink)"'
def rq(hot,img,name,meta,trip,quote,tags,policy,money,hrs,mins,by,why,ref):
    t=''.join(f'<span class="{c}">{x}</span>' for x,c in tags)
    return f'''<div class="rq{' hot' if hot else ''}"><div class="m"><div class="who3"><img src="@img:{img}:160" alt=""><div><b>{name}</b><small>{trip} · {meta}</small></div></div><q>{quote}</q><div class="tags">{t}</div>{ptrack2(policy)}<div class="ftr2"><span>{money}</span><span class="link">Open and reply</span></div></div>
<div class="side2"><span class="lab">Reply within</span><div class="big3 n"{"" if hot else INK}>{hrs}<small>h</small>{mins}<small>m</small></div><div class="by">{by}</div><div class="why3">{why}</div><div style="font-size:12.5px;color:var(--mut);margin:16px 0 12px">Booking <b style="color:var(--ink)">{ref}</b></div><span class="btn{' p' if hot else ''}">Reply to {name.split()[0]}</span></div></div>'''
def ptrack2(p):
    name,t1,t2,mk,pos=p
    return f'<div style="font-size:13.5px;color:var(--body);margin-top:16px">Your policy for this booking: <b style="color:var(--ink)">{name}</b></div><div class="ztrack" style="margin-top:30px"><span class="zmk" style="left:{pos}%">{mk}</span>{t1}{t2}</div>'
mod=(['Moderate','<div><i style="background:var(--ok)"></i><b>Full refund</b><small>until Wed 16 Sep, 4:00 PM</small></div><div><i style="background:#D9A021"></i><b>50% back</b><small>until Sun 20 Sep, 4:00 PM</small></div>','<div><i style="background:var(--line)"></i><b>No refund</b><small>after that</small></div>','Asked Tue 8:05 AM',84])
flex=(['Flexible','<div><i style="background:var(--ok)"></i><b>Full refund</b><small>until Mon 21 Sep, 6:30 PM</small></div><div><i style="background:var(--line)"></i><b>No refund</b><small>after that</small></div>','','Asked Tue 9:40 AM',80])
G=[]
G.append(frame('r0','Partner · Refunds · all requests · desktop 1440',hd('Refunds')+'''
<div class="px-p" style="padding-top:32px;padding-bottom:64px">
 <div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px"><div><h1>Refunds</h1><p><b>2 travellers</b> are waiting for your reply. Daniel's is due first, <span class="hot">in 9 h 45 m</span>.</p></div><div style="display:flex;gap:20px"><span class="link">All refunds and cancellations (11)</span><span class="link">Your policies</span></div></div>
 <div class="zday" style="margin-top:28px"><b>Waiting for your reply</b><span>2</span></div>
 '''+rq(True,'pidurangala','Daniel Okafor','2 adults','Pidurangala sunset hike · <b>Wed 23 Sep, 4:00 PM</b>',"I've come down with a fever and the doctor says I should rest for three days. Could we have some of it back?",[('Illness',''),('doctor-note.pdf','f')],mod,'Your price <b>USD 100.00</b> · you receive <b>USD 107.20</b>','9','45','By 8:05 PM today','The trip is in under 3 days, so you have 12 hours instead of 24.','CNE71230415')+rq(False,'kandy-temple','Aisha Khan','2 adults','Kandy temple and tea country · <b>Wed 23 Sep, 6:30 PM</b>',"Our train from Ella was cancelled and we can't reach Kandy until Thursday. Is there anything you can do?",[('Travel changed',''),('train-notice.jpg','f')],flex,'Your price <b>USD 280.00</b> · you receive <b>USD 300.17</b>','11','20','By 9:40 PM today','After that, our team decides without your reply.','CNE71232190')+'''
 <div class="zst" style="margin-top:34px">
  <div><div class="zday" style="margin-top:0"><b>Waiting on someone else</b><span>3</span></div>
   <div class="ws">
    <div class="r3"><img src="@img:sigiriya:120" alt=""><div><b>Hannah Becker</b><small>Sigiriya sunrise climb · Sun 4 Oct</small><div class="st info"><svg class="i s"><use href="#cal"/></svg>You offered Wed 7 Oct. Hannah has until 9:00 AM tomorrow to accept.</div></div><div class="amt n">USD 300.17<small>unchanged if she accepts</small></div></div>
    <div class="r3"><img src="@img:kandy-temple:120" alt=""><div><b>Tom Reid</b><small>Kandy temple and tea country · Fri 25 Sep</small><div class="st warn"><svg class="i s"><use href="#hour"/></svg>With our team. You agreed to 50% of your price. We aim to decide by Wed 23 Sep.</div></div><div class="amt n"><s>150.09</s>USD 75.04<small>if approved</small></div></div>
    <div class="r3"><img src="@img:pidurangala:120" alt=""><div><b>Mei Tanaka</b><small>Pidurangala sunset hike · Thu 24 Sep</small><div class="st warn"><svg class="i s"><use href="#hour"/></svg>With our team. Your reply window closed on Mon 21 Sep. You can still add a note.</div></div><div class="amt n">USD 160.80<small>until we decide</small></div></div>
    <div class="more"><span>Closed in the last 30 days: Lucas Martin, Mark Silva and 4 more</span><span class="link">Show</span></div>
   </div></div>
  <div class="zside" style="margin-top:42px"><div class="rc"><h3>September so far</h3>
   <div class="ln"><span>Refunded to travellers</span><span class="dl"></span><span class="v n">USD 200.64</span></div>
   <div class="ln"><span>Bookings affected</span><span class="dl"></span><span class="v n">2</span></div>
   <div class="ln sum"><span>Taken from your payouts</span><span class="dl"></span><span class="v n">−USD 176.88</span></div>
   <div class="ft">Lucas Martin (50%, inside your policy) and Mark Silva (our team, goodwill). Line by line on your statement. <span class="link">See statement</span></div></div></div>
 </div>
</div>'''))
G.append(phone('r1','Partner · Refunds · all requests · phone 390','''<div class="phd"><!--LOGOSM--><span class="sp" style="flex:1"></span><span class="icb" style="width:36px;height:36px"><svg class="i s"><use href="#bell"/></svg><span class="dot"></span></span></div>
<div class="zph"><div class="hi">Refunds</div><div class="hi2"><b>2 travellers</b> are waiting for your reply.</div>
<div class="prq"><div class="top"><div><b>Daniel Okafor</b><small>Pidurangala sunset hike · Wed 23 Sep</small></div><div class="t">9 h 45 m<small>by 8:05 PM</small></div></div><q>I've come down with a fever and the doctor says I should rest…</q><span class="btn p">Reply to Daniel</span></div>
<div class="prq q2"><div class="top"><div><b>Aisha Khan</b><small>Kandy temple and tea · Wed 23 Sep</small></div><div class="t" style="color:var(--ink)">11 h 20 m<small>by 9:40 PM</small></div></div><q>Our train from Ella was cancelled and we can't reach Kandy…</q><span class="btn">Reply to Aisha</span></div>
<div class="zh2" style="margin-top:18px">Waiting on someone else · 3</div>
<div class="prow"><img src="@img:sigiriya:100" alt=""><div><b>Hannah Becker</b><small>Hannah is deciding on Wed 7 Oct</small></div><span class="a n">300.17</span></div>
<div class="prow"><img src="@img:kandy-temple:100" alt=""><div><b>Tom Reid</b><small>With our team, by Wed 23 Sep</small></div><span class="a n">75.04</span></div>
<div class="prow" style="border-bottom:0"><img src="@img:pidurangala:100" alt=""><div><b>Mei Tanaka</b><small>With our team, window closed</small></div><span class="a n">160.80</span></div>
</div>'''+tb('Refunds')))
ICONS='''<svg width="0" height="0" style="position:absolute"><symbol id="today" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></symbol><symbol id="arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol><symbol id="hour" viewBox="0 0 24 24"><path d="M7 3h10M7 21h10M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9"/></symbol><symbol id="info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></symbol></svg>'''
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Refunds list</title><!--V2CSS--><!--PCSS-->'+CSS+CSS2+'</head><body><!--SPRITE-->'+ICONS+''.join(G)+'</body></html>'
open(os.path.join(D,'refunds.html'),'w').write(html);print('ok',len(html)//1024)
