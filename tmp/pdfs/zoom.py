from show import *
import re
ims=[]
for a in sys.argv[1:]:
 n,k=a.split(':')
 t=(q/f'pages/{int(n):03}.html').read_text()
 for m in re.finditer('<div data-bbox="(.*?)" data-label="(.*?)">(.*?)</div>',t,re.S):
  if '('+k+')' not in m[3] or m[2] in ('Text','Footnote'):continue
  x,y,r,b=map(int,m[1].split())
  im=Image.open(f'proof/old/{int(n):03}.jpg')
  im=im.crop((int(x*.001*im.width)-25,int(y*.001*im.height)-12,int(r*.001*im.width)+10,int(b*.001*im.height)+12))
  ims.append(im)
if ims:
 sh=Image.new('L',(max(i.width for i in ims),sum(i.height+4 for i in ims)),240);y=0
 for im in ims:sh.paste(im,(0,y));y+=im.height+4
 sh.save(q/'zoom.png')
else:raise ValueError
