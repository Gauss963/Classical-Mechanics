from manual import *
a=lines('13')
for i,j in [(153,163),(193,205),(645,665),(770,778),(969,991)]:
 a[i]=a[i][::-1].replace('*',a[j][::-1],1)[::-1];a[j]='\0'
a[2]=r'''\let\oldchaptitle\chaptitle
\renewcommand{\chaptitle}[1]{\parbox[c]{.7\linewidth}{\centering\fontsize{21}{24}\selectfont #1}}
\titlespacing*{\chapter}{0pt}{0pt}{5ex}
\chap{Introduction to the Lagrangian and Hamiltonian Formulations for Continuous Systems and Fields}{Introduction to the Lagrangian\\and Hamiltonian Formulations\\for Continuous Systems and Fields}
\let\chaptitle\oldchaptitle
\titlespacing*{\chapter}{0pt}{0pt}{12ex}
\chaptermark{Continuous Systems and Fields}'''
a[304]=r'''\begin{center}\renewcommand{\arraystretch}{1.15}
\begin{tabularx}{.96\linewidth}{@{}l>{\raggedright\arraybackslash}X@{}}\toprule'''
a[314]=r'\bottomrule\end{tabularx}\end{center}'
a[470]=r'\begin{table}[htbp]\centering\small\tabcaption{13.1}{'+a[470].split('} ',1)[1]+r'}'
a[471]=r'''\setlength{\tabcolsep}{5pt}\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}p{.235\linewidth}*{2}{>{\centering\arraybackslash}X}@{}}\toprule'''
a[472]=r'''\textbf{Comparison item} & \textbf{Hamiltonian symplectic structure} & \textbf{Minkowski spacetime metric structure} \\\midrule'''
a[475]=a[475].replace(r'\Theta',r'\bvec{\Theta}').replace(r'\vect{d}s^2 = ',r'\begin{aligned}\vect{d}s^2 &= ').replace(r' - \vect{d}y',r'\\&\quad - \vect{d}y').replace('z$',r'z\end{aligned}$')
a[481]=a[481].replace(r'\nabla \Theta',r'\bvec{\nabla}\bvec{\Theta}')
a[485]=a[485].replace(r'\nabla \Theta',r'\bvec{\nabla}\bvec{\Theta}').replace('Riemann',r'\mathit{Riemann}')
a[486]=r'\bottomrule\end{tabularx}\end{table}'
for i in list(range(305,314))+list(range(473,486)):
 if not a[i]:a[i]=r'\midrule' if i>470 else '\0'
a[854]=r'\begin{enumerate}[start=3]\item '+a[854][3:]+r'\end{enumerate}'
a[770]=a[770].replace(r'\textbf{C. The Electromagnetic Field.',r'C. \emph{The Electromagnetic Field.}').replace('}} The formalism','} The formalism')
s=tidy(finish(initprobs(edited(a,[],{}),0)))
s=s.replace(r' e^{',r' \ee^{').replace('^{-i\\','^{-\\ii\\').replace('^{i\\','^{\\ii\\').replace('^{i(','^{\\ii(').replace('Noether\'S','Noether\'s')
t=['']+s.splitlines()
for i,n in [(520,2),(530,3),(542,4)]:t[i]+=f'[start={n}]'
for i in [550,551]:t[i]=t[i].replace(r'\text{ across a',r'\text{ across}\\ &\quad \text{a').replace(r'\quad \er{13.77}','')
for i in [543,549,550,551,576]:t[i]=re.sub(r'\be_',r'\\vect{e}_',t[i])
for i in range(1,len(t)):
 t[i]=t[i].replace(r'{d\eta',r'{\dd \eta').replace(r'{d\mathcal',r'{\dd \mathcal').replace(r'{d\Theta',r'{\dd \Theta').replace('cdt',r'c\dd t').replace(r'\rho,v',r'\rho,\nu').replace('x^v',r'x^\nu').replace(r'\sum_v',r'\sum_\nu')
s=edited(t,[],{
8:{'Continuous Systems':'Formulations for Continuous Systems'},
80:{r'\iint \int':r'\iiint'},138:{'g_{ij}':'g_{i0}'},
221:{r'\delta_{\mu\nu}':r'\delta_\mu{}^\nu'},
243:{r'\cdot T_':r'\cdot \vect{T}_'},245:{r'where $T_':r'where $\vect{T}_'},251:{' T_':r' \vect{T}_'},255:{'$T_0$':r'$\vect{T}_0$'},
278:{r'} \dd x.':r'}.'},282:{r'T_i$':r'\vect{T}_i$'},285:{'$T$':r'$\mat{T}$'},287:{' = T ':r' = \mat{T} '},
310:{'$T_0$':r'$\vect{T}_0$'},312:{'$-T_i$':r'$-\vect{T}_i$'},316:{'$T_0$':r'$\vect{T}_0$','$T_i$':r'$\vect{T}_i$'},318:{'$T$':r'$\mat{T}$'},
422:{r'\psi, i':r'\psi_{,i}'},464:{r'\ee^{\vect':r'\ee^{\ii\vect'},
547:r'\begin{equation}',552:r'\end{aligned}\eqn{13.77}',553:r'\end{equation}',
}).lstrip()
u=['']+s.splitlines()
s=edited(u,[],{
660:{r'_{,\nu} v':r'_{,\nu}{}^\nu'},
684:r'T_{\mu\nu} = c^2 \phi_{,\mu}\phi^*_{,\nu} + c^2 \phi^*_{,\mu}\phi_\nu + c^2(\phi_{,\lambda}\phi^{*\, ,\lambda} + \mu_0^2\phi\phi^*)g_{\mu\nu} \eqn{13.101}',
704:{r'i\vect':r'\ii\vect'},714:{r'\textbf{B. The Sine-Gordon':r'B. \emph{The Sine--Gordon'},750:{'ikr':r'\ii kr'},
818:{"NOETHER's":"NOETHER'S"},
910:{r'\left|':r'\bigg|',r'\right|':r'\bigg|'},
931:{'571':r'\pgr{571}'},987:{' i,':r' \ii,','-i.':r'-\ii.'},993:{' iq':r' \ii q'},
1086:{r'4\pi i':r'4\pi \ii'},1090:{'{ih}':r'{\ii h}'},
1128:r'j_\lambda = \ii(\phi\phi^*_{,\lambda} - \phi_{,\lambda}\phi^*).',
1138:r'\mathcal{L} = \mathcal{L}(\eta_\rho; \eta_{\rho,\mu}; \eta_{\rho,\mu\nu}; x^\lambda).',
1177:{'T_J':'T_j'},1179:{r'F^{\lambda\nu}':r'F^\lambda{}_\nu',r'\nu sym':r'\nu\,\mathrm{sym}'}}
).lstrip()
s=s.replace('sine-Gordon','sine--Gordon').replace('Korteweg-deVries','Korteweg--deVries')
Path('chapter13.tex').write_text(s+'\n')
