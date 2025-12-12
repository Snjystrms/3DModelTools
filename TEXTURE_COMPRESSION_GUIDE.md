# Texture Compression Guide for GLB Files

## Overview

Currently, this project only compresses **geometry** (with Draco), but **NOT textures**. To compress textures, you need to install additional tools.

## Recommended Tool: gltf-transform

`gltf-transform` is the best tool for texture compression in GLTF/GLB files. It supports:
- **KTX2/Basis Universal** compression (best quality/size ratio)
- **WebP** compression (good browser support)
- **Texture resizing** (reduce resolution)
- **Format conversion** (PNG/JPG → compressed formats)

---

## Installation Commands

### Step 1: Install gltf-transform CLI

```powershell
npm install -g @gltf-transform/cli
```

### Step 2: Verify Installation

```powershell
gltf-transform --version
```

---

## Usage Commands

### Option 1: Compress Textures with KTX2/Basis Universal (Recommended)

**Best quality and compression:**

```powershell
gltf-transform optimize input.glb output.glb --texture-compress ktx2
```

**With quality settings:**

```powershell
gltf-transform optimize input.glb output.glb --texture-compress ktx2 --texture-quality high
```

**Quality options:**
- `high` - Best quality, larger files
- `medium` - Balanced (default)
- `low` - Smaller files, lower quality

### Option 2: Compress Textures with WebP

**Good browser support, smaller files:**

```powershell
gltf-transform optimize input.glb output.glb --texture-compress webp
```

**With quality settings:**

```powershell
gltf-transform optimize input.glb output.glb --texture-compress webp --texture-quality 85
```

**Quality range:** 0-100 (85 is recommended)

### Option 3: Resize Textures (Reduce Resolution)

**Reduce texture resolution to save space:**

```powershell
gltf-transform resize input.glb output.glb --texture-size 1024
```

**Options:**
- `2048` - 2048×2048 max (high quality)
- `1024` - 1024×1024 max (balanced) ← Recommended
- `512` - 512×512 max (small files)
- `256` - 256×256 max (very small, low quality)

### Option 4: Combine Multiple Optimizations

**Compress textures + resize + optimize:**

```powershell
gltf-transform optimize input.glb output.glb --texture-compress ktx2 --texture-size 1024
```

**Full optimization (textures + geometry):**

```powershell
gltf-transform optimize input.glb output.glb --texture-compress ktx2 --texture-size 1024 --draco
```

---

## Complete Workflow

### For Models WITH Textures (OBJ, FBX):

```powershell
# Step 1: Convert to GLB (as usual)
python server/convert.py obj assets/model.obj temp.glb

# Step 2: Compress textures
gltf-transform optimize temp.glb output_compressed.glb --texture-compress ktx2 --texture-size 1024

# Step 3: Clean up
del temp.glb
```

### For Models WITHOUT Textures (STL, STEP, IGES):

```powershell
# Just use normal conversion (no textures to compress)
python server/convert.py stl assets/model.stl output.glb
```

---

## Compression Comparison

| Method | File Size | Quality | Browser Support |
|--------|-----------|---------|-----------------|
| **Uncompressed PNG** | 100% (baseline) | Best | All |
| **KTX2/Basis** | 20-40% | Excellent | Modern browsers |
| **WebP** | 30-50% | Very Good | Most browsers |
| **Resize to 1024** | 25% (of 4K) | Good | All |

---

## Example: Compressing Your Models

### If you have a model with textures:

```powershell
# 1. Convert OBJ/FBX to GLB
python server/convert.py obj "assets/E 45 Aircraft_obj.obj" temp.glb

# 2. Compress textures
gltf-transform optimize temp.glb "output_compressed.glb" --texture-compress ktx2 --texture-size 1024

# 3. Check results
gltf-pipeline -i "output_compressed.glb" --stats
```

---

## Integration with This Project

To add texture compression to the project automatically, you would need to:

1. Modify `server/service/GltfPipeline.py` to add texture compression
2. Or create a post-processing script that runs `gltf-transform` after conversion

---

## Alternative: Online Tools

If you don't want to install tools, you can use online services:

1. **glTF Report**: https://gltf.report/ (analysis only)
2. **iLove3DM**: https://www.ilove3dm.com/compress-model (compression)
3. **3DModelTools**: https://3dmodel.tools/glb-gltf-compressor (compression)

---

## Troubleshooting

### Error: "gltf-transform: command not found"
- Make sure Node.js is installed
- Run: `npm install -g @gltf-transform/cli`
- Restart terminal

### Error: "KTX2 compression failed"
- KTX2 requires additional dependencies
- Try WebP instead: `--texture-compress webp`

### Textures look blurry
- Increase texture size: `--texture-size 2048`
- Or use higher quality: `--texture-quality high`

---

## Summary

**Install:**
```powershell
npm install -g @gltf-transform/cli
```

**Use:**
```powershell
gltf-transform optimize input.glb output.glb --texture-compress ktx2 --texture-size 1024
```

This will compress textures in your GLB files, reducing file size significantly while maintaining good visual quality!

