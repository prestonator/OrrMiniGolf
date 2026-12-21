# Asset production standards

Use [art direction](ART_DIRECTION.md), [manifest](ASSET_MANIFEST.json) and [batch plan](PRODUCTION_ROADMAP.md) together. Paths in the manifest are relative to asset-production. Each row describes the original asset. The approved field records a separate candidate. Keep the baseline intact until a coordinated release.

## Start a revision

1. Read AGENTS.md. Check the production GLB hash against the manifest. If the source changed, compare its nodes and transforms before using old measurements. The planning scene is an editable import of the original. It does not contain the new barn.
2. Create a fresh directory such as house-v1 under asset-production. Work in a new background process with the planning scene. Keep original meshes as hidden references and separate new parts into named collections. Preserve a packed editable master before joining export copies. The historical barn.py writes fixed barn-v1 paths. Use it as a reference only.
3. Match the manifest row by case-sensitive Blender id. Use jsx for the React lookup. Ground.001 becomes Ground001. Tree, tree and Tree6 are different. Maintain group membership and neighboring clearances. Inspect attachments and the ground at the first stage where each prop appears.
4. Check world dimensions, XYZ bounds, origin, scale and Euler orientation against the row. Dimensions span the whole group in Blender units, Z up. Most meshes have a nearly shared zero origin, +90° X and .01 scale. The app takes raw geometry and applies its own +90° X and .01 parent transform. Recentring, applying world transforms to the runtime mesh, or introducing a new parent can displace the reward. Keep useful local pivots in the master and bake copies into the original frame for export.

## Authoring and materials

Model readable masses first. Put geometry into silhouettes, contact shadows and functional joints. Keep edges clean, correct reversed normals, avoid coplanar overlays, and inspect for gaps, zero-area triangles and unintended intersections. Separate construction pieces can intersect inside a joint. Apply modifiers on copies before validation. Preserve UV seams, smooth only intended surfaces and inspect shading under grazing light.

In Blender use File → Append → MATERIAL_LIBRARY.blend → Material. Choose a named preset for normal 0–1 UVs, with U down the grain. Use Farm_House_Material for already banded UVs. The library is a Blender data library, so append its materials directly. All presets share the same packed image inside the library.

For single-material delivery, convert preset UVs to atlas space once. Keep U and map V to (band + .025 + .95 × V) / 16. Do this per face corner before replacing slots with the base atlas. The timber helper already assigns atlas UVs. Avoid applying the preset transform twice. Keep one active UVMap for the supplied join helper. Inspect mip bleeding at a distance. Use glTF-compatible Principled inputs. Bake unsupported procedural effects. Keep transparent textures lossless and use a separate export configuration for them.

Preserve the existing material lookup exactly. Several meshes share one material, including the fence and trees. A new atlas under an old name can recolor every other mesh using it. Inspect all users before integration. Coordinate a shared repack or an explicit app binding change where necessary.

## Reusable workflow

From the repository root in PowerShell, run the non-production check with Blender's Python.

```powershell
$blenderExe = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
& $blenderExe -b --factory-startup --python-exit-code 1 -P asset-production/scripts/check_handoff.py
```

The [check](scripts/check_handoff.py) is an executable example. It checks the source hash, all baseline rows and stages, appends the library, renders a scratch sample, joins an in-memory copy of the barn, exports it in a temporary folder and reimports both GLBs. [build_library.py](scripts/build_library.py) creates the library from the packed approved master only when the destination is absent.

For a new script beside [production.py](scripts/production.py), use the following pattern in a fresh Blender process. Substitute the target id and authoring parts for your revision. Run with the planning blend as the input after -b. Save the editable file before preparing export geometry.

```python
from pathlib import Path
import bpy, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import production as p

row = p.asset('Farm_House')
reference = bpy.data.objects[row['id']]
# Example construction member in world coordinates, not a complete replacement.
finish = p.append_material()
post = p.timber('Jamb', (3.86, 8.21, .19), (3.86, 8.21, 3.94),
                .22, .24, finish, band=8)
# p.assign(mesh_object, finish) replaces every material slot on a candidate.
```

For a finished candidate use the following sequence. Supply a fresh output folder, a list of complete plain meshes, and a single UV-compatible finish. Free the original material name in the disposable scene before assigning the export binding. Keep shared reference materials intact in the saved master.

```python
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=str(folder / 'master.blend'))
binding = row['materials'][0]
old = bpy.data.materials.get(binding)
if old and old != finish:
    old.name = 'Reference ' + binding
finish.name = binding
candidate = p.prepare_parts(parts, reference, finish)
path = folder / 'candidate.glb'
count = p.export_candidate(candidate, row, path)
assert p.verify_glb(path, row) == count
```

prepare_parts duplicates the meshes, bakes their world positions into the reference frame, joins copies and renames the in-memory reference to free the node name. It assumes one finished atlas and no live modifiers. verify_glb clears the in-memory scene. Use only after saving work. The validator compares evaluated world vertex bounds and transforms to .0005 absolute tolerance, plus names, material slots, image availability and UV presence. For an approved dimensional exception, document the reason and pass a revised candidate row while retaining the original record.

## Lighting and review

Use the existing planning rig with its original light positions, strengths, world and color management. It provides broad disk lights for key, fill and rim. World RGB is .22/.25/.30 at strength .8. Keep the rig fixed between matched pairs. For assembly comparisons duplicate visibility settings except for swapping old and new meshes. Hide both duplicates and unrelated objects for isolated renders.

| View | Eye | Target | Camera |
|---|---|---|---|
| Barn front | 21, −10, 16 | 5.643768, 14.785, 4.65 | Ortho width 22 |
| Barn rear | −9, 35, 12 | Same | Ortho width 22 |
| Opening app study | 30, −44, 8 | 0, 0, 0 | Perspective vertical 50°, 4:3 |

Call p.render(folder / 'app-after.png', (30,-44,8), (0,0,0)) or pass ortho=22 with the barn coordinates. For other subjects fit once to the union of both versions and lock the camera. Match the barn at 1100 × 825, Cycles CPU in the planning rig, 10 samples and denoising. Increase samples equally when fine edges are noisy. Compare front, back, gameplay view and reimport. Record flaws and fixes. The Blender app study approximates framing. Check the browser separately for the orange sun, environment lighting, bloom, vignette, camera pan and orbit.

## Delivery and integration

Use one opaque mesh and one material per existing lookup where possible. The approved barn combined 5,988 triangles, one 1024² atlas, JPEG quality 86 and Draco position/UV quantization at 16/14 bits for 198,144 bytes. This is a large-building reference. Smaller props should cost substantially less. Optimize repeated geometry, unseen faces and atlas space first. Track compressed bytes, triangles, texture memory and measured frame time. Compare against the baseline at the intended screen size.

Deliver master, candidate GLB, generator, texture sources, paired renders, round-trip render and validation notes in the revision directory. Update the manifest's candidate record, evidence and status. Verify app load and preload paths, node/material lookups, shadow flags, offline decoder access and cache refresh. Review stages immediately before and after each unlock, a multi-round jump and stage 26 on target devices. Require approval before replacing production assets.
