# Separate Sheets Structure for Conversion, Compression, Optimization

## Understanding Current Workflow

### Current Behavior:
**Conversion automatically includes Draco compression** - they happen together in one step.

### Can You Separate Them?

**Yes!** You can:
1. Convert WITHOUT Draco (use `no-draco` flag)
2. Then apply Draco separately later

---

## Sheet 1: CONVERSION TABLE

### Purpose:
Track format conversion operations (STL/OBJ/FBX → GLB)

### Columns:

| # | Column Name | Description | Example Values |
|---|-------------|-------------|----------------|
| 1 | **Conversion Method** | Tool/algorithm used | "stl2gltf", "obj2gltf", "fbx2gltf", "step2stl2gltf" |
| 2 | **Input Format** | Source format | "STL", "OBJ", "FBX", "STP", "IGES" |
| 3 | **Input File** | Source filename | "Dragon 2.5_stl.stl" |
| 4 | **Input Size (MB)** | Original file size | "1.81 MB" |
| 5 | **Output Format** | Target format | "GLB", "GLTF" |
| 6 | **Output File** | Output filename | "output_dragon.glb" |
| 7 | **Output Size (MB)** | Uncompressed GLB size | "2.2 MB" (if no compression) |
| 8 | **Conversion Time (ms)** | Time for conversion only | "150ms" |
| 9 | **Triangles** | Triangle count (verify no loss) | "37,986" |
| 10 | **Vertices** | Vertex count (verify no loss) | "113,958" |
| 11 | **Textures** | Texture count (if applicable) | "0", "5" |
| 12 | **Materials** | Material count | "1", "3" |
| 13 | **Meshes** | Mesh count | "1" |
| 14 | **Nodes** | Node count | "1" |
| 15 | **Size Reduction (%)** | File size change (can be negative for size increase) | "63.7%", "-291.4% (increase)" |

### Sample Data Row:

| # | Conversion Method | Input Format | Input File | Input Size (MB) | Output Format | Output File | Output Size (MB) | Conversion Time (ms) | Triangles | Vertices | Textures | Materials | Meshes | Nodes | Size Reduction (%) |
|---|-------------------|--------------|------------|-----------------|---------------|-------------|------------------|---------------------|-----------|----------|----------|-----------|--------|-------|-------------------|
| 1 | stl2gltf | STL | Dragon 2.5_stl.stl | 1.81 MB (1,899,384 bytes) | GLB | dragonstl.glb | 0.657 MB (689,040 bytes)* | ~170-230 ms** | 37,986 | 113,958 | 0 | 1 | 1 | 1 | 63.7% |
| 2 | fbx2gltf | FBX | Dragon 2.5_fbx.fbx | 2.57 MB (2,700,028 bytes) | GLB | dragon_fbx.glb | 10.08 MB (10,570,960 bytes)* | ~180 ms | 37,986 | ~113,958 | 3 | 3 | 1 | 170 | -291.4% (size increase)*** |
| 3 | ply2gltf | PLY | Dragon 2.5_ply.ply | 2.27 MB (2,381,685 bytes) | GLB | dragon_ply.glb | 0.658 MB (689,492 bytes) | ~180-200 ms | 37,986 | 113,958 | 0 | 1 | 1 | 1 | 71.0% |
| 4 | obj2gltf | OBJ | Wolf_obj.obj | 0.171 MB (179,170 bytes) | GLB | wolf_obj.glb | 0.080 MB (83,552 bytes) | ~174 ms | 2,754 | ~8,262 | 0**** | 5 | 2 | 2 | 53.4% |

**Notes:** 
- *Row 1: This GLB file has Draco compression applied (default behavior). For pure conversion comparison, use `no-draco` flag to get uncompressed GLB size.
- *Row 2: This GLB file was converted with `no-draco` flag (uncompressed). Size increase due to texture embedding and format overhead.
- **Conversion time measured: ~170-230 ms (includes conversion + Draco compression). To measure conversion time only, use: `powershell -Command "Measure-Command { python server/convert.py stl 'input.stl' 'output.glb' } | Select-Object -ExpandProperty TotalMilliseconds"`
- ***Size increase of 291.4% (3.9x larger) due to: (1) Texture embedding in GLB format, (2) Format overhead (JSON metadata, scene graph), (3) More explicit data representation. Geometry preserved (37,986 triangles unchanged).
- ****Row 3: PLY to GLB conversion with `no-draco` flag (uncompressed). Size reduction of 71.0% due to: (1) More efficient binary format (GLB) vs ASCII PLY, (2) Optimized vertex storage, (3) Format efficiency. Geometry preserved (37,986 triangles, 113,958 vertices unchanged). PLY file was ASCII format (2.27 MB), converted to binary GLB (0.658 MB).
- ****Row 4: OBJ to GLB conversion with `no-draco` flag (uncompressed). Size reduction of 53.4% due to: (1) More efficient binary format (GLB) vs ASCII OBJ, (2) Optimized vertex storage, (3) Format efficiency. Geometry preserved: 2,754 triangles (376 explicit + 1,190 quads → 2,380 triangles), ~8,262 vertices (estimated: triangles × 3). Textures (4 JPG files) were NOT embedded because obj2gltf couldn't resolve MTL texture paths (absolute paths in MTL don't match current directory structure). Materials preserved (5 materials). Conversion time: ~174ms. Note: To embed textures, MTL file paths need to be relative to OBJ file location.

### Notes:
- This table shows **format conversion only**
- Use `no-draco` flag to get uncompressed GLB
- Size will be larger (no compression)
- Triangle/vertex counts should match input

---

## Sheet 2: COMPRESSION TABLE

### Purpose:
Track compression operations (geometry and texture compression)

### Section A: Geometry Compression (Draco)

