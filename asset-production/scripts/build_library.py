"""Generate the library once from the approved packed master."""
import sys
from pathlib import Path
import bpy
sys.path.insert(0, str(Path(__file__).resolve().parent))
from production import ROOT, LIBRARY, ATLAS, BANDS

if LIBRARY.exists():
    raise FileExistsError(LIBRARY)
bpy.ops.wm.open_mainfile(filepath=str(ROOT/'barn-v1/barn.blend'))
base = bpy.data.materials[ATLAS]
materials = {base}
for i, name in enumerate(BANDS):
    mat = base.copy()
    mat.name = name
    mat['atlas_band'] = i
    tree = mat.node_tree
    tex = next(n for n in tree.nodes if n.type == 'TEX_IMAGE')
    assert tex.image.packed_file
    tex.location = (-470, 350)
    mapping = tree.nodes.new('ShaderNodeMapping')
    mapping.location = (-730, 350)
    mapping.inputs['Scale'].default_value = (1,.95/16,1)
    mapping.inputs['Location'].default_value = (0,(i+.025)/16,0)
    uv = tree.nodes.new('ShaderNodeTexCoord')
    uv.location = (-980, 350)
    tree.links.new(uv.outputs['UV'], mapping.inputs['Vector'])
    tree.links.new(mapping.outputs[0], tex.inputs['Vector'])
    materials.add(mat)
for mat in materials:
    mat.asset_mark()
    mat.use_fake_user = True
bpy.data.libraries.write(str(LIBRARY), materials, fake_user=True, compress=True)
print('Library saved', len(materials))
