"""Use the user's TfR1 slide layout and render the same text and image into PNG."""
import io,subprocess,zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image,ImageFont,ImageDraw
out=Path('results/07_25_fab_process')
work=Path('work/07_25_fab_process')
src=Path('tfr1_mab/results/seminar/scfv_process.pptx')
if not src.exists():src=out/'fab_process.pptx'
with zipfile.ZipFile(src) as f:files={k:f.read(k) for k in f.namelist()}
for k,v in [('a','drawingml/2006/main'),('p','presentationml/2006/main'),('r','officeDocument/2006/relationships')]:
    ET.register_namespace(k,'http://schemas.openxmlformats.org/'+v)
slide='ppt/slides/slide1.xml'
xml=ET.fromstring(files[slide]);s=xml.find('.//{*}spTree')
fonts=[subprocess.check_output(['fc-match','-f','%{file}',i]).decode() for i in ['Arial','Arial:bold']]
def png(im):
    f=io.BytesIO();im.save(f,'PNG',optimize=True);return f.getvalue()
art=Image.new('RGBA',(1338,1080))
d=ImageDraw.Draw(art)
gold='#A76520'
for side in [-1,1]:
    x=669+side*40
    d.line([(669+side*41,521),(x,607),(669+side*70,651)],gold,14,joint='curve')
    for j in range(2):
        cx=669+side*(83 if j==0 else 68);y=636+202*j
        d.rounded_rectangle((cx-60,y,cx+60,y+185),radius=48,fill='#FBEDDA',outline=gold,width=7)
        d.text((cx,y+88),f'CH{j+2}',font=ImageFont.truetype(fonts[1],42),fill=gold,anchor='mm')
for y in (574,601):d.line((627,y,711,y),gold,8)
for arm,x in [('A',25),('B',658)]:
    im=Image.open(work/f'{arm}.png').convert('RGBA').resize((630,630),Image.Resampling.LANCZOS)
    art.alpha_composite(im,(x,0))
files['ppt/media/image1.png']=png(art)
s[21].find('.//{*}cNvPr').set('name','Independent Fab ribbons and proposed hinge and Fc')
content={2:'07_25  /  COMPUTATIONAL STUDY',3:'Designing a biparatopic antibody against B7-H3',
8:'RFdiffusion generated 600 Fv backbones',9:'300 per arm on two distinct B7-H3 surfaces',10:'Arm A targeted the IgV1 FG loop. Arm B targeted IgC1.',
13:'ProteinMPNN yielded 2,364 VH/VL pairs',14:'1,176 pairs for Arm A and 1,188 for Arm B',15:'RoseTTAFold2 screening retained 40 A and 29 B parents.',
18:'AlphaFold 3 tested 282 arm combinations',19:'Two Fvs on one B7-H3 molecule, four samples per pair',20:'2 of 1,128 hit both sites. Neither passed structural review.',
22:'Proposed biparatopic IgG',23:'Fab A',24:'Hinge + Fc',25:'Fab B',
27:'PDB 9LY5  /  20G5 Fab provided CH1 and CL',28:'Fabs modeled separately · Hinge and Fc schematic',
29:'PDB 9LY6  /  B7-H3–20G5     •     PDB 9LME  /  B7-H3–T3CL11'}
canvas=Image.new('RGB',(3200,1800),'white')
draw=ImageDraw.Draw(canvas)
scale=2.5
def geom(i):
    xf=s[i].find('.//{*}xfrm')
    return [int(v)/9525 for child in xf for v in child.attrib.values()]
def setpos(i,x,w):
    xf=s[i].find('.//{*}xfrm')
    xf[0].set('x',str(round(x*9525)));xf[1].set('cx',str(round(w*9525)))
for i in [4,5,6,11,16,26]:
    x,y,w,h=geom(i)
    c='#'+s[i].find('.//{*}solidFill/{*}srgbClr').get('val')
    method=draw.ellipse if i in (6,11,16) else draw.rectangle
    method(tuple(round(v*scale) for v in (x,y,x+w,y+h)),fill=c)
x,y,w,h=geom(21)
photo=art.resize((round(w*scale),round(h*scale)),Image.Resampling.LANCZOS)
canvas.paste(photo,(round(x*scale),round(y*scale)),photo)
for i in (7,12,17,*content):
    el=s[i]
    tx=el.find('.//{*}t')
    if i in content:tx.text=content[i]
    el.find('.//{*}cNvPr').set('name',tx.text)
    props=el.find('.//{*}rPr')
    x,y,w,h=geom(i)
    font=ImageFont.truetype(fonts[int(props.get('b','0'))],round(float(props.get('sz'))/75*scale))
    color='#'+props.find('.//{*}srgbClr').get('val')
    width=font.getlength(tx.text)/scale
    if i in (22,23,24,25):x={22:1015,23:895,24:1015,25:1135}[i]-width/2
    if i==29:x=1225-width
    if i==28:x=1225-width
    if i in (7,12,17):x=82-width/2
    if i in (8,9,10,13,14,15,18,19,20):assert x+width<816,(i,x+width)
    if i==27:footer_end=x+width
    if i==28:assert x>footer_end+20,(x,footer_end)
    setpos(i,x,min(width+15,1275-x))
    draw.text((round(x*scale),round((y+h/2)*scale)),tx.text,font=font,fill=color,anchor='lm')
canvas.save(out/'fab_process.png',optimize=True)
files[slide]=ET.tostring(xml,encoding='utf-8',xml_declaration=True)
files['docProps/core.xml']=files['docProps/core.xml'].replace(b'05_05 TfR1 scFv process',b'07_25 B7-H3 Fab process')
files['docProps/thumbnail.png']=png(canvas.resize((320,180),Image.Resampling.LANCZOS))
with zipfile.ZipFile(out/'fab_process.pptx','w',zipfile.ZIP_DEFLATED) as f:
    for k,v in files.items():f.writestr(k,v)
