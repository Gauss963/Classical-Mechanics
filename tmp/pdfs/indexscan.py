from bs4 import BeautifulSoup as BS
import re,cv2,numpy as np,fitz
from pathlib import Path
q=Path('tmp/pdfs')
def txt(i):
 h=BS((q/f'pages/{i}.html').read_text(),'html.parser')
 for b in h.select('[data-label="Page-Header"], [data-label="Page-Footer"],[data-label=Image], h1'):b.decompose()
 for b in h.select('br'):b.replace_with('\n')
 for b in h.select('li,p,div'):b.insert_before('\n');b.insert_after('\n')
 if h.table:
  a=[r.select('td') for r in h.select('tr')]
  s='\n'.join(t.text for col in zip(*a) for t in col)
 else:s=h.text
 return [' '.join(s.split()) for s in s.splitlines() if s.strip()]
def intervals(x,g=1):
 a=np.where(x)[0]
 return [(v[0],v[-1]+1) for v in np.split(a,np.where(np.diff(a)>g)[0]+1) if len(v)>0]
def scan(i):
 im=cv2.imread(f'proof/old/{i}.jpg',0)
 y0=420 if i==634 else 163
 mask=(im<160).astype(int);mask[:y0]=0;mask[1646:]=0
 if i==647:mask[1350:,900:]=0
 # find column boundaries
 w=mask.sum(0)
 runs=intervals(w>12,6)
 cuts=[0]+[(l+r)//2 for (_,l),(r,_) in zip(runs,runs[1:]) if r-l>24 and l>300 and r<1030]+[1320]
 def splitcol(x1,x2):
  m=mask[:,x1:x2];a=[]
  for top,end in intervals(m.sum(1)>2,3):
   if end-top<9:continue
   z=np.where(m[top:end].sum(0)>1)[0]
   a.append((int(z[0]+x1),int(top),int(z[-1]+1-z[0]),int(end-top)))
  return a
 return [splitcol(x,y) for x,y in zip(cuts,cuts[1:])]
if __name__=='__main__':
 for i in range(634,648):
  a=txt(i);b=scan(i); print(i,len(a),[len(c) for c in b],[min(v[0] for v in c) for c in b],[(k[1],k[3]) for c in b for k in c if k[3]>29][:5],a[:1],a[-1:])
  (q/f't{i}').write_text('\n'.join(a)+'\n')
