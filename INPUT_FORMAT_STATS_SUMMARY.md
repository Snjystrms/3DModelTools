# Input Format Statistics Extraction - Summary

## Available Tools

### ✅ STL Files
**Tool:** `stl_stats.py` (already created)
```powershell
python stl_stats.py "assets/Dragon 2.5_stl.stl"
```
**Extracts:**
- Triangles
- Vertices (total & unique)
- Vertex reuse %
- File size

---

### ✅ OBJ Files
**Tool:** `obj_stats.py` (just created)
```powershell
python obj_stats.py "assets/E 45 Aircraft_obj.obj"
```
**Extracts:**
- Vertices (total & unique)
- Texture coordinates
- Normals
- Faces (triangles, quads, n-gons)
- Materials (from .mtl file)
- Objects & groups
- Vertex reuse %

---

### ⚠️ FBX Files
**Tool:** `fbx_stats.py` (just created)
```powershell
python fbx_stats.py "assets/Samba Dancing.fbx"
```
**How it works:**
- Temporarily converts FBX → GLB
- Extracts stats from GLB
- Deletes temp file
- Returns stats

**Extracts:**
- Triangles
- Vertices (estimated)
- Draw calls
- Meshes
- Nodes
- Materials
- Textures
- Animations

**Note:** FBX is proprietary, so this is the best workaround.

---

### ❌ STP/STEP Files
**Status:** Need to create (uses pythonocc-core)
**Complexity:** High (requires CAD library)

---

### ❌ IGES Files
**Status:** Need to create (uses pythonocc-core)
**Complexity:** High (requires CAD library)

---

### ❌ PLY Files
**Status:** Can create (text-based, easy to parse)
**Complexity:** Low

---

## Quick Reference Commands

| Format | Command | Status |
|--------|---------|--------|
| **STL** | `python stl_stats.py "file.stl"` | ✅ Ready |
| **OBJ** | `python obj_stats.py "file.obj"` | ✅ Ready |
| **FBX** | `python fbx_stats.py "file.fbx"` | ✅ Ready |
| **STP** | Need to create | ⏳ TODO |
| **IGES** | Need to create | ⏳ TODO |
| **PLY** | Need to create | ⏳ TODO |

---

## For Your Comparison Table

### Input Format Stats (Before Conversion)

Use these tools to get input stats:

1. **STL**: `python stl_stats.py "file.stl"`
2. **OBJ**: `python obj_stats.py "file.obj"`
3. **FBX**: `python fbx_stats.py "file.fbx"`

### Output Format Stats (After Conversion)

Use this for output stats:

```powershell
gltf-pipeline -i "output.glb" --stats
```

---

## Example Workflow

```powershell
# 1. Get input stats
python obj_stats.py "assets/E 45 Aircraft_obj.obj"

# 2. Convert
python server/convert.py obj "assets/E 45 Aircraft_obj.obj" "output.glb"

# 3. Get output stats
gltf-pipeline -i "output.glb" --stats

# 4. Compare in your table!
```

---

## What You Can Compare

| Metric | Input (STL/OBJ/FBX) | Output (GLB) | Changes? |
|--------|---------------------|--------------|----------|
| **Triangles** | ✅ Yes | ✅ Yes | ❌ Same |
| **Vertices** | ✅ Yes | ✅ Yes | ❌ Same |
| **Unique Vertices** | ✅ Yes (STL/OBJ) | ⚠️ Estimated | ⚠️ May differ |
| **Vertex Reuse** | ✅ Yes (STL/OBJ) | ⚠️ Calculated | ⚠️ May differ |
| **Textures** | ✅ Yes (OBJ/FBX) | ✅ Yes | ❌ Same |
| **Materials** | ✅ Yes (OBJ/FBX) | ✅ Yes | ❌ Same |
| **Draw Calls** | ❌ No | ✅ Yes | ✅ New metric |
| **Meshes** | ⚠️ Limited | ✅ Yes | ✅ New metric |
| **Nodes** | ⚠️ Limited | ✅ Yes | ✅ New metric |

---

## Notes

1. **FBX stats** are extracted via temporary conversion (workaround)
2. **STL/OBJ** can be parsed directly (text/binary formats)
3. **STP/IGES** require CAD library (pythonocc-core)
4. **Triangle/vertex counts** should match between input and output
5. **GLB adds new metrics** (draw calls, nodes, etc.) not in input formats

