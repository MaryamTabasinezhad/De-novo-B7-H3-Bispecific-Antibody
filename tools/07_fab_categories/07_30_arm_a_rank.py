"""Rank intact Arm A models. Measurement functions from 07_10_selection.py at 3d4e237."""
import csv, json, re
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree

import os
root = Path(os.environ["MAB_SCRATCH_ROOT"])
patch = {'A': set(range(126,130)), 'B': {228,229,232,234,236,238,240,241}}

def read(pattern):
    with next(Path('results').glob(pattern)).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def measure(path, arm, lengths):
    prefix=str(path)[:-9]
    score=json.load(open(prefix+'summary_confidences.json'))
    data=json.load(open(prefix+'confidences.json'))
    chains=list(dict.fromkeys(data['token_chain_ids']))
    t=chains.index('T')
    h,l=[next(c for c in chains if c.startswith(x)) for x in 'HL']
    tokens=list(zip(data['token_chain_ids'],data['token_res_ids']))
    index={k:i for i,k in enumerate(tokens)}
    assert len(index)==len(tokens) and tokens.count(('T',438))==1
    limits=dict(zip([h,l],lengths or [999,999]))
    xyz=[]; ids=[]; ca={}; confidence={}
    for line in path.open():
        if not line.startswith('ATOM '): continue
        a=line.split()
        k=a[6],int(a[8])
        if k[0]!='T' and k[1]>limits[k[0]]: continue
        point=list(map(float,a[10:13]))
        ids.append(index[k]); xyz.append(point)
        if a[3]=='CA':
            ca[k]=point
            confidence[index[k]]=float(a[14])
    target=np.array([ca['T',i] for i in range(1,439)])
    fv=np.array([ca[k] for k in sorted(ca) if k[0]!='T'])
    if lengths: assert len(fv)==sum(lengths)
    ids=np.array(ids); xyz=np.array(xyz)
    mask=np.array([tokens[i][0]=='T' for i in ids])
    pairs=cKDTree(xyz[mask]).sparse_distance_matrix(cKDTree(xyz[~mask]),4.5,output_type='coo_matrix')
    contacts=sorted(set(zip(ids[mask][pairs.row],ids[~mask][pairs.col])))
    hits=sorted({tokens[i][1]+28 for i,j in contacts}&patch[arm])
    face={j for i,j in contacts}
    err=[data['pae'][a][b] for i,j in contacts for a,b in [(i,j),(j,i)]]
    seed,sample=map(int,re.findall(r'\d+',path.parent.name))
    def ip(c): return score['chain_pair_iptm'][chains.index(c)][t]
    row=dict(Seed=seed,Sample=sample,Hotspots=len(hits),Canonical=' '.join(map(str,hits)),
             H_target_ipTM=ip(h),L_target_ipTM=ip(l),Global_ipTM=score['iptm'],pTM=score['ptm'],
             Fv_pLDDT=round(np.mean([v for i,v in confidence.items() if tokens[i][0]!='T']),2),
             Contact_pLDDT=round(np.mean([confidence[i] for i in sorted(face)]),2) if face else '',
             Contact_PAE_A=round(np.mean(err),2) if err else '',Contact_pairs=len(contacts),
             Atom_pairs_lt2A=int(sum(pairs.data<2)),AF3_clash=int(score['has_clash']),AF3_score=score['ranking_score'])
    return row,target,fv

def rmsd(x,y):
    _,a,b=x
    _,c,d=y
    u,_,v=np.linalg.svd((a-a.mean(0)).T@(c-c.mean(0)))
    u[:,-1]*=np.linalg.det(u@v)
    delta=(b-a.mean(0))@u@v-(d-c.mean(0))
    return round(np.sqrt(np.mean(np.sum(delta**2,axis=1))),2)

from scipy.stats import rankdata
out=Path('results/07_30_arm_a_rank')
old={r['Candidate']:r for r in csv.DictReader(open('results/07_10_arm_selection/07_10_arm_A.csv')) if r['Review_order']}
folders={'A'+p.name.split('task')[-1]:p for p in (root/'fab_category_outputs/fab_A_only').glob('index_*/*rf2_task*') if p.is_dir()}
for name,job in [('A232 VL T26S','27785535'),('A275 VH S104T','27790007')]:
    folders[name]=root/'04_16_loop_hypotheses'/job
