# Quick Reference - Conversion & Compression

## Two Categories

### 1. CONVERSION (Format Change)
**What it does:**
- Changes file format: STL → GLB
- Extracts geometry (vertices, triangles)
- Creates web-friendly GLB structure
- **Does NOT reduce file size**

**Benefits:**
- ✅ Makes model viewable in web browsers
- ✅ Single file format (GLB)
- ✅ Standard format for 3D web

**Tools used:** Python + pythonocc-core

---

### 2. COMPRESSION (Size Reduction)
**What it does:**
- Reduces file size by 85-98%
- Compresses data (not geometry)
- Same triangle count, smaller file

**Two types:**

#### A. Draco Compression (Geometry)
- Compresses vertex positions, normals
- Reduces precision (32-bit → 11-bit)
- **Result:** 98% smaller file size

#### B. KTX2 Compression (Textures)
- Compresses texture images
- Reduces texture file size by 60-80%
- **Note:** Only works if model has textures

**Benefits:**
- ✅ Much smaller files (faster loading)
- ✅ Same visual quality
- ✅ Better web performance

**Tools used:** gltf-pipeline (Draco), gltf-transform (KTX2)

---

## Commands for Dragon Model

### Step 1: Conversion (STL → GLB)
```powershell
python server/convert.py stl "assets/Dragon 2.5_stl.stl" "output_dragon.glb"
```

### Step 2: Compression (Already done in Step 1)
*Draco compression is automatic during conversion*

**Optional - Additional texture compression (if model had textures):**
```powershell
gltf-transform optimize "output_dragon.glb" "output_dragon_compressed.glb" --texture-compress ktx2 --texture-size 1024
```
*Note: Dragon STL has no textures, so this won't do anything*

### Step 3: Statistics

**For STL file (input):**
```powershell
python stl_stats.py "assets/Dragon 2.5_stl.stl"
```

**For GLB file (output):**
```powershell
gltf-pipeline -i "output_dragon.glb" --stats
```

---

## Summary Table

| Operation | What Changes | File Size | Triangle Count |
|-----------|--------------|-----------|----------------|
| **Conversion** | Format only | Same | Same |
| **Draco Compression** | Data precision | 98% smaller | Same |
| **KTX2 Compression** | Texture images | 60-80% smaller | Same |

---

## Complete Workflow

```powershell
# 1. Convert STL to GLB (includes Draco compression)
python server/convert.py stl "assets/Dragon 2.5_stl.stl" "output_dragon.glb"

# 2. Check stats of original STL
python stl_stats.py "assets/Dragon 2.5_stl.stl"

# 3. Check stats of converted GLB
gltf-pipeline -i "output_dragon.glb" --stats
```

---

## What Happens

**Before:**
- File: STL format, 1.81 MB
- Triangles: 37,986
- Format: Not web-friendly

**After:**
- File: GLB format, 27 KB
- Triangles: 37,986 (same)
- Format: Web-friendly
- Size: 98.5% smaller

