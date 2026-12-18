# Transport flow, step 4 (17 Dec): checkout and confirmation for a transport booking.
# Built from the approved Milestone 2 checkout.html and confirmation.html; booking.js is unchanged.
import os,re,sys
P=sys.argv[1]
def must(s,a,b,c=1):
    assert s.count(a)==c,(s.count(a),a[:100]);return s.replace(a,b)
def rx(s,pat,rep):
    n=len(re.findall(pat,s,flags=re.S));assert n==1,(n,pat[:80]);return re.sub(pat,lambda m:rep,s,flags=re.S)
DARK='html[data-theme=dark]{--cn-page:#0E0E10;--cn-paper:#1F1F24;--dk-paper:#1F1F24;--cn-border:#3A3A41;--dk-border:#3A3A41;--cn-input:#62626B;--dk-input:#62626B;--dk-field:#111114;--dk-glass:rgba(31,31,36,.9)}'
VPH='''.vph{display:grid;place-items:center;background:var(--dk-soft,#F4F4F5);border:1px solid var(--cn-border);color:var(--cn-muted);flex:none}
.vph .i{width:30px;height:30px;stroke-width:1.4}
'''
# shared transport state: price is for the vehicle, passengers and bags kept apart
SETUP='''/* transport (17 Dec): the price is for the whole vehicle, so the booking rules get one unit at the vehicle price;
   passengers and bags travel in T. Fees, VAT, the policy and pay later work as for experiences. */
RATE.adult=85;RATE.child=0;
Object.assign(L,{host:'Hill Country Walks',hostShort:'Hill Country Walks'});
const T={adults:+(q.get('a')||2),children:+(q.get('c')||0),bags:+(q.get('bags')||3),small:+(q.get('sb')||2)};
const paxTxt=()=>[`${T.adults} adult${T.adults>1?'s':''}`,T.children&&`${T.children} child${T.children>1?'ren':''}`].filter(Boolean).join(', ')+` · ${T.bags} large bag${T.bags===1?'':'s'}`;
S.adults=1;S.children=0;
'''
# ================= checkout
C=open(os.path.join(P,'checkout.html')).read()
C=re.sub(r'<title>.*?</title>','<title>Confirm and pay · Private van with driver | Ceylon Nooks</title>',C,count=1)
C=must(C,'<a href="listing.html" id="back" aria-label="Back to the tour">','<a href="transport-listing.html" id="back" aria-label="Back to the vehicle">')
s0=C.index('<section class="stp" id="st-2"');s1=C.index('<!-- 3. when to pay -->')
C=C[:s0]+'''<section class="stp" id="st-2" aria-labelledby="h2">
      <div class="stp-h"><span class="n">2</span><h2 id="h2">Trip details</h2><button type="button" class="ed" data-edit-step="2">Edit</button></div>
      <p class="stp-sum" id="sum-2"></p>
      <div class="stp-b">
        <div class="frm">
          <div><label class="lbl" for="flt" style="margin-top:0">Flight number <small>(optional)</small></label><input type="text" id="flt" autocomplete="off" placeholder="For example: UL 504"></div>
          <div><label class="lbl" for="land" style="margin-top:0">Landing time</label><input type="text" id="land" value="10:30 AM" readonly aria-describedby="land-h"></div>
        </div>
        <p class="fhint" id="land-h">Your driver tracks your flight and waits up to 60 minutes after it lands, free. Landing at a different time? <a href="transport-listing.html">Change the pickup time</a>.</p>
        <label class="lbl" for="hotel">Drop-off address in Kandy</label>
        <input type="text" id="hotel" autocomplete="street-address" placeholder="For example: The Radh Hotel, Kandy">
        <label class="cbx"><input type="checkbox" id="meet">I don’t know the address yet. I’ll tell the driver on the day</label>
        <div id="kids" hidden><label class="lbl" for="kage">Children’s ages <small>· for the right child seats, free</small></label><input type="text" id="kage" autocomplete="off" placeholder="For example: 2 and 6"></div>
        <label class="lbl" for="notes">Anything Hill Country Walks should know? <small>(optional)</small></label>
        <textarea id="notes" rows="2" placeholder="A stop on the way, a surfboard, mobility needs"></textarea>
        <p class="reassure"><svg class="i"><use href="#i-user"/></svg><span>Your driver’s name, van and number plate appear on your booking once Hill Country Walks adds them, and their phone number 24 hours before pickup.</span></p>
        <button type="button" class="btn primary next" data-next="2">Continue</button>
      </div>
    </section>

    '''+C[s1:]
