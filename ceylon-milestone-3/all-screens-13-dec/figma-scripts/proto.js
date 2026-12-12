// Prototype wiring for one area. Set AREA to 'A','B','C' or 'D' before this code.
function codeKey(name){const m=name.match(/^([A-Z]+)(\d+)?(?:\.(\d+))?([a-z])?/);if(!m)return [9,0,0,''];return [0,+(m[2]||0),+(m[3]||0),m[4]||''];}
function cmp(a,b){const x=codeKey(a.name),y=codeKey(b.name);for(let i=0;i<4;i++){if(x[i]<y[i])return -1;if(x[i]>y[i])return 1;}return a.name<b.name?-1:1;}
function hs(c){const mx=Math.max(c.r,c.g,c.b),mn=Math.min(c.r,c.g,c.b),l=(mx+mn)/2,d=mx-mn;let h=0;if(d>1e-4){if(mx===c.r)h=((c.g-c.b)/d+(c.g<c.b?6:0));else if(mx===c.g)h=(c.b-c.r)/d+2;else h=(c.r-c.g)/d+4;h/=6;}return {h,l,s:d<1e-4?0:(l>0.5?d/(2-mx-mn):d/(mx+mn))};}
const isOrange=c=>{const x=hs(c);return x.s>0.55&&x.l>0.35&&x.l<0.65&&x.h>0.015&&x.h<0.075;};
function fillOf(n){if(!('fills' in n)||n.fills===figma.mixed)return null;const p=n.fills.find(p=>p.type==='SOLID'&&p.visible!==false&&(p.opacity??1)>0.6);return p?p.color:null;}
const isNote=n=>/Notes|Note ·|notes|PDF|Email|printable|Price lines/.test(n);
const go=id=>[{trigger:{type:'ON_CLICK'},actions:[{type:'NODE',destinationId:id,navigation:'NAVIGATE',transition:{type:'SMART_ANIMATE',easing:{type:'EASE_OUT'},duration:0.25},preserveScrollPosition:false}]}];
const back=[{trigger:{type:'ON_CLICK'},actions:[{type:'BACK'}]}];
const PNAV={Today:'P1',Bookings:'P2',Refunds:'P4',Messages:'P6',Listings:'P7',Money:'P8','Earnings and payouts':'P8',Account:'P9',Reviews:'P11',More:'P1.7'};
const ANAV={Overview:'A1.1',Bookings:'A8','Refunds and cancellations':'A2',Partners:'A10',Listings:'A11',Reviews:'A9','Changes to review':'A4',Finance:'A1.3',Payouts:'A6.2',Wallets:'A6.2',Travellers:'A12',Settings:'A14'};
async function wire(AREA){
 const m3=await figma.getNodeByIdAsync("1240:2");const A=m3.children.find(g=>g.name.startsWith(AREA+' ·'));const phone=/Phone/.test(A.name),dark=/dark/.test(A.name);
 const secs=A.children.filter(s=>s.type==='SECTION');const all=[];for(const s of secs)for(const f of s.children)if(f.type==='FRAME'&&!isNote(f.name))all.push(f);
 const byCode=code=>{const r=all.filter(f=>f.name.startsWith(code+' ')||f.name.startsWith(code+'.')).sort(cmp);return r[0];};
 const exact=code=>all.find(f=>f.name.startsWith(code+' '));
 let next=0,bk=0,nav=0;const starts=[];
 for(const s of secs.sort((a,b)=>a.x-b.x||a.y-b.y)){const fr=s.children.filter(f=>f.type==='FRAME'&&!isNote(f.name)).sort(cmp);if(!fr.length)continue;
  starts.push({nodeId:fr[0].id,name:(phone?'Phone':'Web')+' · '+(dark?'dark':'light')+' · '+s.name.replace(/ · (web|phone) · (light|dark)$/,'').replace(/\s+·\s+COMPLETE.*$/,'').slice(0,80)});
  for(let i=0;i<fr.length;i++){const f=fr[i];const W=f.width,H=f.height;const isPartner=/^(P|J|L)/.test(f.name),isAdmin=/^A/.test(f.name);
   const used=new Set(f.findAll(n=>'reactions' in n&&n.reactions&&n.reactions.length).map(n=>n.id));
   // navigation
   const texts=f.findAll(n=>n.type==='TEXT'&&n.visible);
   const fb=f.absoluteBoundingBox;
   for(const t of texts){const label=t.characters.trim();const map=isAdmin?ANAV:(isPartner?PNAV:null);if(!map||!map[label])continue;const b=t.absoluteBoundingBox;const rx=b.x-fb.x,ry=b.y-fb.y;
    const inSide=!phone&&rx<250;const inTab=phone&&ry>H-100;const inMenu=phone&&isAdmin&&/A1\.5/.test(f.name);if(!(inSide||inTab||inMenu))continue;
    const dest=/\./.test(map[label])?exact(map[label]):byCode(map[label]);if(!dest||dest.id===f.id)continue;let hot=t.parent&&t.parent.width<=260?t.parent:t;if(hot.parent&&hot.parent.width<=260&&hot.parent.height<=60)hot=hot.parent;if(used.has(hot.id))continue;
    await hot.setReactionsAsync(go(dest.id));used.add(hot.id);nav++;}
   // admin phone hamburger -> A1.5
   if(phone&&isAdmin){const menu=exact('A1.5');const hb=f.findAll(n=>n.width>=18&&n.width<=24&&n.height>=10&&n.height<=20&&'children' in n&&n.children.length===3);if(menu&&hb[0]&&!used.has(hb[0].id)&&menu.id!==f.id){await hb[0].setReactionsAsync(go(menu.id));used.add(hb[0].id);nav++;}}
   // back
   for(const t of texts){if(!/^(Back|Cancel|Close|Keep booking|Keep the trips|Back to bookings|Back to the booking|Back to the tour|Back to my trips|Back to recent payouts)$/.test(t.characters.trim()))continue;const hot=t.parent&&t.parent.width<=400?t.parent:t;if(used.has(hot.id))continue;if(i===0&&!/to /.test(t.characters))continue;await hot.setReactionsAsync(back);used.add(hot.id);bk++;}
   // next: biggest orange button with text, else nothing
   if(i<fr.length-1){const btns=f.findAll(n=>n.type!=='TEXT'&&n.type!=='VECTOR'&&fillOf(n)&&isOrange(fillOf(n))&&n.width>=80&&n.width<=900&&n.height>=28&&n.height<=80&&n.findOne&&n.findOne(x=>x.type==='TEXT'&&x.characters.trim().length>2)).filter(n=>!used.has(n.id));
    btns.sort((a,b)=>b.width*b.height-a.width*a.height);const hb=btns[0];
    if(hb){await hb.setReactionsAsync(go(fr[i+1].id));used.add(hb.id);next++;}
    else{const t=texts.filter(x=>/^(Continue|Next|Submit|Send|Save|Apply|Confirm|Done|Reply|Accept|Approve|View|Open)/.test(x.characters.trim())).map(x=>x.parent).filter(p=>p&&!used.has(p.id)&&p.width<=600)[0];if(t){await t.setReactionsAsync(go(fr[i+1].id));used.add(t.id);next++;}}}
  }}
 return {next,bk,nav,starts};}
