from manual import *
a=lines('bib')
a[3]+=r'''
\begingroup
\newcommand{\bibsection}[2]{\par\Needspace{8\baselineskip}\vspace{1.7em}%
  \noindent{\headfont\bfseries #1}\par\nobreak
  \ifx\relax#2\relax\else\vspace{.45em}\noindent{\bfseries #2}\par\nobreak\fi}
\newcommand{\entry}{\par\addvspace{.45em}\hangindent=1.6em\noindent}
\bibsection{TEXTBOOKS ON CLASSICAL MECHANICS}{}'''
for i in range(4,129):
 if a[i].startswith(r'\subsection'):
  a[i]=a[i].replace(r'\subsection*',r'\bibsection')+(a[i+2][12:] if i!=118 else '{}')
  if i!=118:a[i+2]='\0'
 elif a[i].startswith((r'\begin{enumerate}',r'\end{enumerate}')):a[i]='\0'
 elif re.match(r'^(\\item )?[A-Z]\.',a[i]):a[i]=r'\entry '+a[i].removeprefix(r'\item ')
a[129]=r'''\par\endgroup
\clearpage
% Source PDF 631 (blank verso)
\thispagestyle{empty}\null'''
a[130]+=r'''
\clearpage'''
s=finish(edited(a,[],{}))
s=re.sub(r'~\\chr\{(\d+)\}',r'~\1',s)
Path('bibliography.tex').write_text(s)
