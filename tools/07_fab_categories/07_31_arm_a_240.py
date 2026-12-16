# Model-level version of 07_29_arm_a_gates.py at 36f30a5.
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
    fig.text(.055,.927,'B7-H3    /    ARM A    /    STRUCTURAL SCREENING',color=muted,weight='bold')
    fig.text(.945,.927,f'{n:02d}   /   02' if n else "240 PREDICTIONS",ha='right',color=muted,weight='bold')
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
data=read('07_30_arm_a_rank/07_30_models.csv')
assert len(data)==len({(r['Candidate'],r['Seed'],r['Sample']) for r in data})==240
assert len({r['Candidate'] for r in data})==60
fv=col(data,'Fv_pLDDT')
contact=col(data,'Contact_pLDDT')
site=col(data,'Hotspots')
passed=(fv>=fx)&(contact>=cy)
hit=site>=2
assert np.array_equal(hit,col(data,'Hit'))
page(0,'Local confidence and site contacts in 240 Arm A predictions',
     'Each dot represents one AlphaFold 3 model. The 60 antibodies have four predictions each. Shading marks each criterion.')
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
left.set(ylim=(54,86),yticks=range(55,86,5),ylabel='Mean contact pLDDT')
cut(left,fx,cy)
left.text(70.6,83.4,f'Fv ≥ {fx}   /   Contact ≥ {cy}',color=gate,weight='bold',size=13)
right.set(ylim=(-.55,4.6),yticks=range(5),ylabel='Target-site residues contacted')
right.axhspan(1.5,4.6,color=shade,zorder=-2)
right.axhline(1.5,color=gate,ls='--',lw=1.6)
right.text(70.6,4.14,'≥2 residues',color=gate,weight='bold',size=13)
# Keep x exact and offset coincident counts vertically without crossing a half-integer.
y=site.copy()
for v in np.unique(site):
    placed=[]
    for i in np.argsort(fv,kind='stable'):
        if site[i]!=v: continue
        options=[0]+[s*j for j in range(1,45) for s in (1,-1)]
        d=.14 if v else .056
        shift=next(k*.01 for k in options if all(((fv[i]-x)/d)**2+((k*.01-z)/(1.23*d))**2>=1 for x,z in placed))
        placed.append((fv[i],shift))
        y[i]+=shift
for ax,yy,qualified in [(left,contact,passed),(right,y,hit)]:
    for mask,c in [(~qualified,grey),(qualified,green)]:
        size=17 if ax is left else (32 if c==green else 8)
        ax.scatter(fv[mask],yy[mask],s=size,c=c,marker='o',edgecolor='white',lw=.25,zorder=4,alpha=.78)
right.text(86,4.08,' + '.join(sorted(data[i]['Candidate'] for i in np.flatnonzero(site==4))),
           ha='right',va='center',weight='bold',size=12,color=gate)
legend=[Line2D([],[],marker='o',ms=9,color=c,lw=0,label=t)
        for c,t in [(green,'Meets panel criterion'),(grey,'Below threshold')]]
fig.legend(handles=legend,loc='center',bbox_to_anchor=(.5,.106),ncol=2,frameon=False,fontsize=14,handletextpad=.25)
fig.text(.5,.038,'A uses exploratory cutoffs. B counts CD276 residues 126–129 within 4.5 Å, including hits with clashes. Vertical offsets separate points.',ha='center',size=12.5,color=muted)
assert all(sum(len(g.get_offsets()) for g in a.collections)==240 for a in (left,right))
print(passed.sum(),hit.sum(),sum(hit & passed))
fig.savefig(out/'arma_combined_240.png',dpi=200)
for ax in (left,right):
    reference=ax.get_yticklabels()[0]
    for tick in ax.get_xticklabels():
        tick.set_fontproperties(reference.get_fontproperties())
        tick.set_color(reference.get_color())
fig.savefig(out/'arma_240_x70_to_100.png',dpi=200)
