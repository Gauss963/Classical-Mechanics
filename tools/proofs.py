"""Build the offline concordance from the compiled labels, original page markers and source files.
Run after tectonic --keep-intermediates --keep-logs main.tex.
"""
from collections import defaultdict
from pathlib import Path
import csv, json, re
import pymupdf as fitz
root=Path(__file__).resolve().parents[1]
out=root/'proof'
out.mkdir(exist_ok=True)
d=fitz.open(root/'main.pdf')
names=d.resolve_names()
def target(k):
    return names[k]['page']+1
def dump(name,columns,rows):
    with (out/(name+'.tsv')).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(columns.split())
        w.writerows(rows)
toc=d.get_toc()
prefix=next(p for level,title,p in toc if title.startswith('Survey of'))-1
aux=(root/'main.aux').read_text()
labels={k:target(v) for k,v in re.findall(r'\\newlabel\{([^}]+)\}.*?\}\{([^{}]+)\}\{\}\}',aux)}
contents=[s for s in (root/'main.toc').read_text().splitlines() if s.startswith(r'\contentsline')]
assert len(contents)==len(toc)
for (level,title,p),line in zip(toc[1:],contents[1:]):
    page,link=re.search(r'\}\{(\d+)\}\{([^{}]+)\}%',line).groups()
    assert int(page)+prefix==p==target(link),(title,page,p,link)
# Where a float precedes/follows its TeX insertion point, match its original caption.
original={'1.3':17,'1.5':24,'1.7':37,'2.3a':49,'2.7':66,'3.4':88,'3.5':88,
          '3.6':89,'3.7':89,'3.10':91,'3.12':97,'3.16':106,'3.18':113,'3.25':125,
          '3.26':125,'3.30':133,'4.3':145,'4.4':150,'4.9':173,'4.10':173,'4.11':177,
          '5.1':194,'5.3':202,'5.4':211,'5.9':224,'5.10':227,'6.7':277,'6.8':278,
          '6.9':278,'10.7':486,'11.8bc':510,'11.10b':513}
files=['preface']+['chapter'+str(n) for n in range(1,14)]+['appendixA','appendixB','bibliography','authors','bookindex']
headings=[(t,p) for l,t,p in toc if l==1]
assert len(files)==len(headings)
sections=[[1,'封面',1],[2,'書名頁',3],[3,'目錄',5]]
pages={1:['','封面',1,'cover.tex',1],2:['','書名頁',3,'publication.tex',1]}
for i,f in enumerate('v vi vii viii'.split(),3):
    pages[i]=[f,'目錄',i+2,'main.tex',next(j for j,s in enumerate((root/'main.tex').read_text().splitlines(),1) if r'\tableofcontents' in s)]
