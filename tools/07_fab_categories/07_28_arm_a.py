# Arm A slide. Native drawing and export adapted from 07_27 at 7d78db9.
from pathlib import Path
import base64,csv,io,re,subprocess,zipfile,posixpath
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape as esc
from PIL import ImageFont
from math import cos,sin,pi

out=Path('../bindlix_website/pitchdeck')
work=Path('work/07_28_arm_a')
stem='arma_plddt'
def read(path):
    with open(path) as f:return list(csv.DictReader(f))
navy='102C44'; blue='045ABF'; green='00764F'; gray='435E73'; edge='D6E3EB'
violet='7641A4'; orange='AC500F'; white='FFFFFF'; pale='EFF5F9'
A='http://schemas.openxmlformats.org/drawingml/2006/main'
P='http://schemas.openxmlformats.org/presentationml/2006/main'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
fonts=[subprocess.check_output(['fc-match','-f','%{file}',s]).decode() for s in ['Arial','Arial:bold']]
slides=[]; previews=[]
def u(n):return round(n*9525)
def xy(x,y,w,h,flip=''):
    return f'<a:xfrm{flip}><a:off x="{u(x)}" y="{u(y)}"/><a:ext cx="{u(w)}" cy="{u(h)}"/></a:xfrm>'
def fill(c):return f'<a:solidFill><a:srgbClr val="{c}"/></a:solidFill>'
def geomxml(k):return f'<a:prstGeom prst="{k}"><a:avLst/></a:prstGeom>'
def nv(k,label):
    return f'<p:nv{k}Pr><p:cNvPr id="{len(parts)+2}" name="{esc(label)}"/><p:cNv{k}Pr/><p:nvPr/></p:nv{k}Pr>'
def box(x,y,w,h,c,k='rect'):
    parts.append(f'<p:sp>{nv("Sp",k)}<p:spPr>{xy(x,y,w,h)}{geomxml(k)}{fill(c)}<a:ln><a:noFill/></a:ln></p:spPr></p:sp>')
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w/2 if k=="ellipse" else 0}" fill="#{c}"/>')
def line(x,y,X,Y,c=edge,lw=2):
    flip=' flipV="1"' if (X-x)*(Y-y)<0 else ''
    parts.append(f'<p:cxnSp>{nv("CxnSp","Guide")}<p:spPr>{xy(min(x,X),min(y,Y),abs(X-x),abs(Y-y),flip)}{geomxml("line")}<a:ln w="{u(lw)}">{fill(c)}</a:ln></p:spPr></p:cxnSp>')
    svg.append(f'<path d="M{x} {y}L{X} {Y}" stroke="#{c}" stroke-width="{lw}"/>')
def label(x,y,w,s,sz=23,c=navy,b=False,align='l',cell=False):
    lines=s.split('|')
    f=ImageFont.truetype(fonts[int(b)],sz)
    widest=max(f.getlength(t) for t in lines)
    if widest>w-2:print('wide',len(slides)+1,round(widest),w,s)
    alignx={'l':0,'ctr':.5,'r':1}[align]
    anchor={'l':'start','ctr':'middle','r':'end'}[align]
    para=''
    for i,t in enumerate(lines):
        style=f'font-family="Liberation Sans" font-size="{sz}" font-weight="{700 if b else 400}" text-anchor="{anchor}"'
        svg.append(f'<text x="{x+w*alignx}" y="{y+sz*(.34+1.18*(i-(len(lines)-1)/2))}" {style} fill="#{c}">{esc(t)}</text>')
        para+=f'<a:p><a:pPr algn="{align}"><a:lnSpc><a:spcPts val="{round(sz*75*1.18)}"/></a:lnSpc><a:spcBef><a:spcPts val="0"/></a:spcBef><a:spcAft><a:spcPts val="0"/></a:spcAft><a:buNone/></a:pPr><a:r><a:rPr lang="en-US" sz="{sz*75}" b="{int(b)}">{fill(c)}<a:latin typeface="Arial"/></a:rPr><a:t>{esc(t)}</a:t></a:r></a:p>'
    body='<a:bodyPr lIns="0" rIns="0" tIns="0" bIns="0" anchor="ctr" wrap="none"><a:noAutofit/></a:bodyPr><a:lstStyle/>'+para
    if cell:return '<a:txBody>'+body+'</a:txBody>'
    h=sz*(len(lines)*1.18+.21)
    parts.append(f'<p:sp>{nv("Sp",lines[0])}<p:spPr>{xy(x,y-h/2,w,h)}{geomxml("rect")}<a:noFill/><a:ln><a:noFill/></a:ln></p:spPr><p:txBody>{body}</p:txBody></p:sp>')