C=rx(C,r'<div class="sum-top"><img id="s-img" alt=""><div><p>Private tour in Kandy</p>.*?</div></div>',
 '<div class="sum-top"><span class="vph" id="s-img" style="width:96px;height:72px;border-radius:12px"><svg class="i"><use href="#i-car"/></svg></span><div><p>Taxi · one way</p><h3>Private van with driver</h3><p class="r"><svg class="i"><use href="#i-star"/></svg>4.8 <span style="color:var(--cn-muted)">(96) · Hill Country Walks</span></p></div></div>\n    <div class="rte"><span><i></i>Bandaranaike Airport (CMB)</span><span><i></i>Kandy · your hotel</span></div>')
C=must(C,"S.date=q.get('d')||'2026-10-28';S.time=q.get('t')||'08:00';S.adults=+(q.get('a')||2);S.children=+(q.get('c')||0);\nL.policy=q.get('p')||'moderate';",
 "S.date=q.get('d')||'2026-10-24';S.time=q.get('t')||'10:30';\nL.policy=q.get('p')||'flexible';")
C=must(C,"if(q.get('cur')&&CUR[q.get('cur')])setCur(q.get('cur'));\nconst WALLET","if(q.get('cur')&&CUR[q.get('cur')])setCur(q.get('cur'));\n"+SETUP+"const WALLET")
C=must(C,"$('#s-img').src=pic('kandy-temple.jpg');\n","$('#kids').hidden=!T.children;$('#land').value=ft(new Date(`${S.date}T${S.time}:00+05:30`));\n")
C=must(C,"function gstTxt(){return [`${S.adults} adult${S.adults>1?'s':''}`,S.children&&`${S.children} child${S.children>1?'ren':''}`].filter(Boolean).join(', ')}","function gstTxt(){return paxTxt()}")
C=must(C,"$('#sum-2').innerHTML=`<b>${$('#meet').checked?'Meet at the Queen’s Hotel entrance':$('#hotel').value||'—'}</b>${$('#notes').value?` · “${$('#notes').value.slice(0,60)}”`:''}`;",
 "$('#sum-2').innerHTML=`${$('#flt').value.trim()?`Flight <b>${$('#flt').value.trim().toUpperCase()}</b> · `:''}Drop-off: <b>${$('#meet').checked?'tell the driver on the day':$('#hotel').value||'—'}</b>${$('#kage').value?` · Child seats for ages ${$('#kage').value}`:''}${$('#notes').value?` · “${$('#notes').value.slice(0,60)}”`:''}`;")
C=must(C,"const pol=L.policy==='custom'?'Aravinda’s cancellation policy'","const pol=L.policy==='custom'?`${L.hostShort}’s cancellation policy`")
C=must(C,"$('#t-time').textContent=`${ft(s)} · about 6 to 8 hours`;","$('#t-time').textContent=`${ft(s)} pickup · about 3 h 30 min`;")
C=must(C,"$('#s-lines').innerHTML=`<div class=\"ln\"><span>${S.adults} adult${S.adults>1?'s':''} × ${fmt(RATE.adult)}</span><span>${fmt(l.a)}</span></div>`+\n    (S.children?`<div class=\"ln\"><span>${S.children} child${S.children>1?'ren':''} × ${fmt(RATE.child)}</span><span>${fmt(l.c)}</span></div>`:'')+",
 "$('#s-lines').innerHTML=`<div class=\"ln\"><span>Private van, one way</span><span>${fmt(l.a)}</span></div>`+")
C=must(C,"if(n===2&&!$('#meet').checked&&!$('#hotel').value.trim())bad.push(err('hotel','Add your hotel or address so your guide can find you, or choose to meet at the Queen’s Hotel.'));",
 "if(n===2&&!$('#meet').checked&&!$('#hotel').value.trim())bad.push(err('hotel','Add your drop-off address, or choose to tell the driver on the day.'));")
