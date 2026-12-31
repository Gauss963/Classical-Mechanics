from pathlib import Path
import re
p=Path('main.tex')
s=p.read_text().replace(r'\newcommand{\er}[1]{\textup{(\reflink{eq:#1}{\numfmt{#1}})}}',r'''% A citation of the whole group, e.g. (9.14), points to its first part.
\makeatletter
\newcommand{\er}[1]{\textup{(\@ifundefined{r@eq:#1}%
  {\reflink{eq:#1a}{\numfmt{#1}}}{\reflink{eq:#1}{\numfmt{#1}}})}}
\makeatother''')
p.write_text(s)
for p in [*Path('.').glob('chapter*.tex'),Path('appendixB.tex')]:
 s=p.read_text()
 if p.stem=='chapter12':
  s=s.replace(r'\chap{',r'\addtocontents{toc}{\protect\newpage}'+'\n'+r'\chap{',1)
 if p.stem=='chapter8':
  s=s.replace(r'Section~\sr{10}--8',r'Section~10--8').replace(r"\er{7.33'}",r"\textup{(\reflink{eq:7.32'}{\numfmt{7.33'}})}")
 if p.stem=='chapter11':
  s=s.replace('21, 22, and 23.}',r'21, 22, and 23.}\label{fig:11.8bc}')
 if p.stem=='chapter10':
  s=s.replace('may now by summarized','may now be summarized').replace(r'\noindent The two methods',r'\noindent\hypertarget{extra.HJ}{}The two methods')
 if p.stem=='chapter13':
  s=s.replace(r'$T_0^0$ & field',r'\hypertarget{extra.stress}{}$T_0^0$ & field')
 if p.stem=='appendixB':
  s=s.replace(r'Class $C_i$ & Elements',r'\hypertarget{extra.classes}{}Class $C_i$ & Elements')
 def repl(m):
  n=re.search(r"[0-9]+\.[0-9]+'?",m[0])[0]
  return m[0]+r'\label{eq:'+n+'-repeat}'
 s=re.sub(r'\\tag\{[^\n%]+?\}+(?=\s*(?:%|\n))',repl,s) if p.stem!='chapter7' else s
 s=re.sub(r'\\input\{figures/fig(\d+-ex\d+|8\.(?:19|21|24|26)|12\.\d+)\}',r'\\hypertarget{exercise.\1}{}\g<0>',s)
 if s!=p.read_text():p.write_text(s)
