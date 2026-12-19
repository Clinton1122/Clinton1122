# 14 Dec: Akila's comments on Add an experience (11, 12, 15, 17, 18, 19). Only the commented part changes.
import os,re
D=os.path.dirname(os.path.abspath(__file__))
def ns(f,cut=None):
    n={'__file__':os.path.join(D,f)};s=open(os.path.join(D,f)).read()
    exec(s if cut is None else s.split(cut)[0],n);return n
P3=ns('gen_pph3.py')            # phones batch 3 (also runs gen_lst as P3['LS'])
LS=P3['LS'];K=LS['K']
field,inp,area,sel,seg,chips,sec,note,ic,frame,phone=[K[x] for x in 'field inp area sel seg chips sec note ic frame phone'.split()]
def must(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90]);return s.replace(a,b)
S2,S3,S4=LS['S2'],LS['S3'],LS['S4']
# ---------- L2.1 Custom start time
old_start=field('Starts at',seg(['Sunrise','7:00 AM','Noon','Custom'],on=1))+field('Length',inp('4 hours'),'Ends at 11:00 AM.')
new_start=field('Starts at',seg(['Sunrise','7:00 AM','Noon','Custom'],on=3)+'<div class="ltm">'+sel('6')+'<span>:</span>'+sel('30')+sel('AM')+'</div>','Sri Lanka time. Sunrise moves through the year, so travellers see the time for their date, for example "Sunrise, about 6:05 AM".')+field('Length',inp('4 hours'),'Ends at 10:30 AM.')
S2a=must(S2,old_start,new_start)
S2a=must(S2a,"7:00 Meet at Hatton station · 7:30 Walk","6:30 Meet at Hatton station · 7:00 Walk")
# ---------- L2.2 price by group size
old_row='<div class="kr2" style="margin-top:0">'+field('Price for the whole group',inp('200.00'),'One price for 1 to 6 people.')+field('Currency',sel('US$ · US dollar'),'Travellers see prices in their own currency.')+'</div>'
new_row='<div class="kr2" style="margin-top:0">'+field('Currency',sel('US$ · US dollar'),'Travellers see prices in their own currency.')+'<div></div></div>'
S2b=must(S2,old_row,new_row)
old_seg=field('How is it priced?',seg(['Same price for any size','Changes with group size','Per person'],on=0))
tiers='<div class="lgs"><div class="lgs-h"><span>Group size</span><span>Price for the whole group</span><span></span></div>'+''.join(f'<div class="lgs-r"><div class="ki">{a}</div><div class="ki" style="justify-content:flex-start;gap:8px"><b>US$</b><span style="color:var(--line)">|</span>{b}</div><span class="lnk" style="font-size:13px">Remove</span></div>' for a,b in [('1 to 2 people','120.00'),('3 to 4 people','170.00'),('5 to 6 people','200.00')])+'<span class="kb sm" style="margin-top:8px">'+ic('plus','i s')+'Add a size</span><p class="kf-h">Sizes go up to 6 people, the largest group you set above.</p></div>'
S2b=must(S2b,old_seg,field('How is it priced?',seg(['Same price for any size','Changes with group size','Per person'],on=1))+tiers)
i0=S2b.index('<div class="lpr">');i1=S2b.index('</div>',S2b.index('Your commission rate is set in your partner agreement.'))+6
lpr='<div class="lpr"><div class="lpr-h lpr-hf">How this price works<span class="lpr-for">For '+seg(['1 to 2','3 to 4','5 to 6'],on=1)+'</span></div><div class="lpr-r"><span>Your price</span><b>US$170.00</b></div><div class="lpr-r"><span>Platform fee, paid by the traveller</span><b>+ US$17.00</b></div><div class="lpr-r"><span>VAT</span><b>Not registered</b></div><div class="lpr-r tot"><span>Travellers pay</span><b>US$187.00</b></div><div class="lpr-r"><span>Your commission</span><b>− US$17.00</b></div><div class="lpr-r tot g"><span>You receive</span><b>US$153.00 <small>≈ LKR 46,053</small></b></div><p class="kf-h">Paid in LKR at the rate on payout day. Your commission rate is set in your partner agreement.</p></div>'
S2b=S2b[:i0]+lpr+S2b[i1:]
# ---------- L3.1 adding a question
old_q='<div class="lfq"><b>What if it rains?</b><p>We walk in light rain; the estate path is safe. In heavy rain we move breakfast earlier and shorten the ridge walk.</p></div><div class="lfq"><b>Can children join?</b><p>Yes, from 5 years. The walk is about 6 km with gentle climbs.</p></div><span class="kb sm" style="margin-top:12px">'+ic('plus','i s')+'Add a question</span>'
ed='<span class="lfq-a"><span class="lnk">Edit</span><span class="lnk">Delete</span></span>'
new_q=('<div class="lfq"><b>What if it rains?</b>'+ed+'<p>We walk in light rain; the estate path is safe. In heavy rain we move breakfast earlier and shorten the ridge walk.</p></div><div class="lfq"><b>Can children join?</b>'+ed+'<p>Yes, from 5 years. The walk is about 6 km with gentle climbs.</p></div>'
 '<div class="lfq lfq-new"><div class="lfq-s"><span class="kf-h" style="margin:0">Suggestions</span><div class="kc"><span>What should I bring?</span><span>Is it suitable for older travellers?</span><span class="on">Is there a toilet stop?</span></div></div>'
 +field('Question',inp('Is there a toilet stop on the way?',cls='fo'),cnt='34 / 120')+field('Answer',area('Yes. We stop at the Dunkeld tea factory after about an hour.',h=64),cnt='59 / 500')
 +'<div class="lfq-b"><span class="kb sm">Cancel</span><span class="kb sm blk">Save question</span></div></div><p class="kf-h">3 of 8 questions. Tap a suggestion to start from it.</p>')
