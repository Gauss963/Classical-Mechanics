from pathlib import Path
import numpy as np,cv2
# Thin connected traces, then sample centre lines. Use centroids for isolated marks.
def thin(a):
 while True:
  count=a.sum()
  for k in [0,1]:
   b=[np.roll(a,d,(0,1)) for d in [(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1),(0,1),(1,1)]]
   n=sum(b);cross=sum((1-x)*y for x,y in zip(b,b[1:]+b[:1]))
   N,E,S,W=b[::2]
   mask=N*E*(S if k==0 else W)+S*W*(E if k==0 else N)
   a[(n>=2)&(n<=6)&(cross==1)&(mask==0)]=0
  if count==a.sum():return a
for n in [522,523]:
 a=cv2.imread('tmp/pdfs/f%d.png'%n,0)<148
 if n==522:
  a[:48]=a[1194:]=0;a[:,:70]=a[:,1217:]=0
  a[609:670,626:683]=0
  x0,y0,x1,y1=54,1207,1232,35
 else:
  a[:37]=a[1219:]=0;a[:,:66]=a[:,1279:]=0
  x0,y0,x1,y1=51,1232,1293,23
 k,m,b,c=cv2.connectedComponentsWithStats(a.astype(np.uint8))
 def coord(u,v):
  x=(u-x0)/(x1-x0);y=(v-y0)/(y1-y0)
  return (x*2-1,y*2-1) if n==522 else (.52+.1*x,.10+.1*y)
 points=[]
 for i,(_,_,w,h,num) in enumerate(b[1:],1):
  x,y=coord(*c[i])
  if n==522 and abs(y-.7829*x)<.005 and max(w,h)<18:continue
  if max(w,h)<9 or num<19:
   points.append((x,y,0))
  else:
   h0,v0=b[i,:2]
   yl,xl=np.nonzero(thin(np.pad((m[v0:v0+h,h0:h0+w]==i).astype(np.uint8),2)))
   for u,v in zip(xl-2+h0,yl-2+v0):
    x,y=coord(u,v)
    points.append((x,y,1 if num>4800 or (n==522 and num>500) else 0))
 suffix='ab'[n-522]
 np.savetxt('tools/islands-'+suffix+'.csv',points,fmt='%.6f,%.6f,%d',header='x,y,continuous')
 print(n,len(points))
