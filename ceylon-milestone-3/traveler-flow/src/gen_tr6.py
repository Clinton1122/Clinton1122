# Transport flow, step 6 (18 Dec): vehicle hire with a driver, priced per day.
# Made from the generated taxi pages (gen_tr1, gen_tr3, gen_tr4); run those first.
# The shared booking rules get one unit per day (S.adults = days, RATE.adult = day rate), so fees, VAT,
# the cancellation policy and pay later work unchanged.
import os,re,sys
P=sys.argv[1]
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'gen_tr1.py')).read()
exec(src[:src.index('# ---------- 1. homepage')].replace("P=sys.argv[1]","P=%r"%P))   # SVG, tsearch, TCSS
def must(s,a,b,c=1):
    assert s.count(a)==c,(s.count(a),a[:100]);return s.replace(a,b)
def cut(s,a,b,new,inc_b=False):
    i=s.index(a);j=s.index(b,i)+(len(b) if inc_b else 0);return s[:i]+new+s[j:]
rd=lambda n:open(os.path.join(P,n)).read()
wr=lambda n,s:open(os.path.join(P,n),'w').write(s)
DAYS,RATE=5,55
# ================= results
R=rd('transport.html')
R=re.sub(r'<title>.*?</title>','<title>Vehicle hire with a driver in Kandy | Ceylon Nooks</title>',R,count=1)
R=re.sub(r'<meta name="description" content=".*?">','<meta name="description" content="Hire a car, van or mini-coach with a driver by the day, starting in Kandy. Priced per day for the whole vehicle, with the driver, fuel up to a daily distance, tolls, and the driver’s meals and room included.">',R,count=1)
R=R.replace('"name":"Bandaranaike Airport to Kandy"','"name":"Vehicle hire in Kandy"').replace('https://ceylonnooks.com/transport/cmb-to-kandy','https://ceylonnooks.com/transport/hire/kandy')
R=must(R,'<span aria-current="page">Bandaranaike Airport to Kandy</span>','<span aria-current="page">Vehicle hire in Kandy</span>')
R=cut(R,'<p class="kick">Transport · Taxi</p>','</form>',f'''<p class="kick">Transport · Vehicle hire</p>
        <h1 id="c-h">Vehicle hire with a driver, from Kandy</h1>
        <p class="lede">A car or van and a local driver for as many days as you need. You choose the stops each day. Prices are per day for the whole vehicle, not per person.</p>
        <div class="stats"><span class="stat">{SVG("cal")}Priced per day</span><span class="stat">{SVG("tag")}From <span data-p0="45">USD 45</span> a day</span><span class="stat">{SVG("route")}Up to 150 km a day included</span><span class="stat">{SVG("bed")}Driver’s meals and room included</span></div>
      </div>
      {tsearch("hire","panel")}''',inc_b=True)
L0=R.index('const LIST=[');L1=R.index('const SUBS=')
R=R[:L0]+'''const LIST=[
 {id:1,t:'Car with driver',who:'Kandy Cabs and Tours',veh:'car',v:'Toyota Axio or similar',seats:3,bags:2,km:150,lang:['English','Sinhala'],p:45,r:4.9,n:212,pol:'free',later:1,child:1,sltda:1,tag:'Popular'},
 {id:2,t:'Van with driver',who:'Hill Country Walks',veh:'van',v:'Toyota KDH van',seats:8,bags:6,km:150,lang:['English','German','Sinhala'],p:55,r:4.8,n:96,pol:'free',later:1,child:1,sltda:1},
 {id:3,t:'Driver-guide with a car',who:'Ceylon Executive Transfers',veh:'car',v:'Toyota Prius or similar',seats:3,bags:2,km:200,lang:['English','French'],p:68,r:4.9,n:58,pol:'free',later:1,child:0,sltda:1,tag:'SLTDA guide'},
 {id:4,t:'Van with driver, extra luggage space',who:'Lanka Wild Safaris',veh:'van',v:'Nissan Caravan',seats:9,bags:8,km:150,lang:['English','Sinhala'],p:60,r:4.7,n:41,pol:'host',later:0,child:1,sltda:0},
 {id:5,t:'Mini-coach with driver',who:'Island Coach Co.',veh:'coach',v:'Toyota Coaster',seats:20,bags:15,km:150,lang:['English','Chinese'],p:120,r:4.8,n:23,pol:'free',later:1,child:1,sltda:1,tag:'Groups'},
 {id:6,t:'Small car with driver',who:'Arkam Sahdi Tours',veh:'car',v:'Suzuki Wagon R',seats:3,bags:1,km:120,lang:['English','Sinhala','Tamil'],p:38,r:4.6,n:77,pol:'nonref',later:0,child:0,sltda:0},
];
'''+R[L1:]
R=must(R,"· 2 adults, 3 bags · Sat 24 Oct${any","· 2 adults, 3 bags · Mon 26 Oct, 5 days${any")
R=must(R,'<a class="lc" href="transport-listing.html">','<a class="lc" href="transport-hire-listing.html">')
R=must(R,"<p class=\"facts\">${x.v} · ${x.bags} large ${x.bags===1?'bag':'bags'} · A/C</p>","<p class=\"facts\">${x.v} · ${x.bags} large ${x.bags===1?'bag':'bags'} · ${x.km} km a day</p>")
R=must(R,'<p class="pr"><b data-p0="${x.p}">${fmt0(x.p)}</b> <small>for the vehicle, this trip</small></p>',
 '<p class="pr"><b data-p0="${x.p}">${fmt0(x.p)}</b> <small>a day · <span data-p0="${x.p*'+str(DAYS)+'}">${fmt0(x.p*'+str(DAYS)+')}</span> for '+str(DAYS)+' days</small></p>')