C=must(C,"location.href='confirmation.html#'+new URLSearchParams({ref,d:S.date,t:S.time,a:S.adults,c:S.children,","location.href='transport-confirmation.html#'+new URLSearchParams({ref,d:S.date,t:S.time,a:T.adults,c:T.children,bags:T.bags,flt:$('#flt').value.trim().toUpperCase(),")
C=must(C,"$('#meet').onchange=e=>{$('#hotel').disabled=e.target.checked;","$('#meet').onchange=e=>{$('#hotel').disabled=e.target.checked;")
C=C.replace("ask:'Opens a chat with Aravinda'","ask:'Opens a chat with Hill Country Walks'")
assert 'Aravinda' not in re.sub(r'<style>.*?</style>','',C,flags=re.S).split('<script>')[0], 'Aravinda left in markup'
CK_CSS='''
/* ===== Transport checkout (17 Dec) ===== */
'''+VPH+'''.rte{display:grid;gap:6px;margin:-2px 0 14px;padding:12px 14px;border:1px solid var(--cn-border);border-radius:12px;font-size:14px;color:var(--cn-ink);position:relative}
.rte span{display:flex;align-items:center;gap:10px}.rte i{width:8px;height:8px;border-radius:50%;border:2px solid var(--cn-ink);flex:none}.rte span+span i{background:var(--cn-ink)}
.fhint{font-size:13px;color:var(--cn-muted);margin:8px 0 0}.fhint a{color:var(--cn-primary-text);font-weight:600}
#land[readonly]{color:var(--cn-ink);background:var(--dk-soft,#F4F4F5)}
/* phones: the card logos wrap instead of pushing the payment step wider than the screen (the approved checkout has the same overflow at 390) */
@media (max-width:600px){.pmr{min-width:0}.pmr .logo-pay{flex-wrap:wrap;justify-content:flex-end;min-width:0;flex-shrink:1}}
'''+DARK+'\n'
C=C.replace('</style>',CK_CSS+'</style>',1)
open(os.path.join(P,'transport-checkout.html'),'w').write(C)
# ================= confirmation
F=open(os.path.join(P,'confirmation.html')).read()
F=re.sub(r'<title>.*?</title>','<title>Booking confirmed · Private van with driver | Ceylon Nooks</title>',F,count=1)
F=must(F,'<h2 id="t-h">Your tour</h2>','<h2 id="t-h">Your ride</h2>')
F=must(F,'<img id="t-img" alt="Temple of the Sacred Tooth Relic in Kandy">','<span class="vph" id="t-img" style="border-radius:14px"><svg class="i"><use href="#i-car"/></svg></span>')
F=must(F,'<p class="k">Private tour in Kandy</p>\n            <h3>Kandy Cultural City Tour</h3>','<p class="k">Taxi · one way</p>\n            <h3>Private van with driver</h3>')
F=must(F,'<svg class="i"><use href="#i-chat"/></svg>Message Aravinda</a>','<svg class="i"><use href="#i-chat"/></svg>Message Hill Country Walks</a>')
F=rx(F,r'<section class="card" aria-labelledby="h-h">.*?</section>','''<section class="card" aria-labelledby="h-h">
        <h2 id="h-h">Your driver</h2>
        <div class="hostc"><span class="av drv">?</span><span><b>Not added yet</b><small>Hill Country Walks adds your driver before pickup</small></span></div>
        <p style="font-size:14px;margin-top:12px">You’ll see their name, the van and its number plate here, and we’ll email you. Their phone number appears 24 hours before pickup. Until then, message Hill Country Walks through Ceylon Nooks.</p>
        <div class="mbs"><span><svg class="i"><use href="#i-badge"/></svg>Partner SLTDA registered</span><span><svg class="i"><use href="#i-shield"/></svg>Drivers police checked</span><span><svg class="i"><use href="#i-user"/></svg>ID verified</span></div>
      </section>''')
F=must(F,'When you post photos from your tour, tag us and Aravinda, and we may feature you.','When you post photos from your trip, tag us, and we may feature you.')
F=must(F,'<h2 id="m-h">Make the most of your time in Kandy</h2>','<h2 id="m-h">Things to do in Kandy</h2>')
F=must(F,"S.date=q.get('d')||'2026-10-28';S.time=q.get('t')||'08:00';S.adults=+(q.get('a')||2);S.children=+(q.get('c')||0);S.disc=+(q.get('disc')||0);\nL.policy=q.get('p')||'moderate';",
 "S.date=q.get('d')||'2026-10-24';S.time=q.get('t')||'10:30';S.disc=+(q.get('disc')||0);\nL.policy=q.get('p')||'flexible';")
