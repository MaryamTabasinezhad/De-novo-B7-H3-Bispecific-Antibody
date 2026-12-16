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

ink='#102D44';muted='#405C71';grey='#858585'
green='#007957'
shade='#D4F1DF';gate='#28705F'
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
for mask,color in [(hits==0,grey),(hits>0,green)]:
    plot_points(y,mask,color)
for i in np.flatnonzero(hits==2):
    ax.text(fv[i],2.16,data[i]['Candidate'],ha='center',color=gate,weight='bold')
export('site_contacts',[(green,f'At least one site hit ({sum(hits>0)})'),(grey,f'No site hit ({sum(hits==0)})')],
       '07_10   •   Clean hits have no AF3 clash flag or Fv–target atom pair below 2 Å. Vertical offsets separate points. Binding remains unverified.')

# Match the canvas, axes and typography of 07_19_06_confidence.png.
page(0,'Local confidence and target-site contacts in 60 Arm A antibodies',
     'One point per antibody. Green shading marks the qualifying region in each panel. Vertical offsets separate overlapping hit counts.')
left,right=[fig.add_axes([.095+.466*j,.234,.37,.405]) for j in range(2)]
for ax,t,mask,color in [(left,'A   Local confidence',passed,green),
                        (right,'B   Target-site hits',hits>0,green)]:
    ax.set(xlim=(84.65,91.45),xticks=range(85,92),xlabel='Mean Fv pLDDT')
    ax.grid(True,lw=.7,color='#DCE6EB')
    ax.set_axisbelow(True)
    ax.text(0,1.1,t,transform=ax.transAxes,weight='bold',size=18,color=color)
    ax.text(1,1.1,f'{mask.sum()} / {len(data)}   ({mask.mean():.1%})',transform=ax.transAxes,ha='right',weight='bold',size=16)
left.set(ylim=(58,86),yticks=range(60,86,5),ylabel='Mean contact pLDDT')
cut(left,fx,cy)
left.text(85.24,83.4,f'Fv ≥ {fx}   /   Contact ≥ {cy}',color=gate,weight='bold',size=13)
right.set(ylim=(-.48,2.48),yticks=[0,1,2],ylabel='Site hits per four predictions')
# Keep x exact. Pack the hit rows vertically to avoid collisions at the narrower width.
offset=hits.copy()
for v in np.unique(hits):
    placed=[]
    for i in np.argsort(fv):
        if hits[i]!=v: continue
        d=next(k for k in [0,.118,-.118,.236,-.236,.354,-.354]
               if all(abs(fv[i]-x)>.166 or k!=z for x,z in placed))
        placed.append((fv[i],d))
        offset[i]+=d
right.axhspan(.5,2.48,color=shade,zorder=-2)
right.axhline(.5,color=gate,ls='--',lw=1.6)
right.text(85.24,2.2,'≥1 site hit',color=gate,weight='bold',size=13)
for ax,yy,qualified in [(left,contact,passed),(right,offset,hits>0)]:
    for mask,c in [(~qualified,grey),(qualified,green)]:
        ax.scatter(fv[mask],yy[mask],s=68,c=c,marker='o',edgecolor='white',lw=.75,zorder=4)
legend=[Line2D([],[],marker='o',ms=9,color=c,lw=0,label=t)
        for c,t in [(green,'Meets panel criterion'),(grey,'Below threshold')]]
for i in np.flatnonzero(hits==2):
    right.text(fv[i],2.16,data[i]['Candidate'],ha='center',weight='bold',size=13,color=gate)
fig.legend(handles=legend,loc='center',bbox_to_anchor=(.5,.106),ncol=2,frameon=False,fontsize=14,handletextpad=.25)
fig.text(.5,.038,'A uses exploratory pLDDT cutoffs. B counts contacts with ≥2 of residues 126–129 within 4.5 Å, including hits with clashes.',ha='center',size=12.8,color=muted)
assert all(sum(len(g.get_offsets()) for g in a.collections)==60 for a in (left,right))
fig.savefig(out/'arma_side_by_side.png',dpi=200)
(out/'arma_green_gray.png').write_bytes((out/'arma_side_by_side.png').read_bytes())
fig.savefig(out/'arma_side_by_side.pdf')
# Stronger contrast for the combined PNG on projectors.
for panel_ax in (left,right):
    panel_ax.patches[0].set_facecolor('#BDECCB')
    for points in panel_ax.collections:
        points.set_sizes([82])
fig.savefig(out/'arma_combined.png',dpi=200)
plt.close(fig)
