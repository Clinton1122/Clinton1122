# P13 · Transport listings and vehicle register (Akila's "My Transport" brief, updated 20 Dec).
# Adapted to the approved Milestone 3 Listings page (P7.1): same shell, type chips, status chips and cards.
import os
D=os.path.dirname(os.path.abspath(__file__))
G=os.path.join(D,'..','..','partner-dashboard','gen_dash.py')  # shared partner shell
src=open(G).read()
NS={'__file__':G};exec(src.split('# ---------- assemble ----------')[0],NS)
frame,phone,pill,CSS,ICONS0=NS['frame'],NS['phone'],NS['pill'],NS['CSS'],src.split("ICONS='''")[1].split("'''")[0]
ON=' class="on"'
SIDE=[('today','Today',''),'Work',('cal','Bookings',''),('back','Refunds','2'),('chat','Messages','1'),'Your business',('compass','Listings',''),('clock','Availability',''),('wallet','Money',''),('user','Account','')]
def hd(on,time='10:20 AM'):
    h='<div class="side"><div class="lg2"><!--LOGO--><span>Partner</span></div>'
    for it in SIDE:
        if isinstance(it,str):h+=f'<div class="grp">{it}</div>';continue
        i,n,c=it;cl=ON if n==on else '';em=f'<em>{c}</em>' if c else ''
        h+=f'<a{cl}><svg class="i"><use href="#{i}"/></svg>{n}{em}</a>'
    h+='<div class="who4"><span class="me">AS</span><div><b>Arkam Sahdi Tours</b><small>Partner</small></div></div></div>'
    top=NS['hd']('x',time).split('<div class="mainc">',1)[1]
    return '<!--SHELL-->'+h+'<div class="mainc">'+top
tb=NS['tb']
def I(n,c='i s'):return f'<svg class="{c}"><use href="#{n}"/></svg>'

# ---------------- vehicle illustrations (side view, simple shapes)
VEH={
'car':'<path d="M18 62h124c4 0 6-3 6-6v-8c0-4-2-6-6-7l-20-4-16-14c-3-2-6-3-10-3H64c-4 0-7 1-10 4L40 37l-16 3c-4 1-7 4-7 8v8c0 4 0 6 1 6z"/><path class="w" d="M58 37l10-10c2-2 4-2 6-2h20v12zM100 25h4c3 0 5 1 7 3l9 9h-20z"/>',
'van':'<path d="M14 62h132c3 0 5-2 5-5V44c0-3-1-5-4-6l-14-6-12-14c-2-2-4-3-7-3H22c-5 0-8 3-8 8z"/><path class="w" d="M24 22h22v14H24zM52 22h22v14H52zM80 22h22v14H80zM108 22h8c2 0 3 1 4 2l10 12h-22z"/>',
'minibus':'<path d="M10 62h140c3 0 5-2 5-5V22c0-6-4-10-10-10H18c-5 0-8 3-8 8z"/><path class="w" d="M18 20h20v16H18zM42 20h20v16H42zM66 20h20v16H66zM90 20h20v16H90zM114 20h20v16h-20zM138 20h6c3 0 4 2 4 4v12h-10z"/>',
'scooter':'<path d="M34 60c0-10 8-16 18-16h10l4 8h26l8-30h-8v-6h16l-9 36c-2 6-6 8-12 8H34z"/><path d="M50 34h28c3 0 4 3 2 5l-3 4H52c-3 0-4-2-4-4s1-5 2-5z"/>',
'bicycle':'<g fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M48 60l18-26h28l14 26M66 34l14 26h28M62 26h12M92 24l4 10M88 24h10"/></g>',
}
WHEELS={'car':[(44,62),(118,62)],'van':[(40,62),(122,62)],'minibus':[(36,62),(126,62)],'scooter':[(44,60),(108,60)],'bicycle':[(48,60),(108,60)]}
def veh(kind,tone='a',small=False):
    w=''.join(f'<circle cx="{x}" cy="{y}" r="{14 if kind!="bicycle" else 18}" class="wh{" bk" if kind=="bicycle" else ""}"/>' for x,y in WHEELS[kind])
    return f'<div class="mt-ph t{tone}{" sm" if small else ""}"><svg viewBox="0 0 160 84" class="mt-v">{VEH[kind]}{w}</svg></div>'

# ---------------- data
ALERT=lambda lvl,t:f'<div class="mt-al {lvl}"><i></i><span>{t}</span></div>'
LISTINGS=[
 dict(id='tl1',kind='van',tone='a',typ='Airport and private transfer',st=pill('Live','ok'),t='Airport transfers, Colombo airport to Kandy and the hills',code='TR-1042',
      sub='3 tiers · 4 vehicles · up to 14 seats',al=[('amb','CAB-4521: insurance expires in 12 days'),('red','NC-2207: fitness certificate expires in 5 days')],m1='From <b>USD 49</b> per trip',m2='<b>4.8</b> · 31 reviews',menu='live',att=True),
 dict(id='tl2',kind='car',tone='b',typ='Self-drive rental',st=pill('Live','ok')+pill('Changes with our team','info'),t='Toyota Aqua hybrid, automatic',code='TR-1038',
      sub='Toyota Aqua 2021 · CAB-4512 · 5 seats · 2 large bags',al=[],m1='<b>USD 38</b> per day',m2='<b>4.9</b> · 18 reviews',menu='live'),
 dict(id='tl3',kind='van',tone='c',typ='Car with driver',st=pill('Live','ok')+pill('Needs changes','bad'),t='Van and driver by the day, you choose the route',code='TR-1051',
      sub='1 tier · Van, up to 9 seats · 1 vehicle',al=[('red','Changes sent back: add a photo of the van\'s interior')],m1='<b>USD 85</b> per day incl. 150 km',m2='New, no reviews yet',menu='live',att=True),
 dict(id='tl4',kind='scooter',tone='d',typ='Self-drive rental',st=pill('Draft, step 2 of 4','neu'),t='Honda Dio scooters in Ella',code='TR-1060',
      sub='Next: Vehicle and service',al=[],m1='Last edited Sat 19 Dec',m2='<span class="link">Continue</span>',menu='draft',draft=True),
 dict(id='tl5',kind='bicycle',tone='e',typ='Self-drive rental',st=pill('Paused by you','neu'),t='Mountain bikes in Sigiriya',code='TR-1033',
      sub='12 mountain bikes · frame sizes S to L',al=[],m1='Opens again Mon 4 Jan',m2='<span class="link">Resume now</span>',menu='paused'),
 dict(id='tl6',kind='car',tone='f',typ='Airport and private transfer',st=pill('Not approved','bad'),t='Colombo city transfers by Prius',code='TR-1047',
      sub='1 tier · Car, up to 3 seats · 1 vehicle',al=[('red','CAB-7710: revenue licence expired Fri 18 Dec'),('red','Not approved: revenue licence photo is unreadable')],m1='Sent Tue 15 Dec',m2='<span class="link">Fix and send again</span>',menu='rejected',att=True),
]
MENUS={'live':['Edit listing','Edit price','Pause until a date','Duplicate','View bookings','Open live listing','Archive'],
       'paused':['Resume now','Edit listing','Duplicate','Archive'],
       'draft':['Continue editing','Duplicate','Delete draft'],
       'team':['Withdraw','Duplicate'],
       'rejected':['Fix and send again','Duplicate','Archive'],
       'archived':['Restore as paused','Duplicate']}
