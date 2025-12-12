# 3D Model Conversion & Processing Pipeline

A comprehensive tool for converting 3D models (STL, OBJ, FBX, PLY) to GLB/GLTF format with compression, optimization, and validation.

## Quick Start

### Installation

```bash
# Install Node.js tools
npm install -g @gltf-transform/cli gltf-pipeline obj2gltf

# Install Python dependencies
pip install -r server/requirements.txt

# For KTX2 compression (optional)
# Download KTX-Software from: https://github.com/KhronosGroup/KTX-Software/releases
# Add to PATH: C:\KTX-Software-4.3.0\bin
```

---

## Commands by Purpose

### 🔥 Recently Used Commands

#### File Hashing (Deduplication)
```bash
# Generate SHA-256 hash of a file
python -c "from server.service.hash_utils import get_file_hash; print(get_file_hash('path/to/file.fbx'))"
```

#### Conversion (No Compression)
```bash
# STL to GLB (no Draco)
python server/convert.py stl "assets/Dragon 2.5_stl.stl" "dragonstl.glb"

# FBX to GLB (no Draco)
fbx2gltf -i "assets/fbx/Dragon 2.5_fbx.fbx" -o "dragon_fbx.glb" -b

# OBJ to GLB (no Draco)
obj2gltf -i "assets/obj/Wolf_obj.obj" -o "wolf_obj.glb" -b

# PLY to GLB (no Draco)
python server/service/ply2gltf.py "assets/ply/Dragon 2.5_ply.ply" "dragon_ply.glb"
```

#### Geometry Compression
```bash
# Draco compression
gltf-pipeline -i "input.glb" -o "output.glb" -d -b

# Meshopt compression (via optimize)
gltf-transform optimize "input.glb" "output.glb"
```

#### Texture Compression
```bash
# WebP compression
gltf-transform optimize "input.glb" "output.glb" --texture-compress webp

# KTX2 compression (requires KTX-Software)
gltf-transform optimize "input.glb" "output.glb" --texture-compress ktx2
```

#### Optimization
```bash
# Full optimization pipeline
gltf-transform optimize "input.glb" "output.glb"

# Optimization without compression
gltf-transform optimize "input.glb" "output.glb" --compress false
```

#### Validation
```bash
# Pre-validation (STL)
python stl_stats.py "assets/Dragon 2.5_stl.stl"

# Pre-validation (FBX)
python fbx_stats.py "assets/fbx/Dragon 2.5_fbx.fbx"

# Pre-validation (PLY)
python ply_stats.py "assets/ply/Dragon 2.5_ply.ply"

# Pre-validation (OBJ)
python obj_stats.py "assets/obj/Wolf_obj.obj"

# Post-validation - Schema
gltf-transform validate "output.glb"

# Post-validation - Performance Stats
gltf-pipeline -i "output.glb" --stats
```

---

### 📋 All Available Commands

#### 1. Format Conversion

**STL to GLB/GLTF**
```bash
# With Draco (default)
python server/convert.py stl "input.stl" "output.glb"

# Without Draco
python server/convert.py stl "input.stl" "output.glb" --no-draco
```

**FBX to GLB/GLTF**
```bash
# With Draco
fbx2gltf -i "input.fbx" -o "output.glb" -d -b

# Without Draco
fbx2gltf -i "input.fbx" -o "output.glb" -b
```

**OBJ to GLB/GLTF**
```bash
# With Draco
obj2gltf -i "input.obj" -o "output.glb" -b
# Then: gltf-pipeline -i "output.glb" -o "output-draco.glb" -d -b

# Without Draco
obj2gltf -i "input.obj" -o "output.glb" -b
```

**PLY to GLB/GLTF**
```bash
# Python conversion
python server/service/ply2gltf.py "input.ply" "output.glb"
```

---

#### 2. Geometry Compression

**Draco Compression**
```bash
# Basic Draco compression
gltf-pipeline -i "input.glb" -o "output.glb" -d -b

# With compression level (0-10, default 7)
gltf-pipeline -i "input.glb" -o "output.glb" -d -b --draco.compressionLevel 10
```

**Meshopt Compression**
```bash
# Via gltf-transform optimize (includes meshopt)
gltf-transform optimize "input.glb" "output.glb"

# Without other optimizations (meshopt only)
gltf-transform optimize "input.glb" "output.glb" --simplify false --texture-compress none
```

