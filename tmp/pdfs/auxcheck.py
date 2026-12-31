from config import *
import pymupdf as pdf,unicodedata,difflib
d=pdf.open(next(Path().glob('Classical*by*')))
z=pdf.open('main.pdf')
def w(t):
 return re.findall('[a-z]{3,}',unicodedata.normalize('NFKD',re.sub('-\n','',t)).encode('ascii','ignore').decode().lower())
for f in list(starts)[:16]:
 s=Path(texfile(f)).read_text()
 s=' '.join(w(re.sub(r'\\[a-zA-Z]+|\$[^$]*\$',' ',s)))
 for line in (root/'prosediff').read_text().splitlines():
  n,l,tail=line.split(' ',2)
  if starts[f]<=int(n)<=ends[f]:
   a=tail.split('|')[0].strip().split()
   if not any(' '.join(a[k:k+min(4,len(a))]) in s for k in range(max(1,len(a)-3))):
    print('OCR',line)
for f in list(starts)[:15]:
 s=Path(texfile(f)).read_text()
 a=[];pg=[]
 for i in range(starts[f],ends[f]+1):
  b=w(d[i+9].get_text());a.extend(b);pg.extend([i]*len(b))
 lo=z.resolve_names()['original.'+str(starts[f]-9)]['page'];hi=z.resolve_names()['original.'+str(ends[f]-9)]['page']
 b=w(' '.join(z[i].get_text() for i in range(lo,hi+1)))
 for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
  if op=='equal' or j-i<6:continue
  print(pg[i],j-i,' '.join(a[i:j])[:100],'|',' '.join(b[k:l])[:55])
