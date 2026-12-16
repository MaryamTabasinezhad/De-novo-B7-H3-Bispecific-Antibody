from pathlib import Path
import subprocess
out=Path(__file__).parent
work=Path("work/11_04_cartoon")
work.mkdir(exist_ok=True,parents=True)
pdb=work/'11_04_box.pdb'
src=out.parent/'11_03_complex/11_03_complex.pdb'
pdb.write_text("CRYST1  500.000  500.000  500.000  90.00  90.00  90.00 P 1           1\n"+src.read_text())
dat=work/'11_04.dat'
subprocess.run(['gmx','dssp','-s',str(pdb),'-f',str(pdb),'-o',str(dat),'-sel','Protein','-hmode','dssp'],check=True)
ss=dat.read_text().strip().replace('=','')
with (out/'11_04_dssp.csv').open('w') as f:
 print('Chain,DSSP',file=f)
 for c in 'ALBMKHST':
  n=sum(l.startswith('ATOM') and l[21]==c and l[12:16].strip()=='CA' for l in src.read_text().splitlines())
  print(c,n,ss[:n].count('E'))
  print(c,ss[:n],sep=',',file=f)
  ss=ss[n:]
 assert not ss