teal='00796D'; sky='DEEFFB'; mint='DDF4EC'; gold='A14A18'; peach='FCE9D9'; notes=[]
def dot(x,y,r,c):box(x-r,y-r,2*r,2*r,c,'ellipse')
def arrow(x,y,end,c=gray):
    line(x,y,end,y,c,3)
def mid(x,y,w,t,size=22,c=navy,b=False):label(x,y,w,t,size,c,b,'ctr')
data=[r for r in read('results/07_10_arm_selection/07_10_arm_A.csv') if r['Review_order']]
rows=[r for r in data if int(r['Clean_hits'])]
assert len(data)==60 and sum(int(r['Models']) for r in data)==240
assert sum(int(r['Hits'])>0 for r in data)==11 and len(rows)==5
assert [r['Candidate'] for r in rows if int(r['Hit_seeds'])==2]==['A232']
parts=[]
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720">']
box(0,0,1280,720,white)
label(56,42,730,'B7-H3     /     ARM A     /     STRUCTURAL SCREENING',16,gray,True)
label(800,42,424,'ALPHAFOLD 3     •     240 PREDICTIONS',16,gray,True,'r')
label(54,100,1180,'A232 alone passed the repeatability screen',40,navy,True)
label(56,151,1184,'Each dot shows the mean Fv Cα pLDDT of one selected model. Four predictions per candidate determine the row.',20,gray)
def group(r):
    if int(r['Hit_seeds'])==2 and int(r['Clean_hits'])>=2:return 0
    if int(r['Clean_hits']):return 1
    return 2 if int(r['Hits']) else 3
def xpos(v):return 342+(v-85)*136
ys=[232,326,409,502]
colors=['007456','0970BB','D27618','658298']
box(48,191,1184,82,'E0F5EB')
for v in range(85,92):
    x=xpos(v)
    line(x,191,x,558,'D4E3EA',1)
    mid(x-30,578,60,str(v),18,gray)
for y in [368,450,558]:line(48,y,1232,y,edge,1)
for x in range(48,1230,14):line(x,273,x+7,273,teal,1.5)
coords=[]
for i,(title,caption) in enumerate([('Passed both criteria','Hits in both seeds, ≥2 clean'),('One clean hit','Below repeatability criteria'),('Site hit with clashes','No clean hits'),('No site hit','Across all four predictions')]):
    subset=sorted([r for r in data if group(r)==i],key=lambda r:float(r['Fv_pLDDT']))
    y=ys[i]; c=colors[i]
    label(56,y-11,235,title,21,navy,True)
    label(56,y+16,244,caption,16,gray)
    mid(272,y,52,str(len(subset)),25,c,True)
    placed=[]
    for r in subset:
        name=r['Candidate']; x=xpos(float(r['Fv_pLDDT']))
        dy=next(k for k in [0,-15,15,-30,30,-45,45] if all((x-a)**2+(k-b)**2>=15**2 for a,b in placed))
        placed.append((x,dy))
        Y=y+dy
        if i==0:
            dot(x,Y,16,'A1DEBE')
            label(x+26,Y,275,'A232    88.00',23,c,True)
        if i==1:
            offset={'A186':-24,'A232 VL T26S':25,'A246':-24,'A275':25}[name]
            mid(x-92,Y+offset,184,name,17,blue,True)
        dot(x,Y,[9,7,7,6][i],c)
        parts[-1]=parts[-1].replace('name="ellipse"',f'name="{name}  Fv pLDDT {r["Fv_pLDDT"]}"')
        coords.append(f"{name}  {r['Fv_pLDDT']}  ({r['Hits']} hits, {r['Clean_hits']} clean, {r['Hit_seeds']} seeds with hits)")
