from config import *
from bs4 import BeautifulSoup,NavigableString
import sys
def tex(s):
 for a,b in [('§',r'\S{}'),('–','--'),('—','---'),('…',r'\dots{}'),('&',r'\&'),('%',r'\%'),('#',r'\#'),('ﬁ','fi'),('ﬂ','fl'),('−','-'),('′',"'"),('\xad',''),('°',r'\textdegree{}'),('×',r'\(\times\)'),('\u00a0',' ')]:s=s.replace(a,b)
 s=re.sub(r'\b(i\.e\.|e\.g\.|cf\.|Fig\.|Figs\.|Eq\.|Eqs\.|Table|Chapter|Appendix|Example|Section|Theorem) (?=[0-9A-Z])',r'\1~',s)
 return s
def eq(s):
 s=s.strip().replace('−','-').replace('′',"'").replace('⋅',r'\cdot ').replace('×',r'\times ').replace('…',r'\dots ')
 for k,v in [('grad',r'\nabla '),('curl',r'\nabla\times '),('div',r'\nabla\cdot ')]:
  s=re.sub(r'(?:\\(?:operatorname|text|mathrm|mathbf)\{\s*'+k+r'\s*\}|(?<![a-zA-Z])\\?'+k+r'(?![a-zA-Z]))',lambda m:v,s)
 s=re.sub(r'\\(?:text|operatorname|mathrm)\{\s*(sin|cos|tan|cot|log|exp|lim|max|min|ln|tanh|sinh|cosh|det)\s*\}',r'\\\1 ',s)
 s=re.sub(r'\\(?:mathbf|boldsymbol)\{(\\[a-zA-Z]+)\}',r'\\bvec{\1}',s)
 s=s.replace(r'\mathbf{',r'\vect{').replace(r'\boldsymbol{',r'\bvec{')
 s=re.sub(r'\\(?:mathrm|text)\{\s*d\s*\}',r'\\dd ',s)
 s=re.sub(r'(?<![A-Za-z\\_])d(?= *([a-zA-Z]\b|[^(]?\^[1234]|\(|\\(?:Omega|Phi|rho|varphi|phi|tau|omega|alpha|theta|sigma|lambda|chi|xi|psi|gamma|kappa|eta|beta|pi|nu|mu|ell|zeta|epsilon|vect|bvec|dot|bar|hat|tilde|left|ln)\b))',r'\\dd ',s)
 s=s.replace(r'\frac{d}',r'\frac{\dd}').replace(r'\frac{d^',r'\frac{\dd^')
 s=re.sub(r'\s*(?:\\(?:quad|qquad|hfill|;|,)\s*)*\(([0-9AB]+\.\d+[a-z]*\'*)\)$',r' \\eqn{\1}',s)
 s=s.replace(r'\tag{',r'\eqn{')
 return s.strip()
def span(t):
 if isinstance(t,NavigableString):return tex(str(t))
 if t.name=='br':return ' '
 if t.name=='math':
  e=eq(t.get_text())
  if t.get('display')=='block':
   if r'\\' in e and r'\begin' not in e:
    a,sep,b=e.partition(r'\tag')
    e=r'\begin{gathered} '+a+r' \end{gathered}'+sep+b
   return '\\begin{equation'+('' if r'\eqn{' in e else '*')+'}\n'+e+'\n\\end{equation'+('' if r'\eqn{' in e else '*')+'}'
  return '$'+e+'$' if e else ''
 s=''.join(span(a) for a in t.children).strip()
 if not s:return ''
 if t.name=='i':return r'\emph{'+s+'}'
 if t.name=='b':
  if s.isalpha() and len(s)==1:return r'$\mathbf{'+s+'}$'
  return r'\textbf{'+s+'}'
 if t.name in ('sup','sub'):return r'\text'+('superscript' if t.name=='sup' else 'subscript')+'{'+s+'}'
 if t.name=='li':return r'\item '+re.sub(r'^\d+\. +','',s.lstrip('• '))+'\n'
 if t.name in ('ol','ul'):
  typ='itemize' if '•' in t.get_text() else 'enumerate'
  return '\\begin{'+typ+'}\n'+s+'\n\\end{'+typ+'}'
 if t.name=='p':return s+'\n\n'
 if t.name=='tr':return ' & '.join(span(e) for e in t.find_all(['td','th']))+r' \\'+'\n'
 if t.name=='table':
  count=max((len(row.find_all(['td','th'])) for row in t.find_all('tr')),default=1)
  return '\\begin{tabular}{'+'c'*count+'}\n'+s+'\n\\end{tabular}'
 return s
