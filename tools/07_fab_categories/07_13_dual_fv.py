"""Reconcile the 40 x 29 AF3 dual-Fv screen with 07_11 parents."""
import csv, json, re
from pathlib import Path
from itertools import product
import numpy as np
from scipy.spatial import cKDTree
from prepare_fab_category_input import AA, rows

root=Path('/scratch/ghaedi/mab')
out=Path('results/07_13_dual_fv')
source=root/'fab_category_outputs/fab_AB_pairs'
patch={'A':set(range(126,130)), 'B':{228,229,232,234,236,238,240,241}}
parents={}
order={}
for arm in patch:
    with open(f'results/07_11_design_inventory/07_11_arm_{arm}.csv') as f:
        parents.update({r['Candidate']:r for r in csv.DictReader(f) if r['Cohort']=='Parent Fv'})
    order[arm]=[arm+r['rf2_task'] for r in rows(next(Path('results').glob(f'05_03*/arm_{arm.lower()}.tsv')))]

def fit(a,b):
    u,_,v=np.linalg.svd((a-a.mean(0)).T@(b-b.mean(0)))
    u[:,-1]*=np.linalg.det(u@v)
    return lambda x:(x-a.mean(0))@u@v+b.mean(0)

def rms(a,b):
    return round(float(np.sqrt(np.mean(np.sum((a-b)**2,axis=1)))),2)

def measure(p,expected):
    prefix=str(p)[:-9]
    score=json.loads(Path(prefix+'summary_confidences.json').read_text())
    # Decode just the contacted PAE rows from the native single-line array.
    with open(prefix+'confidences.json') as f:
        fields={k.strip(' "'):v.strip().rstrip(',') for k,v in
                (line.split(':',1) for line in f if ':' in line)}
    tokens=list(zip(json.loads(fields['token_chain_ids']),json.loads(fields['token_res_ids'])))
    index={k:i for i,k in enumerate(tokens)}
    chains=list(dict.fromkeys(c for c,n in tokens))
    assert set(chains)==set(expected) and len(tokens)==len(index)==sum(map(len,expected.values()))
    assert chains==list(dict.fromkeys(score['chain_ids']))
    pae=fields['pae'][2:-2].split('],[')
    assert len(pae)==len(tokens)
    decoded={}
    def error(i,j):
        if i not in decoded: decoded[i]=json.loads('['+pae[i]+']')
        return decoded[i][j]
    atoms=[]; ids=[]; ca=np.zeros((len(tokens),3)); conf=np.full(len(tokens),np.nan)
    for line in p.open():
        if not line.startswith('ATOM '): continue
        a=line.split()
        c,n=a[6],int(a[8])
        i=index[c,n]
        xyz=list(map(float,a[10:13]))
        atoms.append(xyz); ids.append(i)
        if a[3]=='CA':
            assert AA[a[5]]==expected[c][n-1]
            ca[i]=xyz; conf[i]=float(a[14])
    assert np.isfinite(conf).all()
    ids=np.array(ids); atoms=np.array(atoms)
    group=np.array([c[-1] for c,n in tokens])
    sel={c:np.where(group[ids]==c)[0] for c in 'TAB'}
    trees={c:cKDTree(atoms[ii]) for c,ii in sel.items()}
    seed,sample=map(int,re.findall(r'\d+',p.parent.name))
    row=dict(Seed=seed,Sample=sample,Global_ipTM=score['iptm'],pTM=score['ptm'],
             AF3_score=score['ranking_score'],AF3_clash=int(score['has_clash']),
             AB_atom_pairs_lt2A=trees['A'].sparse_distance_matrix(trees['B'],np.nextafter(2.,0.),output_type='coo_matrix').nnz)
    face={}
    for arm in patch:
        d=trees['T'].sparse_distance_matrix(trees[arm],10,output_type='coo_matrix')
        target=ids[sel['T'][d.row]]; fv=ids[sel[arm][d.col]]
        close=d.data<=4.5
        pairs=sorted(set(zip(target[close],fv[close])))
        hits=sorted({tokens[i][1]+28 for i,j in pairs}&patch[arm])
        contact=sorted({j for i,j in pairs})
        errors=[error(i,j) for x,y in pairs for i,j in ((x,y),(y,x))]
        for cutoff in (8,10):
            mask=d.data<=cutoff
            face[arm,cutoff]=np.union1d(target[mask],fv[mask])
        def ip(c): return score['chain_pair_iptm'][chains.index(c+arm)][chains.index('T')]
        metrics=dict(Hotspots=len(hits),Canonical=' '.join(map(str,hits)),H_target_ipTM=ip('H'),
            L_target_ipTM=ip('L'),Fv_pLDDT=round(conf[group==arm].mean(),2),
            Contact_pLDDT=round(conf[contact].mean(),2) if contact else '',
            Contact_PAE_A=round(np.mean(errors),2) if errors else '',Contact_pairs=len(pairs),
            Atom_pairs_lt2A=int(sum(d.data<2)))
        row.update({arm+'_'+k:v for k,v in metrics.items()})
    row['Dual_hit']=int(min(row['A_Hotspots'],row['B_Hotspots'])>=2)
    row['No_close_pairs']=int(not any(row[k] for k in ('AF3_clash','AB_atom_pairs_lt2A','A_Atom_pairs_lt2A','B_Atom_pairs_lt2A')))
    return row,ca,face,tokens,group

