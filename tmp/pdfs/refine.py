from convert import *
def joinpages(s):
 s=re.sub(r"(\w+)-\n(% Source PDF \d+\n\\origpage\{.*?\}%\n)((?:\\bookfig\{.*?\}\n+)?)([a-z]+)",r"\2\3\1\4",s)
 s=re.sub(r'([a-z,;])\n(% Source PDF \d+\n\\origpage\{.*?\}%\n)(\\bookfig\{.*?\}\n)\n([a-z])',r'\1\n\2\3\4',s)
 s=re.sub('"(.*?)"',lambda m:chr(96)*2+m[1]+"''",s)
 return re.sub(r'\n{3,}','\n\n',s)
def problems(s,nums):
 a,b=s.split(r'\derivations',1)
 b=re.sub(r'\\(?:begin|end)\{enumerate\}\n?','',b)
 lines=[]
 opened=0
 for l in b.splitlines():
  if l==r'\exercises' and opened:
   lines.append(r'\end{problem}'+'\n')
   opened=0
  if re.match(r'^(\d+\. |\\item (?:Consider a mechanical|Obtain the Lorentz|The Einstein|Show that the magnitude|To show that|Show that the space))',l):
   if opened: lines.append(r'\end{problem}'+'\n')
   num=next(nums)
   if l[0].isdigit():assert int(l.split('.')[0])==num,(num,l)
   lines.append(r'\begin{problem}{'+str(num)+'}')
   l=l.split(' ',1)[1]
   opened=1
  lines.append(l)
 return a+r'\derivations'+'\n'.join(lines)+'\n\\end{problem}\n'
def movefn(s,markers):
 fns=re.findall(r'^\\fn\{.*\}$',s,re.M)
 assert len(markers)==len(fns),(markers,fns)
 for m,fn in zip(markers,fns):
  assert m in s,m
  s=s.replace(fn+'\n','').replace(m,fn.replace(r'\textsuperscript{†}',''),1)
 return s.rstrip()+'\n'
