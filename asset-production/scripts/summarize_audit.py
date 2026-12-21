"""Build readable audit tables from the measured JSON (standard Python)."""
import csv, json, hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[2]
out=root/'asset-production/audit'
records=json.loads((out/'inventory.json').read_text())
by_path={r['path']:r for r in records}
fmt=lambda xs:', '.join(f'{x:.3f}' for x in xs)
lines=['# Measured asset inventory','', 'Blender world-space X/Y/Z; rotations in degrees. Units and limitations: see findings.md. Per-object file size is not defined inside a shared container. Duplicate files inherit measured contents from the exact SHA-256 match.','', '| File | Bytes | Meshes | Triangles | Bounds dimensions | Textures |','| --- | ---: | ---: | ---: | --- | ---: |']
rows=[]
for record in records:
    r=by_path.get(record.get('duplicate_of'),record)
    lines.append(f'| `{record["path"]}` | {record["bytes"]:,} | {len(r["objects"])} | {r["triangles"]:,} | {fmt(r["dimensions_world"])} | {len(r["textures"])} |')
for record in records:
    r=by_path.get(record.get('duplicate_of'),record)
    lines.extend(['',f'## {record["path"]}','',f'SHA-256: `{record["sha256"]}`', '', f'[Preview]({record["preview"]})', '', '| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |','| --- | --- | --- | --- | --- | ---: | --- |'])
    for o in sorted(r['objects'],key=lambda x:x['name']):
        vals=[record['path'],o['name'],fmt(o['dimensions_world']),fmt(o['origin_world']),fmt(o['rotation_world_degrees']),fmt(o['scale_world']),o['triangles'],'; '.join(str(m) for m in o['materials'])]
        rows.append(vals)
        lines.append('| '+' | '.join(str(x) for x in vals[1:])+' |')
    lines.extend(['','### Materials','','| Material | Base color RGBA | Metallic | Roughness | Image bindings |','| --- | --- | ---: | ---: | --- |'])
    for m in r['materials']:
        lines.append(f'| {m["name"]} | {fmt(m["base_color"])} | {m["metallic"]} | {m["roughness"]} | {", ".join(m["textures"]) or "None"} |')
    lines.extend(['','### Textures','','| Image | Dimensions | Channels | Packed bytes |','| --- | --- | ---: | ---: |'])
    for im in r['textures']: lines.append(f'| {im["name"]} | {im["dimensions"]} | {im["channels"]} | {im["packed_bytes"]} |')
    if not r['textures']: lines.append('| No image textures | — | — | — |')
    lines.append('\nAnimation actions: '+(', '.join(r['actions']) or 'None')+'.')
(out/'technical-inventory.md').write_text('\n'.join(lines),encoding='utf-8')
with (out/'objects.csv').open('w',newline='',encoding='utf-8') as f:
    writer=csv.writer(f);writer.writerow(['File','Object','World dimensions XYZ','World origin XYZ','World rotation XYZ degrees','World scale XYZ','Triangles','Materials']);writer.writerows(rows)
checks=[]
for r in records:
    actual=hashlib.sha256((root/r['path']).read_bytes()).hexdigest()
    assert actual==r['sha256'],r['path']
    assert (out/r['preview']).exists()
    checks.append({'path':r['path'],'sha256':actual,'unchanged':True})
(out/'source-integrity.json').write_text(json.dumps(checks,indent=2),encoding='utf-8')
print(f'{len(records)} source files unchanged; {len(rows)} per-file object records exported.')
