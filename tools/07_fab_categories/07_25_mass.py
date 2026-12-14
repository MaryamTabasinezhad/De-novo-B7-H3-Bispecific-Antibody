"""Average neutral polypeptide masses for the illustrated Fab examples."""
from pathlib import Path
import csv
out=Path('results/07_25_fab_process')
aa='ACDEFGHIKLMNPQRSTVWY'
codes=dict(zip('ALA CYS ASP GLU PHE GLY HIS ILE LYS LEU MET ASN PRO GLN ARG SER THR VAL TRP TYR'.split(),aa))
# Average residue masses in Da, with a terminal water added per free chain.
mass=dict(zip(aa,[71.0788,103.1388,115.0886,129.1155,147.1766,57.0519,137.1411,113.1594,128.1741,113.1594,131.1926,114.1038,97.1167,128.1307,156.1875,87.0782,101.1051,99.1326,186.2132,163.1760]))
rows=[]
def record(name,n,m):
    rows.append((name,n,round(m/1000,4)))
arms=[]
for arm in 'AB':
    lines=(out/f'07_25_Fab_{arm}.pdb').read_text().splitlines()
    total=0;length=0
    for chain in 'HL':
        atoms=[l for l in lines if l.startswith('ATOM') and l[21]==chain and l[12:16].strip()=='CA']
        assert [int(l[22:26]) for l in atoms]==list(range(1,len(atoms)+1))
        seq=''.join(codes[l[17:20]] for l in atoms)
        if chain=='H':assert seq.endswith('VEPKSCDK')
        value=sum(mass[c] for c in seq)+18.0153
        record('Fab '+arm+' '+chain,len(seq),value)
        total+=value;length+=len(seq)
    record('Fab '+arm,length,total)
    arms.append((length,total))
n,m=map(sum,zip(*arms))
record('Both Fabs',n,m)
# Secreted human IGHG1, UniProt P01857 residues 106–330, ending GK.
# Count only residues beyond the existing heavy-chain ends. No extra chain termini.
counts=[7,6,10,15,7,10,7,4,19,18,2,11,22,9,6,20,16,23,4,9]
assert sum(counts)==225
extra=2*sum(mass[c]*k for c,k in zip(aa,counts))
record('Added hinge and Fc',450,extra)
record('Proposed IgG1',n+450,m+extra)
with (out/'07_25_mass.csv').open('w') as f:
    csv.writer(f,lineterminator='\n').writerows([('Component','Amino_acids','Estimated_kDa'),*rows])
