# Transport flow, step 1 (17 Dec): search with a Transport tab, and transport results.
# Built from the approved Milestone 2 templates (homepage.html, category.html); only transport parts change.
import os,re,sys
P=sys.argv[1]  # .../ceylon-milestone-2/src/pages
def rd(n):return open(os.path.join(P,n)).read()
def must(s,a,b,c=1):
    assert s.count(a)==c,(s.count(a),a[:80]);return s.replace(a,b)
SVG=lambda n:f'<svg class="i"><use href="#i-{n}"/></svg>'
# ---------- shared transport search (tabs + fields)
def tsearch(mode,ctx):
    tabs=(f'<div class="stabs" role="tablist" aria-label="What are you looking for">'
          f'<button type="button" class="stab" role="tab" aria-selected="false">{SVG("compass")}Experiences</button>'
          f'<button type="button" class="stab" role="tab" aria-selected="true">{SVG("car")}Transport</button>'
          f'<button type="button" class="stab" role="tab" aria-selected="false" aria-disabled="true">{SVG("bed")}Stays <span class="soon-tag">Coming soon</span></button></div>') if ctx=='home' else ''
    seg=(f'<div class="tseg" role="radiogroup" aria-label="Type of transport"><button type="button" role="radio" aria-checked="{str(mode=="taxi").lower()}">{SVG("route")}Taxi <small>one trip, A to B</small></button>'
         f'<button type="button" role="radio" aria-checked="{str(mode=="hire").lower()}">{SVG("cal")}Vehicle hire with driver <small>by the day</small></button></div>')
    def sf(lbl,val,ic,ph=False):return f'<div class="sf sf-pop"><label>{lbl}</label><button type="button" class="sfbtn"><span class="{"ph" if ph else ""}">{val}</span></button></div>'
    if mode=='taxi':
        f=[sf('From','Bandaranaike Airport (CMB)','pin'),'<button type="button" class="tswap" aria-label="Swap pickup and drop-off">'+SVG('swap')+'</button>',sf('To','Kandy · your hotel','pin'),sf('Pickup','Sat 24 Oct · 10:30 AM','cal'),sf('Passengers','2 adults · 3 bags','users')]
        cols='minmax(0,1.35fr) 40px minmax(0,1.35fr) minmax(0,1fr) minmax(0,1fr) auto'
    else:
        f=[sf('Pick up from','Kandy · your hotel','pin'),sf('Start','Mon 26 Oct · 8:00 AM','cal'),sf('For','5 days','clock'),sf('Passengers','2 adults · 3 bags','users')]
        cols='minmax(0,1.6fr) minmax(0,1.1fr) minmax(0,.8fr) minmax(0,1fr) auto'
    cls='sfields tfields'+(' col' if ctx=='panel' else '')
    st='' if ctx=='panel' else f' style="grid-template-columns:{cols}"'
    return f'<form class="search tsearch {ctx}" role="search" autocomplete="off">{tabs}{seg}<div class="{cls}"{st}>{"".join(f)}<button class="btn primary sgo" type="submit">{SVG("search")}<span>Search</span></button></div></form>'
