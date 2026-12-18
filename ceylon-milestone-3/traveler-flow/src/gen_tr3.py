# Transport flow, step 3 (17 Dec): one vehicle's listing with the booking box.
# Built from the approved Milestone 2 listing.html; the booking rules (booking.js) are unchanged.
import os,re,sys
P=sys.argv[1]
def must(s,a,b,c=1):
    assert s.count(a)==c,(s.count(a),a[:90]);return s.replace(a,b)
def cut(s,a,b,new):
    i=s.index(a);j=s.index(b,i);return s[:i]+new+s[j:]
SV=lambda n:f'<svg class="i"><use href="#i-{n}"/></svg>'
H=open(os.path.join(P,'listing.html')).read()
H=re.sub(r'<title>.*?</title>','<title>Private van with driver, Bandaranaike Airport to Kandy | Ceylon Nooks</title>',H,count=1)
H=re.sub(r'<meta name="description" content=".*?">','<meta name="description" content="Toyota KDH van with an English and German speaking driver, from Hill Country Walks. Up to 8 passengers and 6 large bags. One price for the van, with fuel, tolls and parking included.">',H,count=1)
H=cut(H,'<nav class="crumbs"','</nav>',f'<nav class="crumbs" aria-label="Breadcrumb"><a href="homepage.html">Home</a>{SV("chev")}<a href="#">Transport</a>{SV("chev")}<a href="transport.html">Bandaranaike Airport to Kandy</a>{SV("chev")}<span aria-current="page">Private van with driver</span>')
# title block
H=must(H,'<h1>Kandy Cultural City Tour</h1>','<p class="tkick">Taxi · one way</p><h1>Private van with driver</h1>')
H=must(H,'<span class="rate"><svg class="i"><use href="#i-star"/></svg>4.9</span><a href="#reviews">128 reviews</a>','<span class="rate"><svg class="i"><use href="#i-star"/></svg>4.8</span><a href="#reviews">96 reviews</a>')
H=must(H,'<span><svg class="i"><use href="#i-pin"/></svg>Kandy, Central Province</span>','<span><svg class="i"><use href="#i-pin"/></svg>Based in Kandy, drives island-wide</span>')
H=must(H,'<a href="host-profile.html">Hosted by Aravinda</a>','<a href="host-profile.html">Run by Hill Country Walks</a>')
c0=H.index('<div class="chips">');c1=H.index('<section class="blk" aria-labelledby="ov">')
H=H[:c0]+f'''<div class="chips">
        <span class="chip tip" tabindex="0" data-tip="Only your group rides in the van."><svg class="i"><use href="#i-user"/></svg>Private</span>
        <span class="chip"><svg class="i"><use href="#i-users"/></svg>Up to 8 passengers</span>
        <span class="chip"><svg class="i"><use href="#i-bag"/></svg>6 large bags</span>
        <span class="chip"><svg class="i"><use href="#i-car"/></svg>Toyota KDH van · A/C</span>
        <span class="chip"><svg class="i"><use href="#i-lang"/></svg>English, German, Sinhala</span>
      </div>

      <div class="facts">
        <div class="fact"><span class="ic">{SV("route")}</span><span><b>Bandaranaike Airport to Kandy</b>About 3 h 30 min · 115 km, from your search</span></div>
        <div class="fact"><span class="ic">{SV("clock")}</span><span><b>Waits 60 minutes, free</b>From when your flight lands. Add your flight number at checkout</span></div>
        <div class="fact"><span class="ic">{SV("tag")}</span><span><b>One price for the van</b>Driver, fuel, tolls and parking included</span></div>
      </div>

      '''+H[c1:]
