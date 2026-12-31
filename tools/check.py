"""Validate the compiled book after tools/proofs.py. Add --images or --parts for local assets."""
from pathlib import Path
import csv, re, sys
import pymupdf as pdf
root=Path(__file__).resolve().parents[1]
proof=root/'proof'
def table(stem):
    with (proof/(stem+'.tsv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def checklog(path):
    issues=[s for s in path.read_text(errors='replace').splitlines()
            if re.search(r'^!|Overfull|Underfull|Missing character|Warning:|multiply defined|undefined references',s)]
    assert not issues,(path,issues)
checklog(root/'main.log')
d=pdf.open(root/'main.pdf')
names=d.resolve_names()
assert all(0<=v['page']<len(d) for v in names.values())
assert all(1<=p<=len(d) for _,_,p in d.get_toc())
assert len(d)==488, 'Expected 488 pages. Run tools/book.py with intermediate files retained.'
for level,title,page in d.get_toc():
    if level!=1 or not 11<=page<470:continue
    spans=[s for b in d[page-1].get_text('dict')['blocks'] for line in b.get('lines',[]) for s in line['spans']]
    assert spans[1]['origin'][1]-spans[0]['origin'][1]>54,(title,'heading spacing')
assert not d[0].get_images() and d[0].get_drawings()
pages=table('pages')
assert [int(r['scan']) for r in pages]==list(range(1,648))
anchors=[int(r['pdf_anchor']) for r in pages]
assert anchors==sorted(anchors)
assert set(range(1,len(d)+1))=={2,4}.union(*(set(range(int(r['pdf_first']),int(r['pdf_last'])+1)) for r in pages))
for r in pages[6:]:
    assert names['original.'+r['folio']]['page']+1==int(r['pdf_anchor']),r
for k,n in [('equations',1670),('sections',105),('items',504),('figures',151),('tables',13)]:
    rows=table(k)
    assert len(rows)==n,k
    for r in rows:
        p=pages[int(r['scan'])-1]
        assert int(p['pdf_first'])<=int(r['pdf'])<=int(p['pdf_last']),(r,p)
        assert (root/r['source']).is_file()
        if r.get('drawing'):assert (root/r['drawing']).is_file()
    print(k,len(rows))
labels=set(re.findall(r'\\newlabel\{([^}]+)',(root/'main.aux').read_text()))
sources='\n'.join((root/f).read_text() for f in sorted(set(r['source'] for r in pages[6:])))
for macro,key in [('er','eq'),('fr','fig'),('tr','tab'),('probr','prob'),('chr','ch'),('sr','sec'),('pgr','original')]:
    for k in re.findall(r'\\'+macro+r'\{([^{}]+)\}',sources):
        if key=='original':assert 'original.'+k in names,k
        else:assert key+':'+k in labels or (key=='eq' and 'eq:'+k+'a' in labels),(key,k)
ex={r['item']:r['pdf'] for r in table('items')}
assert ex['Diagram 12.11']==ex['Problem 12.11']
links=0
blank=[]
for i,p in enumerate(d,1):
    assert abs(p.rect.height-841.89)<1 and abs(p.rect.width-595.28)<1,i
    for link in p.get_links():
        links+=1
        assert 0<=link.get('page',-1)<len(d),(i,link)
    if not p.get_text().strip():blank.append(i)
assert blank==[2,4,anchors[630]],blank
for i in blank:
    assert min(d[i-1].get_pixmap(colorspace=pdf.csGRAY).samples)==255,i
print(len(d),'pages,',links,'links,',len(d.get_toc()),'bookmarks,',len(names),'destinations, blank pages',blank)
if '--parts' in sys.argv:
    for stem in ['front',*map(str,range(1,14)),'A','B','bibliography','authors','bookindex']:
        path=root/'build'/('part-'+stem)
        checklog(path.with_suffix('.log'))
        with pdf.open(path.with_suffix('.pdf')) as part:
            for p in part:
                p.get_pixmap(matrix=pdf.Matrix(.5,.5))
            print(stem,len(part))
if '--images' in sys.argv:
    from PIL import Image
    from render import render
    for kind,ext,n in [('old','jpg',647),('new','png',len(d))]:
        for i in range(1,n+1):
            path=proof/kind/f'{i:03d}.{ext}'
            with Image.open(path) as a:
                if kind=='new':
                    b=render(d,i,1120)
                    assert a.size==b.size and a.tobytes()==b.tobytes(),path
                else:a.verify()
        print(kind,n,'images checked')
