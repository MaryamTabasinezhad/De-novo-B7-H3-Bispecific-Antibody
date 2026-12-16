from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from itertools import combinations
out=Path(__file__).parent
rows=[l for l in (out/'11_05_b7h3_tfr1.pdb').read_text().splitlines() if l.startswith('ATOM')]
X=np.array([[float(l[i:i+8]) for i in (30,38,46)] for l in rows])
C=np.array([l[21] for l in rows])
N=np.array([int(l[22:26]) for l in rows])
A=np.array([l[12:16].strip() for l in rows])
group=np.where((C=='H')&(N>=484),'S',np.where((C=='H')&(N>=479),'J',C))
def pick(s):return np.isin(group,list(s))
for c in 'ALBMKHJSTR':
 y=X[pick(c)&(A=='CA')]
 print(c,len(y),y.mean(0).round(1))
for a,b in combinations(['AL','BM','KH','J','S','T','R'],2):
 i=np.where(pick(a))[0];j=np.where(pick(b))[0]
 q=cKDTree(X[i]).sparse_distance_matrix(cKDTree(X[j]),4.6,output_type='coo_matrix')
 u,v=i[q.row],j[q.col]
 ok=(C[u]!=C[v])|(abs(N[u]-N[v])>1)
 if ok.any():
  k=np.argmin(np.where(ok,q.data,np.inf))
  print(a,b,round(q.data[k],3),rows[u[k]][12:26],rows[v[k]][12:26])
for n in range(478,484):
 a,b=[X[(C=='H')&(N==r)&(A==atom)][0] for r,atom in [(n,'C'),(n+1,'N')]]
 print(n,round(np.linalg.norm(a-b),3))
for a,b,site in [('AL','T',[126,127,128,129]),('BM','T',[228,229,232,234,236,238,240,241]),('S','R',[208,210,211,212,215])]:
 tree=cKDTree(X[pick(a)])
 print(a,b,[(n,round(float(tree.query(X[pick(b)&(N==n)])[0].min()),3)) for n in site])
from scipy.spatial.distance import cdist
for n in range(477,485):
 i=np.where((C=='H')&(N==n))[0];j=np.where((C=='H')&(N==n+1))[0]
 d=cdist(X[i],X[j])
 for u,r in enumerate(i):
  for v,s in enumerate(j):
   if d[u,v]<2.4 and (A[r],A[s]) not in [('CA','N'),('C','N'),('C','CA'),('O','N')]:print('near',n,A[r],A[s],d[u,v])
codes=dict(zip('ALA CYS ASP GLU PHE GLY HIS ILE LYS LEU MET ASN PRO GLN ARG SER THR VAL TRP TYR'.split(),'ACDEFGHIKLMNPQRSTVWY'))
seqs=(out.parent/'11_01_fusion_inputs/11_01_components.fasta').read_text().splitlines()[1::2]
for g,ref in zip('ALBMSJ',seqs+['GGGGS']):
 assert ''.join(codes[rows[k][17:20]] for k in np.where(pick(g)&(A=='CA'))[0])==ref
print('Verified all five component sequences and GGGGS')
for g,first,last in [('T',29,466),('R',150,400)]:
 assert np.array_equal(N[pick(g)&(A=='CA')],np.arange(first,last+1))
print('Verified CD276 and TFRC residue ranges')
