# Partner phones, batch 3 (13 Dec): joining (J2, J3, J6, J7, J10-J13), listing submission (L3-L8), reviews (P11.2-P11.4).
# Each phone frame reuses the exact content of its desktop frame, laid out for 390 px.
import os,re
D=os.path.dirname(os.path.abspath(__file__))
def ns(f,cut=None):
    n={'__file__':os.path.join(D,f)};s=open(os.path.join(D,f)).read()
    exec(s if cut is None else s.split(cut)[0],n);return n
SU=ns('gen_setup.py');LS=ns('gen_lst.py');RV=ns('gen_rvw.py');WT=ns('gen_wait.py','\nF=[]')
Q=ns('gen_pph1.py','# P2.2')
K=Q['K'];A=Q['A'];ic=K['ic'];phone=K['phone'];note=K['note'];cards=K['cards'];field=K['field'];area=K['area']
T,card,kv,pp,h2,bar,B,money=[Q[x] for x in 'T card kv pp h2 bar B money'.split()]
F=[]
def add(fid,name,body):F.append(phone(fid,name+' · phone',body))
def strip_footer(h):return re.sub(r'<div class="kft">.*?</div>(?=\s*$)','',h,flags=re.S)
def form(top,step,body,btns):return top+step+f'<div class="mb">{body}</div>'+bar(btns)

# ---- joining
jtop=SU['mtop']('');jstep=SU['mstep']
J6=SU['J5'].split('<div style="max-width:960px',1)[1];J6='<div style="'+J6.split('"',1)[1]
add('j6','J6 · Business setup · welcome · how you operate',SU['mtop']('').replace('<span class="sv">✓ Saved</span>','')+'<div class="mb">'+J6+'</div>'+bar([B('Start setup','pri')]))
add('j7','J7 · Business setup · step 1 basic information · private',form(jtop,jstep(1,'Basic information',0),SU['S1'],[B('Continue','pri')]))
add('j10','J10 · Business setup · step 3 ID · individual · photo can\'t be read',form(jtop,jstep(3,'Your ID',2),SU['S3i'],[B('Back'),B('Continue','pri')]))
add('j11','J11 · Business setup · step 4 payout details · optional',form(jtop,jstep(4,'Payout details',3),SU['S4'],[B('Add later'),B('Continue','pri')]))
add('j12','J12 · Business setup · step 5 review and submit',form(jtop,jstep(5,'Review and submit',4),SU['S5'],[B('Back'),B('Submit for review','pri')]))
add('j13','J13 · Business setup · what\'s missing after Continue',form(jtop,jstep(2,'Business details',1),SU['S2e'],[B('Back'),B('Continue','pri')]))
# J2 / J3 phone (dashboard state)
PHH='<div class="phh"><!--LOGO--><span class="icb">'+ic('bell')+'</span></div>'
J2=PHH+'<div class="phb"><span class="pill4 amb">2 things to fix</span><h2 class="h2p">Almost there. Our team needs two small changes.</h2><p class="pp2">Fix them below and send it back. Resubmitted profiles are checked first, usually within one business day.</p>'+\
'<div class="tlm"><div class="done"><i>✓</i>Submitted · Tue 9 Dec</div><div class="done"><i>✓</i>Reviewed · Wed 10 Dec, 11:20 AM</div><div class="now"><i></i>Your changes · 2 to fix</div><div><i></i>Approved</div></div>'+\
'<div class="card2 sm2"><b class="ttl">What to fix</b>'+WT['FIX']+'</div><p class="kf-h" style="text-align:center">Questions about the changes? <span class="lnk">Message Priya</span></p></div>'+bar([B('Send back for review','pri dis')])
add('j2','J2 · Profile needs changes · sent back by our team',J2)
J3=PHH+'<div class="phb"><span class="pill4 grn">Approved</span><h2 class="h2p">You\'re approved, Clinton. Let\'s get your first booking.</h2><p class="pp2">Approved Thu 11 Dec. Your public profile is live; travellers can book once you publish an experience.</p>'+\
'<div class="tlm"><div class="done"><i>✓</i>Submitted · Tue 9 Dec</div><div class="done"><i>✓</i>Reviewed · Thu 11 Dec</div><div class="done"><i>✓</i>Approved · Thu 11 Dec</div><div class="now"><i></i>Live · publish an experience</div></div>'+\
'<div class="card2 sm2"><b class="ttl">Your draft is ready to publish</b><img src="@img:kandy-temple:600" class="dimg" alt=""><b style="display:block;font-size:15px;margin-top:8px">Kandy temple and tea country</b><small class="kf-h" style="display:block;margin-top:0">Full day · from US$75 per person · 9 of 10 sections done · missing: cancellation policy</small><div class="bar4" style="margin-top:8px"><i style="width:90%"></i></div><span class="kb pri" style="width:100%;margin-top:12px">Finish and publish</span></div>'+\
'<div class="card2 sm2" style="margin-top:12px">'+WT['task']("done","Profile approved","Thu 11 Dec","")+WT['task']("todo","Add your bank details","Needed before your first payout.",'<span class="btn sm">Add</span>')+'</div></div>'+A['tb']('Today').replace('<em>2</em>','').replace('<em>1</em>','')
add('j3','J3 · Profile approved · publish your draft',J3)