mid(342,612,870,'Mean Fv pLDDT  (0–100)',20,navy,True)
label(55,654,1180,'Site hit = ≥2 of CD276 residues 126–129 within 4.5 Å. Clean = no AF3 clash flag and no Fv–target atom pair below 2 Å.',17,gray)
label(55,686,1180,'07_10   /   60 scored candidates   •   Vertical offsets separate dots. Local fold confidence does not establish binding.',17,gray)
slides.append(''.join(parts));previews.append(''.join(svg)+'</svg>')
notes.append('Arm A. Source 07_10_arm_A.csv at 7d78db9. Criteria from 07_19. A232 has low interface confidence (chain-target ipTM 0.09, contact PAE 28.79 Å). Each group is ordered by Fv pLDDT.\n\n'+'\n\n'.join(coords))
# Package notes and drawings as one native widescreen presentation.
md='\n\n---\n\n'.join('![](results/07_24_epitope_rationale/07_24_B7H3_light.png)\n\n::: notes\n'+note+'\n:::\n' for note in notes)
z=zipfile.ZipFile(io.BytesIO(subprocess.check_output(['pandoc','-t','pptx','-o','-'],input=md.encode())))
files={k:z.read(k) for k in z.namelist() if not k.startswith('ppt/media/')}
files['ppt/presentation.xml']=files['ppt/presentation.xml'].replace(b'cx="9144000" cy="5143500"',b'cx="12192000" cy="6858000"')
files['ppt/viewProps.xml']=re.sub(b'<a:s([xy]) d="100" n="161"',rb'<a:s\1 d="100" n="75"',files['ppt/viewProps.xml'])
files['docProps/app.xml']=b'<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Slides>1</Slides><Notes>1</Notes><HiddenSlides>0</HiddenSlides><PresentationFormat>Widescreen</PresentationFormat></Properties>'
pages=[]
for i,slide in enumerate(slides,1):
    k=f'ppt/slides/slide{i}.xml'
    slide=re.sub('<p:sp>.*?</p:sp>',lambda m:m[0].replace('<p:cNvSpPr/>','<p:cNvSpPr txBox="1"/>') if '<p:txBody>' in m[0] else m[0],slide)
    slide=re.sub('<a:lnSpc>.*?</a:lnSpc>','<a:lnSpc><a:spcPct val="100000"/></a:lnSpc>',slide)
    slide=re.sub('<p:sp>.*?</p:sp>','',slide,count=1)
    files[k]=re.sub('<p:pic>.*?</p:pic>',lambda _:slide,files[k].decode(),flags=re.S).replace('<p:cSld>','<p:cSld><p:bg><p:bgPr>'+fill(white)+'<a:effectLst/></p:bgPr></p:bg>').encode()
    k=f'ppt/slides/_rels/slide{i}.xml.rels'
    rel=files[k].decode().replace('slideLayout2.xml','slideLayout7.xml')
    rel=re.sub('<Relationship [^>]*relationships/image"[^>]+/>','',rel)
    files[k]=rel.encode()
files['docProps/thumbnail.png']=subprocess.check_output(['rsvg-convert','-w','460','-a'],input=previews[0].encode())
files['_rels/.rels']=files['_rels/.rels'].replace(b'</Relationships>',b'<Relationship Id="rId5" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail" Target="docProps/thumbnail.png"/></Relationships>')
with zipfile.ZipFile(out/(stem+'.pptx'),'w',zipfile.ZIP_DEFLATED) as deck:
    for k,v in files.items():
        if k.endswith(('.xml','.rels')): ET.fromstring(v)
        if k.endswith('.rels'):
            for rel in ET.fromstring(v):
                if rel.get('TargetMode')!='External':
                    assert posixpath.normpath(posixpath.join(posixpath.dirname(posixpath.dirname(k)),rel.get('Target'))) in files,rel.attrib
        deck.writestr(k,v)
subprocess.run(['rsvg-convert','-w','3840','-o',str(out/(stem+'.png'))],input=previews[0].encode(),check=True)
