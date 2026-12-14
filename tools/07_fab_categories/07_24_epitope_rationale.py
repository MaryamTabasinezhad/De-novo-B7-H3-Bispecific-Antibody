"""Editable seminar slides. Uses Pandoc's Office package and 07_23 embedded ribbons.
Shape coordinates follow the project overview (results/pic_fig/00_05_build_project_overview.py).
"""
from pathlib import Path
import base64, csv, io, re, subprocess, zipfile, posixpath
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape as esc
from PIL import ImageFont

out=Path('results/07_24_epitope_rationale')
work=Path('work/07_24_epitope_rationale')
stem='07_24_epitope_rationale'
src=zipfile.ZipFile('results/07_23_cartoon/07_23_cartoon_editable.pptx')
pics=[src.read('ppt/media/'+n+'.png') for n in ['ref','sites']]
with open('metadata/epitope_pair_geometry.csv') as f:
    geom=[(float(r['centroid_x_A']),float(r['centroid_y_A'])) for r in csv.DictReader(f) if r['arm']=='PAIR']
assert len(geom)==2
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
def pic(i,x,y,h):
    w=.6*h
    parts.append(f'<p:pic>{nv("Pic",["Reference contacts","Proposed patches"][i])}<p:blipFill><a:blip r:embed="rId{i+2}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr>{xy(x,y,w,h)}{geomxml("rect")}</p:spPr></p:pic>')
    svg.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="data:image/png;base64,{base64.b64encode(pics[i]).decode()}"/>')
def table(x,y,widths,heights,rows,sz=21,colors=None):
    assert len(rows)==len(heights)
    grid=''.join(f'<a:gridCol w="{u(w)}"/>' for w in widths)
    data='';Y=y
    for i,(row,h) in enumerate(zip(rows,heights)):
        assert len(row)==len(widths)
        cells='';X=x
        for j,(s,w) in enumerate(zip(row,widths)):
            bg=navy if not i else (pale if i%2 else 'F9FBFC')
            c=white if not i else (colors[i-1] if colors and not j else navy)
            svg.append(f'<rect x="{X}" y="{Y}" width="{w}" height="{h}" fill="#{bg}" stroke="white"/>')
            tx=label(X+16,Y+h/2,w-32,s,19 if not i else sz,c,not i or not j,cell=True)
            sides=''.join(f'<a:ln{k} w="9525">{fill(white)}</a:ln{k}>' for k in ['L','R','T','B'])
            cells+=f'<a:tc>{tx}<a:tcPr marL="{u(16)}" marR="{u(16)}" marT="0" marB="0" anchor="ctr">{sides}{fill(bg)}</a:tcPr></a:tc>'
            X+=w
        data+=f'<a:tr h="{u(h)}">{cells}</a:tr>';Y+=h
    parts.append(f'<p:graphicFrame>{nv("GraphicFrame","Comparison table")}{xy(x,y,sum(widths),sum(heights)).replace("a:xfrm","p:xfrm")}<a:graphic><a:graphicData uri="{A}/table"><a:tbl><a:tblPr/><a:tblGrid>{grid}</a:tblGrid>{data}</a:tbl></a:graphicData></a:graphic></p:graphicFrame>')
def start(section,title,subtitle):
    global svg,parts
    parts=[];svg=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1280" height="720">']
    box(0,0,1280,720,white)
    box(47,29,7,20,green)
    label(67,39,1010,'B7-H3    /    BIPARATOPIC ANTIBODY     •     '+section,16,green,True)
    label(1090,39,142,f'{len(slides)+1:02}   /   06',16,gray,True,'r')
    label(46,92,1190,title,39,navy,True)
    label(48,144,1190,subtitle,21,gray)
    line(48,175,1232,175)
def finish(take,source):
    box(48,600,1184,62,navy)
    label(68,631,1144,take,21,white,True)
    label(48,690,1184,source,15,gray)
    previews.append(''.join(svg)+'</svg>')
    slides.append(''.join(parts))