def compare(models):
    for r,ca,face,tokens,group in models:
        t=group=='T'
        options=[]
        for s,other,*_ in models:
            if r['Seed']==s['Seed']: continue
            aligned=fit(ca[t],other[t])(ca)
            options.append((rms(aligned[~t],other[~t]),s['Sample'],other,aligned))
        dist,sample,other,aligned=min(options,key=lambda x:x[:2])
        r.update(Pair_LRMSD_A=dist,Other_seed_sample=sample)
        for arm in patch:
            mask=group==arm
            r[arm+'_LRMSD_A']=rms(aligned[mask],other[mask])
            for cutoff in (8,10):
                idx=face[arm,cutoff]
                a,b=ca[idx],other[idx]
                r[f'{arm}_iRMSD{cutoff}_A']=rms(fit(a,b)(a),b) if len(idx)>=3 else ''
                r[f'{arm}_interface{cutoff}_residues']=len(idx)

def priority(r):
    return (r['Dual_hit'],sum(r[a+'_Hotspots']>=2 for a in patch),r['No_close_pairs'],
            min(r['A_Hotspots'],r['B_Hotspots']),r['A_Hotspots']+r['B_Hotspots'],r['AF3_score'])

def save(name,records):
    with (out/f'07_13_{name}.csv').open('w') as f:
        w=csv.DictWriter(f,list(dict.fromkeys(k for r in records for k in r)),lineterminator='\n')
        w.writeheader()
        w.writerows(records)

def main():
    summary=[]; samples=[]
    for idx,(a,b) in enumerate(product(order['A'],order['B'])):
        key=dict(Index=idx,Arm_A=a,Arm_B=b)
        files=sorted((source/f'index_{idx}').glob('*/seed-*/*_model.cif'))
        row=dict(**key,Models=len(files))
        summary.append(row)
        if not files: continue
        assert all(p.parents[1].name==f'fabAB_{a}_{b}' for p in files)
        inp=root/f'fab_category_inputs/fab_AB_pairs/index_{idx}.json'
        expected={s['protein']['id']:s['protein']['sequence'] for s in json.loads(inp.read_text())['sequences']}
        assert set(expected)=={'HA','LA','HB','LB','T'} and len(expected['T'])==438
        for name in (a,b):
            for chain in 'HL': assert expected[chain+name[0]]==parents[name]['V'+chain]
        models=[measure(p,expected) for p in files]
        assert len(models)==4 and all(m[3]==models[0][3] for m in models)
        ss=[m[0] for m in models]
        assert {(r['Seed'],r['Sample']) for r in ss}==set(product((101,202),(0,1)))
        compare(models)
        samples.extend([{**key,**r} for r in ss])
        both=[r for r in ss if r['Dual_hit']]
        row.update(Dual_hits=len(both),Dual_seeds=len({r['Seed'] for r in both}),
                   Clean_dual_hits=sum(r['No_close_pairs'] for r in both),
                   A_hits=sum(r['A_Hotspots']>=2 for r in ss),B_hits=sum(r['B_Hotspots']>=2 for r in ss),
                   **max(ss,key=priority))
        if len(samples)%200==0: print(len(samples),flush=True)
    assert len(samples)==len(list(source.glob('index_*/*/seed-*/*_model.cif')))
    summary.sort(key=lambda r:(r.get('Dual_hits',-1),r.get('Clean_dual_hits',0),
                               r.get('A_hits',0)+r.get('B_hits',0),priority(r) if r['Models'] else ()),reverse=True)
    print(len(summary),len(samples),sum(r['Dual_hit'] for r in samples))
    save('pairs',summary)
    save('samples',samples)

if __name__=='__main__': main()
