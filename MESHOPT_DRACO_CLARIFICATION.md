# Meshopt & Draco Clarification

## Answers to Your Questions

---

## 1. What Does `gltf-transform optimize` Actually Do?

### **It's NOT just meshopt!** It performs **12 different operations**:

When you run:
```powershell
gltf-transform optimize input.glb output.glb --texture-compress webp
```

It performs **ALL** of these steps:

1. **Deduplication** (dedup) - Removes duplicate vertices, textures, materials
2. **Instance optimization** - Optimizes instanced meshes
3. **Palette optimization** - Optimizes color palettes
4. **Scene flattening** (flatten) - Simplifies scene graph
5. **Mesh joining** (join) - Merges compatible meshes
6. **Vertex welding** (weld) - Welds nearby vertices
7. **Geometry simplification** (simplify) - Reduces triangle count
8. **Resampling** - Resamples animations/textures
9. **Scene pruning** (prune) - Removes unused nodes/materials
10. **Sparse accessor optimization** (sparse) - Optimizes sparse data
11. **Texture compression** (textureCompress) - Compresses textures (WebP/KTX2)
12. **Meshopt compression** (meshopt) - Applies meshopt compression

### **So meshopt is just ONE of 12 operations!**

---

## 2. Are Meshopt and Draco in the Same Category?

### **YES - Both are Geometry Compression methods**

| Method | Category | Type | How It Works |
|--------|----------|------|--------------|
| **Draco** | Geometry Compression | Lossy | Quantization (32-bit → 11-bit) |
| **Meshopt** | Geometry Compression | Lossless | Mesh optimization + compression |

### **Key Differences:**

**Draco:**
- Lossy compression (reduces precision)
- Quantizes vertex positions (32-bit float → 11-bit integer)
- Quantizes normals (32-bit float → 8-bit integer)
- Better compression ratio (typically 90-98% reduction)
- glTF Extension: `KHR_draco_mesh_compression`

**Meshopt:**
- Lossless compression (preserves precision)
- Optimizes mesh structure
- Better for some use cases (faster decoding)
- Typically 50-70% reduction
- glTF Extension: `EXT_meshopt_compression`

### **They're Alternatives, Not Additions:**
- You can use **Draco OR Meshopt**, not both at the same time
- When `gltf-transform optimize` runs on a Draco file, it **decodes Draco first**, then applies meshopt
- This is why file size can increase when optimizing Draco files

---

## 3. Can You Use Meshopt Separately (Besides Draco)?

### **YES! You can use meshopt separately**

### **Current Workflow:**
```
GLB (no compression) → Draco → WebP → Optimize (decodes Draco, applies meshopt)
```

### **Alternative Workflow (Meshopt Instead of Draco):**
```
GLB (no compression) → Meshopt → WebP → Optimize (further meshopt)
```

### **How to Apply Meshopt Separately:**

**Option 1: Use meshopt directly (without Draco)**
```powershell
# Convert without Draco
python server/convert.py stl "assets/Dragon 2.5_stl.stl" "dragonstl.glb" no-draco

# Apply meshopt compression
gltf-transform optimize "dragonstl.glb" "dragonstl-meshopt.glb"
```

**Option 2: Use meshopt on Draco file (replaces Draco)**
```powershell
# Start with Draco
python server/convert.py stl "assets/Dragon 2.5_stl.stl" "dragonstl-draco.glb"

# Apply meshopt (will decode Draco, apply meshopt)
gltf-transform optimize "dragonstl-draco.glb" "dragonstl-meshopt.glb"
```

---

## Summary

### **1. `gltf-transform optimize` does:**
- ✅ 12 different operations (not just meshopt)
- ✅ Includes: dedup, simplify, weld, prune, textureCompress, **meshopt**, etc.
- ✅ Meshopt is just one step in the pipeline

### **2. Meshopt and Draco:**
- ✅ Both are **Geometry Compression** methods
- ✅ They're **alternatives** (use one or the other, not both)
- ✅ Draco: Lossy, better compression (90-98%)
- ✅ Meshopt: Lossless, faster decoding (50-70%)

### **3. Using Meshopt Separately:**
- ✅ **YES, you can!**
- ✅ Apply meshopt instead of Draco
- ✅ Or apply meshopt after Draco (replaces Draco)
- ✅ This would give you a separate row in your Compression Table

---

## Recommendation for Your Sheets

### **Compression Table - Section A (Geometry Compression):**

You can have **separate rows** for:
- **Row X**: Draco compression (GLB → Draco GLB)
- **Row Y**: Meshopt compression (GLB → Meshopt GLB)

**Example:**
```
Row 1: Draco compression (dragonstl.glb → dragonstl-draco.glb)
Row 2: Meshopt compression (dragonstl.glb → dragonstl-meshopt.glb)
```

This would let you compare:
- Draco vs Meshopt compression ratios
- File sizes
- Performance differences

---

## Current Status

**What you've been doing:**
- Using `gltf-transform optimize` which includes meshopt
- But it also does many other optimizations (simplify, dedup, etc.)
- So meshopt is mixed with other operations

**What you could do:**
- Use meshopt separately for pure geometry compression comparison
- Add a separate row in Compression Table for meshopt-only compression
- Compare Draco vs Meshopt side-by-side