# about, the vehicle, how it works
a0=H.index('<section class="blk" aria-labelledby="ov">');a1=H.index('<section class="blk" aria-labelledby="pk-h">')
H=H[:a0]+f'''<section class="blk" aria-labelledby="ov">
        <h2 id="ov">About this ride</h2>
        <div class="more-txt" id="ovtxt">
          <p>A private, air-conditioned van from the airport straight to your hotel in Kandy. Your driver meets you in the arrivals hall with a sign showing your name, helps with your bags and takes the expressway past Colombo.</p>
          <p>Hill Country Walks has run tours and transfers from Kandy since 2016. Their drivers speak English, and some speak German. Want to stop for tea or a rest on the way? Short stops of up to 30 minutes are fine, just ask your driver.</p>
          <p>The price is for the whole van, so it stays the same for 1 or 8 passengers.</p>
        </div>
        <button class="tbtn" data-more="ovtxt">Read more</button>
      </section>

      <section class="blk" aria-labelledby="hl-h">
        <h2 id="hl-h">The vehicle</h2>
        <ul class="hl">
          <li>{SV("check")}Toyota KDH van, 2019, white</li>
          <li>{SV("check")}8 passenger seats, all with seat belts</li>
          <li>{SV("check")}Room for 6 large bags and 6 small bags</li>
          <li>{SV("check")}Air conditioning</li>
          <li>{SV("check")}Child seats free, ask at checkout</li>
          <li>{SV("check")}Phone chargers and bottled water</li>
        </ul>
      </section>

      <section class="blk" aria-labelledby="it-h">
        <h2 id="it-h">How it works</h2>
        <div class="itin">
          <div class="stop"><span class="n">1</span><div><h3>Book and add your flight number</h3><p>Hill Country Walks confirms within 24 hours. If they can’t take it, your booking is released and you’re not charged.</p></div></div>
          <div class="stop"><span class="n">2</span><div><h3>See your driver on your booking</h3><p>Their name, the van and its number plate, as soon as Hill Country Walks adds them. Message them on Ceylon Nooks any time.</p><div class="sm"><span>{SV("user")}Driver’s phone number 24 hours before pickup</span></div></div></div>
          <div class="stop"><span class="n">3</span><div><h3>Meet at arrivals</h3><p>Your driver tracks your flight and waits up to 60 minutes after landing, free.</p><div class="sm"><span>{SV("clock")}Sat 24 Oct, from 10:30 AM</span></div></div></div>
          <div class="stop"><span class="n end">4</span><div><h3>Straight to your hotel in Kandy</h3><p>About 3 h 30 min, more in Colombo traffic.</p></div></div>
        </div>
      </section>

      '''+H[a1:]
H=cut(H,'<div class="pick">','</section>\n\n      <section class="blk" aria-labelledby="in-h">',f'''<div class="pick">
          <div class="pbox"><h3>{SV("pin")}Pickup</h3><p>Arrivals hall, Bandaranaike International Airport (CMB). Your driver holds a sign with your name by the exit from customs.</p><a class="link" href="https://www.google.com/maps/search/?api=1&query=7.1808,79.8841" target="_blank" rel="noopener">Open in Google Maps<svg class="i"><use href="#i-arrow"/></svg></a></div>
          <div class="pbox"><h3>{SV("flag")}Drop-off</h3><p>Your hotel or any address in Kandy. Add it at checkout, or tell your driver on the day.</p></div>
        </div>
      ''')
H=cut(H,'<div class="inc">','</section>\n\n      <section class="blk" id="cancellation-policy"',f'''<div class="inc">
          <div class="yes"><h3>Included</h3><ul><li>{SV("check")}Private van and driver</li><li>{SV("check")}Fuel, expressway tolls and airport parking</li><li>{SV("check")}Up to 60 minutes’ wait after landing</li><li>{SV("check")}Short stops on the way, up to 30 minutes</li><li>{SV("check")}Bottled water</li><li>{SV("check")}All taxes</li></ul></div>
          <div class="no"><h3>Not included</h3><ul><li>{SV("x")}Longer stops or detours, agree them with your driver</li><li>{SV("x")}Entry tickets for places you stop at</li><li>{SV("x")}Tips</li></ul></div>
        </div>
      ''')
