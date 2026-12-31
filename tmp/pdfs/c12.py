from manual import *
a=lines('12')
for i,j in [(149,169),(385,411),(542,558)]:
 a[i]=fn(a[i],a[j]);a[j]='\x00'
a[186]=a[186].replace(r'\sect',r'\sect[Examples of Time-Dependent Perturbation Theory]')
for i in [830,840]:a[i]='\x00'
for n,i in enumerate([831,833,835,837,839],1):a[i]=str(n)+'. '+a[i][6:]
a[843]+=fig('12.5')
a[867]+=fig('12.11')
s=tidy(finish(initprobs(edited(a,[],{}),0)))
s=s.replace(r' e^{',r' \ee^{').replace(r'\pi i ',r'\pi \ii ')
t=['']+s.splitlines()
for i in [233,234,235]:t[i]='\0'
for i in range(1,170):t[i]=t[i].replace(r'\vect{J}',r'\mat{J}')
for i in range(430,646):
 t[i]=t[i].replace(r'\vect{v}_0',r'\bvec{\nu}_0').replace('v_0',r'\nu_0')
for i in [726,730,734,738]:
 t[i]=t[i].replace(r'\omega','w',2 if i==726 else 1) if i!=726 else t[i].replace(r'\dot{\omega}',r'\dot{w}').replace(r'\omega_0','w_0')
s=edited(t,[],{
157:{'}_t':'}_i'},226:{'vt':r'\nu t'},
232:r'\begin{aligned} \theta &= \sqrt{\frac{J}{\pi I\omega}} \sin 2\pi(\nu t + \beta), \\ p &= \sqrt{\frac{IJ\omega}{\pi}} \cos 2\pi(\nu t + \beta). \end{aligned}\eqn{12.32}',236:r'\end{equation}',
245:{'quad j':r'quad \dot{J}'},374:{r'Section \er':r'Section~\sr'},
402:{r'\dot{\omega}':r'\dot{w}'},458:{'$a$':r'$\alpha$'},
470:{' = ':r' &= ',r' + \frac{1}{2}':r' \\ &\quad + \frac{1}{2}',r'\eqn':r'\end{aligned}\eqn','H_0\\left':r'\begin{aligned} H_0\left'},
495:{r'\ii \vect{J}':r'\ii \vect{j}'},
624:{'($J_0, w_0$)':r'$(\vect{J}_0, \vect{w}_0)$'},626:{'(w_0':r'(\vect{w}_0'},629:{'$J_0$':r'$\vect{J}_0$'},
631:{", w'_0":r", \vect{w}'_0"},633:{"(J'_0":r"(\vect{J}'_0","$w'_0":r"$\vect{w}'_0"},
642:{'C_j':r'C_{\vect{j}}'},646:{'E/v':r'E/\nu'},836:{'. (b)':'.\n\n(b)'}
}).lstrip()
for x,y in [(r'\bar{\vec{\beta}}',r'\bar{\beta}'),(r'\overline{\Omega}',r'\bar{\Omega}'),(r'\bar{w}_2',r'\overline{\dot{w}_2}'),(r'\bar{J}_0',r'\overline{\dot{J}_0}'),('Hamilton-Jacobi','Hamilton--Jacobi')]:
 s=s.replace(x,y)
for x in ['beta','omega','Omega']:s=s.replace(r'\bar{'+chr(92)+x+'}',r'\overline{\dot{'+chr(92)+x+'}}')
Path('chapter12.tex').write_text(s+'\n')
