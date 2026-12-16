"""Illustrative rigid placement. Run from mab. See README for sources."""
import numpy as np,json
from pathlib import Path
from scipy.spatial import cKDTree
from itertools import combinations
out=Path(__file__).parent
fasta=(out.parent/'11_01_fusion_inputs/11_01_components.fasta').read_text().splitlines()[1::2]
codes=dict(zip('ALA CYS ASP GLU PHE GLY HIS ILE LYS LEU MET ASN PRO GLN ARG SER THR VAL TRP TYR'.split(),'ACDEFGHIKLMNPQRSTVWY'))
lines={}
for arm,ids in [('A','AL'),('B','BM')]:
 p=out.parent/'07_25_fab_process'/f'07_25_Fab_{arm}.pdb'
 for c,i in zip('HL',ids):
  lines[i]=[l for l in p.read_text().splitlines() if l.startswith('ATOM ') and l[21]==c]
lines['S']=[]
name='ab_242_dldesign_3_HL'
p=Path('tfr1_mab/04_01_structure_validation/04_01_runs/28922894/models')/(name+'_data')/name/'seed-101_sample-0'
for l in next(p.glob('*model.cif')).read_text().splitlines():
 if l.startswith('ATOM '):
  a=l.split()
  if a[6]=='S':
   lines['S'].append(f'ATOM      1 {(" "+a[3]):4s} {a[5]} S{int(a[8]):4d}    '+''.join(f'{float(x):8.3f}' for x in a[10:13])+f'  1.00{float(a[14]):6.2f}          {a[2]:>2s}')
for c in 'KH':
 lines[c]=[l for l in (out/'11_02_fc_reference.pdb').read_text().splitlines() if l.startswith('ATOM') and l[21]==c and int(l[22:26])>=239]
xyz={c:np.array([[float(l[j:j+8]) for j in (30,38,46)] for l in ls]) for c,ls in lines.items()}
ca={c:[i for i,l in enumerate(ls) if l[12:16].strip()=='CA'] for c,ls in lines.items()}
for c,s in zip('ALBMS',fasta):
 assert ''.join(codes[lines[c][i][17:20]] for i in ca[c])==s,c
def trace(c):return xyz[c][ca[c]]
def unit(x):return x/np.linalg.norm(x)
def frame(y,x):
 y=unit(y); z=unit(np.cross(x,y))
 return np.stack([np.cross(y,z),y,z]).T
def move(group,start,source,end,target=np.eye(3)):
 for c in group:xyz[c]=(xyz[c]-start)@source@target.T+end
k,h=map(trace,'KH')
top=(k[0]+h[0])/2
move('KH',top,frame(top-(k[-80:].mean(0)+h[-80:].mean(0))/2,h.mean(0)-k.mean(0)),np.zeros(3))
for heavy,light,fc,side in [('A','L','K',-1),('B','M','H',1)]:
 a,b=trace(heavy),trace(light)
 move(heavy+light,a[-1],frame((a[:100].mean(0)+b[:100].mean(0))/2-a[-1],b.mean(0)-a.mean(0)),trace(fc)[0]+[side*9,11,0],frame([side*.88,.75,0],[side,-1,0]))
s=trace('S')
move('S',s[0],frame(s.mean(0)-s[0],s[-90:].mean(0)-s[:90].mean(0)),trace('H')[-1]+[6,-15,0],frame([.4,-1,0],[1,0,0]))
for a,b in combinations(['AL','BM','KH','S'],2):
 x,y=[np.vstack([xyz[c] for c in g]) for g in [a,b]]
 print(a,b,round(cKDTree(x).query(y)[0].min(),2))
print({c:len(ca[c]) for c in ca})
with (out/'11_02_assembly.pdb').open('w') as f:
 print('REMARK 900 ILLUSTRATIVE RIGID ASSEMBLY. NO COVALENT JUNCTIONS BUILT.\nREMARK 900 A/L FAB A, B/M FAB B, K/H REFERENCE FC, S TFR1 SCFV.\nREMARK 900 SOURCE B FACTORS MIX AF3 PLDDT AND CRYSTAL B VALUES.',file=f)
 n=0
 for c in 'ALBMKHS':
  for l,v in zip(lines[c],xyz[c]):
   n+=1
   print(f'ATOM  {n:5d}'+l[11:21]+c+l[22:30]+''.join(f'{x:8.3f}' for x in v)+l[54:].rstrip(),file=f)
  print('TER',file=f)
 print('END',file=f)
template=out/'11_02_template.html'
if template.exists():
 (out/'11_02_viewer.html').write_text(template.read_text().replace('POINTS',json.dumps({c:trace(c).round(2).tolist() for c in ca})))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
palette=dict(zip('ALBMKHS',['#1265aa','#5795cf','#007961','#32aa94','#bb7824','#d7963a','#8543bd']))
fig,ax=plt.subplots(figsize=(8,9))
ax.set_aspect('equal')
ax.axis('off')
seg=[]
for c in palette:
 p=trace(c)
 for a,b in zip(p,p[1:]):
  if np.linalg.norm(a-b)<4.5:seg.append((a[2]+b[2],[a[:2],b[:2]],palette[c]))
seg.sort(key=lambda v:v[0])
ax.add_collection(LineCollection([v[1] for v in seg],colors=[v[2] for v in seg],linewidths=3,capstyle='round'))
for a,b in ['AK','BH','HS']:
 ax.plot(*np.array([trace(a)[-1,:2],trace(b)[0,:2]]).T,'--',color='#596e82',lw=1.3)
ax.autoscale_view()
ax.set_title('B7-H3 × TfR1   /   Illustrative assembly',color='#143550',weight='bold',pad=15)
for c,label in zip('ABHS',['412-MPNN025','B152','IgG1 Fc','TfR1 scFv']):
 ax.plot([],[],color=palette[c],lw=5,label=label)
ax.legend(loc='upper center',bbox_to_anchor=(.5,0),ncol=4,frameon=False)
fig.text(.51,.035,'Dashed lines indicate unmodeled junctions',ha='center')
fig.savefig(out/'11_02_preview.png',dpi=180,bbox_inches='tight')
