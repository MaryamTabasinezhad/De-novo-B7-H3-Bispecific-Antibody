"""Seminar slides from the two tracked 07_11 design inventories."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

out=Path('results/07_12_seminar')
colors={'A':'#0069A6','B':'#BB481B'}
ink='#122D42'
grey='#496174'
plt.rcParams.update({'font.size':15,'text.color':ink,'axes.labelcolor':ink,
                     'axes.edgecolor':'#C2CDD3','xtick.color':grey,'ytick.color':grey,
                     'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
seq={}
for a in colors:
    with open(f'results/07_11_design_inventory/07_11_arm_{a}.csv') as f:
        seq[a]=[r for r in csv.DictReader(f) if r['Kind']=='Sequence']
modeled={a:[r for r in seq[a] if r['Models']=='4'] for a in colors}
repeat={a:[r for r in modeled[a] if int(r['Hits'])>=2] for a in colors}
assert [len(d[a]) for d in (seq,modeled,repeat) for a in colors]==[2892,1191,60,29,2,4]
def slide(n,title,subtitle,foot):
    fig=plt.figure(figsize=(16,9))
    fig.text(.055,.925,'B7-H3    /    SINGLE-ARM DESIGN REVIEW',size=14,weight='bold',color=grey)
    fig.text(.945,.925,f'{n:02d}   /   05',ha='right',size=14,color=grey)
    fig.text(.055,.832,title,size=29,weight='bold')
    fig.text(.055,.766,subtitle,size=17,color=grey)
    fig.text(.055,.046,foot,size=13,color=grey)
    return fig

def save(n):
    pdf.savefig(fig)
    fig.savefig(out/f'07_12_{n}.png',dpi=120)
    plt.close(fig)

with PdfPages(out/'07_12_B7H3_seminar.pdf') as pdf:
    fig=slide(1,'4,083 sequence pairs, 89 evaluated on intact B7-H3',
              'Both libraries include rejected designs. Each evaluated design has four AlphaFold 3 predictions.',
              'Source   07_11 inventories  •  Excludes 122 Arm A and 600 Arm B backbone-only records. The two panels use different count scales.')
    for j,(data,title,limit) in enumerate([(seq,'Distinct VH/VL pairs',3650),(modeled,'Intact-target AF3 coverage',89)]):
        ax=fig.add_axes([.065+j*.465,.235,.4,.39])
        ax.set_title(title,loc='left',weight='bold',pad=18)
        for y,a in zip([1,0],colors):
            n=len(data[a])
            ax.barh(y,n,height=.45,color=colors[a])
            ax.text(limit*.025,y,'Arm '+a,color='white',weight='bold',va='center')
            label=f'{n:,}' if not j else f'{n}   ({100*n/len(seq[a]):.1f}%)'
            ax.text(n+limit*.025,y,label,va='center',weight='bold',size=18)
        ax.set(xlim=(0,limit),ylim=(-.55,1.55),yticks=[],xlabel='Designs')
        ax.spines['left'].set_visible(False)
    fig.text(.055,.115,'The evaluated sets differ in composition   •   A includes 40 parents, 2 redesigns and 18 full Fabs. B includes 29 parents.',size=15)
    save('01_coverage')

    fig=slide(2,'Fewer parents repeatedly contacted the patch on intact 4Ig',
              'Each cell counts the same parents across two antigen contexts. Below the diagonal, fewer samples hit the intended patch.',
              'Hit = ≥2 intended residues within 4.5 Å. A has 4 intended residues and B has 8. Counts reflect model predictions, not measured binding.')
    for j,a in enumerate(colors):
        ax=fig.add_axes([.085+.46*j,.195,.37,.48])
        m=np.zeros((5,5),int)
        for r in modeled[a]:
            if r['Cohort']=='Parent Fv': m[int(r['Hits']),int(r['Crop_hits'])]+=1
        assert m.sum()==[40,29][j]
        ax.imshow(m,origin='lower',vmin=0,vmax=14,cmap=LinearSegmentedColormap.from_list(a,['#F2F6FA',colors[a]]))
        ax.plot([-.5,4.5],[-.5,4.5],ls='--',color=grey,lw=1,alpha=.55)
        for (y,x),v in np.ndenumerate(m):
            if v: ax.text(x,y,str(v),ha='center',va='center',size=18,weight='bold',color='white' if v>=8 else ink,
                          bbox=dict(facecolor=ax.images[0].cmap(v/14),edgecolor='none',pad=2))
        ax.set(xticks=range(5),yticks=range(5),xlabel='Cropped target hits / 4',ylabel='Intact 4Ig hits / 4')
        ax.set_title(f'Arm {a}    •    ≥2 hits    {m[:,2:].sum()}/{m.sum()} → {m[2:,:].sum()}/{m.sum()}',color=colors[a],weight='bold',pad=10,size=17)
    save('02_context')

    fig=slide(3,'Local confidence and interface uncertainty coexist',
              'Each point represents one design’s selected sample. Outlined points hit the patch in at least two of four predictions.',
              'Fv pLDDT averages variable-domain Cα atoms. Contact PAE averages both directions across contacting residue pairs. Axes show the observed region.')
    for j,a in enumerate(colors):
        ax=fig.add_axes([.105+.455*j,.215,.355,.44])
        ax.set_title(f'Arm {a}   •   {len(modeled[a])} designs',color=colors[a],weight='bold',pad=12)
        ax.set_axisbelow(True)
        ax.grid(color='#E4EBEF')
        for marked in [False,True]:
            rr=[r for r in modeled[a] if (r in repeat[a])==marked]
            ax.scatter([float(r['Fv_pLDDT']) for r in rr],[float(r['Contact_PAE_A']) for r in rr],
                       s=160 if marked else 75,facecolor=colors[a],alpha=1 if marked else .6,
                       edgecolor=ink if marked else 'none',linewidth=2)
        ax.set(xlim=(85,92),ylim=(18,30),xlabel='Mean Fv pLDDT  (higher is better)',ylabel='Contact PAE, Å  (lower is better)')
    fig.text(.055,.105,'Across the 89 displayed samples, Fv pLDDT spans 85.3–91.1 and contact PAE spans 19.0–29.2 Å.',size=16)
    save('03_confidence')

    fig=slide(4,'Heavy and light chains show low target-interface scores',
              'Each circle counts designs at one pair of chain-to-target ipTM values. Both panels use the same scale.',
              'Selected AF3 samples only. Global ipTM also reflects the heavy–light interface. The plots zoom to 0–0.5 of the full 0–1 range.')
    from collections import Counter
    for j,a in enumerate(colors):
        ax=fig.add_axes([.085+.46*j,.195,.37,.46])
        counts=Counter((float(r['H_target_ipTM']),float(r['L_target_ipTM'])) for r in modeled[a])
        ax.set_title(f'Arm {a}   •   {len(modeled[a])} designs',color=colors[a],weight='bold',pad=12)
        ax.set_axisbelow(True)
        ax.grid(color='#E4EBEF')
        ax.plot([0,.5],[0,.5],ls='--',color=grey,lw=1)
        ax.scatter(*zip(*counts),s=[60*v for v in counts.values()],color=colors[a],alpha=.65)
        ax.set(xlim=(0,.5),ylim=(0,.5),xlabel='Heavy chain–target ipTM',ylabel='Light chain–target ipTM',aspect='equal')
    fig.text(.055,.103,'Circle area scales with count. The diagonal marks equal scores for the two chains.',size=15)
    save('04_interfaces')

    fig=slide(5,'Six designs hit repeatedly, with substantial pose variation',
              'Only designs with ≥2 hits are shown. Each dot compares the selected pose with its closest match from the other seed.',
              'RMSD uses Fv Cα atoms after fitting the entire target. Target flexibility can contribute. These predictions do not establish binding or simultaneous engagement.')
    ax=fig.add_axes([.405,.195,.51,.47])
    ax.set(xlim=(0,90),ylim=(-.5,5.5),yticks=[],xlabel='Cross-seed RMSD (Å)   •   lower indicates closer agreement')
    ax.grid(axis='x',color='#E4EBEF')
    for x,t in [(.07,'Design'),(.195,'Hits / 4'),(.30,'Seeds / 2'),(.405,'Cross-seed pose difference')]:
        fig.text(x,.69,t,weight='bold',size=16)
    for i,r in enumerate(repeat['A']+repeat['B']):
        y=5-i
        v=float(r['Cross_seed_RMSD_A'])
        c=colors[r['Candidate'][0]]
        ax.hlines(y,0,v,color=c,lw=3)
        ax.scatter(v,y,s=140,color=c,zorder=4)
        ax.text(v+2,y,f'{v:.1f}',va='center',color=c,weight='bold')
        for x,t in [(.07,r['Candidate']),(.218,r['Hits']),(.329,r['Hit_seeds'])]:
            fig.text(x,.195+.47*(y+.5)/6,t,va='center',size=18,color=c,weight='bold')
    save('05_pose')