eqs=[];items=[];illustrations=[];sections_all=[]
for stem,(title,opening) in zip(files,headings):
    file=stem+'.tex'
    lines=(root/file).read_text().splitlines()
    ch=stem.removeprefix('chapter').removeprefix('appendix')
    sec=0
    first=True
    for num,line in enumerate(lines,1):
        line=line.split('%')[0]
        for match in re.finditer(r"\\(origpage|eqn|label|bookfig|tabcaption|input|hypertarget|begin\{problem\})\{([^}]+)\}|\\(sect)\b",line):
            cmd,key,sect=match.groups()
            if cmd=='origpage':
                scan=int(key)+9 if key.isdecimal() else {'ix':7,'x':8,'xi':9}[key]
                assert scan not in pages
                p=target('original.'+key)
                if first:
                    sections.append([scan,(ch+'　' if ch.isdigit() or ch in ('A','B') else '')+title,opening])
                    first=False
                pages[scan]=[key,title,p,file,num]
            elif cmd=='eqn' or (cmd=='label' and key.startswith('eq:')):
                k=key.removeprefix('eq:')
                eqs.append([k.removesuffix('-repeat'),scan,labels['eq:'+k],file,num])
            elif sect:
                sec+=1
                k=f'{ch}.{sec}'
                sections_all.append([k,scan,labels['sec:'+k],file,num])
            elif cmd=='begin{problem}':
                k=ch+'.'+key
                items.append(['Problem '+k,scan,scan-9,labels['prob:'+k],file,num,''])
            elif cmd=='tabcaption':
                i=106 if key=='3.1' else scan
                items.append(['Table '+key,i,i-9,labels['tab:'+key],file,num,''])
            elif cmd=='hypertarget' and key.startswith('extra.'):
                items.append(['Table (p. '+str(scan-9)+')',scan,scan-9,target(key),file,num,''])
            elif cmd=='bookfig' or (cmd=='input' and key.startswith('figures/fig')):
                raw=key.removeprefix('figures/fig')
                asset='figures/fig'+raw+'.tex'
                assert (root/asset).is_file()
                k=re.sub('-0?','.',raw.replace('-ex','-'))
                if 'exercise.'+raw in names:
                    label='Diagram '+k
                    p=target('exercise.'+raw)
                    i=scan
                else:
                    i=original.get(k,scan)
                    ref={'5.11a':'5.11','5.11b':'5.11','11.8a':'11.8(a)','11.10a':'11.10(a)','11.10b':'11.10(b)'}.get(k,k)
                    p=labels['fig:'+ref]
                    label='Fig. '+k
                illustrations.append(asset)
                items.append([label,i,i-9,p,file,num,asset])
assert set(illustrations)==set(str(p.relative_to(root)) for p in (root/'figures').glob('fig*.tex'))
assert len(illustrations)==len(set(illustrations))
assert len(eqs)==sum(k.startswith('eq:') for k in labels)
assert len(sections_all)==sum(k.startswith('sec:') for k in labels)
assert sum(x[0].startswith('Problem') for x in items)==sum(k.startswith('prob:') for k in labels)
assert set(pages)==set(range(1,648))
items.sort(key=lambda v:v[1])
rows=[]
for i in range(1,648):
    folio,title,anchor,file,line=pages[i]
    hits=[(k,p) for k,n,p,*_ in eqs if n==i]
    figs=[(k,p) for k,n,_,p,*_ in items if n==i]
    start=[p for n,t,p in sections if n==i]
    pp=[anchor,*start]+[p for k,p in hits+figs]
    if 3<=i<=6:
        pp+=[5,6] if i==3 else [5,6,7] if i==4 else [6,7] if i==5 else [7,8]
    elif i==630:
        pp.append(pages[631][2]-1)
    elif i==647:
        pp.append(len(d))
    elif i<647 and pages[i+1][1]==title:
        pp.append(pages[i+1][2])
    elif 7<=i<647 and i!=631:
        pp.append(pages[i+1][2]-1)
    rows.append([i,folio,title,next(t for n,t,p in reversed(sections) if n<=i),anchor,min(pp),max(pp),file,line,', '.join(k for k,p in hits),', '.join(k for k,p in figs)])
dump('pages','scan folio title part pdf_anchor pdf_first pdf_last source line equations items',rows)
dump('equations','equation scan pdf source line',eqs)
dump('sections','section scan pdf source line',sections_all)
dump('items','item scan folio pdf source line drawing',items)
for category,tag in [('figures',('Fig.','Diagram')),('tables',('Table',))]:
    dump(category,'item scan folio pdf source line drawing',[x for x in items if x[0].startswith(tag)])
data={'subsections': [v[:3] for v in sections_all], 'sections':sections,'pages':rows,'eqs':[v[:3] for v in eqs],'figures':[v[:4] for v in items]}
s=(root/'tools/compare.tpl').read_text().replace('__DATA__',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
(root/'compare.html').write_text(s.replace('__SCANS__',str(len(rows))).replace('__LENGTH__',str(len(d))))
print(len(d),'PDF pages,',len(rows),'scans,',len(eqs),'equation tags,',len(illustrations),'figures,',len(items),'items')
