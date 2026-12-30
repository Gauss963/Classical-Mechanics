from manual import *
a=lines('10')
for i,j in zip([45,70,769,808,954,1028,1083,1232,1280,1300,1317],[k for k,l in enumerate(a) if l.startswith(r'\fn')],strict=True):
 if i in [808,1028]:
  a[i]=a[i].replace('*}', '}',1).replace('*}',r'\protect\footnotemark}\footnotetext')+a[j][3:]
 else:a[i]=fn(a[i],a[j])
 a[j]='\x00'
for i in [13,127,306,436,674]:a[i]=a[i].replace('\\sect{',r'\sect['+{13:"Hamilton's Principal Function",127:'The Harmonic Oscillator Problem',306:"Hamilton's Characteristic Function",436:'Separation of Variables',674:'Action-Angle Variables in One Degree of Freedom'}[i]+']{')
for i,n in [(285,40),(293,41)]:
 a[i-3]=r'\begin{equation}\begin{gathered}'
 a[i-1]=r'\\'
 a[i]=r'\text{and}\\'
 a[i+1]='\x00'
 a[i+3]=r'\end{gathered}\eqn{10.'+str(n)+r'}\end{equation}'
a[359]=r'''\begingroup
\newcommand{\HJpair}[2]{%
 \par\nobreak\smallskip\noindent
 \begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}X!{\color{Orbit}\vrule width .55pt}>{\raggedright\arraybackslash}X@{}}
 #1 & #2
 \end{tabularx}\par\medskip}
\newcommand{\HJmath}[2]{\HJpair{\centering$\displaystyle #1$}{\centering$\displaystyle #2$\tabularnewline}}
\noindent The two methods of solution are applicable when the Hamiltonian
\HJpair{is any general function of $q,p,t$:\par\centering $H(q,p,t)$.}{is conserved:\par\centering $H(q,p)=\text{constant}$. \tabularnewline}
\noindent We seek canonical transformations to new variables such that
\HJpair{all the coordinates and momenta $Q_i,P_i$ are constants of the motion.}{all the momenta $P_i$ are constants.}
\noindent To meet these requirements it is sufficient to demand that the new Hamiltonian
\HJpair{shall vanish identically:\par\centering $K=0$.}{shall be cyclic in all the coordinates:\par\centering $K=H(P_i)=\alpha_1$.\tabularnewline}
\noindent Under these conditions, the new equations of motion become
\HJmath{\begin{aligned}\dot Q_i&=\pd K{P_i}=0,\\\dot P_i&=-\pd K{Q_i}=0,\end{aligned}}
       {\begin{aligned}\dot Q_i&=\pd K{P_i}=\nu_i,\\\dot P_i&=-\pd K{Q_i}=0,\end{aligned}}
% Source PDF 452
\origpage{443}%
\noindent with the immediate solutions
\HJmath{\begin{aligned} Q_i&=\beta_i,\\ P_i&=\gamma_i,\end{aligned}}
       {\begin{aligned} Q_i&=\nu_i t+\beta_i\\ P_i&=\gamma_i\end{aligned}}
\noindent which satisfy the stipulated requirements.

The generating function producing the desired transformation is Hamilton's
\HJpair{Principal Function:\par\centering$S(q,P,t)$,}{Characteristic Function:\par\centering$W(q,P)$,\tabularnewline}
\noindent satisfying the Hamilton--Jacobi partial differential equation:
\HJmath{H\left(q,\pd Sq,t\right)+\pd St=0.}{H\left(q,\pd Wq\right)-\alpha_1=0.}
\noindent A complete solution to the equation contains
\HJpair{$n$ nontrivial constants of integration $\alpha_1,\dots,\alpha_n$.}{$n-1$ nontrivial constants of integration, which together with $\alpha_1$ form a set of $n$ independent constants $\alpha_1,\dots,\alpha_n$.}
\noindent The new constant momenta, $P_i=\gamma_i$, can be chosen as any $n$ independent functions of the $n$ constants of integration:
\HJmath{P_i=\gamma_i(\alpha_1,\dots,\alpha_n),}{P_i=\gamma_i(\alpha_1,\dots,\alpha_n),}
\noindent so that the complete solutions to the Hamilton--Jacobi equation may be considered as functions of the new momenta:
\HJmath{S=S(q_i,\gamma_i,t).}{W=W(q_i,\gamma_i).}
\noindent In particular, the $\gamma_i$'s may be chosen to be the $\alpha_i$'s themselves. One-half of the transformations equations,
\HJmath{p_i=\pd S{q_i},}{p_i=\pd W{q_i},}
\noindent are fulfilled automatically, since they have been used in constructing the Hamilton--Jacobi equation. The other half,
\HJmath{Q_i=\pd S{\gamma_i}=\beta_i,}{Q_i=\pd W{\gamma_i}=\nu_i(\gamma_j)t+\beta_i,}
\endgroup\noindent'''
for i in range(360,429):a[i]='\x00'
for i in [535,539,543]:a[i]='\x00'
a[549]=a[549].replace('5. ',r'\item ')
a[557]+='\n\\end{enumerate}'
a[691],a[694],a[695],a[696]= '\x00','\x00','\x00',a[696]+'\n\\end{enumerate}\n'+a[694]
for i,j in [(713,716),(952,955),(1230,1237),(1309,1303)]:
 assert a[i].startswith(r'\bookfig')
 a[j]+='\n'+a[i]+'\n'
 a[i]=a[i+1]='\x00'
