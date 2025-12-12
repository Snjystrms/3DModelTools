# Validation Guide - Pre and Post Conversion

## Available Validation Tools

### 1. **glTF Validator** (Official Khronos Tool)
- **Type**: Command-line and online
- **URL**: https://github.khronos.org/glTF-Validator/
- **Installation**: 
  ```powershell
  npm install -g gltf-validator
  ```
- **Usage**:
  ```powershell
  gltf-validator model.glb
  ```

### 2. **glTF Asset Auditor** (Khronos)
- **Type**: Web-based
- **URL**: https://www.khronos.org/gltf/gltf-asset-auditor/
- **Features**: Platform-specific validation profiles

### 3. **glTF Report** (Online)
- **Type**: Web-based
- **URL**: https://gltf.report/
- **Features**: File analysis and validation

### 4. **gltf-transform validate** (CLI)
- **Type**: Command-line
- **Usage**:
  ```powershell
  gltf-transform validate model.glb
  ```

---

## What Parameters Do They Validate?

### A. **GLTF Schema Validation** (Post-Conversion)

| Parameter | What It Checks | Tool |
|-----------|----------------|------|
| **JSON Schema** | Valid JSON structure, required fields | glTF Validator |
| **Asset Metadata** | Version, generator, copyright | glTF Validator |
| **Scene Structure** | Valid scene graph, node hierarchy | glTF Validator |
| **Buffer Validation** | Buffer size matches declared length | glTF Validator |
| **Accessor Validation** | Accessor bounds, types, component types | glTF Validator |
| **Image Validation** | Image format, size, MIME types | glTF Validator |
| **Material Validation** | Material properties, texture references | glTF Validator |
| **Extension Validation** | Extension declarations, required extensions | glTF Validator |
| **Animation Validation** | Animation channels, samplers | glTF Validator |
| **Skin Validation** | Joints, weights, inverse bind matrices | glTF Validator |

### B. **Geometry Validation** (Pre & Post-Conversion)

| Parameter | What It Checks | Tool | When |
|-----------|----------------|------|------|
| **Non-Manifold Edges** | Edges shared by >2 faces | Blender, Magenko | Pre & Post |
| **Degenerate Triangles** | Zero-area triangles | glTF Validator | Post |
| **Missing Normals** | Normals present and valid | glTF Validator | Post |
| **UV Issues** | UV coordinates valid, no overlaps | glTF Validator | Post |
| **Vertex Duplicates** | Duplicate vertices | glTF Validator | Post |
| **Face Orientation** | Consistent face winding | Blender | Pre & Post |
| **Holes/Gaps** | Missing faces, gaps in mesh | Blender | Pre & Post |
| **Self-Intersections** | Mesh self-intersections | Blender | Pre & Post |

### C. **Performance Validation** (Post-Conversion)

| Parameter | What It Checks | Tool |
|-----------|----------------|------|
| **Draw Calls** | Number of draw calls | gltf-pipeline --stats |
| **Texture Size** | Texture dimensions, file size | gltf-pipeline --stats |
| **Buffer Size** | Total buffer size | gltf-pipeline --stats |
| **Polygon Count** | Triangle/vertex counts | gltf-pipeline --stats |
| **File Size** | Total GLB file size | gltf-pipeline --stats |

---

## When to Run Validation?

### **Pre-Validation** (Before Conversion)

**Purpose**: Check source files (STL, OBJ, FBX, PLY) for issues before conversion

**What to Validate:**
- ✅ Geometry integrity (non-manifold edges, holes)
- ✅ File format correctness
- ✅ Basic structure (can file be read?)
- ✅ Texture references (for OBJ/FBX)

**Tools for Pre-Validation:**

#### For STL:
```powershell
# Basic check - file can be read
python stl_stats.py "model.stl"
```

#### For OBJ:
```powershell
# Basic check - file can be read
python obj_stats.py "model.obj"
```

#### For FBX:
```powershell
# Basic check - file can be read
python fbx_stats.py "model.fbx"
```

#### For PLY:
```powershell
# Basic check - file can be read
python ply_stats.py "model.ply"
```

**Pre-Validation Parameters:**
- File format validity
- Basic geometry structure
- File size
- Triangle/vertex counts
- Texture references (if applicable)

---

### **Post-Validation** (After Conversion)

**Purpose**: Verify GLB file conforms to glTF specification and is valid

**What to Validate:**
- ✅ GLTF schema compliance
- ✅ Buffer integrity
- ✅ Geometry correctness
- ✅ Material/texture references
- ✅ Extension support
- ✅ Performance metrics

**Tools for Post-Validation:**

#### 1. glTF Validator (Recommended):
```powershell
# Install
npm install -g gltf-validator

# Validate
gltf-validator model.glb
```

**Output includes:**
- Schema errors
- Buffer errors
- Accessor errors
- Image errors
- Extension errors
- Warnings

#### 2. gltf-transform validate:
```powershell
gltf-transform validate model.glb
```

