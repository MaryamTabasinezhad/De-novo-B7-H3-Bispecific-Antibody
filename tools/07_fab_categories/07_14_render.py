"""Render saved AF3 mmCIF cartoons in Blender, with no chain repositioning."""
import bpy
import numpy as np
from pathlib import Path
import os
from mathutils import Vector

out=Path('results/07_14_fv_views').resolve()
palette={'T':'8CA5AF','HA':'085BC0','LA':'20ADE4','HB':'D64018','LB':'FF9831'}
def unit(x):
    return x/np.maximum(1e-9,np.linalg.norm(x,axis=-1,keepdims=True))

def ribbon(name,res,ss=None):
    # Approximate extended strands from backbone geometry and nonlocal O-N proximity.
    ca,n,o=[np.array([r[k] for r in res]) for k in ('CA','N','O')]
    i=np.arange(len(ca))
    hb=(np.linalg.norm(o[:,None]-n,axis=2)<3.55)&(abs(i[:,None]-i)>4)
    extended=np.zeros(len(i),bool)
    extended[1:-1]=np.linalg.norm(ca[2:]-ca[:-2],axis=1)>6.25
    beta=(hb|hb.T).any(1)&extended
    beta=(np.convolve(beta.astype(int),[1,1,1],'same')>=2)
    beta &= (np.roll(beta,1)|np.roll(beta,-1))
    p=ca.copy()
    p[1:-1]=.5*ca[1:-1]+.25*(ca[:-2]+ca[2:])
    # Orient ribbon planes along the alternating peptide oxygen directions.
    w=unit(o-ca)
    for k in range(1,len(w)):
        if w[k]@w[k-1]<0: w[k]*=-1
    for _ in range(2): w[1:-1]=(w[:-2]+2*w[1:-1]+w[2:])/4
    t=np.linspace(0,len(i)-1,6*(len(i)-1)+1)
    j=np.minimum(t.astype(int),len(i)-2)
    x=(t-j)[:,None]
    def spline(a):
        d=np.gradient(a,axis=0)
        return a[j]+x*(d[j]+x*(3*(a[j+1]-a[j])-2*d[j]-d[j+1]+x*(2*(a[j]-a[j+1])+d[j]+d[j+1])))
    center=spline(p)
    tangent=unit(np.gradient(center,axis=0))
    normal=unit(np.cross(tangent,spline(w)))
    width=unit(np.cross(normal,tangent))
    b=np.interp(t,i,beta.astype(float))
    radius=.41+1.05*b
    for end in np.where(beta & ~np.roll(beta,-1))[0]:
        r=t-end
        m=(r>=-.5)&(r<=1)
        radius[m]=np.interp(r[m],[-.5,-.32,1],[1.46,2.12,.41])
    if ss is None:
        K=10
        a=np.arange(K)*2*np.pi/K
        points=(center[:,None,:]+(width*radius[:,None])[:,None,:]*np.cos(a)[None,:,None]
                +(normal*(.41-.17*b)[:,None])[:,None,:]*np.sin(a)[None,:,None])
    else:
        # Blend round loops into flat, bevel-edged DSSP strand arrows.
        assert len(ss)==len(res)
        import re
        b=np.zeros_like(t)
        radius=np.full_like(t,.50)
        for strand in re.finditer('E{2,}',ss):
            start,end=strand.start(),strand.end()-1
            m=(t>=start-.5)&(t<=end+.5)
            arrow=max(start+.33,end-.83)
            b[m]=np.interp(t[m],[start-.5,start,end+.33,end+.5],[0,1,1,0])
            radius[m]=np.interp(t[m],[start-.5,start,arrow-.17,arrow,end+.33,end+.5],
                                [.50,1.92,1.92,2.94,.22,.50])
        K=12
        a=np.arange(K)*2*np.pi/K
        def profile(u):
            return (1-b[:,None])*u+b[:,None]*np.sign(u)*np.abs(u)**.18
        points=(center[:,None,:]+(width*radius[:,None])[:,None,:]*profile(np.cos(a))[:,:,None]
                +(normal*(.50-.19*b)[:,None])[:,None,:]*profile(np.sin(a))[:,:,None])
    faces=[(k,k-k%K+(k+1)%K,k-k%K+(k+1)%K+K,k+K) for k in range(K*(len(t)-1))]
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(points.reshape(-1,3).tolist(),[],faces)
    mesh.update()
    mesh.polygons.foreach_set('use_smooth',np.ones(len(faces),bool))
    obj=bpy.data.objects.new(name,mesh)
    bpy.context.collection.objects.link(obj)
    mat=bpy.data.materials.new(name)
    rgb=np.array(list(bytes.fromhex(palette[name])))/255
    mat.diffuse_color=(*rgb**2.2,1)
    mat.use_nodes=True
    bs=mat.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=mat.diffuse_color
    bs.inputs['Roughness'].default_value=.42
    obj.data.materials.append(mat)
    return points.reshape(-1,3)

