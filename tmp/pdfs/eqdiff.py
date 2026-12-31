from config import *
import html,difflib
def norm(s):
 for name,xy in [('odd','dd2'),('od','dd'),('pdd','pp2'),('pd','pp'),('pdm','pp2')]:
  s=re.sub(r'\\'+name+r'\{((?:[^{}]|\{[^{}]*\})*)\}\{([^{}]*)\}',lambda m:xy[0]+xy[2:]+m[1]+xy[1]+m[2]+xy[2:],s)
 s=re.sub(r'\\(?:small|bigg|Bigg|big|Big|left|right|text|rm|hspace|bm|boldsymbol|vect|bvec|mat(?:h(?:rm|bf|it|cal|sf))?|[td]?frac|,|!|;|:|displaystyle|cdot|quad|qquad|limits|begin|end|aligned|split|matrix|pmatrix|bmatrix|substack|textstyle|\\)\b?', '',s.replace(r'\dd ', 'd ').replace(r'\partial','p').replace(r'\half','12')) if False else s
 s=s.replace(r'\dd','d').replace(r'\partial','p').replace(r'\half','12').replace(r'\ee','e').replace(r'\ii','i')
 s=re.sub(r'\\(?:small|bigg|Bigg|big|Big|left|right|text|rm|hspace|bm|boldsymbol|vect|bvec|mat(?:h(?:rm|bf|it|cal|sf))?|[td]?frac|displaystyle|cdot|quad|qquad|limits|begin|end|aligned|split|matrix|pmatrix|bmatrix|substack|textstyle)\b','',s)
 s=re.sub('aligned|split|[bpv]?matrix|gathered|array|substack|equation|textstyle|displaymath','',s)
 return re.sub(r"[^a-zA-Z0-9_+^='<>/-]",'',s)
out=[];miss=[];shift=[]
for c in list(starts)[:15]:
 s=Path(texfile(c)).read_text()
 for i in range(starts[c],ends[c]+1):
  t=html.unescape((root/f'pages/{i:03}.html').read_text())
  for m in re.finditer(r'<math display="block">(.*?)\(([AB\d]+\.\d+[a-z\']*)\)\s*[.,;]?\s*</math>',t):
   a,n=m.groups()
   b=re.search(r'\\eqn\{'+re.escape(n)+r'\}',s)
   if not b:miss.append((i,n));continue
   line=s[:b.start()]
   scan=int(re.findall(r'\\origpage\{(\d+)\}',line)[-1])+9
   if scan!=i:shift.append((i,n,scan))
   line=re.split(r'\\begin\{(?:equation|align|gather)\}\s*|\\eqn\{[^}]+\}',line)[-1].strip()
   if norm(line)!=norm(a):
    out.append(f'{i} {n} {norm(a)} | {norm(line)}')
(root/'diffeq').write_text('\n'.join(out))
print('mismatch',len(out),'missing',miss,'shift',shift)
