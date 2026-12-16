"""Arm B discovery funnel. Adapted from 07_34_arm_a_funnel.py at 9a4a293."""
import csv,json,subprocess
from collections import Counter
from pathlib import Path
def read(path):
    with open(path) as f: return list(csv.DictReader(f))
inventory=read('results/07_11_design_inventory/07_11_arm_B.csv')
models=[r for r in read('results/07_32_arm_b_rank/07_32_models.csv') if r['Run'] in ('Intact','Fab')]
def key(r): return tuple(r[k] for k in ('Candidate','Run','Seed','Sample'))
contacts={key(r):int(r['Count']) for r in read('results/07_33_arm_b_244/07_33_contacts.csv')}
assert len({key(r) for r in models})==len(models)
conf=json.loads(Path('config/filters.yaml').read_text())['arm_a_local_confidence']
fv,ct=conf['min_fv_plddt'],conf['min_contact_plddt']
pairs={(r['VH'],r['VL']) for r in inventory if r['VH'] and r['VL']}
counts=Counter(r['Candidate'] for r in models)
assert all(v==4 for v in Counter((r['Candidate'],r['Run']) for r in models).values())
local={i for i,r in enumerate(models) if float(r['Fv_pLDDT'])>=fv and float(r['Contact_pLDDT'])>=ct}
hits={i for i,r in enumerate(models) if contacts[key(r)]>=2}
n=len(models)
print(len(pairs),len(counts),n,len(local),len(hits),'overlap',len(local&hits))
navy='#102E47';muted='#435E72';green='#007459';blue='#095C93'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900"><rect width="1600" height="900" fill="white"/>']
def text(x,y,t,size,c=navy,bold=False,anchor='start',spacing=0):
    svg.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Liberation Sans" font-weight="{700 if bold else 400}" font-size="{size}" text-anchor="{anchor}" letter-spacing="{spacing}">{t}</text>')
def path(d,fill='none',stroke='none',width=2):
    svg.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>')
text(80,59,'B7-H3    /    ARM B',21,green,True,spacing=2)
text(1520,59,'COMPUTATIONAL SCREENING',19,muted,True,'end',2)
text(80,134,'Arm B antibody discovery funnel',58,navy,True,spacing=-1)
for j,(num,title,detail,c) in enumerate([
    (len(pairs),'Unique antibody sequence pairs','Backbone generation with RFdiffusion','#CCE2F8'),
    (len(counts),'Candidates for intact B7-H3','ProteinMPNN designs and variants','#B7E2EE'),
    (n,'AlphaFold 3 predictions','116 Fv and 8 full-Fab models','#B0E9D6')]):
    y=180+130*j
    x=80+111*j
    path(f'M{x} {y} H{1600-x} l-102 120 H{x+102} Z',c)
    text(624,y+84,f'{num:,}',73,navy,True,'end',-1)
    path(f'M666 {y+25} v70',stroke='#77A8B6')
    text(708,y+52,title,33,navy,True)
    text(708,y+89,detail,24,navy)
for x,c in [(440,blue),(1160,green)]:
    path(f'M800 560 V598 H{x} V636',stroke=c,width=3)
    path(f'M{x-9} 630 h18 l-9 12 Z',c)
path('M596 575 H1004 V620 H596 Z','white')
text(800,606,f'Two checks on the same {n} models',22,navy,True,'middle')
for x,c,num,label,desc in [(440,blue,len(local),'Met local confidence cutoffs',f'Fv pLDDT ≥ {fv} and contact pLDDT ≥ {ct}'),
                           (1160,green,len(hits),'Contacted the intended epitope','At least 2 of 8 Arm B site residues within 4.5 Å')]:
    text(x-12,713,str(num),74,c,True,'end')
    text(x+12,707,f'{100*num/n:.1f}%',38,c,True)
    text(x,758,label,31,navy,True,'middle')
    text(x,797,desc,24,muted,False,'middle')
path('M800 662 V794 M80 833 H1520',stroke='#D5E1E8')
text(800,874,f'{len(local&hits)} predictions met both criteria. The confidence cutoffs are exploratory. Binding remains unverified.',22,muted,False,'middle')
svg.append('</svg>')
subprocess.run(['rsvg-convert','-w','3840','-o','reports/pitchdeck/armb_funnel.png'],input=''.join(svg).encode(),check=True)
