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

# Draw the paired view directly, with the same symbol for each candidate on both axes.
fig=plt.figure(figsize=(16,9))
fig.text(.062,.918,'Arm A   /   B7-H3',weight='bold',size=25)
fig.text(.938,.924,'60 antibodies     •     240 AlphaFold 3 predictions',ha='right',color=muted,size=16)
fig.add_artist(Line2D([.062,.938],[.888,.888],color='#CDDAE2',lw=1))
left,right=[fig.add_axes([x,.277,.377,.471]) for x in [.09,.581]]
for ax,t,s in [(left,'A    Local confidence',f'{sum(passed)} of 60 met both exploratory cutoffs'),
               (right,'B    Target-site contacts',f'{sum(hits>0)} of 60 had a hit in at least one prediction')]:
    ax.set(xlim=(84.65,91.45),xticks=range(85,92),xlabel='Mean Fv pLDDT')
    ax.grid(axis='y',lw=.8,color='#D8E3E8')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=7)
    ax.text(0,1.19,t,transform=ax.transAxes,weight='bold',size=20)
    ax.text(0,1.068,s,transform=ax.transAxes,color=muted,size=15)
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
legend=[]
for ix,(mask,c,marker,title) in enumerate([(hits==0,'#8296A8','o','No site hit'),
        ((hits>0)&(clean==0),'#2066B4','^','Hits with clashes only'),
        (clean>0,'#007653','D','At least one clean hit')]):
    for ax,yy in [(left,contact),(right,offset)]:
        ax.scatter(fv[mask],yy[mask],s=[59,105,83][ix],c=c,marker=marker,edgecolor='white',lw=.85,zorder=4+ix)
    legend.append(Line2D([],[],marker=marker,ms=9,color=c,lw=0,label=f'{title} ({mask.sum()})'))
for i in np.flatnonzero(hits==2):
    right.text(fv[i],2.16,data[i]['Candidate'],ha='center',weight='bold',size=13,color=gate)
fig.legend(handles=legend[::-1],loc='center',bbox_to_anchor=(.52,.129),ncol=3,frameon=False,fontsize=14,handletextpad=.25)
fig.text(.52,.068,'Each point represents one antibody. Confidence scores use its selected model. Vertical offsets in B separate overlapping points.',ha='center',size=12.3,color=muted)
fig.text(.52,.031,'A hit contacts ≥2 of residues 126–129 within 4.5 Å. A clean hit has no AF3 clash flag and no Fv–target atom pair below 2 Å.',ha='center',size=12.3,color=muted)
assert all(sum(len(g.get_offsets()) for g in a.collections)==60 for a in (left,right))
fig.savefig(out/'arma_side_by_side.png',dpi=240)
(out/'arma_combined.png').write_bytes((out/'arma_side_by_side.png').read_bytes())
fig.savefig(out/'arma_side_by_side.pdf')
plt.close(fig)