#### 3. gltf-pipeline stats:
```powershell
gltf-pipeline -i model.glb --stats
```

**Output includes:**
- Buffer sizes
- Triangle/vertex counts
- Draw calls
- Texture counts
- Performance metrics

#### 4. Online Validation:
- Upload to https://gltf.report/
- Get detailed validation report

---

## Recommended Validation Workflow

### **Step 1: Pre-Validation (Source Files)**

```powershell
# STL
python stl_stats.py "assets/Dragon 2.5_stl.stl"

# OBJ
python obj_stats.py "assets/model.obj"

# FBX
python fbx_stats.py "assets/model.fbx"

# PLY
python ply_stats.py "assets/model.ply"
```

**Check for:**
- ✅ File can be read
- ✅ Basic geometry metrics
- ✅ File size reasonable

---

### **Step 2: Conversion**

```powershell
python server/convert.py stl "assets/Dragon 2.5_stl.stl" "output.glb" no-draco
```

---

### **Step 3: Post-Validation (GLB File)**

#### A. Basic Stats:
```powershell
gltf-pipeline -i "output.glb" --stats
```

#### B. Schema Validation:
```powershell
gltf-validator "output.glb"
```

#### C. Detailed Validation:
```powershell
gltf-transform validate "output.glb"
```

#### D. Online Validation:
- Upload to https://gltf.report/
- Get comprehensive report

---

## Validation Parameters Breakdown

### **Pre-Conversion Validation (Source Files)**

| Format | Validated Parameters | Tool |
|--------|---------------------|------|
| **STL** | File format, triangle count, vertex count, file size | `stl_stats.py` |
| **OBJ** | File format, vertices, faces, materials, textures | `obj_stats.py` |
| **FBX** | File format, geometry, textures, scene structure | `fbx_stats.py` |
| **PLY** | File format, vertices, faces, colors | `ply_stats.py` |

**What We Can Check:**
- ✅ File is readable
- ✅ Basic geometry metrics
- ✅ File size
- ✅ Format validity

**What We CAN'T Check (without specialized tools):**
- ❌ Non-manifold edges (need Blender/MeshLab)
- ❌ Self-intersections (need Blender)
- ❌ Holes/gaps (need Blender)
- ❌ UV issues (need Blender)

---

### **Post-Conversion Validation (GLB Files)**

| Validation Type | Parameters Checked | Tool |
|----------------|-------------------|------|
| **Schema** | JSON structure, required fields | glTF Validator |
| **Geometry** | Degenerate triangles, normals, UVs | glTF Validator |
| **Buffers** | Buffer size, data integrity | glTF Validator |
| **Accessors** | Accessor bounds, types | glTF Validator |
| **Images** | Image format, size, MIME types | glTF Validator |
| **Materials** | Material properties, texture refs | glTF Validator |
| **Extensions** | Extension declarations, usage | glTF Validator |
| **Performance** | Draw calls, file size, polygon count | gltf-pipeline --stats |

---

## Current Project Validation Status

### **Currently Implemented:**
- ✅ Basic file reading (via stats scripts)
- ✅ Geometry metrics extraction
- ✅ File size checking

### **Not Currently Implemented:**
- ❌ GLTF schema validation
- ❌ Geometry integrity checks (non-manifold, etc.)
- ❌ Buffer validation
- ❌ Extension validation
- ❌ Automated validation pipeline

---

## Best Practice: When to Validate

### **Pre-Validation:**
- ✅ **Before conversion** - Catch source file issues early
- ✅ **When receiving new files** - Verify file integrity
- ✅ **Before batch processing** - Filter out bad files

### **Post-Validation:**
- ✅ **After conversion** - Verify GLB is valid
- ✅ **After compression** - Ensure compression didn't break anything
- ✅ **After optimization** - Verify optimizations are valid
- ✅ **Before deployment** - Final quality check

---

## Validation Commands Summary

### **Pre-Validation (Source Files):**
```powershell
# STL
python stl_stats.py "input.stl"

# OBJ
python obj_stats.py "input.obj"

# FBX
python fbx_stats.py "input.fbx"

# PLY
python ply_stats.py "input.ply"
```

### **Post-Validation (GLB Files):**
```powershell
# Basic stats
gltf-pipeline -i "output.glb" --stats

# Schema validation (install first: npm install -g gltf-validator)
gltf-validator "output.glb"

# Detailed validation
gltf-transform validate "output.glb"

# Online validation
# Upload to: https://gltf.report/
```

---

## Recommendation

**For Your Workflow:**

1. **Pre-Validation**: Run stats scripts on source files before conversion
2. **Post-Validation**: 
   - Use `gltf-pipeline --stats` for basic metrics
   - Use `gltf-validator` for schema validation
   - Use online tools (gltf.report) for comprehensive reports

**For Validation Table:**
- **Pre-Validation**: Use stats from source file analysis
- **Post-Validation**: Use glTF Validator results + gltf-pipeline stats

This gives you complete validation coverage at both stages!

