# Garden review

The comparison reads left to right, top to bottom. It shows the original, seedlings, growing plants and harvest.

![Garden comparison](comparison.png)

| Combined garden | Master | GLB | Triangles | GLB bytes | Opening camera |
|---|---|---|---:|---:|---|
| Seedling | [Blend](Plants-seedling.blend) | [GLB](Plants-seedling.glb) | 3,741 | 76,540 | [View](opening-seedling.png) |
| Growing | [Blend](Plants-growing.blend) | [GLB](Plants-growing.glb) | 8,147 | 132,232 | [View](opening-growing.png) |
| Harvest | [Blend](Plants-harvest.blend) | [GLB](Plants-harvest.glb) | 14,985 | 227,432 | [View](opening-harvest.png) |

[Original opening](opening-before.png) · [Settled before](settled-before.png) · [Settled after](settled-harvest.png) · [Reverse before](reverse-before.png) · [Reverse after](reverse-harvest.png)

## Art review

The source has one 45,540-triangle Plants mesh. Repeated corn, nearly spherical cabbages and sparse low sprouts leave the smaller species difficult to distinguish. The new garden retains maize at the back right and cabbage at front left. The other beds are interpretations. Wheat is a small stand for visual recognition. The simultaneous harvest is a progression illustration rather than a literal planting calendar.

- Corn has alternating folded blades, husks, ears and branching tassels. The second pass widened young blades and exposed more gold on the mature ears.
- Wheat replaces indistinct low plants with five rows of clustered stems. Green tillers develop tapered, awned heads with a warm grain pattern.
- Vegetables include cupped cabbage leaves around pale hearts and turnips with pink shoulders. The second pass broadened young leaves and sank the turnips farther into the bed.

The approved opaque shader retains roughness .83. A new [256 × 768 atlas](garden.png) adds veins, grain and color variation. Rows remain editable in each master. Corn, Wheat and Vegetables also have separate files for each growth state. Use either those parts or the combined Plants version per state. See [measurements](metrics.json) for paths and bounds. Roots stay fixed. Young canopies occupy less space by design. Only harvest matches the entire original envelope.

## Review and integration

[Generator](../scripts/crops.py) uses the production helpers. Run from the repository root with a fresh output name.

~~~powershell
& 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe' -b --factory-startup --python-exit-code 1 -P asset-production/scripts/crops.py -- crops-next
~~~

All 12 single-primitive exports were reimported and checked for geometry, UVs, textures and transforms. Renders use the combined compressed GLBs in the live scene with planning lights. The Three.js geometry check applied the app's parent rotation and scale. A local browser preview used the homestead component with simplified lighting and local Draco decoding. It checked all 12 loads and the mature stage 14 pop-in. Device frame time and the full postprocessing stack remain untested.

## Live integration

[Assembly](../scripts/assemble_live.py) packages the three combined exports into homestead-live.glb with one Garden_Crops material. Grass and Big_Fan retain their original texture. Plant_Sand still appears at stage 9.

The stage 14 pop-in uses Plants for seedlings through stage 17, Plants_Growing for stages 18–21 and Plants_Mature for stages 22–26. Only one crop mesh is drawn. The existing visit count selects the geometry directly, including after a jump in visits. The browser check used the assembled model and app component at stages 13, 14, 17, 18, 21, 22 and 26.