TCSS='''
/* dark mode: Akila's 14 Dec traveller tokens (canvas, paper, field, border, input), local to the transport pages */
html[data-theme=dark]{--cn-page:#0E0E10;--cn-paper:#1F1F24;--dk-paper:#1F1F24;--cn-border:#3A3A41;--dk-border:#3A3A41;--cn-input:#62626B;--dk-input:#62626B;--dk-field:#111114;--dk-glass:rgba(31,31,36,.9)}
/* ===== Transport search (17 Dec): same .search/.stabs/.sf styles as the homepage, plus a taxi or hire switch ===== */
.tseg{display:inline-flex;gap:4px;padding:4px;margin:0 4px 10px;border-radius:999px;background:var(--dk-soft,#F4F4F5)}
.tseg button{display:inline-flex;align-items:center;gap:8px;border:0;background:none;padding:8px 14px;border-radius:999px;font:600 13.5px var(--text);color:var(--cn-muted);cursor:pointer;white-space:nowrap}
.tseg button small{font-weight:400;font-size:12px;color:var(--cn-muted)}
.tseg button .i{width:16px;height:16px}
.tseg button[aria-checked=true]{background:var(--dk-paper,#fff);color:var(--cn-ink);box-shadow:var(--shadow)}
html[data-theme=dark] .tseg{background:var(--cn-page)}
html[data-theme=dark] .tseg button[aria-checked=true]{background:var(--dk-track)}
.tswap{align-self:center;justify-self:center;width:36px;height:36px;border-radius:50%;border:1px solid var(--cn-border);background:var(--dk-paper,#fff);display:grid;place-items:center;color:var(--cn-ink);cursor:pointer}
.tswap .i{width:16px;height:16px}
.tfields .sf{border-right:1px solid var(--cn-border)}
.tfields .sf:has(+ .tswap){border-right:0}
.tfields .sf:nth-last-of-type(1){border-right:0}
.tsearch.panel{margin:0}
.tfields.col{grid-template-columns:1fr 1fr}
.tfields.col .sf{border-right:0;border-bottom:1px solid var(--cn-border)}
.tfields.col .sf:nth-of-type(1){border-radius:18px 0 0 0}
.tfields.col .tswap{display:none}
.tfields.col .sf:nth-of-type(3),.tfields.col .sf:nth-of-type(4){border-bottom:0}
.tfields.col .sf:nth-of-type(odd){border-right:1px solid var(--cn-border)}
.tfields.col .sgo{grid-column:1/-1}
@media (max-width:900px){.tfields{grid-template-columns:1fr 1fr!important}.tfields .tswap{display:none}.tfields .sf{border-bottom:1px solid var(--cn-border)}.tfields .sgo{grid-column:1/-1}}
@media (max-width:600px){.tfields{grid-template-columns:1fr!important}.tfields .sf{border-right:0!important}.tseg{display:flex;margin:0 0 10px}.tseg button{flex:1;justify-content:center;padding:8px 6px}.tseg button small{display:none}}
'''
# ---------- 1. homepage with the Transport tab
H=rd('homepage.html')
form_start=H.index('<form class="search" id="hero-search"');form_end=H.index('</form>',form_start)+7
orig=H[form_start:form_end]
for mode in ('taxi','hire'):
    h=H[:form_start]+tsearch(mode,'home')+orig.replace('<form class="search" id="hero-search"','<form class="search" id="hero-search" hidden',1)+H[form_end:]
    h=h.replace('</style>',TCSS+'</style>',1)
    h=must(h,'aria-label="Search experiences"><svg class="i"><use href="#i-search"/></svg>Search experiences</button>','aria-label="Search transport"><svg class="i"><use href="#i-search"/></svg>Search transport</button>')
    h=must(h,".observe($('#hero-search'));",".observe($('.tsearch'));")
    h=must(h,'<div class="squick" id="squick"><span>Popular:</span><a href="category.html">Sigiriya</a><a href="category.html">Whale watching</a><a href="category.html">3-day tours</a><a href="category.html">Ella Rock hike</a><a href="category.html">Yala safari</a></div>',
      '<div class="squick" id="squick"><span>Popular:</span><a href="transport.html">Airport to Kandy</a><a href="transport.html">Airport to Galle</a><a href="transport.html">Kandy to Ella</a><a href="transport.html">5 days with a driver</a><a href="transport.html">Sigiriya day trip</a></div>')
    open(os.path.join(P,f'home-transport-{mode}.html'),'w').write(h)