MLABEL={'live':'Live','paused':'Paused by you','draft':'Draft','team':'With our team (first review)','rejected':'Not approved','archived':'Archived'}
def kmenu(kind,cls='kmenu'):
    return f'<div class="{cls}">'+''.join(f'<span class="{"dz" if x in ("Delete draft",) else ""}{" ar" if x=="Archive" else ""}">{x}</span>' for x in MENUS[kind])+'</div>'
def card(L,open_=False):
    m=kmenu(L['menu']) if open_ else ''
    al=''.join(ALERT(a,b) for a,b in L['al'])
    prog='<div class="zprog"><i style="width:30%"></i></div>' if L.get('draft') else ''
    return f'''<div class="zl mt-c{" draft" if L.get("draft") else ""}"><div class="imgw">{veh(L["kind"],L["tone"])}<span class="ttag">{L["typ"]}</span><span class="kebab{" on" if open_ else ""}">{I("more")}</span>{m}</div>
<div class="b2"><div class="mt-pl">{L["st"]}</div><b>{L["t"]}</b><small class="mt-code">{L["code"]}</small><small>{L["sub"]}</small>{prog}{al}<div class="meta"><span>{L["m1"]}</span><span>{L["m2"]}</span></div></div></div>'''

BANNER='''<div class="mt-ban"><span class="ic">'''+I('alert','i')+'''</span><div><b>3 vehicle documents need updating</b><small>1 has expired and 2 expire within 30 days. Listings stay live, but travellers can't book a vehicle once its documents have expired.</small></div><span class="btn">Update documents</span></div>'''
def types(on='Transport',tc='6'):
    t=[('All types',None),('Experiences','6'),('Transport',tc),('Stays','soon')]
    out='<div class="ztype">'
    for n,c in t:
        cl=' on' if n==on else ''
        if c=='soon':out+=f'<span class="zchip">{n} <small>coming soon</small></span>'
        else:out+=f'<span class="zchip{cl}">{n}{" "+c if c else ""}</span>'
    return out+'</div>'
def seg(on):
    return f'<div class="mt-seg"><span{ON if on=="L" else ""}>Listings <em>6</em></span><span{ON if on=="V" else ""}>Vehicles <em>5</em></span></div>'
STAT=[('All','6'),('Live','3'),('With our team','0'),('Drafts','1'),('Paused','1'),('Not approved','1'),('Archived','1'),('Needs attention','3')]
def stats(on='All',att='3',counts=None):
    out='<div class="zfil mt-st">'
    for n,c in STAT:
        if counts and n in counts:c=counts[n]
        if n=='Needs attention':c=att
        cl=' on' if n==on else ''
        cc=f'<em class="red">{c}</em>' if n=='Needs attention' and c!='0' else f' {c}'
        out+=f'<span class="zchip{cl}">{n}{cc}</span>'
    return out+'</div>'
def tools(q=''):
    s=f'<b style="color:var(--ink);font-weight:600">{q}</b>' if q else 'Search by listing name, code or plate number'
    return f'''<div class="mt-tools"><span class="zsearch mt-q">{I("search")}{s}{'<span class="mt-qx">×</span>' if q else ''}</span><span class="mt-sel">All transport types{I("down")}</span><span class="mt-sel">All vehicle types{I("down")}</span><span class="mt-sel">Sort: recently updated{I("down")}</span></div>'''
def head(sub,btn='New listing'):
    return f'''<div class="pt" style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px"><div><h1>Listings</h1><p>{sub}</p></div><span class="btn p">{I("plus")}{btn}</span></div>'''
SUBL='<b>3 live</b>, 1 draft, 1 paused, 1 not approved. Manage your vehicles, rentals and transfer services.'
def page(inner,top=''):return f'<div class="px-p" style="padding-top:32px;padding-bottom:64px;position:relative">{top}{inner}</div>'

# P13.1 listings, Live menu open on card 1
P131=hd('Listings')+page(head(SUBL)+types()+BANNER+'<div class="mt-row">'+seg('L')+'</div>'+stats()+tools()+'<div class="zlist">'+card(LISTINGS[0],True)+''.join(card(x) for x in LISTINGS[1:])+'</div>')
# P13.2 needs attention
ATT=[x for x in LISTINGS if x.get('att')]
P132=hd('Listings')+page(head(SUBL)+types()+BANNER+'<div class="mt-row">'+seg('L')+'</div>'+stats('Needs attention')+tools()+'<p class="mt-hint">Listings sent back by our team, listings we couldn\'t approve, and listings with a vehicle whose documents are due.</p><div class="zlist">'+''.join(card(x) for x in ATT)+'</div>')

