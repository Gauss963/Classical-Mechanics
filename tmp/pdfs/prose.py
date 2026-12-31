from config import *
from difflib import SequenceMatcher
import bs4,html,unicodedata
def words(s):
 s=unicodedata.normalize('NFKD',s.replace('ﬁ','fi').replace('ﬀ','ff')).encode('ascii','ignore').decode().lower()
 return re.findall('[a-z]{3,}',s)
output=[]
for c in list(starts)[:16]:
 t='';ids=[]
 for n in range(starts[c],ends[c]+1):
  if n==22:continue
  raw=(root/f'pages/{n:03}.html').read_text()
  h=bs4.BeautifulSoup(raw,'html.parser')
  for node in h.find_all('math'):node.decompose()
  for node in h.find_all('div'):
   if node.get('data-label') not in ('Text','List-Item','Footnote','Caption','Section-Header'):continue
   x=node.get_text()
   ids.extend([n]*len(words(x)));t+=' '+x
 s=Path(texfile(c)).read_text()
 s=re.sub(r'\\begin\{(?:equation|align|gather|figure|table|tabularx)\*?\}.*?\\end\{(?:equation|align|gather|figure|table|tabularx)\*?\}|\$[^$]*\$|%[^\n]*|\\[a-zA-Z]+',' ',s,flags=re.S)
 a=words(t);b=words(s)
 matches=SequenceMatcher(None,a,b,autojunk=False)
 for op,i,j,k,l in matches.get_opcodes():
  if op=='equal' or j-i<4:continue
  output.append(f"{ids[i]} {j-i} {' '.join(a[i:j])[:140]} | {' '.join(b[k:l])[:50]}")
(root/'prosediff').write_text('\n'.join(output))
print(len(output))
