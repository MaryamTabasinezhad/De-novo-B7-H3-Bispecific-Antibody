"""Show the first four correctly paired representative samples from 07_13."""
import csv
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from matplotlib import get_data_path

out=Path('results/07_15_paired_views')
with open('results/07_13_dual_fv/07_13_pairs.csv') as f:
    rows=list(csv.DictReader(f))[1:5]
img=Image.new('RGB',(3200,2180),'white')
draw=ImageDraw.Draw(img)
def label(x,y,text,size,color='#132D42',bold=False,anchor='lm'):
    font='DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
    label_font=ImageFont.truetype(str(Path(get_data_path())/'fonts/ttf'/font),size)
    draw.text((x,y),text,font=label_font,fill=color,anchor=anchor)

label(100,104,'Predicted dual-Fv complexes with B7-H3',76,bold=True)
for x,c,title in [(2110,'#DC2636','B7-H3'),(2460,'#085BC0','Arm A'),(2810,'#008640','Arm B')]:
    draw.ellipse((x,84,x+40,124),c)
    label(x+58,104,title,44,bold=True)
for y in (204,1122,2040):
    draw.line((100,y,3100,y),'#CCD8E0',3)
draw.line((1600,240,1600,2004),'#CCD8E0',3)
for i,r in enumerate(rows):
    x=850+1500*(i%2)
    y=204+918*(i//2)
    a,b=r['Arm_A'],r['Arm_B']
    label(x,y+76,f'{a}  +  {b}',56,bold=True,anchor='mm')
    model=Image.open(out/f'07_15_{a}_{b}.png')
    assert model.size==(2040,1500)
    model=model.crop(model.getbbox())
    model.thumbnail((1380,640),Image.Resampling.LANCZOS)
    img.paste(model,(x-model.width//2,y+464-model.height//2),model)
    label(x,y+850,f"Both patches hit in {r['Dual_hits']}/4 samples    •    Global ipTM {r['Global_ipTM']}",40,'#375367',anchor='mm')
label(1600,2107,'AlphaFold 3   •   Independent orientations and scales   •   Low-confidence poses   •   Binding unverified',42,'#375367',anchor='mm')
img.save(out/'07_15_comparison.png')
img.resize((1200,818),Image.Resampling.LANCZOS).save(out/'07_15_preview.jpg',quality=94)
