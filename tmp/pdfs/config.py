import sys,re
from pathlib import Path
root=Path('tmp/pdfs')
starts=dict(zip([*map(str,range(1,14)),'A','B','bib','authors','index','end'],[10,43,79,143,193,247,285,343,377,439,492,535,567,610,614,626,632,634,648]))
ends=dict(zip(starts,[n-1 for n in list(starts.values())[1:]]))
titles=dict(zip(['7','8','9','10','11','12','13','A','B','bib','authors','index'],['The Classical Mechanics of the Special Theory of Relativity','The Hamilton Equations of Motion','Canonical Transformations','Hamilton--Jacobi Theory and Action-Angle Variables','Classical Chaos','Canonical Perturbation Theory','Introduction to the Lagrangian and Hamiltonian Formulations for Continuous Systems and Fields','Euler Angles in Alternate Conventions and Cayley--Klein Parameters','Groups and Algebras','Selected Bibliography','Author Index','Subject Index']))
def folio(i):return i-9
def texfile(c):return ('chapter'+c if c.isnumeric() else 'appendix'+c if c in ['A','B'] else dict(bib='bibliography',authors='authors',index='bookindex')[c])+'.tex'
