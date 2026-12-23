"""texture.py MODEL.glb TEXDIR: flatten node transforms (raylib ignores them), box-project textures by
material name and bake sun shading into vertex colours."""
import json, math, os, struct, sys

path, texdir = sys.argv[1], sys.argv[2]
raw = open(path, "rb").read()
jlen = struct.unpack_from("<I", raw, 12)[0]
g = json.loads(raw[20:20 + jlen])
data = bytearray(raw[20 + jlen + 8:])
SUN = (0.45, 0.8, 0.4)
NORM = math.sqrt(sum(c * c for c in SUN))

def read(i):
    a = g["accessors"][i]
    v = g["bufferViews"][a["bufferView"]]
    n = {"SCALAR": 1, "VEC3": 3}[a["type"]]
    f = {5121: "B", 5123: "H", 5125: "I", 5126: "f"}[a["componentType"]]
    size = struct.calcsize(f) * n
    start = v.get("byteOffset", 0) + a.get("byteOffset", 0)
    step = v.get("byteStride", size)
    return [struct.unpack_from("<%d%s" % (n, f), data, start + k * step) for k in range(a["count"])]

def add(blob, **extra):
    while len(data) % 4:
        data.append(0)
    g["bufferViews"].append({"buffer": 0, "byteOffset": len(data), "byteLength": len(blob)})
    data.extend(blob)
    if extra:
        g["accessors"].append(dict(bufferView=len(g["bufferViews"]) - 1, **extra))
        return len(g["accessors"]) - 1
    return len(g["bufferViews"]) - 1

textured = {}
def texture_for(name):
    for key in ("brick", "roof", "wood", "stone", "grass"):
        file = os.path.join(texdir, key + ".png")
        if key in name.lower() and os.path.exists(file):
            if key not in textured:
                view = add(open(file, "rb").read())
                g.setdefault("images", []).append({"bufferView": view, "mimeType": "image/png"})
                g.setdefault("textures", []).append({"source": len(g["images"]) - 1})
                textured[key] = len(g["textures"]) - 1
            return textured[key]
    return None

def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]

def local(node):
    if "matrix" in node:
        m = node["matrix"]
        return [[m[c * 4 + r] for c in range(4)] for r in range(4)]
    t = node.get("translation", (0, 0, 0))
    x, y, z, w = node.get("rotation", (0, 0, 0, 1))
    s = node.get("scale", (1, 1, 1))
    r = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
         [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
         [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
    return [[r[i][j] * s[j] for j in range(3)] + [t[i]] for i in range(3)] + [[0, 0, 0, 1]]

placed = []
def walk(i, parent):
    node = g["nodes"][i]
    world = mul(parent, local(node))
    if "mesh" in node:
        placed.append((node.get("name", ""), g["meshes"][node["mesh"]], world))
    for child in node.get("children", []):
        walk(child, world)

identity = [[int(i == j) for j in range(4)] for i in range(4)]
for root in g["scenes"][g.get("scene", 0)]["nodes"]:
    walk(root, identity)

done = 0
meshes, nodes = [], []
HALF = (0.2, 0.55, 0.81)  # between the sun and the viewer, for highlights
shiny = ("paint", "metal", "chrome", "glass", "steel", "gloss")
for name, mesh, world in placed:
    prims = [dict(p, attributes=dict(p["attributes"])) for p in mesh["primitives"]]
    meshes.append({"primitives": prims})
    nodes.append({"name": name, "mesh": len(meshes) - 1})
    for prim in prims:
        mat = g["materials"][prim["material"]] if "material" in prim else {}
        tex = texture_for(mat.get("name", ""))
        pos = [tuple(sum(world[i][k] * p[k] for k in range(3)) + world[i][3] for i in range(3))
               for p in read(prim["attributes"]["POSITION"])]
        idx = [i[0] for i in read(prim["indices"])] if "indices" in prim else range(len(pos))
        P, N, UV, C = [], [], [], []
        base = mat.get("pbrMetallicRoughness", {}).get("baseColorFactor", [1, 1, 1, 1])
        gloss = 0.45 if any(w in mat.get("name", "").lower() for w in shiny) else 0.0
        for t in range(0, len(idx), 3):
            a, b, c = (pos[idx[t + k]] for k in range(3))
            u = [b[k] - a[k] for k in range(3)]
            v = [c[k] - a[k] for k in range(3)]
            n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
            length = math.sqrt(sum(x * x for x in n)) or 1.0
            n = [x / length for x in n]
            shade = 0.5 + 0.5 * max(0.0, sum(n[k] * SUN[k] for k in range(3)) / NORM)
            axis = max(range(3), key=lambda k: abs(n[k]))
            i, j = {0: (2, 1), 1: (0, 2), 2: (0, 1)}[axis]
            for p in (a, b, c):
                P.append(p); N.append(n)
                UV.append((p[i], -p[j]))
                if tex is None:
                    # raylib has no lighting here, so colour and highlight are baked into the vertex
                    spec = gloss * max(0.0, sum(n[k] * HALF[k] for k in range(3))) ** 4
                    sky = gloss * (0.08 + 0.3 * max(0.0, n[1]))
                    C.append(tuple(min(255, int(255 * (base[k] * shade + spec + sky))) for k in range(3)) + (255,))
                else:
                    C.append((int(255 * shade),) * 3 + (255,))
        pack = lambda fmt, rows: b"".join(struct.pack(fmt, *r) for r in rows)
        count = len(P)
        prim["attributes"] = {
            "POSITION": add(pack("<3f", P), componentType=5126, count=count, type="VEC3",
                            min=[min(p[k] for p in P) for k in range(3)], max=[max(p[k] for p in P) for k in range(3)]),
            "NORMAL": add(pack("<3f", N), componentType=5126, count=count, type="VEC3"),
            "TEXCOORD_0": add(pack("<2f", UV), componentType=5126, count=count, type="VEC2"),
            "COLOR_0": add(pack("<4B", C), componentType=5121, normalized=True, count=count, type="VEC4"),
        }
        prim.pop("indices", None)
        if tex is None and "material" in prim:
            flat = dict(mat, pbrMetallicRoughness={"baseColorFactor": [1, 1, 1, 1]})
            g["materials"].append(flat)
            prim["material"] = len(g["materials"]) - 1
        if tex is not None:
            pbr = mat.setdefault("pbrMetallicRoughness", {})
            pbr["baseColorTexture"] = {"index": tex}
            pbr["baseColorFactor"] = [1, 1, 1, 1]
            done += 1

g["meshes"], g["nodes"] = meshes, nodes
g["scenes"], g["scene"] = [{"nodes": list(range(len(nodes)))}], 0
g["buffers"] = [{"byteLength": len(data)}]
j = json.dumps(g, separators=(",", ":")).encode()
j += b" " * (-len(j) % 4)
data += b"\0" * (-len(data) % 4)
with open(path, "wb") as f:
    f.write(struct.pack("<III", 0x46546C67, 2, 28 + len(j) + len(data)))
    f.write(struct.pack("<II", len(j), 0x4E4F534A) + j)
    f.write(struct.pack("<II", len(data), 0x004E4942) + data)
print("textured parts:", done)
