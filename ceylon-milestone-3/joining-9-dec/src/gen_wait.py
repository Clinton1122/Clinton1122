# Partner joining: the screen after submitting the profile (under review), plus needs-changes, approved and phone.
import os
D=os.path.dirname(os.path.abspath(__file__))
A={'__file__':os.path.join(D,'gen_dash.py')};exec(open(os.path.join(D,'gen_dash.py')).read().split('F=[]')[0],A)
frame=A['frame'];phone=A['phone']
def side(locked=True):
    items=[('today','Today','',False),'Work',('cal','Bookings','',locked),('back','Refunds','',locked),('chat','Messages','',False),'Your business',('compass','Listings','',False),('wallet','Money','',False),('user','Account','',False)]
    h='<div class="side"><div class="lg2"><!--LOGO--><span>Partner</span></div>'
    for it in items:
        if isinstance(it,str):h+=f'<div class="grp">{it}</div>';continue
        i,n,c,lk=it;cl=' class="on"' if n=='Today' else (' class="lk"' if lk else '')
        h+=f'<a{cl}><svg class="i"><use href="#{i}"/></svg>{n}{"<span class=lkm>After approval</span>" if lk else ""}</a>'
    return h+'<div class="who4"><span class="me">CA</span><div><b>Clinton Adeosun</b><small>Individual partner</small></div></div></div>'
TOP='<div class="topb"><span class="sp" style="flex:1"></span><span class="slt"><svg class="i s"><use href="#clock"/></svg>Sri Lanka <b>5:20 PM</b></span><span class="icb"><svg class="i"><use href="#help"/></svg></span><span class="icb"><svg class="i"><use href="#bell"/></svg></span></div>'
def shell(body,locked=True):return f'<div class="shell">{side(locked)}<div class="mainc">{TOP}{body}</div></div>'
def tl(steps):
    return '<div class="tl2">'+''.join(f'<div class="t {s}"><i>{"✓" if s=="done" else ""}</i><b>{a}</b><span>{b}</span></div>' for a,b,s in steps)+'</div>'
def task(state,t,s,btn,tag=''):
    return f'<div class="tk {state}"><span class="ck">{"✓" if state=="done" else ""}</span><div><b>{t}{f" <em class=tg3>{tag}</em>" if tag else ""}</b><small>{s}</small></div>{btn}</div>'
