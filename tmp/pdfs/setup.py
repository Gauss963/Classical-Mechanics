from pathlib import Path
s=next(Path('cover').glob('*.tex')).read_text()
s=s[s.index('% All fonts'):].replace(r'\begin{document}',r'\noindent').replace(r'\end{document}',r'\par\endgroup')
Path('cover.tex').write_text(r'''\thispagestyle{empty}
\begingroup
\tikzset{every picture/.style={}}
'''+s)
p=Path('main.tex')
s=p.read_text()
s=s[:s.index('% The cover is drawn')]+r'''\hypersetup{pageanchor=false}
\include{cover}
\thispagestyle{empty}\null\clearpage
\hypersetup{pageanchor=true}
\input{publication}
\setcounter{page}{5}
\makeatletter\renewcommand*\@mkboth[2]{\markboth{Contents}{Contents}}\makeatother
\tableofcontents
\input{preface}
\clearpage
\ifodd\value{page}\else\thispagestyle{empty}\null\clearpage\fi

'''+s[s.index('% ================= Main matter'):]
s=s.replace(r'\usepackage{array,booktabs}',r'''\usepackage{array,booktabs,tabularx,longtable,adjustbox}
\usepackage{float}
\usetikzlibrary{intersections,positioning,angles,quotes,backgrounds,patterns.meta}
\definecolor{Orbit}{HTML}{135C87}
\definecolor{Spin}{HTML}{A73C1E}
\definecolor{Field}{HTML}{007268}
\definecolor{RefLine}{HTML}{485666}
\definecolor{Energy}{HTML}{70438F}''')
s=s.replace('vector/.style={line','vector/.style={draw=Spin,line').replace('curve/.style={line','curve/.style={draw=Orbit,line').replace('dashes/.style={line','dashes/.style={draw=RefLine,line').replace(r'\definecolor{Shade}{gray}{.85}',r'\definecolor{Shade}{HTML}{DCEAF1}').replace(r'\definecolor{Dark}{gray}{.60}',r'\definecolor{Dark}{HTML}{87B5C2}')
s=s.replace(r'\frac{d#1}{d#2}',r'\frac{\dd #1}{\dd #2}').replace(r'\frac{d^2#1}{d#2^2}',r'\frac{\dd^2 #1}{\dd #2^2}').replace(r'$#1d$',r'$#1\dd$').replace('% ---------- Notation ----------',r'''% ---------- Notation ----------
\newcommand{\dd}{\mathop{}\!\mathrm{d}}
\providecommand{\ii}{\mathrm{i}}
\providecommand{\ee}{\mathrm{e}}
\newfontfamily\greekfont{LibertinusSerif-Italic.otf}
\newcommand{\bookfig}[2]{\begin{figure}[htbp]\centering
  \begin{adjustbox}{max width=\linewidth}\input{figures/fig#1}\end{adjustbox}
  \figcaption{#1}{#2}\end{figure}}
\newcommand{\unchapter}[1]{\chapter*{#1}\markboth{#1}{#1}\addcontentsline{toc}{chapter}{#1}}
''').replace(r'\renewcommand{\sectrun}',r'\renewcommand{\sectrun}')
p.write_text(s)
