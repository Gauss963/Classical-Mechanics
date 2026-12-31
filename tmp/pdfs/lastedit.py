from pathlib import Path
def edit(f,changes):
 s=Path(f).read_text()
 for a,b in changes:
  assert a in s,a
  s=s.replace(a,b)
 Path(f).write_text(s)
def fig(n,*pairs):edit('figures/fig'+n+'.tex',pairs)
a=r'\ednote{In the first line of Eq.~\er{1.69}, the denominator after the second summation is printed as $q_i$ instead of $q_j$.}'
b='resulting from the force of friction is then given by'
edit('chapter1.tex',[(a,''),(b,b+a)])
edit('chapter9.tex',[(r'$\bvec{\zeta}$. Thus for a restricted',r'$\bvec{\zeta}$, and for a restricted'),(r'The middle lines on p.~382 are damaged in the scan. The wording here has been reconstructed from context. The equation numbers \er{9.49}--\er{9.51} are inferred from the subsequent references.',r'The damaged lines on p.~382, including Eqs.~\er{9.49}--\er{9.51}, have been checked against p.~382 of the 2011 Indian adaptation.'),(r'typical element of $\bvec{\zeta}$'+'\n',r'typical element of $\bvec{\zeta}$:'+'\n')])
fig('4-07',('954,535','958,513'))
for n in ('5-04','5-06','5-07'):
 s=Path('figures/fig'+n+'.tex').read_text()
 import re
 s=re.sub(r'(gray|black)!(\d+)',lambda m:'Orbit!'+str(int(int(m[2])*.75 if m[1]=='black' else int(m[2])*.6)),s).replace('grey shading','blue shading')
 Path('figures/fig'+n+'.tex').write_text(s)
fig('5-04',('draw[line width=1.6','draw[Field,line width=1.6'),('draw[line width=1pt','draw[Spin,line width=1pt'),('lab] at (871,409)','lab,Field] at (873,407)'))
fig('5-06',('draw[line width=1.5pt] (708','draw[Orbit,line width=1.5pt] (708'),('draw[line width=1.5pt,-','draw[Spin,line width=1.5pt,-'),('draw[line width=.9pt,-','draw[Field,line width=.9pt,-'),('lab] at (615','lab,Field] at (615'),('lab] at (762','lab,Field] at (766'),('lab] at (771','lab,Spin] at (771'))
fig('5-07',('draw[pointer,','draw[pointer,Spin,'))
fig('5-09',('draw[line width=1.6','draw[Orbit,line width=1.6'),('draw[line width=1pt','draw[Spin,line width=1.2pt'),('draw[line width=.7','draw[Spin,line width=.7'))
fig('6-04',('move/.style={line','move/.style={Spin,line'))
fig('6-07',('494,256','480,256'),('509.5,216.5','497,216.5'),('lab] at (713.5,295','lab,Orbit] at (712,284'),('draw[line width=1.1','draw[Spin,line width=1.1'),('lab] at (743,329.5','lab,Spin] at (749,337'))
fig('6-09',('draw[curve] plot[smooth,samples=298','draw[curve,draw=Spin] plot[smooth,samples=298'),('lab] at (1046','lab,Spin] at (1046'),('lab] at (1044','lab,Orbit] at (1044'))
