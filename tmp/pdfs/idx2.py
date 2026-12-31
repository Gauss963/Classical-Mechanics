from indexscan import *
from concurrent.futures import ThreadPoolExecutor
import subprocess
def task(i):
 im=cv2.imread(f'proof/old/{i}.jpg',0)
 cols=scan(i)
 out=[]
 for n,c in enumerate(cols):
  x=min(k[0] for k in c);z=c[0][1]
  l=[0,round((x+cols[0][-1][0])/2)]
  if n!=0:
   x0=max(v[0]+v[2] for v in cols[n-1])
   left=(x0+x)//2
  else:left=0
  right=(max(v[0]+v[2] for v in c)+min(v[0] for v in cols[n+1]))//2 if n!=2 else 1320
  a=im[z-10:c[-1][1]+c[-1][3]+10,left:right]
  path=q/f'idx{i}-{n}'
  cv2.imwrite(str(path)+'.png',a)
  s=subprocess.check_output(['tesseract',str(path)+'.png','stdout','--psm','6'],stderr=subprocess.DEVNULL).decode()
  out.extend([v.strip() for v in s.splitlines() if v.strip()])
 (q/f'u{i}').write_text('\n'.join(out))
with ThreadPoolExecutor(3) as pool:list(pool.map(task,range(634,648)))