S3a=must(S3,old_q,new_q)
# ---------- L4.1 / L4.2 add-ons (only the Add-ons card is used; it is swapped into the current L4 in Figma)
old_ad=sec('Add-ons','Optional extras guests can add at checkout.','<div class="lad"><div><b>Private transfer from Kandy</b><small>Per vehicle · up to 6 guests</small></div><b>US$45.00</b><span class="lnk" style="font-size:13px">Edit</span></div>'+'<span class="kb sm" style="margin-top:12px">'+ic('plus','i s')+'Add an add-on</span><p class="kf-h">Enter your price before VAT. The platform fee and any VAT are added the same way as your main price.</p>',tag='Optional')
empty=sec('Add-ons','Offer extras like a private transfer or lunch. Guests add them at checkout.','<span class="kb sm">'+ic('plus','i s')+'Add an add-on</span>',tag='Optional')
form_=sec('Add-ons','Optional extras guests can add at checkout.','<div class="lfq lfq-new" style="margin-top:0"><div class="kr2" style="margin-top:0">'+field('Name',inp('Private transfer from Kandy',cls='fo'),cnt='26 / 60')+field('Your price, before VAT','<div class="ki" style="justify-content:flex-start;gap:8px"><b>US$</b><span style="color:var(--line)">|</span>45.00</div>')+'</div>'
 +field('Charged',seg(['Per person','Per group','Per vehicle'],on=2))+'<div class="kr2">'+field('Limit',inp('Up to 6 guests'),'Leave empty for no limit.',opt='Optional')+'<div></div></div>'
 +field('Description',area('Air-conditioned car from your Kandy hotel to Hatton station, about 2 hours.',h=64),opt='Optional',cnt='72 / 200')
 +'<div class="lfq-b"><span class="kb sm">Cancel</span><span class="kb sm blk">Save add-on</span></div></div><p class="kf-h">Enter your price before VAT. The platform fee and any VAT are added the same way as your main price.</p>',tag='Optional')
S4e=must(S4,old_ad,empty);S4f=must(S4,old_ad,form_)
# ---------- desktop frames
TB,steps,right=LS['TB'],LS['steps'],LS['right']
L21=TB()+'<div class="kw">'+steps(2,(1,))+'<div>'+S2a+'</div>'+right([('Private or group','ok','Private'),('Format and times','ok','6:30 AM · 4 h'),('Who can join','ok','1 to 6'),('Price','ok','US$200')])+'</div>'
L22=TB()+'<div class="kw">'+steps(2,(1,))+'<div>'+S2b+'</div>'+right([('Private or group','ok','Private'),('Format and times','ok','7 AM · 4 h'),('Who can join','ok','1 to 6'),('Price','ok','US$120 to 200')],price='From US$132',sub='for 1 to 2 people · private')+'</div>'
L31=TB()+'<div class="kw">'+steps(3,(1,2))+'<div>'+S3a+'</div>'+right([('How guests join','ok','2 ways'),('Included and not','ok',''),('Fitness and insurance','ok',''),('FAQs','ok','3 · optional')])+'</div>'
V41=TB()+'<div class="kw">'+steps(4,(1,2,3))+'<div>'+S4e+'</div></div>'
V42=TB()+'<div class="kw">'+steps(4,(1,2,3))+'<div>'+S4f+'</div></div>'
# L6 with the P7.1 cards
DA=K['A'];pill=DA['pill']
def lc(img,st,title,sub,meta1,meta2,extra='',typ='Experience'):
    return f'<div class="zl"><div class="imgw"><img src="@img:{img}:600" alt=""><span class="ttag">{typ}</span><span class="kebab" aria-label="More actions"><svg class="i s"><use href="#more"/></svg></span></div><div class="b2">{st}<b>{title}</b><small>{sub}</small>{extra}<div class="meta"><span>{meta1}</span><span>{meta2}</span></div></div></div>'
