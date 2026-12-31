from alignidx import *
out=[r'''\unchapter{Subject Index}
\begingroup\small
\noindent\emph{Page numbers refer to the printed edition. Select a number to jump to the corresponding passage.}\par
\setlength{\columnsep}{15pt}
\begin{multicols}{3}\raggedcolumns\raggedright
\newcommand{\idx}[2]{\par\begingroup
  \leftskip=#1em\relax\hangindent=1.4em\relax\interlinepenalty=10000
  \noindent #2\par\endgroup}''']
def fmt(s):
 s=s.replace('–','--').replace('’',"'").replace('Ergotic','Ergodic').replace('product. Minkowski','product, Minkowski')
 s=re.sub(r'(?:\\[a-zA-Z]+(?:_\{\w+\})?)',r'$\g<0>$',s)
 s=re.sub(r'\b([Ss]ee(?: also)?)\b',r'\\emph{\1}',s)
 s=re.sub(r'(?<!\S)([JM])-matrix',r'$\\mat{\1}$-matrix',s)
 s=s.replace(' (cont.)',r' (\emph{cont.})')
 s=re.sub(r'(?<![a-zA-Z0-9({])\d{1,3}\b(?!-[a-z])',lambda m:r'\pgr{'+m[0]+'}' if m.start()>0 and not s[:m.start()].endswith('rank ') else m[0],s)
 return s
last=''
for i in range(634,648):
 out.extend([f'% Source PDF {i}',r'\origpage{'+str(i-9)+'}%'])
 entries=[]
 for j,(d,t,x,y) in enumerate(data(i)):
  if d>=3 and (i,j)!=(643,113):
   entries[-1][1]+=' '+t
   continue
  entries.append([d,t])
  if (i,j)==(645,79):entries.append([2,'field, 599'])
 for j,(d,t) in enumerate(entries):
  if d==0:
   z=t[0].upper()
   if last and last!=z:out.append(r'\par\addvspace{.7em}')
   last=z
  out.append(r'\idx{'+str(d)+'}{'+fmt(t)+'}')
out.append(r'\end{multicols}\endgroup')
Path('bookindex.tex').write_text('\n'.join(out)+'\n')
