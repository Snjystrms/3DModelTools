# Tools & Methods - Categories & Official Names Summary

## Quick Answers to Your Questions

---

## 1. DEDUPLICATION

**Q: In which category does it fall - Node.js or Python?**
- **Answer**: **Python** (currently implemented)
- **Can be both**: Yes, SHA-256 is available in both:
  - Python: `hashlib.sha256()` (built-in)
  - Node.js: `crypto.createHash('sha256')` (built-in)

**Q: What's this method called?**
- **Official Name**: **SHA-256** (Secure Hash Algorithm 256-bit)
- **Full Name**: Secure Hash Algorithm 256-bit
- **Standard**: FIPS 180-4 (NIST)

**Organization/Creators:**
- **NIST** (National Institute of Standards and Technology)
- Standardized in 2001, updated 2012

---

## 2. PRE-VALIDATION

**Q: What's the actual/official name for "Geometry (Pre)"?**
- **Official Name**: **"Geometry Validation"** or **"Pre-conversion Validation"**
- **Alternative**: "Source File Validation", "Input Geometry Validation"
- **Your Label**: "Geometry (Pre)" is acceptable but informal

**Q: In which category does it fall?**
- **Answer**: **Python**
- **Tools**: Custom Python scripts (`stl_stats.py`, `obj_stats.py`, `fbx_stats.py`, `ply_stats.py`)

**Organization/Creators:**
- **Project-specific** (custom implementation)
- Based on standard file format specifications

---

## 3. CONVERSION METHODS

### **3.1 FBX2glTF**

**Q: Official name, category, organization?**
- **Official Name**: **FBX2glTF** (FBX to glTF Converter)
- **Category**: **C++** (compiled binary executable)
- **Organization**: **Facebook (Meta)**
- **Repository**: https://github.com/facebookincubator/FBX2glTF
- **License**: BSD 3-Clause

---

### **3.2 stl2gltf**

**Q: Official name, category, organization?**
- **Official Name**: **stl2gltf** (custom implementation)
- **Category**: **Python** (custom script)
- **Organization**: **Project-specific** (this project)
- **Location**: `server/service/stl2gltf.py`

---

### **3.3 obj2gltf**

**Q: Official name, category, organization?**
- **Official Name**: **obj2gltf** (OBJ to glTF Converter)
- **Category**: **Node.js** (npm package)
- **Organization**: **Cesium** (Analytical Graphics, Inc.)
- **Repository**: https://github.com/CesiumGS/obj2gltf
- **License**: Apache 2.0
- **npm Package**: `obj2gltf`

---

### **3.4 ply2gltf**

**Q: Official name, category, organization?**
- **Official Name**: **ply2gltf** (custom implementation)
- **Category**: **Python** (custom script)
- **Organization**: **Project-specific** (this project)
- **Location**: `server/service/ply2gltf.py`

---

## 4. GEOMETRY COMPRESSION

### **4.1 Draco**

**Q: Official name, category, organization?**
- **Official Name**: **Draco** (Draco 3D Data Compression)
- **Category**: **C++** (library), used via **Node.js** (gltf-pipeline)
- **Organization**: **Google**
- **Repository**: https://github.com/google/draco
- **License**: Apache 2.0
- **glTF Extension**: KHR_draco_mesh_compression

---

### **4.2 Meshopt**

**Q: Is meshopt in our project?**
- **Answer**: **YES! ✅**
- **Official Name**: **Meshoptimizer** (Mesh Optimization Library)
- **Category**: **C++** (library), used via **Node.js** (gltf-transform)
- **Organization**: **Arseny Kapoulkine**
- **Repository**: https://github.com/zeux/meshoptimizer
- **License**: MIT
- **glTF Extension**: EXT_meshopt_compression

**How it's used:**
- Part of `gltf-transform optimize` pipeline
- Automatically applied when using `gltf-transform optimize`
- Provides alternative compression to Draco

---

## 5. TEXTURE COMPRESSION

### **5.1 WebP**

**Q: Official name, category, organization?**
- **Official Name**: **WebP** (Web Picture Format)
- **Category**: **C++** (library), used via **Node.js** (gltf-transform)
- **Organization**: **Google**
- **Repository**: https://github.com/webmproject/libwebp
- **License**: BSD-style