lengths={}
for r in read('04_28*/*sequences.tsv'):
    seed,n=r['backbone'],int(r['sample'])
    name=f'A{seed}-MPNN{n:03d}'
    if name not in old: continue
    lengths[name]=[len(r['VH']),len(r['VL'])]
    folders[name]=(root/'04_29_arm_a_af3_cohort/models'/f'arma_{seed}_mpnn{n:03d}_fullfab' if n else
                   root/'04_26_arm_a_sequence_pilot'/{'412':'27789933','421':'27790229'}[seed])
assert len(old)==60 and folders.keys()==old.keys()
allrows=[]
groups={}
for name,ref in old.items():
    paths=sorted(folders[name].glob('**/seed-*_sample-*/*_model.cif'))
    models=[measure(p,'A',lengths.get(name)) for p in paths]
    assert len(models)==4 and {(m[0]['Seed'],m[0]['Sample']) for m in models}=={(101,0),(101,1),(202,0),(202,1)},name
    group=groups[name]=[]
    for p,m in zip(paths,models):
        s=m[0]
        s['Cross_seed_RMSD_A']=min(rmsd(m,n) for n in models if s['Seed']!=n[0]['Seed'])
        hit=s['Hotspots']>=2
        clash=bool(s['AF3_clash'] or s['Atom_pairs_lt2A'])
        row=dict(Candidate=name,Seed=s['Seed'],Sample=s['Sample'],Fv_pLDDT=s['Fv_pLDDT'],pTM=s['pTM'],
                 Target_ipTM=max(s['H_target_ipTM'],s['L_target_ipTM']),Global_ipTM=s['Global_ipTM'],
                 Contact_PAE_A=s['Contact_PAE_A'],Cross_seed_RMSD_A=s['Cross_seed_RMSD_A'],
                 Hit=int(hit),Clean_hit=int(hit and not clash),Clash=int(clash))
        row.update(s,Source=str(p.relative_to(root)))
        group.append(row)
        allrows.append(row)
    sel=next(r for r in group if str(r['Seed'])==ref['Seed'] and str(r['Sample'])==ref['Sample'])
    for key in ['Fv_pLDDT','pTM','H_target_ipTM','L_target_ipTM','Global_ipTM','Contact_PAE_A','Cross_seed_RMSD_A']:
        assert float(sel[key])==float(ref[key]),(name,key,sel[key],ref[key])
    assert sum(r['Hit'] for r in group)==int(ref['Hits']) and sum(r['Clean_hit'] for r in group)==int(ref['Clean_hits'])
    if len(allrows)%40==0: print(len(allrows),'models checked',flush=True)

def save(file,rows):
    with (out/file).open('w') as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

# Mean rank across five metrics. A missing contact error cannot receive a favorable rank.
metrics=['Fv_pLDDT','pTM','Target_ipTM','Contact_PAE_A','Cross_seed_RMSD_A']
def rank(rows):
    ranks=[]
    for i,k in enumerate(metrics):
        ranks.append(rankdata([float(r[k])*(-1 if i<3 else 1) if r[k]!='' else np.inf for r in rows]))
    for r,v in zip(rows,np.mean(ranks,axis=0)):
        r['Mean_rank']=round(v,2)
    rows.sort(key=lambda r:(r['Mean_rank'],-r['Target_ipTM'],r['Candidate']))
    for n,r in enumerate(rows,1): r['Metric_rank']=n

rank(allrows)
allrows.sort(key=lambda r:(-r['Clean_hit'],-r['Hit'],r['Clash'],r['Metric_rank']))
save('07_30_models.csv',[dict(Site_rank=i,Metric_rank=r['Metric_rank'],**{k:v for k,v in r.items() if k!='Metric_rank'}) for i,r in enumerate(allrows,1)])
summary=[]
for name,g in groups.items():
    med={k:round(float(np.median([s[k] for s in g if s[k]!=''])),3) for k in metrics+['Global_ipTM']}
    summary.append(dict(Candidate=name,Clean_hits=sum(r['Clean_hit'] for r in g),
        Hit_seeds=len({s['Seed'] for s in g if s['Hit']}),Hits=sum(r['Hit'] for r in g),
        Clash_free=sum(1-r['Clash'] for r in g),**med))
rank(summary)
summary.sort(key=lambda r:(-r['Clean_hits'],-r['Hit_seeds'],-r['Hits'],-r['Clash_free'],r['Metric_rank']))
save('07_30_antibodies.csv',[dict(Site_rank=i,Metric_rank=r['Metric_rank'],**{k:v for k,v in r.items() if k!='Metric_rank'}) for i,r in enumerate(summary,1)])
print('Completed',len(allrows),'models',len(groups),'antibodies')
