"""Illustrative coordinate graft from the saved 11_03 and paired TfR1 structures."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from pathlib import Path
out=Path(__file__).parent
root=Path('tfr1_mab')
name='ab_242_dldesign_3_HL'
src=root/'04_01_structure_validation/04_01_runs/28922894/models'/(name+'_data')/name/'seed-101_sample-0'
orig=[l for l in (out.parent/'11_03_complex/11_03_complex.pdb').read_text().splitlines() if l.startswith('ATOM')]
def xyz(l):return np.array([float(l[i:i+8]) for i in (30,38,46)])
def fit(a,b):
 u,_,v=np.linalg.svd((a-a.mean(0)).T@(b-b.mean(0)))
 m=u@np.diag([1,1,np.linalg.det(u@v)])@v
 return lambda x:(x-a.mean(0))@m+b.mean(0)
def axis(a,b,deg):
 r=Rotation.from_rotvec(np.deg2rad(deg)*(b-a)/np.linalg.norm(b-a)).as_matrix()
 return lambda x:(x-a)@r.T+a
def atoms(ls):return np.array([xyz(l) for l in ls])
def frame(ls,n):
 return np.array([next(xyz(l) for l in ls if int(l[22:26])==n and l[12:16].strip()==k) for k in ('N','CA','C')])
sc=[l for l in orig if l[21]=='S']
fc=[l for l in orig if l[21]=='H' and l[12:16].strip()!='OXT']
crop=[l for l in (root/'02_01_target_and_epitope/02_01_source_6WRV_apical.pdb').read_text().splitlines() if l.startswith('ATOM') and l[21]=='A' and l[12:16].strip()=='CA']
rows=[l.split() for l in next(src.glob('*_model.cif')).read_text().splitlines() if l.startswith('ATOM ')]
s0=np.array([a[10:13] for a in rows if a[6]=='S' and a[3]=='CA'],float)
s1=atoms([l for l in sc if l[12:16].strip()=='CA'])
align=fit(s0,s1)
assert np.max(np.linalg.norm(align(s0)-s1,axis=1))<.003
rec=[]
for a in rows:
 if a[6]!='T':continue
 l=crop[int(a[8])-1]
 assert l[17:20]==a[5]
 rec.append(f'ATOM      1 {(" "+a[3]):4s} {a[5]} R{l[22:26]}    '+''.join(f'{x:8.3f}' for x in align(np.array(a[10:13],float)))+f'  1.00{float(a[14]):6.2f}          {a[2]:>2s}')
fixed=[l for l in orig if l[21] not in 'SH']+fc
body=cKDTree(atoms(fixed))
far=cKDTree(atoms([l for l in fixed if l[21]!='H' or int(l[22:26])<478]))
pair=atoms(sc+rec)
dist=lambda tree,x:tree.query(x,distance_upper_bound=3.0)[0].min()
best=None
# Copy an existing GGGGS conformer. Sample terminal torsions for display.
for start in (115,120,125):
 linker=[l for l in sc if start<=int(l[22:26])<start+5]
 assert len(linker)==22
 graft=fit(frame(sc,start-1),frame(fc,478))
 n,ca,c=frame(fc,478)
 oxygen=next(xyz(l) for l in sc if int(l[22:26])==start-1 and l[12:16].strip()=='O')
 end=frame(sc,start+5)
 for offset in [0,30,-30,60,-60,90,-90,120,-120,150,-150,180]:
  tilt=axis(n,ca,offset)
  tail=[tilt(xyz(l)) for l in fc if int(l[22:26])==478 and l[12:16].strip() not in ('N','CA','O')]
  if dist(far,np.array(tail))<2.65:continue
  body=cKDTree(np.vstack([far.data,tail,n,ca]))
  for psi in range(0,360,30):
   spin1=axis(ca,c,psi)
   turn=lambda x:tilt(spin1(x))
   link=turn(graft(atoms(linker)))
   o=turn(graft(oxygen))
   if dist(cKDTree(tail[1:]),link)<2.7 or dist(far,link)<2.7 or dist(far,o[None])<2.5:continue
   dst=turn(graft(end))
   base=fit(frame(sc,1),dst)
   for phi in range(0,360,30):
    spin=axis(dst[0],dst[1],phi)
    test=spin(base(s1))
    error=np.linalg.norm(test-s1,axis=1).mean()
    if best and error>=best[0]:continue
    placed=spin(base(pair))
    if dist(body,placed)<2.9 or dist(cKDTree(link[:-6]),placed)<2.65 or dist(cKDTree(link),placed[9:])<2.65:continue
    best=(error,start,psi,phi,linker,link,o,placed,offset)
assert best
print('mean displacement, template, rotations',best[:4])
_,start,psi,phi,linker,link,o,placed,offset=best
print("offset",offset)
tilt=axis(n,ca,offset)
def update(l,x,chain,n):
 return l[:21]+chain+f'{n:4d}    '+''.join(f'{v:8.3f}' for v in x)+l[54:].rstrip()
fc=[update(l,tilt(xyz(l)),"H",478) if int(l[22:26])==478 else l for l in fc]
fc=[update(l,o,'H',478) if l[12:16].strip()=='O' and int(l[22:26])==478 else l for l in fc]
fc.extend(update(l,x,'H',479+int(l[22:26])-start) for l,x in zip(linker,link))
fc.extend(update(l,x,'H',483+int(l[22:26])) for l,x in zip(sc,placed))
receptor=[update(l,x,'R',int(l[22:26])) for l,x in zip(rec,placed[len(sc):])]
with (out/'11_05_b7h3_tfr1.pdb').open('w') as f:
 print('REMARK 900 ILLUSTRATIVE COMPOSITE. NOT AN INTACT COMPLEX PREDICTION.\nREMARK 900 T CD276 29-466. R TFRC FRAGMENT 150-400. A/L FAB A. B/M FAB B.\nREMARK 900 K/H FC. H479-483 GGGGS. H484-719 TFR1 SCFV. HINGES UNMODELED.\nREMARK 900 B VALUES MIX PARENT CONFIDENCE AND CRYSTAL VALUES.',file=f)
 serial=0
 for ch in 'ALBMKHTR':
  for l in (fc if ch=='H' else receptor if ch=='R' else [x for x in orig if x[21]==ch]):
   serial+=1
   print(f'ATOM  {serial:5d}'+l[11:],file=f)
  print('TER',file=f)
 print('END',file=f)