R=must(R,"<h3>Meet your driver</h3><p>You see your driver's name, car and number plate on your booking, and their phone number 24 hours before pickup.</p>",
 "<h3>Your driver stays with you</h3><p>The same driver for the whole hire. Their meals and room are included, so you don’t need to book or pay for them.</p>")
R=must(R,"<h3>One price for the vehicle</h3><p>The price covers the whole vehicle and everyone in it, with the driver, fuel and tolls. Fees and any VAT are included.</p>",
 "<h3>A daily price</h3><p>Per day for the whole vehicle, with the driver, fuel up to the daily distance, tolls and parking. Fees and any VAT are included.</p>")
R=must(R,"<h3>Roads take longer</h3><p>Sri Lankan roads are slow. Airport to Kandy is about 3 h 30 min, more in Colombo traffic. Leave time before flights.</p>",
 "<h3>Plan around 150 km a day</h3><p>Roads are slow, so 150 km is a full day: Kandy to Sigiriya and back is about 190 km. Extra distance is charged per km.</p>")
R=must(R,"$('#r-h').textContent='Drivers for your trip';","$('#r-h').textContent='Vehicles with a driver';")
wr('transport-hire.html',R)
# ================= listing
H=rd('transport-listing.html')
H=re.sub(r'<title>.*?</title>','<title>Van with driver by the day, from Kandy | Ceylon Nooks</title>',H,count=1)
H=must(H,'<a href="transport.html">Bandaranaike Airport to Kandy</a>','<a href="transport-hire.html">Vehicle hire in Kandy</a>')
H=must(H,'<span aria-current="page">Private van with driver</span>','<span aria-current="page">Van with driver, by the day</span>')
H=must(H,'<p class="tkick">Taxi · one way</p><h1>Private van with driver</h1>','<p class="tkick">Vehicle hire · priced per day</p><h1>Van with driver, by the day</h1>')
H=cut(H,'<div class="facts">','<section class="blk" aria-labelledby="ov">',f'''<div class="facts">
        <div class="fact"><span class="ic">{SV("cal") if False else SVG("cal")}</span><span><b>From 1 to 14 days</b>Starts and ends in Kandy, or ends at the airport</span></div>
        <div class="fact"><span class="ic">{SVG("route")}</span><span><b>150 km a day included</b>Then USD 0.30 a km, settled with the partner at the end</span></div>
        <div class="fact"><span class="ic">{SVG("bed")}</span><span><b>Driver’s meals and room included</b>Nothing extra to book or pay for the driver</span></div>
      </div>

      ''')
