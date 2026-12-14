"""Postdoctoral seminar. Adapted from 07_24_epitope_rationale.py (c470e80).
Use existing project images and summaries. No new inference."""
from pathlib import Path
import base64,csv,io,re,subprocess,zipfile,posixpath
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape as esc
from PIL import ImageFont
from math import cos,sin,pi

out=Path('results/07_26_car_t_seminar')
work=Path('work/07_26_car_t_seminar')
stem='07_26_antibody_engineering_for_car_t'
def read(path):
    with open(path) as f:return list(csv.DictReader(f))
samples=read('results/07_13_dual_fv/07_13_samples.csv')
assert len(samples)==1128 and len({r['Index'] for r in samples})==282
assert sum(int(r['Dual_hit']) for r in samples)==2
tf=Path('tfr1_mab')
if tf.exists():
    stats=read(tf/'04_01_structure_validation/04_07_fold_rmsd.csv')[-1]
    assert (stats['constructs'],stats['models'],stats['median_A'])==('184','736','0.4055')
    scfv=subprocess.check_output(['convert',str(tf/'results/05_02_polished_views/05_02_view_1.png'),'-resize','750x','-strip','+dither','-colors','256','png:-'])
else:
    scfv=zipfile.ZipFile(out/(stem+'.pptx')).read('ppt/media/scfv.png')
antigen=zipfile.ZipFile('results/07_24_epitope_rationale/07_24_B7H3_light.pptx').read('ppt/media/sites.png')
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
def picture(name,x,y,w):
    img,h,rid=(scfv,w/1.24,50) if name=='scFv' else (antigen,w/.6,51)
    parts.append(f'<p:pic>{nv("Pic",name)}<p:blipFill><a:blip r:embed="rId{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr>{xy(x,y,w,h)}{geomxml("rect")}</p:spPr></p:pic>')
    svg.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="data:image/png;base64,{base64.b64encode(img).decode()}"/>')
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
def cell(x,y,r,tumor=False,pins=0):
    rim,cyto,nuc=('D68856','FCE9D9','E4A37B') if tumor else ('409A9B','DBF2F1','6EBBB9')
    dot(x,y,r,rim);dot(x,y,r*.96,cyto)
    dot(x-r*.12,y+r*.04,r*.54,nuc)
    dot(x-r*.29,y-r*.12,r*.15,cyto)
    for i in range(9):
        a=i*2*pi/9
        dot(x+cos(a)*r*.76,y+sin(a)*r*.76,r*.035,rim)
    for i in range(pins):
        a=(i+.5)*2*pi/pins
        line(x+r*cos(a),y+r*sin(a),x+(r+9)*cos(a),y+(r+9)*sin(a),blue,3)
        dot(x+(r+10)*cos(a),y+(r+10)*sin(a),4,blue)
def unit(x,y,s=1):
    # Recognition domain schematic, two variable domains.
    line(x-18*s,y-6*s,x-18*s,y-30*s,gray,4)
    line(x-18*s,y-30*s,x+18*s,y-30*s,gray,4)
    line(x+18*s,y-30*s,x+18*s,y-6*s,gray,4)
    dot(x-18*s,y,18*s,blue);dot(x+18*s,y,18*s,green)
def mid(x,y,w,t,size=22,c=navy,b=False):label(x,y,w,t,size,c,b,'ctr')

start('Postdoctoral research seminar   /   Cancer immunotherapy')
label(48,137,1184,'Antibody engineering for next-generation CAR T cells',45,navy,True)
label(50,202,1182,'How can we tell whether a predicted binding site will matter on a living tumor cell?',27,gray)
picture('scFv',72,244,288)
arrow(383,367,479)
cell(659,381,103)
for a in [-2.7,-1.8,-.95,0,.9,2.3]:
    line(659+92*cos(a),381+92*sin(a),659+135*cos(a),381+135*sin(a),teal,6)
    unit(659+135*cos(a),381+135*sin(a),.48)