# ---------------- vehicles table
def dte(t,lvl=''):
    if t=='—':return '<span class="mt-na">Not needed</span>'
    return f'<span class="mt-d {lvl}">{"<i></i>" if lvl else ""}{t}</span>'
VEHS=[
 dict(k='van',n='Toyota KDH van',p='CAB-4521',sp='2019 · manual · diesel',ty='Van',sb='9 · 6',ck=('Checked','ok'),rl=('Mar 2027',''),ins=('Sat 2 Jan','amb'),em=('Jun 2027',''),fc=('—',''),use='2 listings'),
 dict(k='minibus',n='Toyota HiAce',p='NC-2207',sp='2018 · manual · diesel',ty='Minibus',sb='14 · 10',ck=('Checked','ok'),rl=('Aug 2027',''),ins=('Oct 2027',''),em=('Feb 2027',''),fc=('Sat 26 Dec','red'),use='1 listing'),
 dict(k='car',n='Toyota Prius',p='CAB-7710',sp='2020 · automatic · hybrid',ty='Car',sb='3 · 2',ck=('Checked','ok'),rl=('Expired 18 Dec','red'),ins=('Apr 2027',''),em=('May 2027',''),fc=('—',''),use='1 listing'),
 dict(k='car',n='Toyota Aqua',p='CAB-4512',sp='2021 · automatic · hybrid',ty='Car',sb='5 · 2',ck=('Checked','ok'),rl=('Jan 2028',''),ins=('Nov 2027',''),em=('Sep 2027',''),fc=('—',''),use='1 listing'),
 dict(k='scooter',n='Honda Dio',p='BHK-3381',sp='2022 · automatic · 110 cc',ty='Scooter',sb='2 · top box',ck=('We\'re checking','info'),rl=('Jul 2027',''),ins=('Jul 2027',''),em=('Jul 2027',''),fc=('—',''),use='<span class="mt-na">Not used yet</span>'),
]
def vrow(v,open_=False):
    cls=' open' if open_ else ''
    r=f'''<div class="mt-tr{cls}"><div class="mt-v1">{veh(v["k"],"g",True)}<div><b>{v["n"]}</b><small><span class="mt-plate">{v["p"]}</span></small><small>{v["sp"]}</small></div></div><div>{v["ty"]}</div><div>{v["sb"]}</div><div>{pill(*v["ck"])}</div>
<div>{dte(*v["rl"])}</div><div>{dte(*v["ins"])}</div><div>{dte(*v["em"])}</div><div>{dte(*v["fc"])}</div><div>{v["use"]}</div><div><span class="link">{"Renew" if any(x[1] for x in (v["rl"],v["ins"],v["em"],v["fc"])) else "Edit"}</span></div></div>'''
    return r
RENEW='''<div class="mt-renew"><div class="mt-rn-h"><b>Renew a document for Toyota KDH van · CAB-4521</b><span class="avx">×</span></div>
<div class="mt-rn-g"><div class="mt-f"><label>Document</label><div class="mt-in sel">Insurance'''+I('down')+'''</div></div>
<div class="mt-f"><label>New expiry date</label><div class="mt-in">Sat 2 Jan 2028</div></div>
<div class="mt-f"><label>Photo of the new certificate</label><div class="mt-up">'''+I('check')+'''<span><b>insurance-2027.jpg</b><small>1.8 MB · <span class="link">Replace</span></small></span></div></div></div>
<div class="mt-rn-f"><small>'''+I('info')+'''Our team checks it again, usually within 1 working day. Both listings stay live while we check.</small><span class="btn">Cancel</span><span class="btn p">Send for checking</span></div></div>'''
VLEG='<div class="avleg"><span><i class="mt-lg amb"></i>Expires within 30 days</span><span><i class="mt-lg red"></i>Expires within 7 days, or expired</span><span>Plate numbers are only shown to you, never to travellers.</span></div>'
def vtable(open_idx=None):
    h='<div class="mt-th"><div>Vehicle</div><div>Type</div><div>Seats · large bags</div><div>Checked by us</div><div>Revenue licence</div><div>Insurance</div><div>Emission test</div><div>Fitness certificate</div><div>Used by</div><div></div></div>'
    rows=''
    for i,v in enumerate(VEHS):
        rows+=vrow(v,open_idx==i)
        if open_idx==i:rows+=RENEW
    return f'<div class="mt-tbl">{h}{rows}</div>'+VLEG+'<p class="mt-hint" style="margin-top:14px">Bicycles and e-bikes aren\'t registered here. You give the number available in the listing.</p>'
VHEAD=lambda:head(SUBL,'New listing').replace(f'{I("plus")}New listing</span></div>',f'{I("plus")}New listing</span></div>')
def vtop(btn=True):
    return '<div class="mt-row">'+seg('V')+(f'<span class="btn">{I("plus")}Add vehicle</span>' if btn else '')+'</div>'
P133=hd('Listings')+page(head(SUBL)+types()+BANNER+vtop()+'<div class="mt-tools" style="margin-top:16px"><span class="zsearch mt-q">'+I('search')+'Search by plate, make or model</span><span class="mt-sel">All vehicle types'+I('down')+'</span><span class="mt-sel">Documents: all'+I('down')+'</span></div>'+vtable())
P134=hd('Listings')+page(head(SUBL)+types()+BANNER+vtop()+'<div class="mt-tools" style="margin-top:16px"><span class="zsearch mt-q">'+I('search')+'Search by plate, make or model</span><span class="mt-sel">All vehicle types'+I('down')+'</span><span class="mt-sel">Documents: all'+I('down')+'</span></div>'+vtable(0))