H=must(H,'<h2 id="host-h">Your host</h2>','<h2 id="host-h">Your transport partner</h2>')
# reviews
H=must(H,'<div class="rbig">4.9 <small>out of 5</small></div>','<div class="rbig">4.8 <small>out of 5</small></div>')
H=must(H,'128 verified reviews</p>','96 verified reviews</p>')
H=cut(H,'<div class="rcats">','</div>\n        </div>\n        <div class="revs">','<div class="rcats"><div class="rcat"><b>4.9</b>Driving</div><div class="rcat"><b>4.9</b>On time</div><div class="rcat"><b>4.8</b>Vehicle</div><div class="rcat"><b>4.8</b>Communication</div><div class="rcat"><b>4.7</b>Value for money</div><div class="rcat"><b>4.9</b>Help with bags</div>')
H=cut(H,'<div class="revs">','<button class="btn" style="margin-top:24px" data-act="reviews">','''<div class="revs">
          <div class="rev"><div class="who"><span class="ini">SL</span><span><b>Sophie L.</b><small>United Kingdom · September 2026</small></span></div><p>Our flight was an hour late and Nuwan was still there with the sign. Careful driver, and he stopped for king coconut halfway.</p></div>
          <div class="rev"><div class="who"><span class="ini">KT</span><span><b>Kenji T.</b><small>Japan · August 2026</small></span></div><p>Plenty of room for two children, a buggy and four big cases. The van was clean and cool.</p></div>
          <div class="rev"><div class="who"><span class="ini">MR</span><span><b>Marcus R.</b><small>Australia · August 2026</small></span></div><p>Good driver, but we sat in Colombo traffic for an hour. Leave plenty of time.</p><div class="reply"><b>Hill Country Walks replied:</b> Thanks Marcus. We now take the outer ring road at rush hour.</div></div>
          <div class="rev"><div class="who"><span class="ini">AN</span><span><b>Anna N.</b><small>Germany · July 2026</small></span></div><p>Lovely to have a driver who spoke German. Booked two days before and it all went smoothly.</p></div>
        </div>
        ''')
H=must(H,'Show all 128 reviews','Show all 96 reviews')
H=cut(H,'<h2 id="fq-h">Questions</h2>','</section>',f'''<h2 id="fq-h">Questions</h2>
        <details open><summary>What if my flight is late?<svg class="i"><use href="#i-plus"/></svg></summary><p>Add your flight number at checkout. Your driver tracks it and waits up to 60 minutes after landing, free. For longer delays, message your driver on Ceylon Nooks.</p></details>
        <details><summary>Will all our bags fit?<svg class="i"><use href="#i-plus"/></svg></summary><p>This van takes 6 large and 6 small bags. Surfboards, bikes or a lot of luggage? Ask Hill Country Walks before you book.</p></details>
        <details><summary>Can we stop on the way?<svg class="i"><use href="#i-plus"/></svg></summary><p>Yes, short stops of up to 30 minutes are included. Agree longer stops or detours with your driver.</p></details>
        <details><summary>Are child seats available?<svg class="i"><use href="#i-plus"/></svg></summary><p>Yes, free. Add the children’s ages at checkout.</p></details>
      ''')
H=must(H,'aria-label="Book this tour"','aria-label="Book this ride"')
# booking box: route, date, pickup time, passengers and bags
H=must(H,'<p class="price"><small>From</small> <span data-p0="100">USD 100</span> <small>per adult</small></p>','<p class="price"><span data-p0="85">USD 85</span> <small>for the van, one way</small></p>')
H=must(H,'''<div class="fields">
          <button class="fld" id="f-date"''',f'''<div class="route"><span class="rd"><i></i><i></i></span><span class="rp"><small>From</small><b>Bandaranaike Airport (CMB)</b><small>To</small><b>Kandy · your hotel</b></span><a href="transport.html" class="rchg">Change</a></div>
        <div class="fields">
          <button class="fld" id="f-date"''')
