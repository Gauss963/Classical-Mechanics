from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import tempfile,sys
files=sorted(p for pat in ['compare.html','*.tex','cover/*.tex','figures/*.tex','figures/plots/*.pdf','tools/*.py','tools/*.c','tools/*.csv','tools/*.tpl','tools/*.cjs','*.md','proof/*.tsv'] for p in Path('.').glob(pat) if not p.name.startswith('part-'))
dest=Path(sys.argv[1]) if len(sys.argv)>1 else Path(tempfile.mkdtemp(prefix='source-',dir='tmp/pdfs'))
a='classical-mechanics-latex.zip' if len(sys.argv)>1 else 'tmp/pdfs/test.zip'
with ZipFile(a,'w',ZIP_DEFLATED,compresslevel=9) as z:
 for p in files:z.write(p)
with ZipFile(a) as z:
 assert z.testzip() is None
 if len(sys.argv)==1:z.extractall(dest)
 for p in files:
  if (dest/p).exists() and p.suffix in ('.tex','.pdf','.csv','.c','.tpl','.tsv','.html'):assert p.read_bytes()==(dest/p).read_bytes(),p
  assert z.read(str(p))==p.read_bytes()
print(dest)