arrow(846,367,913)
cell(1039,329,52,True,8);cell(1145,391,53,True,3);cell(1022,443,48,True,1)
for x,h,t in [(52,'Antibody fragment','Molecular recognition'),(492,'CAR T cell','Receptor signaling'),(893,'Heterogeneous tumor','Variable antigen display')]:
    mid(x,526,330,h,24,navy,True);mid(x,560,330,t,19,gray)
end('I want to connect the structure of a binding site to the selectivity of a T-cell response.',
    'Research focus   /   Computational antibody engineering and solid tumors     •     Conceptual cell diagrams',
    """My starting point is a question shared by protein engineers and tumor immunologists. What does a predicted interaction tell us about recognition on a living cell? I will show two computational examples and then propose how I would work with a CAR T team. The scFv illustration comes from my separate TfR1 modeling study and illustrates the format only. I have not tested these designs as CARs.""")

start('Biological context   /   The immune synapse','An antibody fragment supplies recognition to a CAR',
      'A chimeric antigen receptor (CAR) connects an extracellular binding domain to signaling inside a T cell.')
box(49,214,546,79,peach);box(49,293,546,8,'D99468')
box(49,467,546,94,mint);box(49,458,546,9,'419B92')
label(69,249,234,'Tumor cell',24,gold,True);label(69,526,196,'T cell',24,teal,True)
line(322,291,322,350,gold,9)
for y in [307,328,349]:dot(322,y,12,'C37544')
line(322,402,322,509,gray,9);unit(322,395,.93)
for i in range(3):dot(322+i*12,491+i*14,7,teal)
for y,x,s,c in [(327,341,'Surface antigen',gold),(395,363,'scFv',blue),(454,337,'Membrane anchor',gray),(510,363,'Signaling domains',teal)]:
    line(x,y,395,y,c,1.7);label(403,y,191,s,18,c,True)
for i,(a,b,c) in enumerate([
('Recognition','A single-chain variable fragment (scFv) pairs|heavy and light variable domains to bind antigen.',blue),
('Cellular response','Recognition can trigger signaling, cytokine|release and tumor cell killing.',teal),
('Therapeutic window','Normal cells can share the antigen. Tumor|cells can also lose it or display less of it.',gold)]):
    y=221+i*128;label(654,y,570,a,25,c,True);label(654,y+53,574,b,22)
end('Binding, T-cell activation and tumor selectivity are three separate claims. Each needs its own evidence.',
    'NCI, T-cell Transfer Therapy   •   Majzner et al., Cancer Discovery (2020)   •   O’Rourke et al., Science Translational Medicine (2017)',
    """The drawing is a conventional scFv-based receptor, not a proposed construct. The six complementarity-determining regions contribute to a binding surface. Signaling and target-cell killing are downstream biological outcomes. Healthy-tissue recognition is a safety concern even when a receptor binds its intended antigen. A clinical EGFRvIII glioblastoma study documented antigen loss and adaptive resistance. That example motivates the question and does not establish the same outcome for B7-H3.

https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/t-cell-transfer-therapy

https://pubmed.ncbi.nlm.nih.gov/32193224/

https://pubmed.ncbi.nlm.nih.gov/28724573/""")

start('My computational work   /   B7-H3','How I connect epitope evidence to a structural model',
      'My B7-H3 project asked whether two antibody arms could recognize distinct sites on one extracellular protein.')
picture('B7-H3',84,189,220)
line(61,550,348,550,'91AFC5',6);line(61,560,348,560,'91AFC5',4)
line(224,233,298,219,blue,2);label(308,219,165,'IgV1',23,blue,True)
line(144,388,300,362,green,2);label(309,362,170,'IgC1 / linker',21,green,True)
label(365,551,133,'Membrane',17,gray)
for i,(h,t,c) in enumerate([
('01    Evaluate the evidence','8H9 mapping supported the IgV1 region. The second|patch came from a structural exposure analysis.',blue),
('02    Generate and compare models','I used RFantibody and ProteinMPNN for antibody design,|then compared RF2 screening with AlphaFold 3 predictions.',teal),
('03    Ask what the geometry establishes','The two patch centers were about 6.2 nm apart. That|distance cannot tell us whether both arms can bind.',navy)]):
    y=222+i*129;label(505,y,720,h,24,c,True);label(505,y+53,720,t,22)
