from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parents[1]
build=root/'build'
build.mkdir(exist_ok=True)
source=(root/'main.tex').read_text()
for key in sys.argv[1:]:
    s=source.split(r'\begin{document}')[0]+r'\begin{document}'+'\n'
    if key=='front':
        s+=source.split(r'\begin{document}')[1].split(r'\mainmatter')[0]
    else:
        s+=r'\mainmatter'+'\n'
        if key.isnumeric():f='chapter'+key; s+=r'\setcounter{chapter}{'+str(int(key)-1)+'}\n'
        elif key in ['A','B']:f='appendix'+key;s+=r'\appendix\setcounter{chapter}{'+str(ord(key)-65)+'}\n'
        else:f=key;s+=r'\backmatter'+'\n'
        s+=r'\input{'+f+'}\n'
    p=root/f'part-{key}.tex'
    p.write_text(s+'\\end{document}\n')
    try:subprocess.run(['tectonic','--keep-logs','--keep-intermediates','-o',str(build),p.name],cwd=root,check=True)
    finally:p.replace(build/p.name)
