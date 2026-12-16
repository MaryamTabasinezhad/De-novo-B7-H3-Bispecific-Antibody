"""DSSP ribbons from project 07_14 and studio lighting adapted from 07_25."""
import bpy,os,runpy,csv
import numpy as np
from mathutils import Vector,Matrix
from pathlib import Path
out=Path('results/11_05_b7h3_tfr1').resolve()
work=Path('work/11_06_panels').resolve()
legacy=runpy.run_path('tools/07_fab_categories/07_14_render.py')
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
colors=dict(zip('ALBMKHSTR','155DA6 4797CC 007764 32AA90 8898B0 A0AEC1 9151AD E38524 D24F65'.split()))
legacy['palette'].update(colors)
lines=(out/"11_05_b7h3_tfr1.pdb").read_text().splitlines()
pts=[]
for row in csv.DictReader((out/'11_05_dssp.csv').open()):
    c=row['Chain']
    if c not in 'ALBM':continue
    residues={}
    for l in lines:
        if l.startswith('ATOM') and l[21]==c:
            residues.setdefault(l[22:27],{})[l[12:16].strip()]=np.array([l[i:i+8] for i in (30,38,46)],float)
    res=list(residues.values())
    assert len(res)==len(row['DSSP'])
    ca=np.array([r['CA'] for r in res])
    cuts=[0]+list(np.where(np.linalg.norm(np.diff(ca,axis=0),axis=1)>4.5)[0]+1)+[len(res)]
    print(c,cuts)
    for a,b in zip(cuts,cuts[1:]):
        pts.extend(legacy['ribbon'](c,res[a:b],row['DSSP'][a:b]))

# Smooth the union of atomic spheres into one surface.
import bmesh
from mathutils.kdtree import KDTree
atoms=[l for l in lines if l.startswith('ATOM') and l[21]=='T']
xyz=np.array([[l[i:i+8] for i in (30,38,46)] for l in atoms],float)
ids=np.array([int(l[22:26]) for l in atoms])
tree=KDTree(len(atoms))
bm=bmesh.new()
bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1)
bm.verts.index_update()
unit=np.array([v.co[:] for v in bm.verts])
tri=np.array([[v.index for v in face.verts] for face in bm.faces])
bm.free()
vertices=[]
for i,(l,p) in enumerate(zip(atoms,xyz)):
    tree.insert(p,i)
    radius=dict(C=1.7,N=1.55,O=1.52,S=1.8)[l[12:16].strip()[0]]
    vertices.append(p+unit*(radius+.65))
tree.balance()
mesh=bpy.data.meshes.new('T')
faces=tri+np.arange(len(atoms))[:,None,None]*len(unit)
mesh.from_pydata(np.vstack(vertices).tolist(),[],faces.reshape(-1,3).tolist())
obj=bpy.data.objects.new('T',mesh)
bpy.context.collection.objects.link(obj)
bpy.context.view_layer.objects.active=obj
mesh.remesh_voxel_size=.34
bpy.ops.object.voxel_remesh()
smooth=obj.modifiers.new('Smooth','SMOOTH')
smooth.iterations=10
smooth.factor=.8
bpy.ops.object.modifier_apply(modifier=smooth.name)
mesh=obj.data
mat=bpy.data.materials['A'].copy()
mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*(np.array(list(bytes.fromhex(colors['T'])))/255)**2.2,1)
mesh.materials.append(mat)
mesh.materials.append(bpy.data.materials['A'])
mesh.polygons.foreach_set('use_smooth',np.ones(len(mesh.polygons),bool))
nearest=ids[[tree.find(f.center)[1] for f in mesh.polygons]]
t=np.radians(-27)
rot=np.array([[0,np.cos(t),np.sin(t)],[-1,0,0],[0,-np.sin(t),np.cos(t)]])
h=np.radians(-27)
rot=np.array([[1,0,0],[0,np.cos(h),np.sin(h)],[0,-np.sin(h),np.cos(h)]])@rot
width=224
mid=rot@np.array([76,-44,68])
print('camera',width,mid)
bpy.ops.object.camera_add(location=rot.T@(mid+[0,0,250]))
cam=scene.camera=bpy.context.object
cam.rotation_euler=Matrix(rot.T).to_euler()
cam.data.type='ORTHO';cam.data.ortho_scale=width;cam.data.clip_end=1000
world=scene.world=bpy.data.worlds.new('Studio');world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(.95,.97,1,1)
world.node_tree.nodes['Background'].inputs[1].default_value=.77
for vec,power in [((-.5,.8,1),2),((.4,.3,-1),1)]:
    bpy.ops.object.light_add(type='SUN')
    light=bpy.context.object
    light.rotation_euler=Vector(rot.T@vec).to_track_quat('Z','Y').to_euler()
    light.data.energy=power;light.data.angle=.4
scene.render.engine='CYCLES';scene.cycles.samples=8;scene.cycles.max_bounces=1
scene.cycles.use_denoising=True;scene.render.film_transparent=True
height=int(os.getenv("HEIGHT","1200"))
scene.render.resolution_x=round(height*.8)
scene.render.resolution_y=height
scene.render.resolution_percentage=100
scene.view_settings.view_transform='Standard'

for arm,chains,site,view in [('A','AL',[127,128,129],[0,-1,.2]),('B','BM',[228,229,232],[.3,.35,1])]:
    mesh.materials[1]=bpy.data.materials[arm]
    mesh.polygons.foreach_set('material_index',np.isin(nearest,site).astype(np.int32))
    mesh.update()
    for c in 'ALBM':bpy.data.objects[c].hide_render=c not in chains
    cam.location=rot.T@(mid+[0,0,250])
    cam.rotation_euler=Matrix(rot.T).to_euler()
    cam.data.ortho_scale=width
    scene.render.resolution_x=round(height*.8)
    scene.render.resolution_y=height
    scene.render.filepath=str(work/f'{arm}{height}.png')
    bpy.ops.render.render(write_still=True)
    for c in chains:bpy.data.objects[c].hide_render=True
    center=xyz[np.isin(ids,site)].mean(0)
    cam.location=center+250*np.array(view)
    cam.rotation_euler=Vector(view).to_track_quat('Z','Y').to_euler()
    cam.data.ortho_scale=29
    scene.render.resolution_x=scene.render.resolution_y=height//3
    scene.render.filepath=str(work/f'{arm}site{height}.png')
    bpy.ops.render.render(write_still=True)
