"""Plot observed screening outcomes without rerunning predictions."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

out=Path('results/07_19_gate_plots')
def read(pattern,sep=','):
    path,=Path('results').glob(pattern)
    with path.open() as f: return list(csv.DictReader(f,delimiter=sep))
def col(rows,k):
    return np.array([float(r[k]) for r in rows])

s=read('07_13*/*samples.csv')
assert len(s)==len({(r['Index'],r['Seed'],r['Sample']) for r in s})==1128
assert all(r['AF3_clash']=='0' for r in s)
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
    fig.text(.055,.927,'B7-H3    /    STRUCTURAL SCREENING',color=muted,weight='bold')
    fig.text(.945,.927,f'{n:02d}   /   06',ha='right',color=muted,weight='bold')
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
    pdf.savefig(fig)
    fig.savefig(out/f'07_19_{slug}.png',dpi=200)
    plt.close(fig)

both=[(colors['A'],'Arm A passes both'),(colors['B'],'Arm B passes both')]
with PdfPages(out/'07_19_gate_plots.pdf') as pdf:
    page(1,'310 RF2 models cleared geometry and made target contact',
         'One point per model on cropped B7-H3. The shaded region requires no overlaps within 2 Å and at least one atom pair within 4.5 Å.')
    for j,a in enumerate('AB'):
        r=read(f'05_01_rf2*/arm_{a.lower()}.tsv','\t')
        x=col(r,'min_hl_t_angstrom');y=col(r,'contacts_lt_4_5')
        geom=np.array([z['status']=='PASS' for z in r])
        assert np.array_equal(geom,x>2)
        ok=geom&(y>=1)
        ax=panel(j)
        ax.set(xlim=(0,5.55),ylim=(-.23,4),xlabel='Closest Fv–target heavy atoms (Å)',ylabel='Atom pairs within 4.5 Å')
        ticks=[0,1,10,100,1000,5000]
        ax.set_yticks(np.log10(1+np.array(ticks)),list(map(str,ticks)))
        cut(ax,2,np.log10(1.5))
        dots(ax,x,np.log10(y+1),ok,a,geom&~ok)
        heading(ax,a,'Arm '+a,ok,'RF2 geometry plus contact')
        ax.text(.96,.9,f'{geom.sum()} cleared geometry\n{(geom&~ok).sum()} had no contacts',ha='right',va='top',transform=ax.transAxes,color=ink)
    export('01_geometry',[(grey,'Overlap'),(amber,'No contact')]+both,
           '05_01   •   Y axis uses log₁₀(count + 1). Contact is an additional descriptive check. The historical control shortlist used a stricter 3.167 Å cutoff.')

    page(2,'Repeated patch contacts often disappeared on intact B7-H3',
         'One point per matched parent. The shaded region requires a patch hit in at least two of four samples in each antigen context.')
    for j,a in enumerate('AB'):
        r=[i for i in read(f'07_11*/*arm_{a}.csv') if i['Cohort']=='Parent Fv']
        x=col(r,'Crop_hits');y=col(r,'Hits');ok=(x>=2)&(y>=2)
        ax=panel(j)
        ax.set(xlim=(-.5,4.5),ylim=(-.5,4.5),xticks=range(5),yticks=range(5),
               xlabel='Cropped target  /  hits out of 4',ylabel='Intact 4Ig  /  hits out of 4')
        cut(ax,1.5,1.5)
        dots(ax,spread(x),spread(y),ok,a,(x>=2)&(y<2))
        heading(ax,a,'Arm '+a,ok,'Repeated hits in both contexts')
        ax.text(4.28,4.05,f'{ok.sum()} retained',color=gate,ha='right',weight='bold')
    export('02_context',[(grey,'Below cropped cutoff'),(amber,'Cropped only')]+both,
           '07_11   •   Hit = ≥2 distinct intended residues within 4.5 Å. Integer counts are jittered for visibility. Both contexts used four predictions per parent.')

    page(3,'Four designs had hits in both seeds and ≥2 clean hits overall',
         'One point per single-arm design on intact B7-H3. Clean hits have no AF3 clash flag and no Fv–target atom pair below 2 Å.')
    for j,a in enumerate('AB'):
        r=[i for i in read(f'07_11*/*arm_{a}.csv') if i['Models']=='4']
        x=col(r,'Hit_seeds');y=col(r,'Clean_hits');ok=(x==2)&(y>=2)
        ax=panel(j)
        ax.set(xlim=(-.5,2.5),ylim=(-.5,4.5),xticks=range(3),yticks=range(5),
               xlabel='Seeds with a patch hit  /  2',ylabel='Clean hits  /  4 predictions')
        cut(ax,1.5,1.5)
        px=spread(x,.31);py=spread(y,.31)
        px[ok]=np.linspace(1.77,2.23,ok.sum()) if ok.sum()>1 else 2
        py[ok]=2
        dots(ax,px,py,ok,a,(x>0)&~ok)
        heading(ax,a,'Arm '+a,ok,'Single-arm hits across seeds and at least two clean hits')
        ids=[v['Candidate'] for v,keep in zip(r,ok) if keep]
        ax.text(2,3.55,'  •  '.join(ids),ha='center',weight='bold',color=colors[a],fontsize=14)
        ax.annotate('',xy=(2,2.17),xytext=(2,3.4),arrowprops={'arrowstyle':'->','color':colors[a]})
    export('03_single',[(grey,'No hits'),(amber,'Hit below screen')]+both,
           '07_11   •   A hit requires ≥2 intended residues. Clean hits need not span both seeds. Offsets separate equal counts. Binding remains unverified.')

    page(4,'More Arm B poses met the contact and distance criteria',
         'One point per dual-Fv prediction in each panel. The shaded region requires ≥2 intended residues and zero arm–target pairs below 2 Å.')
    for j,a in enumerate('AB'):
        x=col(s,a+'_Hotspots');y=col(s,a+'_Atom_pairs_lt2A')
        ok=(x>=2)&(y==0)
        ax=panel(j)
        top=[4,8][j]
        ax.set(xlim=(-.5,top+.5),ylim=(-.21,1.58),xticks=range(top+1),
               xlabel='Intended patch residues contacted',ylabel='Arm–target atom pairs below 2 Å')
        ticks=np.array([0,1,2,4,9,19,29])
        ax.set_yticks(np.log10(ticks+1),ticks)
        cut(ax,1.5,np.log10(1.5),top=False)
        dots(ax,spread(x,.36),np.log10(y+1)+rng.uniform(-.078,.078,len(y)),ok,a,(x>=2)&(y>0))
        heading(ax,a,'Arm '+a,ok,'Arm patch and no close arm-target pairs')
    export('04_contacts',[(grey,'Below contact cutoff'),(amber,'Hit with overlap')]+both,
           '07_13   •   Counts jittered after log₁₀(y + 1) scaling. A has 4 intended residues and B has 8. These arm-level checks do not establish correct chain pairing.')

    page(5,'Only two predictions reached both patches simultaneously',
         '1,128 predictions from 282 pairs. Both arms must reach ≥2 intended residues in the same prediction.')
    ax=fig.add_axes([.10,.23,.54,.455])
    x=col(s,'A_Hotspots');y=col(s,'B_Hotspots')
    ok=(x>=2)&(y>=2)
    assert np.array_equal(ok,col(s,'Dual_hit')==1)
    ax.set(xlim=(-.5,4.5),ylim=(-.5,8.5),xticks=range(5),yticks=range(9),
           xlabel='Arm A  /  intended residues contacted',ylabel='Arm B  /  intended residues contacted')
    ax.set_axisbelow(True);ax.grid(color='#DAE4EB')
    cut(ax,1.5,1.5)
    categories=[('Neither',(x<2)&(y<2),grey),('A only',(x>=2)&(y<2),colors['A']),
                ('B only',(x<2)&(y>=2),colors['B']),('Both',ok,'#9B361B')]
    px,py=spread(x,.37),spread(y,.37)
    px[ok]=[2.86,3.14];py[ok]=2
    for i,(label,m,c) in enumerate(categories):
        ax.scatter(px[m],py[m],c=c,s=[16,36,26,100][i],alpha=[.24,.9,.65,1][i],ec='white',lw=.25,zorder=4)
        h=.59-i*.088
        fig.text(.693,h,label,weight='bold',color=c,size=17)
        fig.text(.945,h,f'{m.sum():,}    {m.mean():.2%}',ha='right',size=17,weight='bold')
        summary.append(['Joint contact outcome',label,len(s),m.sum(),round(m.mean()*100,3)])
    fig.text(.693,.68,'Same-sample outcome',size=17,weight='bold')
    ax.annotate('A275/B20 and A205/B251\nOne hit each in four samples',xy=(3,2.2),xytext=(3,5.4),ha='center',
                fontsize=15,weight='bold',arrowprops={'arrowstyle':'->','color':ink})
    fig.text(.695,.182,'Neither passed both the pairing\nand overlap checks.',size=15,color='#9B361B')
    export('05_dual',[(c,l) for l,m,c in categories],
           '07_13–14   •   Jitter separates equal counts. A275/B20 had crossed heavy–light pairing. A205/B251 had two Arm B–target atom pairs below 2 Å.')

    page(6,'No dual-Fv prediction met the interface confidence criteria',
         'One point per arm per dual-Fv prediction. Shading shows the exploratory thresholds of target ipTM >0.70 and contact PAE <10 Å.')
    for j,a in enumerate('AB'):
        x=np.maximum(col(s,a+'_H_target_ipTM'),col(s,a+'_L_target_ipTM'));y=col(s,a+'_Contact_PAE_A')
        ok=(x>.7)&(y<10)
        ax=panel(j)
        ax.set(xlim=(0,1),ylim=(0,32),xticks=[0,.2,.4,.6,.7,.8,1],xlabel='Higher of VH–target and VL–target ipTM',ylabel='Mean contact PAE (Å)')
        cut(ax,.7,10,top=False)
        ax.scatter(x,y,c=colors[a],alpha=.28,s=18,lw=0)
        heading(ax,a,'Arm '+a,ok,'Target ipTM >0.70 and contact PAE <10 A')
        ax.text(.95,.86,f'Highest ipTM   {max(x):.2f}\nLowest PAE   {min(y):.2f} Å',ha='right',va='top',transform=ax.transAxes,bbox=dict(facecolor='white',edgecolor='none',pad=4))
        ax.text(.85,5,'Exploratory\nregion',ha='center',va='center',color=gate,weight='bold')
    export('06_confidence',[(colors['A'],'Arm A'),(colors['B'],'Arm B')],
           '07_13   •   The x value is a permissive chain-level proxy. PAE averages both directions over contacting residue pairs. Extrema can occur in different samples.')
with (out/'07_19_counts.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['Comparison','Arm_or_outcome','Total','Count','Percent'])
    w.writerows(summary)