L6=LS['L6']
i0=L6.index('<div class="card2" style="margin-top:20px"><div class="ch"><div><h2>Your experiences</h2>');i1=L6.rindex('</div></div>')
cards_='''<div class="l6l"><div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end;margin:0"><div><h2>Your listings</h2><p>1 live, 1 waiting for our team, 1 draft.</p></div><span class="btn p"><svg class="i s"><use href="#plus"/></svg>New listing</span></div>
<div class="ztype"><span class="zchip on">All types</span><span class="zchip">Experiences 3</span><span class="zchip">Stays <small>coming soon</small></span><span class="zchip">Transport <small>coming soon</small></span></div>
<div class="zfil" style="margin-top:10px"><span class="zchip on">All 3</span><span class="zchip">Live 1</span><span class="zchip">With our team 1</span><span class="zchip">Drafts 1</span><span class="zchip">Paused 0</span></div>
<div class="zlist">'''+lc('pidurangala',pill('With our team','info'),'Tea country walk from Hatton, with breakfast on an estate','Private · 4 hours · US$200 per group','Sent Thu 11 Dec','Decision by Fri 12 Dec')+lc('kandy-temple',pill('Live','ok'),'Kandy temple and tea country','US$75 per person · Moderate policy','<b>4.9</b> · 42 bookings','Next: Sat 13 Dec')+lc('adams-peak',pill('Draft, step 2 of 5','neu'),'Adam\'s Peak night climb','Next: itinerary and price','Last edited Mon 8 Dec','<span class="link">Continue</span>','<div class="zprog"><i style="width:20%"></i></div>')+'</div></div>'
L6n=L6[:i0]+cards_+L6[i1:]
DF=[frame('l21','L2.1 · Add an experience · step 2 · start time, Custom picked · desktop',L21),frame('l22','L2.2 · Add an experience · step 2 · price changes with group size · desktop',L22),
    frame('l31','L3.1 · Add an experience · step 3 · adding a question · desktop',L31),frame('v41','V4.1 · addons empty',V41),frame('v42','V4.2 · addon form',V42),frame('l6n','L6 · Experience sent · with our team · listings · desktop',L6n)]
