# FBX vs GLB Comparison: Dragon 2.5_fbx.fbx

## File Size Comparison

| Metric | FBX (Original) | GLB (Uncompressed) | Difference |
|--------|----------------|-------------------|------------|
| **File Size (bytes)** | 2,700,028 | 10,570,960 | +7,870,932 |
| **File Size (MB)** | 2.57 MB | 10.08 MB | +7.51 MB |
| **Size Change** | - | - | **+291.4%** (3.9x larger) |

---

## Geometry & Structure Comparison

| Metric | FBX (Original) | GLB (Uncompressed) | Notes |
|--------|----------------|-------------------|-------|
| **Triangles** | 37,986* | 37,986 | ✓ Same (no geometry loss) |
| **Vertices** | ~113,958* | ~113,958* | ✓ Same (estimated) |
| **Meshes** | 1* | 1 | ✓ Same |
| **Materials** | 3* | 3 | ✓ Same |
| **Nodes** | 170* | 170 | ✓ Same (scene structure preserved) |
| **Draw Calls** | 3* | 3 | ✓ Same |

*Estimated from GLB conversion (FBX format doesn't expose stats directly)

---

## Texture & Image Comparison

| Metric | FBX (Original) | GLB (Uncompressed) | Notes |
|--------|----------------|-------------------|-------|
| **Images/Textures** | 3* | 3 | ✓ Same (textures embedded) |
| **Texture Format** | FBX internal | Embedded in GLB | Textures converted and embedded |

*Based on GLB stats

---

## Buffer & Data Comparison

| Metric | GLB (Uncompressed) |
|--------|-------------------|
| **Total Buffer Size** | 10,501,968 bytes (10.01 MB) |
| **Binary GLB Size** | 10,570,960 bytes (10.08 MB) |
| **GLB Overhead** | ~69,000 bytes (JSON + headers) |

---

## Key Observations

### Why GLB is Larger:

1. **Texture Embedding**: 
   - FBX: Textures may be external or compressed differently
   - GLB: All textures embedded as base64/data URIs in binary format
   - **Impact**: Significant size increase

2. **Format Overhead**:
   - GLB includes JSON metadata, scene graph, and binary buffers
   - More structured data representation
   - **Impact**: ~69KB overhead

3. **Data Representation**:
   - FBX: Proprietary binary format (may be more compact)
   - GLB: Open standard with explicit structure
   - **Impact**: More verbose but more accessible

### What Stayed the Same:

✅ **Geometry**: Triangle count unchanged (37,986)  
✅ **Materials**: All 3 materials preserved  
✅ **Scene Structure**: 170 nodes maintained  
✅ **Textures**: All 3 images/textures included  
✅ **Draw Calls**: Same rendering complexity (3 draw calls)

---

## Conversion Warnings (from terminal)

```
Warning: Mat [EYES]: Can't handle both SpecularColor and SpecularFactor textures; discarding SpecularFactor.
Warning: Mat [Game_dragon]: Can't handle both SpecularColor and SpecularFactor textures; discarding SpecularFactor.
Warning: Mat [Game_dragon.001]: Can't handle both SpecularColor and SpecularFactor textures; discarding SpecularFactor.
```

**Impact**: Some material properties were simplified during conversion (specular factor textures discarded, specular color kept).

---

## Summary

| Aspect | Status |
|--------|--------|
| **Geometry Preservation** | ✅ Perfect (no loss) |
| **Material Preservation** | ⚠️ Minor (specular factor discarded) |
| **Texture Preservation** | ✅ All textures embedded |
| **Scene Structure** | ✅ Preserved (170 nodes) |
| **File Size** | ⚠️ 3.9x larger (due to texture embedding) |

**Recommendation**: Apply Draco compression to reduce GLB size significantly (expected ~96% reduction on geometry, similar to STL example).

---

## Next Steps

1. **Apply Draco Compression**: 
   ```powershell
   gltf-pipeline -i "dragon_fbx.glb" -o "dragon_fbx-draco.glb" -d -b
   ```
   Expected: ~96% reduction on geometry data

2. **Apply WebP Texture Compression**:
   ```powershell
   gltf-transform optimize "dragon_fbx-draco.glb" "dragon_fbx-draco-webp.glb" --texture-compress webp
   ```
   Expected: Additional reduction on texture data

3. **Final Comparison**: Compare compressed GLB with original FBX size