paired=os.getenv('PAIRED_VIEWS')=='1'
if paired:
    out=Path('results/07_15_paired_views').resolve()
    palette.update(T='DC2636',HB='008640',LB='53CD66')
views={
    'A232':([.90,-.12,-.42],[0,-1,0]),
    'B282':([.004,-.192,.981],[.967,.249,.045]),
    'A205_B251':([.844,-.296,-.448],[.073,-.763,.642]),
    'A229_B101':([.306,.624,.719],[-.854,-.155,.497]),
    'A86_B127':([.524,.088,.847],[-.701,-.52,.488]),
    'A135_B272':([.89,.175,.422],[-.33,.885,.328]),
}
for path in sorted(out.glob('07_15_*.cif' if paired else '07_14_*.cif')):
    if __name__ != "__main__": break
    if os.getenv('ONLY_MODEL') and path.stem[6:]!=os.environ['ONLY_MODEL']: continue
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    chains={}
    for line in path.open():
        if line.startswith('ATOM '):
            a=line.split()
            chains.setdefault(a[6],{}).setdefault(int(a[8]),{})[a[3]]=list(map(float,a[10:13]))
    xyz=np.vstack([ribbon(c,list(v.values())) for c,v in chains.items()])
    # Choose a projection with minimal overlap of the Fvs and antigen.
    name=path.stem[6:]
    view,direction=views[name]
    z=unit(np.array(view))
    y=unit(np.cross(z,direction))
    x=np.cross(y,z)
    rot=np.stack([x,y,z])
    pts=xyz@rot.T
    center=(pts.max(0)+pts.min(0))/2
    span=np.ptp(pts,axis=0)
    bpy.ops.object.camera_add(location=rot.T@(center+[0,0,250]))
    cam=scene.camera=bpy.context.object
    from mathutils import Matrix
    cam.rotation_euler=Matrix(rot.T).to_euler()
    cam.data.type='ORTHO'
    cam.data.clip_end=1000
    cam.data.ortho_scale=max(span[0],span[1]*1.36)*1.08
    world=scene.world=bpy.data.worlds.new('White studio')
    world.use_nodes=True
    world.node_tree.nodes['Background'].inputs[0].default_value=(.87,.91,1,1)
    world.node_tree.nodes['Background'].inputs[1].default_value=.7
    for vec,power in [((-.5,.8,1),2.3),((.4,.3,-1),1.5)]:
        bpy.ops.object.light_add(type='SUN')
        light=bpy.context.object
        light.rotation_euler=Vector(rot.T@vec).to_track_quat('Z','Y').to_euler()
        light.data.energy=power
        light.data.angle=.35
    if os.getenv('EXPORT'):
        bpy.ops.export_scene.gltf(filepath=str(path.with_suffix('.glb')),export_format='GLB',export_cameras=False,export_lights=False)
    scene.render.engine='CYCLES'
    scene.cycles.samples=int(os.getenv('SAMPLES','12'))
    scene.cycles.max_bounces=1
    scene.cycles.use_denoising=False
    scene.render.film_transparent=True
    scene.render.resolution_x=2040
    scene.render.resolution_y=1500
    scene.render.resolution_percentage=int(os.getenv('SIZE','100'))
    scene.view_settings.view_transform='Standard'
    scene.render.filepath=str(path.with_suffix('.png'))
    bpy.ops.render.render(write_still=True)
