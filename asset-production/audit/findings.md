# 1889 homestead — art, technical and historical audit

Audit date: 20 December 2026. **Review only: no original assets or application code changed.**

## Recommendation

Retain the current homestead's readable silhouettes and warm palette. Refine most props, partially rebuild terrain, vegetation and several construction details, and replace only the weakest historically important designs. Do not undertake a wholesale scene remodel. Establish a verified export/integration contract before changing pivots, names or transforms.

The present style is a friendly low-poly toy farm with clean palette textures, rounded vegetation and almost no wear. The project asks for handcrafted stylized realism. The gap is primarily construction credibility, ecological composition, surface variation and consistent detail allocation—not a lack of polygons.

## Deliverables and measurement conventions

- [File and object contact sheet](contact-sheet.html): every discovered file plus all 33 current production objects, with individual PNG links.
- [Production contact sheet PNG](production-contact-sheet.png).
- [All-file contact sheet PNG](file-contact-sheet.png). Test blend thumbnails include their oversized studio floors; their adjacent exported GLB thumbnails show the test models clearly.
- [Full measured inventory](inventory.json): all files; each unique file's mesh dimensions, bounds, origin, orientation, scale, vertices, triangles, UVs, materials and textures; GLB node transforms and extension declarations.
- [Readable technical tables](technical-inventory.md) and [per-object CSV](objects.csv).
- [Existing multi-angle homestead review](../homestead-planning/index.html).
- App opening-camera composition studies: [stage 1](app-camera-stage-01.png), [stage 14](app-camera-stage-14.png), [stage 26](app-camera-stage-26.png).

Dimensions are world-space axis-aligned X/Y/Z bounds after Blender import, in Blender units; Blender is Z-up. Nominal glTF units are metres, but original author intent is unverified: do not rescale from these numbers alone. Grouped-object dimensions cover every component, including empty space between them. Rotations are world Euler XYZ degrees; matrix equivalents can have different Euler representations. Mesh triangles are counted after triangulation, not inferred from file size. Individual meshes share a container; they have no independent on-disk file size. Byte counts are reported per actual file, without assigning arbitrary shares to meshes. All originals were hashed before and after the audit.

## Files and intended roles

| Files | Role, style and disposition |
| --- | --- |
| `public/homestead.glb` | Current runtime candidate: 33 meshes, 110,619 triangles, 858,728 bytes. Warm low-poly frontier diorama. **Refine/partially rebuild** using the object plan below. |
| `dist/homestead-final-transformed.glb` | Byte-identical to current public GLB. Archived build copy, not a second art direction. Preserve as evidence; do not use `dist/` as an authoring master. |
| `dist/homestead-final.glb` | Uncompressed predecessor: 110,638 triangles, 16,014,820 bytes; eight 2048² images rather than eight 1024². Same art family. Preserve for comparison/source recovery; not suitable as the default delivery file. Texture resolution and compression account for far more of the size reduction than triangle reduction. |
| `dist/homestead.glb` | Older, denser-layout farm kit: 240 meshes, 55,928 triangles, 4,683,764 bytes; three 512² images. Modular colorful farm with vehicle/machinery pieces. Different style and layout. **Archive; selectively reuse only after historical and license checks.** Modern-looking powered machinery makes it unsuitable as an 1889 scene without substantial replacement. |
| `dist/homestead2.glb` | Related older kit variant: 240 meshes, 55,648 triangles, 4,670,632 bytes. Similar art/history concerns; visibly different base treatment and bounds. Archive rather than spending effort upgrading two competing scenes. |
| `asset-production/homestead-planning/homestead-review.blend` | Editable current geometry with ten review cameras and lights. Same art verdict as public GLB. Best current review master; future production should branch into a new versioned file. |
| `asset-production/homestead-review/homestead-review.blend` | Earlier review copy with seven wide views. Retain as baseline; avoid parallel edits in both masters. |
| Both `test-output/test-20261220-175446-ff3825f0/` and `test-output/test-20261220-175518-d848d850/` | Each contains `test-source.glb`, `test-asset.glb` and `test-asset.blend`: procedural modern mini-golf workflow fixtures, not historical scene content. GLBs have 1,868 triangles; blend has 1,880 including a preview floor. Keep as tooling fixtures, no historical production work. Source/modified versions differ in obstacle transform and material. Blend dimensions include a 200-unit studio floor; the asset itself is 3.25 × 5.30 × 2.00. |

The scan included ignored `dist/` and `test-output/` directories and excluded dependency and Git internals. It found 13 GLB/blend files, 12 distinct byte hashes, and no glTF files. Metrics for the exact duplicate inherit from its explicitly identified source. The older kit files receive file-level art recommendations; their individual 240-object technical records are retained in the inventory.

