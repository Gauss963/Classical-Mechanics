from manual import *
def refs(s):
 return re.sub(r'(?<![\w{])(\d{1,3})(?![\w-][a-zA-Z])',lambda m:r'\pgr{'+m[0]+'}' if 1<=int(m[0])<=621 and m.start()>0 else m[0],s)
if __name__=='__main__':
 a=lines('authors')
 out=[a[1],a[2],r'''\begingroup\small
\noindent\emph{Page numbers refer to the printed edition. Select a number to jump to the corresponding passage.}\par
\setlength{\columnsep}{17pt}
\begin{multicols}{3}\raggedcolumns\raggedright
\newcommand{\authorentry}{\par\hangindent=1.4em\noindent}''']
 last=''
 for t in a[3:]:
  t=t.strip().replace('G. ,','G.,').replace('N.,484','N., 484')
  if not t:continue
  if t.startswith(('%','\\origpage')):
   out.append(t)
  elif 'subject index' in t and ',' not in t:out[-1]+=' '+t
  else:
   if last!=t[0]:out.append(r'\par\addvspace{.6em}')
   last=t[0]
   out.append(r'\authorentry '+refs(t))
 out.append(r'\end{multicols}\endgroup')
 Path('authors.tex').write_text('\n'.join(out)+'\n')
