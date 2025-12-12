# Official Tools & Methods Reference

## Complete Reference for All Tools, Methods, and Organizations

---

## 1. DEDUPLICATION

### **Method Name:**
- **Official Name**: SHA-256 Cryptographic Hash Function
- **Full Name**: Secure Hash Algorithm 256-bit
- **Standard**: FIPS 180-4 (NIST)

### **Category:**
- **Language**: Python (built-in `hashlib` module)
- **Can be used in**: Both Python and Node.js (Node.js has `crypto` module)

### **Organization/Creators:**
- **Created by**: National Institute of Standards and Technology (NIST)
- **Standardized**: 2001 (FIPS 180-2), updated 2012 (FIPS 180-4)
- **Implementation**: Python standard library (no external dependency)

### **Usage in Project:**
- Python `hashlib.sha256()` for file hashing
- Used for deduplication (Step 1: Raw File, Step 2: Optimized GLB)

---

## 2. PRE-VALIDATION

### **Validation Type:**
- **Official Name**: "Geometry Validation" or "Pre-conversion Validation"
- **Alternative Names**: "Source File Validation", "Input Validation"
- **Your Label**: "Geometry (Pre)" is acceptable but informal

### **Category:**
- **Language**: Python (custom scripts)
- **Tools Used**:
  - `stl_stats.py` - Custom Python script
  - `obj_stats.py` - Custom Python script
  - `fbx_stats.py` - Custom Python script (uses temporary GLB conversion)
  - `ply_stats.py` - Custom Python script

### **Organization/Creators:**
- **Created by**: Project-specific (custom implementation)
- **Based on**: Standard file format specifications (STL, OBJ, FBX, PLY)

### **What It Validates:**
- File format validity
- Geometry metrics (triangles, vertices)
- File size
- Basic structure integrity

---

## 3. CONVERSION METHODS

### **3.1 FBX2glTF**

**Official Name:**
- **Tool Name**: FBX2glTF
- **Full Name**: FBX to glTF Converter

**Category:**
- **Language**: C++ (compiled executable)
- **Type**: Standalone binary tool

**Organization/Creators:**
- **Created by**: Facebook (Meta)
- **Repository**: https://github.com/facebookincubator/FBX2glTF
- **License**: BSD 3-Clause
- **Status**: Actively maintained by Meta

**Usage:**
- Converts FBX files to glTF/GLB format
- Supports textures, materials, animations
- Command: `fbx2gltf.exe -i input.fbx -o output.glb -b`

---

### **3.2 stl2gltf**

**Official Name:**
- **Tool Name**: stl2gltf (custom implementation)
- **Full Name**: STL to glTF Converter

**Category:**
- **Language**: Python (custom implementation)
- **Type**: Custom Python script

**Organization/Creators:**
- **Created by**: Project-specific (this project)
- **Location**: `server/service/stl2gltf.py`
- **Based on**: glTF 2.0 specification

**Usage:**
- Converts STL files to glTF/GLB format
- Handles binary and ASCII STL
- Includes vertex deduplication

---

### **3.3 obj2gltf**

**Official Name:**
- **Tool Name**: obj2gltf
- **Full Name**: OBJ to glTF Converter

**Category:**
- **Language**: Node.js (JavaScript)
- **Type**: npm package

**Organization/Creators:**
- **Created by**: Cesium (Analytical Graphics, Inc.)
- **Repository**: https://github.com/CesiumGS/obj2gltf
- **License**: Apache 2.0
- **npm Package**: `obj2gltf`
- **Status**: Maintained by Cesium team

**Usage:**
- Converts OBJ files to glTF/GLB format
- Supports materials and textures
- Command: `obj2gltf -i input.obj -o output.glb -b`

---

### **3.4 ply2gltf**

**Official Name:**
- **Tool Name**: ply2gltf (custom implementation)
- **Full Name**: PLY to glTF Converter

**Category:**
- **Language**: Python (custom implementation)
- **Type**: Custom Python script

**Organization/Creators:**
- **Created by**: Project-specific (this project)
- **Location**: `server/service/ply2gltf.py`
- **Based on**: glTF 2.0 specification

**Usage:**
- Converts PLY files to glTF/GLB format
- Handles ASCII and binary PLY
- Includes vertex deduplication

---

## 4. GEOMETRY COMPRESSION

### **4.1 Draco**

**Official Name:**
- **Tool Name**: Draco
- **Full Name**: Draco 3D Data Compression

**Category:**
- **Language**: C++ (library), Node.js (wrapper)
- **Type**: Compression library/algorithm

**Organization/Creators:**
- **Created by**: Google
- **Repository**: https://github.com/google/draco
- **License**: Apache 2.0
- **Status**: Actively maintained by Google
- **glTF Extension**: KHR_draco_mesh_compression