def title(s):
 if s.isupper():
  s=s.title()
  for k in ['In','With','Of','From','To','For','At','And','The','A','An','On','By','Or','As','Using']:
   s=s.replace(' '+k+' ',' '+k.lower()+' ')
  s=s.replace('One-Dimensional','One-Dimensional')
 return s
def links(s):
 def ref(m):
  k=m[1];v=m[2];cmd={'F':'fr','T':'tr','S':'sr','C':'chr'}[k[0]]
  return k+'~\\'+cmd+'{'+v+'}'
 s=re.sub(r'\b(Fig\.|Figure|Table|Section|Chapter|Sec\.)[ ~]([0-9AB]+(?:\.\d+)?)(?!\d)',ref,s)
 s=re.sub(r'(?<![0-9$])\(([0-9AB]+\.\d+[a-z]*\'*)\)',r'\\er{\1}',s)
 s=re.sub(r'(?<=Eq\.) (?=\\er)', '~',s)
 return s.replace('“',chr(96)*2).replace('”',"''").replace('’',"'").replace('‘',chr(96))
def page(i,c):
 raw=(root/'pages'/f'{i:03}.html').read_text()
 if not raw.rstrip().endswith('</div>'):print(i,'TRUNCATED:',raw[-48:])
 d=BeautifulSoup(raw,'html.parser')
 body=[]
 if i==starts[c]:body.append(r'\chap{'+titles[c]+'}{'+titles[c]+'}' if c in [*map(str,range(7,14)),'A','B'] else r'\unchapter{'+titles[c]+'}')
 body.append(r'\origpage{'+str(folio(i))+'}%')
 for b in d.find_all('div'):
  lab=b.get('data-label','')
  if lab in ('Page-Header','Page-Footer'):continue
  s=span(b).strip()
  if lab in ('Figure','Diagram','Image','Picture','Footnote','Table','Caption'):print(i,lab,b.get('data-bbox'),s[:85])
  if not s:continue
  flat=re.sub(r'\\textbf\{([^{}]+)\}',r'\1',s).replace('~',' ').replace('■','').strip()
  if m:=re.match(r'FIGURE\s*([0-9AB]+\.\d+[a-z]?)\.?\s*(.*)',flat,re.S):
   s=r'\bookfig{'+m[1]+'}{'+links(m[2])+'}'
  elif lab in ('Section-Header','Title'):
   if m:=re.match(r'([0-9AB]+\.\d+)\s+(.*)',flat,re.S):
    name=' '.join(m[2].split())
    s=r'\sect{'+title(name)+'}{'+name+'}'
   elif i==starts[c] and len(body)==2:continue
   elif flat in ('DERIVATIONS','EXERCISES'):s='\\'+flat.lower()
   else:s=r'\subsection*{'+flat+'}'
   print(i,lab,s[:90])
  elif lab=='Footnote':s=r'\fn{'+links(s.lstrip('*† '))+'}'
  else:s=links(s)
  body.append(s)
 out=''
 for s in body:
  if out and not (s.startswith((r'\begin',r'\origpage')) or out.endswith((r'\end{equation}',r'\end{equation*}',r'\end{itemize}','%'))):out+='\n'
  out+='\n'+s
 return '% Source PDF '+str(i)+out+'\n'
if __name__=='__main__':
 c=sys.argv[1];text=''
 for i in range(starts[c],ends[c]+1):
  if not (root/'pages'/f'{i:03}.html').exists():break
  text+=page(i,c)
 (root/texfile(c)).write_text(text)
 print(c,'through',text.split('% Source PDF ')[-1].split('\n')[0])