for i in range(1323,len(a)):
 if 'enumerate}' in a[i]:a[i]='\x00'
for j,i in zip([*range(1,7),*range(21,29)],[k for k,l in enumerate(a) if k>1322 and l.startswith(r'\item')],strict=True):a[i]=str(j)+'. '+a[i][6:]
for i in [351,353,355,*range(714,1230)]:a[i]=re.sub(r'(?<![a-zA-Z\\])v(?![a-zA-Z])',r'\\nu',a[i])
s=tidy(finish(initprobs(edited(a,[],{}))))
s=s.replace('Hamilton’S',"Hamilton's").replace("HAMILTON’S","HAMILTON'S").replace("Hamilton-Jacobi","Hamilton--Jacobi")
s=s.replace(r'\eqn{8.27}',r'\tag{8.27}').replace(r'\vect{T}',r'\mat{T}').replace('there must be course be','there must of course be').replace('Show, but the method','Show, by the method').replace('when $a$ is increased by $q_0$','when $q$ is increased by $q_0$')
s=s.replace('commensurate. corresponding','commensurate, corresponding')
Path('chapter10.tex').write_text(s)
t=['']+s.splitlines()
def fix(i,a,b):
 assert a in t[i],(i,a,t[i])
 t[i]=t[i].replace(a,b)
fix(31,'P_i','p_i')
fix(273,r'\alpha^2',r'\alpha_\theta^2')
fix(460,'$S$','$s$')
t[500]=r'H = \tfrac{1}{2}(\tilde{\vect p} - \tilde{\vect a})\mat T^{-1}(\vect p - \vect a) + V(q). \tag{8.27}'
fix(502,r'\vec{a}',r'\vect{a}')
fix(518,'Hamiltonian--Jacobi','Hamilton--Jacobi')
fix(624,"8.28}'","8.28'}")
fix(624,'since a by',r'since $\vect a$ by')
fix(856,r'\vect{\nu}',r'\bvec{\nu}')
for i in [852,862,864,866,872,876,882]:
 t[i]=t[i].replace('_j',r'_{\vect j}').replace(r' j \cdot',r' \vect j \cdot').replace(r'\nu_t + \beta',r'\bvec{\nu} t + \bvec{\beta}')
for i in [848,852,862,866,872,876,882,893,1072,1074]:
 t[i]=t[i].replace(' e^{',r' \ee^{').replace(r'\pi i',r'\pi \ii')
fix(866,r'\dots,',r'\cdots')
fix(952,'(cf.~Eq.',r'(cf.\ Eq.')
fix(1128,r'p_\psi',r'p')
fix(1449,r'\frac{4\pi',r'\dfrac{4\pi')
t[1445]=r'\Needspace{10\baselineskip}'+t[1445]
for i in [1414,1415,1416,1417,1418,1419,1420,1421,1422,1423,1424,1425,1426,1427,1428]:
 t[i]=t[i].replace(' (b) ',r'\par (b) ').replace(' (c) ',r'\par (c) ')
Path('chapter10.tex').write_text('\n'.join(t[1:])+'\n')
