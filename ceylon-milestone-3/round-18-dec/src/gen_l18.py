# 18 Dec: Akila's comments 03, 04, 05 on Add an experience step 2. New states next to L2; only the commented part changes.
# L2.3 Multiple stops picked (03), L2.4 Several options picked (04), L2.5 Per person pricing (05). Desktop and phone.
import os,re
D=os.path.dirname(os.path.abspath(__file__))
def ns(f,cut=None):
    n={'__file__':os.path.join(D,f)};s=open(os.path.join(D,f)).read()
    exec(s if cut is None else s.split(cut)[0],n);return n
P3=ns('gen_pph3.py');LS=P3['LS'];K=LS['K']
field,inp,area,sel,seg,chips,sec,note,ic,frame,phone,cards=[K[x] for x in 'field inp area sel seg chips sec note ic frame phone cards'.split()]
def must(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90]);return s.replace(a,b)
S2=LS['S2']
FMT=[('One session','A set start time and length.','6-hour city tour at 9 AM'),('Several options','The same experience at different times or lengths.','Safari: 4, 6 or 8 hours'),('Multiple stops','A planned route with several stops, in one day or over several days.','Anuradhapura day trip, 20 stops')]
fmt0=cards(FMT,on=0,cols=3)
when=('<div class="kr2">'+field('Starts at',seg(['Sunrise','7:00 AM','Noon','Custom'],on=1))+field('Length',inp('4 hours'),'Ends at 11:00 AM.')+'</div>'+
 field('What happens',area('7:00 Meet at Hatton station · 7:30 Walk through Dunkeld estate · 8:30 Tea at a line house · 9:30 Ridge walk · 10:15 Breakfast on the veranda · 11:00 Back at the station',h=88),cnt='164 / 1000'))
assert S2.count(fmt0)==1 and S2.count(when)==1
PH=lambda img:f'<img src="@img:{img}:160" alt="">'
# ---------- L2.3 Multiple stops
def stop(n,name,place,t,ln,img=None,end=False):
    ph=PH(img) if img else '<span class="lst-np">'+ic('plus','i s')+'Photo</span>'
    return f'<div class="lst-r"><span class="lst-d">{ic("grip","i s") if False else "⋮⋮"}</span><span class="lst-n{" e" if end else ""}">{n}</span><div class="lst-t"><b>{name}</b><small>{place}</small></div><span class="lst-m">{t}<small>{ln}</small></span><span class="lst-p">{ph}</span><span class="lnk" style="font-size:13px">Edit</span></div>'
stops=('<div class="kr2">'+field('Starts at',seg(['Sunrise','5:30 AM','Custom'],on=1))+field('Runs over',seg(['One day','Several days'],on=0),'Pick several days and a day divider appears between overnight stays.')+'</div>'+
 '<div class="lst"><div class="lst-h"><b>Stops</b><span>20 stops · back about 8:30 PM · 15 hours</span></div>'+
 stop(1,'Pickup from your hotel','Colombo','5:30 AM','')+stop(2,'Sri Maha Bodhi','Anuradhapura','9:30 AM','45 min','anuradhapura')+stop(3,'Ruwanwelisaya stupa','Anuradhapura','10:30 AM','40 min','sigiriya')+stop(4,'Thuparamaya','Anuradhapura','11:20 AM','20 min')+stop(5,'Lunch at a village house','Mihintale road','12:15 PM','1 hour','kandy-temple')+
 '<div class="lst-more"><span>+ 14 more stops</span><span class="lnk" style="font-size:13px">Show all 20</span></div>'+
 '<div class="lst-new"><div class="lst-nh"><span class="lst-n">21</span><b>New stop</b></div><div class="kr2" style="margin-top:0">'+field('Name',inp('Isurumuniya rock temple',cls='fo'),cnt='23 / 60')+field('Place','<div class="ki" style="justify-content:flex-start;gap:8px">'+ic('pin','i s')+'Anuradhapura</div>','Shown on the map on your listing.')+'</div>'+
 '<div class="kr2">'+field('Time or length',seg(['Time','Length'],on=1)+'<div class="ki" style="margin-top:8px">30 min</div>','Rough is fine. Travellers see it as a guide.')+field('Photo',K['upload']('Add a photo','JPG or PNG'),opt='Optional')+'</div>'+
 field('What happens here',area('Rock carvings of the lovers and the royal family, and a small museum.',h=56),opt='Optional',cnt='68 / 300')+
 '<div class="lfq-b"><span class="kb sm">Cancel</span><span class="kb sm blk">Save stop</span></div></div>'+
 '<span class="kb sm" style="margin-top:12px">'+ic('plus','i s')+'Add a stop</span><p class="kf-h">Drag ⋮⋮ to reorder. Up to 40 stops.</p></div>')
