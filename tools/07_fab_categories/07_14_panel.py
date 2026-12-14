"""Assemble the three rendered projections into a seminar panel."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from matplotlib import get_data_path

out=Path('results/07_14_fv_views')
img=Image.new('RGB',(2880,1620),'white')
draw=ImageDraw.Draw(img)
def label(x,y,text,size,color='#142F44',bold=False,anchor='lm'):
    f='DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
    font=ImageFont.truetype(str(Path(get_data_path())/'fonts/ttf'/f),size)
    draw.text((x,y),text,font=font,fill=color,anchor=anchor)
label(110,105,'B7-H3    /    HUMAN 4Ig ECTODOMAIN     •     ALPHAFOLD 3',36,'#4C697D',True)
label(104,235,'Predicted Fv complexes with B7-H3',86,bold=True)
for x,color,name in [(115,'#8CA5AF','B7-H3'),(445,'#085BC0','Arm A'),(770,'#D64018','Arm B')]:
    draw.ellipse((x,337,x+38,375),color)
    label(x+58,356,name,40,bold=True)
label(1120,356,'Darker shades indicate heavy chains. Lighter shades indicate light chains.',39,'#476378')
for i,(name,title,hit,score) in enumerate([
    ('A232','Arm A   /   A232','Patch hit in 2 of 4 samples','Global ipTM  0.28'),
    ('B282','Arm B   /   B282','Patch hit in 3 of 4 samples','Global ipTM  0.28'),
    ('A205_B251','Dual Fv   /   A205 + B251','Both patches hit in 1 of 4 samples','Global ipTM  0.18')]):
    x=520+920*i
    im=Image.open(out/f'07_14_{name}.png')
    assert im.size==(2040,1500)
    im.thumbnail((900,690),Image.Resampling.LANCZOS)
    img.paste(im,(x-im.width//2,803-im.height//2),im)
    label(x,1208,title,48,bold=True,anchor='mm')
    label(x,1295,hit,39,anchor='mm')
    label(x,1366,score,38,'#476378',anchor='mm')
draw.line((110,1450,2770,1450),'#C6D6DE',3)
label(110,1527,'Low-confidence poses   •   Independent views and scales   •   Variable domains only   •   Binding remains unverified',39,'#476378')
img.save(out/'07_14_comparison.png')
img.resize((1104,621)).save(out/'07_14_preview.jpg',quality=94)
