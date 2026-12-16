"""Independent measurements from the saved coordinates and 11_02 viewer adaptation."""
from pathlib import Path
import json,csv
import numpy as np
from itertools import combinations
from scipy.spatial import cKDTree
out=Path(__file__).parent
rows=[l for l in (out/'11_03_complex.pdb').read_text().splitlines() if l.startswith('ATOM')]
coords=np.array([[float(l[i:i+8]) for i in [30,38,46]] for l in rows])
def ids(ch,res=None,atom=None):
 return [i for i,l in enumerate(rows) if l[21] in ch and (res is None or int(l[22:26])==res) and (atom is None or l[12:16].strip()==atom)]
def label(i):return rows[i][21]+rows[i][17:20]+rows[i][22:26].strip()+'-'+rows[i][12:16].strip()
chains='ALBMKHST'
trace={c:coords[ids(c,atom='CA')] for c in chains}
assert [len(trace[c]) for c in chains]==[226,218,222,213,219,222,236,438]
for a,b in combinations(['AL','BM','KH','S','T'],2):
 d=cKDTree(coords[ids(a)]).query(coords[ids(b)])[0].min()
 print(a,b,round(d,3))
 assert d>=2
for a,b in ['AK','BH','HS']:
 print(a+b,'CA gap',np.linalg.norm(trace[a][-1]-trace[b][0]))
for r in [104,189,215,322,407,433]:
 print('ND2',r,cKDTree(coords[ids(chains[:-1])]).query(coords[ids('T',r,'ND2')])[0])
sites=[]
with (out/'11_03_contacts.csv').open('w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['Arm','CD276','Fab_atom','Target_atom','Distance_A','Restrained','Contact_le_4.5A'])
 for g,patch in [('AL',range(126,130)),('BM',[228,229,232,234,236,238,240,241])]:
  a=ids(g);tree=cKDTree(coords[a]);hits=[]
  for r in patch:
   b=ids('T',r);d,j=tree.query(coords[b]);k=d.argmin()
   if d[k]<=4.5:hits.append(r)
   w.writerow([g[0],r,label(a[j[k]]),label(b[k]),round(d[k],3),int(r in (127,129,228,229)),int(d[k]<=4.5)])
  assert len(hits)>=2
  sites.extend(hits)
# Rigid display rotation only
rot=np.array([[0,-1,0],[1,0,0],[0,0,1]])
trace={c:p@rot for c,p in trace.items()}
html=(out.parent/'11_02_3d_model/11_02_template.html').read_text()
html=html.replace('3D assembly sketch','Restrained complex').replace("const colors={","const colors={T:'#757f92',").replace("of [['AL'","of [['T','B7-H3 · coral contacts'],['AL'").replace('Relative positions are illustrative.','Contacts were imposed. Binding remains unverified.').replace('segments.push([t[i-1],t[i],colors[c]])',f"segments.push([t[i-1],t[i],c==='T' && {sites}.includes(i+29)?'#ff4829':colors[c]])")
html=html.replace('/250,','/335,').replace('POINTS',json.dumps({c:p.round(2).tolist() for c,p in trace.items()}))
(out/'11_03_viewer.html').write_text(html)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
palette=dict(zip(chains,['#1265aa','#5795cf','#007961','#32aa94','#bb7824','#d7963a','#8543bd','#8591a5']))
fig,ax=plt.subplots(figsize=(8,9))
ax.set_aspect('equal');ax.axis('off')
seg=[]
for c,p in trace.items():
 for a,b in zip(p,p[1:]):
  if np.linalg.norm(a-b)<4.5:seg.append((a[2]+b[2],[a[:2],b[:2]],palette[c]))
seg.sort(key=lambda x:x[0])
ax.add_collection(LineCollection([v[1] for v in seg],colors=[v[2] for v in seg],linewidths=2.6,capstyle='round'))
for a,b in ['AK','BH','HS']:
 ax.plot(*np.array([trace[a][-1,:2],trace[b][0,:2]]).T,'--',color='#596e82',lw=1.3)
ax.scatter(*trace['T'][np.array(sites)-29,:2].T,s=45,color='#ff4829',edgecolors='white',zorder=5,label='Site contacts')
ax.autoscale_view()
ax.set_title('One B7-H3 ectodomain · Restrained complex',color='#143550',weight='bold',pad=15)
for c,label in zip('ABTHS',['412-MPNN025','B152','B7-H3','Fc','TfR1 scFv']):
 ax.plot([],[],color=palette[c],lw=5,label=label)
ax.legend(loc='upper center',bbox_to_anchor=(.5,0),ncol=3,frameon=False)
fig.text(.51,-.01,'Contacts were imposed. Dashed lines mark unmodeled junctions.',ha='center')
fig.savefig(out/'11_03_preview.png',dpi=180,bbox_inches='tight')
