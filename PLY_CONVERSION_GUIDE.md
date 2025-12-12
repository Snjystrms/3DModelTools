# PLY to GLB Conversion Guide

## PLY Format Support Added! ✅

PLY (Polygon File Format) conversion has been added to the project.

---

## PLY Format Details

- **Extensions:** `.ply`
- **Type:** Mesh format (commonly used for 3D scanning)
- **Textures:** ⚠️ Limited support (vertex colors, sometimes texture coordinates)
- **Format:** ASCII or Binary
- **Features:** Can include vertex colors, normals, texture coordinates

---

## Conversion Commands

### Basic Conversion (with Draco compression):
```powershell
python server/convert.py ply "assets/model.ply" "output_ply.glb"
```

### Conversion WITHOUT Draco (for separate compression):
```powershell
python server/convert.py ply "assets/model.ply" "output_ply_uncompressed.glb" no-draco
```

### Output as GLTF (text-based):
```powershell
python server/convert.py ply "assets/model.ply" "output_ply.gltf"
```

---

## Statistics Commands

### Get PLY File Stats:
```powershell
python ply_stats.py "assets/model.ply"
```

### Get GLB Output Stats:
```powershell
gltf-pipeline -i "output_ply.glb" --stats
```

---

## What PLY Stats Tool Shows

- File size
- Format (ASCII or Binary)
- Vertices (total & unique)
- Vertex reuse percentage
- Faces
- Triangles (calculated)
- Properties:
  - Has colors
  - Has normals
  - Has texture coordinates

---

## Complete Workflow

```powershell
# 1. Activate conda environment
& C:\Users\Admin\Miniconda3\Scripts\activate.bat 3d-model-convert-to-gltf-pythonocc

# 2. Get PLY stats
python ply_stats.py "assets/model.ply"

# 3. Convert PLY to GLB (with Draco)
python server/convert.py ply "assets/model.ply" "output_ply.glb"

# 4. Get GLB stats
gltf-pipeline -i "output_ply.glb" --stats
```

---

## PLY Format Notes

### Supported PLY Features:
- ✅ Vertices (x, y, z)
- ✅ Faces (triangles, quads, n-gons - triangulated automatically)
- ✅ Vertex colors (if present)
- ✅ Normals (if present)
- ⚠️ Texture coordinates (basic support)

### Not Supported:
- ❌ Complex material definitions
- ❌ Embedded textures (only vertex colors)

---

## Comparison with Other Formats

| Format | Type | Textures | Colors | PLY Similar To |
|--------|------|----------|--------|----------------|
| **PLY** | Mesh | Limited | ✅ Vertex colors | Similar to STL |
| **STL** | Mesh | ❌ No | ❌ No | Basic mesh |
| **OBJ** | 3D Model | ✅ Yes | ✅ Materials | More features |

---

## Example Usage

```powershell
# Convert PLY file
python server/convert.py ply "scan_data.ply" "output.glb"

# Check results
gltf-pipeline -i "output.glb" --stats
```

---

## Updated Supported Formats

The project now supports **6 input formats**:
1. ✅ STL
2. ✅ OBJ
3. ✅ FBX
4. ✅ **PLY** (NEW!)
5. ⏳ STP/STEP
6. ⏳ IGES/IGS

