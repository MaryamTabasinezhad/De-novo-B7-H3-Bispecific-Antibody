"""Render the paired campaign as a vector workflow and evidence slides."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch,Rectangle,Ellipse
from PIL import Image

out=Path('results/07_20_workflow')
work=Path('work/07_20_workflow')
work.mkdir(exist_ok=True,parents=True)
plt.rcParams.update({'pdf.fonttype':42,'svg.fonttype':'none','font.family':'DejaVu Sans'})
navy='#102E43';slate='#415E72';line='#CCDCE4';a='#075DAA';b='#007452';amber='#A74418'
blue='#E7F3FF';green='#E1F5EB';fog='#F2F6F8';warm='#FFF0E6'
def read(pattern,sep=','):
    with next(Path('results').glob(pattern)).open() as f:return list(csv.DictReader(f,delimiter=sep))
parents=[[r for r in read(f'07_11*/*arm_{arm}.csv') if r['Cohort']=='Parent Fv'] for arm in 'AB']
dual=read('07_13*/*samples.csv')
assert [len(g) for g in parents]==[40,29] and len(dual)==1128 and sum(int(r['Dual_hit']) for r in dual)==2
for arm,n,k in [('a',1176,42),('b',1188,30)]:
    r=read(f'05_01*/arm_{arm}.tsv','\t')
    assert len(r)==n and sum(float(i['min_hl_t_angstrom'])>=3.167 and i['status']=='PASS' for i in r)==k

def text(x,y,s,size=18,c=navy,bold=False,ha='left',url=None):
    return ax.text(x,y,s,fontsize=size,color=c,weight='bold' if bold else 'normal',va='center',ha=ha,linespacing=1.36,url=url,zorder=6)
def box(x,y,w,h,fill=fog,edge='none',dash=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=12',facecolor=fill,edgecolor=edge,lw=1.6,linestyle='--' if dash else '-',zorder=1))
def stroke(x,y,X,Y,c=line,lw=1.4):
    ax.plot([x,X],[y,Y],color=c,lw=lw,zorder=2,solid_capstyle='round')
def arrow(x,y,X,Y,c=slate):
    ax.annotate('',(X,Y),(x,y),arrowprops=dict(arrowstyle='-|>',lw=1.65,color=c,mutation_scale=15,shrinkA=0,shrinkB=0))
def start(i,section,title,sub):
    global fig,ax
    fig=plt.figure(figsize=(16,9))
    ax=fig.add_axes([0,0,1,1],xlim=(0,1600),ylim=(900,0));ax.axis('off')
    text(64,48,'B7-H3    /    BIPARATOPIC ANTIBODY DESIGN      •      '+section,13,slate,True)
    text(1536,48,f'{i:02}    /    07',13,slate,True,'right')
    text(62,112,title,30,navy,True)
    text(64,173,sub,16,slate)
    stroke(64,211,1536,211)
def end(slug,note):
    stroke(64,829,1536,829)
    text(64,862,note,13,slate)
    fig.canvas.draw()
    for t in ax.texts:
        l,y,w,h=t.get_window_extent().bounds
        if w: assert l>=0 and l+w<1600 and y>=0 and y+h<=900,(t.get_text(),l+w)
    pdf.savefig(fig)
    fig.savefig(work/(slug+'.png'),dpi=80)
    if slug=='workflow':
        for ext in ('svg','pdf','png'):fig.savefig(out/('07_20_workflow.'+ext),dpi=240)
    plt.close(fig)
def domain(x,y,label,col,fc,w=128,h=58):
    box(x,y,w,h,fc,col)
    text(x+w/2,y+h/2,label,16,col,True,'center')

with PdfPages(out/'07_20_seminar.pdf',metadata={'Title':'Biparatopic B7-H3 design | Evidence, modeling and format feasibility'}) as pdf:
    start(1,'WORKFLOW','Can two antibody arms engage one B7-H3 molecule?',
          'The two design paths converge on the same human 4Ig ectodomain. The last step remains an engineering objective.')
    for x,num,title in [(64,'01','Select a patch'),(414,'02','Build backbones'),(732,'03','Design CDRs'),(1035,'04','Screen each arm')]:
        text(x,257,num,14,slate,True);text(x+42,257,title,17,navy,True)
    for j,(col,fc,rows) in enumerate([(a,blue,[
        ('A   /   IgV1 FG loop','8H9 mapping + exposure','I126 · R127 · D128 · F129'),
        ('RFdiffusion','300 Fv backbones','Target crop 86–169'),
        ('ProteinMPNN','1,176 VH/VL pairs','Six CDRs sampled'),
        ('RoseTTAFold2  →  AlphaFold 3','42 pass the RF2 control screen','40 parents for AF3 assessment')]),
        (b,green,[('B   /   IgC1 surface','9LY6 + unbound model','8 residues within 228–241'),
        ('RFdiffusion','300 Fv backbones','Target crop 188–281'),
        ('ProteinMPNN','1,188 VH/VL pairs','Six CDRs sampled'),
        ('RoseTTAFold2  →  AlphaFold 3','30 pass the RF2 control screen','29 parents for AF3 assessment')])]):
        y=292+169*j
        for x,w,row in zip([64,414,732,1035],[310,278,263,501],rows):
            box(x,y,w,139,fc)
            text(x+18,y+34,row[0],17,col,True)
            text(x+18,y+77,row[1],14,navy)
            text(x+18,y+110,row[2],14,slate)
            if x<1035:arrow(x+w+6,y+69,x+w+34,y+69,col)
    for y,col in [(361,a),(530,b)]:stroke(1536,y,1560,y,col,2)
    stroke(1560,361,1560,626,slate,2);stroke(1560,626,1280,626,slate,2);arrow(1280,626,1280,646)
    for x,w,fc,title,l1,l2,col in [
        (1020,516,fog,'05   Pair on one intact 4Ig target','40 × 29 combinations  •  282 modeled','1,128 AF3 samples with two Fvs',navy),
        (524,443,warm,'06   Audit simultaneous hits','2 samples reached both patches','0 cleared pairing and overlap checks',amber),
        (64,408,'white','NEXT   Two complete Fabs','Add CH1 and CL to each arm','Then assess hinge and Fc reach',slate)]:
        box(x,650,w,146,fc,slate if x==64 else 'none',x==64)
        text(x+18,687,title,16,col,True);text(x+18,732,l1,14);text(x+18,766,l2,14,slate)
    arrow(1011,723,976,723);arrow(516,723,481,723)
    end('workflow','Original pairing campaign   •   RFantibody provided the design pipeline. AF3 evaluated the 69 shortlisted parents on cropped and intact targets.')

    start(2,'TARGET EVIDENCE','The two patches have different experimental support',
          'Human CD276   •   UniProt Q5ZPR3   •   Canonical residues 29–466   •   IgV1 → IgC1 → IgV2 → IgC2')
    atoms=[l for l in Path('data/raw/structures/9LY6.pdb').read_text().splitlines() if l.startswith('ATOM') and l[21]=='A']
    xyz=np.array([l[30:54].split() for l in atoms],float)
    ids=np.array([int(l[22:26]) for l in atoms])
    ma=np.isin(ids,[126,127,128,129]);mb=np.isin(ids,[228,229,232,234,236,238,240,241])
    p,q=xyz[ma].mean(0),xyz[mb].mean(0)
    assert abs(np.linalg.norm(q-p)-62.026)<.01
    axis=(q-p)/np.linalg.norm(q-p)
    side=np.cross(axis,[1,0,0]);side/=np.linalg.norm(side)
    u=(xyz-p)@axis;v=(xyz-p)@side
    xx=107+u*4.55;yy=446-v*4.55
    for mask,c in [(~(ma|mb),'#B8C9D3'),(ma,a),(mb,b)]:
        ax.scatter(xx[mask],yy[mask],s=53,fc=c,ec='white',linewidth=.14,zorder=3 if c==a or c==b else 2)
    text(77,264,'9LY6   /   CD276 chain A',16,slate,True)
    for x,col,lbl in [(107,a,'A'),(107+62.026*4.55,b,'B')]:
        stroke(x,342,x,434,col);text(x,317,lbl,17,col,True,'center')
    ax.annotate('',(380,351),(116,351),arrowprops=dict(arrowstyle='<->',color=navy,lw=1.6))
    text(248,322,'62.0 Å',17,navy,True,'center')
    text(77,664,'Patch-centroid distance',17,navy,True)
    text(77,708,'62.0 Å   •   9LY6 complex                  61.6 Å   •   AFDB v6 model',15)
    text(77,760,'Separation alone cannot establish simultaneous Fab reach.',15,amber,True)
    for y,c,fc,title,body in [
        (250,a,blue,'Arm A   /   Experimentally mapped loop',
         '8H9 mapping implicated the IgV FG loop,\nparticularly R127. The exposure screen also\nidentified R127 and F129 on IgV1.\n\nDesign input    I126 · R127 · D128 · F129'),
        (531,b,green,'Arm B   /   Structure-derived hypothesis',
         'The 9LY6 and unbound surfaces suggested an\nexposed IgC1 patch near the edge of the 20G5\nfootprint. This specific patch is unvalidated.\n\nQ228 · Q229 · H232 · S234 · T236 · T238 · Q240 · R241')]:
        box(860,y,676,250,fc);text(886,y+39,title,18,c,True);text(886,y+146,body,15)
    end('evidence','8H9 mapping [1]   •   PDB 9LY6 [2]   •   Project 02_01–02   •   Projection of resolved antigen atoms with selected residues highlighted. Antibody chains omitted.')

    start(3,'DESIGN METHODS','From a fixed antibody framework to 69 parent sequences',
          'RFantibody combined three distinct model stages. We used AlphaFold 3 for an independent sequence-based assessment.')
    for x,t in [(70,'STAGE'),(435,'MODEL INPUT AND DECISION'),(1180,'ARM A'),(1375,'ARM B')]:text(x,254,t,14,slate,True)
    methods=[
    ('Target preparation','Map each patch onto a continuous AlphaFold DB crop.\nCheck target identity, Cα continuity and chain IDs.','86–169','188–281'),
    ('RFdiffusion','Condition Fv backbone generation on the selected\npatch and retain the heavy/light framework.','300','300'),
    ('ProteinMPNN','Sample four VH/VL pairs per backbone over H1–H3\nand L1–L3 at temperature 0.1. Count recovered pairs.','1,176','1,188'),
    ('RF2 structural screen','Require no overlaps below 2 Å and a minimum\nFv–target distance ≥3.167 Å from the control.','42','30'),
    ('Parent selection','Retain the top interface score per RF2 task. Review\npatch contacts and reassess each parent in AF3.','40','29')]
    for i,(title,body,x,y) in enumerate(methods):
        top=285+i*96
        if i%2==0:box(64,top,1472,91,fog)
        text(81,top+45,title,17,navy,True);text(435,top+45,body,15)
        text(1222,top+45,x,19,a,True,'center');text(1423,top+45,y,19,b,True,'center')
    text(68,795,'Sequence coverage   •   36 of 2,400 planned outputs were unavailable. RF2 assessed the remaining 2,364 pairs.',14,slate)
    end('methods','RFantibody [3]   •   ProteinMPNN [4]   •   Project 04_02, 05_01–03   •   The control distance is specific to this geometry screen.')

    start(4,'SINGLE-ARM ASSESSMENT','Do contacts persist on the intact ectodomain?',
          'AlphaFold 3 [5]   •   Same 69 parents in both contexts   •   Seeds 101 and 202, two samples each   •   276 predictions per context')
    for j,(c,fc) in enumerate([(a,blue),(b,green)]):
        x=68+750*j
        m=np.zeros((5,5),int)
        for r in parents[j]:m[int(r['Hits']),int(r['Crop_hits'])]+=1
        n,k,t=m[:,2:].sum(),m[2:,:].sum(),m[2:,2:].sum()
        assert (n,k,t)==[(6,2,0),(24,4,4)][j]
        text(x,257,f'Arm {"AB"[j]}    /    {m.sum()} parents',19,c,True)
        text(x,309,'Intact hits',14,slate,True)
        for i in range(5):
            text(x+75,356+i*62,str(4-i),15,slate,True,'right')
            text(x+124+i*62,671,str(i),15,slate,True,'center')
            for h in range(5):
                val=m[4-i,h]
                box(x+95+h*62,327+i*62,58,58,(c if i<=2 and h>=2 else fc) if val else fog)
                if val:text(x+124+h*62,356+i*62,str(val),17,'white' if i<=2 and h>=2 else c,True,'center')
        text(x+250,710,'Crop hits',15,slate,True,'center')
        for i,(label,count) in enumerate([('Crop',n),('Intact 4Ig',k),('Both contexts',t)]):
            text(x+438,355+i*104,label,16,slate,True)
            text(x+438,398+i*104,f'{count} / {m.sum()}',23,c,True)
        text(x+438,297,'≥2 hits in 4 samples',14,navy,True)
    text(66,783,'No Arm A parent met the repeat criterion in both contexts. Four Arm B parents did. The patches differ in size (4 vs 8 residues).',15,navy,True)
    end('contexts','Each cell counts parents. A hit requires ≥2 distinct intended residues within 4.5 Å of the Fv, measured between heavy atoms. Blank cells contain zero parents.')

    start(5,'DUAL-Fv ASSESSMENT','Two samples reached both patches. Neither passed review.',
          '1,160 pairs   •   282 modeled, 878 untested   •   4 AF3 samples per pair   •   4Ig target + four variable chains')
    counts=np.bincount([int(int(r['A_Hotspots'])>=2)+2*int(int(r['B_Hotspots'])>=2) for r in dual])
    assert counts.tolist()==[947,25,154,2]
    text(68,263,'Patch contacts across 1,128 samples',18,navy,True)
    for i,(label,c) in enumerate([('Neither',slate),('A only',a),('B only',b),('Both',amber)]):
        y=325+i*62
        text(68,y,label,16,c,True)
        stroke(225,y,666,y,fog,16)
        ax.add_patch(Rectangle((225,y-11),441*counts[i]/947,22,color=c,zorder=3))
        text(748,y,str(counts[i]),17,c,True,'right')
    box(64,578,700,211,warm)
    text(87,617,'A275 + B20    /    Seed 202, sample 0',17,amber,True)
    text(87,704,'Heavy chain A paired with light chain B and vice versa.\nThere were zero contacts within either intended pair.\nThe overlap check alone missed this error.',15)
    img=Image.open(next(Path('results').glob('07_15*/*A205_B251.png')))
    img=img.crop(img.getbbox());w,h=img.size;scale=min(652/w,270/h)
    ax.imshow(img,extent=(1187-w*scale/2,1187+w*scale/2,392+h*scale/2,392-h*scale/2),aspect='auto',zorder=3)
    for x,t,c in [(940,'Arm A',a),(1120,'B7-H3','#B52334'),(1307,'Arm B',b)]:text(x,548,t,14,c,True)
    box(806,578,730,211,warm)
    text(829,617,'A205 + B251    /    Seed 101, sample 0',17,amber,True)
    text(829,704,'The intended chains paired, but two Arm B–target atom\npairs were closer than 2 Å. Contact PAE was 26.2 Å for A\nand 27.8 Å for B. Neither pair repeated its dual hit.',15)
    end('paired','Project 07_13–15   •   Both patches must meet the contact rule in the same prediction. The illustrated A205 + B251 pose has low interface confidence.')

    start(6,'FORMAT FEASIBILITY','What would it take to build a biparatopic IgG?',
          'One Arm A and one Arm B must reach distinct sites on the same glycosylated B7-H3 molecule at the cell surface.')
    for i,(title,state,body) in enumerate([
        ('Two Fvs','MODELED   /   LOW CONFIDENCE','Require correct VH–VL partners,\nrecurrent contacts on one antigen\nand no severe atom overlaps.'),
        ('Two full Fabs','PROPOSED   /   SAME ANTIGEN','Add CH1 and CL to each Fv. Check\nelbow angles, Fab–Fab clearance,\nglycans and membrane proximity.'),
        ('1A + 1B IgG-like molecule','PROPOSED   /   HINGE AND Fc','Test hinge reach and Fc placement.\nAssess chain assembly, expression,\nspecificity and dual engagement.')]):
        x=64+i*501
        box(x,245,466,490,fog if not i else 'white',line,bool(i))
        text(x+22,286,title,19,navy,True);text(x+22,330,state,13,slate,True)
        for j,(col,fc) in enumerate([(a,blue),(b,green)]):
            X=x+31+212*j
            for h in range(2):
                z=X+95*h
                domain(z,374,'VH' if h!=j else 'VL',col,fc,86,47)
                if i:
                    stroke(z+43,421,z+43,438,col)
                    domain(z,438,'CH1' if h!=j else 'CL',col,'white',86,47)
            if i==2:stroke(X+(138 if j==0 else 43),485,x+233,514,navy,2)
        if i==2:domain(x+180,514,'Fc',navy,fog,106,47)
        if not i:text(x+233,493,'VH + VL per arm',16,slate,False,'center')
        if i==1:text(x+233,540,'CH1 + CL per arm',16,slate,False,'center')
        text(x+22,648,body,15)
    for x in (534,1035):arrow(x,462,x+26,462)
    text(64,783,'Separate work modeled 18 individual Arm A Fabs. A paired full-Fab complex and a connected IgG remain unverified.',16,amber,True)
    end('format','Domain schematics omit the antigen and are not to scale. Experimental tests must establish binding, epitope specificity and simultaneous engagement.')

    start(7,'METHODS AND SOURCES','How to trace the workflow back to the evidence',
          'The project adapted Biomni Lab guidance for method selection. Project scripts ran the design and prediction jobs on Rorqual.')
    text(66,265,'Biomni-derived guidance',19,navy,True)
    for i,(title,body) in enumerate([
        ('Literature review','Distinguish mapped residues from design hypotheses.'),
        ('Binder and antibody design','Prepare target crops and preserve residue numbering.'),
        ('Protein structure prediction','Interpret chain-specific confidence and pose variation.'),
        ('Developability and humanization','Guide future liability review and format assessment.')]):
        y=313+i*113
        box(64,y,691,101,fog);text(85,y+29,title,16,navy,True);text(85,y+69,body,14,slate)
    text(799,265,'Primary sources and project data',19,navy,True)
    for i,(title,url) in enumerate([
        ('[1]   Ahmed et al.   /   8H9 epitope mapping','https://pubmed.ncbi.nlm.nih.gov/26487718/'),
        ('[2]   RCSB PDB 9LY6   /   B7-H3 and 20G5','https://www.rcsb.org/structure/9LY6'),
        ('[3]   RosettaCommons   /   RFantibody','https://github.com/RosettaCommons/RFantibody'),
        ('[4]   Dauparas et al.   /   ProteinMPNN','https://doi.org/10.1126/science.add2187'),
        ('[5]   Abramson et al.   /   AlphaFold 3','https://doi.org/10.1038/s41586-024-07487-w'),
        ('Project figures, tables and methods','https://github.com/MaryamTabasinezhad/De-novo-B7-H3-Bispecific-Antibody/tree/main/results/07_20_workflow')]):
        text(800,347+75*i,title,16,a,True,url=url);stroke(800,381+75*i,1536,381+75*i)
    end('references','Source links are active in the PDF. The project record separates the original pairing cohort from later redesigns and breadth screens.')
