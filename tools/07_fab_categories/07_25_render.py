"""Render the two separate Fab examples with 07_17 DSSP and 07_14 ribbons."""
from pathlib import Path
import subprocess,sys,runpy
import numpy as np
out=Path('results/07_25_fab_process')
work=Path('work/07_25_fab_process').resolve()
work.mkdir(parents=True,exist_ok=True)
stage=sys.argv[-1]
for arm,folder in [('A','04_29_arm_a_af3_cohort/models/arma_412_mpnn025_fullfab/arma_412_mpnn025_fullfab'),('B','04_23_arm_b_bound_pose/27718731/task_152/arm_b_task152_n215')]:
    pdb=out/f'07_25_Fab_{arm}.pdb'
    if stage=='extract':
        src,=(Path('/scratch/ghaedi/mab')/folder/'seed-101_sample-1').glob('*model.cif')
        with pdb.open('w') as f:
            f.write('CRYST1  300.000  300.000  300.000  90.00  90.00  90.00 P 1           1\n')
            for l in src.read_text().splitlines():
                if not l.startswith('ATOM '):continue
                a=l.split()
                if a[6] not in ('H','L'):continue
                f.write(f'ATOM  {int(a[1]):5d} {(" "+a[3]):4s} {a[5]} {a[6]}{int(a[8]):4d}    '+''.join(f'{float(x):8.3f}' for x in a[10:13])+f'  1.00{float(a[14]):6.2f}          {a[2]:>2s}\n')
            f.write('END\n')
    if stage in ('extract','dssp'):
        subprocess.run(['gmx','dssp','-s',str(pdb),'-f',str(pdb),'-o',str(work/(arm+'.dat')),'-sel','Protein','-hmode','dssp'],check=True)
        continue
    if stage!='render':continue
    import bpy
    from mathutils import Vector,Matrix
    legacy=runpy.run_path('tools/07_fab_categories/07_14_render.py')
    unit=legacy['unit']
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    seq=(work/(arm+'.dat')).read_text().strip().replace('=','')
    parts=[];pts=[]
    for chain,color in zip('HL',['164AAB','3F97EE'] if arm=='A' else ['007648','35B783']):
        residues={}
        for l in pdb.read_text().splitlines():
            if l.startswith('ATOM') and l[21]==chain:residues.setdefault(int(l[22:26]),{})[l[12:16].strip()]=np.array(l[30:54].split(),float)
        n=len(residues)
        legacy['palette'][chain]=color
        pts.extend(legacy['ribbon'](chain,list(residues.values()),seq[:n]))
        seq=seq[n:]
        parts.append(np.array([r['CA'] for r in residues.values()]))
    assert not seq
    h,l=parts
    y=unit(np.vstack([h[:115],l[:105]]).mean(0)-np.vstack([h[-102:],l[-105:]]).mean(0))
    z=unit(np.cross((h.mean(0)-l.mean(0))*(1 if arm=='A' else -1),y))
    x=np.cross(y,z)
    t=np.deg2rad(-44 if arm=='A' else 44)
    rot=np.stack([x*np.cos(t)+y*np.sin(t),-x*np.sin(t)+y*np.cos(t),z])
    coords=np.array(pts)@rot.T
    mid=(coords.max(0)+coords.min(0))/2
    width=max(np.ptp(coords,axis=0))+3
    print(arm,'terminal H',((h[-1]@rot.T-mid)/width)[:2],width,flush=True)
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
    scene.render.engine='CYCLES';scene.cycles.samples=5;scene.cycles.max_bounces=1
    scene.cycles.use_denoising=True;scene.render.film_transparent=True
    scene.render.resolution_x=scene.render.resolution_y=740
    scene.render.resolution_percentage=100
    scene.view_settings.view_transform='Standard'
    scene.render.filepath=str(work/(arm+'.png'))
    bpy.ops.render.render(write_still=True)