**Usage:**
- Compresses 3D mesh geometry
- Reduces vertex positions, normals, UVs, colors
- Used via `gltf-pipeline` (Node.js tool)
- Command: `gltf-pipeline -i input.glb -o output.glb -d -b`

**Compression Method:**
- Quantization (32-bit float → 11-bit integer for positions)
- Entropy encoding
- Lossy compression (precision reduction, not geometry reduction)

---

### **4.2 Meshopt (EXT_meshopt_compression)**

**Official Name:**
- **Tool Name**: Meshoptimizer
- **Full Name**: Mesh Optimization Library

**Category:**
- **Language**: C++ (library), Node.js (via gltf-transform)
- **Type**: Compression/optimization library

**Organization/Creators:**
- **Created by**: Arseny Kapoulkine
- **Repository**: https://github.com/zeux/meshoptimizer
- **License**: MIT
- **glTF Extension**: EXT_meshopt_compression
- **Status**: Actively maintained

**Usage in Project:**
- ✅ **YES, it's used in the project!**
- Used via `gltf-transform optimize` command
- Automatically applied when using `gltf-transform optimize`
- Provides lossless compression alternative to Draco

**When It's Used:**
- Part of `gltf-transform optimize` pipeline
- Applied after other optimizations
- Can replace Draco compression in some cases

---

## 5. TEXTURE COMPRESSION

### **5.1 WebP**

**Official Name:**
- **Format Name**: WebP
- **Full Name**: Web Picture Format

**Category:**
- **Language**: C++ (library), Node.js (via gltf-transform)
- **Type**: Image compression format

**Organization/Creators:**
- **Created by**: Google
- **Repository**: https://github.com/webmproject/libwebp
- **License**: BSD-style
- **Status**: Actively maintained by Google

**Usage:**
- Compresses texture images
- Used via `gltf-transform optimize`
- Command: `gltf-transform optimize input.glb output.glb --texture-compress webp`

**Compression:**
- Lossy compression (adjustable quality)
- Typically 30-50% file size reduction
- Good browser support

---

### **5.2 KTX2 / Basis Universal**

**Official Name:**
- **Format Name**: KTX2 (Khronos Texture 2.0)
- **Compression**: Basis Universal
- **Full Name**: Khronos Texture Format 2.0 with Basis Universal Compression

**Category:**
- **Language**: C++ (library), Node.js (via gltf-transform)
- **Type**: GPU-optimized texture format

**Organization/Creators:**
- **Created by**: Khronos Group (KTX format), Binomial LLC (Basis Universal)
- **Repository**: 
  - KTX: https://github.com/KhronosGroup/KTX-Software
  - Basis: https://github.com/BinomialLLC/basis_universal
- **License**: Apache 2.0 (KTX), Apache 2.0 (Basis)
- **Status**: Actively maintained

**Usage:**
- Compresses textures for GPU
- Used via `gltf-transform optimize`
- Command: `gltf-transform optimize input.glb output.glb --texture-compress ktx2`
- Requires KTX-Software installation

**Compression:**
- Lossy compression
- Typically 20-40% file size reduction
- GPU-optimized (better performance)

---

## 6. OPTIMIZATION

### **6.1 gltf-transform optimize**

**Official Name:**
- **Tool Name**: gltf-transform
- **Command**: `gltf-transform optimize`
- **Full Name**: glTF Transform - Optimization Pipeline

**Category:**
- **Language**: Node.js (TypeScript)
- **Type**: npm package / CLI tool

**Organization/Creators:**
- **Created by**: Don McCurdy
- **Repository**: https://github.com/donmccurdy/glTF-Transform
- **License**: MIT
- **npm Package**: `@gltf-transform/cli`
- **Status**: Actively maintained

**What It Does:**
- Comprehensive optimization pipeline
- Includes: deduplication, mesh welding, simplification, texture compression, meshopt
- Multiple optimization steps in one command

**Optimization Steps:**
1. Deduplication (vertices, textures, materials)
2. Instance optimization
3. Palette optimization
4. Scene flattening
5. Mesh joining
6. Vertex welding
7. Mesh simplification
8. Texture resampling
9. Scene pruning
10. Sparse accessor optimization
11. Texture compression (WebP/KTX2)
12. Meshopt compression

**Usage:**
```bash
gltf-transform optimize input.glb output.glb --texture-compress webp
```

---

## 7. POST-VALIDATION

### **7.1 gltf-transform validate**

**Official Name:**
- **Tool Name**: gltf-transform validate
- **Full Name**: glTF Transform - Schema Validation

**Category:**
- **Language**: Node.js (TypeScript)
- **Type**: Part of `@gltf-transform/cli` package

