from refine import *
def lines(c):
 return ['']+(root/texfile(c)).read_text().splitlines()
def finish(s):
 s=joinpages(s)
 s=re.sub(r' ?% Source PDF ',r'% Source PDF ',s)
 s=re.sub(r'([^\n])% Source PDF ',r'\1\n% Source PDF ',s)
 s=re.sub(r'\n+\s*\\end{problem}',r'\n\\end{problem}',s)
 s=re.sub(r'(\w)\'S ',r"\1's ",s)
 s=re.sub(r'\b(Eqs?\.|Equations?|Figs?\.) (?=\\(?:er|fr)\{)',r'\1~',s)
 s=re.sub(r'(?<=Eq\.~)([0-9]+\.\d+)(?!\d)',r'\\er{\1}',s)
 return s.strip()+'\n'
def initprobs(s,limit=1):
 a,b=s.split(r'\derivations' if limit else r'\exercises',1)
 b=re.sub(r'^(?=\d+\. |\\exercises)',r'\\end{problem}\n\n',b,flags=re.M).replace(r'\end{problem}'+'\n\n','',1)
 b=re.sub(r'(\\exercises\s*)\\end\{problem\}\n+',r'\1',b)
 b=re.sub(r'^(\d+)\. +',r'\\begin{problem}{\1}\n',b,flags=re.M)
 return a+(r'\derivations' if limit else r'\exercises')+b.rstrip()+'\n\\end{problem}\n'
def fig(k):
 return '\n\\begin{center}\\input{figures/fig'+k+'}\\end{center}\n'
def fn(l,f,k='*'):
 assert k in l
 return l.replace(k,f.replace(r'\textsuperscript{†}',''))
def edited(a,dels,changes):
 for i in dels:a[i]=''
 for i,b in changes.items():
  if isinstance(b,str):a[i]=b
  else:
   for k,v in b.items():
    if k not in a[i]:print('Missing',i,k)
    a[i]=a[i].replace(k,v)
 return '\n'.join(x for x in a if x!='\x00')
def tidy(s):
 s=re.sub(r'([-,a-z])\n+(% Source PDF \d+\n\\origpage\{\d+\}%\n)([a-z])',r'\1\n\2\3',s)
 s=re.sub(r'(% Source PDF \d+\n\\origpage\{\d+\}%\n)\\end\{problem\}\n+',r'\\end{problem}\n\n\1',s)
 s=re.sub(r'\n\n+(?=\\begin\{equation)', '\n',s)
 s=re.sub(r'(?<![\\a-zA-Z])d([A-Za-z])(?=_)',r'\\dd \1',s)
 return joinpages(s).replace(' % Source PDF','\n% Source PDF')
