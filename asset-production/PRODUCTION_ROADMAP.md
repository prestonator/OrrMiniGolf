# Production roadmap

Batch order follows dependencies and visual impact. It is independent of reward order. The [manifest](ASSET_MANIFEST.json) maps each exact object name to a batch, visit stage, reveal type, baseline measurements and proposed work. The [audit](audit/findings.md) records historical evidence and individual assessments.

| Batch | Priority and assets | Work and acceptance |
|---|---|---|
| 0 | Approved benchmark · Farm_House | Preserve barn-v1. Compare new work against it alongside original neighbors. It has standalone art approval. Live replacement and browser checks remain separate. |
| 1 | First · Ground.001, green, Road, Sand_Stone, Grass, tree, Tree, Tree6 | Start with a short dirt track, verge and oak group. Compare at first visit and from the porch. Extend only after palette review. Preserve paths, site extent and all building contacts. Replace tubular horizon contours with plausible relief. |
| 2 | First · Plant_Sand, Plants, Fence, Hen_House, Hen, Part | Establish worked soil, crops, enclosure, poultry and hay beside the barn. Reduce the original 45,540 crop triangles toward 8–15k as a trial. Check leaf silhouettes, fence gates, coop access, hay clearance and tiny chickens on the kiosk. |
| 3 | High · House, House_Part, Out_Door, Washroom, Tent | Carry timber and roof construction to the residence. Keep both residence nodes aligned at stage 22. Seat the cellar hatch in earth, check tent stakes and maintain privy separation from water. Keep temporary shelter simpler. |
| 4 | High · Well, Water_Basket, Water_Shower, Big_Fan | Treat the well, bucket, watering can and pump as a working system. Choose a dated tower and rotor reference. Show winding and pumping connections. Test visibility at stages 8, 10, 16 and 19. |
| 5 | Medium · Horse, Trolley, Shovel4, Pitch_Fork, Cut_Tree, Wood | Resolve wagon harness, axles and working tool proportions. Keep both forks clear of barn doors. Resolve the lumber versus firewood mismatch with the UI owner. Check repeated tools against their screen area. |
| 6 | Finish · Lamp, Bonfire, Pant_Shirt_Hang | Verify oil-lantern construction, campfire scale and garment silhouettes. Keep lighting and cloth effects restrained. Check the smallest rewards under bloom and at orbit distance. |

## Before the first integration

Confirm the current filename in both loader calls. At handoff the code requests /homestead-final-transformed.glb and the public file is homestead.glb. Compare against the actual source hash and avoid using old dist files as masters. Establish kiosk and mobile screenshots, timings and memory measurements before judging performance gains. The approved barn adds 5,460 triangles versus the baseline. Crop savings can offset that increase.

Preserve all 26 stages. The base group is always visible, even at zero. Account-linked purchased rounds count separately, and a return visit replays unlocked springs with 200 ms between stages. The existing DropDown group starts along local positive Z, which maps below the scene through the rotated parent. Treat motion changes as a separate integration decision. Check the final reward before the deed overlay.

## End each batch

- Compare the new version against the original with locked views and lighting. Show its neighbors at the first unlocked stage and in the finished compound.
- Record the selected historical references, visual revisions, geometry and byte deltas, and remaining uncertainties. Keep the [technical standards](ASSET_STANDARDS.md) checks reproducible.
- Update the manifest with versioned paths and separate art review, browser validation and release status. Preserve identifiers and the source hash until an approved replacement ships.
- Keep the proposed early claim shelter outside the reward schedule until its narrative and stage are decided. Regional oak variants can remain authoring components of existing tree nodes.