---

### **5.2 KTX2**

**Q: Official name, category, organization?**
- **Official Name**: **KTX2** (Khronos Texture 2.0) with **Basis Universal** compression
- **Category**: **C++** (library), used via **Node.js** (gltf-transform)
- **Organization**: 
  - **KTX Format**: Khronos Group
  - **Basis Compression**: Binomial LLC
- **Repository**: 
  - KTX: https://github.com/KhronosGroup/KTX-Software
  - Basis: https://github.com/BinomialLLC/basis_universal
- **License**: Apache 2.0

---

## 6. OPTIMIZATION

### **6.1 gltf-transform optimize**

**Q: Official name, category, organization?**
- **Official Name**: **gltf-transform** (glTF Transform - Optimization Pipeline)
- **Command**: `gltf-transform optimize`
- **Category**: **Node.js** (TypeScript, npm package)
- **Organization**: **Don McCurdy**
- **Repository**: https://github.com/donmccurdy/glTF-Transform
- **License**: MIT
- **npm Package**: `@gltf-transform/cli`

**What it does:**
- Comprehensive optimization pipeline
- Includes: deduplication, mesh welding, simplification, texture compression, meshopt

---

## 7. POST-VALIDATION

### **7.1 gltf-transform validate**

**Q: Official name, category, organization?**
- **Official Name**: **gltf-transform validate** (glTF Schema Validation)
- **Category**: **Node.js** (part of `@gltf-transform/cli`)
- **Organization**: **Don McCurdy**
- **Repository**: https://github.com/donmccurdy/glTF-Transform
- **License**: MIT

**What it validates:**
- GLTF 2.0 schema compliance
- Buffer, accessor, image, material validation

---

### **7.2 gltf-pipeline --stats**

**Q: Official name, category, organization?**
- **Official Name**: **gltf-pipeline** (glTF Pipeline - Statistics)
- **Command**: `gltf-pipeline --stats`
- **Category**: **Node.js** (npm package)
- **Organization**: **Cesium** (Analytical Graphics, Inc.)
- **Repository**: https://github.com/CesiumGS/gltf-pipeline
- **License**: Apache 2.0
- **npm Package**: `gltf-pipeline`

**What it provides:**
- Performance statistics
- Geometry metrics, file sizes, draw calls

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

## RECOMMENDATIONS FOR YOUR SHEETS

### **1. Deduplication Table:**
- **Method Name**: "SHA-256 Cryptographic Hash Function"
- **Category**: "Python (hashlib)"
- **Organization**: "NIST"

### **2. Pre-Validation Table:**
- **Validation Type**: Change "Geometry (Pre)" to **"Geometry Validation"** or **"Pre-conversion Validation"**
- **Category**: "Python (Custom Scripts)"
- **Organization**: "Project-specific"

### **3. Conversion Table:**
- **Conversion Method**: Use official names:
  - "FBX2glTF" (not "fbx2gltf")
  - "obj2gltf" (correct)
  - "stl2gltf" (custom, but acceptable)
  - "ply2gltf" (custom, but acceptable)

### **4. Compression Table:**
- **Geometry Compression Method**: 
  - "Draco" (Google)
  - "Meshopt" (Arseny Kapoulkine) - **Add this!**

### **5. Texture Compression Table:**
- **Texture Compression Method**:
  - "WebP" (Google)
  - "KTX2/Basis Universal" (Khronos Group/Binomial LLC)

### **6. Optimization Table:**
- **Optimization Method**: "gltf-transform optimize" (Don McCurdy)

### **7. Post-Validation Table:**
- **Validation Method**:
  - "gltf-transform validate" (Don McCurdy) - Schema Validation
  - "gltf-pipeline --stats" (Cesium) - Performance Statistics

---

## KEY FINDINGS

1. ✅ **Meshopt IS in the project** - Used via `gltf-transform optimize`
2. ✅ **SHA-256** - Official name is "Secure Hash Algorithm 256-bit"
3. ✅ **Pre-Validation** - Official name is "Geometry Validation"
4. ✅ **All tools have official names** - See table above
5. ✅ **Mixed languages** - Python for conversion, Node.js for compression/optimization

---

For complete details, see `OFFICIAL_TOOLS_REFERENCE.md`

