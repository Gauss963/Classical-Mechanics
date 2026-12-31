from pathlib import Path
p=Path('figures/figB.3.tex')
s=p.read_text()
s=s.replace(r'\node[quark,#5] at (#1,#2) {$#6$};',r'\node[quark] at (#5) {$#6$};')
import re
xy=iter('187,167 299,167 229,199 119,282 397,282 272,314 191,323 295,326 249,346 152,432 318,431 117,466 390,465 191,501 346,482 214,466 762,139 859,139 799,177 693,243 943,243 834,274 749,291 859,290 814,320 616,353 744,386 907,386 1034,353 679,402 944,403 741,449 858,449 807,418 786,484'.split())
s=re.sub(r'(\\statept.*)\{[^{}]*\}\{([udsct]+)\}',lambda m:m[1]+'{'+next(xy)+'}{'+m[2]+'}',s)
s=s.replace('(154,329)','(154,336)').replace('{165}{334}','{165}{343}').replace('{319}{344}','{319}{341}').replace('(330,340)','(330,335)').replace('{below left}{n}', '{below left}{n}').replace('{above left}{n}','{above=2pt}{n}').replace('{above right}{p}','{above=2pt}{p}').replace('right=5pt,fill=Shade','right=5pt,fill=Shade').replace('{right,fill=Shade','{right=2pt,fill=Shade').replace('(786,516)--(792,350)','(786,467)--(792,350)').replace('(799,171)','(799,162)').replace('{above,fill=Shade}','{above,fill=Shade}').replace('{right=7pt}', '{right=10pt}').replace('{right=5pt}', '{right=9pt}')
p.write_text(s)
