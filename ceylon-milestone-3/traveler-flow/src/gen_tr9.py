# Transport flow, step 9 (21 Dec): self-drive rental, from Akila's My Transport brief (traveller page fixes).
# Made from the generated pages (gen_tr1, gen_tr3, gen_tr6); run those first.
# - Search: a third option, Self-drive, next to Taxi and Vehicle hire with driver (all search frames).
# - Self-drive listing: "From USD 38 a day, fees included" (fix 1); pick-up and return time, place, extras and a
#   driver age check in the booking box (fix 2); self-drive handover (7); the Sri Lankan temporary licence without
#   a fee (8); "Replies in" response time (9); one rating figure (10); copy fixes (12, 14 "before pick-up").
# - Review sub-ratings by type: self-drive uses Vehicle condition, Cleanliness, Pick-up experience, Value for money,
#   Ease of booking; transfers and car with driver use Professionalism, Safety, Punctuality, Vehicle comfort, Communication.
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
DAYS,RATE=5,38

# ================= search: third option on every transport search
OLD_HIRE=f'<button type="button" role="radio" aria-checked="%s">{SVG("cal")}Vehicle hire with driver <small>by the day</small></button></div>'
SELF=lambda on:f'<button type="button" role="radio" aria-checked="{on}">{SVG("key")}Self-drive <small>you drive</small></button></div>'
def add_self(h,on='false'):
    for v in ('true','false'):
        a=OLD_HIRE%v
        if a in h:h=h.replace(a,a[:-len('</div>')]+SELF(on)[:-len('</div>')]+'</div>')
    return h
for n in ('home-transport-taxi.html','home-transport-hire.html','transport.html','transport-hire.html'):
    h=rd(n)
    if 'Self-drive <small>you drive</small>' not in h:h=add_self(h)
    wr(n,h)
# key icon for the self-drive option, if the sprite lacks it
def key_icon(h):
    if 'id="i-key"' in h:return h
    return h.replace('<body>','<body>\n<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="i-key" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M14 9l3 3"/></symbol></svg>',1)
for n in ('home-transport-taxi.html','home-transport-hire.html','transport.html','transport-hire.html'):
    wr(n,key_icon(rd(n)))
# homepage with Self-drive picked
H=rd('home-transport-hire.html')
a=H.index('<form class="search tsearch home"');b=H.index('</form>',a)+7
def sf(lbl,val):return f'<div class="sf sf-pop"><label>{lbl}</label><button type="button" class="sfbtn"><span>{val}</span></button></div>'
form=H[a:b]
form=form.replace('aria-checked="true">','aria-checked="false">').replace(f'{SVG("key")}Self-drive','__SD__')
form=form.replace('aria-checked="false">__SD__',f'aria-checked="true">{SVG("key")}Self-drive')
fa=form.index('<div class="sfields');fb=form.index('<button class="btn primary sgo"')
cols='minmax(0,1.5fr) minmax(0,1.1fr) minmax(0,1.1fr) minmax(0,.8fr) auto'
form=form[:fa]+f'<div class="sfields tfields" style="grid-template-columns:{cols}">'+sf('Pick up at','Colombo airport (CMB)')+sf('Pick-up','Sat 24 Oct · 10:00 AM')+sf('Return','Thu 29 Oct · 10:00 AM')+sf('Driver’s age','30')+form[fb:]
H=H[:a]+form+H[b:]
H=must(H,'<a href="transport.html">5 days with a driver</a>','<a href="transport.html">Self-drive from the airport</a>')
wr('home-transport-self.html',key_icon(H))

# ================= review sub-ratings by type (transfers and car with driver)
OLD_RC='<div class="rcats"><div class="rcat"><b>4.9</b>Driving</div><div class="rcat"><b>4.9</b>On time</div><div class="rcat"><b>4.8</b>Vehicle</div><div class="rcat"><b>4.8</b>Communication</div><div class="rcat"><b>4.7</b>Value for money</div><div class="rcat"><b>4.9</b>Help with bags</div></div>'
NEW_RC='<div class="rcats"><div class="rcat"><b>4.9</b>Professionalism</div><div class="rcat"><b>4.9</b>Safety</div><div class="rcat"><b>4.8</b>Punctuality</div><div class="rcat"><b>4.8</b>Vehicle comfort</div><div class="rcat"><b>4.8</b>Communication</div></div>'
for n in ('transport-listing.html','transport-hire-listing.html'):
    h=rd(n)
    if OLD_RC in h:h=must(h,OLD_RC,NEW_RC)
    wr(n,h)