# P13.5 add vehicle panel
def chips(items,on):return '<div class="mt-chips">'+''.join(f'<span class="{"on" if x==on else ""}">{x}</span>' for x in items)+'</div>'
def fld(lab,val,hint='',tag='',ph=False,w=''):
    t=f'<span class="mt-tag {tag[0]}">{tag[1]}</span>' if tag else ''
    return f'<div class="mt-f"{w}><label>{lab}{t}</label><div class="mt-in{" ph" if ph else ""}">{val}</div>{f"<small>{hint}</small>" if hint else ""}</div>'
def docrow(n,d,f):return f'<div class="mt-doc"><b>{n}</b><div class="mt-in">{d}</div><div class="mt-up sm">{I("check")}<span>{f}</span></div></div>'
AVFORM=f'''<div class="avf">
<div class="avf-s"><h3>Type of vehicle</h3>{chips(["Car","SUV","Van","Minibus","Scooter","Motorbike"],"Van")}<small class="mt-h2">Bicycles and e-bikes don't need registering. Add them straight to a listing.</small></div>
<div class="avf-s"><h3>The vehicle</h3>
<div class="avr2">{fld("Plate number","CAB-6630",tag=("red","Locked after we check it"))}{fld("Year","2020")}</div>
<div class="avr2">{fld("Make","Toyota")}{fld("Model","KDH 201 Super GL")}</div>
<div class="avr3">{fld("Seats","9")}{fld("Large bags","6")}{fld("Carry-ons","6")}</div>
<div class="mt-f" style="margin-bottom:10px"><label>Gearbox</label>{chips(["Automatic","Manual"],"Manual")}</div><div class="mt-f"><label>Fuel</label>{chips(["Petrol","Diesel","Hybrid","Electric"],"Diesel")}</div></div>
<div class="avf-s"><h3>Documents <small>Expiry date and a clear photo of each</small></h3>
{docrow("Revenue licence","Mon 12 Jul 2027","licence.jpg")}{docrow("Insurance","Fri 3 Sep 2027","insurance.jpg")}{docrow("Emission test","Wed 9 Jun 2027","emission.jpg")}
<small class="mt-h2">A fitness certificate is only needed for minibuses and coaches.</small></div>
<div class="avnote ok" style="margin-bottom:16px">{I("check")}<span><b>Our team checks the vehicle within 1 to 2 working days.</b> You can add it to a listing now. It goes live once it's checked.</span></div>
</div>'''
PANEL=f'<div class="avdim"></div><div class="avpanel mt-pan"><div class="avp-h"><div><h2>Add a vehicle</h2><p>Register it once, then use it in any listing.</p></div><span class="avx">×</span></div>{AVFORM}<div class="avp-f"><span class="btn">Cancel</span><span class="btn p">Add vehicle</span></div></div>'
P135=hd('Listings')+page(head(SUBL)+types()+BANNER+vtop()+vtable())+PANEL

# P13.6 empty state (no transport yet), banner hidden
EMPTY=f'''<div class="mt-empty">{veh("van","a")}<h2>List your first vehicle or transfer service</h2><p>Self-drive rentals, airport and private transfers, and a car with driver by the day. You can save a listing and finish it later.</p>
<div class="mt-eb"><span class="btn p">{I("plus")}New transport listing</span><span class="btn">Add a vehicle first</span></div>
<p class="mt-hint" style="text-align:center;margin-top:12px">Have a fixed route or itinerary? List it as an experience.</p></div>
<div class="mt-help"><div><b>Need help managing transport?</b><small>How vehicles, listings and documents fit together, in 3 minutes.</small></div><span class="link">Read the guide</span><span class="link">WhatsApp us</span></div>'''
P136=hd('Listings')+page(head('<b>No transport listings yet.</b> Manage your vehicles, rentals and transfer services.')+types(tc='')+'<div class="mt-row">'+seg('L').replace('<em>6</em>','<em>0</em>').replace('<em>5</em>','<em>0</em>')+'</div>'+EMPTY)
# P13.7 all sorted: documents renewed, banner gone, needs attention 0
SORT_L=[dict(LISTINGS[0],al=[]),LISTINGS[1],dict(LISTINGS[2],st=pill('Live','ok')+pill('Changes with our team','info'),al=[])]
P137=hd('Listings')+page(head(SUBL)+types()+'<div class="mt-row">'+seg('L')+'</div>'+stats('Needs attention','0')+tools()+f'''<div class="mt-none">{I("check","i")}<b>Nothing needs your attention</b><small>All vehicle documents are up to date and nothing has been sent back. We'll tell you here, and by WhatsApp and email, when something does.</small><span class="link">Show all listings</span></div>''')
# P13.8 search with no results
P138=hd('Listings')+page(head(SUBL)+types()+BANNER+'<div class="mt-row">'+seg('L')+'</div>'+stats('All')+tools('Hilux')+'''<div class="mt-none"><b>No listings match "Hilux"</b><small>We searched listing names, codes and plate numbers in all statuses except archived.</small><span class="link">Clear search</span></div>''')
# P13.9 loading
SK='<div class="zl mt-sk"><div class="mt-ph sk"></div><div class="b2"><i style="width:30%"></i><i style="width:85%;height:16px"></i><i style="width:55%"></i><i style="width:100%;margin-top:22px"></i></div></div>'
P139=hd('Listings')+page(head('Loading your listings…')+types()+'<div class="mt-row">'+seg('L')+'</div>'+'<div class="zfil mt-st">'+''.join(f'<span class="zchip{" on" if i==0 else ""}">{n}</span>' for i,(n,c) in enumerate(STAT))+'</div>'+tools()+'<div class="zlist">'+SK*6+'</div>')
# P13.10 actions by status
KMS='<div class="fig-frame panel-frame" id="m10" data-name="P13.10 · Transport listing actions · by status · panel" style="width:1400px"><div class="kms">'+''.join(f'<div><div class="t">{MLABEL[k]}</div>{kmenu(k)}</div>' for k in ['live','paused','draft','team','rejected','archived'])+'</div><p class="mt-kn">Live and paused listings can\'t be deleted because they carry bookings and reviews. Archive takes them off the site and keeps the history. A draft that was never sent can be deleted.</p></div>'