F=must(F,"if(q.get('cur')&&CUR[q.get('cur')])setCur(q.get('cur'));\n$('#t-img').src=pic('kandy-temple.jpg');\n","if(q.get('cur')&&CUR[q.get('cur')])setCur(q.get('cur'));\n"+SETUP+"const flt=q.get('flt')||'UL 504';\n")
F=must(F,"$('#ref-note').textContent='Show this at pickup, or use the QR code in your email';","$('#ref-note').textContent='Your driver has it too';")
F=rx(F,r"\$\('#t-dl'\)\.innerHTML=`<dt>Date</dt>.*?`;\n","$('#t-dl').innerHTML=`<dt>Date</dt><dd>${dYear(s)}</dd><dt>Pickup</dt><dd>${ft(s)}, arrivals hall, Bandaranaike Airport (CMB)${flt?` · flight ${flt}`:''}</dd><dt>Drop-off</dt><dd>Your hotel in Kandy</dd><dt>Passengers</dt><dd>${paxTxt()}</dd><dt>Partner</dt><dd>Hill Country Walks</dd>`;\n")
F=rx(F,r"\{c:'',ic:'phone',w:dLong\(new Date\(\+s-DAY\)\).*?\n    \{c:'',ic:'pin',w:`\$\{dLong\(s\)\}, \$\{ft\(s\)\}`,b:'Pickup from your hotel'.*?\}\n",
 "{c:'',ic:'check',w:'Within 24 hours',b:'Hill Country Walks confirms',p:'If they can’t take it, the booking is released automatically, you’re not charged and we email you right away.'},\n    {c:'',ic:'user',w:'Before pickup',b:'Your driver is added',p:'Name, van and number plate on your booking, with an email. Their phone number appears 24 hours before pickup.'},\n    {c:'',ic:'pin',w:`${dLong(s)}, ${ft(s)}`,b:'Meet your driver at arrivals',p:`Look for the sign with your name. They track ${flt?'flight '+flt:'your flight'} and wait up to 60 minutes after landing, free.`}\n")
F=rx(F,r"\$\('#rc'\)\.innerHTML=`<div class=\"ln\"><span>\$\{S\.adults\} adult.*?:''\)\+\n","$('#rc').innerHTML=`<div class=\"ln\"><span>Private van, one way</span><span>${fmt(l.a)}</span></div>`+\n")
F=must(F,"const t='Kandy Cultural City Tour',det=`Booking ${ref}. Pickup from your hotel. Guide: Aravinda Perera.`;","const t='Private van to Kandy, Ceylon Nooks',det=`Booking ${ref}. Driver meets you at arrivals, Bandaranaike Airport. Partner: Hill Country Walks.`;")
F=must(F,"DTEND:${z(new Date(+s+8*HOUR))}\\r\\nSUMMARY:Kandy Cultural City Tour\\r\\nLOCATION:Kandy","DTEND:${z(new Date(+s+4*HOUR))}\\r\\nSUMMARY:Private van to Kandy, Ceylon Nooks\\r\\nLOCATION:Bandaranaike International Airport")
F=must(F,"const s=startAt(),e=new Date(+s+8*HOUR)","const s=startAt(),e=new Date(+s+4*HOUR)")
F=F.replace("msg:'Opens a chat with Aravinda'","msg:'Opens a chat with Hill Country Walks'")
CF_CSS='''
/* ===== Transport confirmation (17 Dec) ===== */
'''+VPH+'''.trip .vph{width:168px;aspect-ratio:4/3;height:auto}
.av.drv{background:var(--dk-soft,#F4F4F5);color:var(--cn-muted);border:1.5px dashed var(--cn-input)}
.hostc+p+.mbs{margin-top:12px}
@media (max-width:600px){.trip .vph{width:100%}}
'''+DARK+'\n'
F=F.replace('</style>',CF_CSS+'</style>',1)
body=re.sub(r'<style>.*?</style>','',F,flags=re.S)
for w in ['Aravinda','Kandy Cultural City Tour']:
    assert w not in body,w
open(os.path.join(P,'transport-confirmation.html'),'w').write(F)
print('ok')
