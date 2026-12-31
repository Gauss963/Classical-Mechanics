from indexscan import *
from difflib import SequenceMatcher as SM
from collections import Counter
from unicodedata import normalize
def norm(t):
 return re.sub(r'[^a-z0-9]','',normalize('NFD',t.lower()))
def data(i):
 a=txt(i)
 b=(q/f'u{i}').read_text().splitlines()
 c=scan(i)
 d=[(x-min(v[0] for v in col),y,w) for col in c for x,y,w,h in col]
 assert len(b)==len(d)
 sa,sb=[''.join(map(norm,t)) for t in (a,b)]
 k={l+j:r+j for l,r,m in SM(None,sa,sb,autojunk=False).get_matching_blocks() for j in range(m)}
 e=np.cumsum([len(norm(x)) for x in b])
 pos=0;r=[]
 for j,t in enumerate(a):
  m=[k[z] for z in range(pos,pos+len(norm(t))) if z in k]
  if not m:print('bad',i,t);m=[pos]
  n=np.searchsorted(e,min(m),side='right')
  r.append((n,t))
  pos+=len(norm(t))
 for j,(n,t) in enumerate(r):
  m=r[j+1][0] if j+1<len(r) else len(d)
  u=' '.join(b[n:m])
  x,y,w=d[n]
  if norm(t)!=norm(u) and (re.findall('[0-9]+',t)!=re.findall('[0-9]+',u) or SM(None,norm(t),norm(u)).ratio()<.84): print(i,j,n,t,' | ',u)
  yield round(x/24),t,x,y
if __name__=='__main__':
 for i in range(634,648):
  a=list(data(i))
  print(i,Counter(v[2] for v in a).most_common(9))
  (q/f'w{i}').write_text('\n'.join(f'{j} {x} {" "*d*2}{s}' for j,(d,s,x,y) in enumerate(a))+'\n')
