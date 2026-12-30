from manual import *
a=lines('11')
for i,j in [(103,113),(137,141),(217,239),(553,557)]:
 a[i]=fn(a[i],a[j]);a[j]='\x00'
for i in range(127,133):a[i]='\x00'
for i in range(599,618):
 if 'enumerate}' in a[i]:a[i]='\x00'
for n,i in enumerate([600,602,609,616],1):a[i]=str(n)+'. '+a[i][6:]
for i,h in [(72,'Perturbations and the KAM Theorem'),(311,'Bifurcations and Parametric Resonance')]:
 a[i]=a[i].replace(r'\sect',r'\sect['+h+']')
for i,key,lbl in [(272,'8a','a'),(279,'8bc',r'b\&c'),(299,'10a','a'),(304,'10b','b')]:
 num=key.rstrip('abc')
 caption=a[i].split(') ',1)[1]
 a[i]=r'''\begin{figure}[htbp]
\centering
\input{figures/fig11.'''+key+'}\n'+r'\figcaption{11.'+num+'('+lbl+')}{'+caption+(r'\label{fig:11.'+num+'}' if lbl=='a' else '')+'\n\\end{figure}'
for i,j in [(203,196),(206,208),(242,244),(279,274),(284,286),(299,296),(304,307),(562,559)]:
 a[j]+='\n'+a[i]
 a[i]='\x00'
 if a[i-1]=='':a[i-1]='\x00'
 if a[i+1]=='':a[i+1]='\x00'
a[396]=a[396].replace('succes-','successively')
a[449]=a[449][7:]
a[399]=r'''\begin{table}[htbp]
\centering\small
\tabcaption{11.1}{'''+a[399].split('} ',1)[1]+'}'
a[400]=r'''\setlength{\tabcolsep}{5pt}
\renewcommand{\arraystretch}{1.13}
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}rrrrrrrr@{}}
\toprule'''
a[401]=r'&\multicolumn{2}{c}{Normal, $a=2.0$}&\multicolumn{2}{c}{Normal, $a=3.2$}&\multicolumn{3}{c}{Chaotic, $a=4.0$}\\'
a[402]=r'\cmidrule(lr){2-3}\cmidrule(lr){4-5}\cmidrule(l){6-8}'
a[403]+='\n\\midrule'
for i in range(405,447,2):a[i]='\x00'
a[447]='\\bottomrule\n\\end{tabular*}\n\\end{table}'
a[448]='\x00'
a[455]+='\n'+a[456]+'\n'+a[457]+'\n'+a[458]+'\n'+a[459]+'\n'+a[460]+'\n'+a[461]+'\n\\clearpage'
for i in range(456,462):a[i]='\x00'
s=tidy(finish(initprobs(edited(a,[],{}))))
s=s.replace(r'\notation','').replace(r'\end{problem}'+'\n\n'+r'\begin{problem}{5}',r'\begin{problem}{5}')
s=re.sub(r'\\fr\{(\d+)\}',r'\1',s)
s=s.replace('Hénon-Heiles','Hénon--Heiles').replace(' e^{',r' \ee^{')
Path('chapter11.tex').write_text(s)
s=re.sub(r"([pq])'_(\d)\^2",r"\1_\2^{\\prime 2}",s)
Path('chapter11.tex').write_text(s)
s=s.replace(r'\figcaption{11.8(b\&c)}',r'\renewcommand{\thefigure}{11.8(b\&c)}\caption')
Path('chapter11.tex').write_text(s)
