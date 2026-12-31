from pathlib import Path
p=Path('main.tex')
s=p.read_text()
s=s[:s.index(r'\newcommand{\openlabel}')]+r'''% Fix both baselines independently of tabular struts and current font metrics.
\newcommand{\openlabel}{%
  \makebox[0pt][l]{\makebox[115pt][c]{\addfontfeature{LetterSpace=22}\fontsize{19}{19}\selectfont\MakeUppercase{\chaptertitlename}}}%
  \raisebox{-60pt}[26pt][60pt]{\makebox[115pt][c]{\fontsize{54}{54}\selectfont\thechapter}}}
'''+s[s.index(r'\titleformat{\chapter}[block]'):]
s=s.replace(r'\raisebox{-7.6ex}',r'\raisebox{-41.5pt}').replace(r'{0pt}{0pt}{12ex}',r'{0pt}{0pt}{61pt}')
p.write_text(s)
for f in ['chapter13.tex','appendixA.tex']:
 p=Path(f)
 s=p.read_text().replace(r'{0pt}{0pt}{12ex}',r'{0pt}{0pt}{61pt}').replace(r'{0pt}{0pt}{5ex}',r'{0pt}{0pt}{28pt}')
 s=s.replace(r'{\parbox[c]',r'{\raisebox{-25pt}[0pt][0pt]{\parbox[c]').replace(r'\selectfont #1}}',r'\selectfont #1}}}')
 p.write_text(s)
