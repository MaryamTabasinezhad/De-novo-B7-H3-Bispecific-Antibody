"""Exploratory constrained rigid placement, run at project root."""
from pathlib import Path
import sys
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.spatial import cKDTree
from scipy.optimize import minimize
from itertools import combinations
out=Path(__file__).parent
base=out.parent/'11_02_3d_model'
lines=(base/'11_02_assembly.pdb').read_text().splitlines()
lines+=[l[:21]+'T'+l[22:] for l in open('data/processed/target_ensemble/human_4ig_afdb_v6_oriented.pdb') if l.startswith('ATOM') and 29<=int(l[22:26])<=466]
groups=['AL','BM','KHS','T']
ls=[[l for l in lines if l.startswith('ATOM') and l[21] in g] for g in groups]
X=[np.array([[float(l[k:k+8]) for k in (30,38,46)] for l in row]) for row in ls]
def idx(c,lo=0,hi=999,atom=None):
 i=next(i for i,g in enumerate(groups) if c in g)
 return np.array([j for j,l in enumerate(ls[i]) if l[21]==c and lo<=int(l[22:26])<=hi and (not atom or l[12:16].strip()==atom)])
def ca(c):return idx(c,atom='CA')
assert np.array_equal([int(ls[3][i][22:26]) for i in ca('T')],np.arange(29,467))
def unit(x):return x/np.linalg.norm(x)
def frame(y,x):
 y=unit(y);z=unit(np.cross(x,y))
 return np.stack([np.cross(y,z),y,z]).T
def rot(v):return Rotation.from_rotvec(v).as_matrix()
site=[[126,127,128,129],[228,229,232,234,236,238,240,241]]
tips=[];ends=[];starts=[ca(c)[0] for c in 'KH']
origins=[]
for i,(h,l) in enumerate(['AL','BM']):
 # Broad loop windows in the input's one-based sequence indices
 tips.append(np.concatenate([idx(h,27,35),idx(h,50,64),idx(h,98,108-i*4),idx(l,25,34),idx(l,50,56),idx(l,89,97)]))
 ends.append(ca(h)[-1])
 p=X[i][tips[i]].mean(0)
 r=frame(X[i][ends[i]]-p,X[i][ca(l)[:100]].mean(0)-p)
 anchor=X[3][np.concatenate([idx('T',a,a) for a in ([127,129] if not i else [228,229])])].mean(0)
 center=anchor+([4,-8,-1] if not i else [8,0,5])
 direction=unit(np.array([167,-63,83])-center)
 target=rot(direction*float(sys.argv[1+i]))@frame(direction,[0,1,0])
 X[i]=(X[i]-p)@r@target.T+center
 origins.append(center)
origins.append(np.array([168.,-63.,83.]))
X[2]=X[2]@frame([-1,0,-.25],[0,1,1]).T+origins[-1]
ref=[X[i]-origins[i] for i in range(3)]
# Sparse collision candidates using fixed bounding boxes, rebuilt on each evaluation.
def evaluate(q):
 q=q.reshape(3,6)
 V=[ref[i]@rot(q[i,3:]/35).T for i in range(3)]
 Y=[V[i]+origins[i]+q[i,:3] for i in range(3)]+[X[3]]
 force=[np.zeros_like(a) for a in Y]
 loss=0.
 def add(i,j,a,b,d,w,repel=False):
  nonlocal loss
  vec=Y[i][a]-Y[j][b];length=np.linalg.norm(vec,axis=1)
  e=length-d
  if repel:e=np.minimum(0,e)
  loss+=w*e@e
  g=vec*(2*w*e/length)[:,None]
  np.add.at(force[i],a,g);np.add.at(force[j],b,-g)
 for i in range(2):
  add(i,2,[ends[i]],[starts[i]],10,2)
  for a in ([127,129] if not i else [228,229]):
   b=idx_cache[a]
   dist,near=cKDTree(Y[i][tips[i]]).query(Y[3][b])
   k=dist.argmin()
   add(i,3,[tips[i][near[k]]],[b[k]],3.8,10)
 for i,j in combinations(range(4),2):
  a,b=Y[i],Y[j]
  ii=np.where(np.all((a>b.min(0)-3.3)&(a<b.max(0)+3.3),1))[0]
  if not len(ii):continue
  jj=np.where(np.all((b>a[ii].min(0)-3.3)&(b<a[ii].max(0)+3.3),1))[0]
  if not len(jj):continue
  pairs=cKDTree(a[ii]).sparse_distance_matrix(cKDTree(b[jj]),3.25,output_type='coo_matrix')
  if pairs.nnz:add(i,j,ii[pairs.row],jj[pairs.col],3.25,3,True)
 grad=[]
 for i in range(3):
  e=np.minimum(0,Y[i][:,2]-18)
  loss+=e@e;force[i][:,2]+=2*e
  torque=np.cross(V[i],force[i]).sum(0)
  v=q[i,3:]/35;t=np.linalg.norm(v)
  if t>1e-6:
   torque=torque-(1-np.cos(t))/t**2*np.cross(v,torque)+(t-np.sin(t))/t**3*np.cross(v,np.cross(v,torque))
  grad.extend([*force[i].sum(0),*(torque/35)])
 return loss,np.array(grad)
idx_cache={a:idx('T',a,a) for a in site[0]+site[1]}
sol=minimize(evaluate,np.zeros(18),method='L-BFGS-B',jac=True,options=dict(maxiter=600,ftol=1e-10))
print(sol.fun,sol.nit,sol.message)
for i,q in enumerate(sol.x.reshape(3,6)):
 X[i]=ref[i]@rot(q[3:]/35).T+origins[i]+q[:3]
for i,j in combinations(range(4),2):
 print(groups[i],groups[j],cKDTree(X[i]).query(X[j])[0].min())
for i in range(2):
 print('gap',np.linalg.norm(X[i][ends[i]]-X[2][starts[i]]),'site',[(a,round(float(cKDTree(X[i][tips[i]]).query(X[3][idx_cache[a]])[0].min()),2)) for a in site[i]])
print('min z',min(a[:,2].min() for a in X[:3]))
with (out/'11_03_complex.pdb').open('w') as f:
 print('REMARK 900 EPITOPE-RESTRAINED RIGID HYPOTHESIS. NOT AN AF3 COMPLEX PREDICTION.\nREMARK 900 T CD276 29-466. A/L FAB A. B/M FAB B. K/H FC. S SCFV.\nREMARK 900 HINGE AND FC-SCFV LINKER NOT BUILT. SOURCE B VALUES MIXED.',file=f)
 serial=0
 for row,coords in zip(ls,X):
  for l,x in zip(row,coords):
   if l[21]!=row[0][21] and l[21]!=last:print('TER',file=f)
   last=l[21];serial+=1
   print(f'ATOM  {serial:5d}'+l[11:30]+''.join(f'{v:8.3f}' for v in x)+l[54:].rstrip(),file=f)
  print('TER',file=f)
 print('END',file=f)
