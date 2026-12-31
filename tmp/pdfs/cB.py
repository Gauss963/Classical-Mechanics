from cA import *
a=lines('B')
for i,j in [(4,19),(118,136),(221,223)]:
 a[i]=fn(a[i],a[j]);a[j]='\0'
for n,(i,j,width) in enumerate([(23,32,'.76'),(98,111,'.95'),(151,168,'.97'),(196,203,'.76'),(206,213,'.76')],1):
 if n<=4:a[i-1]=r'\begin{table}[htbp]\centering\tabcaption{B.'+str(n)+'}{'+a[i-1].split('} ',1)[1]+'}'
 else:a[i]=r'\begin{center}'+a[i]
 a[i]=a[i].replace('tabular}',r'tabular*}{'+width+r'\linewidth}{@{\extracolsep{\fill}}').replace('}{@','{@',1) if False else (r'\begin{center}' if n==5 else '')+r'\renewcommand{\arraystretch}{1.12}\begin{tabular*}{'+width+r'\linewidth}{@{\extracolsep{\fill}}'+['c|cccc','c|ccc|ccc','c|cccccccc','c|ccc','lcc'][n-1]+r'@{}}\toprule'
 a[j]=r'\bottomrule\end{tabular*}'+(r'\end{table}' if n<=4 else r'\end{center}')
 for k in range(i+1,j):
  if not a[k]:a[k]='\0';continue
  if n==1:a[k]=' & '.join('$'+x.strip().replace('i',r'\ii')+'$' if x.strip() else '' for x in a[k][:-2].split('&'))+r' \\'
  if n in [4,5]:a[k]=re.sub(r'& ([+-]?\d+)',r'& $\1$',a[k])
  if k==i+1 or k==104:a[k]+=r'\midrule'
for i in (78,89):a[i]=r'\begin{enumerate}[label={},leftmargin=3em]'
for i in (34,36,38,128,132,190,236,240,249,253,263,265,267,269,271,273,280):
 a[i]=re.sub(r'(?<![a-zA-Z_])i(?![a-zA-Z])',r'\\ii ',a[i]).replace('2i\\epsilon',r'2\ii\epsilon').replace('e^{',r'\ee^{')
a[263]=a[263].replace(r'\hbar',r'h')
a[253]=a[253].replace(r'\vect{e}',r'\ee')
a[265]=a[265].replace('|x|',r'\lvert x\rangle')
a[269]=a[269].replace('|p|',r'\lvert p\rangle')
for i,k,l in [(267,'x','alpha'),(271,'p','beta')]:
 a[i]=a[i].split('|')[0]+r'\lvert '+k+r'\rangle = \lvert \ '+chr(92)+l+'+'+k+r'\rangle, \quad (\text{B.'+str(23+(i-267)//4)+'})'
a[275]=a[275].replace('chances','changes')
a[280]=a[280].replace(r'\vect{il}',r'\ii\mat{I}')
a[286]=a[286].replace('|p',r'|\vect{p}')
a[295]=a[295].replace(r'\vect{B}',r'\bvec{\beta}').replace(r'[[\gamma - 1]',r'[\{\gamma-1\}').replace(r'[(\gamma + 1)',r'[\{\gamma+1\}')
a[318]=a[318].replace(r'\emph{m}\textsubscript{\emph{l}}',r'$m_I$')
s=tags(tidy(finish(edited(a,[],{}))))
s=s.replace(r'\vect{I}',r'\mat{I}').replace(r'\lvert \ ',r'\lvert ')
Path('appendixB.tex').write_text(s)
