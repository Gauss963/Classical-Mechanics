import fitz,pathlib,sys,difflib
D=pathlib.Path(pathlib.Path('tmp/pdfs/dir').read_text().strip())
a=fitz.open('main.pdf');b=fitz.open(D/'main.pdf')
for n in (95,259,260,426,461):
 p,q=a[n-1],b[n-1]
 print(n,'\n'.join(list(difflib.unified_diff(p.get_text().splitlines(),q.get_text().splitlines(),n=0))[:14]))
 for v in [p,q]:
  print([(s['text'][:13],s['font'],round(s['size'],2),tuple(map(int,s['origin']))) for b in v.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans'] if len(s['text'])>22][:6])
