// Freeze the built transport pages into fixed-width frames for html_to_figma (one doc per page and width, light + dark).
const fs=require('fs');const {chromium}=require('playwright');
const D=__dirname+'/ceylon-milestone-2/';
const PH_H=844, WEB_H=900;
const ONLY=process.argv[2]?process.argv[2].split(','):null;
const JOBS0=[
 // [doc, page, width, frames:[name, mode, setup]]
 ['home-web','Ceylon-Home-Transport-Taxi.html',1440,[['TR1.1 · Search, Transport tab, taxi','hero']],'Ceylon-Home-Transport-Hire.html',[['TR1.2 · Search, Transport tab, vehicle hire','hero']]],
 ['home-phone','Ceylon-Home-Transport-Taxi.html',390,[['TR1.1 · Search, Transport tab, taxi','hero']],'Ceylon-Home-Transport-Hire.html',[['TR1.2 · Search, Transport tab, vehicle hire','hero']]],
 ['results-web','Ceylon-Transport.html',1440,[['TR2.1 · Results, Airport to Kandy','page']]],
 ['results-phone','Ceylon-Transport.html',390,[['TR2.1 · Results, Airport to Kandy','page']]],
 ['listing-web','Ceylon-Transport-Listing.html',1440,[['TR3.1 · Vehicle listing and booking box','page'],['TR3.2 · Passengers and bags','clip',"document.getElementById('f-gst').click()"],['TR3.3 · Pickup time','clip',"document.getElementById('f-time').click()"]]],
 ['listing-phone','Ceylon-Transport-Listing.html',390,[['TR3.1 · Vehicle listing','page'],['TR3.2 · Booking sheet','sheet'],['TR3.3 · Passengers and bags','sheet',"document.getElementById('f-gst').click()"]]],
 ['checkout-web','Ceylon-Transport-Checkout.html#d=2026-10-24&t=10:30&a=2&c=1&bags=3&p=flexible&b=1&v=1',1440,[['TR4.1 · Checkout, trip details','page',"setSigned(true);$('#ph').value='+44 7700 900123';$('#flt').value='UL 504';$('#hotel').value='The Radh Hotel, Kandy';$('#kage').value='4';doneUpTo=1;step=2;render();scrollTo(0,0)"],['TR4.2 · Checkout, when to pay','page',"setSigned(true);$('#ph').value='+44 7700 900123';$('#flt').value='UL 504';$('#hotel').value='The Radh Hotel, Kandy';$('#kage').value='4';doneUpTo=2;step=3;payLater=true;render();scrollTo(0,0)"],['TR4.3 · Checkout, payment','page',"setSigned(true);$('#ph').value='+44 7700 900123';$('#flt').value='UL 504';$('#hotel').value='The Radh Hotel, Kandy';$('#kage').value='4';doneUpTo=3;step=4;payLater=true;render();scrollTo(0,0)"]]],
 ['confirm-web','Ceylon-Transport-Confirmation.html#ref=CNT40518227&d=2026-10-24&t=10:30&a=2&c=1&bags=3&p=flexible&b=1&v=1&later=1&fn=John&em=john.carter%40example.com&flt=UL%20504',1440,[['TR5.1 · Booking confirmed, pay later','page']]],
 ['checkout-phone','Ceylon-Transport-Checkout.html#d=2026-10-24&t=10:30&a=2&c=1&bags=3&p=flexible&b=1&v=1',390,[['TR4.1 · Checkout, trip details','page',"setSigned(true);$('#ph').value='+44 7700 900123';$('#flt').value='UL 504';$('#hotel').value='The Radh Hotel, Kandy';$('#kage').value='4';doneUpTo=1;step=2;render();scrollTo(0,0)"],['TR4.2 · Checkout, when to pay','page',"setSigned(true);$('#ph').value='+44 7700 900123';$('#flt').value='UL 504';$('#hotel').value='The Radh Hotel, Kandy';$('#kage').value='4';doneUpTo=2;step=3;payLater=true;render();scrollTo(0,0)"],['TR4.3 · Checkout, payment','page',"setSigned(true);$('#ph').value='+44 7700 900123';$('#flt').value='UL 504';$('#hotel').value='The Radh Hotel, Kandy';$('#kage').value='4';doneUpTo=3;step=4;payLater=true;render();scrollTo(0,0)"]]],
 ['confirm-phone','Ceylon-Transport-Confirmation.html#ref=CNT40518227&d=2026-10-24&t=10:30&a=2&c=1&bags=3&p=flexible&b=1&v=1&later=1&fn=John&em=john.carter%40example.com&flt=UL%20504',390,[['TR5.1 · Booking confirmed, pay later','page']]],
 ['hire-results-web','Ceylon-Transport-Hire.html',1440,[['TR6.1 · Vehicle hire results, Kandy','page']]],
 ['hire-results-phone','Ceylon-Transport-Hire.html',390,[['TR6.1 · Vehicle hire results, Kandy','page']]],
 ['hire-listing-web','Ceylon-Transport-Hire-Listing.html',1440,[['TR7.1 · Vehicle hire listing and booking box','page'],['TR7.2 · Dates and number of days','clip',"document.getElementById('f-date').click()"]]],
 ['hire-listing-phone','Ceylon-Transport-Hire-Listing.html',390,[['TR7.1 · Vehicle hire listing','page'],['TR7.2 · Dates and number of days','sheet',"document.getElementById('f-date').click()"]]],
 ['hire-checkout-web','Ceylon-Transport-Hire-Checkout.html#days=5&d=2026-10-26&t=08:00&a=2&c=1&bags=3&p=flexible&b=1&v=1',1440,[['TR8.1 · Hire checkout, trip details','page',"setSigned(true);$('#ph').value='+44 7700 900123';$('#hotel').value='The Radh Hotel, Kandy';document.querySelector('input[name=drop][value=cmb]').checked=true;$('#plan').value='Day 1 Sigiriya and Dambulla, Day 2 Polonnaruwa, Day 3 to Ella';$('#kage').value='4';doneUpTo=1;step=2;render();scrollTo(0,0)"]]],
 ['hire-checkout-phone','Ceylon-Transport-Hire-Checkout.html#days=5&d=2026-10-26&t=08:00&a=2&c=1&bags=3&p=flexible&b=1&v=1',390,[['TR8.1 · Hire checkout, trip details','page',"setSigned(true);$('#ph').value='+44 7700 900123';$('#hotel').value='The Radh Hotel, Kandy';document.querySelector('input[name=drop][value=cmb]').checked=true;$('#plan').value='Day 1 Sigiriya and Dambulla, Day 2 Polonnaruwa, Day 3 to Ella';$('#kage').value='4';doneUpTo=1;step=2;render();scrollTo(0,0)"]]],
 ['hire-confirm-web','Ceylon-Transport-Hire-Confirmation.html#ref=CNT40518390&days=5&drop=cmb&d=2026-10-26&t=08:00&a=2&c=1&bags=3&p=flexible&b=1&v=1&later=1&fn=John&em=john.carter%40example.com',1440,[['TR8.2 · Hire booked, pay later','page']]],
 ['hire-confirm-phone','Ceylon-Transport-Hire-Confirmation.html#ref=CNT40518390&days=5&drop=cmb&d=2026-10-26&t=08:00&a=2&c=1&bags=3&p=flexible&b=1&v=1&later=1&fn=John&em=john.carter%40example.com',390,[['TR8.2 · Hire booked, pay later','page']]],
 ['self-home-web','Ceylon-Home-Transport-Self.html',1440,[['TR1.3 · Search, Transport tab, self-drive','hero']]],
 ['self-home-phone','Ceylon-Home-Transport-Self.html',390,[['TR1.3 · Search, Transport tab, self-drive','hero']]],
 ['self-listing-web','Ceylon-Transport-Self-Drive.html',1440,[['TR9.1 · Self-drive listing and booking box','page'],['TR9.2 · Pick-up and return dates','clip',"document.getElementById('f-date').click()"]]],
 ['self-listing-phone','Ceylon-Transport-Self-Drive.html',390,[['TR9.1 · Self-drive listing','page'],['TR9.2 · Booking sheet, extras and age check','sheet']]],
];
async function grabPage(p,file,W,frames,theme){
  const [fp,fh]=file.split('#');const url='file://'+D+fp+'?theme='+theme+(fh?'#'+fh:'');
  await p.goto(url);await p.reload();await p.waitForTimeout(800);
  const out=[];
  for(const [name,mode,setup] of frames){
    if(setup){await p.evaluate(setup);await p.waitForTimeout(300)}
    const h=await p.evaluate(([mode,W,H])=>{
      document.querySelectorAll('input,textarea,select').forEach(i=>{if(i.type==='checkbox'||i.type==='radio'){i.checked?i.setAttribute('checked',''):i.removeAttribute('checked')}else if(i.tagName==='TEXTAREA'){i.textContent=i.value}else if(i.tagName==='SELECT'){[...i.options].forEach(o=>o.selected?o.setAttribute('selected',''):o.removeAttribute('selected'))}else i.setAttribute('value',i.value)});
      const kill=['[hidden]','#proto','#fsearch','#mscrim','#modal','#gm','#vw','.toast','#toast','.spop'];
      const clone=document.body.cloneNode(true);
      kill.forEach(s=>clone.querySelectorAll(s).forEach(e=>e.remove()));
      clone.querySelectorAll('svg').forEach(s=>{if(s.querySelector('symbol'))s.remove()});
      clone.querySelectorAll('script').forEach(s=>s.remove());
      const bw=clone.querySelector('#bw'),mb=clone.querySelector('#mbar');
      let inner,style=`width:${W}px;position:relative;overflow:hidden;`;
      if(mode==='hero'){
        const hdr=clone.querySelector('header'),hero=clone.querySelector('section.hero');
        inner=(hdr?hdr.outerHTML:'')+'<main>'+hero.outerHTML+'</main>';
      }else if(mode==='sheet'){
        if(mb)mb.remove();bw.remove();
        const popOpen=bw.querySelector('.pop.open');
        let bh=bw.outerHTML.replace(/class="pop open"/g,'style="position:relative;top:auto;margin-top:8px" class="pop open"');
        inner=clone.innerHTML+`<div style="position:absolute;inset:0;background:rgba(0,0,0,.45)"></div>`+bh.replace('class="bw','style="position:absolute;transform:none;bottom:0;left:0;right:0;top:auto;'+(popOpen?'max-height:'+Math.round(H*.92)+'px;overflow:hidden':'max-height:none')+'" class="bw');
        style+=`height:${H}px;`;
      }else{
        if(W<600&&bw)bw.remove();
        if(mb&&W<600){mb.remove();inner=clone.innerHTML+mb.outerHTML.replace('class="mbar"','class="mbar" style="position:absolute;top:'+(H-mb.getBoundingClientRect().height)+'px;bottom:auto"')}
        else inner=clone.innerHTML;
        if(mode==='clip'){style+=`height:${H+400}px;`;inner=inner.replace(/class="pop open"/g,'style="position:relative;top:auto;margin-top:8px" class="pop open"').replace('class="bw"','style="max-height:none;overflow:visible" class="bw"')}
      }
      return {inner,style};
    },[mode,W,W<600?PH_H:WEB_H]);
    out.push(`<div class="fig-frame" data-theme="${theme}" data-name="${name}${theme==='dark'?' · dark':''}" style="${h.style}">${h.inner}</div>`);
    if(setup){await p.goto(url);await p.reload();await p.waitForTimeout(700)}
  }
  return out;
}
(async()=>{const b=await chromium.launch();
 for(const job of JOBS0.filter(j=>!ONLY||ONLY.includes(j[0]))){
  const [doc,file,W,frames,file2,frames2]=job;
  const ctx=await b.newContext({viewport:{width:W,height:W<600?PH_H:WEB_H},colorScheme:'light'});const p=await ctx.newPage();
  const errs=[];p.on('pageerror',e=>errs.push(e.message));
  let fr=[];
  for(const th of ['light','dark']){fr=fr.concat(await grabPage(p,file,W,frames,th));if(file2)fr=fr.concat(await grabPage(p,file2,W,frames2,th));}
  await p.goto('file://'+D+file.split('#')[0]+'?theme=light');await p.waitForTimeout(500);
  const css=await p.evaluate(([W,H])=>{
    const ser=rules=>[...rules].map(r=>{if(r.type===4)return matchMedia(r.conditionText||r.media.mediaText).matches?ser(r.cssRules):'';return r.cssText}).join('\n');
    let s=[...document.styleSheets].map(sh=>{try{return ser(sh.cssRules)}catch(e){return ''}}).join('\n');
    s=s.replace(/html\[data-theme="?dark"?\]/g,'.fig-frame[data-theme="dark"]').replace(/html\[data-theme="?light"?\]/g,'.fig-frame[data-theme="light"]');
    s=s.replace(/(\d+(?:\.\d+)?)vw/g,(m,n)=>Math.round(n*W/100)+'px').replace(/(\d+(?:\.\d+)?)vh/g,(m,n)=>Math.round(n*H/100)+'px');
    return s;
  },[W,W<600?PH_H:WEB_H]);
  const sprite=await p.evaluate(()=>[...document.querySelectorAll('body svg')].filter(s=>s.querySelector('symbol')).map(s=>s.outerHTML).join(''));
  const html=`<!doctype html><html data-theme="light"><head><meta charset="utf-8"><style>${css}
.fig-frame{font:400 15px/1.55 var(--text);color:var(--cn-body);background:var(--dk-paper,#fff);-webkit-font-smoothing:antialiased;flex:none}
body{display:flex;flex-direction:column;gap:80px;align-items:flex-start;padding:40px;background:#DDD7CE!important;width:max-content}
.fig-frame .hdr,.fig-frame header{position:relative!important;top:auto!important}
</style></head><body>${sprite}${fr.join('')}</body></html>`;
  fs.writeFileSync(__dirname+'/up/'+doc+'.html',html);
  // check: render the doc and screenshot each frame
  const q=await (await b.newContext({viewport:{width:1600,height:1000},colorScheme:'light'})).newPage();
  await q.goto('file://'+__dirname+'/up/'+doc+'.html');await q.waitForTimeout(600);
  const els=await q.$$('.fig-frame');let i=0;
  for(const e of els){const bb=await e.boundingBox();await e.screenshot({path:__dirname+`/up/${doc}-${i++}.png`});console.log(doc,i,Math.round(bb.width),Math.round(bb.height))}
  console.log(doc,(html.length/1e6).toFixed(1)+'MB',errs.join('|'));
 }
 await b.close();})();