# ---------- 2. transport results (category template)
C=rd('category.html')
C=re.sub(r'<title>.*?</title>','<title>Bandaranaike Airport to Kandy: private drivers | Ceylon Nooks</title>',C,1)
C=re.sub(r'<meta name="description" content=".*?">','<meta name="description" content="Pre-booked private drivers from Bandaranaike Airport (CMB) to Kandy, from verified local partners. The price is for the whole vehicle and includes fuel, tolls and the driver.">',C,1)
C=C.replace('https://ceylonnooks.com/tours/culture-and-heritage','https://ceylonnooks.com/transport/cmb-to-kandy')
C=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://ceylonnooks.com/"},{"@type":"ListItem","position":2,"name":"Transport","item":"https://ceylonnooks.com/transport"},{"@type":"ListItem","position":3,"name":"Bandaranaike Airport to Kandy"}]}</script>',C,1,flags=re.S)
a=C.index('<nav class="crumbs"');b=C.index('<div class="subs xs bleed fade"')
HERO=f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="homepage.html">Home</a>{SVG("chev")}<a href="#">Transport</a>{SVG("chev")}<span aria-current="page">Bandaranaike Airport to Kandy</span></nav>
    <section class="chero" aria-labelledby="c-h">
      <div>
        <p class="kick">Transport · Taxi</p>
        <h1 id="c-h">Bandaranaike Airport to Kandy</h1>
        <p class="lede">Private, pre-booked drivers from verified local partners. Prices are for the whole vehicle, not per person, and include the driver, fuel and tolls.</p>
        <div class="stats"><span class="stat">{SVG("route")}About 3 h 30 min · 115 km</span><span class="stat">{SVG("tag")}From <span data-p0="49">USD 49</span> for the vehicle</span><span class="stat">{SVG("shield")}Free cancellation on most</span><span class="stat">{SVG("badge")}Drivers police checked</span></div>
      </div>
      {tsearch("taxi","panel")}
    </section>
    '''
C=C[:a]+HERO+C[b:]
C=must(C,'''<label class="fsel"><span class="sr" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Destination</span><select id="f-dest"><option value="">All destinations</option></select>''','''<label class="fsel"><span class="sr" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Driver speaks</span><select id="f-dest"><option value="">Driver speaks any language</option></select>''')
C=must(C,'''<select id="f-dur"><option value="">Any length</option><option value="half">Up to 4 hours</option><option value="day">Full day</option><option value="multi">Multi-day</option></select>''','''<select id="f-dur"><option value="">Any luggage</option><option value="3">3 or more large bags</option><option value="6">6 or more large bags</option></select>''')
C=must(C,'''<select id="f-price"><option value="">Any price</option><option value="50">Under USD 50</option><option value="100">Under USD 100</option><option value="200">Under USD 200</option></select>''','''<select id="f-price"><option value="">Any price</option><option value="60">Under USD 60</option><option value="100">Under USD 100</option><option value="200">Under USD 200</option></select>''')
C=must(C,'<button class="ftog" data-tog="free" aria-pressed="false"><svg class="i"><use href="#i-shield"/></svg>Full refund available</button>','<button class="ftog" data-tog="free" aria-pressed="false"><svg class="i"><use href="#i-shield"/></svg>Free cancellation</button>')
C=must(C,'<button class="ftog" data-tog="priv" aria-pressed="false"><svg class="i"><use href="#i-user"/></svg>Private</button>','<button class="ftog" data-tog="priv" aria-pressed="false"><svg class="i"><use href="#i-users"/></svg>Child seat available</button>')
C=must(C,'<button class="ftog" data-tog="sltda" aria-pressed="false"><svg class="i"><use href="#i-badge"/></svg>SLTDA registered</button>','<button class="ftog" data-tog="sltda" aria-pressed="false"><svg class="i"><use href="#i-badge"/></svg>SLTDA registered driver</button>')
C=must(C,'<option value="rate">Top rated</option>','<option value="rate">Top rated</option><option value="seats">Most seats</option>')
# lower sections: keep "good to know" and FAQ, rewritten for transport; drop destinations and the long SEO text
k0=C.index('<section class="sec2 alt" aria-labelledby="k-h">');k1=C.index('</main>')
LOW=f'''<section class="sec2 alt" aria-labelledby="k-h">
    <div class="wrap">
      <h2 id="k-h">Good to know before you go</h2>
      <div class="know">
        <div class="kn"><span class="ic">{SVG("user")}</span><h3>Meet your driver</h3><p>You see your driver's name, car and number plate on your booking, and their phone number 24 hours before pickup.</p></div>
        <div class="kn"><span class="ic">{SVG("tag")}</span><h3>One price for the vehicle</h3><p>The price covers the whole vehicle and everyone in it, with the driver, fuel and tolls. Fees and any VAT are included.</p></div>
        <div class="kn"><span class="ic">{SVG("bag")}</span><h3>Check the luggage space</h3><p>Each vehicle shows how many large bags fit. Surfboards or bikes? Ask the partner before you book.</p></div>
        <div class="kn"><span class="ic">{SVG("clock")}</span><h3>Roads take longer</h3><p>Sri Lankan roads are slow. Airport to Kandy is about 3 h 30 min, more in Colombo traffic. Leave time before flights.</p></div>
      </div>
    </div>
  </section>

  <section class="sec2" aria-labelledby="q-h">
    <div class="wrap faqw">
      <div><h2 id="q-h">Questions about private drivers</h2><p style="margin-top:10px">Can't find your answer? <a href="#">Visit the help centre</a>.</p></div>
      <div class="faq">
        <details open><summary>Is the price per person or for the vehicle?<svg class="i"><use href="#i-plus"/></svg></summary><p>For the whole vehicle. Choose a vehicle with enough seats and luggage space for your group.</p></details>
        <details><summary>What's the difference between a taxi and vehicle hire?<svg class="i"><use href="#i-plus"/></svg></summary><p>A taxi takes you from one place to another. With vehicle hire, the car and driver are yours for one or more days, and you plan the stops.</p></details>
        <details><summary>When do I see my driver's details?<svg class="i"><use href="#i-plus"/></svg></summary><p>Name, car and number plate as soon as the partner adds them, and the driver's phone number 24 hours before pickup. You can message them in Ceylon Nooks any time.</p></details>
        <details><summary>Can I cancel?<svg class="i"><use href="#i-plus"/></svg></summary><p>Every booking shows its cancellation policy as real dates before you book. Cancelling inside it is instant, less 5% of the refund for payment processing. If the partner cancels, you get everything back.</p></details>
      </div>
    </div>
  </section>
