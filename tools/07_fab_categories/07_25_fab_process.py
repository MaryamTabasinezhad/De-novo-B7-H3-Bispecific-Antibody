"""Render the Fab slide and its reduced-label PNG export."""
import io,subprocess,zipfile,csv,copy,sys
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
with (out/'07_25_mass.csv').open() as f:
    values={r['Component']:(int(r['Amino_acids']),float(r['Estimated_kDa'])) for r in csv.DictReader(f)}
def size_text(key):
    n,m=values[key]
    return f'{n:,} aa · {m:.1f} kDa'
# Keep the labels and size estimates editable in the slide.
for shape in list(s)[30:]:s.remove(shape)
def position(i,x,y,w,h):
    xf=s[i].find('.//{*}xfrm')
    xf[0].attrib.update(x=str(round(x*9525)),y=str(round(y*9525)))
    xf[1].attrib.update(cx=str(round(w*9525)),cy=str(round(h*9525)))
position(21,844,207,342,276)
content[24]='Added hinge + Fc'
content[22]='Proposed biparatopic IgG'
content[28]='Independent Fab models · Schematic hinge and Fc'
cols=[855,1015,1175]
for i,x in enumerate(cols,23):
    position(i,x,490,165,24)
def extra(template,label,x,y,pt,color,bold=True):
    i=len(s)
    el=copy.deepcopy(s[template])
    el.find('.//{*}cNvPr').set('id',str(100+i))
    props=el.find('.//{*}rPr')
    props.attrib.update(sz=str(pt*100),b=str(int(bold)))
    props.find('.//{*}srgbClr').set('val',color)
    s.append(el)
    content[i]=label
    position(i,x,y,200,pt*1.65)
for name,x in zip(['Fab A','Added hinge and Fc','Fab B'],cols):
    extra(23,size_text(name),x,518,12,'3D586E')
extra(22,'Both Fabs   '+size_text('Both Fabs'),1015,548,14,'3D586E')
extra(22,'Whole IgG1   ≈ '+size_text('Proposed IgG1'),1015,577,16,'102D42')
extra(23,'Assumes human IgG1 · Excludes glycans',1015,609,13,'3D586E',False)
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
preview=canvas.copy()
preview_draw=ImageDraw.Draw(preview)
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
    if i in (22,23,24,25):x={22:1015,23:855,24:1015,25:1175}[i]-width/2
    if i>=30:x-=width/2
    if i==29:x=1225-width
    if i==28:x=1225-width
    if i in (7,12,17):x=82-width/2
    if i in (8,9,10,13,14,15,18,19,20):assert x+width<816,(i,x+width)
    if i==27:footer_end=x+width
    if i==28:assert x>footer_end+20,(x,footer_end)
    setpos(i,x,min(width+15,1275-x))
    pos=(round(x*scale),round((y+h/2)*scale))
    preview_draw.text(pos,tx.text,font=font,fill=color,anchor='lm')
    if i not in (2,28):
        label=tx.text.split('•')[0].rstrip() if i==29 else tx.text
        draw.text(pos,label,font=font,fill=color,anchor='lm')
canvas.save(out/'fab_process.png',optimize=True)
if '--png-only' in sys.argv:
    sys.exit(0)
files[slide]=ET.tostring(xml,encoding='utf-8',xml_declaration=True)
files['docProps/core.xml']=files['docProps/core.xml'].replace(b'05_05 TfR1 scFv process',b'07_25 B7-H3 Fab process')
files['docProps/thumbnail.png']=png(preview.resize((320,180),Image.Resampling.LANCZOS))
with zipfile.ZipFile(out/'fab_process.pptx','w',zipfile.ZIP_DEFLATED) as f:
    for k,v in files.items():f.writestr(k,v)
