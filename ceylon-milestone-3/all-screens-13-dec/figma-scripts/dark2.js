// Dark mode colour mapping for imported frames. Paste into use_figma.
function hsl(c){const r=c.r,g=c.g,b=c.b,mx=Math.max(r,g,b),mn=Math.min(r,g,b);let h=0,s=0;const l=(mx+mn)/2;const d=mx-mn;
 if(d>0.0001){s=l>0.5?d/(2-mx-mn):d/(mx+mn);if(mx===r)h=((g-b)/d+(g<b?6:0));else if(mx===g)h=(b-r)/d+2;else h=(r-g)/d+4;h/=6;}return {h,s,l,d};}
function rgb(h,s,l){if(s===0)return {r:l,g:l,b:l};const q=l<0.5?l*(1+s):l+s-l*s,p=2*l-q;const f=t=>{t=(t+1)%1;if(t<1/6)return p+(q-p)*6*t;if(t<1/2)return q;if(t<2/3)return p+(q-p)*(2/3-t)*6;return p;};return {r:f(h+1/3),g:f(h),b:f(h-1/3)};}
const neutral=x=>x.d<0.06||x.s<0.12;
const warm=(l)=>rgb(0.08,0.06,l); // slightly warm greys, like the light palette
function mapBg(c){const x=hsl(c);
 if(neutral(x)){ if(x.l>=0.985)return warm(0.115); if(x.l>=0.95)return warm(0.075); if(x.l>=0.85)return warm(0.18); if(x.l>=0.5)return warm(Math.max(0.24,1.12-x.l)); return warm(0.9);}
 if(x.l>0.85)return rgb(x.h,Math.min(x.s,0.55)*0.55,0.17);
 if(x.l<0.22)return rgb(x.h,Math.min(x.s,0.5),0.3);
 return c;}
function mapFg(c,bgL){const x=hsl(c);
 if(neutral(x)){ if(x.l>=0.6) return bgL<0.5?c:warm(0.1); return warm(Math.min(0.94,0.95-x.l*0.55));}
 if(x.l<0.58)return rgb(x.h,Math.min(x.s,0.8),0.72);
 return c;}
function mapStroke(c){const x=hsl(c);if(neutral(x)){if(x.l>0.6)return warm(x.l>0.88?0.22:0.32);return warm(0.85);} if(x.l>0.8)return rgb(x.h,Math.min(x.s,0.5)*0.6,0.28);return c;}
function solidOf(n){if(!n||!('fills' in n)||n.fills===figma.mixed)return null;const f=n.fills.find(p=>p.type==='SOLID'&&p.visible!==false&&(p.opacity??1)>0.6);return f?f.color:null;}
const FG=new Set(['TEXT','VECTOR','BOOLEAN_OPERATION','LINE','STAR','POLYGON']);
function bgLOf(n){let p=n.parent;while(p&&p.type!=='PAGE'){const c=solidOf(p);if(c)return hsl(c).l;if(p.type==='SECTION')break;p=p.parent;}return 0.08;}
function mapPaints(ps,fn){if(!ps||ps===figma.mixed||!ps.length)return ps;return ps.map(p=>{
 if(p.boundVariables&&p.boundVariables.color)return p;
 if(p.type==='SOLID'){if((p.opacity??1)<0.6&&hsl(p.color).l<0.3)return p;return Object.assign({},p,{color:fn(p.color)});}
 if(p.type&&p.type.startsWith('GRADIENT')&&!(p.boundVariables&&Object.keys(p.boundVariables).length))return Object.assign({},p,{gradientStops:p.gradientStops.map(s=>({position:s.position,color:Object.assign({},fn(s.color),{a:s.color.a})}))});
 return p;});}
function darken(root){const stack=[root];let n,count=0;
 while(stack.length){n=stack.pop();count++;
  const fg=FG.has(n.type);
  if('fills' in n&&n.fills!==figma.mixed&&n.fills.length){
   if(fg){const bl=bgLOf(n);n.fills=mapPaints(n.fills,c=>mapFg(c,bl));}
   else n.fills=mapPaints(n.fills,mapBg);}
  if(n.type==='TEXT'&&n.fills===figma.mixed){/* mixed text colours */const segs=n.getStyledTextSegments(['fills']);const bl=bgLOf(n);for(const s of segs){n.setRangeFills(s.start,s.end,mapPaints(s.fills,c=>mapFg(c,bl)));}}
  if('strokes' in n&&n.strokes.length){n.strokes=mapPaints(n.strokes,fg?(c=>mapFg(c,bgLOf(n))):mapStroke);}
  if('children' in n)for(const k of n.children)stack.push(k);}
 return count;}

const SKIP=/Notes|Note ·|PDF|Email|email|printable|superseded|Price lines|Read me/;
async function darkGroup(srcId,dstName,sectionFilter){
 const page=figma.currentPage;const src=await figma.getNodeByIdAsync(srcId);
 let dst=page.children.find(g=>g.name===dstName);
 if(!dst){dst=figma.createSection();page.appendChild(dst);dst.name=dstName;dst.x=0;dst.y=src.y;dst.resizeWithoutConstraints(src.width,src.height);}
 const cols=await figma.variables.getLocalVariableCollectionsAsync();
 const log=[];
 for(const s of src.children){if(s.type!=='SECTION')continue;if(sectionFilter&&!sectionFilter(s))continue;if(/superseded/.test(s.name))continue;
  const dn=s.name+' · dark';let ds=dst.children.find(x=>x.name===dn);if(ds)ds.remove();
  ds=figma.createSection();dst.appendChild(ds);ds.name=dn;ds.x=s.x;ds.y=s.y;ds.resizeWithoutConstraints(s.width,s.height);
  let n=0;
  for(const f of s.children){if(SKIP.test(f.name))continue;const c=f.clone();ds.appendChild(c);c.x=f.x;c.y=f.y;c.name=f.name+' · dark';
   for(const col of cols){const dm=col.modes.find(m=>m.name==='Dark');if(dm){try{c.setExplicitVariableModeForCollection(col,dm.modeId);}catch(e){}}}
   darken(c);n++;}
  log.push([ds.name.slice(0,30),n]);}
 dst.resizeWithoutConstraints(src.width,src.height);
 return log;}
