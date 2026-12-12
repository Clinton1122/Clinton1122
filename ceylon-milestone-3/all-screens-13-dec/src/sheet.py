# Contact sheet: phone shots side by side, cropped to a max height, scaled.
import sys
from PIL import Image
out,maxh,scale=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);files=sys.argv[4:]
ims=[Image.open(f) for f in files];ims=[i.crop((0,0,i.width,min(i.height,maxh))) for i in ims]
W=sum(i.width for i in ims)+20*(len(ims)-1);H=max(i.height for i in ims)
s=Image.new('RGB',(W,H),'white');x=0
for i in ims:s.paste(i,(x,0));x+=i.width+20
s=s.resize((int(W*scale),int(H*scale)));s.save(out)