end('For a CAR project, I would ask whether an epitope seen in a model is accessible on an intact cell.',
    'B7-H3 project   /   02_01, 02_02 and 07_23     •     8H9 mapping, PMID 26487718     •     Human CD276 model, Q5ZPR3 v6',
    """This is a biparatopic antibody project. The ribbon depicts one four-domain B7-H3 ectodomain, with the membrane shown schematically. I distinguish the experimentally supported region from the separate exposure hypothesis. The measured patch-centroid distances were 61.6 Å in the unbound prediction and 62.0 Å in the 20G5-bound structure. Those values neither establish dual engagement nor define the geometry of a CAR. The transferable skill is connecting a structural claim to its evidence.

https://pubmed.ncbi.nlm.nih.gov/26487718/""")

start('My computational work   /   Model audit','Two apparent hits failed for different reasons',
      'In a B7-H3 screen, I checked whether the predicted variable domains paired correctly and avoided steric clashes.')
for j,(n,s) in enumerate([('282','Fv pairs modeled'),('1,128','AlphaFold 3 predictions'),('2','Both sites contacted'),('0','Passed both checks')]):
    x=46+302*j
    mid(x,237,280,n,46,[navy,navy,blue,gold][j],True)
    mid(x,288,280,s,20,gray,True)
    if j<3:arrow(x+259,240,x+308)
line(49,332,1231,332)
for j,(head,txt) in enumerate([
('Crossed chain partners','A heavy domain paired with the other|arm’s light domain. The apparent|contact involved the wrong pairing.'),
('Overlapping atoms','The intended chains paired correctly,|but two atom pairs were closer than|2 Å at the B7-H3 interface.')]):
    x=52+j*606
    if not j:
        line(x+34,405,x+134,496,gold,4);line(x+134,405,x+34,496,gold,4)
        for k,(a,b,t) in enumerate([(34,405,'H'),(134,405,'H'),(34,496,'L'),(134,496,'L')]):
            dot(x+a,b,24,blue if k%2==0 else green);mid(x+a-18,b,36,t,20,white,True)
    else:
        dot(x+58,443,51,sky);dot(x+120,443,51,peach)
        dot(x+68,443,12,blue);dot(x+107,443,12,gold)
        line(x+68,443,x+107,443,navy,2)
        mid(x,518,176,'< 2 Å',20,gold,True)
    label(x+192,394,395,head,24,navy,True);label(x+192,470,396,txt,20)
end('Before I interpret an apparent hit, I check chain identity and physical plausibility.',
    'B7-H3 project   /   07_13 sample table and 07_14 chain audit     •     H and L denote heavy and light variable domains. Diagrams are schematic.',
    """An Fv comprises a paired heavy and light variable domain. The modeled complexes contained two Fvs and antigen. Only 282 of the 1,160 possible combinations were modeled, with four predictions per combination. Our descriptive contact rule required at least two residues at each intended patch within 4.5 Å of the corresponding Fv. Two samples met that rule. One had crossed partners, and one had two heavy-atom overlaps. I would not advance either on this evidence. These are model-level findings and say nothing about the success rate of CAR T cells. The lesson is to inspect alternative explanations before committing experimental resources.""")

start('My computational work   /   Reproducibility','What does a reproducible scFv fold tell us?',
      'In a separate TfR1 study, I asked how closely the predicted variable domains agreed across model seeds.')
picture('scFv',70,190,385)
for j,(c,t) in enumerate([(blue,'VH'),(green,'VL'),('B99A68','Linker')]):
    dot(126+103*j,529,8,c);label(142+103*j,529,92,t,19,navy,True)
line(492,202,492,549)
label(535,228,680,'184 constructs   ×   4 predictions   =   736 models',25,navy,True)
label(535,282,690,'Cross-seed Cα RMSD after fitting both variable domains',20,gray)
def xval(v):return 566+v*484
line(xval(0),413,xval(1.3),413,gray)
for t in [0,.2,.4,.6,.8,1,1.2]:
    line(xval(t),415,xval(t),423,gray);mid(xval(t)-32,444,64,f'{t:.1f}',16,gray)
