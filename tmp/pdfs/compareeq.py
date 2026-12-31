import pymupdf as fitz,re,glob,unicodedata,csv,collections
a=fitz.open(glob.glob('Classical*by*')[0]);b=fitz.open('main.pdf')
def eqs(d,i,threshold):
 p=d[i-1]
 lines=[];last=0
 for l in p.get_text('blocks'):
  t=unicodedata.normalize('NFKC',l[4]).translate(str.maketrans('−’′–','-\'\'-'))
  if l[0] < p.rect.width*.18 and re.search(r'\b[a-zA-Z]{4,}\b',t):
   lines=[];last=l[3];continue
  if l[1]>last+10:lines=[]
  last=max(last,l[3]);lines+=[t]
  m=re.search(r"\(([AB\d]+\.\d+[a-d']*)\)\s*$",t)
  if m and l[2] > threshold:
   yield m[1],''.join(lines)[:-(len(m[0]))].replace('\n','').strip()
   lines=[]
def signs(t):return ''.join(sorted(re.findall('[-+=±]',t)))
def digits(t):return ''.join(sorted(re.findall('[0-9]',t)))
def greek(t):return ''.join(sorted(re.findall('[α-ωΑ-Ω]',t.replace('φ','ϕ').replace('ε','ϵ'))))
def collect(d,lo,hi,t):
 out={}
 for i in range(lo,hi):
  for k,v in eqs(d,i,t):out.setdefault(k,(i,v))
 return out
x=collect(a,20,636,390);y=collect(b,11,len(b),500)
for f in (signs,digits,greek):
 lines=[]
 for k,(i,v) in x.items():
  if k in y:
   j,u=y[k]
   if f(v)!=f(u) and len(v)<160 and len(u)<160:lines.append(f'{i-10} {k} {f(v)} | {f(u)} : {v} :: {u}')
 print(f.__name__,len(x),len(y),len(lines))
 open('tmp/pdfs/'+f.__name__,'w').write('\n'.join(lines))