'''
C=C[:k0]+LOW+C[k1:]
# data and card
s0=C.index('const LIST=[');s1=C.index('const F={')
DATA='''const LIST=[
 {id:1,t:'Private car with driver',who:'Kandy Cabs and Tours',veh:'car',v:'Toyota Axio or similar',seats:3,bags:2,lang:['English','Sinhala'],p:58,r:4.9,n:212,pol:'free',later:1,child:1,sltda:1,tag:'Popular'},
 {id:2,t:'Van with driver',who:'Hill Country Walks',veh:'van',v:'Toyota KDH van',seats:8,bags:6,lang:['English','German','Sinhala'],p:85,r:4.8,n:96,pol:'free',later:1,child:1,sltda:1},
 {id:3,t:'Premium car with driver',who:'Ceylon Executive Transfers',veh:'car',v:'Toyota Prius or similar',seats:3,bags:2,lang:['English'],p:74,r:4.9,n:58,pol:'free',later:1,child:0,sltda:1},
 {id:4,t:'Van with driver, extra luggage space',who:'Lanka Wild Safaris',veh:'van',v:'Nissan Caravan',seats:9,bags:8,lang:['English','Sinhala'],p:92,r:4.7,n:41,pol:'host',later:0,child:1,sltda:0},
 {id:5,t:'Mini-coach with driver',who:'Island Coach Co.',veh:'coach',v:'Toyota Coaster',seats:20,bags:15,lang:['English','Chinese'],p:190,r:4.8,n:23,pol:'free',later:1,child:1,sltda:1,tag:'Groups'},
 {id:6,t:'Small car with driver',who:'Arkam Sahdi Tours',veh:'car',v:'Suzuki Wagon R',seats:3,bags:1,lang:['English','Sinhala','Tamil'],p:49,r:4.6,n:77,pol:'nonref',later:0,child:0,sltda:0},
 {id:7,t:'Van with driver',who:'Mirissa Ocean Co.',veh:'van',v:'Toyota HiAce',seats:9,bags:6,lang:['English','Russian'],p:88,r:4.6,n:35,pol:'free',later:1,child:1,sltda:0},
 {id:8,t:'Car with driver, English and German',who:'Kandy Cabs and Tours',veh:'car',v:'Toyota Allion',seats:3,bags:2,lang:['English','German'],p:62,r:4.8,n:140,pol:'free',later:1,child:1,sltda:1,tag:'New'},
];
const SUBS=[['all','All vehicles','car'],['car','Cars · up to 3','car'],['van','Vans · up to 9','users'],['coach','Mini-coaches · up to 20','users']];
'''
C=C[:s0]+DATA+C[s1:]
C=must(C,"$('#f-dest').innerHTML+=[...new Set(LIST.map(x=>x.d))].sort().map(d=>`<option>${d}</option>`).join('');","$('#f-dest').innerHTML+=[...new Set(LIST.flatMap(x=>x.lang))].sort().map(d=>`<option>${d}</option>`).join('');")
m0=C.index('function matches(');m1=C.index('function render(){')
C=C[:m0]+"function matches(x,skipSub){return (skipSub||F.sub==='all'||x.veh===F.sub)&&(!F.dest||x.lang.includes(F.dest))&&(!F.dur||x.bags>=+F.dur)&&(!F.price||x.p<+F.price)&&(!F.free||x.pol==='free')&&(!F.later||x.later)&&(!F.priv||x.child)&&(!F.sltda||x.sltda)}\n"+C[m1:]
C=must(C,"(k==='all'||x.sub===k)","(k==='all'||x.veh===k)")
C=must(C,"rate:(a,b)=>b.r-a.r}[F.sort]","rate:(a,b)=>b.r-a.r,seats:(a,b)=>b.seats-a.seats}[F.sort]")
L0=C.index("  $('#r-n').innerHTML=");L1=C.index("  const ld=") if "  const ld=" in C else C.index("$('#st-n').textContent=`${LIST.length} tours`;")+len("$('#st-n').textContent=`${LIST.length} tours`;")
RB="""  $('#r-n').innerHTML=`${r.length} ${r.length===1?'vehicle':'vehicles'} · 2 adults, 3 bags · Sat 24 Oct${any?' · <button class="reset" data-reset>Clear filters</button>':''}`;
  $('#r-h').textContent='Drivers for your trip';
  $('#grid').innerHTML=r.length?r.slice(0,F.shown).map(card).join(''):`<div class="empty"><h3>No vehicles match all of these filters</h3><p>Try removing one, or <button class="reset" data-reset>clear all filters</button>.</p></div>`;
  $('#moreb').innerHTML=r.length>F.shown?`<p>Showing ${F.shown} of ${r.length}</p><div class="bar"><i style="width:${F.shown/r.length*100}%"></i></div><button class="btn" data-more-list>Show more vehicles</button>`:r.length?`<p>That’s all ${r.length} ${r.length===1?'vehicle':'vehicles'}</p>`:'';
"""
C=C[:L0]+RB+C[L1:]
C=C.replace("url:`https://ceylonnooks.com/tours/${x.id}`","url:`https://ceylonnooks.com/transport/${x.id}`")
c0=C.index('function card(x){');c1=C.index("$('#dests').innerHTML")
CARD='''function card(x){
  const pol={free:['shield','Free cancellation',''],host:['doc','Partner’s own cancellation policy','host'],nonref:['alert','Non-refundable','nr']}[x.pol];
  const vt={car:'Car',van:'Van',coach:'Mini-coach'}[x.veh];
  return `<a class="lc" href="transport-listing.html"><div class="ph vph"><span class="vph-i"><svg class="i"><use href="#i-car"/></svg><small>Partner’s photo of the vehicle</small></span>${x.tag?`<span class="tagc">${x.tag}</span>`:''}<button class="fav" type="button" data-fav="${x.id}" aria-pressed="${saved.has(x.id)}" aria-label="Save ${x.t}"><svg class="i"><use href="#i-heart"/></svg></button></div>
  <div class="row1"><span>${vt} · up to ${x.seats} people</span><span class="r"><svg class="i"><use href="#i-star"/></svg>${x.r.toFixed(1)} <span style="color:var(--cn-muted);font-weight:400">(${x.n})</span></span></div>
  <h3>${x.t}</h3><p class="facts">${x.v} · ${x.bags} large ${x.bags===1?'bag':'bags'} · A/C</p><p class="facts">${x.who} · speaks ${x.lang.join(', ')}</p>
  <span class="pol ${pol[2]}"><svg class="i"><use href="#i-${pol[0]}"/></svg>${pol[1]}${x.later&&x.pol!=='nonref'?' · Pay later':''}</span>
  <p class="pr"><b data-p0="${x.p}">${fmt0(x.p)}</b> <small>for the vehicle, this trip</small></p></a>`;
}
'''
C=C[:c0]+CARD+C[c1:]
d0=C.index("$('#dests').innerHTML");d1=C.index('window.onCur=render;')
C=C[:d0]+C[d1:]
VCSS='''
/* ===== Transport results (17 Dec) ===== */
.vph{display:grid;place-items:center;background:var(--dk-soft,#F4F4F5)!important;aspect-ratio:4/3!important}
.vph{border:1px solid var(--cn-border)}
.vph-i{display:flex;flex-direction:column;align-items:center;gap:8px;color:var(--cn-muted);text-align:center;padding:0 16px}
.vph-i .i{width:40px;height:40px;stroke-width:1.4}
.vph-i small{font-size:12px}
.chero{align-items:start}
'''
HL=rd('homepage.html').splitlines()
BASE_S='\n'.join([HL[19]]+HL[21:38])+'\n'
PCSS="""
.tsearch.panel{margin-top:28px;box-shadow:0 20px 40px -24px rgba(120,52,16,.3),0 2px 6px rgba(24,24,27,.05)}
.tsearch.panel .tseg{margin:0 0 10px}
.tfields.col .sf{padding:12px 16px}
.tfields.col .sgo{margin:8px;min-height:52px}
@media (max-width:600px){.tsearch.panel{margin-top:0}.tfields.col{grid-template-columns:1fr}.tfields.col .sf{border-right:0!important;border-bottom:1px solid var(--cn-border)!important}.tfields.col .sf:nth-of-type(1){border-radius:18px 18px 0 0}}
"""
C=C.replace('</style>',BASE_S+TCSS+VCSS+PCSS+'</style>',1)
open(os.path.join(P,'transport.html'),'w').write(C)
print('ok')