H=must(H,'<small>Travellers</small><span id="v-gst">2 adults</span>','<small>Passengers</small><span id="v-gst">2 adults · 3 bags</span>')
H=must(H,'<small>Start time</small><span id="v-time">8:00 AM</span>','<small>Pickup time</small><span id="v-time">10:30 AM</span>')
H=must(H,'aria-label="Travellers"></div>','aria-label="Passengers and bags"></div>')
H=must(H,'aria-label="Start time"></div>','aria-label="Pickup time"></div>')
H=must(H,'<a href="#" data-act="ask">Ask Aravinda a question</a>','<a href="#" data-act="ask">Ask Hill Country Walks a question</a>')
H=must(H,'<h2 id="rl-h">More tours from Kandy</h2>','<h2 id="rl-h">Other vehicles for this trip</h2>')
# ---------- script
G0=H.index('/* ---------- gallery ---------- */');G1=H.index('/* ---------- popovers in the widget ---------- */')
GAL='''/* ---------- gallery: the partner uploads the vehicle photos (17 Dec: placeholders until then) ---------- */
const PH=['Outside','Inside, the seats','Luggage space','Driver’s seat','Side view','Back seats','Boot open','Dashboard'].map(c=>[null,'Partner’s photo: '+c]);
const vph=(c,big)=>`<span class="vph${big?' big':''}"><span class="vph-i"><svg class="i"><use href="#i-car"/></svg><small>${c}</small></span></span>`;
$('#gal').innerHTML='<div class="gtrack" id="gtrack">'+PH.slice(0,5).map(([f,c],i)=>`<button data-photo="${i}" aria-label="Open photo ${i+1} of ${PH.length}: ${c}">${vph(c,!i)}</button>`).join('')+
  `<button class="gmore" data-gallery>${vph('')}<span><b>+${PH.length-5} more</b>Show all ${PH.length} photos</span></button></div>`+
  `<button class="all" data-gallery><svg class="i"><use href="#i-grid"/></svg>Show all ${PH.length} photos</button><span class="count">1 / ${PH.length}</span>`;
$('#gm-n').textContent=`${PH.length} photos`;
(()=>{const t=$('#gtrack'),g=$('#gal');t.addEventListener('scroll',()=>{const b=t.querySelector('button');const i=Math.round(t.scrollLeft/(b.offsetWidth+8));
  g.querySelector('.count').textContent=`${Math.min(i,4)+1} / ${PH.length}`;g.classList.toggle('on-more',i>=5)},{passive:true})})();
$('#gm-grid').innerHTML=PH.map(([f,c],i)=>`<button class="${i%3===0?'wide':''}" data-photo="${i}" aria-label="Open photo ${i+1}: ${c}">${vph(c)}</button>`).join('')+`<p class="gm-cap">Photos are uploaded by the transport partner. Tap any photo to see it full screen.</p>`;
let vi=0;
function openGallery(){$('#gm').classList.add('open');document.body.style.overflow='hidden';setTimeout(()=>$('#gm [data-gm-close]').focus(),50)}
function closeGallery(){$('#gm').classList.remove('open');if(!$('#vw').classList.contains('open'))document.body.style.overflow=''}
function view(i){vi=(i+PH.length)%PH.length;const [f,c]=PH[vi];
  $('#vw-cap').textContent=c;$('#vw-ct').textContent=`${vi+1} / ${PH.length}`;
  $$('#vw-th button').forEach((b,j)=>b.setAttribute('aria-current',j===vi));
  $('[data-vw="-1"]').disabled=vi===0;$('[data-vw="1"]').disabled=vi===PH.length-1}
$('#vw-th').innerHTML=PH.map(([f,c],i)=>`<button data-thumb="${i}" aria-label="Photo ${i+1}">${vph('')}</button>`).join('');
function openViewer(i){$('#vw').classList.add('open');document.body.style.overflow='hidden';view(i);setTimeout(()=>$('#vw [data-vw-close]').focus(),50)}
function closeViewer(){$('#vw').classList.remove('open');if(!$('#gm').classList.contains('open'))document.body.style.overflow=''}
let sx=null;const st=$('#vw-st');
st.addEventListener('touchstart',e=>{sx=e.touches[0].clientX},{passive:true});
st.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)view(vi+(dx<0?1:-1));sx=null});

/* ---------- transport listing (17 Dec) ----------
   The price is for the whole vehicle, so the shared booking rules get one "unit" (S.adults=1 at RATE.adult),
   and the passengers and bags are kept apart in T. Fees, VAT, the policy and pay later work as for experiences. */
RATE.adult=85;RATE.child=0;
Object.assign(L,{host:'Hill Country Walks',hostShort:'Hill Country Walks',policy:'flexible',creds:{sltda:true,police:true},langs:['English','German','Sinhala']});
const T={adults:2,children:0,bags:3,small:2};
S.time='10:30';S.date='2026-10-24';S.adults=1;S.children=0;
const paxTxt=()=>[`${T.adults} adult${T.adults>1?'s':''}`,T.children&&`${T.children} child${T.children>1?'ren':''}`].filter(Boolean).join(', ')+` · ${T.bags} bag${T.bags===1?'':'s'}`;
const TIMES=[['06:00','6:00 AM'],['08:00','8:00 AM'],['10:30','10:30 AM'],['13:00','1:00 PM'],['16:00','4:00 PM'],['19:00','7:00 PM']];
const tLabel=k=>(TIMES.find(x=>x[0]===k)||[k,k])[1];

'''
H=H[:G0]+GAL+H[G1:]
# passengers and bags popover
R0=H.index('function renderGst(){');R1=H.index('function closePops(){')
H=H[:R0]+'''function renderGst(){
  const row=(k,l,s,min,max)=>`<div class="gst"><span><b>${l}</b><small>${s}</small></span><span class="step"><button data-g="${k}" data-d="-1" ${T[k]<=min?'disabled':''} aria-label="Fewer ${l.toLowerCase()}">−</button><output>${T[k]}</output><button data-g="${k}" data-d="1" ${T[k]>=max||(k!=='bags'&&k!=='small'&&T.adults+T.children>=8)?'disabled':''} aria-label="More ${l.toLowerCase()}">+</button></span></div>`;
  $('#pop-gst').innerHTML=row('adults','Adults','Age 12 and over',1,8)+row('children','Children','Under 12. Child seats are free',0,7)+row('bags','Large bags','Checked suitcases',0,6)+row('small','Small bags','Cabin bags and backpacks',0,6)+`<p class="gnote">This van takes up to 8 passengers and 6 large bags.</p>`;
}
function renderTime(){
  $('#pop-time').innerHTML=`<p class="gnote" style="margin:0 0 10px">Landing at the airport? Choose your landing time. Your driver tracks your flight.</p><div class="slots">${TIMES.map(([k,l])=>`<button data-time="${k}" aria-pressed="${S.time===k}">${l}</button>`).join('')}</div>`;
}
'''+H[R1:]
H=must(H,"function askCtx(){const s=startAt();return s?`${fd(s,{weekday:'short',day:'numeric',month:'short'})}, ${S.time==='08:00'?'8:00 AM':'10:00 AM'} · ${S.adults} adult${S.adults>1?'s':''}${S.children?`, ${S.children} child${S.children>1?'ren':''}`:''}`:'No date chosen yet'}",
 "function askCtx(){const s=startAt();return s?`${fd(s,{weekday:'short',day:'numeric',month:'short'})}, ${tLabel(S.time)} · ${paxTxt()}`:'No date chosen yet'}")