# ---- listing submission
ltop=LS['mtop']();lstep=LS['mstep']
add('l3','L3 · Add an experience · step 3 what\'s included',form(ltop,lstep(3,'What\'s included'),LS['S3'],[B('Back'),B('Continue','pri')]))
add('l4','L4 · Add an experience · step 4 policies and booking',form(ltop,lstep(4,'Policies and booking'),LS['S4'],[B('Back'),B('Continue','pri')]))
add('l5','L5 · Add an experience · step 5 review and submit',form(ltop,lstep(5,'Review and submit'),'<div class="mpv">'+ic('compass','i s')+'See it as travellers do<span>Preview</span></div>'+LS['S5'],[B('Back'),B('Submit for review','pri')]))
add('l7','L7 · Experience needs changes · reviewer notes',form(ltop,'<div class="mst"><b>Our team asked for 2 changes</b><small>0 of 2 fixed</small></div>',LS['S7'],[B('Send back for review','pri dis')]))
def lr(img,t,meta,pill,cls,sub,act):return f'<div class="lrm"><img src="@img:{img}:200" alt=""><div><b>{t}</b><small>{meta}</small><small>{sub}</small><div style="display:flex;gap:8px;align-items:center;margin-top:8px"><span class="pill4 {cls}">{pill}</span><span class="kb sm" style="margin-left:auto">{act}</span></div></div></div>'
L6=PHH+'<div class="phb"><span class="pill4">With our team</span><h2 class="h2p">Sent. We\'ll check your experience by Fri 12 Dec.</h2><p class="pp2">"Tea country walk from Hatton" is with our team. We\'ll email you when it\'s live, or if anything needs a change. You can still edit it; edits don\'t move it back in the queue.</p>'+\
'<div class="tlm"><div class="done"><i>✓</i>Submitted · Thu 11 Dec, 2:40 PM</div><div class="now"><i></i>In review · by Fri 12 Dec</div><div><i></i>Live · travellers can book</div></div>'+\
'<div class="r1" style="margin-top:20px;align-items:center"><div><b style="font-size:18px">Your experiences</b><small style="display:block;font-size:13px;color:var(--mut)">1 live · 1 with our team · 1 draft</small></div><span class="kb pri sm">'+ic('plus','i s')+'New</span></div>'+\
lr('pidurangala','Tea country walk from Hatton','Private · 4 hours · US$200 per group','With our team','','Decision by Fri 12 Dec','Edit')+lr('kandy-temple','Kandy temple and tea country','Group · full day · US$75 pp','Live','grn','42 bookings · 4.9 ★','Edit')+lr('adams-peak','Adam\'s Peak night climb','Private · 9 hours','Draft','gry','Step 2 of 5 · edited Mon 8 Dec','Continue')+'</div>'+A['tb']('More').replace('<em>2</em>','').replace('<em>1</em>','')
add('l6','L6 · Experience sent · with our team · listings',L6)
L8=PHH+'<div class="phb"><span class="pill4 grn">Live</span><h2 class="h2p">Your experience is live. Travellers can book it now.</h2><p class="pp2">Approved Fri 12 Dec, 10:05 AM. It shows in search for Hatton, Nuwara Eliya and tea walks. New bookings appear in Bookings, and we email you each one.</p>'+\
'<div class="card2 sm2" style="margin-top:16px"><img src="@img:pidurangala:600" class="dimg" alt=""><b style="display:block;font-size:15px;margin-top:8px">Tea country walk from Hatton</b><small class="kf-h" style="display:block;margin-top:0">Private · 4 hours · US$200 per group · instant confirmation</small>'+\
'<div class="ki ro" style="margin-top:12px;font-size:13px">ceylonnooks.com/e/tea-walk-hatton<span class="kb sm">Copy</span></div><div style="display:flex;gap:8px;margin-top:12px"><span class="kb sm" style="flex:1">View as a traveller</span><span class="kb sm">Edit</span><span class="kb sm">Pause</span></div></div>'+\
note('<b>Editing a live experience.</b> Small changes (photo order, FAQs, what to bring) go live straight away. Changes to the price, policy or itinerary are checked by our team first; the current version stays bookable meanwhile.')+\
'<div class="card2 sm2" style="margin-top:12px"><b class="ttl">Next steps</b>'+WT['task']("done","First experience live","Fri 12 Dec","")+WT['task']("todo","Add your bank details","Needed for your first payout.",'<span class="btn sm">Add</span>')+WT['task']("todo","Add a second experience","",'<span class="btn sm">Start</span>')+'</div></div>'+A['tb']('More').replace('<em>2</em>','').replace('<em>1</em>','')
add('l8','L8 · Experience approved · live',L8)

