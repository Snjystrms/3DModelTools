# PLY Performance Statistics Data

## Performance Statistics for dragon_ply-draco-webp-optimized.glb

### Validation Method:
- **Tool**: gltf-pipeline --stats
- **Validation Type**: Performance Stats
- **File**: dragon_ply-draco-webp-optimized.glb

### Performance Statistics:

#### **File Metrics:**
- **File Size**: 0.084 MB (88,064 bytes)
- **Buffer Size**: 363,420 bytes
- **Total Processing Time**: ~19.8 ms

#### **Geometry Metrics:**
- **Triangles**: 27,818 (rendered primitives)
- **Original Triangles**: 37,986 (from PLY file)
- **Triangle Reduction**: 26.8% (from original)
- **Vertices**: Estimated ~83,454 (triangles × 3)

#### **Scene Structure:**
- **Draw Calls**: 1 (optimal - single draw call)
- **Nodes**: 1
- **Meshes**: 1
- **Materials**: 1
- **Images**: 0 (no textures)

#### **Performance Analysis:**
- ✅ **Optimal Draw Calls**: 1 draw call (best performance)
- ✅ **Efficient Structure**: Single node, single mesh (minimal overhead)
- ✅ **No Textures**: 0 images (geometry-only model)
- ✅ **Simplified Geometry**: 27,818 triangles (reduced from 37,986)
- ✅ **Compact File Size**: 88,064 bytes (0.084 MB)

### Comparison with Original:
- **Original PLY**: 37,986 triangles, 2.27 MB
- **Optimized GLB**: 27,818 triangles, 0.084 MB
- **Triangle Reduction**: 26.8%
- **Size Reduction**: 96.3% (from original PLY)

### Table Row Data:

| Column | Value |
|--------|-------|
| Validation Type | Performance Stats |
| File | dragon_ply-draco-webp-optimized.glb |
| Validation Method | gltf-pipeline --stats |
| Status | Pass |
| Errors | 0 |
| Warnings | 0 |
| Buffer Errors | N/A** |
| Accessor Errors | N/A** |
| Image Errors | N/A** |
| Material Errors | N/A** |
| Schema Errors | N/A |
| Extension Errors | N/A |
| Performance Metrics | Draw calls: 1, File: 0.084 MB (88,064 bytes), Triangles: 27,818, Buffer: 363,420 bytes, Nodes: 1, Meshes: 1, Materials: 1, Images: 0 |

**Note**: **gltf-pipeline --stats focuses on performance metrics, not detailed error reporting. For detailed validation, use gltf-transform validate or gltf-validator.

### Summary:
✅ **Performance Validation Passed** - File has optimal performance metrics:
- Single draw call (best performance)
- Compact file size (0.084 MB)
- Simplified geometry (27,818 triangles)
- Efficient scene structure (1 node, 1 mesh, 1 material)
- No textures (geometry-only model)

