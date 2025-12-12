# Supported Conversions - Complete List

## Input Formats (6 formats)

The project supports **6 input formats**:

1. ✅ **STL** - Tested by you
2. ✅ **OBJ** - Tested by you
3. ✅ **FBX** - Tested by you
4. ✅ **PLY** - Just added
5. ⏳ **STP/STEP** - Not tested yet
6. ⏳ **IGES/IGS** - Not tested yet

## Output Formats

- **GLB** (binary, single file) - Default
- **GLTF** (text-based, separate files)

---

## Complete Conversion Matrix

| Input Format | Output Format | Status | Command Example |
|--------------|---------------|--------|-----------------|
| **STL** | GLB | ✅ Tested | `python server/convert.py stl "file.stl" "output.glb"` |
| **STL** | GLTF | ✅ Supported | `python server/convert.py stl "file.stl" "output.gltf"` |
| **OBJ** | GLB | ✅ Tested | `python server/convert.py obj "file.obj" "output.glb"` |
| **OBJ** | GLTF | ✅ Supported | `python server/convert.py obj "file.obj" "output.gltf"` |
| **FBX** | GLB | ✅ Tested | `python server/convert.py fbx "file.fbx" "output.glb"` |
| **FBX** | GLTF | ✅ Supported | `python server/convert.py fbx "file.fbx" "output.gltf"` |
| **PLY** | GLB | ✅ Supported | `python server/convert.py ply "file.ply" "output.glb"` |
| **PLY** | GLTF | ✅ Supported | `python server/convert.py ply "file.ply" "output.gltf"` |
| **STP/STEP** | GLB | ⏳ Not tested | `python server/convert.py stp "file.stp" "output.glb"` |
| **STP/STEP** | GLTF | ⏳ Not tested | `python server/convert.py stp "file.stp" "output.gltf"` |
| **IGES/IGS** | GLB | ⏳ Not tested | `python server/convert.py iges "file.igs" "output.glb"` |
| **IGES/IGS** | GLTF | ⏳ Not tested | `python server/convert.py iges "file.igs" "output.gltf"` |

---

## Format Details

### 1. STL (Stereolithography)
- **Extensions:** `.stl`
- **Type:** Mesh format (triangles only)
- **Textures:** ❌ No
- **Tested:** ✅ Yes
- **Command:** `python server/convert.py stl "file.stl" "output.glb"`

### 2. OBJ (Wavefront OBJ)
- **Extensions:** `.obj`
- **Type:** 3D model format
- **Textures:** ✅ Yes (via .mtl files)
- **Tested:** ✅ Yes
- **Command:** `python server/convert.py obj "file.obj" "output.glb"`

### 3. FBX (Filmbox)
- **Extensions:** `.fbx`
- **Type:** 3D model format
- **Textures:** ✅ Yes (embedded or external)
- **Tested:** ✅ Yes
- **Command:** `python server/convert.py fbx "file.fbx" "output.glb"`

### 4. STP/STEP (Standard for Exchange of Product Data)
- **Extensions:** `.stp`, `.step`
- **Type:** CAD format
- **Textures:** ❌ No
- **Tested:** ⏳ No (you have `test.stp` in assets)
- **Command:** `python server/convert.py stp "file.stp" "output.glb"`

### 4. PLY (Polygon File Format)
- **Extensions:** `.ply`
- **Type:** Mesh format (3D scanning format)
- **Textures:** ⚠️ Limited (vertex colors, sometimes texture coordinates)
- **Tested:** ✅ Just added
- **Command:** `python server/convert.py ply "file.ply" "output.glb"`

### 5. IGES/IGS (Initial Graphics Exchange Specification)
- **Extensions:** `.iges`, `.igs`
- **Type:** CAD format
- **Textures:** ❌ No
- **Tested:** ⏳ No (you have `test.igs` in assets)
- **Command:** `python server/convert.py iges "file.igs" "output.glb"`

---

## Test Commands for Untested Formats

### Test STP/STEP:
```powershell
python server/convert.py stp "assets/test.stp" "output_step.glb"
gltf-pipeline -i "output_step.glb" --stats
```

### Test PLY:
```powershell
python server/convert.py ply "assets/model.ply" "output_ply.glb"
gltf-pipeline -i "output_ply.glb" --stats
```

### Test IGES/IGS:
```powershell
python server/convert.py iges "assets/test.igs" "output_iges.glb"
gltf-pipeline -i "output_iges.glb" --stats
```

---

## Summary

**Total Supported Conversions:** 12 (6 input formats × 2 output formats)

**Tested by You:**
- ✅ STL → GLB
- ✅ OBJ → GLB
- ✅ FBX → GLB

**Not Yet Tested:**
- ⏳ STP/STEP → GLB
- ⏳ IGES/IGS → GLB

**Just Added:**
- ✅ PLY → GLB

**All formats support:**
- ✅ Draco compression (automatic)
- ✅ GLB output (binary)
- ✅ GLTF output (text-based)

---

## Notes

1. **STL, STP, IGES** are CAD/mesh formats (no textures)
2. **OBJ, FBX** are 3D model formats (support textures)
3. **STP and IGES** require pythonocc-core (already installed)
4. All conversions automatically apply **Draco compression** (unless disabled with `no-draco`)