H=cut(H,'<h2 id="ov">About this ride</h2>','</section>','''<h2 id="ov">About this hire</h2>
        <div class="more-txt" id="ovtxt">
          <p>A private, air-conditioned van and the same driver for every day of your trip. Tell them where you want to go each morning: the Cultural Triangle, tea country, the south coast. They know the roads, the quiet times at the sights and where to stop for lunch.</p>
          <p>Hill Country Walks has run tours and transfers from Kandy since 2016. Their drivers speak English, and some speak German. The price is for the whole van, so it stays the same for 1 or 8 passengers.</p>
        </div>
        <button class="tbtn" data-more="ovtxt">Read more</button>
      ''')
H=cut(H,'<h2 id="it-h">How it works</h2>','</section>',f'''<h2 id="it-h">How it works</h2>
        <div class="itin">
          <div class="stop"><span class="n">1</span><div><h3>Book and share a rough plan</h3><p>Where you’d like to go each day, if you know. Hill Country Walks confirms within 24 hours. If they can’t take it, your booking is released and you’re not charged.</p></div></div>
          <div class="stop"><span class="n">2</span><div><h3>See your driver on your booking</h3><p>Their name, the van and its number plate, as soon as they’re added. Message them on Ceylon Nooks any time.</p><div class="sm"><span>{SVG("user")}Driver’s phone number 24 hours before pickup</span></div></div></div>
          <div class="stop"><span class="n">3</span><div><h3>Day 1: pickup from your hotel</h3><p>At the time you choose. Each day, agree the start time and stops with your driver.</p><div class="sm"><span>{SVG("clock")}Mon 26 Oct, 8:00 AM</span></div></div></div>
          <div class="stop"><span class="n end">4</span><div><h3>Last day: drop-off where you like</h3><p>Back at the start, at the airport, or at your next hotel. Any distance over the daily allowance is added up and paid to the partner at the end.</p></div></div>
        </div>
      ''')
H=cut(H,'<div class="pick">','</section>',f'''<div class="pick">
          <div class="pbox"><h3>{SVG("pin")}Pickup</h3><p>Your hotel or any address in Kandy, on the first morning. Add it at checkout.</p></div>
          <div class="pbox"><h3>{SVG("flag")}Drop-off</h3><p>Back in Kandy, Bandaranaike Airport (CMB), or your next hotel anywhere in Sri Lanka. Choose at checkout.</p></div>
        </div>
      ''')
H=cut(H,'<div class="inc">','</section>',f'''<div class="inc">
          <div class="yes"><h3>Included, every day</h3><ul><li>{SVG("check")}Private van and the same driver</li><li>{SVG("check")}Fuel for up to 150 km a day</li><li>{SVG("check")}Expressway tolls and parking</li><li>{SVG("check")}The driver’s meals and room</li><li>{SVG("check")}Bottled water</li><li>{SVG("check")}All taxes</li></ul></div>
          <div class="no"><h3>Not included</h3><ul><li>{SVG("x")}Distance over 150 km a day, USD 0.30 a km</li><li>{SVG("x")}Your meals, rooms and entry tickets</li><li>{SVG("x")}Tips</li></ul></div>
        </div>
      ''')
H=cut(H,'<h2 id="fq-h">Questions</h2>','</section>',f'''<h2 id="fq-h">Questions</h2>
        <details open><summary>What counts towards 150 km a day?<svg class="i"><use href="#i-plus"/></svg></summary><p>All driving from pickup to the end of the hire, added up over the whole trip. Short days make up for long ones: 5 days include 750 km in total. Anything over is USD 0.30 a km, paid to the partner at the end.</p></details>
        <details><summary>Where does the driver sleep and eat?<svg class="i"><use href="#i-plus"/></svg></summary><p>That’s included and arranged by Hill Country Walks. Many hotels have rooms for drivers. You don’t need to book or pay anything for them.</p></details>
        <details><summary>Can the plan change during the trip?<svg class="i"><use href="#i-plus"/></svg></summary><p>Yes. Agree each day’s stops with your driver. To add days, ask Hill Country Walks in your messages.</p></details>
        <details><summary>Are child seats available?<svg class="i"><use href="#i-plus"/></svg></summary><p>Yes, free. Add the children’s ages at checkout.</p></details>
      ''')