# ---- reviews
RTOP=Q['HDR']
TASK=f'<div class="ph3">{ic("lft","i")}<span class="sp4"></span><span class="ib">{ic("help","i s")}</span></div>'
add('r2','P11.2 · Reviews · replying to a 2-star review',TASK+'<div class="pb">'+T('Reply to James')+'<div style="margin-top:12px">'+RV['R1o'].replace('<div class="rcomp-f"><small>Public on your experience and profile. You can edit it for 7 days.</small><span class="kb">Cancel</span><span class="kb pri">Post reply</span></div>','<p class="kf-h">Public on your experience and profile. You can edit it for 7 days.</p>')+'</div>'+\
'<div class="zbox" style="margin-top:12px"><h3>About this booking</h3><div class="kv"><span>Booking</span><b>CNE71230412</b></div><div class="kv"><span>Trip</span><b>Thu 4 Dec, 7:00 AM</b></div><div class="kv"><span>Pickup</span><b>Hotel Suisse, Kandy</b></div><p><span class="lnk">Open booking</span> · <span class="lnk">Open messages</span></p></div></div>'+bar([B('Cancel'),B('Post reply','pri')]))
MODB=RV['MOD'].split('<div class="mdl">',1)[1]
MODB=MODB.replace('<div class="mdl-h">','<div class="mdl-h2">').replace('<div class="mdl-f">','<div class="sbf2">')
add('r3','P11.3 · Reviews · ask us to remove a review · sheet',RTOP+'<div class="pb">'+T('Reviews')+'<div class="rlist">'+RV['R1']+'</div></div><div class="dim"></div><div class="sheet sh-rv"><span class="grab"></span>'+MODB.rsplit('</div>',1)[0]+'</div>')
add('r4','P11.4 · Reviews · removal decided · removed or kept',RTOP+'<div class="pb">'+T('Reviews','Removal requests you\'ve sent and what our team decided.')+'<div class="opts2" style="margin-top:12px"><span>All 58</span><span>Needs a reply 2</span><span class="on">Removal requests 3</span></div><div class="rlist">'+RV['OUT1']+RV['OUT2']+'</div></div>'+A['tb']('More').replace('<em>2</em>','').replace('<em>1</em>',''))

