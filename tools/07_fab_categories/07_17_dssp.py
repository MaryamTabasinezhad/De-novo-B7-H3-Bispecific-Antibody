"""Assign strand locations on each original Fv chain for the 07_17 cartoons."""
import csv,subprocess
from pathlib import Path

out=Path('results/07_17_polished_views')
work=Path('work/07_17_polished_views')
work.mkdir(parents=True,exist_ok=True)
with open('results/07_16_aligned_views/07_16_selection.csv') as f:
    names=[r['Pair'] for r in csv.DictReader(f) if r['selected']=='True']
records=[]
for name in names:
    stage='07_16_aligned_views' if name=='A135_B272' else '07_15_paired_views'
    path,=(Path('results')/stage).glob('*_'+name+'.cif')
    atoms=[l.split() for l in path.open() if l.startswith('ATOM ')]
    for chain in ('HA','LA','HB','LB'):
        pdb=work/f'{name}_{chain}.pdb'
        residues=[]
        with pdb.open('w') as f:
            f.write("CRYST1  200.000  200.000  200.000  90.00  90.00  90.00 P 1           1\n")
            for a in atoms:
                if a[6]!=chain: continue
                if a[3]=='CA': residues.append(int(a[8]))
                f.write(f'ATOM  {int(a[1]):5d} {(" "+a[3]):4s} {a[5]} A{int(a[8]):4d}    '
                        +''.join(f'{float(x):8.3f}' for x in a[10:13])+f'  1.00  0.00          {a[2]:>2s}\n')
            f.write('TER\nEND\n')
        dat=pdb.with_suffix('.dat')
        job=subprocess.run(['gmx','dssp','-s',str(pdb),'-f',str(pdb),'-o',str(dat),
                            '-sel','Protein','-hmode','dssp'],
                           capture_output=True,text=True)
        if job.returncode: raise RuntimeError(job.stderr)
        ss=dat.read_text().strip()
        assert residues==list(range(1,len(ss)+1)) and 'E' in ss,(chain,len(residues),ss)
        records.append([name,chain,ss])
with (out/'07_17_dssp.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['Pair','Chain','DSSP'])
    w.writerows(records)
