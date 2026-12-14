"""Summarize the December intact-4Ig single-arm snapshot."""
import csv, json, re
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.spatial import cKDTree

root = Path('/scratch/ghaedi/mab')
out = Path('results/07_10_arm_selection')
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

def summarize(name,group,folder=None,lengths=None,**extra):
    row=dict(Candidate=name,Cohort=group,Models=0,**extra)
    if folder:
        models=[measure(p,name[0],lengths) for p in sorted(folder.glob('**/seed-*_sample-*/*_model.cif'))]
        if models:
            assert len(models)==4,folder
            for m in models:
                m[0]['Cross_seed_RMSD_A']=min(rmsd(m,n) for n in models if m[0]['Seed']!=n[0]['Seed'])
            samples=[m[0] for m in models]
            hits=[s for s in samples if s['Hotspots']>=2]
            best=max(samples,key=lambda s:(s['Hotspots']>=2,-s['AF3_clash'],s['Hotspots'],
                                           max(s['H_target_ipTM'],s['L_target_ipTM']),s['AF3_score']))
            row.update(Models=4,Hits=len(hits),Hit_seeds=len({s['Seed'] for s in hits}),
                       Clean_hits=sum(not s['AF3_clash'] and not s['Atom_pairs_lt2A'] for s in hits),**best)
    return row

def save(arm,rows):
    rows.sort(key=lambda r:(-r.get('Hits',-1),-r.get('Hit_seeds',0),-r.get('Clean_hits',0),
                            -r.get('Hotspots',0),-max(r.get('H_target_ipTM',0),r.get('L_target_ipTM',0)),r['Candidate']))
    cols=['Review_order','Candidate','Cohort','Models','Hits','Hit_seeds','Clean_hits']
    cols+= [k for k in dict.fromkeys(k for r in rows for k in r) if k not in cols]
    with (out/f'07_10_arm_{arm}.csv').open('w') as f:
        w=csv.DictWriter(f,cols,lineterminator='\n')
        w.writeheader()
        for i,r in enumerate(rows,1):
            if r['Models']: r['Review_order']=i
            w.writerow(r)
    print(arm,len(rows),Counter((r['Cohort'],r['Models']) for r in rows))

for arm,count in [('B',29),('A',40)]:
    rows=[summarize(arm+p.name.split('task')[-1],'Parent Fv',p)
          for p in (root/f'fab_category_outputs/fab_{arm}_only').glob('index_*/*rf2_task*') if p.is_dir()]
    print(arm,Counter(r.get('Hits') for r in rows),flush=True)
    assert len(rows)==count and all(r['Models']==4 for r in rows)
    if arm=='B':
        rows.append(summarize('B282 S31T','Redesign Fv',Note='Timeout'))
    else:
        for job,name in [('27785535','A232 VL T26S'),('27790007','A275 VH S104T')]:
            rows.append(summarize(name,'Redesign Fv',root/'04_16_loop_hypotheses'/job,Note='Did not advance'))
        geo={r['pose']:r for r in read('04_22*/04_22_geometry.tsv')}
        for r in read('04_28*/*sequences.tsv'):
            seed,n=r['backbone'],int(r['sample'])
            folder=(root/'04_29_arm_a_af3_cohort/models'/f'arma_{seed}_mpnn{n:03d}_fullfab' if n else
                    root/'04_26_arm_a_sequence_pilot'/dict(zip(['412','421'],['27789933','27790229']))[seed])
            g=geo[seed]
            rows.append(summarize(f'A{seed}-MPNN{n:03d}','412/421 Fab',folder,[len(r['VH']),len(r['VL'])],
                Parent_N104_NAG_A=g['min_fab_N104_NAG_A'],Parent_clearance_A=g['worst_fab_clearance_A'],
                Parent_tilt_A=g['worst_fab_clearance_10deg_A']))
        for r in read('05_04*/*sequence_screen.tsv'):
            rows.append(summarize("A%s-MPNN%03d"%(r['seed'],int(r['sample'])),'Breadth',
                Note='Parent geometry hold',Parent_N104_NAG_A=r['parent_min_fab_N104_NAG_A'],
                Parent_clearance_A=r['parent_nominal_clearance_A'],Parent_tilt_A=r['parent_tilt_clearance_A'],
                Parent_Fv_lt2A=r['parent_fv_pairs_lt2'],Parent_constant_lt2A=r['parent_max_constant_pairs_lt2'],
                CDR_Cys=r['cdrs_with_cysteine'],New_sequons=r['new_sequons_variable_index'],Repeat4=r['cdrs_with_repeat4']))
        for r in read('05_04*/*rejections.tsv'):
            rows.append(summarize("A%s-MPNN%03d"%(r['seed'],int(r['sample'])),'Rejected',Note=r['reason']))
    save(arm,rows)
