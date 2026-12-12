// Shared layout helpers for use_figma calls. Paste at the top of a script.
function codeKey(name){const m=name.match(/^([A-Z]+)(\d+)?(?:\.(\d+))?([a-z])?/);if(!m)return [999,0,0,''];
 const pre={'00':0,T:1,P:2,J:3,L:4,A:5,D:6,R:7}[m[1]]??8;return [pre,+(m[2]||0),+(m[3]||0),m[4]||''];}
function cmp(a,b){const x=codeKey(a.name),y=codeKey(b.name);for(let i=0;i<4;i++){if(x[i]<y[i])return -1;if(x[i]>y[i])return 1;}
 const ord=n=>/· phone/.test(n)?2:(/Notes|Note ·/.test(n)?0:1);return ord(a.name)-ord(b.name);}
function isPhone(n){return n.width<=420&&/phone/.test(n.name);}
function relayout(sec,maxW=10000){
 const kids=[...sec.children].filter(n=>n.type==="FRAME"||n.type==="GROUP"||n.type==="INSTANCE"||n.type==="COMPONENT");
 const big=kids.filter(n=>!isPhone(n)).sort(cmp),ph=kids.filter(isPhone).sort(cmp);
 let y=120,right=0;
 for(const row of [big,ph]){if(!row.length)continue;let x=120,rowH=0;
  for(const n of row){if(x>120&&x+n.width>maxW){x=120;y+=rowH+120;rowH=0;}n.x=x;n.y=y;x+=n.width+80;rowH=Math.max(rowH,n.height);right=Math.max(right,n.x+n.width);}
  y+=rowH+160;}
 sec.resizeWithoutConstraints(Math.max(right+120,1600),y);}
function stack(group,gap=200){const secs=[...group.children].filter(c=>c.type==="SECTION");let y=120,right=0;
 // keep existing order by y
 secs.sort((a,b)=>a.y-b.y);for(const s of secs){s.x=120;s.y=y;y+=s.height+gap;right=Math.max(right,s.x+s.width);}
 group.resizeWithoutConstraints(Math.max(right+120,2000),y-gap+120);}
function stackPage(page,gap=400){const gs=[...page.children].sort((a,b)=>a.y-b.y);let y=0;for(const g of gs){g.y=y;g.x=0;y+=g.height+gap;}}
