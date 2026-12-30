from show import *
import numpy as np
def collect(ns,w=710,cols=2):
 ims=[]
 for n in ns:
  im=Image.open(f'proof/old/{n:03}.jpg').convert('L')
  ar=np.asarray(im)
  yy,xx=np.where(ar[146:-70]<125)
  if len(xx)==0:continue
  lo,hi=np.where((ar[150:-70]<154).sum(0)>7)[0][[0,-1]]
  a=im.crop((max(0,lo-13),140,min(hi+14,im.width),min(yy.max()+168,im.height)))
  a=a.resize((w,round(w*a.height/a.width)))
  ims.append(a)
 rowh=[max(im.height for im in ims[j:j+cols])+5 for j in range(0,len(ims),cols)]
 m=Image.new('L',((w+8)*cols,sum(rowh)),176)
 for i,im in enumerate(ims):
  m.paste(im,(i%cols*(w+8),sum(rowh[:i//cols])))
 m.save(q/'crop.png')
if __name__=='__main__':collect(list(map(int,sys.argv[3:])),*map(int,sys.argv[1:3]))
