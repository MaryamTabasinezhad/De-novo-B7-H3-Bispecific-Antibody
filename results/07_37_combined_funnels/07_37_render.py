"""Combined slide from 07_34, 07_35 and 07_36 at 24791ae."""
import subprocess
data = [
    ('Arm A','Intact B7-H3',2892,60,240,117,13,8),
    ('Arm B','Intact B7-H3',1191,30,124,81,23,15),
    ('TfR1 scFv','251-residue TfR1 fragment',468,176,704,395,234,118),
]
navy,gray,blue,green='#102E47','#435E72','#095C93','#007459'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900"><rect width="1600" height="900" fill="white"/>']
def label(x,y,s,size,color=navy,weight=700):
    svg.append(f'<text x="{x}" y="{y}" font-family="Liberation Sans" text-anchor="middle" font-size="{size}" font-weight="{weight}" fill="{color}">{s}</text>')
label(800,69,'B7-H3 and TfR1 discovery funnels',53)
for x in [545,1055]:
    svg.append(f'<path d="M{x} 109v632" stroke="#d5e1e8" stroke-width="2"/>')
for x,(title,target,designs,candidates,n,local,site,both) in zip([290,800,1310],data):
    label(x,141,title,39)
    label(x,176,target,25,gray,400)
    for i,(count,desc,fill) in enumerate([(designs,'Unique VH/VL pairs','#CCE2F8'),(candidates,'Candidates modeled','#B7E2EE'),(n,'AlphaFold 3 predictions','#B0E9D6')]):
        y=199+i*111
        w=235-i*26
        svg.append(f'<path d="M{x-w} {y}h{2*w}l-24 105h{-2*w+48}Z" fill="{fill}"/>')
        label(x,y+52,f'{count:,}',49)
        label(x,y+86,desc,24)
    svg.append(f'<path d="M{x} 526v18h-114v17m114 -17h114v17" fill="none" stroke="#7194a8" stroke-width="3"/>')
    for a,val,desc,c in [(x-114,local,'Local confidence',blue),(x+114,site,'Intended site',green)]:
        label(a,592,desc,23,c)
        label(a,633,f'{val} ({val/n:.1%})',30,c)
    svg.append(f'<rect x="{x-222}" y="662" width="444" height="79" rx="12" fill="{navy}"/>')
    label(x,712,f'Both criteria  ·  {both} ({both/n:.1%})',31,'white')
label(800,793,'Each percentage uses all AlphaFold 3 predictions in its column. The two checks can overlap.',26)
label(800,835,'Local confidence requires mean Fv pLDDT ≥ 85 and contact pLDDT ≥ 70. Site hits require ≥ 2 intended residues within 4.5 Å.',23,gray,400)
label(800,872,'Funnel widths are schematic. These exploratory screens do not establish binding.',23,gray,400)
svg.append('</svg>')
subprocess.run(['rsvg-convert','-w','3840','-o','reports/pitchdeck/arma_armb_tfr1_scfv_funnels.png'],input=''.join(svg).encode(),check=True)