def dot(x,y,c,r=9):box(x-r,y-r,2*r,2*r,c,'ellipse')

start('SELECTION RATIONALE','Why we chose two sites on the same B7-H3 molecule',
      'The design pairs an experimentally mapped region with a second exposed surface on a different domain.')
label(63,211,385,'Human 4Ig B7-H3',22,navy,True,'ctr')
line(258,250,258,544,gray,5)
for i,(name,limits,c,bg) in enumerate([('IgV1','29–139',blue,'E1F0FF'),('IgC1','145–238',green,'DDF5EC'),('IgV2','243–357',gray,pale),('IgC2','363–456',gray,pale)]):
    y=267+i*73
    box(152,y-27,212,54,bg)
    label(168,y,79,name,23,c,True)
    label(245,y,104,limits,18,c,False,'r')
    if i<2:
        dot(365,y,c,10);line(375,y,429,y,c,3);label(440,y,95,['Arm A','Arm B'][i],21,c,True)
box(62,531,396,8,'AAC1D1');box(62,544,396,8,'AAC1D1')
label(55,574,410,'Cell membrane',18,gray,False,'ctr')
line(554,210,554,566)
for y,c,head,body in [(236,blue,'Arm A   /   IgV1 FG loop','8H9 mapping supports this region. The exposure|screen identified R127 and F129 on the domain|farthest from the cell membrane.'),(423,green,'Arm B   /   IgC1 and the adjoining linker','The structure screen found a broad exposed patch|near the edge of the 20G5 footprint. Its proposed|binding role still needs experimental confirmation.')]:
    label(597,y,633,head,27,c,True);label(597,y+82,635,body,23)
finish('The design goal is simultaneous engagement by both Fab arms of one IgG on one native B7-H3 molecule.',
       'Schematic domain order, not to scale. Numbers follow human CD276, UniProt Q5ZPR3.   •   Project decision STEP2-001')
start('EVIDENCE','The two choices rest on different kinds of evidence',
      'Arm A draws on experimental mapping. The project identified Arm B by examining exposed surfaces in two structures.')
table(48,199,[238,458,488],[58,69,88,91,73],[
['Criterion','Arm A   /   IgV1','Arm B   /   IgC1 and linker'],
['Selected residues','I126   R127   D128   F129','Q228   Q229   H232   S234|T236   T238   Q240   R241'],
['Why this region?','The 8H9 study implicated the FG loop.|The project found R127 and F129|exposed in the structural model.','The patch appeared exposed in both the|predicted unbound structure and the|20G5-bound structure.'],
['Structural context','The FG loop lies on the outermost|domain, away from the membrane.','Six residues lie in IgC1. Q240 and R241|extend into the linker toward IgV2.'],
['Evidence limit','Mapping 8H9 does not establish the|contacts of a new Fab.','The exact eight-residue footprint remains|a computational hypothesis.']],20)
finish('These residues define proposed target regions. A bound antibody could contact additional residues.',
       'Sources   •   8H9 mapping (PMID 26487718)   /   reports/02_01_epitope_evidence.md   /   config/epitopes.yaml')
start('STRUCTURAL CONTEXT','Reference contacts and selected patches overlap at the edges',
      'The same human B7-H3 model is shown twice. Colored segments mark antigen residues, not the antibodies themselves.')
for i,x in enumerate([61,385]):
    label(x,207,262,['Observed contacts','Proposed patches'][i],21,navy,True,'ctr')
    pic(i,x+24,228,351)
for i,(y,a,b) in enumerate([(298,194,473),(389,143,403)]):
    c=[violet,orange][i];cc=[blue,green][i]
    line(a+15,[274,362][i],227,y-12,c,2);label(234,y-12,110,['T3CL11','20G5'][i],18,c,True)
    line([541,464][i],[257,418][i],585,y-12,cc,2);label(594,y-12,90,['Arm A','Arm B'][i],18,cc,True)
