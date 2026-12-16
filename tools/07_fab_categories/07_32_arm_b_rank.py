"""Arm B samples. Adapted from 07_30_arm_a_rank.py at cd38c31."""
import csv, json, re
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree

import os
root = Path(os.environ["MAB_SCRATCH_ROOT"])
def measure(path, lengths, size):
    prefix=str(path)[:-9]
    score=json.load(open(prefix+'summary_confidences.json'))
    data=json.load(open(prefix+'confidences.json'))
    chains=list(dict.fromkeys(data['token_chain_ids']))
    t=chains.index('T')
    h,l=[next(c for c in chains if c.startswith(x)) for x in 'HL']
    tokens=list(zip(data['token_chain_ids'],data['token_res_ids']))
    index={k:i for i,k in enumerate(tokens)}
    assert all(tokens.count(k)==1 for k in index if k[0] in (h,l,'T')) and tokens.count(('T',size))==1
    limits=dict(zip([h,l],lengths or [999,999]))
    xyz=[]; ids=[]; ca={}; confidence={}
    for line in path.open():
        if not line.startswith('ATOM '): continue
        a=line.split()
        k=a[6],int(a[8])
        if k[0]!='T' and (k[0] not in limits or k[1]>limits[k[0]]): continue
        point=list(map(float,a[10:13]))
        ids.append(index[k]); xyz.append(point)
        if a[3]=='CA':
            ca[k]=point
            confidence[index[k]]=float(a[14])
    target=np.array([ca['T',i] for i in range(1,size+1)])
    fv=np.array([ca[k] for k in sorted(ca) if k[0]!='T'])
    if lengths: assert len(fv)==sum(lengths)
    ids=np.array(ids); xyz=np.array(xyz)
    mask=np.array([tokens[i][0]=='T' for i in ids])
    pairs=cKDTree(xyz[mask]).sparse_distance_matrix(cKDTree(xyz[~mask]),4.5,output_type='coo_matrix')
    contacts=sorted(set(zip(ids[mask][pairs.row],ids[~mask][pairs.col])))
    face={j for i,j in contacts}
    err=[data['pae'][a][b] for i,j in contacts for a,b in [(i,j),(j,i)]]
    seed,sample=map(int,re.findall(r'\d+',path.parent.name))
    def ip(c): return score['chain_pair_iptm'][chains.index(c)][t]
    row=dict(Seed=seed,Sample=sample,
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
out=Path('results/07_32_arm_b_rank')
allrows=[]
pairs={}
for run,pattern,size,count in [
    ('Intact','fab_category_outputs/fab_B_only/index_*/fabB*',438,29),
    ('Fab','04_23_arm_b_bound_pose/27718731/task_*/*n215',438,2),
    ('Crop','af3_validation_shortlist/armB_*/*task*',94,29),
    ('Pilot','af3_validation_pilot/armB*/*task*',94,1)]:
    folders=sorted(p for p in root.glob(pattern) if p.is_dir())
    assert len(folders)==count,(run,len(folders))
    for folder in folders:
        name='B'+re.search(r'task(\d+)',folder.name)[1]
        seq=[i['protein']['sequence'] for i in json.load(open(next(folder.glob('*_data.json'))))['sequences'] if 'protein' in i][:2]
        if run=='Fab':
            seq=[seq[0][:seq[0].index('ASTK')],seq[1][:seq[1].index('RTVA')]]
        assert pairs.setdefault(name,tuple(seq))==tuple(seq),name
        paths=sorted(folder.glob('seed-*_sample-*/*_model.cif'))
        models=[measure(p,list(map(len,seq)),size) for p in paths]
        assert len(models)==4 and {(m[0]['Seed'],m[0]['Sample']) for m in models}=={(101,0),(101,1),(202,0),(202,1)}
        for p,m in zip(paths,models):
            r=m[0]
            r['Cross_seed_RMSD_A']=min(rmsd(m,n) for n in models if r['Seed']!=n[0]['Seed'])
            allrows.append(dict(Candidate=name,Run=run,Target_ipTM=max(r['H_target_ipTM'],r['L_target_ipTM']),**r,Source=str(p.relative_to(root))))
    print(run,len(allrows),flush=True)
assert len(set(pairs.values()))==30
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

rank(allrows)
save('07_32_models.csv',[dict(Rank=i,**r) for i,r in enumerate(allrows,1)])
