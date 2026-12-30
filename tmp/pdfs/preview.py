from show import *
sheet1=Image.new('RGB',(1500,3*535),'#ccc')
for i,name in enumerate(sys.argv[1:]):
 d=fitz.open('figures/plots/11.'+name+'.pdf')
 page=d[0];z=min(497/page.rect.width,532/page.rect.height);pix=page.get_pixmap(matrix=fitz.Matrix(z,z))
 im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
 sheet1.paste(im,(500*(i%3),535*(i//3)))
sheet1.save(q/'prev.png')