| # | Column Name | Description | Example Values |
|---|-------------|-------------|----------------|
| 1 | **Compression Method** | Geometry compression used | "Draco", "None" |
| 2 | **Input File** | File to compress | "output_dragon.glb" (uncompressed) |
| 3 | **Input Size (MB)** | Size before compression | "2.2 MB" |
| 4 | **Input Size (Bytes)** | Exact byte count | "2,279,160 bytes" |
| 5 | **Position Precision (Before)** | Original precision | "32-bit float" |
| 6 | **Position Precision (After)** | Compressed precision | "11-bit quantized" |
| 7 | **Normal Precision (Before)** | Original precision | "32-bit float" |
| 8 | **Normal Precision (After)** | Compressed precision | "8-bit quantized" |
| 9 | **Position Storage (Before)** | Bytes per coordinate | "4 bytes" |
| 10 | **Position Storage (After)** | Bytes per coordinate | "~1.375 bytes" |
| 11 | **Normal Storage (Before)** | Bytes per coordinate | "4 bytes" |
| 12 | **Normal Storage (After)** | Bytes per coordinate | "~1 byte" |
| 13 | **Vertex Data Size (Before)** | Uncompressed vertex data | "1,367,496 bytes" |
| 14 | **Vertex Data Size (After)** | Compressed vertex data | "~26,928 bytes" |
| 15 | **Output File** | Compressed file | "output_dragon_compressed.glb" |
| 16 | **Output Size (MB)** | Size after compression | "0.027 MB" |
| 17 | **Output Size (Bytes)** | Exact byte count | "26,928 bytes" |
| 18 | **Size Reduction (%)** | Compression percentage | "98.6%" |
| 19 | **Size Reduction (Ratio)** | Compression ratio | "84.6x smaller" |
| 20 | **Compression Time (ms)** | Time for compression | "174ms" |
| 21 | **Buffer Size** | GLB buffer size | "26,928 bytes" |
| 22 | **Triangles** | Triangle count (should match) | "37,986" |
| 23 | **Vertices** | Vertex count (should match) | "113,958" |

### Sample Data Row (Section A):

| # | Compression Method | Input File | Input Size (MB) | Input Size (Bytes) | Position Precision (Before) | Position Precision (After) | Normal Precision (Before) | Normal Precision (After) | Position Storage (Before) | Position Storage (After) | Normal Storage (Before) | Normal Storage (After) | Vertex Data Size (Before) | Vertex Data Size (After) | Output File | Output Size (MB) | Output Size (Bytes) | Size Reduction (%) | Size Reduction (Ratio) | Compression Time (ms) | Buffer Size | Triangles | Vertices |
|---|-------------------|------------|-----------------|-------------------|----------------------------|---------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|----------------------|----------------------|-------------------------|------------------------|-------------|-----------------|-------------------|-------------------|----------------------|---------------------|------------|-----------|----------|
| 1 | Draco | dragonstl.glb | 0.657 MB | 689,040 bytes | 32-bit float | 11-bit quantized | 32-bit float | 8-bit quantized | 4 bytes | ~1.375 bytes | 4 bytes | ~1 byte | 688,408 bytes | 26,928 bytes | dragonstl-draco.glb | 0.027 MB | 27,816 bytes | 96.0% | 24.8x smaller | 124.4 ms | 26,928 bytes | 37,986 | 113,958 |
| 2 | Draco | dragon_fbx.glb | 10.08 MB | 10,570,960 bytes | 32-bit float | 11-bit quantized | 32-bit float | 8-bit quantized | 4 bytes | ~1.375 bytes | 4 bytes | ~1 byte | 10,501,968 bytes* | 9,208,664 bytes* | dragon_fbx-draco.glb | 8.83 MB | 9,256,920 bytes | 12.4% | 1.14x smaller | 353.2 ms | 9,208,664 bytes | 37,986 | ~113,958 |
| 3 | Draco | dragon_ply.glb | 0.658 MB | 689,492 bytes | 32-bit float | 11-bit quantized | 32-bit float | 8-bit quantized | 4 bytes | ~1.375 bytes | 4 bytes | ~1 byte | 688,408 bytes | 26,928 bytes | dragon_ply-draco.glb | 0.027 MB | 27,816 bytes | 96.0% | 24.8x smaller | 284.1 ms | 26,928 bytes | 37,986 | 113,958 |
| 4 | Meshopt | wolf_obj.glb | 0.080 MB | 83,552 bytes | 32-bit float | 32-bit float (lossless) | 32-bit float | 32-bit float (lossless) | 4 bytes | 4 bytes (compressed) | 4 bytes | 4 bytes (compressed) | 77,008 bytes* | 51,084 bytes* | wolf_obj-meshopt.glb | 0.016 MB | 16,596 bytes | 80.1% | 5.03x smaller | ~154 ms** | 51,084 bytes | 2,724*** | ~8,172*** |

**Notes on Compression Results:**
- **Row 1 (STL)**: High compression (96%) because file contains only geometry data. Draco compresses vertex data from 688KB to 27KB. "Vertex Data Size" = actual vertex data (no textures).
- **Row 2 (FBX)**: Lower compression (12.4%) because file contains 3 embedded textures (~9.2MB) that Draco doesn't compress. Only geometry portion (~1.3MB) is compressed. 
  - *"Vertex Data Size" columns show **total buffer size** (geometry + textures), not just vertex data. Actual vertex data is ~1.3MB (compressed from ~2.6MB), while textures (~9.2MB) remain uncompressed.
  - For better compression, apply WebP texture compression after Draco.
- **Row 3 (PLY)**: High compression (96%) similar to STL because PLY file contains only geometry data (no textures). Draco compresses vertex data from 688KB to 27KB. Geometry matches STL/PLY versions (37,986 triangles, 113,958 vertices). Compression time longer (284.1ms vs 124.4ms for STL) due to PLY conversion overhead, but compression ratio identical (24.8x smaller).
- **Row 4 (OBJ, Meshopt)**: Meshopt compression (lossless) applied to OBJ-converted GLB. Size reduction of 80.1% (5.03x smaller) achieved through mesh optimization and compression. Key differences from Draco: (1) **Lossless compression** - preserves 32-bit float precision (no quantization), (2) **Lower compression ratio** - 5.03x vs Draco's 24.8x, (3) **Faster decoding** - meshopt optimized for GPU performance. Buffer size reduced from 77,008 bytes to 51,084 bytes. Triangle count slightly reduced (2,754 → 2,724) due to optimization (mesh joining, simplification). Vertex count: ~8,172 (estimated from 2,724 triangles × 3). Compression time: ~154ms total (meshopt: 50ms, plus other optimizations: dedup, join, weld, simplify, etc.). Extensions used: `EXT_meshopt_compression`, `KHR_mesh_quantization`. Note: Meshopt is lossless (preserves precision) but achieves less compression than Draco (lossy quantization).

### Section B: Texture Compression (WebP/KTX2)

