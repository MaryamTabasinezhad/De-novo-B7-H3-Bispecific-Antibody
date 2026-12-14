"""Descriptive gate figures from the 07_11, 07_13 and 07_14 audits."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle
import numpy as np

out=Path('results/07_18_screening_figures')
def read(path):
    with (Path('results')/path).open() as f:
        return list(csv.DictReader(f))
arms={a:[r for r in read(f'07_11_design_inventory/07_11_arm_{a}.csv') if r['Models']=='4'] for a in 'AB'}
repeat=[r for group in arms.values() for r in group if int(r['Hits'])>=2]
samples=read('07_13_dual_fv/07_13_samples.csv')
pairs=read('07_13_dual_fv/07_13_pairs.csv')
hits=[r for r in samples if r['Dual_hit']=='1']
assert [len(arms['A']),len(arms['B']),len(repeat),len(samples),len(hits)]==[60,29,6,1128,2]
assert len({(r['Index'],r['Seed'],r['Sample']) for r in samples})==1128
assert sum(r['Models']=='4' for r in pairs)==282 and len(pairs)==1160
assert all(int(r['Dual_hit'])==(min(int(r[a+'_Hotspots']) for a in 'AB')>=2) for r in samples)
ink='#112E45';sub='#435F72';rule='#CCDCE4';light='#F1F6F9'
colors={'A':'#095FAE','B':'#00724F'}
warn='#A14114'; pale='#FCEEE6'
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'text.color':ink,
                     'axes.labelcolor':ink,'xtick.color':sub,'ytick.color':sub})
def txt(x,y,s,size=17,c=ink,b=False,ha='left'):
    return fig.text(x,y,s,ha=ha,va='center',fontsize=size,color=c,weight='bold' if b else 'normal')
def box(x,y,w,h,c):
    fig.add_artist(Rectangle((x,y),w,h,transform=fig.transFigure,fc=c,ec='none',zorder=-1))
def start(n,title,desc):
    global fig
    fig=plt.figure(figsize=(16,9))
    txt(.05,.944,'B7-H3    /    STRUCTURAL SCREENING                                      HUMAN 4Ig ECTODOMAIN',13,sub,True)
    txt(.95,.944,f'{n:02d}   /   04',14,sub,True,'right')
    txt(.05,.854,title,29,ink,True)
    txt(.05,.783,desc,16,sub)
    box(.05,.732,.9,.002,rule)
def save(name,foot):
    box(.05,.103,.9,.002,rule)
    txt(.05,.055,foot,13,sub)
    fig.canvas.draw()
    for t in fig.texts:
        x,y,w,h=t.get_window_extent().bounds
        assert x>=0 and x+w<=fig.bbox.width and y>=0 and y+h<=fig.bbox.height,t.get_text()
    pdf.savefig(fig)
    fig.savefig(out/f'07_18_{name}.png',dpi=200)
    plt.close(fig)

with PdfPages(out/'07_18_screening.pdf') as pdf:
    start(1,'Six of 89 designs reached the intended patch repeatedly',
          'Descriptive screen   •   Four predictions per design, two per seed. Each row adds one requirement to the row above.')
    labels=['Evaluated on intact B7-H3','At least one patch hit','At least two hits','Hits in both seeds','At least two clean hits']
    gate_rows=[]
    txt(.05,.665,'Cumulative screen',18,ink,True)
    for i,label in enumerate(labels):
        y=.568-.082*i
        if i%2==0: box(.05,y-.036,.90,.072,light)
        txt(.06,y,label,16,ink,i==2)
    for a,x in zip('AB',[.39,.68]):
        col=colors[a];group=arms[a];n=len(group)
        txt(x,.665,'Arm '+a,19,col,True)
        txt(x+.257,.665,'Kept  /  total',14,sub,False,'right')
        previous=n
        for i,check in enumerate([lambda r:True,lambda r:int(r['Hits'])>=1,lambda r:int(r['Hits'])>=2,
                                  lambda r:int(r['Hit_seeds'])==2,lambda r:int(r['Clean_hits'])>=2]):
            group=[r for r in group if check(r)]
            k=len(group);y=.568-.082*i
            box(x,y-.009,.116,.018,'#D8E4EB')
            box(x,y-.009,.116*k/n,.018,col)
            txt(x+.257,y,f'{k}/{n}   {100*k/n:.1f}%',16,col,True,'right')
            gate_rows.append([a,labels[i],previous,k,previous-k,n,round(100*k/n,2),' '.join(r['Candidate'] for r in group)])
            previous=k
    with (out/'07_18_single_arm_counts.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['Arm','Cumulative_screen','Entering','Retained','Removed_here','Evaluated','Percent_of_evaluated','Retained_IDs'])
        w.writerows(gate_rows)
    txt(.05,.169,'Hit = ≥2 intended residues within 4.5 Å. A clean hit also has no AF3 clash flag and no Fv–target atom pair below 2 Å.',14,sub)
    save('01_retention','07_11   •   A includes 40 parents, 2 redesigns and 18 full Fabs. B includes 29 parents. Patch sizes differ, so percentages describe each cohort only.')

    start(2,'Repeated contacts came with substantial pose variation',
          'Single-arm designs with ≥2 hits. Counts use all four predictions. Confidence and RMSD refer to one representative pose per design.')
    xs=[.10,.217,.32,.42,.562,.725,.89]
    for x,label in zip(xs,['Design','Hits / 4','Seeds / 2','Clean / 4','Target ipTM\nVH  /  VL','Contact PAE\nÅ','Pose RMSD\nÅ']):
        txt(x,.663,label,15,sub,True,'center')
    for i,r in enumerate(repeat):
        y=.565-.071*i-(.017 if i>=2 else 0)
        color=colors[r['Candidate'][0]]
        if i%2==0: box(.05,y-.033,.90,.066,light)
        box(.05,y-.031,.004,.062,color)
        for j,k in enumerate(['Candidate','Hits','Hit_seeds','Clean_hits']):
            txt(xs[j],y,r[k],17,color if not j else ink,j==0,'center')
        txt(xs[4],y,f"{float(r['H_target_ipTM']):.2f}  /  {float(r['L_target_ipTM']):.2f}",16,ink,False,'center')
        for x,k,scale in [(xs[5],'Contact_PAE_A',32),(xs[6],'Cross_seed_RMSD_A',85)]:
            v=float(r[k])
            box(x-.065,y-.007,.078,.014,'#D6E2E9')
            box(x-.065,y-.007,.078*v/scale,.014,color)
            txt(x+.055,y,f'{v:.1f}',15,ink,True,'right')
    txt(.05,.139,'Hits in both seeds and ≥2 clean hits overall   •   '+', '.join(r['Candidate'] for r in repeat if int(r['Clean_hits'])>=2 and r['Hit_seeds']=='2')+'.',16,ink,True)
    save('02_designs','07_10–11   •   Contact PAE averages both directions. Pose RMSD is the closest other-seed Fv Cα RMSD after whole-target fitting. Domain motion can contribute.')

    start(3,'Two of 1,128 predictions reached both intended patches',
          'Dual-Fv screen   •   Each cell counts predictions with the indicated number of intended residues contacted on each arm.')
    m=np.zeros((5,9),int)
    for r in samples: m[int(r['A_Hotspots']),int(r['B_Hotspots'])]+=1
    ax=fig.add_axes([.092,.248,.517,.405])
    ax.imshow(np.log1p(m),origin='lower',aspect='auto',cmap='Blues',vmin=0,vmax=np.log(701))
    ax.set(xticks=range(9),yticks=range(5))
    ax.tick_params(length=0,labelsize=14,pad=8)
    ax.set_xlabel('Arm B   /   intended residues contacted',fontsize=15,labelpad=12,color=colors['B'])
    ax.set_ylabel('Arm A   /   residues contacted',fontsize=15,labelpad=12,color=colors['A'])
    for sp in ax.spines.values(): sp.set_visible(False)
    for (y,x),v in np.ndenumerate(m):
        if v: ax.text(x,y,str(v),ha='center',va='center',fontsize=17,weight='bold',color='white' if v>=40 else ink)
    ax.add_patch(Rectangle((1.5,1.5),7,3,fill=False,ec=warn,lw=2.5,clip_on=False))
    ax.text(5,3.35,'Both patches   •   ≥2 each',ha='center',va='center',color=warn,fontsize=15,weight='bold')
    txt(.666,.649,'Same-sample outcome',17,ink,True)
    for i,(label,v) in enumerate([('Neither',m[:2,:2].sum()),('A only',m[2:,:2].sum()),('B only',m[:2,2:].sum()),('Both',m[2:,2:].sum())]):
        y=.558-.087*i
        if i==3: box(.655,y-.036,.295,.072,pale)
        txt(.668,y,label,17,warn if i==3 else ink,i==3)
        txt(.94,y,f'{v:,}    ({v/len(samples):.2%})',16,warn if i==3 else ink,True,'right')
    txt(.666,.179,'282 pairs × 4 samples per pair',15,sub)
    save('03_joint_contacts','07_13   •   Blank cells contain zero samples. Shading uses log(1 + count). The 878 combinations without predictions are excluded from the denominator.')

    start(4,'Neither dual hit passed both structural checks',
          'The two simultaneous hits occurred once each. Both failed to recur in the other three predictions for the same pair.')
    audit=Path('results/07_14_fv_views/README.md').read_text().splitlines()
    for i,r in enumerate(hits):
        label=r['Arm_A']+'/'+r['Arm_B']
        line,=[s for s in audit if s.startswith('| '+label+', index ')]
        aa,bb,ab,ba=map(int,line.split('|')[2:6])
        paired=min(aa,bb)>max(ab,ba)
        overlaps=sum(int(r[k]) for k in ['AB_atom_pairs_lt2A','A_Atom_pairs_lt2A','B_Atom_pairs_lt2A'])
        assert paired==(label=='A205/B251') and (overlaps==0)==(label=='A275/B20')
        x=.05+.465*i
        txt(x,.664,label.replace('/',' + '),22,ink,True)
        txt(x+.425,.664,f"Seed {r['Seed']}  /  sample {r['Sample']}",14,sub,False,'right')
        for j,(key,val,flag) in enumerate([
            ('Intended H/L contacts',f'{aa}  /  {bb}',False),
            ('Crossed H/L contacts',f'{ab}  /  {ba}',False),
            ('Heavy–light pairing','Intended' if paired else 'Crossed',not paired),
            ('Atom pairs below 2 Å',str(overlaps),bool(overlaps)),
            ('Contact PAE, A / B',f"{float(r['A_Contact_PAE_A']):.1f}  /  {float(r['B_Contact_PAE_A']):.1f} Å",False),
            ('Hits in four samples','1 / 4',False)]):
            y=.577-.073*j
            if flag or j%2==0: box(x,y-.032,.435,.064,pale if flag else light)
            txt(x+.009,y,key,15,warn if flag else ink,flag)
            txt(x+.425,y,val,16,warn if flag else ink,True,'right')
    txt(.05,.141,'Contact counts use 4.5 Å. Intended pairs are HA–LA / HB–LB. Crossed pairs are HA–LB / HB–LA.',15,sub)
    save('04_pair_audit','07_13–14   •   Both short contacts in A205/B251 involve Arm B and B7-H3. These variable-domain predictions do not test Fc geometry or establish binding.')
