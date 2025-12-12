# PLY Optimization Data

## Optimization Results for dragon_ply-draco-webp.glb → dragon_ply-draco-webp-optimized.glb

### Input File (Before Optimization):
- **File**: dragon_ply-draco-webp.glb
- **Size**: 0.090 MB (94,028 bytes)
- **Buffer Size**: 391,372 bytes
- **Triangles**: 30,023
- **Vertices**: ~90,069 (estimated: triangles × 3)
- **Draw Calls**: 1
- **Meshes**: 1
- **Nodes**: 1
- **Materials**: 1
- **Images**: 0

### Output File (After Optimization):
- **File**: dragon_ply-draco-webp-optimized.glb
- **Size**: 0.084 MB (88,064 bytes)
- **Buffer Size**: 363,420 bytes
- **Triangles**: 27,818
- **Vertices**: ~83,454 (estimated: triangles × 3)
- **Draw Calls**: 1 (unchanged)
- **Meshes**: 1 (unchanged)
- **Nodes**: 1 (unchanged)
- **Materials**: 1 (unchanged)
- **Images**: 0

### Optimization Metrics:
- **Size Reduction**: 6.3% (94,028 → 88,064 bytes)
- **Triangle Reduction**: 7.3% (30,023 → 27,818 triangles)
- **Vertex Reduction**: ~7.3% (~90,069 → ~83,454 vertices)
- **Buffer Reduction**: 7.1% (391,372 → 363,420 bytes)
- **Optimization Time**: ~180 ms

### Optimization Steps Performed:
1. **Deduplication** (4ms) - Removed duplicate vertices/textures
2. **Instance optimization** (1ms)
3. **Palette optimization** (2ms)
4. **Scene flattening** (1ms)
5. **Mesh joining** (12ms)
6. **Vertex welding** (17ms)
7. **Geometry simplification** (56ms) - 30,023 → 27,818 triangles (-7.3%)
8. **Resampling** (2ms)
9. **Scene pruning** (1ms)
10. **Sparse accessor optimization** (9ms)
11. **Texture compression** (3ms) - No textures, so minimal effect
12. **Meshopt compression** (75ms) - Applied meshopt compression

**Total Time**: ~180ms

### Important Notes:
- **Warning**: Decoded EXT_meshopt_compression (from previous optimization step)
- **Geometry Simplified**: Triangle count reduced by 7.3%
- **Size Reduction**: Modest 6.3% reduction due to additional optimization on already-optimized file
- **No Structural Changes**: Draw calls, meshes, and nodes remained unchanged (already optimal)
- **Vertex Counts**: Estimated from triangles (triangles × 3), as exact unique vertex counts not available from stats

### Comparison with Other Rows:
- **Row 1 (FBX)**: Larger size reduction (81.8%) due to texture compression
- **Row 2 (FBX optimized)**: Similar modest reduction (4.6%) on already-optimized file
- **Row 3 (STL)**: Size increase (-238.6%) due to Draco decoding
- **Row 4 (PLY)**: Modest reduction (6.3%) on already-optimized meshopt file

### Table Row Data:

| Column | Value |
|--------|-------|
| Optimization Method | gltf-transform optimize |
| Input File | dragon_ply-draco-webp.glb |
| Input Size (MB) | 0.090 MB |
| Input Size (Bytes) | 94,028 bytes |
| Triangles (Before) | 30,023 |
| Triangles (After) | 27,818 |
| Triangle Reduction (%) | 7.3% |
| Vertices (Before) | ~90,069 |
| Vertices (After) | ~83,454 |
| Draw Calls (Before) | 1 |
| Draw Calls (After) | 1 |
| Meshes (Before) | 1 |
| Meshes (After) | 1 |
| Nodes (Before) | 1 |
| Nodes (After) | 1 |
| Output File | dragon_ply-draco-webp-optimized.glb |
| Output Size (MB) | 0.084 MB |
| Output Size (Bytes) | 88,064 bytes |
| Size Reduction (%) | 6.3% |
| Optimization Time (ms) | ~180 ms |