H=cut(H,'<div class="revs">','<button class="btn" style="margin-top:24px" data-act="reviews">','''<div class="revs">
          <div class="rev"><div class="who"><span class="ini">SL</span><span><b>Sophie L.</b><small>United Kingdom · September 2026</small></span></div><p>Six days with Nuwan from Kandy to Ella and down to the coast. He knew when to get to Sigiriya before the crowds and found us the best rice and curry of the trip.</p></div>
          <div class="rev"><div class="who"><span class="ini">KT</span><span><b>Kenji T.</b><small>Japan · August 2026</small></span></div><p>Plenty of room for two children and all our bags. Careful driving on the hill roads.</p></div>
          <div class="rev"><div class="who"><span class="ini">MR</span><span><b>Marcus R.</b><small>Australia · August 2026</small></span></div><p>Good driver, but we went over the daily distance on the Yala day and paid extra at the end. Worth planning for.</p><div class="reply"><b>Hill Country Walks replied:</b> Thanks Marcus. We now show the distance for each day when you share your plan.</div></div>
          <div class="rev"><div class="who"><span class="ini">AN</span><span><b>Anna N.</b><small>Germany · July 2026</small></span></div><p>Lovely to have a driver who spoke German for a whole week. Felt like travelling with a friend.</p></div>
        </div>
        ''')
H=must(H,'<p class="price"><span data-p0="85">USD 85</span> <small>for the van, one way</small></p>','<p class="price"><span data-p0="55">USD 55</span> <small>a day, for the van and driver</small></p>')
H=must(H,'<span class="rp"><small>From</small><b>Bandaranaike Airport (CMB)</b><small>To</small><b>Kandy · your hotel</b></span><a href="transport.html" class="rchg">Change</a>',
 '<span class="rp"><small>Pick up from</small><b>Kandy · your hotel</b><small>Drop off</small><b>Choose at checkout</b></span><a href="transport-hire.html" class="rchg">Change</a>')
