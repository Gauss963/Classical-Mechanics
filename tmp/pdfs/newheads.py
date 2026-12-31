import fitz,sys
from PIL import Image
d=fitz.open(sys.argv[1])
a=Image.new('RGB',(1500,5*180),'white')
for i,n in enumerate([p for l,t,p in d.get_toc() if l==1][1:16]):
 p=d[n-1]
 pix=p.get_pixmap(clip=fitz.Rect(50,60,550,240))
 a.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(i%3*500,i//3*180))
a.save('tmp/pdfs/newh.png')