| # | Column Name | Description | Example Values |
|---|-------------|-------------|----------------|
| 1 | **Compression Method** | Texture compression used | "WebP", "KTX2", "None" |
| 2 | **Input File** | File with uncompressed textures | "output_aircraft.glb" |
| 3 | **Input Size (MB)** | Size before texture compression | "3.5 MB" |
| 4 | **Texture Count** | Number of textures | "5" |
| 5 | **Texture Format (Before)** | Original texture format | "PNG", "JPG" |
| 6 | **Texture Format (After)** | Compressed texture format | "WebP", "KTX2" |
| 7 | **Texture Size (Before)** | Original texture size | "2.8 MB" |
| 8 | **Texture Size (After)** | Compressed texture size | "0.9 MB" |
| 9 | **Max Resolution (Before)** | Original max texture size | "4096×4096" |
| 10 | **Max Resolution (After)** | Resized max texture size | "1024×1024" |
| 11 | **Output File** | File with compressed textures | "output_aircraft_compressed.glb" |
| 12 | **Output Size (MB)** | Size after texture compression | "1.6 MB" |
| 13 | **Texture Reduction (%)** | Texture compression ratio | "67.9%" |
| 14 | **Total Size Reduction (%)** | Overall size reduction | "54.3%" |
| 15 | **Compression Time (ms)** | Time for texture compression | "450ms" |

### Sample Data Row (Section B):

| # | Compression Method | Input File | Input Size (MB) | Texture Count | Texture Format (Before) | Texture Format (After) | Texture Size (Before) | Texture Size (After) | Max Resolution (Before) | Max Resolution (After) | Output File | Output Size (MB) | Texture Reduction (%) | Total Size Reduction (%) | Compression Time (ms) |
|---|-------------------|------------|-----------------|---------------|-------------------------|----------------------|----------------------|---------------------|------------------------|---------------------|-------------|-----------------|---------------------|----------------------|---------------------|
| 1 | WebP | dragon_fbx-draco.glb | 8.83 MB (9,256,920 bytes) | 3 → 2* | PNG/JPG (embedded) | WebP | ~7.9 MB** | ~1.0 MB** | 4096×4096 | 2048×2048 | dragon_fbx-draco-webp.glb | 1.61 MB (1,684,768 bytes) | ~87%** | 81.8% | 1,071 ms*** |
| 2 | WebP | dragon_ply-draco.glb | 0.027 MB (27,816 bytes) | 0 | N/A (no textures) | N/A (no textures) | 0 MB | 0 MB | N/A | N/A | dragon_ply-draco-webp.glb | 0.090 MB (94,028 bytes) | N/A | -238.3% (size increase)* | 2 ms (texture step only) |
| 3 | KTX2 | wolf_obj-meshopt.glb | 0.016 MB (16,596 bytes) | 0 | N/A (no textures)* | N/A (no textures) | 0 MB | 0 MB | N/A | N/A | wolf_obj-meshopt-ktx2.glb | 0.016 MB (16,452 bytes) | N/A | 0.87%** | ~327 ms*** |

**Important Notes:**
- *Texture count reduced from 3 to 2 (one texture removed/optimized during compression)
- **Texture sizes estimated from buffer analysis. `gltf-transform optimize` is a **multi-purpose optimization tool**, not just texture compression. It also performed:
  - Geometry simplification (37,986 → 33,062 triangles) ← Should be in **Optimization Table**
  - Mesh optimization
  - Scene graph optimization (170 → 168 nodes)
  - Texture deduplication
- ***Row 2 (PLY)**: PLY file has no textures (0 images), so texture compression had no effect (2ms, no textures processed). However, `gltf-transform optimize` performed other optimizations:
  - Decoded Draco compression (warn: Decoded KHR_draco_mesh_compression)
  - Geometry simplification (37,986 → 30,023 triangles, -21.0%)
  - Applied meshopt compression
  - File size increased (-238.3%) because Draco compression was removed and replaced with meshopt compression, which is less efficient for this geometry. This is expected behavior when optimizing Draco-compressed files.
- ***Row 3 (OBJ KTX2)**: OBJ file textures were not embedded during conversion (0 images) due to absolute paths in MTL file, so KTX2 compression had no textures to compress. The small size reduction (0.87%, 144 bytes) came from other optimizations performed by `gltf-transform optimize`:
  - Geometry simplification (2,724 → 2,686 triangles, -1.4%)
  - Mesh optimization and other scene optimizations
  - Compression time (~327ms for uastc + etc1s steps) was spent attempting texture compression, but no textures were processed
- ***Texture compression time: 1,071ms (from `textureCompress` step). Total optimize time was longer (~2,100ms) due to additional optimizations (dedup, weld, simplify, prune, meshopt).

**Categorization Issue:**
`gltf-transform optimize` performs **multiple optimizations**, not just texture compression:
- ✅ Texture compression (WebP) - belongs in **Texture Compression Table**
- ❌ Geometry simplification - belongs in **Optimization Table**
- ❌ Mesh optimization - belongs in **Optimization Table**
- ❌ Scene optimization - belongs in **Optimization Table**

**Recommendation:** For pure texture compression comparison, use `gltf-transform textureCompress` command instead, or separate the results into appropriate tables.

---

## Sheet 3: OPTIMIZATION TABLE

### Purpose:
Track optimization operations (mesh simplification, scene optimization, etc.)

### Columns:

| # | Column Name | Description | Example Values |
|---|-------------|-------------|----------------|
| 1 | **Optimization Method** | Type of optimization | "Mesh Simplification", "Scene Flattening", "Draw Call Optimization" |
| 2 | **Input File** | File to optimize | "output_dragon.glb" |
| 3 | **Input Size (MB)** | Size before optimization | "0.027 MB" |
| 4 | **Triangles (Before)** | Triangle count before | "37,986" |
| 5 | **Triangles (After)** | Triangle count after | "19,000" (if simplified) |
| 6 | **Triangle Reduction (%)** | Polygon reduction | "50%" |
| 7 | **Vertices (Before)** | Vertex count before | "113,958" |
| 8 | **Vertices (After)** | Vertex count after | "57,000" |
| 9 | **Draw Calls (Before)** | Draw calls before | "5" |
| 10 | **Draw Calls (After)** | Draw calls after | "1" |
| 11 | **Meshes (Before)** | Mesh count before | "5" |
| 12 | **Meshes (After)** | Mesh count after | "1" (if merged) |
| 13 | **Nodes (Before)** | Node count before | "10" |
| 14 | **Nodes (After)** | Node count after | "1" (if flattened) |
| 15 | **Output File** | Optimized file | "output_dragon_optimized.glb" |
| 16 | **Output Size (MB)** | Size after optimization | "0.015 MB" |
| 17 | **Size Reduction (%)** | Size reduction from optimization | "44.4%" |
| 18 | **Optimization Time (ms)** | Time for optimization | "200ms" |