## Application integration and progression

Evidence: `src/features/game/components/Homestead-final.tsx`, `Scene.tsx`, `CameraPanController.tsx`, `src/features/game/api/useGameState.ts`, `GameUI.tsx`, `supabase/migrations/20261220000100_support_quick_round_kiosk_payments.sql`, and `vite.config.ts`.

**Loading:** `useGLTF` and `useGLTF.preload` currently request `/homestead-final-transformed.glb`. The user confirmed the recent rename to `homestead.glb`; the code update is pending. This is an acknowledged integration task, not an unexplained missing asset. No filename fix was made during the audit. The transformed asset declares Draco compression. Treat decoder availability/offline behavior as a browser validation requirement.

**Transforms and identifiers:** the component reconstructs 33 meshes from `nodes.*.geometry` and explicit material lookups, inside a group rotated +90° around X and scaled 0.01. It does not instantiate the imported scene hierarchy. Most production objects have shared near-zero origins and the imported 0.01 / +90° transform, with placement encoded in vertex positions. This is a scene-coordinate contract, not clean reusable prop pivots. Preserve it, or update the component and exports together. `Ground.001` in Blender corresponds to `Ground001` in generated JSX; test sanitized names rather than renaming blindly. `Tree`, `tree`, and `Tree6` are distinct case-sensitive identifiers.

**Visit semantics:** `getUserTier()` counts `visits` rows and `useGameState()` caps at 26. A completed account-linked purchase inserts one visit per purchased round; accountless quick rounds insert none. Multiple purchased rounds can therefore jump stages. The count is loaded when the pioneer ID changes; there is no live subscription in this hook. A count failure currently falls back to zero without explicit error handling. The base group remains visible even at zero; the UI has no named reward for tier zero.

**Reveal behavior:** stages 2–26 use spring scale 0→1. Delays are `(stage - 1) × 200 ms`; stage 26 starts at 5 seconds. Drop groups also translate from local `[0,0,5000]` to zero. With the outer +90° X / 0.01 transform, positive local Z becomes approximately **negative world Y**, so this starts about 50 units below the scene, despite the `DropDownGroup` name. All unlocked groups replay from their initial state on remount; the code does not animate only the newly earned asset. Groups scale about their shared origin, so distant objects sweep outward rather than growing at their own ground-contact pivot. Hidden content remains in the loaded GLB; progressive visibility is not progressive downloading.

No runtime animation mixer is used; these are React Spring group animations. There is no windmill rotation, animal motion, plant wind or fire flicker wired here. Any future motion should have a separate budget and reduced-motion behavior.

**Camera and presentation:** perspective camera starts `[30,8,44]`, vertical FOV 50°, looking at the origin. After a 1-second hold it interpolates for 3 seconds toward `[46.01,19.54,58.72]` and Euler `[-0.32,0.64,0.2]`. OrbitControls also updates during this move and targets the origin; camera-quaternion intent and controls may compete. Avoid promising the final Euler view until verified in-browser. No orbit distance/polar limits are specified. Scene lighting uses an orange directional light at intensity 2.5, 2048² shadow map, a forest environment preset and `/bgSky3.png` background. Neutral tone mapping, bloom and strong vignette affect readability. The Blender thumbnails use studio lighting, not this renderer pipeline.

**Static camera studies:** supplied stage 1/14/26 images use the application's initial camera position, origin target and 50° vertical FOV at 4:3, with imported source geometry. They are composition references, not proof of final browser parity, shadows, animation timing, device performance or postprocessing. No authenticated game session or payment flow was run.

**Caching:** PWA config includes GLBs and permits precache files up to 30 MB. An old `dist/` build contains multiple obsolete assets, so stale-build/service-worker state can obscure which asset is actually being viewed. Validate a clean production build and cache update after the approved rename; do not delete archives as part of this audit.

## Current object assessment and treatment

Every row references a separately rendered mesh in the contact sheet. A “partial rebuild” keeps useful silhouette/placement while replacing selected geometry, materials or grouping. “Remodel” means replacing the design in a new working copy. Historical “plausible” is a broad period assessment, not certification of a specific manufacturer, species or artifact.

