# Blender asset production

## Start here for new homestead work

Read [art direction](ART_DIRECTION.md), [asset standards and Blender commands](ASSET_STANDARDS.md), [asset manifest](ASSET_MANIFEST.json) and [production batches](PRODUCTION_ROADMAP.md). Append finishes from [MATERIAL_LIBRARY.blend](MATERIAL_LIBRARY.blend). The [approved barn](barn-v1/barn.blend) is the visual reference. Its original generator writes into the approved folder, so use [production.py](scripts/production.py) for new work.

## Read-only asset audit

See [findings and prioritized roadmap](audit/findings.md), [measured inventory](audit/technical-inventory.md), and [interactive contact sheet](audit/contact-sheet.html). The audit covers all 13 local GLB/blend files, including ignored build/test outputs, and provides individual previews of all 33 current homestead meshes. `audit/source-integrity.json` records unchanged source hashes. No production changes were made.

## Homestead planning copy

`homestead-planning/homestead-review.blend` contains the imported production GLB's editable meshes and materials, with separate `Homestead - imported source` and `Review rig - cameras and lights` collections. No model geometry or materials were changed. Open `homestead-planning/index.html` for seven site views and three close-ups of the buildings and yard. Views use Blender coordinates (Z up), rather than assuming which side is the front. The JSON report records the object inventory and matching source hashes.

Recreate the review in a **new** output directory:

```powershell
$blenderExe = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
& $blenderExe --background --factory-startup --python-exit-code 1 --python .\asset-production\scripts\prepare_model_review.py -- --source .\public\homestead.glb --output .\asset-production\homestead-planning-next --detail-objects House Farm_House Hen_House Well Washroom
```

The review script refuses an existing output directory or output inside `public/`, packs available image resources, renders 1200 x 900 PNGs using Cycles CPU, reopens the saved blend, and verifies the source hash. All ten cameras are saved in the blend. Studio lighting is for inspection; these previews do not reproduce the game's lighting. The earlier `homestead-review/` directory holds the initial seven wide views.

Verified locally with `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`, Blender **5.3.1**, and its bundled Python **3.13.13**.

Run Python scripts through Blender to access `bpy`; no system Python, pip installation, or interactive Blender session is required. The system `python` command was unavailable during setup, which does not affect this workflow.

## Run the complete test

From the repository root in PowerShell:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\asset-production\run-test.ps1
```

`-ExecutionPolicy Bypass` applies only to this child process, allowing the local runner to execute without changing the machine's execution policy. If your shell already permits scripts, use `.\asset-production\run-test.ps1` directly.

Optional overrides:

```powershell
.\asset-production\run-test.ps1 -Blender 'C:\path\to\blender.exe' -Source 'E:\path\to\input.glb'
```

Each run creates a unique directory under `test-output/` and prints its location. Generated files and local extension caches are Git-ignored. The runner fails on Python exceptions or failed verification and checks the source file hash even if Blender fails.

## Scripts and outputs

- `scripts/blender_common.py`: reusable GLB import/export, material, mesh, camera, lighting, and CPU render helpers. Export uses an explicit object selection and refuses to overwrite an existing file.
- `scripts/create_test_asset.py`: imports the existing source GLB to verify compatibility, discards that scene, creates an independent miniature golf lane, exports and reimports it, then changes the obstacle's scale, rotation, and material. Outputs must use a new directory outside `public/`.
- `scripts/verify_test_asset.py`: opens the saved `.blend` in a separate Blender process, checks the modification and PNG dimensions, then reimports the final GLB and compares its transform and material. Confirms that preview lights, camera, and floor were excluded from export.
- `run-test.ps1`: runs both scripts with `--background --factory-startup --python-exit-code 1`, supplies a unique output path, and temporarily redirects Blender's extension cache into the project.

Each completed test directory contains:

| File | Purpose |
| --- | --- |
| `test-source.glb` | Generated model before modification |
| `test-asset.blend` | Editable modified model, preview floor, camera, and lights |
| `test-asset.glb` | Modified asset only, ready for a glTF viewer |
| `preview.png` | 960 × 720 Cycles CPU render |
| `report.json` | Versions, import counts, modification details, source hashes, and verification results |

The cup is a simple visual marker, not a modeled hole or gameplay collider.

## Execute Python directly

Use a fresh output directory each time. Arguments after `--` belong to the Python script:

```powershell
$blenderExe = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
& $blenderExe --background --factory-startup --python-exit-code 1 --python .\asset-production\scripts\create_test_asset.py -- --source .\public\homestead.glb --output .\asset-production\test-output\manual-test-001
& $blenderExe --background --factory-startup --python-exit-code 1 --python .\asset-production\scripts\verify_test_asset.py -- --output .\asset-production\test-output\manual-test-001
```

For another asset script, import helpers from `blender_common` after adding the scripts directory to `sys.path`, as the example scripts do. `reset_scene()` discards the current in-memory scene; use it only in a dedicated background process. Blender performs glTF's Y-up / Blender Z-up conversion automatically. Compare object matrices when verifying round trips because imported rotations may use quaternions.

## Verified local result

Successful run: `test-output/test-20261220-175518-d848d850/`.

Imported all 33 mesh objects from `public/homestead.glb`, including Draco-compressed geometry. Created a 10-mesh test asset, modified it, saved and reopened the `.blend`, rendered and inspected the preview, exported and reimported the GLB. Both Blender processes exited successfully. The source SHA-256 was identical before and after; existing production assets and their pre-existing Git changes were left intact.

In the restricted environment, Blender reported an inability to write a Windows thumbnail cache under `C:\Users\Preston\.thumbnails`. This did not affect the saved `.blend`, rendered PNG, exported GLB, or verification. Direct invocation may also report an unwritable user extension cache; the PowerShell runner redirects that cache locally.
