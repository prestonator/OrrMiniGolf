# Landscape review

Approved and integrated in homestead-live.glb. The left column shows the previous landscape and the right shows the approved landscape.

![Landscape comparisons](comparison.png)

[Opening before](opening-before.png) · [Opening after](opening-after.png) · [Settled before](settled-before.png) · [Settled after](settled-after.png)

## Models

| Node | Visit | Original triangles | New triangles | GLB bytes | Files and matched views |
|---|---:|---:|---:|---:|---|
| Tree | 1 | 3264 | 8508 | 237532 | [Master](Tree.blend) · [GLB](Tree.glb) · [Before](oaks-before.png) · [After](oaks-after.png) |
| Tree6 | 1 | 128 | 1418 | 90636 | [Master](Tree6.blend) · [GLB](Tree6.glb) · [Before](oaks-before.png) · [After](oaks-after.png) |
| tree | 1 | 8160 | 3540 | 127948 | [Master](Distant_oaks.blend) · [GLB](Distant_oaks.glb) · [Before](ridge-before.png) · [After](ridge-after.png) |
| Shrubs | 1 | New | 4320 | 152960 | [Master](Shrubs.blend) · [GLB](Shrubs.glb) · [Before](oaks-before.png) · [After](oaks-after.png) |
| Grass | 2 | 1768 | 4522 | 125752 | [Master](Grass.blend) · [GLB](Grass.glb) · [Before](verge-before.png) · [After](verge-after.png) |
| green | 1 | 1408 | 4680 | 40292 | [Master](green.blend) · [GLB](green.glb) · [Before](ridge-before.png) · [After](ridge-after.png) |
| Ground.001 | 1 | 876 | 1388 | 185768 | [Master](Ground.001.blend) · [GLB](Ground.001.glb) · [Before](claim-before.png) · [After](claim-after.png) |
| Plant_Sand | 9 | 424 | 1696 | 79192 | [Master](Plant_Sand.blend) · [GLB](Plant_Sand.glb) · [Before](earth-before.png) · [After](earth-after.png) |
| Sand_Stone | 1 | 536 | 2144 | 86204 | [Master](Sand_Stone.blend) · [GLB](Sand_Stone.glb) · [Before](clearing-before.png) · [After](clearing-after.png) |
| Cut_Tree | 7 | 792 | 792 | 72432 | [Master](Cut_Tree.blend) · [GLB](Cut_Tree.glb) · [Before](clearing-before.png) · [After](clearing-after.png) |

## Art decisions

- Tree and Tree6 had repeated round crowns and straight poles. The seven nearby oaks now have flared roots, forked trunks, angled limbs and varied leaf masses. The second pass flattened the crowns and added smaller leaf sprays. The 15 distant trees use fewer faces per crown. Their original planting pattern remains visible on the horizon.
- The new Shrubs group adds 12 low, multi-stem thickets near existing trees. Lower leaves fill the bare centers seen in the first test. Stage 1 was selected because the plants belong to the existing landscape. Oak and sumac forms are regional interpretations.
- Grass was sparse and evenly colored. Fourteen groups now mix bending blades, straw tips and taller seed heads. The narrow verge retains the stage 2 bounds. All foliage is opaque.
- The two smooth tubes in green became low, uneven ridges. Ground.001 retains the three original ground sections and road openings. The prairie texture varies dry grass and exposed red earth near the well, gates and buildings. The outer texture samples world distances to reduce streaks at the horizon. The stage 1 surface already includes subtle wear where later buildings appear.
- Plant_Sand had a broad central crease and little other detail. Shallow relief and row shading follow the planting beds. The soil comparison hides all crops. The opening and settled views use the mature crop. Sand_Stone retains the three work areas with smaller surface facets and mottled earth. Cut_Tree retains the silhouettes and triangle count, with bark grain and end rings replacing flat color.
- The barn remains the main red accent. The four new textures use the approved material library's rough opaque shader.

## Reproduction and validation

Run from the repository root. Use a fresh directory for each revision. The renderer skips existing views. Move any stale review images out before refreshing a view.

~~~powershell
$blender = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
& $blender -b --factory-startup --python-exit-code 1 -P asset-production/scripts/landscape.py -- landscape-next
& $blender -b --factory-startup --python-exit-code 1 -P asset-production/scripts/landscape_review.py -- landscape-next
~~~

[Generator](../scripts/landscape.py) · [Review cameras](../scripts/landscape_review.py) · [Measurements](metrics.json)

Each master was reopened to check its UVs and packed image. Each GLB has one mesh and one opaque primitive. Blender reimport checked node, material, world transform, bounds, triangle count, nonzero triangle areas and UVs. The nine replacements match their original envelopes to the production validator tolerance of 0.0005. The new shrub group uses the tree frame. Ground.001 maps to Ground001 in Three.js. Distant_oaks preserves the lowercase tree node without a Windows filename collision.

The browser check used a temporary copy of the homestead component, local Draco, the app sky, sun and camera positions, and simplified ambient lighting. Verified all ten geometry and material bindings and checked visits 1, 2, 7, 9, 14 and 26. Full postprocessing, offline installation and mobile frame time remain untested.

## Live assembly

The batch totals 33,008 triangles versus 17,356 originally. Standalone exports total 1,198,716 bytes. Seven files embed the same 52,861-byte Woodland JPEG. Deduplicating that texture can save 317,166 bytes before container overhead. Four unique RGBA8 textures use 12 MiB before mipmaps.

Bind the shared Woodland image to the three tree nodes, Shrubs, Grass, Sand_Stone and Cut_Tree. Give Ground.001, green and Plant_Sand separate Prairie, Hills and Loam materials. Use the runtime names in the manifest. Preserve the original palettes on unrelated meshes, including Big_Fan. The standalone files retain source material names and need explicit mapping at assembly. The assembly includes shrubs at stage 1 and retains all 26 stages.