H=H.replace('<div><b>Kandy Cultural City Tour</b><small>${askCtx()}</small></div>','<div><b>Private van with driver · Airport to Kandy</b><small>${askCtx()}</small></div>')
H=H.replace('<small>Kandy Cultural City Tour · ${askCtx()}</small>','<small>Private van with driver · ${askCtx()}</small>')
H=must(H,'<span class="ask-av">AP</span>','<span class="ask-av">HC</span>')
H=must(H,'<button type="button" data-ask-topic="pickup">Pickup</button><button type="button" data-ask-topic="diet">Dietary needs</button><button type="button" data-ask-topic="access">Accessibility</button><button type="button" data-ask-topic="group">Private group</button>','<button type="button" data-ask-topic="pickup">Pickup</button><button type="button" data-ask-topic="diet">Extra luggage</button><button type="button" data-ask-topic="access">Accessibility</button><button type="button" data-ask-topic="group">Stops on the way</button>')
H=must(H,'placeholder="Ask about pickup, what to bring, dietary needs or anything else"','placeholder="Ask about pickup, luggage, stops on the way or anything else"')
H=must(H,'Your date and travellers stay chosen while you wait.','Your date and passengers stay chosen while you wait.')
H=must(H,"Phone numbers are shared on your booking 24 hours before the start.","Your driver’s phone number is shared on your booking 24 hours before pickup.")
H=must(H,'Back to the tour</button>','Back to the ride</button>')
H=must(H,"const add={pickup:'Could you pick us up from our hotel? ',diet:'We have a dietary need: ',access:'Is the tour suitable for ',group:'Could we make this a private tour for our group? '}","const add={pickup:'Where exactly will the driver meet us? ',diet:'We have extra luggage: ',access:'Is the van suitable for ',group:'Could we stop on the way at '}")
# widget
H=must(H,"$('#v-gst').textContent=[S.adults&&`${S.adults} adult${S.adults>1?'s':''}`,S.children&&`${S.children} child${S.children>1?'ren':''}`].filter(Boolean).join(', ');","$('#v-gst').textContent=paxTxt();")
H=must(H,"$('#v-time').textContent=S.time==='08:00'?'8:00 AM':'10:00 AM';","$('#v-time').textContent=tLabel(S.time);")
H=must(H,"$('#bill').innerHTML=`<div><span class=\"k\">${S.adults} adult${S.adults>1?'s':''} × ${fmt(RATE.adult)}</span><span>${fmt(l.a)}</span></div>`+\n    (S.children?`<div><span class=\"k\">${S.children} child${S.children>1?'ren':''} × ${fmt(RATE.child)}</span><span>${fmt(l.c)}</span></div>`:'')+",
 "$('#bill').innerHTML=`<div><span class=\"k\">Private van, one way</span><span>${fmt(l.a)}</span></div>`+")
