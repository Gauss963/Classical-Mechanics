from show import *
d=fitz.open('build/part-'+sys.argv[1]+'.pdf')
p=d[-1]
p.get_pixmap(clip=(61,49,537,327),matrix=fitz.Matrix(3,3)).save(q/'f.png')
