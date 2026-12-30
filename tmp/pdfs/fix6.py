from pathlib import Path
import re
for p in sorted(Path().glob('chapter[1-6].tex'))+sorted(Path('figures').glob('fig[1-6]-*.tex')):
 s=p.read_text()
 changed=re.sub(r'(?<![a-zA-Z\\])d(?=(?:[txysVqWrzAuGalE]|\\(?:vect|phi|theta|left|alpha|ln|vartheta|rho|psi|bvec|Omega|omega))(?![A-Za-z])|[^(]?\^\d\\phi|\((?:\\cos|I_)|\}\{d[t\\])',r'\\dd ',s)
 changed=changed.replace(r'\dd }',r'\dd}')
 if changed!=s:
  for i,(a,b) in enumerate(zip(s.splitlines(),changed.splitlines()),1):
   if a!=b:print(p,i,' '.join(re.findall(r'.{0,6}\\dd(?![a-z]).{0,12}',b)))
  p.write_text(changed)
p=Path('preface.tex');s=p.read_text().replace(r'\end{tabular*}',r'\end{tabular*}\par').replace('acknolwedgement','acknowledgement');p.write_text(s)
p=Path('main.tex');s=p.read_text().replace(r'\captionsetup[table]',r'\captionsetup*[table]').replace(r'\mathop{}\!\mathrm{d}',r'\mathrm{d}');p.write_text(s)
