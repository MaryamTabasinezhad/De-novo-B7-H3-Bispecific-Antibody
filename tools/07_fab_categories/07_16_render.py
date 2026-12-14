"""Shared orthographic camera and surface shading for the dual-Fv comparison."""
import bpy,csv,os,runpy
from mathutils import Matrix,Vector
from pathlib import Path
import numpy as np

legacy=runpy.run_path('tools/07_fab_categories/07_14_render.py')
unit,ribbon=legacy['unit'],legacy['ribbon']
legacy['palette'].update(HB='008640',LB='53CD66')
work=Path('work/07_16_aligned_views').resolve()
with open('results/07_16_aligned_views/07_16_selection.csv') as f:
    data={r['Pair']:dict(np.load(work/(r['Pair']+'.npz'))) for r in csv.DictReader(f) if r['selected']=='True'}
polish=os.getenv('POLISH')=='1'
if polish:
    work=Path('work/07_17_polished_views').resolve()
    work.mkdir(parents=True,exist_ok=True)
    with open('results/07_17_polished_views/07_17_dssp.csv') as f:
        ss={(r['Pair'],r['Chain']):r['DSSP'] for r in csv.DictReader(f)}
ref=data['A205_B251']
z=unit(np.array([-.86,.36,.31]))
y=unit(np.cross(z,[.60,-.72,.38]))
rot=np.stack([np.cross(y,z),y,z])
projected=np.vstack([d['xyz'] for d in data.values()])@rot.T
center=(projected.max(0)+projected.min(0))/2
span=np.ptp(projected,axis=0)
width=max(span[0]+8,(span[1]+8)*1.65)
print('width',width,flush=True)
for name,d in data.items():
    if polish and os.getenv('ONLY_MODEL') and name!=os.getenv('ONLY_MODEL'): continue
    for mode in ('fixed','native'):
        if name=='A205_B251' and mode=='native': continue
        if os.environ.get('RESUME') and (work/f'{mode}_{name}.png').exists():
            if int.from_bytes((work/f'{mode}_{name}.png').read_bytes()[16:20],'big')==1650: continue
        bpy.ops.wm.read_factory_settings(use_empty=True)
        scene=bpy.context.scene
        s=ref if mode=='fixed' else d
        mesh=bpy.data.meshes.new('B7-H3')
        mesh.from_pydata(s['vertices'].tolist(),[],s['faces'].tolist())
        mesh.update()
        mesh.polygons.foreach_set('use_smooth',np.ones(len(mesh.polygons),bool))
        obj=bpy.data.objects.new('B7-H3',mesh)
        bpy.context.collection.objects.link(obj)
        for label,color in [('B7-H3','D9D9D9'),('A','58ABEB' if polish else '77BEFC'),('B','60CC89' if polish else '78DB9D')]:
            mat=bpy.data.materials.new(label)
            mat.use_nodes=True
            nodes=mat.node_tree.nodes
            bs=nodes.get('Principled BSDF')
            rgb=np.array(list(bytes.fromhex(color)))/255
            bs.inputs['Base Color'].default_value=(*((rgb+.055)/1.055)**2.4,1)
            bs.inputs['Roughness'].default_value=.92
            bs.inputs['Specular IOR Level'].default_value=.12
            obj.data.materials.append(mat)
        mesh.polygons.foreach_set('material_index',s['groups'].astype(np.int32))
        for chain in ('HA','LA','HB','LB'):
            residues={}
            for i,a,p in zip(d['num'][d['c']==chain],d['atom'][d['c']==chain],d['xyz'][d['c']==chain]):
                residues.setdefault(i,{})[a]=p
            ribbon(chain,list(residues.values()),ss[name,chain] if polish else None)
        bpy.ops.object.camera_add(location=rot.T@(center+[0,0,250]))
        cam=scene.camera=bpy.context.object
        cam.rotation_euler=Matrix(rot.T).to_euler()
        cam.data.type='ORTHO'
        cam.data.clip_end=1000
        cam.data.ortho_scale=width
        world=scene.world=bpy.data.worlds.new('Studio')
        world.use_nodes=True
        world.node_tree.nodes['Background'].inputs[0].default_value=(.95,.97,1,1)
        world.node_tree.nodes['Background'].inputs[1].default_value=.70
        for vec,power in [((-.5,.8,1),1.8),((.4,.3,-1),.85)]:
            bpy.ops.object.light_add(type='SUN')
            light=bpy.context.object
            light.rotation_euler=Vector(rot.T@vec).to_track_quat('Z','Y').to_euler()
            light.data.energy=power
            light.data.angle=.4
        scene.render.engine='CYCLES'
        scene.cycles.samples=int(os.getenv('SAMPLES','16'))
        scene.cycles.max_bounces=1
        scene.cycles.use_denoising=True
        scene.render.film_transparent=True
        scene.render.resolution_x=1650
        scene.render.resolution_y=1000
        scene.render.resolution_percentage=int(os.getenv('SIZE','100'))
        scene.view_settings.view_transform='Standard'
        scene.render.filepath=str(work/f'{mode}_{name}.png')
        bpy.ops.render.render(write_still=True)