# ================= self-drive listing
H=rd('transport-hire-listing.html')
H=re.sub(r'<title>.*?</title>','<title>Toyota Aqua hybrid, automatic: self-drive from Colombo airport | Ceylon Nooks</title>',H,count=1)
H=must(H,'<a href="transport-hire.html">Vehicle hire in Kandy</a>','<a href="transport.html">Self-drive from Colombo airport</a>')
H=must(H,'<span aria-current="page">Van with driver, by the day</span>','<span aria-current="page">Toyota Aqua hybrid, automatic</span>')
H=must(H,'<p class="tkick">Vehicle hire · priced per day</p><h1>Van with driver, by the day</h1>','<p class="tkick">Self-drive rental · priced per day</p><h1>Toyota Aqua hybrid, automatic</h1>')
H=must(H,'<span class="rate"><svg class="i"><use href="#i-star"/></svg>4.8</span><a href="#reviews">96 reviews</a>','<span class="rate"><svg class="i"><use href="#i-star"/></svg>4.9</span><a href="#reviews">18 reviews</a>')
H=must(H,'<span><svg class="i"><use href="#i-pin"/></svg>Based in Kandy, drives island-wide</span>','<span><svg class="i"><use href="#i-pin"/></svg>Pick-up at Colombo airport or Negombo</span>')
H=must(H,'<a href="host-profile.html">Run by Hill Country Walks</a>','<a href="host-profile.html">Run by Arkam Sahdi Tours</a>')
H=cut(H,'<div class="chips">','<div class="facts">',f'''<div class="chips">
        <span class="chip tip" tabindex="0" data-tip="You drive. No driver comes with the car."><svg class="i"><use href="#i-key"/></svg>You drive</span>
        <span class="chip"><svg class="i"><use href="#i-users"/></svg>5 seats</span>
        <span class="chip"><svg class="i"><use href="#i-bag"/></svg>2 large bags</span>
        <span class="chip"><svg class="i"><use href="#i-car"/></svg>Automatic · hybrid · A/C</span>
        <span class="chip"><svg class="i"><use href="#i-route"/></svg>Unlimited km</span>
      </div>
      ''')
H=cut(H,'<div class="facts">','<section class="blk" aria-labelledby="ov">',f'''<div class="facts">
        <div class="fact"><span class="ic">{SVG("cal")}</span><span><b>2 to 30 days</b>A day is 24 hours from pick-up</span></div>
        <div class="fact"><span class="ic">{SVG("route")}</span><span><b>Unlimited km, full to full</b>Collect it full and bring it back full</span></div>
        <div class="fact"><span class="ic">{SVG("shield")}</span><span><b>USD 200 deposit</b>Card block or cash at pick-up, back when you return the car</span></div>
      </div>

      ''')
H=cut(H,'<h2 id="ov">About this hire</h2>','</section>','''<h2 id="ov">About this car</h2>
        <div class="more-txt" id="ovtxt">
          <p>A 2021 Toyota Aqua hybrid with an automatic gearbox, kept in top condition. Easy to park in Colombo and Kandy, and it uses very little fuel on long drives into the hills.</p>
          <p>Arkam Sahdi Tours hands it over at Colombo airport arrivals or at their Negombo office, cleaned and with a full tank. Bluetooth audio, a reversing camera and two USB chargers.</p>
        </div>
        <button class="tbtn" data-more="ovtxt">Read more</button>
      ''')