line(xval(.2102),371,xval(1.2026),371,gray,3)
for t in [.2102,1.2026]:line(xval(t),357,xval(t),385,gray,3)
box(xval(.3167),350,xval(.5029)-xval(.3167),42,'98D8C8')
line(xval(.4055),342,xval(.4055),399,navy,4)
mid(xval(.4055)-120,320,240,'Median 0.41 Å',21,teal,True)
label(538,492,684,'Middle 50% of constructs     0.32–0.50 Å',22,navy,True)
label(538,533,684,'Whiskers show the range of construct medians in Å.',18,gray)
end('The models agree on the scFv fold. Binding pose, specificity and cellular activity remain open questions.',
    'TfR1 project   /   04_07 fold RMSD and 05_02 ribbon view     •     The fit excludes the linker and receptor. This example illustrates method transfer.',
    """The protein shown illustrates the scFv format. TfR1 is a separate computational case study, not a proposed CAR target. Each construct had two samples from each of two seeds. I took the median of the four cross-seed comparisons for each construct, then summarized those 184 values. Fitting the two domains together removes changes in their overall placement relative to the receptor. A small RMSD can therefore coexist with uncertainty about binding. Repeated predictions are not independent biological replicates.""")

start('Clinical context   /   Published studies','Why antigen choice matters in brain tumors',
      'Two studies motivate different questions about recognition. They involved different targets and patient populations.')
line(632,212,632,552)
for x,c,h,sub,n,detail,body in [
    (50,blue,'B7-H3   /   BrainChild-03','Diffuse intrinsic pontine glioma','21','patients treated among 23 enrolled',
     'The phase 1 study assessed feasibility, safety|and tolerability. It did not establish comparative|efficacy or validate our antibody designs.'),
    (671,teal,'EGFRvIII   /   Antigen change','Recurrent glioblastoma','5 of 7','patients with lower tumor EGFRvIII expression',
     'In the subgroup with post-infusion surgery,|tumor antigen expression often fell. Recognition|can change as the tumor evolves.')]:
    label(x,221,554,h,26,c,True)
    label(x,263,545,sub,22,navy)
    label(x,341,535,n,50,c,True)
    label(x,397,550,detail,21,navy,True)
    label(x,493,560,body,22,gray)
end('My question is how much of the variation in recognition we can explain from the antigen on each cell.',
    'Published clinical studies   /   Vitanza et al., Nature Medicine (2025)   •   O’Rourke et al., Science Translational Medicine (2017)',
    """These are published findings from other groups. The numbers refer to different endpoints and should never be compared as response rates. The first study establishes clinical investigation of B7-H3 in diffuse intrinsic pontine glioma. The second describes paired tumor observations in an EGFRvIII-directed study in recurrent glioblastoma. It motivates measuring heterogeneity without assuming that B7-H3 follows the same course.

https://www.nature.com/articles/s41591-024-03451-3

https://pmc.ncbi.nlm.nih.gov/articles/PMC5762203/""")

start('Proposed postdoctoral research   /   Solid tumors','Can antigen display explain variable CAR T-cell responses?',
      'Does the distribution of B7-H3 across cells explain differences in recognition better than the sample mean alone?')
for j,(name,counts,col) in enumerate([('Tumor population A',[5,5,5,5],blue),('Tumor population B',[0,2,8,10],teal),('Normal tissue',[1,3,1,2],gold)]):
    x=49+j*398
    mid(x,213,384,name,23,col,True)
    for i,n in enumerate(counts):cell(x+57+i*89,297,32,j!=2,n)
    mid(x,374,384,['Uniform display','Heterogeneous display','Safety comparison'][j],20,navy,True)
    if j<2:line(x+390,207,x+390,398)