H=must(H,'<small>Date</small><span id="v-date">Choose a date</span>','<small>Dates</small><span id="v-date">Choose dates</span>')
H=must(H,'<small>Pickup time</small>','<small>Pickup, day 1</small>')
H=must(H,'aria-label="Choose a date"></div>','aria-label="Start date and days"></div>')
H=must(H,'<h2 id="rl-h">Other vehicles for this trip</h2>','<h2 id="rl-h">Other vehicles to hire from Kandy</h2>')
H=must(H,"RATE.adult=85;RATE.child=0;","RATE.adult="+str(RATE)+";RATE.child=0;")
H=must(H,"S.time='10:30';S.date='2026-10-24';S.adults=1;S.children=0;","S.time='08:00';S.date='2026-10-26';S.adults="+str(DAYS)+";S.children=0;")
H=must(H,"const PRESET={s1:'2026-10-24',","const PRESET={s1:'2026-10-26',")
H=must(H,"<span class=\"k\">Private van, one way</span>","<span class=\"k\">${S.adults} day${S.adults>1?'s':''} × ${fmt(RATE.adult)}</span>")
H=must(H,":'for the van'}</small>",":'a day'}</small>")
H=must(H,"<p class=\"gnote\" style=\"margin:0 0 10px\">Landing at the airport? Choose your landing time. Your driver tracks your flight.</p>","<p class=\"gnote\" style=\"margin:0 0 10px\">When your driver picks you up on the first day. After that, agree the times with them each day.</p>")
H=must(H,"location.href='transport-checkout.html#'+new URLSearchParams({d:S.date,t:S.time,","location.href='transport-hire-checkout.html#'+new URLSearchParams({days:S.adults,d:S.date,t:S.time,")
H=H.replace("<div><b>Private van with driver · Airport to Kandy</b><small>${askCtx()}</small></div>","<div><b>Van with driver, by the day</b><small>${askCtx()}</small></div>")
H=H.replace("<small>Private van with driver · ${askCtx()}</small>","<small>Van with driver, by the day · ${askCtx()}</small>")
H=must(H,"function askCtx(){const s=startAt();return s?`${fd(s,{weekday:'short',day:'numeric',month:'short'})}, ${tLabel(S.time)} · ${paxTxt()}`","function askCtx(){const s=startAt();return s?`${fd(s,{weekday:'short',day:'numeric',month:'short'})}, ${S.adults} days · ${paxTxt()}`")
H=must(H,"Back to the ride</button>","Back to the van</button>")
H=re.sub(r"\$\('#rel'\)\.innerHTML=\[\[.*?\]\]\n","$('#rel').innerHTML=[['Car with driver','Car · up to 3 people · 150 km a day',45],['Driver-guide with a car','SLTDA guide · up to 3 people',68],['Van with driver, extra luggage space','Van · up to 9 people · 8 bags',60],['Mini-coach with driver','Mini-coach · up to 20 people',120]]\n",H,count=1,flags=re.S)
H=must(H,"<p class=\"pr\"><b data-p0=\"${p}\">${fmt0(p)}</b> for the vehicle, this trip</p>","<p class=\"pr\"><b data-p0=\"${p}\">${fmt0(p)}</b> a day</p>")
# start date + number of days in one popover
H=must(H,"function closePops(){",'''/* hire: the date popover also sets the number of days (1 to 14) */
const _renderCal=renderCal;
renderCal=function(){_renderCal();const end=new Date(+startAt()+(S.adults-1)*DAY);
  if(S.date){const last=ymd(end);$$('#pop-date [data-day]').forEach(b=>{const k=b.dataset.day;if(k>S.date&&k<=last)b.classList.add('inr');if(k===last)b.classList.add('end')})}
  $('#pop-date').insertAdjacentHTML('beforeend',`<div class="gst days"><span><b>Days</b><small>${S.date?`${dLong(startAt())} to ${dLong(end)}`:'Choose a start date'}</small></span><span class="step"><button data-days="-1" ${S.adults<=1?'disabled':''} aria-label="Fewer days">−</button><output>${S.adults}</output><button data-days="1" ${S.adults>=14?'disabled':''} aria-label="More days">+</button></span></div>`)};
document.addEventListener('click',e=>{const b=e.target.closest('[data-days]');if(!b)return;S.adults=Math.min(14,Math.max(1,S.adults+ +b.dataset.days));renderCal();renderWidget()});
function closePops(){''')
H=must(H,"function renderAll(){renderWidget();renderHost();renderProto()}",'''function renderAll(){renderWidget();renderHost();renderProto()}
const _renderWidget=renderWidget;
renderWidget=function(){_renderWidget();const s=startAt();if(s)$('#v-date').textContent=`${fd(s,{weekday:'short',day:'numeric',month:'short'})} · ${S.adults} day${S.adults>1?'s':''}`};''')
H=H.replace('</style>','''.pop .gst.days{margin-top:12px;padding-top:12px;border-top:1px solid var(--cn-border)}
#pop-date .cal button.inr{background:var(--cn-primary-tint);color:var(--cn-ink)}
#pop-date .cal button.inr.end{box-shadow:inset 0 0 0 1.5px var(--cn-ink)}
</style>''',1)
assert 'one way' not in re.sub(r'<style>.*?</style>','',H,flags=re.S),'one way left'
wr('transport-hire-listing.html',H)
# ================= checkout
C=rd('transport-checkout.html')
C=re.sub(r'<title>.*?</title>','<title>Confirm and pay · Van with driver, by the day | Ceylon Nooks</title>',C,count=1)
C=must(C,'<a href="transport-listing.html" id="back" aria-label="Back to the vehicle">','<a href="transport-hire-listing.html" id="back" aria-label="Back to the vehicle">')
C=cut(C,'<div class="frm">\n          <div><label class="lbl" for="flt"','<div id="kids" hidden>','''<label class="lbl" for="hotel" style="margin-top:0">Pickup address in Kandy, day 1</label>
        <input type="text" id="hotel" autocomplete="street-address" placeholder="For example: The Radh Hotel, Kandy">
        <label class="cbx"><input type="checkbox" id="meet">I don’t know the address yet. I’ll tell the driver before the day</label>
        <label class="lbl" for="drop">Drop-off on the last day</label>
        <div class="dropopts" role="radiogroup" aria-label="Drop-off on the last day" id="drop">
          <label class="dopt"><input class="rad" type="radio" name="drop" value="same" checked><span><b>Back in Kandy</b><small>Where you were picked up</small></span></label>
          <label class="dopt"><input class="rad" type="radio" name="drop" value="cmb"><span><b>Bandaranaike Airport (CMB)</b><small>About 3 h 30 min from Kandy</small></span></label>
          <label class="dopt"><input class="rad" type="radio" name="drop" value="other"><span><b>Somewhere else</b><small>Your next hotel, anywhere in Sri Lanka</small></span></label>
        </div>
        <label class="lbl" for="plan">Your rough plan <small>(optional) · helps the partner choose the right driver</small></label>
        <textarea id="plan" rows="3" placeholder="For example: Day 1 Sigiriya and Dambulla, Day 2 Polonnaruwa, Day 3 to Ella"></textarea>
        ''')