H=cut(H,'<h2 id="hl-h">The vehicle</h2>','</section>',f'''<h2 id="hl-h">The car</h2>
        <ul class="hl">
          <li>{SVG("check")}Toyota Aqua, 2021, silver, or the same model</li>
          <li>{SVG("check")}Automatic, hybrid petrol</li>
          <li>{SVG("check")}5 seats, room for 2 large bags and 2 small bags</li>
          <li>{SVG("check")}Air conditioning, Bluetooth, reversing camera</li>
          <li>{SVG("check")}Child seat USD 5 a day, add it below</li>
          <li>{SVG("check")}Basic insurance and roadside help, 24 hours</li>
        </ul>
      ''')
H=cut(H,'<h2 id="it-h">How it works</h2>','</section>',f'''<h2 id="it-h">How it works</h2>
        <div class="itin">
          <div class="stop"><span class="n">1</span><div><h3>Book, and Arkam Sahdi Tours confirms</h3><p>Within 24 hours. If they can’t take it, your booking is released and you’re not charged.</p></div></div>
          <div class="stop"><span class="n">2</span><div><h3>Bring your documents</h3><p>Your full driving licence from home, your passport, and the Sri Lankan temporary driving licence. You get it at the Automobile Association counter in Colombo airport arrivals, or Arkam Sahdi Tours can help you get it.</p></div></div>
          <div class="stop"><span class="n">3</span><div><h3>Collect the car</h3><p>Meet Arkam Sahdi Tours at the place and time you chose. Walk round the car together and take photos of any marks, show your documents and leave the deposit. Then drive away.</p><div class="sm"><span>{SVG("clock")}Sat 24 Oct, 10:00 AM · Colombo airport arrivals</span></div></div></div>
          <div class="stop"><span class="n end">4</span><div><h3>Bring it back</h3><p>By the same time on your last day, with a full tank. You check the car together again and the deposit is released.</p></div></div>
        </div>
      ''')
H=must(H,'<h2 id="pk-h">Pickup and drop-off</h2>','<h2 id="pk-h">Pick-up and return</h2>')
H=cut(H,'<div class="pick">','</section>',f'''<div class="pick">
          <div class="pbox"><h3>{SVG("pin")}Colombo airport arrivals</h3><p>Bandaranaike International Airport (CMB), at the Arrival Lounge exit. 6 AM to 10 PM; later for USD 15.</p></div>
          <div class="pbox"><h3>{SVG("flag")}Arkam Sahdi Tours office, Negombo</h3><p>42 Lewis Place, Negombo, 20 minutes from the airport. 8 AM to 6 PM.</p></div>
        </div>
        <p class="gnote" style="margin-top:12px">Return it to either place.</p>
      ''')
H=cut(H,'<div class="inc">','</section>',f'''<div class="inc">
          <div class="yes"><h3>Included</h3><ul><li>{SVG("check")}Unlimited km</li><li>{SVG("check")}Basic insurance (third party)</li><li>{SVG("check")}Roadside help, 24 hours</li><li>{SVG("check")}Phone holder</li><li>{SVG("check")}All taxes</li></ul></div>
          <div class="no"><h3>Not included</h3><ul><li>{SVG("x")}Fuel</li><li>{SVG("x")}Damage up to USD 300, paid from the deposit</li><li>{SVG("x")}Expressway tolls and parking</li><li>{SVG("x")}Traffic fines</li></ul></div>
        </div>
        <div class="drv"><h3>{SVG("user")}Who can drive</h3><ul><li>23 or older, with a full licence held for at least 2 years</li><li>Your home licence must cover cars</li><li>The Sri Lankan temporary driving licence, from the airport counter</li></ul></div>
      ''')