line(702,202,702,565)
for y,c,h,body in [(221,blue,'IgV1   /   F129','The T3CL11 nanobody contacts 16 residues|in the mapped structure. Only F129 overlaps|the four residues selected for Arm A.'),(404,green,'IgC1   /   Q228','The 20G5 Fab contacts 14 residues in the|mapped structure. Only Q228 overlaps the|eight residues selected for Arm B.')]:
    label(741,y,480,h,26,c,True);label(741,y+84,490,body,21)
finish('One shared residue in each comparison does not establish competition or an identical binding mode.',
       'Contacts within 4.5 Å   •   PDB 9LME (T3CL11) and 9LY5 (20G5) projected onto AFDB Q5ZPR3 v6   /   Project figures 07_22 and 07_23')
start('ALTERNATIVES','Why keep the other sites as references?',
      'The team chose a preliminary pair for study. The record contains no head-to-head ranking of every possible site pair.')
table(48,202,[252,452,480],[55,102,103,111],[
['Alternative','What the evidence showed','Why it stayed outside this pair'],
['Full T3CL11 site|IgV1','A nanobody binds this region in a|partial antigen structure (9LME).','The nanobody geometry may not carry|over to a Fab. The team used the|8H9-supported FG loop for Arm A.'],
['Full 20G5 site|IgC region','20G5 supplies experimental Fab|contacts. Two Fab copies in 9LY6|represent the same specificity.','For Arm B, the team chose an exposed|patch extending toward the linker.|20G5 provided a structural comparison.'],
['IgV2 or IgC2|Second domain pair','These domains repeat the V–C pattern|closer to the membrane. Related sites|could also contribute to recognition.','The team did not establish that these|domains perform worse. Binding to a|specific repeat remains unresolved.']],20,[violet,orange,gray])
finish('The choice narrows the question to one pair. It does not rule out other accessible epitopes.',
       'Sources   •   02_01 epitope evidence   /   metadata/binder_epitope_evidence.csv   /   07_22 contact comparison')
start('GEOMETRY','The two patch centers are about 6.2 nm apart',
      'The center distance describes the overall spacing. The closest heavy atoms measure the narrowest gap between patches.')
# Scale the one-dimensional explanatory diagram to the rounded unbound values.
label(48,211,550,'Two ways to measure separation',23,navy,True)
line(626,198,626,559)
for x,c,bg,arm in [(147,blue,'DFEFFF','A'),(517,green,'DAF3E9','B')]:
    box(x-84,331-84,168,168,bg,'ellipse')
    dot(x,331,c,8);label(x-38,291,76,arm,24,c,True,'ctr')
    line(x,342,x,440,c,2)
for x1,x2,y,c in [(231,433,331,gray),(147,517,441,navy)]:
    line(x1,y,x2,y,c,3)
    for x,sign in [(x1,1),(x2,-1)]:
        for d in (-7,7):line(x,y,x+sign*11,y+d,c,2)
label(233,306,198,'33.5 Å',22,gray,True,'ctr')
label(95,474,475,'61.6 Å between centers',23,navy,True,'ctr')
label(50,542,557,'Illustration of the unbound model. Patch shapes are schematic.',17,gray,False,'ctr')
label(657,211,563,'Measurements on human B7-H3',23,navy,True)
table(654,248,[240,159,179],[68,85,85],[
['Structure','Center to|center','Nearest|heavy atoms'],
['AlphaFold DB v6|Unbound model',f'{geom[0][0]:.1f} Å',f'{geom[0][1]:.1f} Å'],
['PDB 9LY6|20G5-bound',f'{geom[1][0]:.1f} Å',f'{geom[1][1]:.1f} Å']],20)
label(655,535,571,'Each center is the centroid of all heavy atoms|in the selected residues. 10 Å equals 1 nm.',19,gray)
finish('The two structures give similar distances. Neither measurement tells us whether both Fabs can bind together.',
       'Source   •   metadata/epitope_pair_geometry.csv   /   02_02 same-antigen geometry check   •   9LY6 is a reference complex.')
start('CONCLUSION','What can we conclude about simultaneous binding?',
      'Two separate surface patches satisfy one requirement for a biparatopic antibody. The intact antibody still has to reach both.')
