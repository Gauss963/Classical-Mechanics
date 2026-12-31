import difflib,re
from config import *
def norm(s):
 return re.sub('[^a-zA-Zα-ω0-9+=-]','',s.replace('3 ','').replace('\u0338=','').replace('¤',''))
for file in ('signs','digits','greek'):
 for s in (root/file).read_bytes().decode().split('\n'):
  info,txt=s.split(' : ',1);a,b=txt.split(' :: ')
  if file=='greek' and re.sub('[Α-Ω]','',info.split(' ',2)[-1]).split('|')[0].strip()==re.sub('[Α-Ω]','',info.split(' ',2)[-1]).split('|')[1].strip():continue
  if '̸=' in a or '≠' in b or ('3 ' in a and '×' in b and file=='digits'):continue
  c,d=norm(a),norm(b)
  if (c in d or d in c) and abs(len(c)-len(d))>5:continue
  score=difflib.SequenceMatcher(None,c,d).ratio()
  if score>.65 or (score>.48 and len(c)+len(d)<20):print(file[:1],info,re.sub('[\x00-\x1f]','',txt))