# ---------------- phones
def mhead(sub):return f'<div class="avm-h"><h1>Listings</h1><span class="btn p sm">{I("plus")}New</span></div><p class="avm-p">{sub}</p>'
MTYPE='<div class="pchips"><span>All</span><span>Experiences 6</span><span class="on">Transport 6</span><span>Stays</span></div>'
MBAN='<div class="mt-ban m"><span class="ic">'+I('alert','i')+'</span><div><b>3 vehicle documents need updating</b><small>1 expired, 2 due within 30 days</small></div><span class="link">Update</span></div>'
def mseg(on):return seg(on).replace('mt-seg','mt-seg m')
def mstats(on='All'):return '<div class="pchips">'+''.join(f'<span class="{"on" if n==on else ""}">{n}{" " if n!="Needs attention" else " "}{"<em class=red>"+c+"</em>" if n=="Needs attention" else c}</span>' for n,c in STAT[:2]+[STAT[7]]+STAT[3:5])+'</div>'
def mcard(L):
    al=''.join(ALERT(a,b) for a,b in L['al'])
    return f'''<div class="mt-mc"><div class="mt-mc1">{veh(L["kind"],L["tone"],True)}<div style="min-width:0"><div class="mt-pl">{L["st"]}</div><b>{L["t"]}</b><small>{L["typ"]} · {L["code"]}</small></div><span class="mt-k">{I("more")}</span></div>{al}<div class="mt-mm"><span>{L["m1"]}</span><span>{L["m2"]}</span></div></div>'''
PH1=mhead('<b>3 live</b>, 1 draft, 1 paused, 1 not approved.')+MTYPE+MBAN+mseg('L')+mstats()+''.join(mcard(x) for x in LISTINGS[:3])
def mveh(v):
    dd=[('Revenue licence',v['rl']),('Insurance',v['ins']),('Emission test',v['em']),('Fitness certificate',v['fc'])]
    rows=''.join(f'<div><span>{n}</span>{dte(*d)}</div>' for n,d in dd if d[0]!='—')
    due=any(d[1] for n,d in dd)
    return f'''<div class="mt-mc"><div class="mt-mc1">{veh(v["k"],"g",True)}<div style="min-width:0"><b>{v["n"]}</b><small><span class="mt-plate">{v["p"]}</span></small><small>{v["ty"]} · {v["sp"]}</small></div>{pill(*v["ck"])}</div><div class="mt-mdoc">{rows}</div><div class="mt-mm"><span>Used by {v["use"]}</span><span class="link">{"Renew" if due else "Edit"}</span></div></div>'''
PH3=mhead('<b>5 vehicles</b>, 3 documents need updating.').replace('>New<','>Add vehicle<')+MTYPE+mseg('V')+''.join(mveh(v) for v in VEHS[:3])
RSHEET='''<div class="scrim"></div><div class="msheet mt-msh"><div class="grab"></div><div class="avp-h"><div><h2>Renew a document</h2><p>Toyota KDH van · CAB-4521</p></div><span class="avx">×</span></div>
<div class="mt-f"><label>Document</label><div class="mt-in sel">Insurance'''+I('down')+'''</div></div>
<div class="mt-f"><label>New expiry date</label><div class="mt-in">Sat 2 Jan 2028</div></div>
<div class="mt-f"><label>Photo of the new certificate</label><div class="mt-up">'''+I('check')+'''<span><b>insurance-2027.jpg</b><small>1.8 MB · <span class="link">Replace</span></small></span></div></div>
<div class="avnote ok">'''+I('check')+'''<span>Our team checks it again, usually within 1 working day. Both listings stay live while we check.</span></div>
<div class="avp-f"><span class="btn">Cancel</span><span class="btn p">Send for checking</span></div></div>'''
PFORM=f'''<div class="pgh"><svg class="i bkk"><use href="#arrow"/></svg>Add a vehicle</div><div class="avm mt-pf">
<div class="avf-s" style="border-top:0"><h3>Type of vehicle</h3>{chips(["Car","SUV","Van","Minibus","Scooter","Motorbike"],"Van")}</div>
<div class="avf-s"><h3>The vehicle</h3>{fld("Plate number","CAB-6630",tag=("red","Locked after we check it"))}
<div class="avr2">{fld("Make","Toyota")}{fld("Year","2020")}</div>{fld("Model","KDH 201 Super GL")}
<div class="avr3">{fld("Seats","9")}{fld("Large bags","6")}{fld("Carry-ons","6")}</div></div>
<div class="avf-s"><h3>Documents</h3>{docrow("Revenue licence","Mon 12 Jul 2027","licence.jpg")}</div></div>
<div class="mt-sticky"><span class="btn">Cancel</span><span class="btn p">Add vehicle</span></div>'''
PH6=mhead('<b>No transport listings yet.</b>')+MTYPE.replace('Transport 6','Transport')+f'''<div class="mt-empty m">{veh("van","a")}<h2>List your first vehicle or transfer service</h2><p>Self-drive rentals, airport and private transfers, and a car with driver by the day.</p><div class="mt-eb"><span class="btn p">{I("plus")}New transport listing</span><span class="btn">Add a vehicle first</span></div><p class="mt-hint" style="text-align:center">Have a fixed route or itinerary? List it as an experience.</p></div><div class="mt-help m"><div><b>Need help managing transport?</b><small>Vehicles, listings and documents in 3 minutes.</small></div><span class="link">Read the guide</span></div>'''
def msheet_menu(kind,title):
    return f'<div class="scrim"></div><div class="msheet"><div class="grab"></div><div class="who5"><div><b>{title}</b><small>{MLABEL[kind]} · TR-1042</small></div></div>'+''.join(f'<div class="mi{" so" if x in ("Archive","Delete draft") else ""}">{x}</div>' for x in MENUS[kind])+'</div>'
def pbody(b):return f'<div class="avm">{b}</div>'

