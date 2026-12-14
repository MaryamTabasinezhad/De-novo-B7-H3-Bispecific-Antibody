"""Matched B7-H3 epitope views using 07_21 projection and 02_02 geometry."""
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb

out=Path('results/07_22_epitopes')
out.mkdir(exist_ok=True)
def atoms(pdb,chains):
    lines=[l for l in Path(f'data/raw/structures/{pdb}.pdb').read_text().splitlines()
           if l.startswith('ATOM  ') and l[21] in chains and l[76:78].strip()!='H' and l[16] in ' A']
    return (np.array([l[30:54].split() for l in lines],float),np.array([int(l[22:26]) for l in lines]),
            {int(l[22:26]):l[17:20] for l in lines})
xyz,ids,names=atoms('AF-Q5ZPR3-F1-model_v6','A')
keep=(ids>=29)&(ids<=466)
xyz,ids=xyz[keep],ids[keep]
def contacts(pdb,t,fv):
    pos,idx,res=atoms(pdb,t)
    hit=set(idx[cKDTree(atoms(pdb,fv)[0]).query(pos)[0]<=4.5])
    assert all(names[i]==res[i] for i in hit)
    print(pdb,' '.join(str(i) for i in sorted(hit)))
    return hit
ref1=contacts('9LME','A','F')
ref2=contacts('9LY5','C','AB')
a={126,127,128,129}
b={228,229,232,234,236,238,240,241}
assert ref1&a=={129} and ref2&b=={228}
def mask(s):return np.isin(ids,list(s))
p,q=[xyz[mask(s)].mean(0) for s in (a,b)]
dist=np.linalg.norm(q-p)
assert round(dist,1)==61.6
axis=(q-p)/dist
side=np.cross(axis,[1,0,0]);side/=np.linalg.norm(side)
u,v,z=np.stack([-side,axis,np.cross(side,axis)])@(xyz-p).T
t=4.2
u,z=u*np.cos(t)+z*np.sin(t),z*np.cos(t)-u*np.sin(t)
scale=3.94
top=259
blue='#0365B9';green='#00805D';purple='#7751AD';orange='#C25517'
ink='#102E43';slate='#415E72';line='#CDDCE5'
mpl.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'none','pdf.fonttype':42})
fig=plt.figure(figsize=(16,9))
ax=fig.add_axes([0,0,1,1],xlim=(0,1600),ylim=(900,0))
ax.axis('off')
def text(x,y,t,n=16,c=ink,bold=False,ha='left'):
    ax.text(x,y,t,va='center',ha=ha,weight='bold' if bold else 'normal',fontsize=n,color=c,linespacing=1.45,zorder=6)
def stroke(x,y,c=line,w=1.3):
    ax.plot(x,y,lw=w,color=c,zorder=4,solid_capstyle='round')
def view(center,groups):
    # Orthographic atom glyphs. Highlighted residues are drawn in front to show the whole set.
    px=2.4
    canvas=np.ones((int(560*px),int(340*px),3))
    radius=15
    yy,xx=np.mgrid[-radius:radius+1,-radius:radius+1]/radius
    r2=xx**2+yy**2
    zz=np.sqrt(np.maximum(1-r2,0))
    light=.65+.34*np.maximum(0,.78*zz-.4*xx-.46*yy)
    depth=np.full(canvas.shape[:2],-1e6)
    for priority,(sel,col) in enumerate([(set(ids),'#D8E1EA')]+groups):
        for i in np.where(mask(sel))[0]:
            x=round((u[i]*scale+105)*px);y=round((v[i]*scale+65)*px)
            sl=np.s_[y-radius:y+radius+1,x-radius:x+radius+1]
            d=z[i]+zz*radius/px/scale+priority*200
            keep=(d>depth[sl])&(r2<=1)
            depth[sl][keep]=d[keep]
            canvas[sl][keep]=light[keep,None]*to_rgb(col)
    ax.imshow(canvas,interpolation='none',extent=(center-105,center+235,top+495,top-65),aspect='auto')
text(48,55,'Epitope selection for biparatopic B7-H3 design',29,ink,True)
text(50,109,'Human CD276   /   4Ig ectodomain      •      IgV1   →   IgC1   →   IgV2   →   IgC2',16,slate)
stroke([50,1550],[145,145])
text(50,181,'Reference contacts',17,ink,True)
text(466,181,'Selected patches',17,ink,True)
text(918,181,'Why these two sites?',17,ink,True)
view(143,[(ref1,purple),(ref2,orange)])
view(565,[(a,blue),(b,green)])
for group,col,name,tag,y in [(ref1,purple,'T3CL11','9LME',274),(ref2,orange,'20G5','9LY5',485)]:
    sel=mask(group)
    x1=143+u[sel].mean()*scale;y1=top+v[sel].mean()*scale
    stroke([x1,234,250],[y1,y1,y],col)
    text(262,y,name,16,col,True);text(262,y+32,tag,14,slate)
for i,(col,title,domain) in enumerate([(blue,'Arm A','IgV1'),(green,'Arm B','IgC1')]):
    y=top+i*dist*scale
    stroke([568,672],[y,y],col)
    text(687,y,title,17,col,True);text(687,y+34,domain,15,slate)
ax.annotate('',(466,top+dist*scale),(466,top),arrowprops=dict(arrowstyle='<->',color=ink,lw=1.5))
ax.text(445,top+dist*scale/2,'61.6 Å',rotation=90,fontsize=15,color=ink,va='center',ha='center',weight='bold')
stroke([867,867],[176,746])
for y,col,title,body,res,shared in [
 (246,blue,'Arm A   /   IgV1 FG loop','8H9 mapping implicated this membrane-distal\nloop. R127 and F129 were exposed in the\nstructural screen.','I126   R127   D128   F129','F129 also contacts T3CL11.'),
 (507,green,'Arm B   /   IgC1 surface','A broad patch was exposed in both 9LY6 and\nthe unbound model. Its separation from Arm A\nmade it a candidate for dual engagement.','Q228   Q229   H232   S234   T236   T238   Q240   R241','Q228 also contacts 20G5. The patch is unvalidated.')]:
    text(918,y,title,19,col,True)
    text(918,y+86,body,15)
    text(918,y+163,res,14,col,True)
    text(918,y+208,shared,14,slate)
stroke([918,1548],[480,480])
stroke([50,1550],[773,773])
text(50,808,'Patch centroids are 62.0 Å apart in 9LY6 and 61.6 Å in the unbound model. Simultaneous Fab binding remains unproven.',15,ink,True)
text(50,858,'Both views use AFDB Q5ZPR3 v6. Color marks whole residues. Reference contacts use a 4.5 Å heavy-atom cutoff.   •   8H9 mapping, Ahmed et al. (2015)',13,slate)
for ext in ('pdf','png','svg'):
    fig.savefig(out/f'07_22_epitopes.{ext}',dpi=240)
s=out/'07_22_epitopes.svg'
s.write_text(''.join(l.rstrip()+'\n' for l in s.read_text().splitlines()))
