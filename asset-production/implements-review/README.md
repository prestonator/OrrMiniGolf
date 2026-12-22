# Farm equipment and daily life

Approved and integrated in homestead-live.glb. The three new placements share existing milestones. Barrels arrive with the well at 8, crates with the lumber at 11 and troughs with the wagon at 21. The other eleven groups keep their original visits.

![Live at left and proposals at right](comparison.png)
![Detail sheet](details.png)

[Opening before](opening-before.png) · [Opening after](opening-after.png) · [Settled before](settled-before.png) · [Settled after](settled-after.png) · [Harness](team-after.png)

| Node | Visit | Source triangles | Proposed | GLB bytes | Files |
|---|---:|---:|---:|---:|---|
| Horse | 21 | 10052 | 14316 | 265688 | [Master](Horse.blend) · [GLB](Horse.glb) · [Before](wagon-before.png) · [After](wagon-after.png) |
| Trolley | 18 | 1520 | 1880 | 67816 | [Master](Trolley.blend) · [GLB](Trolley.glb) · [Before](garden-before.png) · [After](garden-after.png) |
| Shovel4 | 6 | 3036 | 900 | 58144 | [Master](Shovel4.blend) · [GLB](Shovel4.glb) · [Before](spades-before.png) · [After](spades-after.png) |
| Pitch_Fork | 26 | 3616 | 536 | 53732 | [Master](Pitch_Fork.blend) · [GLB](Pitch_Fork.glb) · [Before](barn-before.png) · [After](barn-after.png) |
| Water_Shower | 10 | 524 | 1444 | 64208 | [Master](Water_Shower.blend) · [GLB](Water_Shower.glb) · [Before](water-before.png) · [After](water-after.png) |
| Water_Basket | 16 | 404 | 808 | 56108 | [Master](Water_Basket.blend) · [GLB](Water_Basket.glb) · [Before](well-before.png) · [After](well-after.png) |
| Lamp | 13 | 848 | 848 | 58568 | [Master](Lamp.blend) · [GLB](Lamp.glb) · [Before](lamp-before.png) · [After](lamp-after.png) |
| Wood | 11 | 108 | 108 | 47264 | [Master](Wood.blend) · [GLB](Wood.glb) · [Before](wood-before.png) · [After](wood-after.png) |
| Pant_Shirt_Hang | 24 | 548 | 792 | 57256 | [Master](Pant_Shirt_Hang.blend) · [GLB](Pant_Shirt_Hang.glb) · [Before](laundry-before.png) · [After](laundry-after.png) |
| Well | 8 | 3712 | 2048 | 67896 | [Master](Well.blend) · [GLB](Well.glb) · [Before](well-before.png) · [After](well-after.png) |
| Bonfire | 4 | 1053 | 1232 | 64012 | [Master](Bonfire.blend) · [GLB](Bonfire.glb) · [Before](fire-before.png) · [After](fire-after.png) |
| Barrels | 8 | New | 2916 | 67372 | [Master](Barrels.blend) · [GLB](Barrels.glb) · [Before](supplies-before.png) · [After](supplies-after.png) |
| Crates | 11 | New | 1836 | 61496 | [Master](Crates.blend) · [GLB](Crates.glb) · [Before](barn-before.png) · [After](barn-after.png) |
| Troughs | 21 | New | 1032 | 53892 | [Master](Troughs.blend) · [GLB](Troughs.glb) · [Before](trough-before.png) · [After](trough-after.png) |

## Construction and review

- Horse retains the team geometry within the original group. The plain wagon gained a braced underframe, plank sides, turned hubs, iron tyres, a seat, bowed canvas, lashings and a simplified working harness. The original animals were recolored and the assembly fitted to the source bounds. The harness is decorative and static.
- Trolley replaces the thick dark wheels with wooden spokes, iron rims and pinned axles on both wheelbarrows. Shovel4 and Pitch_Fork replace dense shafts with tapered ash handles and sockets. Three dished spades and two three-tine forks keep the original working locations.
- Well replaces the uniform drum with staggered wedge blocks, a windlass, crank and rope. A second pass closed masonry gaps. Smaller UV patches stopped orange bleeding at browser distance. Water_Basket gains a stave body, iron hoops and bail. Water_Shower gains a braced spout, pierced rose and rolled edges.
- Lamp uses an oil reservoir, vent, wire guards and a warm opaque globe. The guard was moved clear of the globe. Bonfire adds an ash bed, uneven stones and charred wood. Flame, water and glass effects use opaque colors, with no real lighting or motion. These are period interpretations without a specific maker attribution.
- Pant_Shirt_Hang replaces flat cloth with folds, pegs and sagging cord. Wood stays a sawn board stack with varied grain and board widths. The stage 11 label now reads Lumber & Crates.
- Three hooped barrels sit by the barn and lumber. Three nailed crates were moved away from the second pitchfork. Two strapped plank troughs stand near the team and in the enclosure. The before images for new objects show the original spaces.
- Small items are easiest to judge in the matched detail pairs. Some foreground obstructions were hidden in both versions of those pairs. The two app views use the whole stage 26 scene and the planning lights.

## Release notes

The batch has 30,696 triangles including 5,784 in new groups. The eleven replacements use 24,912 versus 25,421 originally. One material and one primitive per export. The standalone GLBs total 1,043,452 bytes including repeated JPEG data. All fourteen embedded images are byte-identical. Reuse one [512 × 768 atlas](Supplies.png) at assembly, about 1.5 MiB RGBA8 before mipmaps. The generator downsamples the approved barn palette and adds bands for canvas, leather, metal, stone, cloth, fire and water. The live assembly binds Homestead_Supplies to these meshes. Do not replace shared textures or allow the assembly fallback to assign Homestead_Timber.

The original node bindings, world bounds and transforms were checked in Blender within the production tolerance. All compressed GLBs reimported without zero-area triangles. All masters reopened with packed images. A temporary app component loaded the standalone candidates with the local Draco decoder, app camera positions, scene sky and simplified lighting. The browser check covered stages 8, 11, 21 and 26. Full postprocessing and mobile performance remain unverified.

[Measurements](metrics.json) · [Generator](../scripts/implements.py) · [Review cameras](../scripts/implements_review.py)

Run from the repository root with the pre-integration live model and a fresh output folder. The renderer skips existing PNGs.

~~~powershell
$blender = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
& $blender -b --factory-startup --python-exit-code 1 -P asset-production/scripts/implements.py -- implements-next
& $blender -b --factory-startup --python-exit-code 1 -P asset-production/scripts/implements_review.py -- implements-next
~~~