| Object / unlock | Purpose and observed deficiency | Historical assessment | Recommended treatment |
| --- | --- | --- | --- |
| `Ground.001` / base | Broad flat lawn; excessive empty expanse, little human-use evidence. | Terrain plausible; uniformly manicured green does not communicate a newly worked claim. | **Partial rebuild P1:** localized soil, footpaths, yard wear and drainage; retain extent/anchors. |
| `green` / base | Smooth L-shaped boundary ridges; artificial rounded tubes and visible joins. | No specific landform reference; weak regional identity. | **Remodel P1:** reference-based low relief; soften boundary silhouette naturally. |
| `Road` / base | Two long uniform strips and connectors; only 18 triangles. | Dirt tracks plausible; current parallel strip layout reads as designed lanes. | **Partial rebuild P1:** wheel ruts, uneven shoulders, believable access; preserve required routes. |
| `Sand_Stone` / base | Low-poly soil/rock heaps, nearly uniform peach color. | Plausible excavation material; geology not identified. | **Refine P2:** local material variation, better ground blending and placement near work. |
| `tree` / base | Large group of evenly spaced perimeter trees. | Species indeterminate; ornamental spacing weakens frontier setting. | **Partial rebuild P1:** regional species silhouettes and irregular distribution, retain stage contract. |
| `Tree` / base | Group of trees around compound, repeated rounded crowns. | Generic deciduous trees plausible; species/age variation missing. | **Partial rebuild P1:** 3–5 reusable variants, asymmetric limbs, reference-driven placement. |
| `Tree6` / base | Very simple spherical faceted canopy. | No identifiable species. | **Remodel P2:** replace with same regional tree family; retain identifier/placement. |
| `Grass` / 2 | Sparse isolated lawn tufts in one strip. | Native grass is appropriate; current sparse pattern lacks prairie character. | **Partial rebuild P1:** clump variety and restrained density around edges, avoid expensive overdraw. |
| `Tent` / 3 | Two clean white canvas tents combined in one object. | Temporary canvas shelter appropriate. | **Refine P2:** seams, tension, stakes, dirt at hem; split authoring components but preserve exported grouping. |
| `Bonfire` / 4 | Neat circular rocks, identical clean logs, tiny symbolic flame. | Campfire plausible; cooking/fire-use story underdeveloped. | **Refine P2:** ash, char, irregular stones and restrained ember treatment. |
| `Washroom` / 5 | Plain clean privy box with minimal visible ventilation/hardware. | Privy plausible. | **Refine P2:** construction joints, wear and ventilation; keep separation from water source in layout. |
| `Shovel4` / 6 | Multiple small tools cost 3,036 triangles; handles/blades visually simple. | Hand shovels plausible; exact form needs artifact reference. | **Partial rebuild P1:** lower-cost handles/blades, sharpen readable silhouettes; keep placements. |
| `Cut_Tree` / 7 | Stumps and logs disconnected across the site. | Clearing plausible where woodland exists; not universal prairie activity. | **Refine P2:** growth rings, cuts and matching tree species; retain narrative placement. |
| `Well` / 8 | Clean polygonal masonry well and rope mechanism; 3,712 triangles. | Hand well plausible; construction should fit local resources. | **Partial rebuild P2:** simplify hidden/circular geometry, improve masonry and winding hardware. |
| `Plant_Sand` / 9 | Smooth rectangular raised soil patch. | Garden bed plausible. | **Refine P1:** shallow furrows, uneven worked edges and integration with crop rows. |
| `Water_Shower` / 10 | Actually a watering can; bland gray material. | Metal watering can plausible; no basis to classify it as a shower. | **Refine P2:** seams, spout/rose detail, handle thickness and worn metal. Keep runtime name. |
| `Wood` / 11 | Stacked sawn planks, while UI says “Firewood.” | Sawn lumber plausible via supply networks; this is not chopped fuel. | **Refine P1:** resolve narrative with intended lumber or model split firewood after approval. |
| `Hen_House` / 12 | Coop and rectangular wire enclosure, unusually clean uniform mesh. | Poultry shelter plausible; exact wire product/design needs dating. | **Partial rebuild P2:** simple rough-board coop, inspect period fencing reference, add use/wear. |
| `Lamp` / 13 | Chunky cylindrical yellow-filled lantern, 848 triangles. | Oil lantern plausible; current generic silhouette cannot be dated confidently. | **Partial rebuild P2:** choose documented oil-lantern reference; glass/chimney/burner hierarchy. |
| `Plants` / 14 | Cabbage-like heads and corn-like stalks, 45,540 triangles; detail exceeds screen value. | Food garden plausible; exact cultivar and season unverified. | **Partial rebuild P1:** preserve visible crops, simplify repeated leaves, instance shared species; rough target 8–15k triangles subject to screenshots. |
| `Fence` / 15 | Entire perimeter as one mesh; very straight rails and posts. | Wood fencing possible; availability matters. Wire alternatives need regional reference. | **Partial rebuild P1:** modular authoring sections, purposeful gates and wear; preserve export grouping initially. |
| `Water_Basket` / 16 | Staved wooden bucket with hoops. | Plausible period container. | **Refine P3:** handle attachment, worn rim, subtle material variation. |
| `Hen` / 17 | Two white chickens; 7,480 triangles at tiny screen size. | Domestic poultry plausible; breed indeterminate. | **Partial rebuild P1:** retain silhouette with simpler body/feet geometry and shared mesh variants. |
| `Trolley` / 18 | Two wooden wheelbarrows; small wheels read dark and generic. | Wooden wheelbarrow plausible; wheel material needs close inspection/reference. | **Refine P2:** readable period wheel and axle, wood wear; avoid modern pneumatic tire appearance. |
| `Big_Fan` / 19 | Metal-looking windpump on tall lattice tower; no pumping connection evident. | Windpumps existed, but generic metal design is not automatically representative of 1889. | **Partial rebuild P1:** select a documented pre-1890 design, add pump linkage and credible tower joinery. |
| `Part` / 20 | Smooth rounded rectangular tied blocks intended as hay bales. | Pressed hay existed before 1889; uniformly modern-looking bales still need local context. | **Remodel P1:** loose haystack or historically referenced pressed bundles; fibrous silhouette rather than yellow boxes. |
| `Horse` / 21 | Two horses and covered wagon merged; 10,052 triangles. | Wagon team broadly plausible; harness/tack connection is visually sparse. | **Partial rebuild P2:** prioritize harness, wheel/hub construction and canvas; split authoring groups. |
| `House` / 22 | Finished timber dwelling with porch, many windows; polished toy-like surfaces. | Possible prosperous dwelling; not representative of every first-year claim. | **Partial rebuild P1:** rougher board treatment and credible construction; design an earlier claim-house/sod alternative only as approved new content. |
| `House_Part` / 22 | Roof, chimney and foundation combined separately from house shell. | Shingles/masonry plausible; joins and resource story need review. | **Refine P1:** inspect roof contact, eaves and chimney flashing/masonry; move with House. |
| `Out_Door` / 23 | Freestanding cellar/storm-shelter hatch with no visible excavation. | Dugouts reused as shelters/root cellars are supported by local history. | **Partial rebuild P1:** integrate hatch into earth mound/cellar entrance; remove floating-prop reading. |
| `Pant_Shirt_Hang` / 24 | Clothesline with flat simplified garments. | Laundry line plausible; cuts/fastenings not resolved enough to date. | **Refine P3:** drape, rope sag, pegs and period garment silhouettes. |
| `Farm_House` / 25 | Big red gambrel-style barn, only 528 triangles; clean red boards and broad blank roof. | Recognizable American barn, but exact regional/date suitability unresolved; too prosperous for a universal immediate claim. | **Partial rebuild P1:** verify a local pre-1890 reference; improve framing, doors and roofing. If strict first-season story is chosen, replace with a simpler outbuilding. |
| `Pitch_Fork` / 26 | Two tools cost 3,616 triangles, more than most buildings. | Pitchforks plausible; practical farm tools arriving after the barn is a reward sequence, not chronology. | **Partial rebuild P1:** simplify shafts/tines and inspect head attachment; retain stage identifier. |

