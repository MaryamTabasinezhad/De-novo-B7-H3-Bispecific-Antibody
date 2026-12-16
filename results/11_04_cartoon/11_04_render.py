"""DSSP ribbons from project 07_14 and studio lighting adapted from 07_25."""
import bpy,os,runpy,csv
import numpy as np
from mathutils import Vector,Matrix
from pathlib import Path
out=Path('results/11_04_cartoon').resolve()
work=Path('work/11_04_cartoon').resolve()
legacy=runpy.run_path('tools/07_fab_categories/07_14_render.py')
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
colors=dict(zip('ALBMKHST','155DA6 4797CC 007764 32AA90 8898B0 A0AEC1 9151AD E38524'.split()))
legacy['palette'].update(colors)
lines=(out.parent/'11_03_complex/11_03_complex.pdb').read_text().splitlines()
pts=[]
for row in csv.DictReader((out/'11_04_dssp.csv').open()):
    c=row['Chain']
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
t=np.radians(12)
rot=np.array([[0,np.cos(t),np.sin(t)],[-1,0,0],[0,-np.sin(t),np.cos(t)]])
coords=np.array(pts)@rot.T
mid=(coords.max(0)+coords.min(0))/2
width=max(np.ptp(coords,axis=0)[:2]*[1.95,1])*1.07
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
scene.render.resolution_x=round(height/1.95)
scene.render.resolution_y=height
scene.render.resolution_percentage=100
scene.view_settings.view_transform='Standard'
scene.render.filepath=str(work/"11_04_ribbon.png")
bpy.ops.render.render(write_still=True)