H=must(H,":'per adult'}</small>",":'for the van'}</small>")
H=must(H,"if(x.g){S[x.g]+=+x.d;renderGst();renderWidget();return}","if(x.g){T[x.g]+=+x.d;renderGst();renderWidget();return}")
H=must(H,"location.href='checkout.html#'+new URLSearchParams({d:S.date,t:S.time,a:S.adults,c:S.children,","location.href='transport-checkout.html#'+new URLSearchParams({d:S.date,t:S.time,a:T.adults,c:T.children,bags:T.bags,")
# host card
H=must(H,'<span class="av">AP<span class="vf"','<span class="av">HC<span class="vf"')
H=must(H,'<p class="hs">Licensed guide in Kandy · Hosting since 2019</p>','<p class="hs">Transport partner in Kandy · On Ceylon Nooks since 2019 · 6 vehicles, 5 drivers</p>')
H=must(H,'<span><b>412</b> reviews across all tours</span>','<span><b>412</b> reviews across all listings</span>')
H=H.replace('<b>Registered with Sri Lanka Tourism</b><small>SLTDA national tourist guide licence</small>','<b>Registered with Sri Lanka Tourism</b><small>SLTDA registered transport provider</small>')
H=must(H,'<p class="note">To protect your payment, always pay and message through Ceylon Nooks.</p>`;','<p class="note">Your driver’s name, van and number plate appear on your booking once Hill Country Walks adds them. To protect your payment, always pay and message through Ceylon Nooks.</p>`;')
# related: other vehicles
r0=H.index("$('#rel').innerHTML=");r1=H.index('/* ---------- prototype controls ---------- */')
H=H[:r0]+'''$('#rel').innerHTML=[['Private car with driver','Car · up to 3 people · 2 bags',58],['Premium car with driver','Car · up to 3 people · 2 bags',74],['Van with driver, extra luggage space','Van · up to 9 people · 8 bags',92],['Mini-coach with driver','Mini-coach · up to 20 people',190]]
  .map(([t,s,p])=>`<a class="rcard" href="#"><div class="ph">${vph('Partner’s photo of the vehicle')}</div><h3>${t}</h3><p>${s}</p><p class="pr"><b data-p0="${p}">${fmt0(p)}</b> for the vehicle, this trip</p></a>`).join('');

'''+H[r1:]
H=must(H,"const PRESET={s1:'2026-10-28',s2:'2026-10-16',s3:'2026-10-14'};","const PRESET={s1:'2026-10-24',s2:'2026-10-16',s3:'2026-10-14'};")
H=H.replace("toast({share:'Link copied',save:'Saved to your list',ask:'Opens a chat with Aravinda',report:'Opens the report form',reviews:'Opens all reviews',profile:'Opens Aravinda’s profile'","toast({share:'Link copied',save:'Saved to your list',ask:'Opens a chat with Hill Country Walks',report:'Opens the report form',reviews:'Opens all reviews',profile:'Opens the partner’s profile'")
CSS='''
/* ===== Transport listing (17 Dec) ===== */
.tkick{font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--cn-primary-text);margin:0 0 6px}
.vph{display:grid;place-items:center;width:100%;height:100%;min-height:100%;background:var(--dk-soft,#F4F4F5);border:1px solid var(--cn-border);border-radius:inherit}
.vph-i{display:flex;flex-direction:column;align-items:center;gap:8px;color:var(--cn-muted);text-align:center;padding:0 12px}
.vph-i .i{width:36px;height:36px;stroke-width:1.4}.vph.big .vph-i .i{width:56px;height:56px}
.vph-i small{font-size:12.5px;line-height:1.35}
.rcard .ph .vph{aspect-ratio:4/3;height:auto}
.route{display:grid;grid-template-columns:14px 1fr auto;gap:12px;align-items:start;padding:12px 14px;margin-bottom:10px;border:1px solid var(--cn-input);border-radius:12px;background:var(--dk-field,#fff)}
.route .rd{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:space-between;height:calc(100% - 26px);margin-top:20px}
.route .rd:before{content:"";position:absolute;top:8px;bottom:8px;left:50%;border-left:1.5px dashed var(--cn-input)}
.route .rd i{position:relative;width:9px;height:9px;border-radius:50%;border:2px solid var(--cn-ink);background:var(--dk-field,#fff);flex:none}
.route .rd i+i{background:var(--cn-ink)}
.route .rp{display:grid;gap:1px;min-width:0}.route .rp small{font-size:12px;font-weight:600;color:var(--cn-muted)}.route .rp b+small{margin-top:8px}
.route .rp b{font-size:14.5px;font-weight:500;color:var(--cn-ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.route .rchg{font-size:13.5px;font-weight:600;color:var(--cn-primary-text);text-decoration:underline;text-underline-offset:3px}
.gnote{font-size:13px;color:var(--cn-muted);margin:10px 0 0}
#pop-gst .gst+.gst{margin-top:0}
html[data-theme=dark]{--cn-page:#0E0E10;--cn-paper:#1F1F24;--dk-paper:#1F1F24;--cn-border:#3A3A41;--dk-border:#3A3A41;--cn-input:#62626B;--dk-input:#62626B;--dk-field:#111114;--dk-glass:rgba(31,31,36,.9)}
'''
H=H.replace('</style>',CSS+'</style>',1)
open(os.path.join(P,'transport-listing.html'),'w').write(H)
print('ok')