line(49,421,1230,421)
label(50,460,535,'Same mean, different distribution',25,blue,True)
label(50,523,543,'The two tumor cartoons have the same total|number of antigen symbols. Only B includes|a cell without detectable antigen.',21)
label(655,460,563,'What would challenge my hypothesis?',25,teal,True)
label(655,523,570,'If display adds little explanatory value beyond|the mean, I would examine alternative explanations|such as T-cell state or the tumor microenvironment.',21)
end('I would evaluate tumor coverage and normal-tissue recognition together before interpreting a response.',
    'Conceptual illustration, not patient data   •   Majzner et al. (2020) and O’Rourke et al. (2017)   •   B7-H3 clinical context, Vitanza et al. (2025)',
    """Here is a falsifiable postdoctoral question. Does the distribution of accessible antigen improve prediction of recognition beyond the sample mean? The drawn counts illustrate the logic only. They do not imply expression levels, a threshold or a clinical outcome. A phase 1 B7-H3 CAR T study in diffuse intrinsic pontine glioma provides a clinical rationale for asking about antigen context. That trial concerned a different disease setting from adult glioblastoma and cannot validate my designs. I would want input from tumor biologists and clinicians on appropriate comparison populations.

https://pubmed.ncbi.nlm.nih.gov/39775044/""")

start('Proposed collaboration   /   My contribution','What I would bring to a CAR T-cell research team',
      'My first project would connect structural hypotheses with matched cell-level evidence and make failures interpretable.')
for j,(title,sub,body,product,c) in enumerate([
('My contribution','Computational analysis','Integrate epitope evidence,|model uncertainty and antigen|display across samples.','An annotated evidence map',blue),
('Joint interpretation','Tumor and T-cell biology','Work with experimental partners|to distinguish binding, activation,|killing and normal-cell recognition.','A paired analysis of outcomes',teal),
('Decision','Independent assessment','Compare mean-only and distribution|models on held-out donors. Report|uncertainty and discordant cases.','A test of the hypothesis',gold)]):
    x=49+j*399
    dot(x+26,237,24,c);mid(x+2,237,48,str(j+1),22,white,True)
    if j<2:arrow(x+74,237,x+366,edge)
    label(x,306,385,title,26,navy,True)
    label(x,353,389,sub,21,c,True)
    label(x,433,390,body,21)
    line(x,503,x+363,503)
    label(x,542,390,product,20,navy,True)
end('My goal is to explain when molecular recognition predicts a selective cellular response and when it fails.',
    'Postdoctoral proposal   /   The computational studies are complete examples. The CAR T-cell work is a proposed collaboration.',
    """I can own the structural analysis, reproducible computing and model evaluation, while working with colleagues who bring cellular and clinical expertise. My first deliverable would be an evidence map of matched samples, with missing observations explicit. I would keep all observations from one donor together in evaluation to avoid leakage. The central comparison would be whether distribution information improves prediction over a mean-only baseline. An informative negative result would redirect the biology rather than disappear from the analysis. I would welcome discussion of where this question intersects with the lab’s current work.""")

# Package notes and drawings as one native widescreen presentation.
md='\n\n---\n\n'.join('![](results/07_24_epitope_rationale/07_24_B7H3_light.png)\n\n::: notes\n'+note+'\n:::\n' for note in notes)
z=zipfile.ZipFile(io.BytesIO(subprocess.check_output(['pandoc','-t','pptx','-o','-'],input=md.encode())))
files={k:z.read(k) for k in z.namelist() if not k.startswith('ppt/media/')}
files['ppt/media/scfv.png']=scfv
files['ppt/media/antigen.png']=antigen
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
    for j,img in [(50,'scfv'),(51,'antigen')]:
        if f'rId{j}"' in slide:
            rel=rel.replace('</Relationships>',f'<Relationship Id="rId{j}" Type="{R}/image" Target="../media/{img}.png"/></Relationships>')
    files[k]=rel.encode()
    page=work/f'07_26_{i}.pdf'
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
(out/'07_26_speaker_notes.md').write_text('# 07_26 · Interview speaker notes\n\n'+
    '\n\n'.join(f'## {i} · {title}\n\n{note}' for i,(title,note) in enumerate(zip(['Opening','Recognition and signaling','Epitope evidence','The two apparent hits','What RMSD measures','Clinical context','Proposed hypothesis','Closing'],notes),1))+'\n')
