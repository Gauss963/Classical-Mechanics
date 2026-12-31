from show import *
files=sorted(Path('figures').glob('fig[1-6]-*.tex'))
d=fitz.open('build/visual.pdf')
assert len(d)==len(files)
lo,hi,width,cols=map(int,sys.argv[1:])
ims=[]
for i in range(lo-1,hi):
 p=d[i];pix=p.get_pixmap(matrix=fitz.Matrix(2,2))
 im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
 im=im.crop(im.convert('L').point(lambda x:255 if x<230 else 0).getbbox())
 im.thumbnail((width-22,420))
 ims.append((files[i].stem,im))
rh=[max(x.height for _,x in ims[j:j+cols])+40 for j in range(0,len(ims),cols)]
a=Image.new('RGB',(width*cols,sum(rh)),'white')
for i,(n,x) in enumerate(ims):
 t=sum(rh[:i//cols]);l=i%cols*width
 ImageDraw.Draw(a).text((l+9,t+3),n,fill='red')
 a.paste(x,(l+(width-x.width)//2,t+25))
a.save(q/'figs.png')
