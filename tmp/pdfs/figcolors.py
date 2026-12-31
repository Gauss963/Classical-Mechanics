from pathlib import Path
import re
def color(n, colors,pattern,replace,labels=None,special=()):
 f=Path('figures/fig'+n+'.tex')
 s=f.read_text()
 i=iter(colors.split())
 s=re.sub(re.escape(pattern),lambda m:replace.replace('#',next(i)),s)
 for k,v in (labels or {}).items():
  s=re.sub(r'\\node\[lab\]( at \([^)]*\) \{'+re.escape(k)+')',lambda m:r'\node[lab,text='+v+']'+m[1],s)
 for a,b in special:s=s.replace(a,b)
 f.write_text(s)
color('3-14','Orbit Field Spin Energy',r'\draw[line width=',r'\draw[#,line width=',{r'$\varepsilon='+e+'$':c for e,c in zip(['0','0.5','0.75','0.9'],'Orbit Field Spin Energy'.split())},[('(757,187)','(761,180)'),('(825,222)','(831,217)')])
for n in ['16','17']:
 color('3-'+n,'Orbit Field Spin',r'\draw[line width=.9pt] plot',r'\draw[#,line width=1pt] plot',{r'$\varepsilon='+e+'$':c for e,c in zip(['0.5','0.3','0.1'],'Orbit Field Spin'.split())},[('line width=1.7pt,-{Stealth[length=12pt,width=13.5pt,inset=2.5pt]}','Field,line width=.8pt,-{Stealth[length=6pt,width=5pt]}'),('(776,1241)','(759,1231)'),('(772.5,926.5)','(777.5,920.5)')])
color('3-15','',r'xyzxyz','',{'\\fontsize{9.3}{11}\\selectfont aphelion distance':'Orbit','\\fontsize{9.3}{11}\\selectfont perihelion distance':'Spin'},[(r'\draw[line width=1.9pt,line cap=butt] (963,1042) -- (522,1178.5) -- (971.5,1311.5);',r'\draw[Orbit,line width=1.7pt] (963,1042) -- (522,1178.5);'+'\n'+r'  \draw[Spin,line width=1.7pt] (522,1178.5) -- (971.5,1311.5);'),('(758.5,1137)','(778.5,1141)'),('(755.5,1212)','(778.5,1207)')])
color('3-22','Field Orbit Spin Energy',r'\draw[curve]',r'\draw[curve,#]',{'$s_3$':'Field','$s_2$':'Orbit','$s_1$':'Spin'},[('(562,931)','(556,935)'),('(796,1102)','(800,1099)')])
color('3-23','Field Spin Spin',r'\draw[curve]',r'\draw[curve,#]',{'$E>E_2$':'Field','$E=E_1$':'Spin'})
for n,seq,pat in [('28','Field Orbit Spin',']'),('29','Orbit Spin Field',',rotate')]:
 color('3-'+n,seq,r'\draw[curve'+pat,r'\draw[curve,#'+pat,{'$m_1$':'Orbit','$m_2$':'Spin','$m_3$':'Field'},[('(728,164)','(728,155)')])
color('4-07','',r'xyzxyz','',special=[(r'\definecolor{Ground}{gray}{.76}\definecolor{Disc}{gray}{.92}\definecolor{Shadow}{gray}{.48}',r'\definecolor{Ground}{HTML}{EFF4F7}\definecolor{Disc}{HTML}{B7DEE8}\definecolor{Shadow}{HTML}{7EA7BA}'),('turn/.style={line width=.6pt','turn/.style={Spin,line width=.85pt'),('(430,516)','(422,508)'),('(843,514)','(836,506)'),('(932.5,543.5)','(954,535)'),('(955,686)','(962,687)'),('(977,652)','(982,647)'),('(526,792)','(530,795)')])
p=Path('chapter5.tex')
s=p.read_text().replace(r"T'_{ijk\ldots}(\vect{x}')",r"T'_{ijk}(\vect{x}')").replace(r'T_{lmn\ldots}(\vect{x}). \eqn{5.10}',r'T_{lmn}(\vect{x}). \eqn{5.10}')
p.write_text(s)
