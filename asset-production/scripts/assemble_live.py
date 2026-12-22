"""Package the reviewed opaque Draco meshes without requantizing their geometry."""
import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUBLIC = ROOT / "public"
ART = ROOT / "asset-production"
CROPS = {"Plants": "seedling", "Plants_Growing": "growing", "Plants_Mature": "harvest"}


def read(path):
    raw = path.read_bytes()
    size = struct.unpack_from("<I", raw, 12)[0]
    doc = json.loads(raw[20:20 + size])
    data = raw[28 + size:]
    views = [data[v.get("byteOffset", 0):][:v["byteLength"]] for v in doc["bufferViews"]]
    return doc, views


def chunk(tag, data, pad):
    data += pad * (-len(data) % 4)
    return struct.pack("<I4s", len(data), tag) + data


def assemble():
    base, original = read(PUBLIC / "homestead.glb")
    sources = {node["name"]: (base, original, node) for node in base["nodes"]}
    paths = [ART / "barn-v1/barn.glb"] + [
        ART / "buildings-review" / (name + ".glb")
        for name in ("farmhouse", "Hen_House", "Washroom", "Out_Door", "Storage_Shed")
    ] + [
        ART / "yard-review" / (name + ".glb")
        for name in ("Fence", "Road", "Gates", "Wooden_Platforms", "Hitching_Posts")
    ]
    for path in paths:
        doc, views = read(path)
        for node in doc["nodes"]:
            name = node["name"]
            if name not in {"Storage_Shed", "Gates", "Wooden_Platforms", "Hitching_Posts"} and name not in sources:
                raise ValueError(name)
            sources[name] = doc, views, node

    # The three reviewed exports all use the original Plants node and frame.
    for name, growth in CROPS.items():
        doc, views = read(ART / "crops-v2" / f"Plants-{growth}.glb")
        node, = doc["nodes"]
        assert node["name"] == "Plants"
        sources[name] = doc, views, dict(node, name=name)

    landscape = ART / "landscape-final"
    finishes = {}
    for item in json.loads((landscape / "metrics.json").read_text()):
        doc, views = read(landscape / item["glb"])
        node, = doc["nodes"]
        name = node["name"]
        assert name == item["id"] and (name in sources or name == "Shrubs")
        sources[name] = doc, views, node
        finishes[name] = "Landscape_" + Path(item["texture"]).stem

    supplies = ART / "implements-review"
    for item in json.loads((supplies / "metrics.json").read_text()):
        name = item["id"]
        doc, views = read(supplies / f"{name}.glb")
        node, = doc["nodes"]
        assert node["name"] == name and (name in sources or name in {"Barrels", "Crates", "Troughs"})
        sources[name] = doc, views, node
        finishes[name] = "Homestead_Supplies"

    # The animated exports already use scene units. Keep their pivots under
    # identity roots so each reveal and mixer can operate independently.
    del sources["Horse"], sources["Hen"]
    groups = []
    for animal in ("Pigs", "Hen", "Cattle", "Horse"):
        doc, views = read(ART / "livestock-review" / f"{animal}-idle.glb")
        indices = []
        assert doc["scenes"][0]["nodes"] == list(range(len(doc["nodes"])))
        for i, node in enumerate(doc["nodes"]):
            assert "children" not in node and "mesh" in node
            name = f"{animal}_{i}"
            indices.append(len(sources))
            sources[name] = doc, views, dict(node, name=name)
            finishes[name] = "Livestock_Team" if animal == "Horse" else "Livestock"
        groups.append((animal, doc, views, indices))

    live = {key: base[key] for key in ("asset", "extensionsUsed", "extensionsRequired")}
    live.update(nodes=[], meshes=[], materials=[], images=[], textures=[],
                samplers=[], accessors=[], bufferViews=[], scene=0,
                animations=[], scenes=[{"nodes": list(range(groups[0][3][0]))}])
    binary = bytearray()
    materials = {}

    def store(data):
        binary.extend(bytes(-len(binary) % 4))
        live["bufferViews"].append(dict(buffer=0, byteOffset=len(binary), byteLength=len(data)))
        binary.extend(data)
        return len(live["bufferViews"]) - 1

    for name, (doc, views, node) in sources.items():
        primitive, = doc["meshes"][node["mesh"]]["primitives"]
        draco = primitive["extensions"]["KHR_draco_mesh_compression"]
        draco["bufferView"] = store(views[draco["bufferView"]])
        for group, key in [(primitive, "indices"), *((primitive["attributes"], k)
                                                    for k in primitive["attributes"])]:
            accessor = doc["accessors"][group[key]]
            assert "bufferView" not in accessor and "sparse" not in accessor
            group[key] = len(live["accessors"])
            live["accessors"].append(accessor)

        # Keep the original shared palettes separate from the new building atlas.
        mat = doc["materials"][primitive["material"]]
        key = mat["name"] if doc is base else "Homestead_Timber"
        if name == "Road":
            key = "Yard_Earth"
        elif name in CROPS:
            key = "Garden_Crops"
        elif name in finishes:
            key = finishes[name]
        if key not in materials:
            materials[key] = len(live["materials"])
            pbr = mat["pbrMetallicRoughness"]
            if "baseColorTexture" in pbr:
                texture = doc["textures"][pbr["baseColorTexture"]["index"]]
                source = texture.get("extensions", {}).get("EXT_texture_webp", texture)
                image = doc["images"][source["source"]]
                sampler = doc["samplers"][texture["sampler"]]
                if sampler not in live["samplers"]:
                    live["samplers"].append(sampler)
                texture["sampler"] = live["samplers"].index(sampler)
                source["source"] = len(live["images"])
                image["bufferView"] = store(views[image["bufferView"]])
                pbr["baseColorTexture"]["index"] = len(live["textures"])
                live["images"].append(image)
                live["textures"].append(texture)
            live["materials"].append(dict(mat, name=key))
        primitive["material"] = materials[key]
        live["nodes"].append(dict(node, mesh=len(live["meshes"])))
        live["meshes"].append(dict(name=name, primitives=[primitive]))

    for animal, doc, views, indices in groups:
        live["scenes"][0]["nodes"].append(len(live["nodes"]))
        live["nodes"].append(dict(name=animal, children=indices))
        clip, = doc["animations"]
        clip["name"] = animal + "_Idle"
        for channel in clip["channels"]:
            target = channel["target"]
            target["node"] = indices[target["node"]]
        remap = {}
        for sampler in clip["samplers"]:
            for field in ("input", "output"):
                old = sampler[field]
                if old not in remap:
                    acc = doc["accessors"][old]
                    view = acc["bufferView"]
                    assert "byteStride" not in doc["bufferViews"][view]
                    remap[old] = len(live["accessors"])
                    live["accessors"].append(dict(acc, bufferView=store(views[view])))
                sampler[field] = remap[old]
        live["animations"].append(clip)

    live["buffers"] = [{"byteLength": len(binary)}]
    payload = chunk(b"JSON", json.dumps(live, separators=(",", ":")).encode(), b" ")
    payload += chunk(b"BIN\0", bytes(binary), b"\0")
    (PUBLIC / "homestead-live.glb").write_bytes(struct.pack("<4sII", b"glTF", 2, len(payload)+12) + payload)


if __name__ == "__main__":
    assemble()
