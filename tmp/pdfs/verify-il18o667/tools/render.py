from pathlib import Path
import pymupdf as fitz,sys
from PIL import Image
import io
root=Path(__file__).resolve().parents[1]
def render(d,n,width):
 p=d[n-1]
 z=width/p.rect.width
 if n in (1,631) and d.name.endswith('Classical Mechanics.pdf'):
  raw=d.xref_stream_raw(p.get_images()[0][0]);i=raw.find(b'\xff\xd8',2)
  # Original streams contain a duplicate SOI and declare a restart interval without markers.
  if i==572 and raw[593:595]==bytes.fromhex('ffdd'):
   raw=raw[:i]+raw[i+2:593]+raw[599:]
  im=Image.open(io.BytesIO(raw))
  im.thumbnail((width,width*2))
  return im.convert('RGB')
 m=p.get_pixmap(matrix=fitz.Matrix(z,z))
 return Image.frombytes('RGB',(m.width,m.height),m.samples)
if __name__=='__main__':
 for k,file in [('old','Classical Mechanics.pdf'),('new','main.pdf')]:
  if len(sys.argv)>1 and k not in sys.argv:continue
  with fitz.open(root/file) as d:
   for n in range(1,len(d)+1):
    im=render(d,n,1320 if k=='old' else 1120)
    out=root/'proof'/k
    out.mkdir(parents=True,exist_ok=True)
    if k=='old':
     if n not in (1,631):im=im.convert('L')
     im.save(out/f'{n:03}.jpg',quality=95)
    else:im.save(out/f'{n:03}.png',compress_level=1)
    if n%50==0:print(n,flush=True)
