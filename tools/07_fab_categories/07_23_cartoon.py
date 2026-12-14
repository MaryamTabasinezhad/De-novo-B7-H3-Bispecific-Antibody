"""B7-H3 ribbon illustration. Use the DSSP, render and figure stages in order."""
import sys, subprocess, os, runpy
from pathlib import Path
import numpy as np
work=Path('work/07_23_cartoon').resolve()
out=Path('results/07_23_cartoon')
for d in (work,out):d.mkdir(parents=True,exist_ok=True)
src=Path('data/raw/structures/AF-Q5ZPR3-F1-model_v6.pdb')
lines=[l for l in src.read_text().splitlines() if l.startswith('ATOM') and l[21]=='A' and 29<=int(l[22:26])<=466]
res={}
for l in lines:res.setdefault(int(l[22:26]),{})[l[12:16].strip()]=np.array(l[30:54].split(),float)
assert list(res)==list(range(29,467))
A=[126,127,128,129];B=[228,229,232,234,236,238,240,241]
domains=[(29,139),(145,238),(243,357),(363,456)]
def center(ids):return np.mean([x for i in ids for x in res[i].values()],0)
p,q=center(A),center(B)
assert round(np.linalg.norm(p-q),1)==61.6
ca=np.array([r['CA'] for r in res.values()])
ds=np.array([center(range(i,j+1)) for i,j in domains])
def unit(v):return v/np.linalg.norm(v)
up=unit(ds[0]-ds[3])
right=unit(np.cross(up,[1,0,0]))
t=float(os.getenv('ANGLE','2.92'))
right=right*np.cos(t)+np.cross(up,right)*np.sin(t)
rot=np.stack([right,up,np.cross(right,up)])
xyz=ca@rot.T
mid=(xyz.max(0)+xyz.min(0))/2
span=np.ptp(xyz,axis=0)[1]+10
def proj(pos):return np.round(np.array(pos)@rot.T-mid,1)
stage=sys.argv[-1]
if stage=='dssp':
    # Same pseudo-hydrogens as 07_17 with a box enclosing the full ectodomain.
    pdb=work/'chain.pdb'
    pdb.write_text('CRYST1  300.000  300.000  300.000  90.00  90.00  90.00 P 1           1\n'+'\n'.join(lines)+'\nTER\nEND\n')
    subprocess.run(['gmx','dssp','-s',str(pdb),'-f',str(pdb),'-o',str(work/'chain.dat'),'-sel','Protein','-hmode','dssp'],check=True)
    ss=(work/'chain.dat').read_text().strip()
    assert len(ss)==438 and 'E' in ss
    print([(i,ss[i-29]) for i in A+B])