S23=must(S2,fmt0,cards(FMT,on=2,cols=3));S23=must(S23,when,stops)
# ---------- L2.4 Several options
MON=lambda v:'<div class="ki" style="justify-content:flex-start;gap:8px"><b>US$</b><span style="color:var(--line)">|</span>'+v+'</div>'
def opt(n,name,start,ln,price,on=False):
    return f'<div class="lop{" on" if on else ""}"><div class="lop-h"><b>Option {n}</b><span class="lnk" style="font-size:13px">Remove</span></div><div class="lop-g">{field("Name",inp(name))}{field("Starts at",sel(start))}{field("Length",inp(ln))}{field("Group price",MON(price))}</div></div>'
opts=('<div class="lops">'+opt(1,'Morning safari','5:30 AM','4 hours','120.00',True)+opt(2,'Afternoon safari','2:00 PM','4 hours','120.00')+opt(3,'Full day','5:30 AM','8 hours','200.00')+
 '<span class="kb sm" style="margin-top:4px">'+ic('plus','i s')+'Add another option</span><p class="kf-h">Up to 6 options. Each has its own time, length and price. Travellers pick one when they book.</p></div>'+
 '<div class="lsee"><div class="lsee-h">'+ic('user','i s')+'What travellers see on your listing</div><div class="lsee-o on"><i></i><div><b>Morning safari</b><small>5:30 AM · 4 hours</small></div><span>US$132</span></div><div class="lsee-o"><i></i><div><b>Afternoon safari</b><small>2:00 PM · 4 hours</small></div><span>US$132</span></div><div class="lsee-o"><i></i><div><b>Full day</b><small>5:30 AM · 8 hours</small></div><span>US$220</span></div><p class="kf-h" style="margin-top:8px">Prices include the platform fee. The listing shows "From US$132".</p></div>'+
 field('What happens',area('Game drive through Yala block 1 with a tracker. Leopards, elephants and sloth bears are most active at dawn and dusk. The full day adds a picnic lunch by the lake.',h=72),cnt='182 / 1000'))
S24=must(S2,fmt0,cards(FMT,on=1,cols=3));S24=must(S24,when,opts)
old_row='<div class="kr2" style="margin-top:0">'+field('Price for the whole group',inp('200.00'),'One price for 1 to 6 people.')+field('Currency',sel('US$ · US dollar'),'Travellers see prices in their own currency.')+'</div>'
S24=must(S24,old_row,'<div class="kr2" style="margin-top:0">'+field('Currency',sel('US$ · US dollar'),'Travellers see prices in their own currency.')+'<div></div></div>'+note('<b>Each option has its own price,</b> set above. The breakdown below shows the option you pick.','blue'))
old_seg=field('How is it priced?',seg(['Same price for any size','Changes with group size','Per person'],on=0))
S24=must(S24,old_seg,'')
i0=S24.index('<div class="lpr"><div class="lpr-h">How this price works</div>');i1=S24.index('<div class="lpr-r"><span>Your price</span>',i0)
S24=S24[:i0]+'<div class="lpr"><div class="lpr-h lpr-hf">How this price works<span class="lpr-for">For '+seg(['Morning','Afternoon','Full day'],on=0)+'</span></div>'+S24[i1:]
S24=must(S24,'<b>US$200.00</b></div><div class="lpr-r"><span>Platform fee, paid by the traveller</span><b>+ US$20.00</b>','<b>US$120.00</b></div><div class="lpr-r"><span>Platform fee, paid by the traveller</span><b>+ US$12.00</b>')
S24=must(S24,'<span>Travellers pay</span><b>US$220.00</b>','<span>Travellers pay</span><b>US$132.00</b>')
S24=must(S24,'<span>Your commission</span><b>− US$20.00</b>','<span>Your commission</span><b>− US$12.00</b>')
S24=must(S24,'<b>US$180.00 <small>≈ LKR 54,180</small></b>','<b>US$108.00 <small>≈ LKR 32,508</small></b>')
# ---------- L2.5 Per person
S25=must(S2,old_seg,field('How is it priced?',seg(['Same price for any size','Changes with group size','Per person'],on=2)))
S25=must(S25,old_row,'<div class="kr2" style="margin-top:0">'+field('Price per person',MON('100.00'),'Each traveller in the group pays this.')+field('Currency',sel('US$ · US dollar'),'Travellers see prices in their own currency.')+'</div>'+
 '<div class="kr2">'+field('Price per child, 5 to 12',MON('70.00'),'Leave empty to charge children the adult price.',opt='Optional')+'<div></div></div>')