---

#### 3. Texture Compression

**WebP Compression**
```bash
# Basic WebP compression
gltf-transform optimize "input.glb" "output.glb" --texture-compress webp

# With quality setting (0-100, default 85)
gltf-transform optimize "input.glb" "output.glb" --texture-compress webp --texture-quality 90

# With texture resizing
gltf-transform optimize "input.glb" "output.glb" --texture-compress webp --texture-size 1024
```

**KTX2 Compression**
```bash
# Basic KTX2 compression (requires KTX-Software)
gltf-transform optimize "input.glb" "output.glb" --texture-compress ktx2

# With quality setting (high/medium/low)
gltf-transform optimize "input.glb" "output.glb" --texture-compress ktx2 --texture-quality high

# With texture resizing
gltf-transform optimize "input.glb" "output.glb" --texture-compress ktx2 --texture-size 1024
```

**Texture Resizing Only**
```bash
gltf-transform resize "input.glb" "output.glb" --texture-size 1024
```

---

#### 4. Optimization

**Full Optimization Pipeline**
```bash
# All optimizations enabled
gltf-transform optimize "input.glb" "output.glb"
```

**Selective Optimization**
```bash
# Without compression
gltf-transform optimize "input.glb" "output.glb" --compress false

# Without texture compression
gltf-transform optimize "input.glb" "output.glb" --texture-compress none

# Without simplification
gltf-transform optimize "input.glb" "output.glb" --simplify false

# Only specific operations
gltf-transform optimize "input.glb" "output.glb" --simplify false --texture-compress none --compress false
```

---

#### 5. Pre-Validation (Source Files)

**STL File Statistics**
```bash
python stl_stats.py "input.stl"
```

**FBX File Statistics**
```bash
python fbx_stats.py "input.fbx"
```

**PLY File Statistics**
```bash
python ply_stats.py "input.ply"
```

**OBJ File Statistics**
```bash
python obj_stats.py "input.obj"
```

---

#### 6. Post-Validation (GLB/GLTF Files)

**Schema Validation**
```bash
# Basic validation
gltf-transform validate "input.glb"

# Detailed validation
gltf-validator "input.glb" --detailed
```

**Performance Statistics**
```bash
# Basic stats
gltf-pipeline -i "input.glb" --stats

# Detailed inspection
gltf-transform inspect "input.glb"
```

---

#### 7. Deduplication

**File Hashing**
```bash
# Python script
python -c "from server.service.hash_utils import get_file_hash; print(get_file_hash('path/to/file.fbx'))"

# Or use in Python code
from server.service.hash_utils import get_file_hash
file_hash = get_file_hash("path/to/file.fbx")
```

**Hash Storage (Deduplication)**
```python
from server.service.hash_storage import HashStorage

# Initialize
storage = HashStorage()

# Check raw file hash (Step 1)
raw_hash = get_file_hash("input.fbx")
existing = storage.check_raw_file_hash(raw_hash)
if existing:
    print(f"Found existing GLB: {existing['glb_path']}")

# Store raw file hash
storage.store_raw_file_hash(raw_hash, "output.glb", "fbx", file_size)

# Check optimized GLB hash (Step 2)
opt_hash = get_file_hash("optimized.glb")
existing_opt = storage.check_optimized_glb_hash(opt_hash)
if existing_opt:
    print(f"Found existing optimized GLB: {existing_opt['glb_path']}")

# Store optimized GLB hash
storage.store_optimized_glb_hash(opt_hash, "optimized.glb", file_size, triangles, vertices, textures)
```

---

## Complete Workflow Examples

### Example 1: STL to Optimized GLB
```bash
# 1. Pre-validation
python stl_stats.py "assets/Dragon 2.5_stl.stl"

# 2. Conversion (no Draco)
python server/convert.py stl "assets/Dragon 2.5_stl.stl" "dragonstl.glb"

# 3. Draco compression
gltf-pipeline -i "dragonstl.glb" -o "dragonstl-draco.glb" -d -b

# 4. Optimization
gltf-transform optimize "dragonstl-draco.glb" "dragonstl-draco-optimized.glb"

# 5. Post-validation
gltf-transform validate "dragonstl-draco-optimized.glb"
gltf-pipeline -i "dragonstl-draco-optimized.glb" --stats
```