H=must(H,'<div class="rsum">\n          <div><div class="rbig">4.8 <small>out of 5</small>','<div class="rsum">\n          <div><div class="rbig">4.9 <small>out of 5</small>')
H=H.replace('96 verified reviews','18 verified reviews').replace('Show all 96 reviews','Show all 18 reviews')
H=must(H,NEW_RC,'<div class="rcats"><div class="rcat"><b>4.9</b>Vehicle condition</div><div class="rcat"><b>5.0</b>Cleanliness</div><div class="rcat"><b>4.9</b>Pick-up experience</div><div class="rcat"><b>4.8</b>Value for money</div><div class="rcat"><b>4.9</b>Ease of booking</div></div>')
H=cut(H,'<div class="revs">','<button class="btn" style="margin-top:24px" data-act="reviews">','''<div class="revs">
          <div class="rev"><div class="who"><span class="ini">LB</span><span><b>Lena B.</b><small>Germany · October 2026</small></span></div><p>Waiting for us at arrivals with a sign. Ten minutes to check the car and we were on our way to Sigiriya. Spotless, and almost no fuel used all week.</p></div>
          <div class="rev"><div class="who"><span class="ini">DP</span><span><b>Daniel P.</b><small>United Kingdom · September 2026</small></span></div><p>They helped us get the temporary licence at the airport counter, which saved a lot of time. Deposit back the moment we returned the car.</p></div>
          <div class="rev"><div class="who"><span class="ini">AS</span><span><b>Aisha S.</b><small>United Arab Emirates · September 2026</small></span></div><p>Easy to drive and park. The reversing camera helped on the narrow hill roads.</p><div class="reply"><b>Arkam Sahdi Tours replied:</b> Thank you Aisha, safe travels.</div></div>
          <div class="rev"><div class="who"><span class="ini">TM</span><span><b>Tom M.</b><small>Netherlands · August 2026</small></span></div><p>Booking was simple and the price was exactly what we paid. Would hire again.</p></div>
        </div>
        ''')
H=cut(H,'<h2 id="fq-h">Questions</h2>','</section>',f'''<h2 id="fq-h">Questions</h2>
        <details open><summary>What do I need to drive in Sri Lanka?<svg class="i"><use href="#i-plus"/></svg></summary><p>Your full licence from home, your passport and the Sri Lankan temporary driving licence. You get the temporary licence at the Automobile Association counter in Colombo airport arrivals. Bring a passport photo.</p></details>
        <details><summary>How does the deposit work?<svg class="i"><use href="#i-plus"/></svg></summary><p>USD 200, held on your card or paid in cash at pick-up. It comes back when you return the car as you collected it. Damage up to USD 300 is paid from it.</p></details>
        <details><summary>Can someone else drive?<svg class="i"><use href="#i-plus"/></svg></summary><p>Yes. Add an extra driver for USD 10. They need the same documents and must be 23 or older.</p></details>
        <details><summary>Can I take it anywhere in Sri Lanka?<svg class="i"><use href="#i-plus"/></svg></summary><p>Yes, with unlimited km. Off-road tracks, such as inside national parks, aren’t allowed.</p></details>
      ''')
# booking box
H=must(H,'<p class="price"><span data-p0="55">USD 55</span> <small>a day, for the van and driver</small></p>','<p class="price"><small>From</small> <span data-p0="41">USD 41.00</span> <small>a day, fees included</small></p>')
H=must(H,'<span class="rp"><small>Pick up from</small><b>Kandy · your hotel</b><small>Drop off</small><b>Choose at checkout</b></span><a href="transport-hire.html" class="rchg">Change</a>',
 '<span class="rp"><small>Pick up at</small><b>Colombo airport arrivals</b><small>Return to</small><b>Colombo airport arrivals</b></span><a href="#" class="rchg">Change</a>')
H=must(H,'<small>Dates</small><span id="v-date">Choose dates</span>','<small>Pick-up and return</small><span id="v-date">Choose dates</span>')
H=must(H,'<small>Passengers</small><span id="v-gst">','<small>Passengers</small><span id="v-gst">')
H=must(H,'<small>Pickup, day 1</small>','<small>Pick-up time</small>')
H=must(H,'<div class="bill" id="bill"></div>','''<div class="sdx">
        <p class="sdret" id="sdret">Return by the same time on your last day.</p>
        <h4>Extras</h4>
        <label class="sdo"><input type="checkbox"><span><b>Child seat</b><small>USD 5 a day</small></span></label>
        <label class="sdo"><input type="checkbox"><span><b>Extra driver</b><small>USD 10 for the rental</small></span></label>
        <label class="sdo"><input type="checkbox"><span><b>Pick-up after 10 PM</b><small>USD 15</small></span></label>
        <label class="sdo age"><input type="checkbox" checked><span><b>Every driver is 23 or older</b><small>With a full licence held for at least 2 years</small></span></label>
      </div>
      <div class="bill" id="bill"></div>''')
