# Arm A investor briefing. Drawing and export routines from 07_26 (1dae472).
from pathlib import Path
import base64,csv,io,re,subprocess,zipfile,posixpath
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape as esc
from PIL import ImageFont
from math import cos,sin,pi

out=Path('results/07_27_arm_a')
work=Path('work/07_27_arm_a')
stem='07_27_arm_a'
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
    for sign in [-1,1]:line(end-12,y+sign*8,end,y,c,3)
def start(section,title='',sub=''):
    global svg,parts
    parts=[];svg=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1280" height="720">']
    box(0,0,1280,720,white)
    box(49,32,26,6,teal)
    label(86,35,1100,section.upper(),16,teal,True)
    label(1130,35,100,f'0{len(slides)+1}   /   08',16,gray,True,'r')
    if title:label(48,95,1190,title,38,navy,True)
    if sub:label(49,153,1188,sub,22,gray)
def end(take,source,note):
    box(48,593,1184,62,'EAF5F3')
    box(48,593,6,62,teal)
    label(72,624,1143,take,22,navy,True)
    label(50,685,1180,source,15,gray)
    previews.append(''.join(svg)+'</svg>')
    slides.append(''.join(parts));notes.append(note)
def mid(x,y,w,t,size=22,c=navy,b=False):label(x,y,w,t,size,c,b,'ctr')
data=[r for r in read('results/07_10_arm_selection/07_10_arm_A.csv') if r['Review_order']]
rows=[r for r in data if int(r['Clean_hits'])]
assert len(data)==60 and sum(int(r['Models']) for r in data)==240
assert sum(int(r['Hits'])>0 for r in data)==11 and len(rows)==5
assert [r['Candidate'] for r in rows if int(r['Hit_seeds'])==2]==['A232']
src='B7-H3   /   ARM A      •      AlphaFold 3 single-arm review, study 07_10      •      Computational predictions only'
start('B7-H3    /    Arm A investor briefing','A232 contacted the intended site across two prediction seeds','We screened 60 antibody candidates against the intact human B7-H3 extracellular domain.')
for i,(n,h,t) in enumerate([('60','Candidates modeled','Four predictions each'),('11','Reached the site','At least one prediction'),('5','Clean site contacts','Passed clash checks'),('1','Repeated clean hits','A232 across both seeds')]):
    x=52+i*296
    label(x,286,275,n,83,teal if i==3 else navy,True)
    line(x,354,x+264,354,teal if i==3 else edge,5)
    label(x,403,288,h,23,navy,True)
    label(x,452,290,t,20,gray)
label(52,537,1170,'The screen included 40 parent variable fragments, 2 redesigned fragments and 18 full Fab designs.',21,gray)
end('A232 gives us a specific candidate to test. Its binding strength and specificity remain unknown.',src,
'We asked whether an antibody could reach a defined site on B7-H3. Across 240 predictions, A232 was the only candidate with a clean hit in each of two random seeds. These are computational repeats. We have no experimental binding result. The count covers the scored single-arm set only.')
start('Arm A    /    A232','One A232 prediction reached all four target residues','The highlighted positions show the intended contact site on human B7-H3 in the selected model.')
for j in range(4):
    x=142+j*147
    if j<3:line(x,327,x+147,327,edge,9)
    dot(x,327,55,teal)
    mid(x-54,327,108,str(126+j),31,white,True)
mid(55,441,630,'4 of 4 intended positions contacted',26,navy,True)
mid(55,488,630,'Contact map schematic   /   Seed 202, sample 1',19,gray)
for j,(h,t) in enumerate([('2 of 4 predictions','One clean hit per seed'),('88.0 out of 100','Local confidence in the variable fragment'),('61.69 Å pose difference','The antibody orientation varied across seeds')]):
    y=241+j*121
    label(730,y,510,h,28,navy,True)
    label(730,y+43,510,t,21,gray)
end('A232 returned to the same region, but its precise binding orientation remains uncertain.',src,
'A hit requires contact with at least two of residues 126 to 129 within 4.5 Å. A clean hit also requires no AF3 clash flag and no variable fragment to antigen atom pair below 2 Å. Only the selected pose is illustrated. Full site coverage applies to that pose. The nearest pose from the other seed differed by 61.69 Å after target alignment.')
def table(head,body,widths):
    for i,row in enumerate([head]+body):
        y=206+i*58
        box(48,y,1184,56,navy if not i else mint if i==1 else pale if i%2 else white)
        x=48
        for w,v in zip(widths,row):
            mid(x,y+28,w,v,18 if not i else 21,white if not i else navy,i<2)
            x+=w
# Keep the contact review order for hits. Order remaining rows by local confidence.
panel=[r for r in data if int(r['Hits'])]+sorted(
    [r for r in data if not int(r['Hits'])],key=lambda r:-float(r['Fv_pLDDT']))
assert len({r['Candidate'] for r in panel})==60
assert all(float(r['Fv_pLDDT'])>=85 for r in panel)
assert sum(float(r['Fv_pLDDT'])>=90 for r in panel)==7
with (out/'07_27_all_60.csv').open('w',newline='') as fp:
    writer=csv.DictWriter(fp,fieldnames=['Site_result',*data[0]],lineterminator='\n')
    writer.writeheader()
    for r in panel:
        category='Clean hit' if int(r['Clean_hits']) else 'Hit with clash' if int(r['Hits']) else 'No hit'
        writer.writerow(dict(Site_result=category,**r))
