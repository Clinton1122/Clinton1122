(function(){
 var routes={},hot=false,frame=document.querySelector('.fig-frame');
 function norm(t){return (t||'').replace(/\s+/g,' ').trim().replace(/\s*\d+$/,'');}
 function match(el){var t=norm(el.textContent);if(!t||t.length>80)return null;
  for(var k in routes){if(t===k)return routes[k];}
  for(var k in routes){if(k.length>7&&t.indexOf(k)===0&&t.length<k.length+40)return routes[k];}return null;}
 function targets(){var out=[];document.querySelectorAll('.fig-frame *').forEach(function(el){if(el.children.length>3)return;var r=match(el);if(r&&!(el.parentElement&&match(el.parentElement)===r&&el.parentElement.children.length<=3&&el.parentElement!==frame))out.push(el);});return out;}
 function mark(){document.querySelectorAll('.proto-hot').forEach(function(e){e.classList.remove('proto-hot')});if(hot)targets().forEach(function(e){e.classList.add('proto-hot')});}
 document.addEventListener('click',function(e){var el=e.target;for(var i=0;i<7&&el&&el!==document.body;i++,el=el.parentElement){var r=match(el);if(r){e.preventDefault();parent.postMessage({go:r},'*');return;}}parent.postMessage({miss:true},'*');});
 window.addEventListener('message',function(e){var d=e.data||{};if(d.routes){routes=d.routes;}if('dark' in d){frame.classList.toggle('dk',!!d.dark);}if('hot' in d){hot=!!d.hot;}mark();});
 function size(){parent.postMessage({size:[Math.ceil(frame.offsetWidth),Math.ceil(Math.max(frame.offsetHeight,frame.scrollHeight))]},'*');}
 window.addEventListener('load',function(){size();setTimeout(size,400);});if(window.ResizeObserver)new ResizeObserver(size).observe(frame);if(document.fonts)document.fonts.ready.then(size);
 parent.postMessage({ready:true},'*');
})();
