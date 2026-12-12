# A1.2 phone: overview while loading, with one card that failed to load.
import os
D=os.path.dirname(os.path.abspath(__file__))
P={'__file__':os.path.join(D,'gen_aph.py')};src=open(os.path.join(D,'gen_aph.py')).read();exec(src.split('# ---- A1.1')[0],P)
CSSX=src.split("CSSX='''")[1].split("'''")[0];K=P['K'];A=K['A']
sk=lambda w,h=12:f'<i class="sk" style="width:{w};height:{h}px"></i>'
cardsk='<div class="xs">'+sk('60%')+sk('50%',22)+sk('80%')+'</div>'
fail='<div class="xs fail"><small>Owed to partners</small><b style="font-size:15px">Couldn\'t load</b><span>The wallet service didn\'t answer.</span><span class="lnk" style="font-size:13px;color:var(--ink)">Try again</span></div>'
body=P['T']('Overview','<i class="sk" style="width:90%;height:14px;display:block;margin-top:8px"></i><i class="sk" style="width:60%;height:14px;display:block;margin-top:6px"></i>')+'<div class="xsg">'+cardsk*3+fail+cardsk*2+'</div>'+P['h2']('Needs a decision')+'<div class="xc">'+(sk('70%')+sk('45%'))*3+'</div>'+'<p class="xn">Each card loads on its own. One that fails says so and can be retried, without blocking the rest of the page.</p>'
F=[K['phone']('z1','A1.2 · Overview · loading, one card failed · phone',P['scr'](body))]
CSS='<style>.sk{display:block;border-radius:6px;background:linear-gradient(90deg,#EEEBE7,#F6F4F1,#EEEBE7);margin-top:6px}.xs.fail{border-color:#F5DFA3;background:#FFFBEB}.xs.fail span{color:var(--body)}.xc .sk{margin-top:8px}</style>'
open(os.path.join(D,'a12.html'),'w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>A1.2</title><!--V2CSS--><!--PCSS-->'+A['CSS']+K['CSSK']+P['CSSM']+'<style>'+CSSX.replace('<style>','').replace('</style>','')+'</style>'+CSS+'</head><body><!--SPRITE-->'+K['UPI']+''.join(F)+'</body></html>');print('ok')