## Historical direction and evidence

Use **central Oklahoma, beginning in 1889 and developing over subsequent seasons** as the provisional frame, because the app is branded “1889 Land Rush” and refers to a 160-acre claim. Geography, household resources and elapsed years must be confirmed before production; the code's 26 rewards are not evidence of a historical calendar.

1. Early settlers used tents, claim cabins, sod houses and dugouts; a polished house should represent accumulated means, not a universal starting condition. Local accounts also describe barns preceding improved homes. The existing rewards may stay in their current order while copy explains that they symbolize development rather than exact chronology. [Edmond History Museum: Soddies, Dug-Outs and Claim Houses](https://www.edmondhistory.org/soddies-dug-outs-and-claim-houses/).
2. Windpumps are period appropriate. Metal mills existed before 1889, but became common in the 1890s; choose an actual dated model instead of declaring every metal mill anachronistic. Do not copy later self-oiling gearboxes. [National Park Service: Windmills on the American Plains](https://www.nps.gov/articles/windmills.htm).
3. Regional vegetation is not simply “empty prairie” or a dense generic forest. Central/eastern Oklahoma's Cross Timbers includes woodland and prairie, notably post oak and blackjack oak. Let the selected locality drive tree density and silhouettes. [Oklahoma Historical Society: Cross Timbers](https://www.okhistory.org/publications/enc/entry?entry=CR016).
4. Do not label rectangular hay universally impossible in 1889: a Smithsonian catalog records a mid-19th-century horse-drawn hay screw press with hand tying. The current smooth yellow blocks nevertheless need better material and contextual evidence. [Smithsonian agricultural implements catalog](https://repository.si.edu/server/api/core/bitstreams/a93dc916-a4ec-4e4e-af6c-c8c7874c9d56/content).
5. Retain historical context in accompanying interpretation: settlement involved diverse homesteaders and the dispossession of Indigenous peoples. Avoid presenting the land as previously unoccupied. This affects narrative framing rather than adding generic decorative “Native” props. [Oklahoma Historical Society: Perspectives](https://www.okhistory.org/learn/opening7).

Confidence is high for these broad historical constraints; medium for broad prop categories; low for the exact date/manufacturer of the current barn, lantern, poultry wire and windmill. These need archival photographs/catalog plates before replacement designs are approved. No image-generation output was used as historical evidence.

## Performance, materials and art priorities

The current GLB is efficiently compressed for transfer but not uniformly economical at runtime. `Plants` consumes **41.2%** of triangles; `Plants`, `Horse`, `Hen`, and `tree` together consume about **64.4%**. Tools have thousands of triangles while the large barn has hundreds. Simplify based on screen-space silhouette, not uniform decimation. Preserve the already efficient barn shell unless construction details require change.

Nine material slots/names and eight packed 1024² base-color images are present. Eight uncompressed RGBA8 1024² textures imply roughly 32 MiB, or 42.7 MiB including a full mip chain, before engine-specific format decisions; this is an estimate, not measured GPU memory. Compressed GLB byte size does not describe GPU texture cost. Shared palette/atlas materials couple unrelated props: isolate authoring changes carefully and retain efficient runtime sharing. No normal/roughness texture set is evidenced in the current imported material inventory; richer wear should be selective and glTF-compatible, not a blanket 4K PBR upgrade.

The main scene is 272.855 × 239.249 × 29.588 imported units, with the buildings concentrated in one corner. Wide-view detail will always disappear if the camera frames the entire terrain. Improve camera emphasis and site composition before increasing object resolution. The isolated thumbnails deliberately frame each object separately; they must not be mistaken for equal-scale objects.

No FPS, draw-call or GPU-memory benchmarks were taken. 33 mesh objects is not a measured draw-call count: shadow passes, materials and postprocessing matter. Target-device profiling remains a production gate.

## Prioritized roadmap and approval gates

| Priority | Work package | Proposed acceptance evidence |
| --- | --- | --- |
| P0 | Reconcile acknowledged filename rename; freeze IDs, transforms, material bindings and stage manifest; choose central Oklahoma locality, strict 1889 vs multi-season interpretation. | Clean load with no asset errors; source and export manifest; screenshots at stages 0/1/14/26. No production replacement yet. |
| P1a | Capture runtime baseline, correct reveal direction/pivots only through a coordinated integration change, define camera focus and reduced-motion behavior. | Initial/final camera and reveal videos; settled placements match baseline; purchase jumps remain supported. |
| P1b | Simplify crops, chickens and tools; introduce reusable authoring modules for fence/tree groups. | Before/after matched camera comparisons; triangle and texture-memory deltas; no lost stage objects. Provisional final-scene goal 60–80k triangles, validated on target hardware rather than treated as a guarantee. |
| P1c | Terrain/track pass, regional tree silhouettes, hay replacement, shelter-earth integration and lumber/firewood narrative correction. | Approved historical references plus close-up and app-camera previews. Preserve current stage count and identifiers. |
| P1d | Windmill/barn/house construction pass; add restrained weathering and repair/use details. | Reference-backed construction sheets, consistent scale, legible hero silhouettes, no floating/contact defects. |
| P2 | Refine tents, well, coop, wagon/harness, lantern and secondary props. | Mesh/material review at intended screen size, no unnecessary detail density. |
| P3 | Small ambient motion and polish: windmill wheel, gentle vegetation, optional fire; finishing details. | Motion budget and reduced-motion tests, stable frame time; no impact on reward visibility. |
| Release | New versioned blend masters and GLB exports, browser QA, cache/version checks; replace production only after approval. | Hash-preserved originals, export round trip, all 26 stages, mobile and kiosk performance, lighting/shadow checks, offline decoder/cache check. |

No production redesign has begun. Recommended first approved art slice: a small terrain/track area, one regional tree, a historically referenced hay treatment, and optimized crops—enough to establish the new style and performance direction before propagating it across the scene.
