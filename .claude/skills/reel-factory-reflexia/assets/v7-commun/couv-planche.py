# usage: python3 couv-planche.py <dir> <titre>
import sys,os
from PIL import Image,ImageDraw,ImageFont
d,titre=sys.argv[1],sys.argv[2]
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',s)
opts=sorted(f for f in os.listdir(d) if f.startswith('option-') and f.endswith('.png'))
cw=540;ch=960;W=len(opts)*(cw+40)+40
H=120+ch+40+405+40+300+80
P=Image.new('RGB',(W,H),'#ECEAF2');g=ImageDraw.Draw(P)
g.text((40,36),titre,fill='#16151A',font=F(44))
for i,f in enumerate(opts):
  im=Image.open(os.path.join(d,f)).convert('RGB');x=40+i*(cw+40)
  P.paste(im.resize((cw,ch)),(x,120));g.text((x,120+ch+4),f'Option {i+1}',fill='#16151A',font=F(30))
  c=im.crop((0,240,1080,1680)).resize((cw,720)) # recadrage 3:4
  c=c.resize((303,405));P.paste(c,(x,120+ch+50));g.text((x+315,120+ch+60),'3:4',fill='#555',font=F(26))
  t=im.resize((169,300));P.paste(t,(x,120+ch+50+405+40));g.text((x+180,120+ch+50+405+50),'300 px',fill='#555',font=F(26))
P.save(os.path.join(d,'planche-couvertures.png'))