for page in range(3):
    title=['All 60 candidates scored above 85 for local fold confidence',
           'Arm A candidates 21–40 by local fold confidence',
           'Arm A candidates 41–60 by local fold confidence'][page]
    start('Arm A    /    All 60 candidates    /    Table '+str(page+1)+' of 3',title,
          'Fv and contact columns show local confidence (pLDDT). Hits and clean hits count predictions out of four.')
    for col in range(2):
        left=48+col*602
        offset=page*20+col*10
        for j in range(11):
            y=191+j*35
            if j:
                r=panel[offset+j-1]
                clean=int(r['Clean_hits'])
                hit=int(r['Hits'])
                vals=[r['Candidate'],r['Fv_pLDDT'],r['Contact_pLDDT'],str(hit),str(clean)]
                bg=mint if clean else peach if hit else pale if j%2 else white
            else:
                vals=['Candidate','Fv','Contact','Hits','Clean']
                bg=navy
            box(left,y,582,34,bg)
            x=left
            for k,(width,v) in enumerate(zip([198,90,114,85,95],vals)):
                mid(x,y+17,width,v,18,white if not j else navy,not j or k==0)
                x+=width
    end('Green rows had clean hits. Orange rows reached the site but failed the clash checks.' if not page else
        'These 20 candidates had no qualifying site hit. Local fold confidence alone cannot establish binding.',src,
        'Read down the left column first. The first 11 candidates are in site-contact review order. The remaining 49 are sorted by Fv pLDDT. Seven of 60 scored at least 90, all without a qualifying hit. Contact pLDDT includes contacts outside the intended site. Confidence values describe the selected prediction for each candidate.')
    if page==0:
        start('Arm A    /    Candidate comparison','Five candidates made clean contacts at the intended site','Each row summarizes four predictions. Site coverage and local confidence describe the selected pose.')
        table(['Candidate','Clean hits','Site residues','Fv pLDDT','Contact pLDDT','Interpretation'],[[r['Candidate'],r['Clean_hits']+' / 4',r['Hotspots']+' / 4',r['Fv_pLDDT'],r['Contact_pLDDT'],t] for r,t in zip(rows,['Hit in each seed','Two hits in one seed','One hit','One hit','Did not advance'])],[214,144,172,154,196,304])
        end('All five scored 87.95–89.49 for local fold confidence. Only A232 repeated a clean hit across seeds.',src,
        'The first four are parent fragments. The last is an A232 redesign included for comparison. It did not advance. A275 had two hits, only one clean. The pLDDT scale runs to 100 and describes local structure. It cannot establish binding affinity. None of the 18 full Fabs had a clean hit.')
        start('Arm A    /    Next milestone','Does A232 bind B7-H3 at the intended site?','The modeling results narrow the experimental question. The next decision depends on measured binding.')
        for i,(a,b,c) in enumerate([('01','Confirm binding','Compare A232 and A275 with controls for binding to human B7-H3.'),('02','Check specificity','Determine whether binding is selective and involves the intended site.'),('03','Decide on advancement','Use measured affinity and site evidence to decide whether to proceed.')]):
            y=256+i*117
            label(58,y,80,a,26,teal,True)
            label(130,y,347,b,25,navy,True)
            label(487,y,748,c,21,gray)
            line(55,y+55,1220,y+55)
        end('The proposed milestone is experimental evidence of selective binding at the intended site.',src,
        'This is a proposed validation plan. A275 provides a comparison because its two contacts occurred within one seed. If binding is absent or off-site, revisit the designs before further investment. We have no measured affinity or activity to report.')
        start('Arm A    /    Technical appendix','Confidence in the antibody–target interface remains low','Higher chain-pair ipTM indicates greater confidence. Lower contact error and pose variation are preferable.')
        table(['Candidate','Heavy ipTM','Light ipTM','Contact PAE (Å)','Pose RMSD (Å)','Global pTM'],[[r[k] for k in ['Candidate','H_target_ipTM','L_target_ipTM','Contact_PAE_A','Cross_seed_RMSD_A','pTM']] for r in rows],[220,160,158,228,240,178])
        end('Even the highest chain-to-target ipTM among these five is 0.20. No binding pose is established.',src,
        'Heavy and light refer to each chain paired with B7-H3. Contact PAE averages predicted alignment error over contacting residue pairs. RMSD compares the selected variable fragment with the closest prediction from the other seed after fitting the target. Target flexibility can increase this value. There is no experimental reference pose.')

# Package notes and drawings as one native widescreen presentation.
md='\n\n---\n\n'.join('![](results/07_24_epitope_rationale/07_24_B7H3_light.png)\n\n::: notes\n'+note+'\n:::\n' for note in notes)
z=zipfile.ZipFile(io.BytesIO(subprocess.check_output(['pandoc','-t','pptx','-o','-'],input=md.encode())))
files={k:z.read(k) for k in z.namelist() if not k.startswith('ppt/media/')}
files['ppt/presentation.xml']=files['ppt/presentation.xml'].replace(b'cx="9144000" cy="5143500"',b'cx="12192000" cy="6858000"')
files['ppt/viewProps.xml']=re.sub(b'<a:s([xy]) d="100" n="161"',rb'<a:s\1 d="100" n="75"',files['ppt/viewProps.xml'])
files['docProps/app.xml']=b'<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Slides>8</Slides><Notes>8</Notes><HiddenSlides>0</HiddenSlides><PresentationFormat>Widescreen</PresentationFormat></Properties>'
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
    page=work/f'07_27_{i}.pdf'
    subprocess.run(['rsvg-convert','-f','pdf','-o',str(page)],input=previews[i-1].encode(),check=True)
    pages.append(str(page))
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
subprocess.run(['pdfunite',*pages,str(out/(stem+'.pdf'))],check=True)
(out/'07_27_notes.md').write_text('# Arm A speaker notes\n\n'+'\n\n'.join(f'## Slide {i}\n\n{n}' for i,n in enumerate(notes,1)))