PROF='''<div class="pp"><div class="cv"><img src="@img:sigiriya:600" alt=""></div><div class="av"><img src="@img:galle-fort:160" alt=""></div><b>Clinton (test account)</b><small>Independent host · Colombo · 1 to 3 years · English</small><p>TEST ACCOUNT for design review, not a real business…</p><span class="link">See your full profile</span></div>'''
SENT='''<div class="zbox"><h3>What you sent</h3>
<div class="kv"><span>Basic information</span><b class="okk">✓ Received</b></div><div class="kv"><span>Your details and photos</span><b class="okk">✓ Received</b></div><div class="kv"><span>NIC, front and back</span><b class="okk">✓ Received</b></div><div class="kv"><span>SLTDA licence</span><b class="mut2">Not yet, that's fine</b></div><div class="kv"><span>Bank details</span><b class="wrn2">Not added</b></div>
<p class="fn4">Need to change something? <span class="link">Edit your profile</span>. You keep your place in the queue.</p></div>'''
CHECK='''<div class="zbox"><h3>What our team checks</h3><ul class="ul3"><li>Your name matches your NIC or passport</li><li>Your photos are your own and show you or your work</li><li>Your introduction describes what you offer</li><li>For some experience types, an SLTDA licence</li></ul></div>
<div class="zbox"><h3>Questions?</h3><p class="fn4" style="margin-top:4px">Message the partner team. We usually reply within a few hours.</p><span class="btn sm" style="width:100%;margin-top:10px">Message our team</span></div>'''
W1=shell(f'''<div class="px-p" style="padding-top:28px;padding-bottom:56px">
<div class="hero"><div><span class="pill4">Under review</span><h1>Thanks, Clinton. Your profile is with our team.</h1><p>We'll decide by <b>Thu 11 Dec</b> and email you at calebclintonadeosun+individual@gmail.com. Meanwhile, get everything ready so you can go live the moment you're approved.</p></div>
{tl([("Submitted","Tue 9 Dec, 5:14 PM","done"),("In review","By Thu 11 Dec","now"),("Approved","You can publish","next"),("Live","Travellers can book","next")])}</div>
<div class="wg"><div>
<div class="card2"><div class="ch"><div><h2>Get ready to go live</h2><p>Do these now. None of them slow down your review.</p></div><div class="prog"><b>1 of 4</b><span>done</span><div class="bar4"><i style="width:25%"></i></div></div></div>
{task("done","Profile submitted","Tue 9 Dec, 5:14 PM","")}
{task("todo","Draft your first experience","Write it now and save it. It goes live as soon as your profile is approved.",'<span class="btn sm p">Start a draft</span>',"Most important")}
{task("todo","Add your bank details","Needed before your first payout. Payouts run every Tuesday and Friday.",'<span class="btn sm">Add bank details</span>')}
{task("todo","Get 8 or more photos ready","Bright, wide photos of the actual experience get more bookings.",'<span class="btn sm">See photo tips</span>')}
</div>
<div class="card2" style="margin-top:16px"><div class="ch"><div><h2>Your first experience</h2><p>Not started. Drafts are private until you publish.</p></div></div>
<div class="dr"><div class="drp"><svg class="i"><use href="#compass"/></svg></div><div><b>Pick a type to start</b><small>Tour or walk · Safari · Boat trip · Class or workshop · Something else</small></div><span class="btn sm">Start a draft</span></div></div>
</div><div class="zside">{PROF}{SENT}{CHECK}</div></div></div>''')
# needs changes
FIX='''<div class="fx"><div class="fxh"><span class="pill4 amb">Needs a change</span><b>NIC photos</b></div><p class="rn">"The back of your NIC is blurry and the number can't be read. Please upload a clearer photo." · Priya, partner team</p><span class="btn sm p">Upload a new photo</span></div>
<div class="fx"><div class="fxh"><span class="pill4 amb">Needs a change</span><b>Your introduction</b></div><p class="rn">"Please say what kinds of experiences you run and where. At the moment it doesn't describe what travellers would book." · Priya</p><span class="btn sm p">Edit introduction</span></div>
<div class="fx ok"><div class="fxh"><span class="pill4 grn">Approved</span><b>Name, photos and everything else</b></div><p class="rn">No changes needed.</p></div>'''
W2=shell(f'''<div class="px-p" style="padding-top:28px;padding-bottom:56px">
<div class="hero amb"><div><span class="pill4 amb">2 things to fix</span><h1>Almost there. Our team needs two small changes.</h1><p>Fix them below and send it back. Resubmitted profiles are checked first, usually within one business day.</p></div>
{tl([("Submitted","Tue 9 Dec","done"),("Reviewed","Wed 10 Dec, 11:20 AM","done"),("Your changes","2 to fix","now"),("Approved","","next")])}</div>
<div class="wg"><div><div class="card2"><div class="ch"><div><h2>What to fix</h2><p>Only these two. Everything else is already approved.</p></div></div>{FIX}
<div class="rsb"><span>0 of 2 fixed</span><span class="btn p dis">Send back for review</span></div></div></div>
<div class="zside">{PROF}<div class="zbox"><h3>Questions about the changes?</h3><p class="fn4">Reply to Priya directly.</p><span class="btn sm" style="width:100%;margin-top:10px">Message Priya</span></div></div></div></div>''')
# approved
W3=shell(f'''<div class="px-p" style="padding-top:28px;padding-bottom:56px">
<div class="hero grn"><div><span class="pill4 grn">Approved</span><h1>You're approved, Clinton. Let's get your first booking.</h1><p>Approved Thu 11 Dec. Your public profile is live; travellers can book once you publish an experience.</p></div>
{tl([("Submitted","Tue 9 Dec","done"),("Reviewed","Thu 11 Dec","done"),("Approved","Thu 11 Dec","done"),("Live","Publish an experience","now")])}</div>
<div class="wg"><div><div class="card2"><div class="ch"><div><h2>Your draft is ready to publish</h2><p>You wrote this while you waited.</p></div></div>
<div class="dr big"><img src="@img:kandy-temple:300" alt=""><div><b>Kandy temple and tea country</b><small>Full day · from US$75 per person · 9 of 10 sections done</small><div class="bar4" style="margin-top:8px"><i style="width:90%"></i></div><small style="margin-top:6px">Missing: cancellation policy</small></div><span class="btn p">Finish and publish</span></div></div>
<div class="card2" style="margin-top:16px">{task("done","Profile approved","Thu 11 Dec","")}{task("todo","Add your bank details","Needed before your first payout on Tuesday or Friday.",'<span class="btn sm">Add bank details</span>')}</div></div>
<div class="zside">{PROF}</div></div></div>''',locked=False)
# phone
PH=f'''<div class="phh"><!--LOGO--><span class="icb"><svg class="i"><use href="#bell"/></svg></span></div><div class="phb">
<span class="pill4">Under review</span><h2 class="h2p">Your profile is with our team</h2><p class="pp2">Decision by <b>Thu 11 Dec</b>. We'll email you.</p>
<div class="tlm"><div class="done"><i>✓</i>Submitted · Tue 9 Dec</div><div class="now"><i></i>In review · by Thu 11 Dec</div><div><i></i>Approved, then live</div></div>
<div class="card2 sm2"><b class="ttl">Get ready to go live · 1 of 4</b>
{task("todo","Draft your first experience","Goes live when you're approved.",'<span class="btn sm p">Start</span>')}
{task("todo","Add your bank details","Needed for your first payout.",'<span class="btn sm">Add</span>')}</div>
<div class="kvp"><span>Need to change something?</span><span class="link">Edit profile</span></div></div>'''
F=[]
F.append(frame('w1','J1 · Profile under review · while you wait · desktop',W1))
F.append(frame('w2','J2 · Profile needs changes · sent back by our team · desktop',W2))
F.append(frame('w3','J3 · Profile approved · publish your draft · desktop',W3))
F.append(phone('w4','J4 · Profile under review · phone',PH+A['tb']('Today').replace('<em>2</em>','').replace('<em>1</em>','')))
F.append('''<div class="fig-frame doc" id="w0" data-name="J0 · Notes · the screen after submitting the profile" style="width:1440px">
<div class="k">Partner joining · after submitting</div><h1 style="font-size:40px">After submitting: from waiting to getting ready</h1>
<p class="lede">The live screen is a status page with nothing to do: a timeline that only says "1 to 2 business days" and three loose tips. The redesign turns the wait into preparation, so partners go live with an experience ready the day they're approved.</p>
<div class="c2" style="margin-top:36px;gap:48px"><div><h2>What changes</h2><ul class="ul2">
<li><b>A real date.</b> "Decision by Thu 11 Dec" instead of "1 to 2 business days", with the time it was submitted.</li>
<li><b>Draft the first experience now.</b> The most useful thing to do while waiting. It stays private and is ready to publish on approval (needs the listing form to allow drafts before approval).</li>
<li><b>What you sent and what we check.</b> Partners see their documents were received, what's missing, and what reviewers look for, so fewer profiles come back.</li>
<li><b>Edit without losing your place</b> in the queue, and a direct way to message the partner team.</li>
<li><b>Locked areas say why.</b> Bookings and Refunds show "After approval" instead of empty pages.</li></ul></div>
<div><h2>The other states</h2><ul class="ul2">
<li><b>J2 Needs changes.</b> Only the items to fix, each with the reviewer's note and a button that goes straight to it. Resubmitted profiles are checked first.</li>
<li><b>J3 Approved.</b> Leads straight to publishing the draft written while waiting.</li>
<li><b>J4 Phone.</b> The same content, shortest first: status, date, the two most useful tasks.</li>
<li>Emails at each step match these screens.</li></ul></div></div></div>''')
CSSW='''<style>
.side a.lk{color:#A1A1AA}.side a.lk svg{color:#D4D4D8}.lkm{margin-left:auto;font-size:11px;font-weight:700;color:#A1A1AA;white-space:nowrap}
.hero{display:grid;grid-template-columns:1fr 540px;gap:32px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:24px;padding:28px 32px}.hero h1{font-family:var(--h);font-size:30px;letter-spacing:-.5px;margin-top:10px;line-height:1.15}.hero p{font-size:15px;color:var(--body);margin-top:8px;line-height:1.55}
.hero.amb{background:#FFFBEB;border-color:#F5DFA3}.hero.grn{background:#F0F8F3;border-color:#CBE6D5}
.pill4{display:inline-block;font-size:12px;font-weight:800;padding:4px 10px;border-radius:999px;background:#EFF5FF;color:#1E4FA8}.pill4.amb{background:#FEF3C7;color:#92400E}.pill4.grn{background:#DCF2E4;color:#1F6B3D}
.tl2{display:grid;grid-template-columns:repeat(4,1fr)}.t{position:relative;padding-top:34px;font-size:12.5px}.t i{position:absolute;top:0;left:0;width:24px;height:24px;border-radius:50%;background:#fff;border:2px solid var(--inp);display:grid;place-items:center;font-style:normal;font-size:12px;font-weight:900;color:#fff;z-index:1}.t:not(:last-child)::after{content:"";position:absolute;top:11px;left:24px;right:0;height:2px;background:var(--inp)}
.t.done i{background:var(--ok);border-color:var(--ok)}.t.done::after{background:var(--ok)}.t.now i{border:6px solid var(--pri)}.t b{display:block;font-size:13.5px}.t span{color:var(--mut)}.t.next b{color:var(--mut)}
.wg{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:24px;margin-top:20px;align-items:start}
.card2{background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px 22px}.ch{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;margin-bottom:8px}.ch h2{font-size:18px;font-weight:800}.ch p{font-size:13.5px;color:var(--mut);margin-top:2px}
.prog{text-align:right;min-width:140px}.prog b{font-size:15px}.prog span{font-size:12.5px;color:var(--mut);margin-left:4px}.bar4{height:6px;background:var(--tray);border-radius:3px;overflow:hidden;margin-top:6px}.bar4 i{display:block;height:100%;background:var(--ok)}
.tk{display:grid;grid-template-columns:28px 1fr auto;gap:14px;align-items:center;padding:14px 0;border-top:1px solid var(--line)}.tk .ck{width:24px;height:24px;border-radius:50%;border:2px solid var(--inp);display:grid;place-items:center;color:#fff;font-size:12px;font-weight:900}.tk.done .ck{background:var(--ok);border-color:var(--ok)}.tk.done b{color:var(--mut);text-decoration:line-through}.tk b{font-size:15px}.tk small{display:block;font-size:13px;color:var(--mut);margin-top:2px}
.tg3{font-style:normal;font-size:11px;font-weight:800;color:var(--pri);background:#FDF1EA;border-radius:6px;padding:2px 7px;margin-left:6px;text-decoration:none;display:inline-block}
.dr{display:grid;grid-template-columns:52px 1fr auto;gap:14px;align-items:center;border:1px dashed var(--inp);border-radius:16px;padding:14px 16px;margin-top:8px}.drp{width:52px;height:52px;border-radius:12px;background:#FDF1EA;display:grid;place-items:center;color:var(--pri)}.dr b{font-size:15px}.dr small{display:block;font-size:13px;color:var(--mut)}
.dr.big{grid-template-columns:120px 1fr auto;border-style:solid}.dr.big img{width:120px;height:84px;object-fit:cover;border-radius:12px}
.pp{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;padding-bottom:16px}.pp .cv img{width:100%;height:110px;object-fit:cover;display:block}.pp .av{margin:-30px 0 0 18px}.pp .av img{width:60px;height:60px;border-radius:50%;border:3px solid #fff;object-fit:cover}.pp b,.pp small,.pp p,.pp .link{display:block;margin:0 18px}.pp b{font-size:16px;margin-top:6px}.pp small{font-size:12.5px;color:var(--mut)}.pp p{font-size:13px;color:var(--body);margin-top:6px}.pp .link{font-size:13px;margin-top:8px}
.okk{color:var(--ok)!important}.mut2{color:var(--mut)!important;font-weight:600}.wrn2{color:#B45309!important}.fn4{font-size:13px;color:var(--body);margin-top:10px;line-height:1.5}
.ul3{margin:8px 0 0 18px;font-size:13.5px;color:var(--body);display:flex;flex-direction:column;gap:6px}
.fx{border:1px solid #F5DFA3;background:#FFFDF5;border-radius:16px;padding:14px 16px;margin-top:10px}.fx.ok{border-color:#CBE6D5;background:#F7FBF8}.fxh{display:flex;gap:10px;align-items:center}.fxh b{font-size:15px}.rn{font-size:13.5px;color:var(--body);margin:8px 0 10px;font-style:italic}
.rsb{display:flex;justify-content:space-between;align-items:center;margin-top:16px;padding-top:14px;border-top:1px solid var(--line);font-size:13.5px;color:var(--mut);font-weight:700}.btn.dis{opacity:.45}
.ul2{margin-top:12px;padding-left:18px;font-size:15px;line-height:1.55;color:var(--body);display:flex;flex-direction:column;gap:10px}.ul2 b{color:var(--ink)}
.phh{display:flex;justify-content:space-between;align-items:center;padding:10px 16px;background:#fff;border-bottom:1px solid var(--line)}.phh svg{height:22px;width:auto}
.phb{padding:16px}.h2p{font-family:var(--h);font-size:22px;margin-top:8px;line-height:1.2}.pp2{font-size:14px;color:var(--body);margin-top:4px}
.tlm{margin:14px 0;display:flex;flex-direction:column;gap:8px;font-size:13.5px}.tlm div{display:flex;align-items:center;gap:10px;color:var(--mut)}.tlm i{width:18px;height:18px;border-radius:50%;border:2px solid var(--inp);display:grid;place-items:center;font-style:normal;font-size:10px;color:#fff}.tlm .done{color:var(--ink)}.tlm .done i{background:var(--ok);border-color:var(--ok)}.tlm .now{color:var(--ink);font-weight:700}.tlm .now i{border:5px solid var(--pri)}
.card2.sm2{padding:12px 14px}.ttl{font-size:14px}.sm2 .tk{grid-template-columns:24px 1fr auto;gap:10px}.sm2 .tk b{font-size:14px}.sm2 .tg3{display:none}
.kvp{display:flex;justify-content:space-between;font-size:13.5px;margin-top:14px;color:var(--body)}
</style>'''
TODAY='<svg width="0" height="0" style="position:absolute"><symbol id="today" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></symbol></svg>'
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Partner joining</title><!--V2CSS--><!--PCSS-->'+A['CSS']+CSSW+'</head><body><!--SPRITE-->'+TODAY+''.join(F)+'</body></html>'
open(os.path.join(D,'wait.html'),'w').write(html);print('ok')
