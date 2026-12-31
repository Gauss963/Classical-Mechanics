from pathlib import Path
from subprocess import run
files=sorted(Path('figures').glob('fig[1-6]-*.tex'))
s=Path('main.tex').read_text().split(r'\begin{document}')[0]+r'\begin{document}\pagestyle{empty}'+'\n'
for f in files:
 s+=r'\centering\begin{adjustbox}{max width=\linewidth}\input{'+str(f)+r'}\end{adjustbox}\par\clearpage'+'\n'
p=Path('visual.tex')
p.write_text(s+r'\end{document}')
try:run(['tectonic','-o','build',p.name],check=True)
finally:p.replace('build/visual.tex')
