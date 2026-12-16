# Model-level version of 07_31_arm_a_244.py at c793be3.
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

out=Path('reports/pitchdeck')
def read(pattern,sep=','):
    path,=Path('results').glob(pattern)
    with path.open() as f: return list(csv.DictReader(f,delimiter=sep))
def col(rows,k):
    return np.array([float(r[k]) for r in rows])

ink='#102D44';muted='#405C71';grey='#858585'
green='#007957'
shade='#BDECCB';gate='#28705F'
plt.rcParams.update({'font.size':14,'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':'#ADBFCD',
    'axes.spines.top':False,'axes.spines.right':False,'xtick.color':muted,'ytick.color':muted,
    'axes.labelpad':10,'pdf.fonttype':42})

def page(n,title,sub):
    global fig
    fig=plt.figure(figsize=(16,9))
    fig.text(.055,.927,'B7-H3    /    ARM B    /    STRUCTURAL SCREENING',color=muted,weight='bold')
    fig.text(.945,.927,f'{n:02d}   /   02' if n else "244 PREDICTIONS",ha='right',color=muted,weight='bold')
    fig.text(.055,.837,title,size=27,weight='bold')
    fig.text(.055,.775,sub,size=15.5,color=muted)
def cut(ax,x,y,right=True,top=True):
    a,b=ax.get_xlim();c,d=ax.get_ylim()
    ax.add_patch(Rectangle((x if right else a,y if top else c),b-x if right else x-a,d-y if top else y-c,
                           fc=shade,ec='none',zorder=-2))
    ax.axvline(x,color=gate,ls='--',lw=1.6,zorder=2)
    ax.axhline(y,color=gate,ls='--',lw=1.6,zorder=2)
import json
conf=json.loads(Path('config/filters.yaml').read_text())['arm_a_local_confidence']
fx,cy=conf['min_fv_plddt'],conf['min_contact_plddt']
data=read('07_32_arm_b_rank/07_32_models.csv')
assert len(data)==len({(r['Candidate'],r['Run'],r['Seed'],r['Sample']) for r in data})==244
assert len({r['Candidate'] for r in data})==30
fv=col(data,'Fv_pLDDT')
contact=col(data,'Contact_pLDDT')
import os
from scipy.spatial import cKDTree
root=Path(os.environ['MAB_SCRATCH_ROOT'])
patch={228,229,232,234,236,238,240,241}
def contacts(r):
    path=root/r['Source']
    offset=187 if r['Run'] in ('Crop','Pilot') else 28
    limits={'H':117,'L':106 if r['Candidate']=='B152' else 111}
    fv_atoms=[]; target=[]; numbers=[]
    for line in path.open():
        if not line.startswith('ATOM '): continue
        a=line.split()
        chain,pos=a[6],int(a[8])
        if chain=='T' and pos+offset in patch:
            target.append(a[10:13]); numbers.append(pos+offset)
        elif chain[0] in 'HL' and (r['Run']!='Fab' or pos<=limits[chain[0]]):
            fv_atoms.append(a[10:13])
    assert set(numbers)==patch
    dist=cKDTree(np.array(fv_atoms,float)).query(np.array(target,float))[0]
    return sorted(set(np.array(numbers)[dist<=4.5]))
with open('results/07_33_arm_b_244/07_33_contacts.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['Rank','Candidate','Run','Seed','Sample','Count','CD276'])
    for r in data:
        hits=contacts(r)
        r['Hotspots']=len(hits)
        w.writerow([r[k] for k in ('Rank','Candidate','Run','Seed','Sample')]+[len(hits),' '.join(map(str,hits))])
site=col(data,'Hotspots')
print(np.unique(site,return_counts=True))
passed=(fv>=fx)&(contact>=cy)
hit=site>=2

page(0,'Local confidence and site contacts in 244 Arm B predictions',
     'Each dot represents one AlphaFold 3 model. The 30 antibodies span 120 cropped and 124 intact-target predictions.')
left,right=[fig.add_axes([.095+.466*j,.234,.37,.405]) for j in range(2)]
for ax,t,mask,color in [(left,'A   Local confidence',passed,green),
                        (right,'B   Target-site hits',hit,green)]:
    ax.set(xlim=(70,100),xticks=range(70,101,5),xlabel='Mean Fv pLDDT')
    for tick in ax.get_xticklabels():
        tick.set_fontproperties(matplotlib.font_manager.FontProperties(
            fname="/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-ExtraLight.ttf", size=tick.get_fontsize()))
    ax.grid(True,lw=.7,color='#DCE6EB')
    ax.set_axisbelow(True)
    ax.text(0,1.1,t,transform=ax.transAxes,weight='bold',size=18,color=color)
    ax.text(1,1.1,f'{mask.sum()} / {len(data)}   ({mask.mean():.1%})',transform=ax.transAxes,ha='right',weight='bold',size=16)
left.set(ylim=(54,96),yticks=range(55,96,5),ylabel='Mean contact pLDDT')
cut(left,fx,cy)
left.text(70.6,92.4,f'Fv ≥ {fx}   /   Contact ≥ {cy}',color=gate,weight='bold',size=13)
right.set(ylim=(-.55,8.6),yticks=range(9),ylabel='Target-site residues contacted')
right.axhspan(1.5,8.6,color=shade,zorder=-2)
right.axhline(1.5,color=gate,ls='--',lw=1.6)
right.text(70.6,7.85,'≥2 residues',color=gate,weight='bold',size=13)
# Keep x exact and offset coincident counts vertically without crossing a half-integer.
y=site.copy()
for v in np.unique(site):
    placed=[]
    for i in np.argsort(fv,kind='stable'):
        if site[i]!=v: continue
        options=[0]+[s*j for j in range(1,45) for s in (1,-1)]
        d=.085 if v else .056
        shift=next(k*.01 for k in options if all(((fv[i]-x)/d)**2+((k*.01-z)/(1.23*d))**2>=1 for x,z in placed))
        placed.append((fv[i],shift))
        y[i]+=shift
for ax,yy,qualified in [(left,contact,passed),(right,y,hit)]:
    for mask,c in [(~qualified,grey),(qualified,green)]:
        size=17 if ax is left else (32 if c==green else 8)
        ax.scatter(fv[mask],yy[mask],s=size,c=c,marker='o',edgecolor='white',lw=.25,zorder=4,alpha=.78)
legend=[Line2D([],[],marker='o',ms=9,color=c,lw=0,label=t)
        for c,t in [(green,'Meets panel criterion'),(grey,'Below threshold')]]
fig.legend(handles=legend,loc='center',bbox_to_anchor=(.5,.106),ncol=2,frameon=False,fontsize=14,handletextpad=.25)
fig.text(.5,.038,'A uses exploratory cutoffs. B counts CD276 residues 228, 229, 232, 234, 236, 238, 240, 241 within 4.5 Å, including hits with clashes. Dots offset vertically in B.',ha='center',size=11.5,color=muted)
assert all(sum(len(g.get_offsets()) for g in a.collections)==244 for a in (left,right))
print(passed.sum(),hit.sum(),sum(hit & passed))

for ax in (left,right):
    reference=ax.get_yticklabels()[0]
    for tick in ax.get_xticklabels():
        tick.set_fontproperties(reference.get_fontproperties())
        tick.set_color(reference.get_color())
fig.savefig(out/'armb..png',dpi=200)