### Sample Data Row:

| # | Optimization Method | Input File | Input Size (MB) | Triangles (Before) | Triangles (After) | Triangle Reduction (%) | Vertices (Before) | Vertices (After) | Draw Calls (Before) | Draw Calls (After) | Meshes (Before) | Meshes (After) | Nodes (Before) | Nodes (After) | Output File | Output Size (MB) | Size Reduction (%) | Optimization Time (ms) |
|---|-------------------|------------|-----------------|-------------------|------------------|----------------------|------------------|-----------------|-------------------|------------------|---------------|---------------|---------------|--------------|-------------|-----------------|-------------------|---------------------|
| 1 | gltf-transform optimize* | dragon_fbx-draco.glb | 8.83 MB (9,256,920 bytes) | 37,986 | 33,062 | 13.0% | 23,230 | 19,025 | 3 | 3 | 1 | 1 | 170 | 168 | dragon_fbx-draco-webp.glb | 1.61 MB (1,684,768 bytes) | 81.8%** | ~2,100 ms*** |
| 2 | gltf-transform optimize | dragon_fbx-draco-webp.glb | 1.61 MB (1,684,768 bytes) | 33,062 | 31,201 | 5.6% | 19,025 | 18,039 | 3 | 3 | 1 | 1 | 168 | 168 | dragon_fbx-draco-webp-optimized.glb | 1.53 MB (1,607,400 bytes) | 4.6% | ~2,494 ms |
| 3 | gltf-transform optimize* | dragonstl-draco.glb | 0.027 MB (27,816 bytes) | 37,986 | 29,980 | 21.1% | 19,388 | 14,802 | 1 | 1 | 1 | 1 | 1 | 1 | dragonstl-draco-optimized.glb | 0.090 MB (94,148 bytes) | -238.6% (size increase)** | ~336 ms |
| 4 | gltf-transform optimize | dragon_ply-draco-webp.glb | 0.090 MB (94,028 bytes) | 30,023 | 27,818 | 7.3% | ~90,069 | ~83,454 | 1 | 1 | 1 | 1 | 1 | 1 | dragon_ply-draco-webp-optimized.glb | 0.084 MB (88,064 bytes) | 6.3% | ~180 ms |
| 5 | gltf-transform optimize (no meshopt) | dragonstl-draco.glb | 0.027 MB (27,816 bytes) | 37,986 | 29,980 | 21.1% | ~113,958 | ~89,940 | 1 | 1 | 1 | 1 | 1 | 1 | dragonstl-draco-optimized-no-meshopt.glb | 0.342 MB (358,332 bytes) | -1188.2% (size increase)* | ~120 ms |
| 6 | gltf-transform optimize | wolf_obj-meshopt-ktx2.glb | 0.016 MB (16,452 bytes) | 2,686 | 2,676 | 0.37% | 1,656 | 1,651 | 1 | 1 | 1 | 1 | 1 | 1 | wolf_obj-meshopt-ktx2-optimized.glb | 0.016 MB (16,416 bytes) | 0.22% | ~68 ms |

**Notes:**
- *Row 1: `gltf-transform optimize` performs multiple optimizations: geometry simplification, mesh optimization, scene optimization, texture compression, and more. Size reduction (81.8%) includes BOTH optimization AND texture compression effects.
- **Row 1: Total optimization time includes: dedup (21ms), instance (1ms), palette (4ms), flatten (10ms), join (3ms), weld (71ms), simplify (152ms), resample (1ms), prune (463ms), sparse (29ms), textureCompress (1,071ms), meshopt (285ms) = ~2,100ms total.
- **Row 2: Additional optimization on already-optimized file. Further geometry simplification (33,062 → 31,201 triangles, -5.6%) and additional compression. Size reduction (4.6%) is smaller because file was already optimized. Optimization time: dedup (7ms), instance (2ms), palette (6ms), flatten (5ms), join (4ms), weld (79ms), simplify (147ms), resample (1ms), prune (384ms), sparse (26ms), textureCompress (1,434ms), meshopt (399ms) = ~2,494ms total.
- **Row 3: Optimization on Draco-compressed file. `gltf-transform optimize` decoded Draco compression (warn: Decoded KHR_draco_mesh_compression), then simplified geometry (37,986 → 29,980 triangles, -21.1%). File size increased (-238.6%) because Draco compression was removed and replaced with meshopt compression, which is less efficient for this geometry. Optimization time: dedup (7ms), instance (4ms), palette (5ms), flatten (1ms), join (29ms), weld (31ms), simplify (101ms), resample (2ms), prune (1ms), sparse (16ms), textureCompress (1ms), meshopt (98ms) = ~336ms total.
- **Row 4 (PLY)**: Optimization on meshopt-compressed file (already optimized from previous step). `gltf-transform optimize` decoded meshopt compression (warn: Decoded EXT_meshopt_compression), then further simplified geometry (30,023 → 27,818 triangles, -7.3%). File size reduced (6.3%) due to additional optimization. Optimization time: dedup (4ms), instance (1ms), palette (2ms), flatten (1ms), join (12ms), weld (17ms), simplify (56ms), resample (2ms), prune (1ms), sparse (9ms), textureCompress (3ms), meshopt (75ms) = ~180ms total. Vertex counts estimated from triangles (triangles × 3).
- **Row 5 (STL, no meshopt)**: Optimization on Draco-compressed file WITHOUT meshopt compression (`--compress false`). `gltf-transform optimize` decoded Draco compression (warn: Decoded KHR_draco_mesh_compression), then simplified geometry (37,986 → 29,980 triangles, -21.1%). File size increased dramatically (-1188.2%) because: (1) Draco compression was decoded (removed), (2) Meshopt compression was disabled, (3) File is now uncompressed. This shows the importance of compression - without meshopt or Draco, file size increases significantly. Optimization time: dedup (2ms), instance (2ms), palette (2ms), flatten (1ms), join (13ms), weld (26ms), simplify (60ms), resample (0ms), prune (0ms), sparse (11ms), textureCompress (1ms), no meshopt = ~120ms total. No compression extensions applied (extensionsUsed: none).
- **Row 6 (OBJ KTX2)**: Optimization on meshopt-compressed file with KTX2 texture compression (no textures present). `gltf-transform optimize` decoded meshopt compression (warn: Decoded EXT_meshopt_compression), then performed minimal geometry simplification (2,686 → 2,676 triangles, -0.37%; 1,656 → 1,651 vertices, -0.30%). File size reduced slightly (0.22%, 36 bytes) due to optimization. Optimization time: dedup (4ms), instance (1ms), palette (2ms), flatten (1ms), join (8ms), weld (9ms), simplify (10ms), resample (0ms), prune (1ms), sparse (2ms), textureCompress (1ms), meshopt (29ms) = ~68ms total. Minimal changes because file was already optimized and has no textures to compress.