### Example 2: FBX with Textures to Optimized GLB
```bash
# 1. Pre-validation
python fbx_stats.py "assets/fbx/Dragon 2.5_fbx.fbx"

# 2. Conversion (no Draco)
fbx2gltf -i "assets/fbx/Dragon 2.5_fbx.fbx" -o "dragon_fbx.glb" -b

# 3. Draco compression
gltf-pipeline -i "dragon_fbx.glb" -o "dragon_fbx-draco.glb" -d -b

# 4. Texture compression (WebP)
gltf-transform optimize "dragon_fbx-draco.glb" "dragon_fbx-draco-webp.glb" --texture-compress webp

# 5. Optimization
gltf-transform optimize "dragon_fbx-draco-webp.glb" "dragon_fbx-draco-webp-optimized.glb"

# 6. Post-validation
gltf-transform validate "dragon_fbx-draco-webp-optimized.glb"
gltf-pipeline -i "dragon_fbx-draco-webp-optimized.glb" --stats
```

### Example 3: OBJ with Meshopt (No Draco)
```bash
# 1. Pre-validation
python obj_stats.py "assets/obj/Wolf_obj.obj"

# 2. Conversion (no Draco)
obj2gltf -i "assets/obj/Wolf_obj.obj" -o "wolf_obj.glb" -b

# 3. Meshopt compression (via optimize)
gltf-transform optimize "wolf_obj.glb" "wolf_obj-meshopt.glb"

# 4. Texture compression (KTX2)
gltf-transform optimize "wolf_obj-meshopt.glb" "wolf_obj-meshopt-ktx2.glb" --texture-compress ktx2

# 5. Optimization
gltf-transform optimize "wolf_obj-meshopt-ktx2.glb" "wolf_obj-meshopt-ktx2-optimized.glb"

# 6. Post-validation
gltf-transform validate "wolf_obj-meshopt-ktx2-optimized.glb"
gltf-pipeline -i "wolf_obj-meshopt-ktx2-optimized.glb" --stats
```

---

## Project Structure

```
3d-model-convert-to-gltf/
├── assets/              # Test model files
├── server/              # Server code
│   ├── convert.py       # Main conversion script
│   ├── service/         # Service modules
│   │   ├── Convert.py   # Format converters
│   │   ├── GltfPipeline.py  # Draco compression
│   │   ├── hash_utils.py    # SHA-256 hashing
│   │   └── hash_storage.py  # Deduplication storage
│   └── rpc_server.py    # gRPC server
├── stl_stats.py         # STL pre-validation
├── fbx_stats.py         # FBX pre-validation
├── ply_stats.py         # PLY pre-validation
└── obj_stats.py         # OBJ pre-validation
```

---

## Supported Formats

**Input Formats:**
- STL (binary/ASCII)
- OBJ (with MTL materials)
- FBX (binary/ASCII)
- PLY (ASCII/binary)

**Output Formats:**
- GLB (binary, single file)
- GLTF (text-based, with .bin)

---

## Compression Methods

**Geometry Compression:**
- **Draco**: Lossy, high compression (85-98% reduction)
- **Meshopt**: Lossless, moderate compression

**Texture Compression:**
- **WebP**: Good compression, wide browser support
- **KTX2**: Better compression, requires KTX-Software

---

## Tools Used

- **stl2gltf**: STL conversion (Python)
- **fbx2gltf**: FBX conversion (C++ binary)
- **obj2gltf**: OBJ conversion (Node.js)
- **ply2gltf**: PLY conversion (Python)
- **gltf-pipeline**: Draco compression, stats (Node.js)
- **gltf-transform**: Optimization, validation, texture compression (Node.js)
- **SHA-256**: File hashing for deduplication (Python hashlib)

---

## License

Apache License, Version 2.0

---

## Additional Documentation

For detailed information, see:
- `SEPARATE_SHEETS_STRUCTURE.md` - Complete metrics and analysis tables
- `TOOLS_AND_METHODS_SUMMARY.md` - Tools summary and recommendations
- `CODE_SNIPPETS_REFERENCE.md` - Code implementation reference
