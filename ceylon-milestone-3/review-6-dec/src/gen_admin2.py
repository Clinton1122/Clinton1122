# Akila 6 Dec, comment 02: older admin screens move from top tabs to the admin sidebar (same as A1).
import os,re
D=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(D,'gen_nav.py')).read().split('G=[]')[0]
exec(src)
s=open(os.path.join(D,'adminx.html')).read()
head,body=s.split('<body>',1)
ON={'a1':'Refunds and cancellations','a3':'Refunds and cancellations','a4':'Refunds and cancellations','a5':'Policies','a6':'Refunds and cancellations'}
chunks=re.split(r'(?=<div class="fig-frame)',body)
out=[]
hdre=re.compile(r'<div class="hd px-a">.*?</div><div class="band px-a"><div class="tray">.*?</div></div>',re.S)
for c in chunks:
    m=re.match(r'<div class="fig-frame[^"]*" id="(\w+)"',c)
    if not m or m.group(1) not in ON: continue
    fid=m.group(1)
    side=nav(AN,ON[fid],'Admin',('AL','Akila Liyanage'),'Admin')
    c=hdre.sub(lambda _:'<div class="shell">'+side+'<div class="mainc">'+topb.format(t='12:10 PM'),c,1)
    # close shell before the frame's own closing div
    c=re.sub(r'(?s)</div>(\s*(?:<!--.*?-->\s*)*)$',lambda mm:'</div></div></div>'+mm.group(1),c.rstrip()+'\n',1)
    c=c.replace('<!-- ','\n<!-- ')
    out.append(c)
extra='''<style>.mainc .px-a{padding-left:32px!important;padding-right:32px!important}.shell{min-height:inherit}
.fig-frame#a4 .shell{height:960px}</style>'''
html=head.replace('</head>',CSSN+extra+'</head>')+'<body>'+body.split('<div class="fig-frame')[0]+''.join(out)+'</body></html>'
open(os.path.join(D,'admin2.html'),'w').write(html);print('ok',len(out))