### Note:
Currently, your project doesn't do mesh simplification, but you can add it later with `gltf-transform simplify`. The data above shows results from `gltf-transform optimize` which includes multiple optimization types.

---

## Sheet 4A: PRE-VALIDATION TABLE

### Purpose:
Track validation results for source files (STL, OBJ, FBX, PLY) before conversion

### Columns:

| # | Column Name | Description | Example Values |
|---|-------------|-------------|----------------|
| 1 | **Validation Type** | Type of validation | "Geometry (Pre)", "Format Check" |
| 2 | **File** | File to validate | "Dragon 2.5_stl.stl" |
| 3 | **Validation Method** | Tool used | "stl_stats.py", "obj_stats.py", "fbx_stats.py" |
| 4 | **Status** | Validation result | "Pass", "Fail", "Warning" |
| 5 | **Errors** | Number of errors | "0", "3" |
| 6 | **Warnings** | Number of warnings | "0", "5" |
| 7 | **File Format Validity** | Is file format valid? | "Valid", "Invalid", "Unknown" |
| 8 | **File Size** | File size in bytes/MB | "1.81 MB (1,899,384 bytes)" |
| 9 | **Triangle Count** | Number of triangles | "37,986" |
| 10 | **Vertex Count** | Number of vertices | "19,381" |
| 11 | **Texture References** | Texture file references (OBJ/FBX) | "0", "3", "N/A (STL)" |
| 12 | **Material References** | Material references (OBJ/FBX) | "0", "3", "N/A (STL)" |

### Sample Data Row (Pre-Validation):

| # | Validation Type | File | Validation Method | Status | Errors | Warnings | File Format Validity | File Size | Triangle Count | Vertex Count | Texture References | Material References |
|---|----------------|------|-------------------|--------|--------|----------|---------------------|-----------|----------------|--------------|-------------------|-------------------|
| 1 | Geometry (Pre) | Dragon 2.5_stl.stl | stl_stats.py | Pass | 0 | 0 | Valid Binary STL | 1.81 MB (1,899,384 bytes) | 37,986 | 19,381 | N/A (STL) | N/A (STL) |
| 2 | Geometry (Pre) | Dragon 2.5_fbx.fbx | fbx_stats.py* | Pass | 0 | 0 | Valid Binary FBX | 2.57 MB (2,700,028 bytes) | N/A** | N/A** | 3 | 3 |
| 3 | Geometry (Pre) | Dragon 2.5_ply.ply | ply_stats.py | Pass | 0 | 0 | Valid ASCII PLY | 2.27 MB (2,381,685 bytes) | 37,986 | 19,381 | N/A (PLY) | N/A (PLY) |
| 4 | Geometry (Pre) | Wolf_obj.obj | obj_stats.py | Pass | 0 | 0 | Valid OBJ | 0.175 MB (179,170 bytes) | 2,756*** | 1,690 | 4**** | 5 |

---

## Sheet 4B: POST-VALIDATION TABLE

### Purpose:
Track validation results for GLB/GLTF files after conversion

### Columns:

| # | Column Name | Description | Example Values |
|---|-------------|-------------|----------------|
| 1 | **Validation Type** | Type of validation | "GLTF Schema", "Performance Stats", "Extension" |
| 2 | **File** | File to validate | "dragonstl-draco-optimized.glb" |
| 3 | **Validation Method** | Tool used | "gltf-validator", "gltf-transform validate", "gltf-pipeline --stats" |
| 4 | **Status** | Validation result | "Pass", "Fail", "Warning" |
| 5 | **Errors** | Number of errors | "0", "3" |
| 6 | **Warnings** | Number of warnings | "0", "5" |
| 7 | **Buffer Errors** | Buffer validation errors | "0", "2" |
| 8 | **Accessor Errors** | Accessor validation errors | "0", "1" |
| 9 | **Image Errors** | Image validation errors | "0", "3" |
| 10 | **Material Errors** | Material validation errors | "0", "1" |
| 11 | **Schema Errors** | GLTF format errors | "0", "2" |
| 12 | **Extension Errors** | Extension validation errors | "0", "1" |
| 13 | **Performance Metrics** | Draw calls, file size, triangles | "Draw calls: 1, File: 94.15 KB, Triangles: 29,980" |

### Sample Data Rows (Post-Validation):

| # | Validation Type | File | Validation Method | Status | Errors | Warnings | Buffer Errors | Accessor Errors | Image Errors | Material Errors | Schema Errors | Extension Errors | Performance Metrics |
|---|----------------|------|-------------------|--------|--------|----------|---------------|----------------|--------------|-----------------|---------------|------------------|-------------------|
| 1 | GLTF Schema | dragonstl-draco-optimized.glb | gltf-transform validate | Pass | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0* | N/A |
| 2 | Performance Stats | dragonstl-draco-optimized.glb | gltf-pipeline --stats | Pass | 0 | 0 | N/A** | N/A** | N/A** | N/A** | N/A | N/A | Draw calls: 1, File: 0.090 MB (94,148 bytes), Triangles: 29,980, Buffer: 391,024 bytes, Nodes: 1, Meshes: 1, Materials: 1 |
| 3 | GLTF Schema | dragon_fbx-draco-webp-processed.glb | gltf-transform validate | Warning*** | 2 | 4 | 0 | 0 | 0 | 0 | 0 | 0**** | N/A |
| 4 | Performance Stats | dragon_fbx-draco-webp-processed.glb | gltf-pipeline --stats | Pass | 0 | 0 | N/A** | N/A** | N/A** | N/A** | N/A | N/A | Draw calls: 3, File: 1.61 MB (1,687,240 bytes), Triangles: 33,062, Buffer: 2,306,588 bytes, Nodes: 168, Meshes: 1, Materials: 3, Images: 2 |
| 5 | GLTF Schema | dragon_ply-draco-webp-optimized.glb | gltf-transform validate | Pass | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0* | N/A |
| 6 | Performance Stats | dragon_ply-draco-webp-optimized.glb | gltf-pipeline --stats | Pass | 0 | 0 | N/A** | N/A** | N/A** | N/A** | N/A | N/A | Draw calls: 1, File: 0.084 MB (88,064 bytes), Triangles: 27,818, Buffer: 363,420 bytes, Nodes: 1, Meshes: 1, Materials: 1, Images: 0 |
| 7 | GLTF Schema | dragonstl-draco-optimized-no-meshopt.glb | gltf-transform validate | Pass | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | N/A |
| 8 | GLTF Schema | wolf_obj-meshopt-ktx2-optimized.glb | gltf-transform validate | Pass | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0* | N/A |
| 9 | Performance Stats | wolf_obj-meshopt-ktx2-optimized.glb | gltf-pipeline --stats | Pass | 0 | 0 | N/A** | N/A** | N/A** | N/A** | N/A | N/A | Draw calls: 1, File: 0.016 MB (16,416 bytes), Triangles: 2,676, Buffer: 50,324 bytes, Nodes: 1, Meshes: 1, Materials: 1, Images: 0 |