if stage=='render':
    import bpy
    from mathutils import Matrix,Vector
    legacy=runpy.run_path('tools/07_fab_categories/07_14_render.py')
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    ss=(work/'chain.dat').read_text().strip()
    legacy['ribbon']('T',list(res.values()),ss)
    obj=bpy.data.objects['T']
    mesh=obj.data
    for color in ['A7BDD0','788EA7','006CF1','009960','8046C2','E07315']:
        mat=bpy.data.materials.new(color);mat.use_nodes=True
        bs=mat.node_tree.nodes.get('Principled BSDF')
        rgb=np.array(list(bytes.fromhex(color)))/255
        bs.inputs['Base Color'].default_value=(*((rgb+.055)/1.055)**2.4,1)
        bs.inputs['Roughness'].default_value=.54
        obj.data.materials.append(mat)
    obj.data.materials[0]=obj.data.materials[1]
    bpy.ops.object.camera_add(location=rot.T@(mid+[0,0,260]))
    cam=scene.camera=bpy.context.object
    cam.rotation_euler=Matrix(rot.T).to_euler()
    cam.data.type='ORTHO';cam.data.clip_end=1000;cam.data.ortho_scale=span
    world=scene.world=bpy.data.worlds.new('Studio');world.use_nodes=True
    world.node_tree.nodes['Background'].inputs[0].default_value=(.95,.97,1,1)
    world.node_tree.nodes['Background'].inputs[1].default_value=.73
    for vec,power in [((-.5,.8,1),2.0),((.4,.3,-1),1.1)]:
        bpy.ops.object.light_add(type='SUN')
        light=bpy.context.object
        light.rotation_euler=Vector(rot.T@vec).to_track_quat('Z','Y').to_euler()
        light.data.energy=power;light.data.angle=.4
    scene.render.engine='CYCLES';scene.cycles.samples=5;scene.cycles.max_bounces=1
    scene.cycles.use_denoising=True;scene.render.film_transparent=True
    scene.render.resolution_x=1152;scene.render.resolution_y=1920
    scene.render.resolution_percentage=int(os.getenv('SIZE','100'))
    scene.view_settings.view_transform='Standard'
    for mode,g,h,offset in [('sites',A,B,3),('ref',[64,66,68,72,73,74,75,78,81,85,86,87,88,123,125,129],[175,177,179,180,181,182,183,184,185,187,221,223,228,230],5)]:
        # 07_14 uses six interpolation steps per residue and twelve quads per ring.
        idx=29+((np.arange(len(mesh.polygons))//12+3)//6)
        assert idx[-1]==466
        colors=np.where(np.isin(idx,g),offset,np.where(np.isin(idx,h),offset+1,np.where(((idx>=142)&(idx<241))|(idx>=360),2,1)))
        mesh.polygons.foreach_set('material_index',colors.astype(np.int32));mesh.update()
        scene.render.filepath=str(work/(mode+'.png'))
        bpy.ops.render.render(write_still=True)
if stage=='figure':
    import matplotlib as mpl
    mpl.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle
    from PIL import Image
    mpl.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'none','pdf.fonttype':42})
    fig=plt.figure(figsize=(16,9))
    ax=fig.add_axes([0,0,1,1],xlim=(0,1600),ylim=(900,0))
    ax.axis('off')
    ink='#102C44';slate='#415D74';gray='#AEC2D1';blue='#045ABF';green='#00764F'
    def text(x,y,s,n=16,c=ink,bold=False,ha='left'):
        ax.text(x,y,s,fontsize=n,color=c,weight='bold' if bold else 'normal',va='center',ha=ha,linespacing=1.42,zorder=6)
    def line(x,y,c=gray,w=1.25,style='-'):
        ax.plot(x,y,c=c,lw=w,ls=style,zorder=3,solid_capstyle='round')
    text(48,60,'Selecting two epitopes on human B7-H3',30,ink,True)
    text(1550,62,'BIPARATOPIC DESIGN     /     CD276',14,slate,True,'right')
    line([50,1550],[108,108])
    for x,mode,title in [(224,'ref','Reference contacts'),(645,'sites','Selected epitopes')]:
        text(x,151,title,17,ink,True,'center')
        im=Image.open(work/(mode+'.png'))
        assert im.size==(1152,1920)
        ax.imshow(im,extent=(x-183,x+183,788,178),aspect='auto')
        line([x+120,x+124],[761,793],slate,1.4,'--')
    for name,y,l,r in [('IgV1',299,300,604),('IgC1',435,260,557),('IgV2',607,208,515),('IgC2',695,306,575)]:
        text(423,y,name,16,ink,True,'center')
        line([l,378],[y,y]);line([468,r],[y,y])
    text(345,222,'T3CL11',14,'#7641A4',True)
    line([264,314,335],[258,222,222],'#7641A4')
    text(49,394,'20G5',14,'#B55411',True)
    line([117,144,169],[394,394,410],'#B55411')
    text(753,219,'Arm A',15,blue,True)
    line([691,740],[228,219],blue)
    text(749,531,'Arm B',15,green,True)
    line([558,610,735],[510,531,531],green)
    for x in np.arange(61,838,15):
        for y,d in [(793,1),(817,-1)]:
            ax.add_patch(Circle((x,y),5.5,color='#9CB3C5'))
            for dx in [-2,2]:line([x+dx,x+dx+1],[y+4*d,y+10*d],gray,1.2)
    text(443,854,'Cell membrane   •   schematic orientation',14,slate,False,'center')
    line([875,875],[141,856],'#D4E0E9')
    text(924,156,'Arm A    /    IgV1 FG loop',20,blue,True)
    text(924,210,'I126   R127   D128   F129',16,blue,True)
    text(924,292,'The loop sits on the domain farthest from the\nmembrane. R127 and F129 are surface-exposed,\nand 8H9 mapping supports this region.',16)
    line([925,1546],[367,367],'#D4E0E9')
    text(924,410,'Arm B    /    IgC1 and linker',20,green,True)
    text(924,463,'Q228   Q229   H232   S234   T236   T238   Q240   R241',14,green,True)
    text(924,547,'This broad patch extends toward IgV2. It stays\nexposed in both bound and unbound structures\nand shares Q228 with the 20G5 contact site.',16)
    line([925,1546],[622,622],'#D4E0E9')
    text(920,687,'≈62 Å',33,ink,True)
    text(1115,686,'between patch centers',17,ink,True)
    text(924,782,'The separation gives each arm a distinct target\non one molecule. We still need to test glycan\nshielding, membrane clearance and Fab reach.',15,slate)
    for ext in ('png','pdf','svg'):fig.savefig(out/f'07_23_cartoon.{ext}',dpi=240)
    svg=out/'07_23_cartoon.svg'
    svg.write_text(''.join(l.rstrip()+'\n' for l in svg.read_text().splitlines()))