C=must(C,'<textarea id="notes" rows="2" placeholder="A stop on the way, a surfboard, mobility needs"></textarea>','<textarea id="notes" rows="2" placeholder="Mobility needs, a surfboard, an early start on day 2"></textarea>')
C=must(C,'<p>Taxi · one way</p><h3>Private van with driver</h3>','<p>Vehicle hire · per day</p><h3>Van with driver, by the day</h3>')
C=must(C,'<div class="rte"><span><i></i>Bandaranaike Airport (CMB)</span><span><i></i>Kandy · your hotel</span></div>','<div class="rte"><span><i></i>Kandy · your hotel</span><span><i></i><span id="rte-end">Back in Kandy</span></span></div>')
C=must(C,"S.date=q.get('d')||'2026-10-24';S.time=q.get('t')||'10:30';","S.date=q.get('d')||'2026-10-26';S.time=q.get('t')||'08:00';")
C=must(C,"RATE.adult=85;RATE.child=0;","RATE.adult="+str(RATE)+";RATE.child=0;")
C=must(C,"S.adults=1;S.children=0;\n","S.adults=+(q.get('days')||"+str(DAYS)+");S.children=0;\nconst DROP={same:'Back in Kandy',cmb:'Bandaranaike Airport (CMB)',other:'Somewhere else, tell your driver'};const dropV=()=>($('input[name=drop]:checked')||{}).value||'same';\n")
C=must(C,"$('#kids').hidden=!T.children;$('#land').value=ft(new Date(`${S.date}T${S.time}:00+05:30`));\n","$('#kids').hidden=!T.children;\ndocument.addEventListener('change',e=>{if(e.target.name==='drop')render()});\n")
C=re.sub(r"\$\('#sum-2'\)\.innerHTML=`.*?`;\n","$('#sum-2').innerHTML=`Pickup: <b>${$('#meet').checked?'tell the driver before the day':$('#hotel').value||'—'}</b> · Drop-off: <b>${DROP[dropV()]}</b>${$('#kage').value?` · Child seats for ages ${$('#kage').value}`:''}${$('#plan').value?` · Plan: “${$('#plan').value.slice(0,50)}”`:''}`;$('#rte-end').textContent=DROP[dropV()].replace(', tell your driver','');\n",C,count=1,flags=re.S)
C=must(C,"$('#t-time').textContent=`${ft(s)} pickup · about 3 h 30 min`;","$('#t-time').textContent=`${ft(s)} pickup · ${S.adults} days, to ${dLong(new Date(+s+(S.adults-1)*DAY))}`;")
C=must(C,"<div class=\"ln\"><span>Private van, one way</span><span>${fmt(l.a)}</span></div>","<div class=\"ln\"><span>${S.adults} days × ${fmt(RATE.adult)}</span><span>${fmt(l.a)}</span></div><div class=\"ln note\"><span>Extra distance over 150 km a day: USD 0.30 a km, paid to the partner at the end</span></div>")
C=must(C,"bad.push(err('hotel','Add your drop-off address, or choose to tell the driver on the day.'));","bad.push(err('hotel','Add your pickup address, or choose to tell the driver before the day.'));")
C=must(C,"location.href='transport-confirmation.html#'+new URLSearchParams({ref,d:S.date,t:S.time,a:T.adults,c:T.children,bags:T.bags,flt:$('#flt').value.trim().toUpperCase(),","location.href='transport-hire-confirmation.html#'+new URLSearchParams({ref,days:S.adults,drop:dropV(),d:S.date,t:S.time,a:T.adults,c:T.children,bags:T.bags,")
assert 'flt' not in C.split('<script>')[-1] or "$('#flt')" not in C, 'flight left'
C=C.replace('</style>','''.dropopts{display:grid;gap:8px}
.dopt{display:flex;align-items:center;gap:12px;padding:12px 14px;border:1px solid var(--cn-input);border-radius:12px;cursor:pointer}
.dopt:has(input:checked){border-color:var(--cn-ink);box-shadow:0 0 0 1px var(--cn-ink)}
.dopt span{display:grid}.dopt b{font-size:14.5px;font-weight:600;color:var(--cn-ink)}.dopt small{font-size:13px;color:var(--cn-muted)}
.ln.note{display:block}.ln.note span{display:block;white-space:normal;font-size:12.5px;line-height:1.45;color:var(--cn-muted)}
</style>''',1)
wr('transport-hire-checkout.html',C)
# ================= confirmation
F=rd('transport-confirmation.html')
F=re.sub(r'<title>.*?</title>','<title>Booking confirmed · Van with driver, by the day | Ceylon Nooks</title>',F,count=1)
F=must(F,'<h2 id="t-h">Your ride</h2>','<h2 id="t-h">Your vehicle hire</h2>')
F=must(F,'<p class="k">Taxi · one way</p>\n            <h3>Private van with driver</h3>','<p class="k">Vehicle hire · per day</p>\n            <h3>Van with driver, by the day</h3>')
F=must(F,"S.date=q.get('d')||'2026-10-24';S.time=q.get('t')||'10:30';","S.date=q.get('d')||'2026-10-26';S.time=q.get('t')||'08:00';")
F=must(F,"RATE.adult=85;RATE.child=0;","RATE.adult="+str(RATE)+";RATE.child=0;")
F=must(F,"S.adults=1;S.children=0;\n","S.adults=+(q.get('days')||"+str(DAYS)+");S.children=0;\nconst DROP={same:'Back in Kandy',cmb:'Bandaranaike Airport (CMB)',other:'Your next hotel, tell your driver'}[q.get('drop')||'cmb'];\n")
F=must(F,"const flt=q.get('flt')||'UL 504';\n","const endAt=()=>new Date(+startAt()+(S.adults-1)*DAY);\n")
F=re.sub(r"\$\('#t-dl'\)\.innerHTML=`.*?`;\n","$('#t-dl').innerHTML=`<dt>Dates</dt><dd>${dLong(s)} to ${dYear(endAt())} · ${S.adults} days</dd><dt>Pickup</dt><dd>${ft(s)} on day 1, from your hotel in Kandy</dd><dt>Drop-off</dt><dd>${DROP}, on the last day</dd><dt>Passengers</dt><dd>${paxTxt()}</dd><dt>Partner</dt><dd>Hill Country Walks</dd>`;\n",F,count=1,flags=re.S)
F=re.sub(r"\{c:'',ic:'pin',w:`\$\{dLong\(s\)\}, \$\{ft\(s\)\}`,b:'Meet your driver at arrivals'.*?\}\n",
 "{c:'',ic:'pin',w:`${dLong(s)}, ${ft(s)}`,b:'Day 1: pickup from your hotel',p:'Agree each day’s start time and stops with your driver.'},\n    {c:'',ic:'flag',w:dLong(endAt()),b:'Last day: drop-off',p:`${DROP}. Any distance over 150 km a day is paid to the partner at the end, at USD 0.30 a km.`}\n",F,count=1,flags=re.S)
