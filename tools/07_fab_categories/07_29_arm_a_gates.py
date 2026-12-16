# Arm A adaptation of 07_19_gate_plots.py at 5a1c3fd.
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

rng=np.random.default_rng(19)
def spread(x,d=.28): return x+rng.uniform(-d,d,len(x))
ink='#102D44';muted='#405C71';grey='#74899C';amber='#C26914'
colors={'A':'#0064B5','B':'#007957'}
shade='#E2F5EF';gate='#28705F'
plt.rcParams.update({'font.size':14,'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':'#ADBFCD',
    'axes.spines.top':False,'axes.spines.right':False,'xtick.color':muted,'ytick.color':muted,
    'axes.labelpad':10,'pdf.fonttype':42})
summary=[]
def page(n,title,sub):
    global fig
    fig=plt.figure(figsize=(16,9))
    fig.text(.055,.927,'B7-H3    /    ARM A    /    STRUCTURAL SCREENING',color=muted,weight='bold')
    fig.text(.945,.927,f'{n:02d}   /   02',ha='right',color=muted,weight='bold')
    fig.text(.055,.837,title,size=27,weight='bold')
    fig.text(.055,.775,sub,size=15.5,color=muted)
def panel(j):
    ax=fig.add_axes([.095+.466*j,.234,.37,.405])
    ax.grid(True,lw=.7,color='#DCE6EB')
    ax.set_axisbelow(True)
    return ax
def cut(ax,x,y,right=True,top=True):
    a,b=ax.get_xlim();c,d=ax.get_ylim()
    ax.add_patch(Rectangle((x if right else a,y if top else c),b-x if right else x-a,d-y if top else y-c,
                           fc=shade,ec='none',zorder=-2))
    ax.axvline(x,color=gate,ls='--',lw=1.6,zorder=2)
    ax.axhline(y,color=gate,ls='--',lw=1.6,zorder=2)
def dots(ax,x,y,passed,arm,one=None):
    other=~passed
    if one is not None:
        other=other&~one
        ax.scatter(x[one],y[one],s=88 if len(x)<100 else 29,c=amber,alpha=.67,lw=.3,ec='white',zorder=3)
    ax.scatter(x[other],y[other],s=80 if len(x)<100 else 19,c=grey,alpha=.7 if len(x)<100 else .36,lw=0,zorder=2)
    ax.scatter(x[passed],y[passed],s=115 if len(x)<100 else 47,c=colors[arm],alpha=.94,lw=.65,ec='white',zorder=4)
def heading(ax,arm,name,passed,metric):
    n=len(passed);k=int(passed.sum())
    ax.text(0,1.1,name,transform=ax.transAxes,weight='bold',color=colors[arm],size=18)
    ax.text(1,1.1,f'{k:,} / {n:,}   ({100*k/n:.1f}%)',ha='right',transform=ax.transAxes,weight='bold',size=16)
    summary.append([metric,arm,n,k,round(100*k/n,3)])
def export(slug,legend,foot):
    handles=[Line2D([],[],marker='o',ms=9,color=c,lw=0,label=l) for c,l in legend]
    fig.legend(handles=handles,loc='center',bbox_to_anchor=(.5,.106),ncol=len(handles),
               frameon=False,fontsize=14,handletextpad=.3,columnspacing=2)
    fig.text(.5,.038,foot,ha='center',color=muted,size=12.8)
    fig.canvas.draw()
    for t in fig.texts:
        l,_,w,_=t.get_window_extent().bounds
        assert l>0 and l+w<fig.bbox.width,t.get_text()
    fig.savefig(out/f'arma_{slug}.png',dpi=240)
    plt.close(fig)
import json
conf=json.loads(Path('config/filters.yaml').read_text())['arm_a_local_confidence']
fx=conf['min_fv_plddt']; cy=conf['min_contact_plddt']
data=[r for r in read('07_10_arm_selection/07_10_arm_A.csv') if r['Review_order']]
assert len(data)==len({r['Candidate'] for r in data})==60
fv=col(data,'Fv_pLDDT'); contact=col(data,'Contact_pLDDT')
parent=np.array([r['Cohort']=='Parent Fv' for r in data])
passed=(fv>=fx)&(contact>=cy)
page(1,f'{passed.sum()} of 60 Arm A candidates met both local confidence cutoffs',
     f'Exploratory screen   •   Mean Fv pLDDT ≥{fx} and mean pLDDT of contacting Fv residues ≥{cy} in the selected AlphaFold 3 model.')
for j,(mask,arm,name) in enumerate([(parent,'A','Parent Fv'),(~parent,'B','Redesigned Fv and Fab')]):
    ax=panel(j)
    ax.set(xlim=(84,92),ylim=(56,87),xticks=range(84,93),yticks=range(60,86,5),
           xlabel='Mean Fv pLDDT',ylabel='Mean contact pLDDT')
    cut(ax,fx,cy)
    dots(ax,fv[mask],contact[mask],passed[mask],arm)
    heading(ax,arm,name,passed[mask],name)
    ax.text(85.25,85.3,'40 parent Fvs' if not j else '2 Fv variants + 18 Fabs',color=muted,fontsize=13,va='top')
export('local_confidence',[(colors['A'],'Parent pass'),(colors['B'],'Redesign pass'),(grey,'Below cutoff')],
       '07_10   •   One point per candidate. Contacts include off-site residues. Local confidence does not establish binding or pose accuracy.')
hits=col(data,'Hits'); clean=col(data,'Clean_hits')
page(2,f'{sum(hits>0)} Arm A candidates reached the target site, and {sum(clean>0)} had clean hits',
     'Four AlphaFold 3 predictions per candidate. A hit requires contact with ≥2 B7-H3 residues (126–129) within 4.5 Å.')
for j,(values,arm,name) in enumerate([(hits,'A','At least one site hit'),(clean,'B','At least one clean hit')]):
    ax=panel(j)
    ax.set(xlim=(84,92),ylim=(-.36,2.65),xticks=range(84,93),yticks=[0,1,2],
           xlabel='Mean Fv pLDDT of selected model',ylabel=('Clean hits' if j else 'Site hits')+' per 4 predictions')
    ax.axhspan(.5,2.65,color=shade,zorder=-2)
    ax.axhline(.5,color=gate,ls='--',lw=1.6)
    y=values.copy()
    y[values==0]=spread(y[values==0],.18)
    y[values==1]=spread(y[values==1],.09)
    dots(ax,fv,y,values>0,arm)
    heading(ax,arm,name,values>0,name)
    for i in np.flatnonzero(values==2):
        ax.text(fv[i],2.18,data[i]['Candidate'],ha='center',color=colors[arm],weight='bold')
export('site_contacts',[(colors['A'],'Site hit'),(colors['B'],'Clean hit'),(grey,'No qualifying hit')],
       '07_10   •   Clean hits have no AF3 clash flag or Fv–target atom pair below 2 Å. Vertical offsets separate points. Binding remains unverified.')
print(summary)
