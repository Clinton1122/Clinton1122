// Real overflow check: non-SVG elements sticking out of their frame, plus text clipped by its box.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.setViewportSize({width:1960,height:1200});
await p.goto('file://'+__dirname+'/'+process.argv[2]+'-built.html');await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.fig-frame')].map(f=>{const r=f.getBoundingClientRect();
const bad=[...f.querySelectorAll('*')].filter(e=>!(e instanceof SVGElement)&&!e.closest('svg')).filter(e=>{const q=e.getBoundingClientRect();if(!q.width)return false;const cs=getComputedStyle(e);if(cs.position==='absolute'&&q.width<=1)return false;return q.right>r.right+1||q.left<r.left-1||(e.scrollWidth>e.clientWidth+2&&cs.overflow!=='visible'&&e.clientWidth>0)}).slice(0,4).map(e=>(e.className||e.tagName)+':'+e.textContent.trim().slice(0,30));
return f.id+(bad.length?' BAD '+bad.join(' | '):' ok')}).join('\n')));await b.close();})();
