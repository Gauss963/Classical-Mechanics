from refine import *
def fix(i,s):
 if i==285:s=s.replace('Relativity}{The Classical Mechanics of the Special Theory of Relativity}',r'Relativity}{The Classical Mechanics of\\the Special Theory of Relativity}')
 if i==287:s=s.replace('symbol $d$',r'symbol $\dd$').replace(r'\emph{ict}',r'$\ii ct$')
 if i==288:
  s=s.replace(r'and \er{7.5} give',r'and \er{7.5} give\ednote{In the last factor below, the numerator should be $c^2-v^2$, as follows from the preceding expression and Eq.~\er{7.6}.}').replace('ds_{',r'\dd s_{')
  s=re.sub(r'(?<=[{$_])([ABCD])(?=[}$])',r'\\mathcal{\1}',s).replace(r'\dd s_{AB}',r'\dd s_{\mathcal{AB}}').replace(r'\dd s_{AD}',r'\dd s_{\mathcal{AD}}')
 if i==290:s=s.replace(r'\beta \cdot',r'\bvec{\beta} \cdot').replace(r'})\beta(',r'})\bvec{\beta}(').replace(r'- \beta\gamma ct',r'- \bvec{\beta}\gamma ct')
 if i in [290,291,292,293]:
  s=s.replace(r'\vect{l}',r'\mat{L}').replace(r'\vect{R}',r'\mat{R}').replace(r'\vect{L}',r'\mat{L}').replace(r'\mat{L}, \eqn{7.14}',r'\mat{1}, \eqn{7.14}').replace(r'where $\mat{L}$ is the diagonal',r'where $\mat{1}$ is the diagonal')
 if i==291:
  fn=r'\fn{Group concepts are discussed in Appendix~B.}'
  s=s.replace(fn+'\n','').replace('group.*','group.'+fn)
 if i==292:
  s=re.sub(r'(?<![a-zA-Z{])L(?=[_$\' ])',r'\\mat{L}',s)
  s=s.replace(r"\frac{\beta'^2}{\beta'^2}",r"\frac{\beta'_{x'}{}^2}{\beta'^2}",1).replace(r"\frac{\beta'^2}{\beta'^2}",r"\frac{\beta'_{y'}{}^2}{\beta'^2}")
  s='\n'.join(l.replace(r'\beta',r'\bvec{\beta}') if l.startswith(('Consider three inertial frames','We assume that the components')) else l for l in s.split('\n'))
 if i==293:
  s=s.replace(r"-\gamma'\beta'_x",r"-\gamma'\beta'_{y'}").replace(r"\beta'_y",r"\beta'_{y'}")
  s=s.replace(r"\frac{\beta''_x}{\beta''_x}",r"\frac{\beta''_y}{\beta''_x}").replace(r"\frac{\beta''_x}{\beta}",r"\frac{\beta''_y}{\beta}")
  s=s.replace(r"higher-order terms in $\beta''$",r"higher-order terms in $\bvec{\beta}''$")
 if i==294:
  s=s.replace(r'\omega',r'\bvec{\omega}').replace(r'\dd \Omega',r'\dd \bvec{\Omega}').replace(r'\Delta\Omega = -',r'\Delta\bvec{\Omega} = -')
 if 295<=i<=298:
  notes=re.findall(r'^\\fn\{.*\}$',s,re.M)
  for mark,fn in zip({295:['.*'],296:[r',\textsuperscript{*}',r'.\textsuperscript{†}'],297:['representation*'],298:['TENSORS*}']}[i],notes):
   s=s.replace(fn+'\n','').replace(mark,mark.split('\\')[0].replace('*','')+fn)
  s=s.replace('Tensors*','Tensors').replace('TENSORS}',r'TENSORS\protect\footnotemark}').replace(r'}\fn{The material',r'}\footnotetext{The material')
  s=s.replace(r'd\mathcal',r'\dd \mathcal').replace('dct',r'\dd ct').replace(r'd\lambda_',r'\dd \lambda_')
  if i==295:
   s=s.replace(r'\quad u^1',r'\quad u^i').replace(r'\dd x^1',r'\dd x^i').replace('v^1 =','v^i =').replace(r'\gamma v^1',r'\gamma v^i')
  if i==296:
   s=s[:s.index('TABLE 7.1')]+(root/'t71').read_text()+s.split(r'\end{tabular}')[1]
  if i==297:s=s.replace(r' e_',r' \vect e_').replace(r'\alpha e_',r'\alpha \vect e_')
 if i==299:
  s=s.split(r'\textbf{TABLE 7.2}')[0]+(root/'t72').read_text()
  s=s.replace(r'\partial_i$, or $d$',r'\partial_{\vect v}$ or $\mathbf d$').replace('e_u',r'\vect e_u').replace(' e_',r' \vect e_')
 if i in [299,300]:s=s.replace(r'\omega^',r'\bvec{\omega}^').replace(r', e_',r', \vect e_')
 if i>=301:
  if i in [301,302,303,304,305,306]:
   s=s.replace(r'\omega^',r'\bvec{\omega}^').replace(r'\vect{L}',r'\mat{L}')
   s=re.sub(r'(?<![\\a-zA-Z])e_',r'\\vect e_',s).replace(r'\vect \vect e_',r'\vect e_')
  if i==303:s=s.replace(r'\dd a','da').replace(r'\dd b','db')
  if i==311:s=movefn(s.replace('laboratory frame.*','laboratory frame.!fn!'),['!fn!',r'\textsuperscript{†}'])
  if i==313:s=movefn(s.replace('defined as*','defined as!fn!'),['!fn!',r'\textsuperscript{7}'])
  if i==322:s=movefn(s.replace('would be*','would be!fn!'),['!fn!'])
  if i==327:s=movefn(s.replace(r'$\beta$.*',r'$\beta$.!fn!'),['!fn!'])
  if i==328:s=s.replace(r'\eqn{7.35}',r'\tag{7.35}\label{eq:7.35-repeat}')
  if i==331:
   a,b=s.split('*In general,')
   b=b.replace('y=c}^2','y=c^2}').replace(r'\begin{equation*}',r'\[').replace(r'\end{equation*}',r'\]')
   s=a.replace('available.*','available.\\fn{In general,'+b.strip()+'}').replace(r'\frac{q}{\dd \tau} \frac{\dd A',r'\frac{q\,\dd A')
  if i==334:s=s.replace(r'\begin{enumerate}',r'\begin{enumerate}[start=3]')
  if i==335:s=s.replace(r"\dot{\xi}'",r'\xi^i').replace(r'\dot{\xi}',r'\xi')
  if i==315:s=s.replace('$x_z$','$xz$')
  if i==337:s=s.replace(r'\beta_\lambda',r'\beta_x')
  if i==338:s=s.replace(r'A_{\lambda v}',r'A_{\lambda\nu}')
  s=s.replace(r'\dd ^',r'\dd^')
 return s
if __name__=='__main__':
 s=''
 for i in range(285,int(sys.argv[1])+1):
  s+=fix(i,page(i,'7'))
 if int(sys.argv[1])==342:s=joinpages(problems(s,iter(range(1,33))))
 Path('chapter7.tex').write_text(s)
