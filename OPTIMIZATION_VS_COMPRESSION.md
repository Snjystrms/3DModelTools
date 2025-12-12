# Optimization vs Compression - Categorization Guide

## The Issue

`gltf-transform optimize` is a **multi-purpose optimization tool** that performs multiple operations, not just texture compression.

## What `gltf-transform optimize` Actually Does

When you run:
```powershell
gltf-transform optimize input.glb output.glb --texture-compress webp
```

It performs **ALL** of these operations:

### 1. Texture Compression ✅ (Texture Compression Table)
- Compresses textures to WebP format
- Resizes textures (4096×4096 → 2048×2048)
- **Time:** ~1,071ms

### 2. Geometry Simplification ❌ (Optimization Table)
- Reduces triangle count (37,986 → 33,062)
- **Time:** ~152ms
- **Should be in Optimization Table, not Texture Compression**

### 3. Mesh Optimization ❌ (Optimization Table)
- Mesh optimization (meshopt)
- **Time:** ~285ms
- **Should be in Optimization Table**

### 4. Scene Graph Optimization ❌ (Optimization Table)
- Node reduction (170 → 168)
- Scene flattening
- **Time:** ~10ms
- **Should be in Optimization Table**

### 5. Other Optimizations ❌ (Optimization Table)
- Deduplication
- Weld vertices
- Prune unused data
- **Time:** ~463ms

---

## Correct Categorization

### Texture Compression Table (Section B)
**Should contain:**
- ✅ Texture format change (PNG/JPG → WebP)
- ✅ Texture size reduction
- ✅ Texture resolution change (4096×4096 → 2048×2048)
- ✅ Texture compression time (~1,071ms)

**Should NOT contain:**
- ❌ Geometry simplification (triangles reduced)
- ❌ Mesh optimization
- ❌ Scene optimization

### Optimization Table (Sheet 3)
**Should contain:**
- ✅ Triangle reduction (37,986 → 33,062)
- ✅ Node reduction (170 → 168)
- ✅ Mesh optimization
- ✅ Total optimization time (~2,100ms)

---

## Solution: Use Separate Commands

### Option 1: Pure Texture Compression (Recommended for Texture Compression Table)

```powershell
# Texture compression ONLY (no geometry changes)
gltf-transform textureCompress "dragon_fbx-draco.glb" "dragon_fbx-draco-webp-only.glb" --format webp
```

This will:
- ✅ Compress textures only
- ✅ Preserve geometry (37,986 triangles unchanged)
- ✅ Preserve scene structure (170 nodes unchanged)
- ✅ Only change texture format and size

### Option 2: Combined Optimization (For Optimization Table)

```powershell
# Full optimization (textures + geometry + scene)
gltf-transform optimize "dragon_fbx-draco.glb" "dragon_fbx-draco-optimized.glb" --texture-compress webp
```

This will:
- ✅ Compress textures
- ✅ Simplify geometry
- ✅ Optimize mesh
- ✅ Optimize scene

---

## Current Data Analysis

### What We Have (from `gltf-transform optimize`):

**Texture Compression Results:**
- Max Resolution: 4096×4096 → 2048×2048 ✅
- Texture Format: PNG/JPG → WebP ✅
- Texture Count: 3 → 2 (deduplication)
- Texture Size: ~7.9 MB → ~1.0 MB ✅
- Texture Compression Time: 1,071ms ✅

**Geometry Optimization Results (should be in Optimization Table):**
- Triangles: 37,986 → 33,062 (-13%)
- Nodes: 170 → 168 (-2 nodes)
- Total Optimization Time: ~2,100ms

---

## Recommendation

1. **For Texture Compression Table:** Use `gltf-transform textureCompress` command to get pure texture compression metrics
2. **For Optimization Table:** Use the geometry simplification data from `gltf-transform optimize`
3. **Or:** Keep current data but clearly note that it includes combined optimizations

---

## Commands to Get Pure Texture Compression Data

```powershell
# Step 1: Pure texture compression (no geometry changes)
gltf-transform textureCompress "dragon_fbx-draco.glb" "dragon_fbx-draco-webp-pure.glb" --format webp

# Step 2: Get stats
gltf-pipeline -i "dragon_fbx-draco.glb" --stats
gltf-pipeline -i "dragon_fbx-draco-webp-pure.glb" --stats

# Step 3: Compare (geometry should be identical, only textures changed)
```

This will give you accurate texture compression metrics without geometry changes.

