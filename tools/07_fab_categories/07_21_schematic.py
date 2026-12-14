"""Graphical abstract using the 07_20 antigen projection and 07_15 paired view."""
from pathlib import Path
import numpy as np
from PIL import Image
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon
from matplotlib.transforms import Affine2D

out=Path('results/07_21_schematic')
out.mkdir(exist_ok=True)
mpl.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'none','pdf.fonttype':42})
fig=plt.figure(figsize=(16,9))
ax=fig.add_axes([0,0,1,1],xlim=(0,1600),ylim=(900,0))
ax.axis('off')
ink='#102E43'; gray='#456076'; line='#CFDEE7'
A='#075DAA'; B='#007452'; warm='#A44018'
def label(x,y,s,n=16,c=ink,bold=False,ha='center'):
    ax.text(x,y,s,fontsize=n,color=c,weight='bold' if bold else 'normal',va='center',ha=ha,zorder=8)
def path(x,y,c=line,w=1.5,ls='-'):
    ax.plot(x,y,c=c,lw=w,ls=ls,solid_capstyle='round',zorder=3)
def arrow(x,y,X,Y,c=gray):
    ax.annotate('',(X,Y),(x,y),arrowprops=dict(arrowstyle='-|>',color=c,lw=2,mutation_scale=17),zorder=4)
def block(x,y,w,h,c,edge='none',r=9,theta=0,ox=0,oy=0):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle=f'round,pad=0,rounding_size={r}',
        transform=Affine2D().rotate_deg(theta).translate(ox,oy)+ax.transData,fc=c,ec=edge,lw=1.5,zorder=2))
label(50,63,'Biparatopic antibody design for B7-H3',30,ink,True,'left')
label(1544,65,'ARM B',16,B,True,'right')
label(1424,65,'ARM A',16,A,True,'right')
path([50,1548],[112,112])
for x,h,s in [(172,'B7-H3','Epitope mapping'),(486,'RFdiffusion','Fv backbones'),(720,'ProteinMPNN','CDR sequences'),(950,'RF2 screen','Parent Fvs'),(1224,'AlphaFold 3','Paired Fvs'),(1468,'IgG','Proposed')]:
    label(x,162,h,18,ink,True)
    label(x,201,s,14,gray)
# Project the selected 9LY6 patches down the page, using the 07_20 basis.
atoms=[l for l in Path('data/raw/structures/9LY6.pdb').read_text().splitlines() if l.startswith('ATOM') and l[21]=='A']
xyz=np.array([l[30:54].split() for l in atoms],float)
ids=np.array([int(l[22:26]) for l in atoms])
ma=np.isin(ids,[126,127,128,129]);mb=np.isin(ids,[228,229,232,234,236,238,240,241])
p,q=xyz[ma].mean(0),xyz[mb].mean(0)
dist=np.linalg.norm(q-p)
assert round(dist,1)==62.0
axis=(q-p)/dist
side=np.cross(axis,[1,0,0]);side/=np.linalg.norm(side)
xx=122-(xyz-p)@side*2.80;yy=299+(xyz-p)@axis*2.80
for m,c in [(~(ma|mb),'#BDCDD8'),(ma,A),(mb,B)]:
    ax.scatter(xx[m],yy[m],s=24,fc=c,ec='white',linewidth=.12,zorder=1 if c=='#BDCDD8' else 2)
ax.annotate('',(39,473),(39,299),arrowprops=dict(arrowstyle='<->',lw=1.4,color=gray))
ax.text(21,392,'62 Å',rotation=90,ha='center',va='center',color=gray,fontsize=14)
for i,(c,light,pale,t1,t2,count,num) in enumerate([
        (A,'#53A2E6','#DEEEFE','A  •  IgV1','8H9 mapping','1,176','40'),
        (B,'#40B98E','#DAF3E8','B  •  IgC1','Exposed patch','1,188','29')]):
    y=327+273*i
    path([137,210,222],[299+174*i,299+174*i,y-30],c,1.3)
    label(290,y-14,t1,16,c,True)
    label(290,y+23,t2,13,gray)
    arrow(364,y,405,y,c)
    # Six loops on paired variable domains, with alternate conformations.
    for x,col in [(454,light),(519,c)]:
        block(x,y+6,56,82,pale,col,19)
        for k in range(3):
            t=np.linspace(0,1,50)
            for s in (0,1,2):
                path(x-23+16*k+14*t,y-26-(16+7*s+7*(k==1))*np.sin(t*np.pi),[col,light,c][s],1.6)
        label(x,y+8,'VL' if x==454 else 'VH',14,c,True)
    label(486,y+87,'300',20,c,True)
    arrow(570,y,613,y,c)
    for row in range(4):
        for k in range(9):
            block(640+20*k,y-37+row*25,16,19,[pale,light,c][(k*k+row*k+row+int(k>4))%3],r=3)
    label(720,y+87,count,20,c,True)
    arrow(822,y,864,y,c)
    for j,w in enumerate([142,102,62]):
        top=y-53+35*j
        ax.add_patch(Polygon([(950-w/2,top),(950+w/2,top),(950+w/2-16,top+28),(950-w/2+16,top+28)],fc=[pale,light,c][j]))
    label(950,y+87,num,20,c,True)
    path([1033,1065,1090],[y,y,463],c,2)
arrow(1090,463,1118,463)
img=Image.open(next(Path('results').glob('07_15*/*A205_B251.png')))
img=img.crop(img.getbbox())
h=218*img.height/img.width
ax.imshow(img,extent=(1118,1336,463+h/2,463-h/2),aspect='auto')
label(1227,337,'A205 + B251',15,ink,True)
label(1227,581,'282 pairs',19,ink,True)
label(1227,618,'1,128 samples',15,gray)
label(1227,667,'Low confidence',14,warm,True)
path([1360,1360],[254,706],line,1.6,'--')
# Proposed format only. The two hinge links meet above the Fc.
for j,(c,pale) in enumerate([(A,'#A5D2F9'),(B,'#98DFC6')]):
    sign=2*j-1
    ox=1467+sign*14
    path([1467,ox],[462,444],gray,4)
    for k in (0,1):
        for l in (0,1):
            block(sign*23*k,-25-l*54,20,49,(pale if k else c),r=9,theta=sign*38,ox=ox,oy=444)
    for l in (0,1):block(1467+sign*13,491+l*49,22,45,gray,r=9)
label(1467,314,'Fab A + Fab B',14,ink,True)
label(1467,577,'Fc',15,gray,True)
label(1467,665,'Reach untested',13,gray)
path([50,1548],[745,745])
for x,n,s,c in [(58,'69','parent Fvs',ink),(428,'2','dual hits in 1,128 samples',ink),(1000,'0','passed pairing and clash checks',warm)]:
    label(x,814,n,31,c,True,'left')
    label(x+(80 if x==58 else 50),815,s,16,c,True,'left')
for ext in ['svg','png','pdf']:
    fig.savefig(out/('07_21_schematic.'+ext),dpi=240)
svg=out/'07_21_schematic.svg'
svg.write_text(''.join(l.rstrip()+'\n' for l in svg.read_text().splitlines()))
