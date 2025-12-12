# PLY WebP Texture Compression Data

## Texture Compression Results for dragon_ply-draco.glb → dragon_ply-draco-webp.glb

### Input File (Before Texture Compression):
- **File**: dragon_ply-draco.glb
- **Size**: 0.027 MB (27,816 bytes)
- **Texture Count**: 0 (no textures)
- **Images**: 0
- **Format**: GLB (Draco compressed)

### Output File (After Texture Compression):
- **File**: dragon_ply-draco-webp.glb
- **Size**: 0.090 MB (94,028 bytes)
- **Texture Count**: 0 (no textures)
- **Images**: 0
- **Format**: GLB (meshopt compressed, Draco decoded)

### Texture Compression Results:
- **Texture Count**: 0 → 0 (no textures to compress)
- **Texture Format (Before)**: N/A (no textures)
- **Texture Format (After)**: N/A (no textures)
- **Texture Size (Before)**: 0 MB
- **Texture Size (After)**: 0 MB
- **Texture Reduction**: N/A (no textures)
- **Texture Compression Time**: 2 ms (no textures processed)

### Overall File Changes:
- **Total Size Change**: -238.3% (size increase)
- **Input**: 27,816 bytes → **Output**: 94,028 bytes
- **Reason for Size Increase**: 
  - Draco compression was decoded (warn: Decoded KHR_draco_mesh_compression)
  - Replaced with meshopt compression (less efficient for this geometry)
  - Geometry simplification applied (37,986 → 30,023 triangles)

### Other Optimizations Performed:
Since `gltf-transform optimize` is a multi-purpose tool, it performed:
1. **Deduplication** (2ms)
2. **Instance optimization** (2ms)
3. **Palette optimization** (2ms)
4. **Scene flattening** (1ms)
5. **Mesh joining** (12ms)
6. **Vertex welding** (11ms)
7. **Geometry simplification** (56ms) - 37,986 → 30,023 triangles (-21.0%)
8. **Resampling** (2ms)
9. **Scene pruning** (1ms)
10. **Sparse accessor optimization** (11ms)
11. **Texture compression** (2ms) - No textures, so no effect
12. **Meshopt compression** (65ms)

**Total Optimization Time**: ~170ms

### Table Row Data:

| Column | Value |
|--------|-------|
| Compression Method | WebP |
| Input File | dragon_ply-draco.glb |
| Input Size (MB) | 0.027 MB |
| Input Size (Bytes) | 27,816 bytes |
| Texture Count | 0 |
| Texture Format (Before) | N/A (no textures) |
| Texture Format (After) | N/A (no textures) |
| Texture Size (Before) | 0 MB |
| Texture Size (After) | 0 MB |
| Max Resolution (Before) | N/A |
| Max Resolution (After) | N/A |
| Output File | dragon_ply-draco-webp.glb |
| Output Size (MB) | 0.090 MB |
| Output Size (Bytes) | 94,028 bytes |
| Texture Reduction (%) | N/A |
| Total Size Reduction (%) | -238.3% (size increase) |
| Compression Time (ms) | 2 ms (texture step only) |

### Important Notes:
- **No textures in PLY file**: PLY format doesn't support textures, so texture compression had no effect
- **Size increase expected**: When optimizing Draco-compressed files, `gltf-transform optimize` decodes Draco and replaces it with meshopt, which can result in larger file sizes
- **Geometry simplified**: Triangle count reduced from 37,986 to 30,023 (-21.0%)
- **This is optimization, not pure texture compression**: The tool performs multiple optimizations beyond texture compression