**Organization/Creators:**
- **Created by**: Don McCurdy
- **Repository**: https://github.com/donmccurdy/glTF-Transform
- **License**: MIT
- **Status**: Actively maintained

**What It Validates:**
- GLTF 2.0 schema compliance
- Buffer validation
- Accessor validation
- Image validation
- Material validation
- Extension validation
- Scene graph validation

**Usage:**
```bash
gltf-transform validate input.glb
```

**Output:**
- Errors: Schema violations, invalid data
- Warnings: Non-critical issues
- Info: Extension info, unused resources

---

### **7.2 gltf-pipeline --stats**

**Official Name:**
- **Tool Name**: gltf-pipeline
- **Command**: `gltf-pipeline --stats`
- **Full Name**: glTF Pipeline - Statistics

**Category:**
- **Language**: Node.js (JavaScript)
- **Type**: npm package / CLI tool

**Organization/Creators:**
- **Created by**: Cesium (Analytical Graphics, Inc.)
- **Repository**: https://github.com/CesiumGS/gltf-pipeline
- **License**: Apache 2.0
- **npm Package**: `gltf-pipeline`
- **Status**: Maintained by Cesium team

**What It Provides:**
- Performance statistics
- Geometry metrics (triangles, vertices)
- File size information
- Buffer sizes
- Draw call count
- Scene structure (nodes, meshes, materials)

**Usage:**
```bash
gltf-pipeline -i input.glb --stats
```

**Output:**
- Draw calls
- File size
- Triangle count
- Buffer size
- Node/mesh/material counts

---

## SUMMARY TABLE

| Operation | Tool/Method | Official Name | Category | Organization | License |
|-----------|-------------|---------------|----------|--------------|---------|
| **Deduplication** | SHA-256 | Secure Hash Algorithm 256-bit | Python (built-in) | NIST | Public Domain |
| **Pre-Validation** | Custom scripts | Geometry Validation | Python | Project-specific | - |
| **FBX Conversion** | FBX2glTF | FBX to glTF Converter | C++ (binary) | Facebook/Meta | BSD 3-Clause |
| **STL Conversion** | stl2gltf | STL to glTF Converter | Python | Project-specific | - |
| **OBJ Conversion** | obj2gltf | OBJ to glTF Converter | Node.js | Cesium | Apache 2.0 |
| **PLY Conversion** | ply2gltf | PLY to glTF Converter | Python | Project-specific | - |
| **Geometry Compression** | Draco | Draco 3D Data Compression | C++/Node.js | Google | Apache 2.0 |
| **Geometry Compression** | Meshopt | Meshoptimizer | C++/Node.js | Arseny Kapoulkine | MIT |
| **Texture Compression** | WebP | Web Picture Format | C++/Node.js | Google | BSD-style |
| **Texture Compression** | KTX2 | Khronos Texture 2.0 | C++/Node.js | Khronos Group | Apache 2.0 |
| **Optimization** | gltf-transform | glTF Transform | Node.js | Don McCurdy | MIT |
| **Post-Validation (Schema)** | gltf-transform validate | glTF Schema Validation | Node.js | Don McCurdy | MIT |
| **Post-Validation (Stats)** | gltf-pipeline --stats | glTF Pipeline Statistics | Node.js | Cesium | Apache 2.0 |

---

## NOTES

### **Meshopt in Project:**
✅ **YES** - Meshopt is used in the project via `gltf-transform optimize`. It's part of the optimization pipeline and provides an alternative compression method to Draco.

### **Pre-Validation Official Name:**
- "Geometry Validation" or "Pre-conversion Validation" are more formal terms
- "Geometry (Pre)" is acceptable but informal
- Consider using "Source File Validation" or "Input Geometry Validation"

### **Deduplication:**
- SHA-256 is a standard cryptographic hash function
- Can be used in both Python (`hashlib`) and Node.js (`crypto`)
- Current implementation uses Python

### **Language Distribution:**
- **Python**: Deduplication, Pre-validation, STL/PLY conversion
- **Node.js**: OBJ conversion, Compression (Draco), Texture compression, Optimization, Post-validation
- **C++ (Binary)**: FBX conversion

---

## REFERENCES

1. **SHA-256**: https://csrc.nist.gov/publications/detail/fips/180/4/final
2. **FBX2glTF**: https://github.com/facebookincubator/FBX2glTF
3. **obj2gltf**: https://github.com/CesiumGS/obj2gltf
4. **Draco**: https://github.com/google/draco
5. **Meshopt**: https://github.com/zeux/meshoptimizer
6. **WebP**: https://developers.google.com/speed/webp
7. **KTX2**: https://www.khronos.org/ktx/
8. **gltf-transform**: https://github.com/donmccurdy/glTF-Transform
9. **gltf-pipeline**: https://github.com/CesiumGS/gltf-pipeline