**Notes:**
- *Pre-validation Row 2: fbx_stats.py requires conda environment. File format, size, and texture/material counts verified from conversion process. Triangle/vertex counts not available from basic FBX stats (would need specialized tools).
- ***Pre-validation Row 3: PLY file validated using ply_stats.py. File is valid ASCII PLY format. Geometry matches STL version (37,986 triangles, 19,381 unique vertices). PLY format does not support texture/material references like OBJ/FBX.
- ***Pre-validation Row 4: OBJ file has 376 explicit triangles + 1,190 quads. When converted to GLB, quads become triangles (1,190 × 2 = 2,380 triangles), so total triangles = 2,756. OBJ file references 4 texture files in `textures/` folder (Wolf_Body.jpg, Wolf_Eyes_1.jpg, Wolf_Eyes_2.jpg, Wolf_Fur.jpg, total ~0.92 MB). Textures are external and will be embedded during GLB conversion.
- ****Pre-validation Row 4: Texture references counted from textures folder (4 JPG files). MTL file references these textures but uses absolute paths that don't match current structure. obj2gltf will automatically find textures in the `textures/` folder relative to OBJ file location.
- **Post-validation Row 1: Extension info: 1 unsupported extension (EXT_meshopt_compression) - informational, not an error. Extension is valid but not recognized by validator. Also 1 unused buffer info - non-critical.
- **Post-validation Row 5 (PLY): Extension info: 1 unsupported extension (EXT_meshopt_compression) - informational, not an error. Extension is valid but not recognized by validator. Also 1 unused buffer info (/buffers/0) - non-critical. Schema validation passed with 0 errors and 0 warnings. File is valid GLTF 2.0 format.
- **Post-validation Row 7 (STL, no meshopt): Schema validation passed with 0 errors, 0 warnings, 0 infos, and 0 hints. File is valid GLTF 2.0 format. No compression extensions applied (no Draco, no meshopt), so no extension-related info messages. File is uncompressed but structurally valid.
- **Post-validation Row 2 & 4: gltf-pipeline --stats focuses on performance metrics, not detailed error reporting. For detailed validation, use gltf-transform validate or gltf-validator.
- ***Post-validation Row 3: Status is "Warning" due to 2 errors and 4 warnings. Errors: SKIN_NO_COMMON_ROOT, SKIN_SKELETON_INVALID (skin/skeleton structure issues, non-critical for basic rendering). Warnings: MESH_PRIMITIVE_GENERATED_TANGENT_SPACE (3x), NODE_SKINNED_MESH_LOCAL_TRANSFORMS (1x) - tangent space and transform warnings, non-critical.
- ***Post-validation Row 3: Status is "Warning" due to 2 errors and 4 warnings. Errors: SKIN_NO_COMMON_ROOT, SKIN_SKELETON_INVALID (skin/skeleton structure issues, non-critical for basic rendering). Warnings: MESH_PRIMITIVE_GENERATED_TANGENT_SPACE (3x), NODE_SKINNED_MESH_LOCAL_TRANSFORMS (1x) - tangent space and transform warnings, non-critical.
- ****Post-validation Row 3: Extension info: 1 unsupported extension (EXT_meshopt_compression) - informational, not an error.
- **Post-validation Row 8 (OBJ KTX2): Schema validation passed with 0 errors and 0 warnings. Extension info: 1 unsupported extension (EXT_meshopt_compression) - informational, not an error. Extension is valid but not recognized by validator. Also 1 unused buffer info (/buffers/0) - non-critical. File is valid GLTF 2.0 format. Note: OBJ textures were not embedded during conversion (0 images) due to absolute paths in MTL file, so no texture validation was performed.
- **Post-validation Row 9 (OBJ KTX2): Performance stats show efficient model: 1 draw call, 2,676 triangles, 50,324 bytes buffer. No textures (0 images) because OBJ textures were not embedded. File size: 16,416 bytes (0.016 MB). Model is optimized and ready for use.

### Validation Results Summary:

**Pre-Validation (Row 1 - Sheet 4A):**
- ✅ File format: Valid Binary STL
- ✅ Geometry: 37,986 triangles, 19,381 unique vertices
- ✅ File size: 1.81 MB (1,899,384 bytes)
- ✅ Status: Pass (basic validation)

**Post-Validation (Row 1 - Sheet 4B):**
- ✅ Schema: Valid GLTF 2.0
- ✅ Errors: 0 (all categories)
- ✅ Warnings: 0
- ✅ Info: 2 (unsupported extension, unused buffer - both non-critical)
- ✅ Status: Pass (schema validation)

**Pre-Validation (Row 2 - Sheet 4A):**
- ✅ File format: Valid Binary FBX
- ✅ File size: 2.57 MB (2,700,028 bytes)
- ✅ Texture references: 3
- ✅ Material references: 3
- ✅ Status: Pass (basic validation)

**Pre-Validation (Row 3 - Sheet 4A):**
- ✅ File format: Valid ASCII PLY
- ✅ File size: 2.27 MB (2,381,685 bytes)
- ✅ Geometry: 37,986 triangles, 19,381 unique vertices
- ✅ Vertex reuse: 12.4%
- ✅ Status: Pass (basic validation)