LSTEX=open(os.path.join(D,'gen_lst.py')).read().split("EX='<style>'+CSSW.replace('<style>','').replace('</style>','')+'''")[1].split("</style>'''")[0]
PH='''<style>
.mb .kh{margin-bottom:16px}.mb .kh h1{font-size:28px}.mb .kh p{font-size:14px}.mb .kh .k2{font-size:12px}
.mb .kx{padding:16px;border-radius:16px;margin-bottom:12px}.mb .kx-h h2{font-size:18px;flex-wrap:wrap}.mb .kr2,.mb .kr3{grid-template-columns:1fr!important;gap:0}
.mb .ko{grid-template-columns:1fr!important}.mb .ko-c{padding:12px 12px 12px 44px}.mb .ko-c.on{padding:11px 11px 11px 43px}.mb .ko-r{left:14px;top:14px}
.mb .kg{display:flex;width:100%}.mb .kg span{flex:1;justify-content:center;padding:8px 6px;font-size:13px;white-space:normal;text-align:center}
.mb .kft{display:none}.mb .kfr{grid-template-columns:24px 1fr auto;row-gap:4px}.mb .kfr-x{grid-column:2}
.mb .lph{grid-template-columns:repeat(3,1fr)}.mb .ltr-h,.mb .ltr-r{grid-template-columns:1fr 92px 56px;gap:8px}.mb .lad{grid-template-columns:1fr auto}.mb .lad>.lnk{grid-column:1/-1}
.mb .kerr{padding:12px 16px}.mb .kerr ul{margin-left:20px}.mb .kcb{font-size:13px}.mb .krv{grid-template-columns:28px 1fr}.mb .krv .lnk{grid-column:2}
.mb .kck{margin-top:12px}.mb .kn{margin-top:12px}.mb>div[style*="max-width"]{padding:0!important;max-width:none!important}
.dimg{width:100%;height:150px;object-fit:cover;border-radius:12px;margin-top:8px;display:block}
.lrm{display:grid;grid-template-columns:72px 1fr;gap:12px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px;margin-top:8px}.lrm img{width:72px;height:56px;border-radius:8px;object-fit:cover}.lrm b{display:block;font-size:15px;line-height:1.4}.lrm small{display:block;font-size:12px;line-height:1.5;color:var(--mut)}
.phone .rv{padding:16px;border-radius:16px}.phone .rv-t{font-size:14px}.phone .ract{justify-content:stretch}.phone .rrep{padding:12px}.phone .rtips{gap:4px 12px}.phone .rreq{flex-direction:column;gap:8px}
.sh-rv{max-height:none;padding-bottom:24px}.mdl-h2{display:flex;justify-content:space-between;gap:12px}.mdl-h2 h2{font-family:var(--h);font-size:22px;line-height:1.2}.mdl-h2 p{font-size:13px;color:var(--mut);margin-top:4px}
.sh-rv .mdl-q{margin-top:8px}.sh-rv .ko-c{padding:12px 12px 12px 44px}.sh-rv .ko-c.on{padding:11px 11px 11px 43px}.sh-rv .ko-r{left:14px;top:14px}.sh-rv .kf{margin-top:12px}
.sbf2{display:flex;flex-wrap:wrap;gap:8px;padding-top:12px;border-top:1px solid var(--line)}.sbf2 small{width:100%;font-size:12px;line-height:1.5;color:var(--mut)}.sbf2 .kb{flex:1}
.phone .rlist{margin-top:12px}
</style>'''
STAR=RV['STAR']
CSSW=open(os.path.join(D,'gen_wait.py')).read().split("CSSW='''")[1].split("'''")[0]
CSSP=open(os.path.join(D,'gen_pph1.py')).read().split("CSSP='''")[1].split("'''")[0]
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Partner phones 3</title><!--V2CSS--><!--PCSS-->'+A['CSS']+K['CSSK']+Q['P']['CSSM']+'<style>'+Q['CSSX'].replace('<style>','').replace('</style>','')+'</style>'+CSSW+'<style>'+LSTEX+'</style>'+RV['CSSR']+CSSP+PH+'</head><body><!--SPRITE-->'+K['UPI']+STAR+''.join(F)+'</body></html>'
open(os.path.join(D,'pph3.html'),'w').write(html);print('ok',len(F))