H=must(H,"RATE.adult=55;RATE.child=0;","RATE.adult="+str(RATE)+";RATE.child=0;")
H=must(H,"S.time='08:00';S.date='2026-10-26';S.adults=5;","S.time='10:00';S.date='2026-10-24';S.adults="+str(DAYS)+";")
H=must(H,"const PRESET={s1:'2026-10-26',","const PRESET={s1:'2026-10-24',")
H=must(H,"<p class=\"gnote\" style=\"margin:0 0 10px\">When your driver picks you up on the first day. After that, agree the times with them each day.</p>","<p class=\"gnote\" style=\"margin:0 0 10px\">When you collect the car. Return it by the same time on your last day.</p>")
H=H.replace("Van with driver, by the day","Toyota Aqua hybrid, automatic")
H=H.replace("Back to the van</button>","Back to the car</button>")
H=must(H,"Object.assign(L,{host:'Hill Country Walks',hostShort:'Hill Country Walks',policy:'flexible',","Object.assign(L,{host:'Arkam Sahdi Tours',hostShort:'Arkam Sahdi Tours',policy:'moderate',vat:false,")
H=H.replace('<span class="av">HC<','<span class="av">AS<')
H=must(H,'<p class="hs">Transport partner in Kandy · On Ceylon Nooks since 2019 · 6 vehicles, 5 drivers</p>','<p class="hs">Transport partner in Negombo · On Ceylon Nooks since 2021 · 5 vehicles</p>')
H=must(H,"<span><b>4.9</b> rating</span><span><b>412</b> reviews across all listings</span><span><b>Replies in about 1 hour</b></span>","<span><b>4.8</b> across all listings</span><span><b>212</b> reviews</span><span>Response time <b>about 10 min</b></span>")
H=must(H,'<p class="note">Your driver’s name, van and number plate appear on your booking once Hill Country Walks adds them. To protect your payment, always pay and message through Ceylon Nooks.</p>','<p class="note">Arkam Sahdi Tours’ phone number appears on your booking 24 hours before pick-up. To protect your payment, always pay and message through Ceylon Nooks.</p>')
H=H.replace('Hill Country Walks','Arkam Sahdi Tours')
H=re.sub(r"\$\('#rel'\)\.innerHTML=\[\[.*?\]\]\n","$('#rel').innerHTML=[['Toyota Prius hybrid, automatic','Car · 5 seats · unlimited km',42],['Suzuki Wagon R, automatic','Small car · 4 seats',28],['Honda Dio scooter','Scooter · 110 cc · 2 helmets',12],['Toyota KDH van, manual','Van · 9 seats · 6 bags',65]]\n",H,count=1,flags=re.S)
H=H.replace("location.href='transport-hire-checkout.html#'","location.href='transport-self-drive.html#'")
H=H.replace('before the experience starts','before pick-up')
H=H.replace('</style>','''.sdx{margin-top:4px}.sdret{font-size:13px;color:var(--cn-muted);margin:0 0 12px}
.sdx h4{font:600 14px var(--text);color:var(--cn-ink);margin:0 0 8px}
.sdo{display:grid;grid-template-columns:20px 1fr;gap:10px;align-items:start;padding:10px 12px;border:1px solid var(--cn-border);border-radius:12px;margin-bottom:8px;cursor:pointer}
.sdo input{width:18px;height:18px;margin:2px 0 0;accent-color:var(--cn-ink)}.sdo b{display:block;font-size:14px;color:var(--cn-ink);font-weight:600}.sdo small{font-size:12.5px;color:var(--cn-muted)}
.sdo.age{background:var(--cn-page);margin-top:12px;margin-bottom:14px}
.drv{margin-top:16px;border:1px solid var(--cn-border);border-radius:16px;padding:16px 18px}.drv h3{display:flex;align-items:center;gap:8px;font-size:16px;margin:0 0 8px}.drv ul{margin:0;padding-left:20px;font-size:14.5px;line-height:1.6;color:var(--cn-body)}
</style>''',1)
assert 'Hill Country' not in H and 'Kandy · your hotel' not in H
wr('transport-self-drive.html',key_icon(H))
print('ok')
