import bpy
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='/tmp/hus/hus.glb')
bort=[];L=[]
for o in list(bpy.data.objects):
    if o.type!='MESH': continue
    c=[o.matrix_world@Vector(b) for b in o.bound_box]
    lo=[min(p[i] for p in c) for i in range(3)];hi=[max(p[i] for p in c) for i in range(3)]
    if hi[0]<2.2 or lo[0]>10.1 or hi[1]<-1.5 or lo[1]>6.6 or hi[2]<-.3 or lo[2]>5: bort.append(o);continue
    L.append((o.name,[round(v,3) for v in lo],[round(v,3) for v in hi],[s.material.name for s in o.material_slots if s.material]))
bpy.data.batch_remove(bort)
bpy.ops.wm.save_as_mainfile(filepath='/tmp/sov/rom.blend')
open('obj.txt','w').write('\n'.join(map(str,sorted(L))))
print(len(L))
