from config import *
import pymupdf as pdf,unicodedata,difflib
d=pdf.open(next(Path().glob('Classical*by*')))
z=pdf.open('main.pdf')
def w(t):
 return re.findall('[a-z]{3,}',unicodedata.normalize('NFKD',re.sub('-\n','',t)).encode('ascii','ignore').decode().lower())
for f in list(starts)[:15]:
 s=Path(texfile(f)).read_text()
 a=[];pg=[]
 for i in range(starts[f],ends[f]+1):
  b=w(d[i+9].get_text());a.extend(b);pg.extend([i]*len(b))
 lo=z.resolve_names()['original.'+str(starts[f]-9)]['page'];hi=z.resolve_names()['original.'+str(ends[f]-9)]['page']
 b=w(' '.join(z[i].get_text() for i in range(lo,min(hi+2,len(z)))))
 c=w(re.sub(r'\\[a-zA-Z]+|\$[^$]*\$',' ',s))
 triples=set(zip(b,b[1:],b[2:]))|set(zip(c,c[1:],c[2:]))
 gaps=0
 for i,v in enumerate(zip(a,a[1:],a[2:])):
  if v in triples:
   if gaps>=6:print(pg[i-gaps],gaps,' '.join(a[i-gaps:i+2])[:140])
   gaps=0
  else:gaps+=1
