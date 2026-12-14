"""Join historical design records to the intact-target review by source file."""
import csv, json, re
from pathlib import Path
from collections import Counter
from prepare_fab_category_input import pdb_sequences, rows

base = Path('results')
scratch = Path('/scratch/ghaedi/mab')
out = base/'07_11_design_inventory'

def table(pattern):
    path, = base.glob(pattern)
    return rows(path)

def pair(p):
    chains = pdb_sequences(p, {'H','L'})
    return tuple(''.join(a for _,a in chains[c]) for c in 'HL')

def tagged(r, seq):
    r.update(VH=seq[0], VL=seq[1], Kind='Sequence')
    return r

def backbone(arm,g):
    return dict(Candidate=f"{arm}-BB-{g['pose']}",Kind='Backbone only',Cohort='Breadth',
                Note='No sequence verified',Parent_patch=g['anchors_le4p5'].replace(',',' '),
                Parent_Fv_lt2A=g['fv_pairs_lt2'],Parent_constant_lt2A=g['max_constant_pairs_lt2'],
                Parent_clearance_A=g['worst_fab_clearance_A'],Parent_tilt_A=g['worst_fab_clearance_10deg_A'],
                Parent_N104_NAG_A=g.get('min_fab_N104_NAG_A',''),Fixed_blocks=g['fixed_blocks_match'])

def build(arm):
    with (base/f'07_10_arm_selection/07_10_arm_{arm}.csv').open() as f:
        original=list(csv.DictReader(f))
    parents={r['Candidate']:r for r in original if r['Cohort']=='Parent Fv'}
    selected={r['file']:arm+r['rf2_task'] for r in table(f'05_03*/arm_{arm.lower()}.tsv')}
    assert set(selected.values())==set(parents)
    interface={r['file']:r for r in table(f'05_02*/arm_{arm.lower()}.tsv')}
    crop={arm+r['rf2_task']:r for r in table('06_02*/per_input.tsv') if r['arm']==arm}
    records=[]
    for r in table(f'05_01*/arm_{arm.lower()}.tsv'):
        path=r['file']
        task,n=re.search(r'task_(\d+)/ab_0_dldesign_(\d+)_best',path).groups()
        key=f'{arm}-RF2-{task}-{n}'
        src=scratch/f'rfantibody_b7h3_proteinmpnn_20260925/output/{arm}/task_{task}/ab_0_dldesign_{n}.pdb'
        seq=pair(src)
        if path in selected:
            item=parents.pop(selected[path])
            assert seq==pair(path),path
            c=crop[item['Candidate']]
            item.update(Crop_hits=c['samples_contact_ge2'],Crop_H_ipTM=round(float(c['mean_HT_iptm']),3),
                        Crop_L_ipTM=round(float(c['mean_LT_iptm']),3))
        else:
            item=dict(Candidate=key,Cohort='September library',Models=0,Note='Outside shortlist')
        contact=interface.get(path,{})
        item.update(Source_ID=key,RF2_geometry=r['status'],RF2_min_A=round(float(r['min_hl_t_angstrom']),3),
                    RF2_contacts=r['contacts_lt_4_5'],RF2_lt2A=r['overlaps_lt_2_0'],
                    RF2_patch=contact.get('selected_epitope_residues','').replace(',',' '),
                    RF2_hotspots=contact.get('selected_epitope_contacts',''))
        records.append(tagged(item,seq))
    assert not parents
    for line in Path('reports/05_01_rf2_qc.md').read_text().splitlines():
        if line.startswith(f'| {arm} | `ab_0_dldesign_'):
            _,name,score,dist,count,_=map(str.strip,line.strip('|').split('|'))
            name=name.strip('`')
            seq=pair(scratch/f'rfantibody_b7h3_mpnn_20260923/output/{arm}/{name}.pdb')
            records.append(tagged(dict(Candidate=f'{arm}-pilot-{name[-1]}',Cohort='September pilot',
                Models=0,RF2_geometry='REJECT',RF2_pLDDT_0_1=score,RF2_min_A=dist.split()[0],RF2_contacts=count),seq))
    designs={}
    if arm=='A':
        for pattern in ('04_28*/*sequences.tsv','05_04*/*sequence_screen.tsv','05_04*/*rejections.tsv'):
            for d in table(pattern):
                seed=d.get('backbone',d.get('seed'))
                designs[f"A{seed}-MPNN{int(d['sample']):03d}"]=(d['VH'],d['VL'])
        for stage in ['04_26','04_27']:
            assert {(r['VH'],r['VL']) for r in table(stage+'*/*sequences.tsv')} <= set(designs.values())
    for r in original:
        if r['Cohort']=='Parent Fv': continue
        if r['Cohort']=='Redesign Fv':
            name=r['Candidate'].split()[0]
            p,=base.glob(f'04_*/*_{name}_af3.json')
            chains={s['protein']['id']:s['protein']['sequence'] for s in json.loads(p.read_text())['sequences']}
            seq=chains['H'+arm],chains['L'+arm]
        else:
            seq=designs.pop(r['Candidate'])
        records.append(tagged(r,seq))
    assert not designs
    if arm=='A':
        missing={d['seed'] for d in table('05_04*/*coverage.tsv') if d['designs_present']=='0'}
        geom=[g for g in table('04_28*/*geometry.tsv') if g['pose'] in missing]
        assert len(geom)==122
    else:
        geom=table('04_30*/*geometry.tsv')
        assert {g['pose'] for g in geom}=={str(i) for i in range(1001,1601)}
    records.extend(backbone(arm,g) for g in geom)
    records.sort(key=lambda r:(int(r.get('Review_order') or 9999),r['Kind']!='Sequence',r['Cohort'],r['Candidate']))
    pairs=set()
    for r in records:
        if r['Kind']=='Sequence':
            seq=r['VH'],r['VL']
            assert all(seq)
            assert seq not in pairs, r['Candidate']
            pairs.add(seq)
    assert len(set(r['Candidate'] for r in records))==len(records)
    print(arm,len(records),len(pairs),Counter(r['Cohort'] for r in records),flush=True)
    fields=['Candidate','Kind','Cohort','Note','Review_order','Models','Hits','Hit_seeds','Clean_hits',
            'Hotspots','Canonical','H_target_ipTM','L_target_ipTM','Global_ipTM','pTM','Fv_pLDDT',
            'Contact_pLDDT','Contact_PAE_A','Cross_seed_RMSD_A','AF3_clash','Atom_pairs_lt2A']
    fields+=sorted(set().union(*(r.keys() for r in records))-set(fields)-{'VH','VL'})+['VH','VL']
    with (out/f'07_11_arm_{arm}.csv').open('w') as f:
        w=csv.DictWriter(f,fields,lineterminator='\n')
        w.writeheader()
        w.writerows(records)

for arm in 'AB':
    build(arm)
