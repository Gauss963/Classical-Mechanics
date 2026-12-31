from manual import *
def tags(s):
 def f(m):
  x,n=re.subn(r'\\quad \(\\text\{([AB]\.\w+)\}\)',r'\\eqn{\1}',m[0])
  return x.replace('equation*','equation') if n else x
 return re.sub(r'\\begin\{equation\*\}.*?\\end\{equation\*\}',f,s,flags=re.S)
if __name__=='__main__':
 a=lines('A')
 a[2]=r'''\let\oldchaptitle\chaptitle
\renewcommand{\chaptitle}[1]{\parbox[c]{.7\linewidth}{\centering\fontsize{23}{27}\selectfont #1}}
\titlespacing*{\chapter}{0pt}{0pt}{5ex}
\chap{Euler Angles in Alternate Conventions and Cayley--Klein Parameters}{Euler Angles in Alternate\\Conventions and\\Cayley--Klein Parameters}
\let\chaptitle\oldchaptitle
\titlespacing*{\chapter}{0pt}{0pt}{12ex}
\chaptermark{Euler Angles and Cayley--Klein Parameters}'''
 for i in [26,68]:
  a[i-1]=r'{\small\setlength{\arraycolsep}{3pt}'+a[i-1]
  a[i+1]+='}'
 for i in [6,36,72]:
  a[i]=a[i].replace('e^{',r'\ee^{').replace('i',r'\ii ').replace(r'\s\ii n',r'\sin').replace(r'al\ii gned','aligned').replace(r'ph\ii ','phi').replace(r'ps\ii ','psi').replace(r'beg\ii n','begin').replace(r'r\ii ght','right')
 for i in [42,48,82,86]:a[i]=a[i].replace(r'$\omega',r'$\bvec{\omega}')
 s=tags(finish(edited(a,[],{}))).replace(r'\vect{',r'\mat{').replace(r'\mathbf{',r'\mat{').replace(r'\textbf{BCD}',r'$\mat{BCD}$').replace(r'{y CONVENTION}',r'{$y$ CONVENTION}').replace('{xyz CONVENTION}',r'{$xyz$ CONVENTION}')
 Path('appendixA.tex').write_text(s)
