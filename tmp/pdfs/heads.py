from pathlib import Path
import re,subprocess
s=Path('main.tex').read_text().split(r'\begin{document}')[0]+r'\begin{document}\mainmatter'+'\n'
for n in [*map(str,range(1,14)),'A','B']:
 if n=='A':s+=r'\appendix'
 t=Path(('chapter' if n.isdigit() else 'appendix')+n+'.tex').read_text()
 s+=t.split(r'\origpage')[0]+r'Sample body text.\clearpage'+'\n'
p=Path('headtest.tex');p.write_text(s+r'\end{document}')
try:subprocess.run(['tectonic','-o','build',p.name],check=True)
finally:p.replace('build/headtest.tex')
