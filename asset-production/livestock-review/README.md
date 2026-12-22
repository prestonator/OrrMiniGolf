# Integrated livestock

[Contact sheet](contact.png) · [Opening camera](opening-after.png) · [Settled camera](settled-after.png) · [Measurements](metrics.json)

The live GLB includes all four idle exports. Browser checks verified visibility and movement through stage 26. Compare the same camera before and after in each row. Cattle and pigs occupy previously empty ground.

| Group | Stage | Comparison | Master | Static | Idle | Pose | Triangles | Static bytes |
|---|---:|---|---|---|---|---|---:|---:|
| Pigs | 15 integrated | [Before](pigs-before.png) / [After](pigs-after.png) | [Blend](Pigs.blend) | [GLB](Pigs.glb) | [GLB](Pigs-idle.glb) | [Rooting](Pigs-motion.png) | 4,542 | 52,268 |
| Hens | 17 retained | [Before](hens-before.png) / [After](hens-after.png) | [Blend](Hen.blend) | [GLB](Hen.glb) | [GLB](Hen-idle.glb) | [Pecking](Hen-motion.png) | 3,068 | 46,256 |
| Cattle | 20 integrated | [Before](cattle-before.png) / [After](cattle-after.png) | [Blend](Cattle.blend) | [GLB](Cattle.glb) | [GLB](Cattle-idle.glb) | [Idle](Cattle-motion.png) | 4,348 | 54,824 |
| Team and wagon | 21 retained | [Before](team-before.png) / [After](team-after.png) | [Blend](Horse.blend) | [GLB](Horse.glb) | [GLB](Horse-idle.glb) | [Idle](Horse-motion.png) | 13,196 | 193,744 |

## Art decisions

- The stiff draft team needed clearer joints and a readable harness. Bay and sorrel horses have shaped hocks, straighter forelegs, contrasting stockings, defined muzzles and fitted collars with hames and traces. Team.png keeps the approved wagon atlas in its lower 768 rows.
- Repetitive white hens used 7,480 triangles. Buff and cream plumage, layered wings, combs and spread toes distinguish the pair with less geometry. A deeper peck reads in profile.
- A white-faced horned cow and smaller red yearling give the east trough a purpose when hay appears. The dewlap, split hooves and different shoulder heights separate their silhouettes.
- Three pigs with folded ears, curled tails and contrasting coats occupy the west pen when the fence appears. Placement clears the shed and crates. The wagon can obscure part of the group at distance.

## Runtime choices

The live assembler uses only the animated variants and names each clip after its root with an _Idle suffix. Static variants remain available for comparison. Static Draco exports use one opaque primitive each. The four total 347,092 bytes and add 3,358 triangles over the live team and hens combined. Reuse Stock.png for the three smaller groups. Both atlases together occupy 2.5 MiB at RGBA8 before mipmaps when shared.

For static integration keep the existing +90 degree X and 0.01 scale group. Bind Horse to Livestock_Team and the others to Livestock explicitly in the assembler and component. Horse and Hen retain legacy standalone material names. Replacing shared materials globally would recolor unrelated props. The manifest keeps existing Horse.candidate for the approved wagon and records replacements under livestockCandidate.

Idle companions already use scene coordinates. Mount each complete scene under its reveal outside the static transform and play Scene using a Three.js AnimationMixer. Preserve the node hierarchy. These are four-second rigid-part idles at 24 fps with 22 meshes combined. Walking and skeletal deformation are outside this pass.

Blender reimport checks covered bounds, closed loops and planted feet at sampled frames. A temporary app preview verified static materials, triangle counts, stage 26 visibility and all four clip durations. Playback was checked in Blender and through the production Model component. Mobile frame time remains unmeasured.

## Rebuild

For the original comparisons use the pre-livestock scene recorded in the manifest. Run from the repository root with a fresh output directory. To rebuild the live file from approved exports run scripts/assemble_live.py with Blender.

~~~powershell
foreach ($script in 'livestock','livestock_idle','livestock_review','livestock_check') {
    & 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe' -b --factory-startup --python-exit-code 1 -P "asset-production/scripts/$script.py" -- livestock-next
    if ($LASTEXITCODE) { throw $script }
}
~~~
