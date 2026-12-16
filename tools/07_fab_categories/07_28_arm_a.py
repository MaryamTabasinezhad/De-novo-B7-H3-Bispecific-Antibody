# Arm A slide. Native drawing and export adapted from 07_27 at 7d78db9.
from pathlib import Path
import base64,csv,io,re,subprocess,zipfile,posixpath
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape as esc
from PIL import ImageFont
from math import cos,sin,pi

out=Path('reports/pitchdeck')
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
assert len(data)==60 and sum(int(r['Models']) for r in data)==240
parts=[]
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720">']
box(0,0,1280,720,white)
import json
cfg=json.loads(Path('config/filters.yaml').read_text())['arm_a_local_confidence']
fv=cfg['min_fv_plddt'];contact=cfg['min_contact_plddt']
data.sort(key=lambda r:(float(r['Fv_pLDDT']),r['Candidate']))
assert len({r['Candidate'] for r in data})==60
label(56,42,800,'B7-H3     /     ARM A     /     STRUCTURAL SCREENING',16,gray,True)
label(850,42,374,'ALPHAFOLD 3',16,gray,True,'r')
label(54,102,1180,'Local fold confidence across all 60 Arm A antibodies',40,navy,True)
label(56,157,1170,f'Each dot represents one antibody. All 60 met the exploratory Fv pLDDT cutoff of {fv}.',22,gray)
def y(score):return 556-(score-84)*44
box(110,204,1104,y(fv)-204,'D4F1DF')
for v in range(84,93):
    label(53,y(v),42,str(v),17,gray,False,'r')
    if v!=fv:line(110,y(v),1214,y(v),'D1E1E6',1)
for x in range(110,1214,16):line(x,y(fv),x+9,y(fv),teal,1.7)
label(110,186,470,'Mean Fv pLDDT',17,navy,True)
coords=[]; count=0
for j,r in enumerate(data,1):
    x=131+(j-1)*18
    a,b=float(r['Fv_pLDDT']),float(r['Contact_pLDDT'])
    ok=a>=fv and b>=contact
    count+=int(ok)
    t=f"{j:02d}  {r['Candidate']}  Fv {a:.2f}  Contact {b:.2f}"
    coords.append(t)
    dot(x,y(a),6.5,green if ok else '858585')
    parts[-1]=parts[-1].replace('name="ellipse"',f'name="{t}"')
    if j==1 or j%5==0:mid(x-22,577,44,str(j),16,gray)
assert count==34 and float(data[0]['Fv_pLDDT'])>=fv
label(139,245,520,f'{count} of 60 met both cutoffs',26,green,True)
label(139,282,550,f'Fv pLDDT ≥ {fv} and contact pLDDT ≥ {contact}',19,gray)
mid(100,610,1120,'Antibodies ordered by increasing Fv pLDDT',19,navy)
dot(405,651,6.5,green)
label(422,651,250,'Both cutoffs (34)',18,navy,True)
dot(672,651,6.5,'858585')
label(689,651,280,'Fv cutoff only (26)',18,navy,True)
mid(30,692,1220,'07_10   •   Scores describe the selected model for each antibody. Local confidence does not establish binding.',16,gray)
slides.append(''.join(parts));previews.append(''.join(svg)+'</svg>')
notes.append('Arm A. Selected models from 07_10_arm_A.csv. Exploratory thresholds from 07_29. Positions from left to right.\n\n'+'\n\n'.join(coords))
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
