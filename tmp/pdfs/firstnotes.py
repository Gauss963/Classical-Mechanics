from pathlib import Path
def sub(file,ls):
 p=Path(file+'.tex');s=p.read_text()
 for a,b in ls:
  assert s.count(a)==1,(file,a,s.count(a))
  s=s.replace(a,b)
 p.write_text(s)
sub('chapter1',[(r'There are $n$ such equations in all.',r'There are $n$ such equations in all.\ednote{The scan of Eq.~\er{1.53} has a single dash before $Q_j$. The equality follows from Eq.~\er{1.52}.}'),(r'Equations \er{1.53} can then be rewritten as',r'Equations \er{1.53} can then be rewritten as\ednote{In Eqs.~\er{1.54} and \er{1.55} the scan has $q_i$ in the last denominator. The free index here is $j$.}'),(r'An example is Stokes\' law'.replace("\\'","'"),r"""An example is Stokes' law""")])
sub('chapter1',[(r'by \er{1.51},} \notag',r'by \er{1.51},} \notag'),(r'An example is Stokes',r'\ednote{In the first line of Eq.~\er{1.69}, the denominator after the second summation is printed as $q_i$ instead of $q_j$.}An example is Stokes')])
sub('chapter2',[(r'Thus, we may introduce $\alpha$ by setting',r'Thus, we may introduce $\alpha$ by setting\ednote{The scan has $y_i(\lambda,0)$ in Eq.~\er{2.15}. We use $x$, the independent variable in the next sentence.}'),(r'has just the form stipulated in \er{2.14} with the transformation',r'has just the form stipulated in \er{2.14} with the transformation\ednote{The second argument of $L$ in Eq.~\er{2.19} is printed without a dot. The transformation below identifies it as $\dot q_i$.}')])
sub('chapter3',[(r'With slight rearrangements, the integral of \er{3.35} is',r'With slight rearrangements, the integral of \er{3.35} is\ednote{The last denominator under the radical in Eq.~\er{3.36} appears as $l^2$ in the scan. Equation~\er{3.35} gives $r^2$.}'),(' % repeated from Chapter 1: no second label',' % repeated from Chapter 1')])
sub('figures/fig1-01',[('(818,264)','(817,274)'),('(800,248.5)','(800,245)')])
sub('figures/fig2-08',[('(710.8,349)','(707.8,349)'),(r'\fontsize{7}{7}\selectfont$\vect r_i(q_j)$',r'\fontsize{6.6}{7}\selectfont$\vect r_i(q_j)$')])
