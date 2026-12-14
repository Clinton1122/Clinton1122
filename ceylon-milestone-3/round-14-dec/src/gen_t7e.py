# 14 Dec, Akila comment 22: where a traveller starts a review. Only travellers with a completed booking can review.
import os
D=os.path.dirname(os.path.abspath(__file__))
R={'__file__':os.path.join(D,'gen_rvw.py')};exec(open(os.path.join(D,'gen_rvw.py')).read(),R)
K=R['K'];phone=K['phone'];ic=K['ic'];note=K['note'];stars=R['stars']
E0=f'''<div class="mt3"><span class="sp"></span><b style="font-size:15px">Notifications</b><span class="sp"></span></div><div class="mb">
<div class="t7n"><div class="t7n-h"><!--LOGOSM--><span>Ceylon Nooks · now</span></div><b>How was your trip with Hill Country Walks?</b><p>Tea country walk from Hatton, Sat 6 Dec. Tap to leave a review.</p></div>
<p class="kf-h" style="margin:16px 4px 8px">The same day, by email</p>
<div class="card2 t7e"><small>From Ceylon Nooks · Sat 6 Dec, 6:10 PM</small><h3>How was your trip, Aiko?</h3><div class="tvh" style="margin-top:12px"><img src="@img:pidurangala:300" alt=""><div><b>Tea country walk from Hatton</b><small>with Hill Country Walks · Sat 6 Dec</small></div></div>
<p class="kf-h" style="margin-top:12px">Tap a star to start your review.</p>{stars(0,True).replace('class="rs big"','class="rs huge"')}
<span class="kb pri" style="width:100%;margin-top:16px">Write a review</span>
<p class="kf-h" style="margin-top:12px">You can review until Sat 3 Jan. Reviews come only from travellers who completed the trip.</p></div></div>'''
E1=f'''<div class="mt3"><!--LOGO--><span class="sp"></span><span class="ract-m">{ic("user")}</span></div><div class="mb">
<h2 class="h2p">My trips</h2><div class="kc" style="margin:12px 0 16px"><span>Upcoming 1</span><span class="on">Past 3</span><span>Cancelled 0</span></div>
<div class="card2 t7t"><div class="tvh"><img src="@img:pidurangala:300" alt=""><div><b>Tea country walk from Hatton</b><small>Hill Country Walks · Sat 6 Dec · 2 adults</small></div></div><p class="t7ok">✓ Completed</p><span class="kb pri" style="width:100%;margin-top:12px">Write a review</span><p class="kf-h" style="margin-top:8px">14 of 28 days left to review.</p></div>
<div class="card2 t7t" style="margin-top:12px"><div class="tvh"><img src="@img:sigiriya:300" alt=""><div><b>Sigiriya sunrise climb</b><small>Arkam Sahdi Tours · Sat 22 Nov · 2 adults</small></div></div><p class="t7ok">✓ Completed · you reviewed it</p><div style="display:flex;align-items:center;gap:8px;margin-top:8px">{stars(5)}<span class="lnk" style="margin-left:auto;font-size:13px">See your review</span></div></div>
<div class="card2 t7t" style="margin-top:12px"><div class="tvh"><img src="@img:mirissa-whale:300" alt=""><div><b>Blue whale watching</b><small>Mirissa Ocean Co. · Sat 18 Oct · 2 adults</small></div></div><p class="t7ok" style="color:var(--mut)">Cancelled by the host · refunded in full</p><p class="kf-h" style="margin-top:4px">No review: the trip didn't happen.</p></div></div>'''
E2=f'''<div class="mt3"><span class="ract-m">{ic("lft")}</span><span class="sp"></span><b style="font-size:15px">Reviews</b><span class="sp"></span><span style="width:36px"></span></div><div class="mb">
<div class="t7s"><b>4.8</b><div>{stars(5)}<small>22 reviews · Tea country walk from Hatton</small></div></div>
<div class="card2 t7w"><b>You did this trip on Sat 6 Dec</b><p class="kf-h" style="margin-top:4px">Tell other travellers how it went.</p><span class="kb pri" style="width:100%;margin-top:12px">Write a review</span></div>
{note('<b>Only travellers who booked and completed this trip can review it.</b> Other visitors don\'t see the "Write a review" button.')}
<div class="card2" style="margin-top:12px"><div style="display:flex;justify-content:space-between;align-items:center"><b style="font-size:15px">Sophie L. · France</b>{stars(5)}</div><small class="kf-h" style="display:block;margin-top:0">Thu 4 Dec · verified booking</small><p class="rv-t">Nimal is a brilliant guide. He knew every family on the estate and we drank tea in a line house.</p></div></div>'''
CSS='''<style>.t7n{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 14px;box-shadow:0 6px 20px rgba(28,26,23,.08)}.t7n-h{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--mut)}.t7n-h svg{height:14px;width:auto}.t7n b{display:block;font-size:15px;margin-top:6px}.t7n p{font-size:14px;color:var(--body);margin-top:2px}
.t7e small{font-size:12px;color:var(--mut)}.t7e h3{font-size:20px;margin-top:8px}.t7ok{font-size:13px;font-weight:700;color:#1F6B3D;margin-top:10px}
.t7s{display:flex;align-items:center;gap:12px;margin-bottom:16px}.t7s>b{font-size:40px;line-height:1}.t7s small{display:block;font-size:13px;color:var(--mut);margin-top:2px}.t7w{border-color:var(--ink)!important}
.zchip{white-space:nowrap}</style>'''
F=[phone('t70a','T7.0a · Traveller · review invite · notification and email after the trip · phone',E0),phone('t70b','T7.0b · Traveller · my trips · past booking, write a review · phone',E1),phone('t70c','T7.0c · Traveller · listing reviews · write a review, completed bookings only · phone',E2)]
html=R['html'];old=''.join(R['F']);assert html.count(old)==1
html=html.replace(old,''.join(F)).replace('</head>',CSS+'</head>',1)
open(os.path.join(D,'t7e.html'),'w').write(html);print('ok',len(F))