for j,(title,c,bg,items) in enumerate([
('Supported by this review',blue,'E7F1FA',[
('Site identity','The proposed patches occupy different|parts of the same four-domain protein.'),
('Exposure','The models show exposed residues in|both regions.'),
('Geometry','The two structural contexts give similar|patch separations.')]),
('Still unresolved',green,'E4F5EF',[
('Fab and hinge geometry','Can both Fabs approach together without|clashing or straining the hinge?'),
('Native cell surface','Do glycans, nearby domains or the membrane|limit access to either site?'),
('Binding on one molecule','Can the intact IgG engage both sites on one|native antigen rather than bridge two copies?')])]):
    x=48+j*606
    box(x,201,578,55,bg);label(x+19,229,540,title,24,c,True)
    for i,(h,s) in enumerate(items):
        y=286+105*i
        dot(x+16,y,c,6);label(x+37,y,530,h,21,c,True)
        label(x+37,y+41,532,s,20)
finish('The evidence supports studying this pair. Simultaneous binding on one native antigen remains a hypothesis.',
       'Project records   •   00_05 decision log, STEP2-001   /   02_02 geometry check   /   07_23 B7-H3 cartoon')
# Build a standard widescreen Office package with two embedded ribbon pictures.
template='\n\n---\n\n'.join(['![](results/07_23_cartoon/07_23_cartoon.png)']*len(slides))
# Pandoc only needs a picture placeholder. The final illustrations come from the tracked 07_23 PowerPoint.
z=zipfile.ZipFile(io.BytesIO(subprocess.check_output(['pandoc','-t','pptx','-o','-'],input=template.encode())))
files={k:z.read(k) for k in z.namelist() if not k.startswith('ppt/media/')}
files['ppt/media/ref.png'],files['ppt/media/sites.png']=pics
files['ppt/presentation.xml']=files['ppt/presentation.xml'].replace(b'cx="9144000" cy="5143500"',b'cx="12192000" cy="6858000"')
files['ppt/viewProps.xml']=re.sub(b'<a:s([xy]) d="100" n="161"',rb'<a:s\1 d="100" n="75"',files['ppt/viewProps.xml'])
pages=[]
for i,slide in enumerate(slides,1):
    k=f'ppt/slides/slide{i}.xml'
    files[k]=re.sub('<p:pic>.*?</p:pic>',lambda _:slide,files[k].decode(),flags=re.S).encode()
    k=f'ppt/slides/_rels/slide{i}.xml.rels'
    rel=files[k].decode().replace('slideLayout2.xml','slideLayout7.xml')
    rel=re.sub('<Relationship Id="rId2"[^>]+/>','',rel)
    if i==3:
        for j,key in enumerate(['ref','sites'],2):
            rel=rel.replace('</Relationships>',f'<Relationship Id="rId{j}" Type="{R}/image" Target="../media/{key}.png"/></Relationships>')
    files[k]=rel.encode()
    page=work/f'07_24_{i}.pdf'
    subprocess.run(['rsvg-convert','-f','pdf','-o',str(page)],input=previews[i-1].encode(),check=True)
    pages.append(str(page))
files['docProps/thumbnail.png']=subprocess.check_output(['rsvg-convert','-w','640','-a'],input=previews[0].encode())
files['_rels/.rels']=files['_rels/.rels'].replace(b'</Relationships>',b'<Relationship Id="rId5" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail" Target="docProps/thumbnail.png"/></Relationships>')
with zipfile.ZipFile(out/(stem+'.pptx'),'w',zipfile.ZIP_DEFLATED) as deck:
    for k,v in files.items():
        if k.endswith(('.xml','.rels')): ET.fromstring(v)
        if k.endswith('.rels'):
            for rel in ET.fromstring(v):
                assert posixpath.normpath(posixpath.join(posixpath.dirname(posixpath.dirname(k)),rel.get('Target'))) in files
        deck.writestr(k,v)
subprocess.run(['pdfunite',*pages,str(out/(stem+'.pdf'))],check=True)