F=re.sub(r"\$\('#rc'\)\.innerHTML=`<div class=\"ln\"><span>Private van, one way</span>","$('#rc').innerHTML=`<div class=\"ln\"><span>${S.adults} days × ${fmt(RATE.adult)}</span>",F,count=1)
F=must(F,"const t='Private van to Kandy, Ceylon Nooks',det=`Booking ${ref}. Driver meets you at arrivals, Bandaranaike Airport. Partner: Hill Country Walks.`;","const t='Van with driver, Ceylon Nooks',det=`Booking ${ref}. ${S.adults} days from Kandy. Partner: Hill Country Walks.`;")
F=must(F,"const s=startAt(),e=new Date(+s+4*HOUR)","const s=startAt(),e=new Date(+endAt()+10*HOUR)")
F=must(F,"DTEND:${z(new Date(+s+4*HOUR))}\\r\\nSUMMARY:Private van to Kandy, Ceylon Nooks\\r\\nLOCATION:Bandaranaike International Airport","DTEND:${z(new Date(+endAt()+10*HOUR))}\\r\\nSUMMARY:Van with driver, Ceylon Nooks\\r\\nLOCATION:Kandy")
body=F.split('<script>')[-1]
assert 'flt' not in body,'flt left in confirmation'
wr('transport-hire-confirmation.html',F)
print('ok')
