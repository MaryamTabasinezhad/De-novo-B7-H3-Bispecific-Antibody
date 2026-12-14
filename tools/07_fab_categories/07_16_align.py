"""Select cognate pairs, rigidly fit chain T and mesh the antigen surface."""
import csv,json,shutil
from pathlib import Path
from itertools import product
import numpy as np
from scipy.spatial import cKDTree
from scipy import ndimage as nd

out=Path('results/07_16_aligned_views')
work=Path('work/07_16_aligned_views')
work.mkdir(exist_ok=True,parents=True)
base=Path('/scratch/ghaedi/mab/fab_category_outputs/fab_AB_pairs')
patch=[{126,127,128,129},{228,229,232,234,236,238,240,241}]

def surface(atoms,nums,elements):
    # Rasterize the union of probe-expanded atoms. Erode by the probe radius.
    step=.65
    origin=atoms.min(0)-6
    grid=np.zeros(np.ceil((atoms.max(0)+6-origin)/step).astype(int),bool)
    for p,e in zip((atoms-origin)/step,elements):
        radius=({'N':1.55,'C':1.7,'O':1.52,'S':1.8}[e]+1.4)/step
        box=tuple(slice(int(u-radius),int(u+radius)+2) for u in p)
        grid[box]|=sum((x-u)**2 for x,u in zip(np.ogrid[box],p))<=radius**2
    field=nd.gaussian_filter(nd.distance_transform_edt(nd.binary_fill_holes(grid)),.85)
    inside=field>1.4/step+.4
    # Surface nets with shared vertices in cells straddling the contour.
    cells=(nd.maximum_filter(inside,2)!=nd.minimum_filter(inside,2))
    idx=np.zeros(grid.shape,np.int32)
    verts=np.argwhere(cells)
    idx[cells]=np.arange(len(verts))
    faces=[]
    for axis in range(3):
        for sign in [1,-1]:
            q=np.argwhere(inside & ~np.roll(inside,-sign,axis))
            u,v=np.roll(np.eye(3,dtype=int),-axis,axis=0)[1:]
            start=q+np.eye(3,dtype=int)[axis]*int(sign>0)
            face=np.stack([idx[tuple((start+d).T)] for d in (0,u,u+v,v)],axis=1)
            faces.append(face[:,::sign])
    faces=np.vstack(faces)
    xyz=(verts-.5)*step+origin
    src=faces.ravel(); dst=np.roll(faces,-1,axis=1).ravel()
    count=np.bincount(src)[:,None]
    for _ in range(5):
        avg=np.stack([np.bincount(src,weights=x[dst]) for x in xyz.T],axis=1)/count
        xyz=.45*xyz+.55*avg
    near=cKDTree(atoms).query(xyz[faces].mean(1))[1]
    groups=np.select([np.isin(nums[near],list(s)) for s in patch],[1,2],0)
    assert len(set(groups))==3 and np.isfinite(xyz).all()
    return xyz,faces,groups

def load(p):
    a=[l.split() for l in p.open() if l.startswith('ATOM ')]
    return (np.array([r[10:13] for r in a],float),np.array([r[6] for r in a]),
            np.array([r[3] for r in a]),np.array([int(r[8])+28 for r in a]),np.array([r[2] for r in a]))

def prepare():
    log=[]
    with open('results/07_13_dual_fv/07_13_samples.csv') as f:
        hits={(int(q['Index']),q['Seed'],q['Sample']):int(q['Dual_hit']) for q in csv.DictReader(f)}
    for idx in [246,210,69,187]:
        folder,=(base/f'index_{idx}').glob('fabAB_*')
        with next(folder.glob('*ranking_scores.csv')).open() as f: scores=list(csv.DictReader(f))
        assert len(scores)==4
        for r in scores:
            sub=folder/('seed-{seed}_sample-{sample}'.format(**r))
            p,=sub.glob('*_model.cif')
            xyz,c,atom,num,el=load(p)
            trees={k:cKDTree(xyz[c==k]) for k in set(c)}
            contacts=[trees[h].count_neighbors(trees[l],4.5) for h,l in product(['HA','HB'],['LA','LB'])]
            aa,ab,ba,bb=contacts
            paired=min(aa,bb)>max(ab,ba)
            j=json.loads(next(sub.glob('*summary_confidences.json')).read_text())
            chains=list(dict.fromkeys(j['chain_ids']))
            ip={k:j['chain_pair_iptm'][chains.index(k)][chains.index('T')] for k in ('HA','LA','HB','LB')}
            log.append(dict(Index=idx,Pair=folder.name[6:],**r,AA=aa,AB=ab,BA=ba,BB=bb,paired=paired,dual=hits[idx,r['seed'],r['sample']],**ip,selected=False))
        best=max((r for r in log[-4:] if r['paired']),key=lambda r:(r['dual'],float(r['ranking_score'])))
        best['selected']=True
        src,=(folder/('seed-{seed}_sample-{sample}'.format(**best))).glob('*_model.cif')
        model=next(Path('results/07_15_paired_views').glob('*_'+best['Pair']+'.cif'))
        if src.read_bytes()!=model.read_bytes():
            assert idx==187
            shutil.copyfile(src,out/'07_16_A135_B272.cif')
    with (out/'07_16_selection.csv').open('w') as f:
        w=csv.DictWriter(f,log[0],lineterminator='\n');w.writeheader();w.writerows(log)

if __name__=='__main__':
    import sys
    if '--select' in sys.argv: prepare()
    with (out/'07_16_selection.csv').open() as f: selected=[r for r in csv.DictReader(f) if r['selected']=='True']
    for r in selected:
        name=r['Pair']
        file=next((out if r['Index']=='187' else Path('results/07_15_paired_views')).glob('*_'+name+'.cif'))
        xyz,c,atom,num,el=load(file)
        t=c=='T'; ca=t&(atom=='CA')
        assert np.array_equal(num[ca],np.arange(29,467))
        xyz-=xyz[ca].mean(0)
        if r['Index']=='246': ref=xyz[ca].copy()
        u,_,v=np.linalg.svd(xyz[ca].T@ref)
        u[:,-1]*=np.linalg.det(u@v)
        xyz=xyz@u@v
        rms=np.sqrt(np.mean(np.sum((xyz[ca]-ref)**2,1)))
        print(name,rms,flush=True)
        vertices,faces,groups=surface(xyz[t],num[t],el[t])
        np.savez(work/(name+'.npz'),xyz=xyz,c=c,atom=atom,num=num,vertices=vertices,faces=faces,groups=groups,rms=rms)
