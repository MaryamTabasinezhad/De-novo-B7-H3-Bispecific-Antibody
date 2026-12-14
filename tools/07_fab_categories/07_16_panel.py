"""Compose matched-camera projections without cropping individual models."""
import csv,os
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from matplotlib import get_data_path

out=Path('results/07_16_aligned_views')
work=Path('work/07_16_aligned_views')
with (out/'07_16_selection.csv').open() as f:
    rows=[r for r in csv.DictReader(f) if r['selected']=='True']
with open('results/07_13_dual_fv/07_13_samples.csv') as f:
    samples=list(csv.DictReader(f))
ink='#102D42';muted='#415E70';blue='#075EB6';green='#00774A'
def text(x,y,s,sz=40,c=ink,b=False,anchor='lm'):
    fp='DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'
    font=ImageFont.truetype(str(Path(get_data_path())/'fonts/ttf'/fp),sz)
    box=draw.textbbox((x,y),s,font=font,anchor=anchor)
    assert box[0]>=0 and box[2]<img.width,(s,box)
    draw.text((x,y),s,font=font,fill=c,anchor=anchor)

polish=os.getenv('POLISH')=='1'
output=Path('results/07_17_polished_views') if polish else out
frames=Path('work/07_17_polished_views') if polish else work
for mode in ('fixed','native'):
    fixed=mode=='fixed'
    img=Image.new('RGB',(3460,3170),'white')
    draw=ImageDraw.Draw(img)
    text(100,95,'Dual-Fv poses on a common B7-H3 reference' if fixed else 'Dual-Fv poses with each predicted B7-H3 surface',78,ink,True)
    text(100,202,'All poses fitted to A205 + B251 using 438 B7-H3 Cα atoms    •    Identical camera and scale    •    Two seeds × two samples per pair',42,muted)
    for x,c,title in [(100,'#D9D9D9','B7-H3'),(480,'#58ABEB' if polish else '#77BEFC','Patch A'),(880,'#60CC89' if polish else '#78DB9D','Patch B'),(1290,blue,'Arm A'),(1660,green,'Arm B')]:
        draw.ellipse((x,266,x+48,314),c)
        text(x+68,290,title,42,ink,True)
    text(2100,290,'ipTM order   VH–target / VL–target',43,muted,True)
    for y in [367,1637,2907]:
        draw.line((90,y,3370,y),'#C7D5DC',3)
    draw.line((1730,404,1730,2870),'#D9E3E9',3)
    for i,r in enumerate(rows):
        name=r['Pair']
        ss=[s for s in samples if s['Index']==r['Index']]
        rep,=[s for s in ss if (s['Seed'],s['Sample'])==(r['seed'],r['sample'])]
        assert all(float(r[k+a])==float(rep[a+'_'+k+'_target_ipTM']) for a in 'AB' for k in 'HL')
        hits=sum(int(s['Dual_hit']) for s in ss)
        assert len(ss)==4
        x=890+1680*(i%2);y=367+1270*(i//2)
        filemode='fixed' if i==0 else mode
        model=Image.open(frames/f'{filemode}_{name}.png')
        assert model.size==(1650,1000)
        xmin,ymin,xmax,ymax=model.getbbox()
        assert min(xmin,ymin,1650-xmax,1000-ymax)>3
        model=model.resize((1452,880),Image.Resampling.LANCZOS)
        img.paste(model,(x-726,y+119),model)
        text(x-725,y+75,name.replace('_',' + '),60,ink,True)
        text(x+725,y+75,f"Dual hits    {hits}/4",47,ink if hits else muted,True,'rm')
        for a,dx,color in [('A',-365,blue),('B',365,green)]:
            text(x+dx,y+1040,f"Arm {a} ipTM   {float(r['H'+a]):.2f} / {float(r['L'+a]):.2f}",46,color,True,'mm')
            total=4 if a=='A' else 8
            text(x+dx,y+1118,f"Patch {a} contacts    {rep[a+'_Hotspots']}/{total} residues",39,muted,False,'mm')
        rms=float(np.load(work/(name+'.npz'))['rms'])
        text(x,y+1205,f"Seed {r['seed']}  ·  Sample {r['sample']}     |     B7-H3 fit RMSD  {rms:.1f} Å",39,muted,False,'mm')
    text(100,2982,'The gray surface is fixed. Apparent gaps or overlaps may reflect differences in B7-H3 shape.' if fixed else 'Each surface moves with its own Fvs during alignment. The differences in antigen shape are retained.',45,ink,True)
    text(100,3080,'A dual hit requires ≥2 intended residues per arm within 4.5 Å in the original prediction. All poses have low interface confidence.',43,muted)
    suffix='improved' if fixed else 'aligned_surfaces'
    img.save(output/(f'07_17_{mode}_polished.png' if polish else f'07_16_{suffix}.png'))
    img.resize((1211,1110),Image.Resampling.LANCZOS).save(frames/f'{mode}.jpg',quality=93)
