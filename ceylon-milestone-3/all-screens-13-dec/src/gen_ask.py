# T0.7-T0.10 "Ask the host" rebuilt as real 390 px phone screens (13 Dec). They were cropped screenshots (270 px wide).
import os
D=os.path.dirname(os.path.abspath(__file__))
G={'__file__':os.path.join(D,'gen_tph.py')};src=open(os.path.join(D,'gen_tph.py')).read()
exec(src.split('# T0.2 / T0.3 / T0.4')[0],G)
CSST=src.split("CSST='''")[1].split("'''")[0]
K=G['K'];A=G['A'];P=G['P'];ic=K['ic'];chips=K['chips'];area=K['area'];field=K['field'];inp=K['inp']
F=[]
def add(fid,name,body):F.append(G['phone'](fid,name,body))
SH=G['sheet'];BOX=G['box'];TOT=G['tot'];PB=lambda t,s,c:f'<div class="pbx {c}"><b>{t}</b><p>{s}</p></div>'
add('k1','T0.7 · Ask the host · link on the booking sheet',SH(BOX()+TOT('USD 251.80','Includes platform fee &amp; VAT')+'<span class="kb pri wide">Reserve now</span>'+
 PB('Full refund until Wed 21 Oct, 8:00 AM','Then 50% back until Sun 25 Oct, 8:00 AM. Moderate policy. Less a 5% processing fee.','g')+PB('Reserve now &amp; pay later','Nothing to pay today. Charged automatically on Mon 19 Oct.','v')+
 '<div class="bx-ln"><span class="hl2">Ask Aravinda a question</span><span>Report this listing</span></div>'))
add('k2','T0.8 · Ask the host · log in first',G['BEHIND']+'<div class="dim"></div><div class="sheet bks"><div class="bx-top"><b style="font-size:22px">Log in to message Aravinda</b><span class="xc2">'+ic('x','i s')+'</span></div>'+
 '<p class="xn" style="margin-top:-4px">It takes a few seconds, and your booking details will be filled in for you.</p><span class="kb wide"><svg class="lgo" viewBox="0 0 48 48" aria-label="Google"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>Continue with Google</span><span class="kb wide"><svg class="lgo" viewBox="0 0 384 512" aria-label="Apple"><path fill="#000000" d="M318.7 268.7c-.2-36.7 16.4-64.4 50-84.8-18.8-26.9-47.2-41.7-84.7-44.6-35.5-2.8-74.3 20.7-88.5 20.7-15 0-49.4-19.7-76.4-19.7C63.3 141.2 4 184.8 4 273.5q0 39.3 14.4 81.2c12.8 36.7 59 126.7 107.2 125.2 25.2-.6 43-17.9 75.8-17.9 31.8 0 48.3 17.9 76.4 17.9 48.6-.7 90.4-82.5 102.6-119.3-65.2-30.7-61.7-90-61.7-91.9zm-56.6-164.2c27.3-32.4 24.8-61.9 24-72.5-24.1 1.4-52 16.4-67.9 34.9-17.5 19.8-27.8 44.3-25.6 71.9 26.1 2 49.9-11.4 69.5-34.3z"/></svg>Continue with Apple</span>'+
 '<div class="orl"><span></span>or<span></span></div>'+field('Email',inp('',ph='you@example.com'))+'<span class="kb pri wide"><svg class="lgo" viewBox="0 0 24 24" aria-label="Email"><rect x="3" y="5" width="18" height="14" rx="2" fill="none" stroke="#ffffff" stroke-width="2"/><path d="M4 7l8 6 8-6" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Continue with email</span><p class="xn" style="text-align:center">New to Ceylon Nooks? <span class="lnk">Create an account</span></p></div>')
add('k3','T0.9 · Ask the host · message box, tour and date filled in',G['BEHIND']+'<div class="dim"></div><div class="sheet bks"><div class="bx-top"><b style="font-size:22px">Message Aravinda</b><span class="xc2">'+ic('x','i s')+'</span></div>'+
 '<div class="tcard"><span class="av3">AP</span><div><b>Kandy Cultural City Tour</b><small>Wed 28 Oct, 8:00 AM · 2 adults</small></div></div>'+
 '<p class="xn" style="margin-top:0">Aravinda usually replies within an hour. Your date and travellers stay chosen while you wait.</p>'+chips(['Pickup','Dietary needs','Accessibility','Private group'],on=('Pickup',))+
 field('Your message',area('Could you pick us up from our hotel? We\'re staying at Earl\'s Regency in Kandy.',h=110))+
 '<p class="xn">'+'🛡 Keep chats and payments on Ceylon Nooks so you\'re protected. Phone numbers are shared 24 hours before the start.</p><span class="kb pri wide">Send message</span></div>')
add('k4','T0.10 · Ask the host · sent, reply arrives in Messages',G['BEHIND']+'<div class="dim"></div><div class="sheet bks"><div class="bx-top"><b style="font-size:22px">Message sent</b><span class="xc2">'+ic('x','i s')+'</span></div>'+
 '<div class="sent2"><span class="okc3">✓</span><div><b>Sent to Aravinda</b><p>We\'ll email you when Aravinda replies. You can also reply from your Messages.</p></div></div>'+
 '<div class="qbox"><p>Could you pick us up from our hotel? We\'re staying at Earl\'s Regency in Kandy.</p><small>Kandy Cultural City Tour · Wed 28 Oct, 8:00 AM · 2 adults</small></div>'+
 '<span class="kb wide">Open my Messages</span><span class="kb pri wide">Back to the tour</span></div>')
EX='''<style>.hl2{background:#FDF1EA;border-radius:6px;padding:2px 6px;color:#C43D12!important;font-weight:700}
.orl{display:flex;align-items:center;gap:12px;font-size:13px;color:var(--mut)}.orl span{flex:1;height:1px;background:var(--line)}
.tcard{display:grid;grid-template-columns:40px 1fr;gap:12px;align-items:center;border:1px solid var(--line);border-radius:14px;padding:12px}.tcard b{font-size:15px;display:block}.tcard small{font-size:13px;color:var(--mut)}
.av3{width:40px;height:40px;border-radius:50%;background:#EAE6E1;display:grid;place-items:center;font-size:13px;font-weight:800;color:#44403C}
.sent2{display:grid;grid-template-columns:32px 1fr;gap:12px}.okc3{width:32px;height:32px;border-radius:50%;background:#E7F4EC;color:#1F6B3D;display:grid;place-items:center;font-weight:900}.sent2 b{font-size:16px}.sent2 p{font-size:14px;line-height:1.5;color:var(--body)}
.qbox{background:#F5F3F0;border-radius:14px;padding:12px 16px}.qbox p{font-size:15px;line-height:1.5}.qbox small{display:block;font-size:12px;color:var(--mut);margin-top:6px}
.bks .kb.wide{min-height:52px}.lgo{width:20px;height:20px;flex-shrink:0}</style>'''
open(os.path.join(D,'ask.html'),'w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Ask the host</title><!--V2CSS--><!--PCSS-->'+A['CSS']+G['DC']['C2']+K['CSSK']+P['CSSM']+'<style>'+G['CSSX'].replace('<style>','').replace('</style>','')+'</style>'+CSST+EX+'</head><body><!--SPRITE-->'+K['UPI']+''.join(F)+'</body></html>');print('ok',len(F))
