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

ink='#102D44';muted='#405C71';grey='#74899C'
blue='#0064B5';green='#007957'
shade='#E2F5EF';gate='#28705F'
plt.rcParams.update({'font.size':14,'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':'#ADBFCD',
    'axes.spines.top':False,'axes.spines.right':False,'xtick.color':muted,'ytick.color':muted,
    'axes.labelpad':10,'pdf.fonttype':42})

def page(n,title,sub):
    global fig
    fig=plt.figure(figsize=(16,9))
    fig.text(.055,.927,'B7-H3    /    ARM A    /    STRUCTURAL SCREENING',color=muted,weight='bold')
    fig.text(.945,.927,f'{n:02d}   /   02' if n else "60 CANDIDATES",ha='right',color=muted,weight='bold')
    fig.text(.055,.837,title,size=27,weight='bold')
    fig.text(.055,.775,sub,size=15.5,color=muted)
def panel():
    ax=fig.add_axes([.095,.244,.843,.47])
    ax.grid(True,lw=.7,color='#DCE6EB')
    ax.set_axisbelow(True)
    return ax
def cut(ax,x,y,right=True,top=True):
    a,b=ax.get_xlim();c,d=ax.get_ylim()
    ax.add_patch(Rectangle((x if right else a,y if top else c),b-x if right else x-a,d-y if top else y-c,
                           fc=shade,ec='none',zorder=-2))
    ax.axvline(x,color=gate,ls='--',lw=1.6,zorder=2)
    ax.axhline(y,color=gate,ls='--',lw=1.6,zorder=2)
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
def plot_points(y,mask,c):
    ax.scatter(fv[mask],y[mask],s=106,c=c,ec='white',lw=.85,alpha=.92,zorder=4)
passed=(fv>=fx)&(contact>=cy)
page(1,f'{passed.sum()} of {len(data)} Arm A candidates met both local confidence cutoffs',
     f'Exploratory screen   •   Mean Fv pLDDT ≥{fx} and mean contact pLDDT ≥{cy} in the selected AlphaFold 3 model.')
ax=panel()
ax.set(xlim=(84.6,91.6),ylim=(57,87),xticks=range(85,92),yticks=range(60,86,5),
       xlabel='Mean Fv pLDDT',ylabel='Mean pLDDT of contacting Fv residues')
cut(ax,fx,cy)
plot_points(contact,~passed,grey)
plot_points(contact,passed,green)
ax.text(85.24,83.5,f'{passed.mean():.1%} passed',size=19,color=gate,weight='bold')
export('local_confidence',[(green,f'Met both cutoffs ({passed.sum()})'),(grey,f'Below cutoff ({sum(~passed)})')],
       '07_10   •   One dot per candidate. Contacts include off-site residues. Local confidence does not establish binding or pose accuracy.')
hits=col(data,'Hits'); clean=col(data,'Clean_hits')
page(2,f'{sum(hits>0)} of {len(data)} Arm A candidates reached the intended B7-H3 site',
     'Four predictions per candidate. A site hit requires contact with at least two of residues 126–129 within 4.5 Å.')
ax=panel()
ax.set(xlim=(84.6,91.6),ylim=(-.38,2.52),xticks=range(85,92),yticks=[0,1,2],
       xlabel='Mean Fv pLDDT of selected model',ylabel='Site hits in four predictions')
ax.axhspan(.5,2.52,color=shade,zorder=-2)
ax.axhline(.5,color=gate,ls='--',lw=1.6)
y=hits.copy()
for n in [0,1]:
    placed=[]
    for i in np.argsort(fv):
        if hits[i]!=n: continue
        dy=next(d for d in [0,.14,-.14,.28,-.28] if all(abs(fv[i]-x)>.105 or d!=v for x,v in placed))
        placed.append((fv[i],dy))
        y[i]+=dy
for mask,color in [(hits==0,grey),((hits>0)&(clean==0),blue),(clean>0,green)]:
    plot_points(y,mask,color)
for i in np.flatnonzero(hits==2):
    ax.text(fv[i],2.16,data[i]['Candidate'],ha='center',color=gate,weight='bold')
export('site_contacts',[(green,f'At least one clean hit ({sum(clean>0)})'),(blue,f'Only hits with clashes ({sum((hits>0)&(clean==0))})'),(grey,f'No site hit ({sum(hits==0)})')],
       '07_10   •   Clean hits have no AF3 clash flag or Fv–target atom pair below 2 Å. Vertical offsets separate points. Binding remains unverified.')

# One shared coordinate system for confidence and site engagement.
page(0,'Arm A local confidence and B7-H3 site contacts',
     f'{passed.sum()} met both exploratory pLDDT cutoffs. Of those, {sum(passed & (hits>0))} reached the intended site and {sum(passed & (clean>0))} had a clean hit.')
ax=panel()
ax.set(xlim=(84.6,91.6),ylim=(57,87),xticks=range(85,92),yticks=range(60,86,5),
       xlabel='Mean Fv pLDDT',ylabel='Mean pLDDT of contacting Fv residues')
cut(ax,fx,cy)
ax.text(85.18,83.5,f'Fv ≥ {fx}   •   Contact ≥ {cy}',color=gate,weight='bold',size=16)
legend=[]
for i,(mask,c,m,label) in enumerate([
        (hits==0,grey,'o','No site hit'),
        ((hits>0)&(clean==0),blue,'^','Site hit with clashes only'),
        (clean>0,green,'D','At least one clean hit')]):
    ax.scatter(fv[mask],contact[mask],s=[72,158,145][i],marker=m,c=c,ec='white',lw=.8,zorder=3+i)
    legend.append(Line2D([],[],marker=m,color=c,lw=0,ms=10,label=f'{label} ({sum(mask)})'))
for i in np.flatnonzero(hits==2):
    x,y=fv[i],contact[i]
    ax.annotate(data[i]['Candidate']+'  2/4',(x,y),xytext=(x-.48 if x==88 else x+.43,79),
                arrowprops=dict(arrowstyle='-',color=green,shrinkB=9),ha='center',color=green,weight='bold',zorder=6)
fig.legend(handles=legend[::-1],loc='center',bbox_to_anchor=(.5,.106),ncol=3,frameon=False,fontsize=14)
fig.text(.5,.038,'One marker per antibody. Axes show the selected model. Symbols summarize four predictions. Only A232 and A275 hit twice.',ha='center',color=muted,size=12.8)
assert len(fig.axes)==1 and sum(len(g.get_offsets()) for g in ax.collections)==60
fig.savefig(out/'arma_combined.png',dpi=240)
plt.close(fig)