S25=must(S25,'<div class="lpr"><div class="lpr-h">How this price works</div>','<div class="lpr"><div class="lpr-h lpr-hf">How this price works<span class="lpr-for">For '+seg(['1 adult','2 adults','2 adults, 1 child'],on=1)+'</span></div>')
S25=must(S25,'<div class="lpr-r"><span>Your price</span><b>US$200.00</b></div>','<div class="lpr-r"><span>Your price · 2 × US$100.00</span><b>US$200.00</b></div>')
# ---------- frames
TB,steps,right=LS['TB'],LS['steps'],LS['right']
L23=TB()+'<div class="kw">'+steps(2,(1,))+'<div>'+S23+'</div>'+right([('Private or group','ok','Private'),('Format and stops','ok','20 stops · 1 day'),('Who can join','ok','1 to 6'),('Price','ok','US$200')])+'</div>'
L24=TB()+'<div class="kw">'+steps(2,(1,))+'<div>'+S24+'</div>'+right([('Private or group','ok','Private'),('Format and options','ok','3 options'),('Who can join','ok','1 to 6'),('Price','ok','US$120 to 200')],price='From US$132',sub='Morning safari · private')+'</div>'
L25=TB()+'<div class="kw">'+steps(2,(1,))+'<div>'+S25+'</div>'+right([('Private or group','ok','Private'),('Format and times','ok','7 AM · 4 h'),('Who can join','ok','1 to 6'),('Price','ok','US$100 per person')],price='US$110',sub='per person · private')+'</div>'
DF=[frame('l23','L2.3 · Add an experience · step 2 · Multiple stops picked · desktop',L23),frame('l24','L2.4 · Add an experience · step 2 · Several options picked · desktop',L24),frame('l25','L2.5 · Add an experience · step 2 · price per person · desktop',L25)]
CSS18=open(os.path.join(D,'gen_l14.py')).read().split("CSS14='''")[1].split("'''")[0].replace('</style>','')+'''
.lst{margin-top:16px;border:1px solid var(--line);border-radius:14px;padding:16px}.lst-h{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:8px}.lst-h b{font-size:15px;color:var(--ink)}.lst-h span{font-size:13px;color:var(--mut)}
.lst-r{display:grid;grid-template-columns:16px 28px 1fr auto 56px auto;gap:12px;align-items:center;padding:10px 0;border-top:1px solid var(--line)}
.lst-d{color:var(--mut);font-size:12px;letter-spacing:-2px}.lst-n{width:28px;height:28px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;font-size:12.5px;font-weight:700}
.lst-t b{display:block;font-size:14.5px;color:var(--ink)}.lst-t small,.lst-m small{display:block;font-size:13px;color:var(--mut)}.lst-m{font-size:13.5px;font-weight:600;color:var(--ink);text-align:right;white-space:nowrap}
.lst-p img,.lst-np{width:56px;height:42px;border-radius:8px;object-fit:cover;display:grid;place-items:center}.lst-np{border:1px dashed var(--line);font-size:11px;color:var(--mut);gap:0;grid-auto-flow:row}
.lst-more{display:flex;justify-content:space-between;padding:12px 0;border-top:1px solid var(--line);font-size:13.5px;color:var(--mut)}
.lst-new{border:1px solid var(--ink);border-radius:12px;padding:16px;margin-top:4px;background:#fff}.lst-nh{display:flex;align-items:center;gap:10px;margin-bottom:12px}.lst-nh b{font-size:15px;color:var(--ink)}
.lops{display:grid;gap:10px;margin-top:16px}.lop{position:relative;border:1px solid var(--line);border-radius:14px;padding:14px 16px}.lop.on{border-color:var(--ink)}
.lop-g{display:grid;grid-template-columns:1.3fr 1fr .8fr 1.2fr;gap:12px}.lop-g .kf{margin-top:0}.lop-h{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:8px}.lop-h b{font-size:14px;color:var(--ink)}
.lsee{margin-top:16px;border-radius:14px;background:var(--bg2,#F7F5F2);padding:16px}.lsee-h{display:flex;align-items:center;gap:8px;font-size:13px;font-weight:700;color:var(--mut);margin-bottom:10px}
.lsee-o{display:grid;grid-template-columns:20px 1fr auto;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px}.lsee-o+.lsee-o{margin-top:8px}.lsee-o.on{border-color:var(--ink)}
.lsee-o i{width:18px;height:18px;border-radius:50%;border:2px solid var(--line)}.lsee-o.on i{border:6px solid var(--ink)}.lsee-o b{display:block;font-size:14.5px;color:var(--ink)}.lsee-o small{font-size:13px;color:var(--mut)}.lsee-o span{font-weight:700;color:var(--ink)}
.lpr-r b{white-space:nowrap;text-align:right}.lpr-r b small{display:block;white-space:nowrap}
</style>'''
open(os.path.join(D,'l18d.html'),'w').write(K['page']('Listing states 18 Dec',DF,LS['EX']+'<style>'+CSS18))
# phones: same content, laid out for 390
add=P3['add'];form=P3['form'];ltop=P3['ltop'];lstep=P3['lstep'];B=P3['B'];F=P3['F'];n0=len(F)
add('l23','L2.3 · Add an experience · step 2 · Multiple stops picked',form(ltop,lstep(2,'Itinerary and price'),S23,[B('Back'),B('Continue','pri')]))
add('l24','L2.4 · Add an experience · step 2 · Several options picked',form(ltop,lstep(2,'Itinerary and price'),S24,[B('Back'),B('Continue','pri')]))
add('l25','L2.5 · Add an experience · step 2 · price per person',form(ltop,lstep(2,'Itinerary and price'),S25,[B('Back'),B('Continue','pri')]))
src=open(os.path.join(D,'l14p.html')).read() if os.path.exists(os.path.join(D,'l14p.html')) else None
PCSS='''<style>.lst-r{grid-template-columns:24px 1fr auto;grid-template-areas:"n t m" "n p e";row-gap:6px}.lst-d{display:none}.lst-n{grid-area:n}.lst-t{grid-area:t}.lst-m{grid-area:m}.lst-p{grid-area:p}.lst-r>.lnk{grid-area:e;justify-self:end}
.lop-g{grid-template-columns:1fr 1fr}.lop-g>div:first-child{grid-column:1/-1}.lsee-o{padding:10px 12px}</style>'''
P3S=open(os.path.join(D,'gen_pph3.py')).read()
html=open(os.path.join(D,'pph3.html')).read()
head=html.split('<body>')[0].replace('</head>','<style>'+CSS18.replace('</style>','')+'</style>'+PCSS+'</head>')
body_pre=html.split('<body>')[1].split('<div class="fig-frame')[0]
open(os.path.join(D,'l18p.html'),'w').write(head+'<body>'+body_pre+''.join(F[n0:])+'</body></html>')
print('ok',len(DF),len(F)-n0)
