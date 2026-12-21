# 1889 Homestead | Visual direction

The [approved barn master](barn-v1/barn.blend) sets the level of craftsmanship. Keep the scene inviting and legible from the kiosk camera. A working family maintains this property. Boards can fade and tool handles can polish with use. Roofs stay sound, hinges carry their doors, and timber bears on solid supports.

![Approved barn, front and east wall](barn-v1/after.png)

Compare the [original](barn-v1/before.png), [rear construction](barn-v1/rear-after.png) and [compressed GLB render](barn-v1/roundtrip.png). Use the [site plan](homestead-planning/10-detail-top.png) for spatial relationships.

![Approved barn in the opening composition under Blender lighting](barn-v1/app-after.png)

## What to carry forward

1. Start with the silhouette and existing contact points. The barn keeps the gambrel break, clear cart opening, projecting eaves and folded doors. Division into wall, loft and roof gives the building scale. Protect the view past the windpump and leave room for hay and tools.
2. Show how things work. Posts support tie beams, diagonal knee braces stiffen the frame, and rafters follow both roof pitches. A projecting sill separates boards from stone. Put fasteners where force transfers. The door straps overlap framing and pivot at the jamb. A partly closed loft shutter breaks up a dark opening.
3. Model details that cast useful shadows. The barn uses 44 vertical boards per long wall, narrow battens every other seam, corner boards, 32 boards per gable and eight per door. Board widths vary from .275 to .289 units along the sides. The bottom ends vary by about .06. Keep structural posts square. Cut each gable vertex to the underside of its roof plane. Early flat cuts pierced the shingles.
4. Divide detail between shape and color. Each roof pitch has modeled horizontal courses (19 lower and 15 upper per side), with shingle divisions painted across each course. Offset the U start each row. Cap the ridge and roof break. Reserve modeled individual pieces for readable edges.
5. Use strong value separation at small sizes. Warm, pale trim outlines openings against oxide red. The roof is quieter and less saturated. Keep the barn the principal red accent. Use the frame and aged timber colors on other structures, with fewer accents on small props.

## Palette and surface recipe

[Material library](MATERIAL_LIBRARY.blend) · [Packed atlas source](barn-v1/timber.png) · [Original implementation](scripts/barn.py)

The master has one opaque Principled material, Farm_House_Material, with a packed 1024 × 1024 base color image and roughness .83. Its iron appearance comes from color and geometry. The library exposes the exact shader plus 16 UV presets derived from the same pixels. The presets provide convenient access to the approved palette. They are not separate historically matched physical samples.

| Bands from bottom | Presets | RGB inputs before grain and tone curve | Use |
|---|---|---|---|
| 0–4 | Oxide A–E | 155/55/37, 171/65/43, 147/49/34, 162/58/38, 179/74/47 | Adjacent boards, restrained shifts |
| 5–8 | Honey trim, Timber, Dark timber, Pale frame | 200/156/105, 150/106/69, 92/61/44, 219/179/124 | Door rails, framing, recesses, bright corners |
| 9–11 | Iron, Stone, Brown reserve | 57/48/43, 115/107/94, 111/74/49 | Straps, footings, spare brown strip |
| 12–15 | Cedar A–D | 115/91/77 with value shifts | Staggered roof courses |

Use the actual packed image for matching. The recipe seeds both random generators with 1889. Each 64-pixel strip runs lengthwise along U. Two low-frequency waves bend the grain around four localized knot distortions. Fine grain, broad fading and noise vary value. Darken the first 90 pixels gradually and the strip edges lightly. Sparse brighter flecks expose warm wood through paint. The shader image uses a 1.28 power curve on normalized RGB. Cedar uses 32-pixel divisions, dark joints and brighter lower edges. See the atlas function for exact operations.

For a new finish, start with the closest palette value and test beside the barn. Place discoloration at water paths, ground contact, handholds and exposed end grain. Avoid uniform grunge, deep rot, gratuitous missing parts and baked directional shadows. Preserve a readable hierarchy when viewed at thumbnail size.

## Setting and interpretation

The working assumption is central Oklahoma beginning in 1889, with rewards representing development over time. The barn is a visual benchmark. Its exact local provenance has not been established. Keep early buildings simpler than the finished barn. Favor irregular mixed grasses and occasional oak groups where appropriate. For any date-sensitive machinery, select a dated reference and record the feature it supports before modeling.

The [historical audit](audit/findings.md) links local evidence for claim houses, gardens and dugouts, regional vegetation and contemporary wind pumps. Respect the historical context described there. New plant, fabric, animal and soil finishes need visual review beside the barn before joining this palette.