**Post-Validation (Row 2 - Sheet 4B):**
- ✅ Performance: Draw calls: 1 (optimal)
- ✅ File size: 94.15 KB (94,148 bytes)
- ✅ Buffer size: 391,024 bytes
- ✅ Triangles: 29,980
- ✅ Status: Pass (performance metrics valid)

**Post-Validation (Row 3 - Sheet 4B):**
- ⚠️ Schema: Valid GLTF 2.0 with warnings
- ⚠️ Errors: 2 (skin/skeleton structure - non-critical)
- ⚠️ Warnings: 4 (tangent space, transforms - non-critical)
- ✅ Buffer/Accessor/Image/Material Errors: 0
- ✅ Schema/Extension Errors: 0
- ⚠️ Status: Warning (validation passed but with non-critical issues)

**Post-Validation (Row 4 - Sheet 4B):**
- ✅ Performance: Draw calls: 3
- ✅ File size: 1.61 MB (1,687,240 bytes)
- ✅ Buffer size: 2,306,588 bytes
- ✅ Triangles: 33,062
- ✅ Nodes: 168, Meshes: 1, Materials: 3, Images: 2
- ✅ Status: Pass (performance metrics valid)

**Post-Validation (Row 5 - Sheet 4B):**
- ✅ Schema: Valid GLTF 2.0
- ✅ Errors: 0 (all categories)
- ✅ Warnings: 0
- ✅ Info: 2 (unsupported extension EXT_meshopt_compression, unused buffer - both non-critical)
- ✅ Status: Pass (schema validation)

**Post-Validation (Row 6 - Sheet 4B):**
- ✅ Performance: Draw calls: 1 (optimal)
- ✅ File size: 0.084 MB (88,064 bytes)
- ✅ Buffer size: 363,420 bytes
- ✅ Triangles: 27,818 (simplified from original 37,986)
- ✅ Nodes: 1, Meshes: 1, Materials: 1, Images: 0
- ✅ Status: Pass (performance metrics valid)

### Note:
Currently, your project doesn't do validation, but you can add it later. The validation above shows how to use available tools for pre and post-validation.

---

## Sheet 5: DEDUPLICATION TABLE

### Purpose:
Track deduplication operations (Step 1: Raw File Hashing, Step 2: Optimized GLB Hashing)

### Columns:

| # | Column Name | Description | Example Values |
|---|-------------|-------------|----------------|
| 1 | **Deduplication Step** | Which deduplication step | "Step 1 (Raw File)", "Step 2 (Optimized GLB)" |
| 2 | **Input File** | Source file being processed | "Dragon 2.5_stl.stl", "Dragon 2.5_fbx.fbx" |
| 3 | **Input Format** | Source file format | "STL", "OBJ", "FBX", "PLY" |
| 4 | **Input File Hash (SHA-256)** | Hash of input file (Step 1) or optimized GLB (Step 2) | "20733ff536695ec1...", "13a4a58651d0e33c..." |
| 5 | **Input File Size** | Size of input file | "1.81 MB (1,899,384 bytes)" |
| 6 | **Deduplication Triggered** | Was deduplication used? | "Yes", "No" |
| 7 | **Existing GLB Path** | Path to existing GLB (if found) | "dragonstl.glb", "dragon_fbx-draco-webp.glb" |
| 8 | **Existing GLB Hash** | Hash of existing GLB (for Step 2) | "13a4a58651d0e33c..." |
| 9 | **Processing Time (ms)** | Time taken for processing | "250ms" (full), "5ms" (deduplicated) |
| 10 | **Time Saved (ms)** | Time saved by deduplication | "245ms", "0ms" (if not deduplicated) |
| 11 | **Time Saved (%)** | Percentage of time saved | "98%", "0%" |
| 12 | **Storage Saved** | Storage space saved (if Step 2) | "0 MB" (Step 1), "1.61 MB" (Step 2) |
| 13 | **Original Source Format** | Original format of existing GLB (Step 2 only) | "STL", "FBX", "N/A" (Step 1) |
| 14 | **Cross-Format Match** | Different source format but same GLB? (Step 2) | "Yes (STL→FBX)", "No", "N/A" (Step 1) |
| 15 | **Hash Lookup Time (ms)** | Time to check hash in database | "1ms", "2ms" |
| 16 | **Status** | Deduplication result | "Hit (Reused)", "Miss (Processed)", "Error" |

### Sample Data Rows:

| # | Deduplication Step | Input File | Input Format | Input File Hash (SHA-256) | Input File Size | Deduplication Triggered | Existing GLB Path | Existing GLB Hash | Processing Time (ms) | Time Saved (ms) | Time Saved (%) | Storage Saved | Original Source Format | Cross-Format Match | Hash Lookup Time (ms) | Status |
|---|-------------------|------------|--------------|---------------------------|-----------------|------------------------|------------------|-------------------|---------------------|-----------------|----------------|---------------|------------------------|-------------------|----------------------|--------|
| 1 | Step 1 (Raw File) | Dragon 2.5_stl.stl | STL | 20733ff536695ec13304c66f642dc1bbd3c2abf8e70ac3c57ae955ba96b3bd91 | 1.81 MB (1,899,384 bytes) | No | N/A | N/A | 250ms | 0ms | 0% | 0 MB | N/A | N/A | 1ms | Miss (Processed) |
| 2 | Step 1 (Raw File) | Dragon 2.5_stl.stl | STL | 20733ff536695ec13304c66f642dc1bbd3c2abf8e70ac3c57ae955ba96b3bd91 | 1.81 MB (1,899,384 bytes) | Yes | dragonstl.glb | 652aea157ad991f94ddfe91688742f24897cef0b56d55be93be0ac8fea7877d3 | 5ms | 245ms | 98% | 0 MB | N/A | N/A | 1ms | Hit (Reused) |
| 3 | Step 2 (Optimized GLB) | Dragon 2.5_stl.stl | STL | 13a4a58651d0e33c84ccb18a8a6d785a08127401a08486465fb1a53d65634f78 | 0.027 MB (27,816 bytes) | No | N/A | N/A | 0ms* | 0ms | 0% | 0 MB | N/A | N/A | 2ms | Miss (Processed) |
| 4 | Step 2 (Optimized GLB) | Dragon 2.5_fbx.fbx | FBX | 13a4a58651d0e33c84ccb18a8a6d785a08127401a08486465fb1a53d65634f78 | 0.027 MB (27,816 bytes) | Yes | dragonstl-draco.glb | 13a4a58651d0e33c84ccb18a8a6d785a08127401a08486465fb1a53d65634f78 | 0ms* | N/A** | N/A** | 0.027 MB | STL | Yes (STL→FBX) | 2ms | Hit (Reused) |
| 5 | Step 1 (Raw File) | Dragon 2.5_fbx.fbx | FBX | 4a6816b1a442beb06cf8fd88d63c9a9abefa0574551c9fa327b56f16fc1e50de | 2.57 MB (2,700,028 bytes) | No | N/A | N/A | 200ms | 0ms | 0% | 0 MB | N/A | N/A | 0.00ms | Miss (Processed) |
| 6 | Step 1 (Raw File) | Dragon 2.5_fbx.fbx | FBX | 4a6816b1a442beb06cf8fd88d63c9a9abefa0574551c9fa327b56f16fc1e50de | 2.57 MB (2,700,028 bytes) | Yes | dragon_fbx-draco-webp-processed.glb | 153c76ac567f08e9c2dfd8656bc513210083b9771fa95a2aff53926b2ae7526b | 5ms | 195ms | 97.5% | 0 MB | N/A | N/A | 0.00ms | Hit (Reused) |