CSS14='''<style>
.ltm{display:grid;grid-template-columns:88px 8px 88px 88px;gap:8px;align-items:center;margin-top:8px}.ltm>span{text-align:center;font-weight:700}
.lgs{margin-top:16px}.lgs-h,.lgs-r{display:grid;grid-template-columns:1fr 1fr 64px;gap:12px;align-items:center}.lgs-h{font-size:13px;font-weight:700;color:var(--mut);margin-bottom:8px}.lgs-r+.lgs-r{margin-top:8px}
.lpr-hf{display:flex;align-items:center;justify-content:space-between;gap:8px 12px;flex-wrap:wrap}.lpr-for .kg span,.zchip{white-space:nowrap}.lpr-for{display:flex;align-items:center;gap:8px;font-size:13px;font-weight:700;color:var(--mut)}.lpr-for .kg span{min-height:32px;padding:4px 10px;font-size:13px}
.lfq{position:relative}.lfq-a{position:absolute;right:16px;top:14px;display:flex;gap:12px;font-size:13px}
.lfq-new{border:1px solid var(--ink)!important;background:#fff}.lfq-s{margin-bottom:12px}.lfq-s .kc{margin-top:8px}.lfq-b{display:flex;gap:8px;justify-content:flex-end;margin-top:16px}
.l6l{margin-top:24px}.l6l h2{font-size:24px;line-height:1.2}.l6l p{font-size:15px;color:var(--body);margin-top:4px}.l6l .ztype{margin-top:16px}
</style>'''
open(os.path.join(D,'l14d.html'),'w').write(K['page']('Listing states 14 Dec',DF,LS['EX']+CSS14));
# ---------- phones
add=P3['add'];form=P3['form'];ltop=P3['ltop'];lstep=P3['lstep'];B=P3['B'];F=P3['F']
n0=len(F)
add('l31','L3.1 · Add an experience · step 3 · adding a question',form(ltop,lstep(3,'What\'s included'),S3a,[B('Back'),B('Continue','pri')]))
add('v41','V4.1 · addons empty',form(ltop,lstep(4,'Policies and booking'),S4e,[B('Back'),B('Continue','pri')]))
add('v42','V4.2 · addon form',form(ltop,lstep(4,'Policies and booking'),S4f,[B('Back'),B('Continue','pri')]))
P2=LS['P2']
old_p=LS['field']('Price for the whole group',inp('200.00'))+LS['field']('Currency',sel('US$ · US dollar'))
assert P2.count(old_p)==1
mt='<div class="lgs"><div class="lgs-h"><span>Group size</span><span>Price</span><span></span></div>'+''.join(f'<div class="lgs-r"><div class="ki">{a}</div><div class="ki">US$ {b}</div><span class="lnk" style="font-size:13px">Remove</span></div>' for a,b in [('1 to 2','120.00'),('3 to 4','170.00'),('5 to 6','200.00')])+'<span class="kb sm" style="margin-top:8px">'+ic('plus','i s')+'Add a size</span></div>'
P2b=P2.replace(old_p,field('Currency',sel('US$ · US dollar'))+field('How is it priced?',seg(['Same for any size','By group size','Per person'],on=1))+mt)
i0=P2b.index('<div class="lpr">');i1=P2b.index('</p></div>',i0)+10
P2b=P2b[:i0]+'<div class="lpr"><div class="lpr-h lpr-hf">How this price works<span class="lpr-for">'+seg(['1–2','3–4','5–6'],on=1)+'</span></div><div class="lpr-r"><span>Your price</span><b>US$170.00</b></div><div class="lpr-r"><span>Platform fee</span><b>+ US$17.00</b></div><div class="lpr-r tot"><span>Travellers pay</span><b>US$187.00</b></div><div class="lpr-r"><span>Commission</span><b>− US$17.00</b></div><div class="lpr-r tot g"><span>You receive</span><b>US$153.00</b></div><p class="kf-h">≈ LKR 46,053 for 3 to 4 people, paid in LKR on payout day.</p></div>'+P2b[i1:]
F.append(phone('l101','L10.1 · Add an experience · price changes with group size · phone',P2b))
# L6 phone: P7.1 phone cards
card,pp=P3['card'],P3['pp']
def li(img,t,st,cls,sub,nxt):return card(f'<div class="r1" style="align-items:center"><div style="display:flex;gap:12px;align-items:center"><img src="@img:{img}:160" class="thm" alt=""><div><b>{t}</b><small>{sub}</small></div></div><span class="ract-m2">{ic("more")}</span></div><div class="r2">{pp(st,cls)}<small class="hw2">{nxt}</small></div>')
L6p=P3['L6']
j0=L6p.index('<div class="r1" style="margin-top:20px;align-items:center"><div><b style="font-size:18px">Your experiences</b>');j1=L6p.index(P3['A']['tb']('More').replace('<em>2</em>','').replace('<em>1</em>',''))-6
newp=('<div class="r1" style="margin-top:20px;align-items:center"><div><b style="font-size:18px">Your listings</b><small style="display:block;font-size:13px;color:var(--mut)">1 live · 1 with our team · 1 draft</small></div><span class="kb pri sm">'+ic('plus','i s')+'New</span></div>'
 '<div class="ztype" style="margin-top:12px;flex-wrap:wrap"><span class="zchip on">All 3</span><span class="zchip">Live 1</span><span class="zchip">With our team 1</span><span class="zchip">Drafts 1</span></div><div class="cards" style="margin-top:12px">'
 +li('pidurangala','Tea country walk from Hatton','With our team','s-wait','Private · 4 hours · US$200 per group','Decision by Fri 12 Dec')+li('kandy-temple','Kandy temple and tea country','Live','s-ok','US$75 per person · Moderate','4.9 · 42 bookings · next Sat 13 Dec')+li('adams-peak','Adam\'s Peak night climb','Draft, step 2 of 5','s-neu','Next: itinerary and price','Last edited Mon 8 Dec')+'</div>')
L6pn=L6p[:j0]+newp+L6p[j1:]
F.append(K['phone']('l6p','L6 · Experience sent · with our team · listings · phone',L6pn))
html=P3['html'];old=''.join(F[:n0])
assert html.count(old)==1
html=html.replace(old,''.join(F[n0:])).replace('</head>',CSS14+'</head>',1)
open(os.path.join(D,'l14p.html'),'w').write(html);print('ok',len(DF),len(F)-n0)