# ---------------- notes
NOTES='''<div class="fig-frame doc" id="m0" data-name="P13.0 · Notes · transport listings and vehicles">
<div class="k">Akila · My Transport brief, updated 20 Dec</div><h1 style="font-size:40px">Transport: listings and the vehicle register</h1>
<p class="lede">Your brief described a "My Transport" page on the old portal. In Milestone 3 every listing type lives on one Listings page, so transport is the Transport chip on that page, with a Listings and Vehicles switch. Same cards, chips, menus and shell as experiences, so they share components.</p>
<div class="c2" style="margin-top:32px;gap:48px"><div><h2>How the brief maps to Milestone 3</h2><ul class="nl">
<li><b>My Transport</b> = Listings, Transport chip. The page title stays "Listings"; the line under it uses your subtitle.</li>
<li><b>Table → cards.</b> The approved Listings page uses cards. Each card carries the brief's columns: type, status, code, vehicle, capacity, price with its unit, rating, and the alert lines. On phone they stack.</li>
<li><b>Document banner</b> shows only when a document has expired or is due within 30 days, with "Update documents" opening Vehicles.</li>
<li><b>KPI cards</b> aren't on the approved Listings page, so the counts sit in the line under the title instead.</li>
<li><b>Status names</b> follow Milestone 3: Live, With our team, Drafts, Paused, plus Not approved, Archived and Needs attention (count in red). The brief asks for "Published"; we can switch every page to Published if you prefer.</li>
<li><b>Row menus</b> follow your table by status (P13.10). Live listings are archived, never deleted.</li>
<li><b>Vehicles</b> is a table on desktop because partners compare expiry dates across vehicles. Amber within 30 days, red within 7 days or expired. Renew opens in the row.</li></ul></div>
<div><h2>Screens</h2><ul class="nl"><li><b>P13.1</b> Transport listings, every status, a menu open.</li><li><b>P13.2</b> Needs attention with 3 items.</li><li><b>P13.3</b> Vehicles.</li><li><b>P13.4</b> Renew a document, open in the row.</li><li><b>P13.5</b> Add a vehicle.</li><li><b>P13.6</b> Empty, no transport yet.</li><li><b>P13.7</b> Needs attention at zero, banner hidden.</li><li><b>P13.8</b> Search with no results. <b>P13.9</b> Loading.</li><li><b>P13.10</b> Actions by status.</li></ul>
<h2 style="margin-top:28px">Decisions we designed for</h2><ul class="nl"><li>An expired document shows a red alert while the listing stays live, but that vehicle can't be booked (no "Suspended" status).</li><li>Scooters and bicycles can be several identical vehicles in one listing.</li><li>Plates are only shown to the partner.</li></ul></div></div></div>'''

