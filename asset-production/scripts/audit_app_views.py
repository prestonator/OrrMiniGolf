"""Static camera/progression study; does not claim browser rendering parity."""
from pathlib import Path
import bpy, math, sys
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
from blender_common import aim_at
root=Path(__file__).resolve().parents[2]
bpy.ops.wm.open_mainfile(filepath=str(root/'asset-production/homestead-planning/homestead-review.blend'))
scene=bpy.context.scene
scene.render.resolution_x=1200; scene.render.resolution_y=900;scene.cycles.samples=24
camera=scene.camera;camera.data.type='PERSP';camera.data.lens_unit='FOV';camera.data.angle=math.radians(50)*1.0
# Three's 50-degree vertical FOV -> Blender horizontal FOV at 4:3.
camera.data.angle=2*math.atan(math.tan(math.radians(50)/2)*4/3)
camera.location=(30,-44,8);aim_at(camera,(0,0,0))
stages={'Grass':2,'Tent':3,'Bonfire':4,'Washroom':5,'Shovel4':6,'Cut_Tree':7,'Well':8,'Plant_Sand':9,'Water_Shower':10,'Wood':11,'Hen_House':12,'Lamp':13,'Plants':14,'Fence':15,'Water_Basket':16,'Hen':17,'Trolley':18,'Big_Fan':19,'Part':20,'Horse':21,'House':22,'House_Part':22,'Out_Door':23,'Pant_Shirt_Hang':24,'Farm_House':25,'Pitch_Fork':26}
for stage in [1,14,26]:
    for o in bpy.data.collections['Homestead - imported source'].objects: o.hide_render=stages.get(o.name,1)>stage
    scene.render.filepath=str(root/f'asset-production/audit/app-camera-stage-{stage:02}.png');bpy.ops.render.render(write_still=True)
print('APP_CAMERA_STUDY_COMPLETE')