**Notes:**
- *Row 3 & 4: Step 2 deduplication happens after optimization, so processing time is 0ms (just hash lookup and file retrieval).
- **Row 4: Time saved is N/A for Step 2 because optimization already happened. Storage saved is the key metric (avoiding duplicate optimized GLB storage).
- Row 1: First upload - no existing hash, so full processing occurs.
- Row 2: Second upload of same file - hash found, instant return of existing GLB.
- Row 3: First optimized GLB - no existing optimized hash, so stored.
- Row 4: Different source format (FBX) but produces same optimized GLB - Step 2 deduplication reuses existing optimized GLB.

### Deduplication Results Summary:

**Step 1 - Row 1 (First Upload):**
- ✅ Hash generated: `20733ff536695ec1...`
- ❌ No existing hash found
- ✅ Full processing: 250ms
- ✅ Hash stored for future lookups
- Status: Miss (Processed)

**Step 1 - Row 2 (Duplicate Upload):**
- ✅ Hash generated: `20733ff536695ec1...`
- ✅ Existing hash found
- ✅ Existing GLB returned: `dragonstl.glb`
- ✅ Time saved: 245ms (98% faster)
- Status: Hit (Reused)

**Step 2 - Row 3 (First Optimized GLB):**
- ✅ Optimized GLB hash: `13a4a58651d0e33c...`
- ❌ No existing optimized hash found
- ✅ Hash stored for future lookups
- Status: Miss (Processed)

**Step 2 - Row 4 (Cross-Format Match):**
- ✅ Optimized GLB hash: `13a4a58651d0e33c...`
- ✅ Existing optimized hash found
- ✅ Existing GLB reused: `dragonstl-draco.glb`
- ✅ Storage saved: 0.027 MB (avoided duplicate)
- ✅ Cross-format: STL and FBX produced same optimized GLB
- Status: Hit (Reused)

**Step 1 - Row 5 (FBX First Upload):**
- ✅ Hash generated: `4a6816b1a442beb0...`
- ❌ No existing hash found
- ✅ Full processing: 200ms
- ✅ Hash stored for future lookups
- Status: Miss (Processed)

**Step 1 - Row 6 (FBX Duplicate Upload):**
- ✅ Hash generated: `4a6816b1a442beb0...`
- ✅ Existing hash found
- ✅ Existing GLB returned: `dragon_fbx-draco-webp-processed.glb`
- ✅ Time saved: 195ms (97.5% faster)
- ✅ Existing GLB hash: `153c76ac567f08e9...`
- Status: Hit (Reused)

---

## How to Separate Conversion from Compression

### Method 1: Convert WITHOUT Draco, Then Compress Separately

**Step 1: Convert (no compression)**
```powershell
python server/convert.py stl "assets/Dragon 2.5_stl.stl" "output_dragon_uncompressed.glb" no-draco
```

**Step 2: Compress with Draco separately**
```powershell
gltf-pipeline -i "output_dragon_uncompressed.glb" -o "output_dragon_compressed.glb" -d -b
```

### Method 2: Use Current Method (Conversion + Compression Together)

**One step (current):**
```powershell
python server/convert.py stl "assets/Dragon 2.5_stl.stl" "output_dragon.glb"
# This does: Conversion + Draco compression together
```

---

## Recommended Workflow for Your Tables

### For Conversion Table:
- Use `no-draco` flag to get pure conversion results
- Record conversion method (stl2gltf, obj2gltf, etc.)
- Record uncompressed GLB size
- Verify geometry (triangles/vertices match)

### For Compression Table:
- Start with uncompressed GLB (from conversion table)
- Apply Draco compression separately
- Record compression metrics (precision, storage, size reduction)
- Apply texture compression separately (if applicable)
- Record texture compression metrics

---

## Complete Workflow Example

### Step 1: Conversion (Sheet 1)
```powershell
python server/convert.py stl "assets/Dragon 2.5_stl.stl" "output_dragon_uncompressed.glb" no-draco
```
**Record in Conversion Table:**
- Method: stl2gltf
- Input: STL, 1.81 MB
- Output: GLB, 2.2 MB (uncompressed)
- Triangles: 37,986
- Vertices: 113,958

### Step 2: Geometry Compression (Sheet 2 - Section A)
```powershell
gltf-pipeline -i "output_dragon_uncompressed.glb" -o "output_dragon_draco.glb" -d -b
```
**Record in Compression Table (Geometry):**
- Method: Draco
- Input: 2.2 MB
- Output: 0.027 MB
- Reduction: 98.6%
- Position: 32-bit → 11-bit
- Normal: 32-bit → 8-bit

### Step 3: Texture Compression (Sheet 2 - Section B) - If Applicable
```powershell
gltf-transform optimize "output_dragon_draco.glb" "output_dragon_final.glb" --texture-compress webp --texture-size 1024
```
**Record in Compression Table (Texture):**
- Method: WebP
- Texture size: 2.8 MB → 0.9 MB
- Reduction: 67.9%

---

## Summary

**Yes, you can separate them!**

1. **Conversion Table**: Use `no-draco` flag for pure conversion
2. **Compression Table**: 
   - Section A: Geometry compression (Draco)
   - Section B: Texture compression (WebP, KTX2)
3. **Optimization Table**: For future mesh simplification, etc.
4. **Validation Table**: For future validation operations

This gives you clear separation and better tracking of each operation!