F=[NOTES,
 frame('m1','P13.1 · Transport listings · all, actions menu open · desktop',P131),
 frame('m2','P13.2 · Transport listings · needs attention · desktop',P132),
 frame('m3','P13.3 · Vehicles · register with document expiry · desktop',P133),
 frame('m4','P13.4 · Vehicles · renew a document, open in the row · desktop',P134),
 frame('m5','P13.5 · Vehicles · add a vehicle · desktop',P135,extra=';position:relative;min-height:1160px'),
 frame('m6','P13.6 · Transport listings · empty, no transport yet · desktop',P136),
 frame('m7','P13.7 · Transport listings · nothing needs attention, banner hidden · desktop',P137),
 frame('m8','P13.8 · Transport listings · search with no results · desktop',P138),
 frame('m9','P13.9 · Transport listings · loading · desktop',P139),
 KMS,
 phone('n1','P13.1 · Transport listings · phone',pbody(PH1)+tb('More')),
 phone('n10','P13.10 · Transport listing actions · Live · sheet · phone',pbody(PH1)+tb('More')+msheet_menu('live','Airport transfers, Colombo airport to Kandy')),
 phone('n3','P13.3 · Vehicles · phone',pbody(PH3)+tb('More')),
 phone('n4','P13.4 · Vehicles · renew a document · sheet · phone',pbody(PH3)+tb('More')+RSHEET),
 phone('n5','P13.5 · Vehicles · add a vehicle · phone',PFORM),
 phone('n6','P13.6 · Transport listings · empty · phone',pbody(PH6)+tb('More')),
]
TRCSS='''<style>
.mt-ph{height:170px;display:grid;place-items:center;position:relative;overflow:hidden}
.mt-ph.ta{background:linear-gradient(160deg,#FCEBDD,#F6D7C2)}.mt-ph.tb{background:linear-gradient(160deg,#E3EEF7,#C9DCEC)}.mt-ph.tc{background:linear-gradient(160deg,#E6F2EA,#CBE3D3)}.mt-ph.td{background:linear-gradient(160deg,#FFF2D6,#F6DFA9)}.mt-ph.te{background:linear-gradient(160deg,#EEE9F6,#D9D0EA)}.mt-ph.tf{background:linear-gradient(160deg,#F1EEE9,#E0D9CF)}.mt-ph.tg{background:var(--tray)}
.mt-ph:after{content:"";position:absolute;left:0;right:0;bottom:0;height:34px;background:rgba(255,255,255,.35)}
.mt-v{width:190px;height:100px;color:#2B1A10;position:relative;z-index:1}.mt-v path{fill:currentColor}.mt-v path.w{fill:#fff;opacity:.85}.mt-v .wh{fill:#2B1A10;stroke:#fff;stroke-width:5}.mt-v .wh.bk{fill:none;stroke:#2B1A10;stroke-width:5}
.mt-ph.sm{height:56px;width:76px;border-radius:12px;flex:none}.mt-ph.sm:after{display:none}.mt-ph.sm .mt-v{width:62px;height:34px}
.mt-c .b2>b{margin-top:6px}.mt-pl{display:flex;gap:6px;flex-wrap:wrap}.mt-code{font-size:12px!important;font-weight:700;letter-spacing:.2px;margin-top:2px!important}
.mt-al{display:flex;gap:8px;align-items:flex-start;font-size:13px;line-height:1.4;margin-top:8px;color:var(--body)}.mt-al i{width:8px;height:8px;border-radius:50%;flex:none;margin-top:5px}.mt-al.amb i{background:#D9A021}.mt-al.red i{background:#C8321F}.mt-al.red span{color:var(--bad)}
.zl .kmenu{width:220px}.kmenu span.ar{color:var(--bad);border-top:1px solid var(--line);border-radius:0 0 9px 9px;margin-top:4px}
.mt-ban{display:flex;align-items:center;gap:14px;margin-top:20px;padding:14px 16px;border-radius:16px;background:var(--warn-bg);border:1px solid #F1D79A}.mt-ban .ic{width:40px;height:40px;border-radius:12px;background:#fff;display:grid;place-items:center;color:var(--warn);flex:none}.mt-ban div{flex:1}.mt-ban b{display:block;font-size:15px;color:var(--ink)}.mt-ban small{display:block;font-size:13.5px;color:var(--body);margin-top:2px}
.mt-ban.m{margin-top:12px;padding:12px;gap:10px;border-radius:14px}.mt-ban.m .ic{width:34px;height:34px}.mt-ban.m b{font-size:14px}.mt-ban.m small{font-size:12.5px}
.mt-row{display:flex;justify-content:space-between;align-items:center;margin-top:24px;padding-bottom:14px;border-bottom:1px solid var(--line)}
.mt-seg{display:inline-flex;gap:4px;padding:4px;border-radius:14px;background:var(--tray)}.mt-seg span{display:flex;align-items:center;gap:8px;height:38px;padding:0 16px;border-radius:10px;font-size:14.5px;font-weight:700;color:var(--body)}.mt-seg span.on{background:#fff;color:var(--ink);box-shadow:0 1px 3px rgba(28,26,23,.12)}
.mt-seg em{font-style:normal;font-size:12px;font-weight:800;color:var(--mut);background:rgba(28,26,23,.06);border-radius:999px;padding:1px 7px}.mt-seg span.on em{background:var(--tray)}
.mt-seg.m{display:flex;margin-top:14px}.mt-seg.m span{flex:1;justify-content:center;height:36px}
.mt-st{margin-top:16px;flex-wrap:wrap}.zchip em.red,.pchips em.red{font-style:normal;min-width:20px;height:20px;padding:0 6px;border-radius:999px;background:#C8321F;color:#fff;font-size:11.5px;font-weight:800;display:inline-grid;place-items:center}
.mt-tools{display:flex;gap:10px;align-items:center;margin-top:14px}.mt-q{margin-left:0;width:420px}.mt-qx{margin-left:auto;font-size:18px;color:var(--mut)}
.mt-sel{display:flex;align-items:center;gap:8px;height:40px;padding:0 12px 0 14px;border:1px solid var(--inp);border-radius:12px;background:#fff;font-size:13.5px;font-weight:600;color:var(--body)}
.mt-hint{font-size:13.5px;color:var(--mut);margin-top:14px}
.mt-tbl{margin-top:16px;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden}
.mt-th,.mt-tr{display:grid;grid-template-columns:2.2fr .75fr .9fr 1.15fr 1.25fr 1fr 1fr 1.05fr .95fr .55fr;gap:0 10px;align-items:center;padding:0 16px}
.mt-th{height:44px;background:var(--page);font-size:12px;font-weight:800;color:var(--mut);letter-spacing:.2px}
.mt-tr{min-height:76px;border-top:1px solid var(--line);font-size:13.5px;color:var(--body)}.mt-tr.open{background:var(--tint)}
.mt-v1{display:flex;gap:12px;align-items:center}.mt-v1 b{display:block;font-size:14px;color:var(--ink)}.mt-v1 small{display:block;font-size:12px;color:var(--mut);margin-top:3px;white-space:nowrap}
.mt-plate{display:inline-block;font-weight:800;color:var(--ink);background:var(--tray);border-radius:5px;padding:0 5px;margin-right:4px;font-size:11.5px;letter-spacing:.3px}
.mt-d{display:inline-flex;align-items:center;gap:6px;font-weight:600;color:var(--body);white-space:nowrap}.mt-d i{width:8px;height:8px;border-radius:50%}.mt-d.amb{color:#7A5200}.mt-d.amb i{background:#D9A021}.mt-d.red{color:var(--bad)}.mt-d.red i{background:#C8321F}
.mt-na{color:var(--mut);font-size:12.5px}
.mt-lg{width:10px!important;height:10px!important;border-radius:50%!important}.mt-lg.amb{background:#D9A021}.mt-lg.red{background:#C8321F}
.mt-renew{border-top:1px solid #F6D9C9;background:var(--tint);padding:16px 16px 18px 104px}
.mt-rn-h{display:flex;justify-content:space-between;align-items:center}.mt-rn-h b{font-size:15px;color:var(--ink)}.mt-rn-h .avx{background:#fff;width:32px;height:32px}
.mt-rn-g{display:grid;grid-template-columns:1fr 1fr 1.4fr;gap:12px;margin-top:12px}
.mt-rn-f{display:flex;gap:10px;align-items:center;margin-top:14px}.mt-rn-f small{flex:1;display:flex;gap:8px;align-items:center;font-size:13px;color:var(--body)}
.mt-f label{display:flex;align-items:center;gap:8px;font-size:13px;font-weight:700;color:var(--ink);margin-bottom:6px}.mt-f>small{display:block;font-size:12.5px;color:var(--mut);margin-top:4px}
.mt-in{display:flex;align-items:center;justify-content:space-between;height:44px;padding:0 14px;border:1px solid var(--inp);border-radius:12px;background:#fff;font-size:14.5px;color:var(--ink)}
.mt-up{display:flex;gap:10px;align-items:center;min-height:44px;padding:6px 12px;border:1px dashed var(--inp);border-radius:12px;background:#fff}.mt-up svg{color:var(--ok);flex:none}.mt-up b{display:block;font-size:13.5px;color:var(--ink)}.mt-up small{font-size:12px;color:var(--mut)}.mt-up.sm{min-height:40px;font-size:13px;color:var(--ink)}
.mt-tag{display:inline-flex;height:20px;align-items:center;padding:0 7px;border-radius:6px;font-size:11px;font-weight:800}.mt-tag.red{background:var(--bad-bg);color:var(--bad)}.mt-tag.amb{background:var(--warn-bg);color:var(--warn)}.mt-tag.grn{background:var(--ok-bg);color:var(--ok)}
.mt-chips{display:flex;flex-wrap:wrap;gap:8px}.mt-chips span{height:36px;display:flex;align-items:center;padding:0 14px;border:1px solid var(--inp);border-radius:999px;font-size:13.5px;font-weight:700;color:var(--body);background:#fff}.mt-chips span.on{border:2px solid var(--pri);background:var(--tint);color:var(--ink);padding:0 13px}
.mt-h2{display:block;font-size:12.5px;color:var(--mut);margin-top:10px}
.avr3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-bottom:10px}.avr2 .mt-f,.avr3 .mt-f{margin:0}
.mt-doc{display:grid;grid-template-columns:120px 1fr 1fr;gap:8px;align-items:center;margin-bottom:8px}.mt-doc b{font-size:13.5px;color:var(--ink)}.mt-doc .mt-in{height:40px;font-size:13.5px}
.mt-pan{width:540px}.mt-pan .avf{overflow:hidden}
.mt-empty{margin-top:28px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:36px 24px 30px;text-align:center}.mt-empty .mt-ph{width:300px;height:150px;border-radius:18px;margin:0 auto}.mt-empty .mt-ph:after{display:none}
.mt-empty h2{font-family:var(--h);font-size:26px;margin-top:20px}.mt-empty>p{max-width:520px;margin:8px auto 0;color:var(--body);font-size:15px;line-height:1.5}.mt-eb{display:flex;gap:10px;justify-content:center;margin-top:20px}
.mt-help{display:flex;align-items:center;gap:20px;margin-top:16px;padding:16px 20px;background:#fff;border:1px solid var(--line);border-radius:16px}.mt-help div{flex:1}.mt-help b{display:block;font-size:15px;color:var(--ink)}.mt-help small{font-size:13.5px;color:var(--mut)}
.mt-none{margin-top:20px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:48px 24px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:6px}.mt-none>svg{width:40px;height:40px;padding:8px;border-radius:50%;background:var(--ok-bg);color:var(--ok)}.mt-none b{font-size:18px;color:var(--ink)}.mt-none small{max-width:520px;font-size:14px;color:var(--mut);line-height:1.5}.mt-none .link{margin-top:6px}
.mt-sk .mt-ph.sk,.mt-sk i{background:linear-gradient(90deg,var(--tray),#F7F4F0,var(--tray))}.mt-sk i{display:block;height:12px;border-radius:6px;margin-top:10px}
.mt-kn{padding:0 28px 28px;background:var(--page);font-size:13.5px;color:var(--body);margin:0}
.mt-mc{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px;margin-top:10px}.mt-mc1{display:flex;gap:12px;align-items:flex-start}.mt-mc1>div{flex:1}.mt-mc1 b{display:block;font-size:14.5px;line-height:1.3;color:var(--ink);margin-top:6px}.mt-mc1 small{display:block;font-size:12px;color:var(--mut);margin-top:3px}
.mt-mc .zp{height:22px;font-size:11px;padding:0 8px}.mt-k{width:32px;height:32px;border-radius:10px;border:1px solid var(--line);display:grid;place-items:center;flex:none}
.mt-mm{display:flex;justify-content:space-between;margin-top:10px;padding-top:10px;border-top:1px solid var(--line);font-size:13px;color:var(--body)}.mt-mc .mt-al{font-size:12.5px}
.mt-mdoc{margin-top:8px;display:grid;grid-template-columns:1fr 1fr;gap:6px 12px}.mt-mdoc div{display:flex;flex-direction:column;font-size:12px;color:var(--mut)}.mt-mdoc .mt-d{font-size:13px}
.mt-msh{display:flex;flex-direction:column;gap:12px}.mt-msh .avp-h{padding:0}.mt-msh .avp-f{padding:6px 0 0;border:0}.mt-msh .avp-f .btn{flex:1;justify-content:center}.mt-msh .avnote{margin-top:0}
.mt-pf .mt-doc{grid-template-columns:1fr 1fr}.mt-pf .mt-doc b{grid-column:1/-1}.mt-pf{padding-top:0}.mt-pf .mt-f{margin-bottom:10px}.mt-sticky{display:flex;gap:10px;padding:12px 16px 26px;border-top:1px solid var(--line);background:#fff}.mt-sticky .btn{flex:1;justify-content:center}
.mt-empty.m{padding:24px 16px;margin-top:14px}.mt-empty.m .mt-ph{width:220px;height:110px}.mt-empty.m h2{font-size:21px}.mt-empty.m>p{font-size:14px}.mt-empty.m .mt-eb{flex-direction:column}.mt-empty.m .mt-eb .btn{justify-content:center}
.mt-help.m{padding:12px 14px;gap:12px}.mt-help.m small{font-size:12.5px}
.phone .pchips em.red{margin-left:4px}
</style>'''
AV=open(os.path.join(D,'..','..','availability-20-dec','src','gen_avail.py')).read()
AVCSS=AV.split("AVCSS='''")[1].split("'''")[0]
ICONS=ICONS0.replace('</svg>','<symbol id="clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></symbol></svg>') if 'id="clock"' not in ICONS0 else ICONS0
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Transport</title><!--V2CSS--><!--PCSS-->'+CSS+AVCSS+TRCSS+'</head><body><!--SPRITE-->'+ICONS+''.join(F)+'</body></html>'
open(os.path.join(D,'trp.html'),'w').write(html);print('ok',len(F))
