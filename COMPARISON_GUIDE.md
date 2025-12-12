# FBX to GLB Comparison Guide

## Understanding the Conversion Process

### What Happens Automatically

When you run:
```powershell
python server/convert.py fbx "assets/Samba Dancing.fbx" "output_samba.glb"
```

**This automatically:**
1. ✅ Converts FBX → GLB format
2. ✅ Applies Draco compression (geometry)
3. ❌ Does NOT compress textures (they stay uncompressed)

### The Problem

- **FBX**: No detailed stats available (proprietary format)
- **GLB + Draco**: Automatic (can't disable easily)
- **GLB + Draco + WebP**: After texture compression step

You can only compare: **FBX (basic) → GLB+Draco → GLB+Draco+WebP**

---

## Comparison Workflow

### Step 1: Get Basic FBX Info
```powershell
# File size only (no detailed stats)
dir "assets\Samba Dancing.fbx"
```

### Step 2: Convert to GLB (with Draco - automatic)
```powershell
python server/convert.py fbx "assets/Samba Dancing.fbx" "output_samba.glb"
```

### Step 3: Get Stats for GLB + Draco
```powershell
gltf-pipeline -i "output_samba.glb" --stats
```

### Step 4: Compress Textures (WebP)
```powershell
gltf-transform optimize "output_samba.glb" "output_samba_compressed.glb" --texture-compress webp --texture-size 1024
```

### Step 5: Get Stats for GLB + Draco + WebP
```powershell
gltf-pipeline -i "output_samba_compressed.glb" --stats
```

---

## What You CAN Compare

| Stage | Format | Compression | Stats Available |
|-------|--------|-------------|-----------------|
| **Original** | FBX | None | ❌ Only file size |
| **After Step 2** | GLB | Draco (geometry) | ✅ Full stats |
| **After Step 4** | GLB | Draco + WebP (textures) | ✅ Full stats |

---

## Comparison Table Template

Create a comparison like this:

| Metric | FBX (Original) | GLB + Draco | GLB + Draco + WebP |
|--------|----------------|-------------|-------------------|
| **File size** | [from `dir` command] | [from stats] | [from stats] |
| **Triangles** | ❌ N/A | ✅ [from stats] | ✅ [from stats] |
| **Textures** | ❌ N/A | ✅ [from stats] | ✅ [from stats] |
| **Materials** | ❌ N/A | ✅ [from stats] | ✅ [from stats] |
| **Draw calls** | ❌ N/A | ✅ [from stats] | ✅ [from stats] |

---

## Optional: Disable Draco (For Comparison)

If you want to see GLB WITHOUT Draco compression:

**Modify the command:**
```powershell
python server/convert.py fbx "assets/Samba Dancing.fbx" "output_samba_no_draco.glb" no-draco
```

**Then compare:**
- `output_samba_no_draco.glb` - GLB without Draco
- `output_samba.glb` - GLB with Draco

**Note:** The `no-draco` parameter might not work for FBX (check the code). For OBJ/STL it works.

---

## Recommended Comparison

Since FBX has no stats, compare:

1. **File sizes:**
   - FBX file size (basic)
   - GLB + Draco file size
   - GLB + Draco + WebP file size

2. **After conversion (GLB stats):**
   - Triangles
   - Textures
   - Materials
   - Draw calls

3. **Compression ratios:**
   - FBX → GLB+Draco: X% reduction
   - GLB+Draco → GLB+Draco+WebP: Y% reduction
   - FBX → Final: Z% total reduction

---

## Complete Comparison Script

```powershell
# Activate conda
& C:\Users\Admin\Miniconda3\Scripts\activate.bat 3d-model-convert-to-gltf-pythonocc

# Get FBX file size
echo "=== FBX Original ==="
dir "assets\Samba Dancing.fbx" | findstr "Samba"

# Convert to GLB (with Draco)
echo "=== Converting to GLB + Draco ==="
python server/convert.py fbx "assets/Samba Dancing.fbx" "output_samba.glb"

# Stats for GLB + Draco
echo "=== GLB + Draco Stats ==="
gltf-pipeline -i "output_samba.glb" --stats

# Compress textures
echo "=== Compressing Textures (WebP) ==="
gltf-transform optimize "output_samba.glb" "output_samba_compressed.glb" --texture-compress webp --texture-size 1024

# Stats for GLB + Draco + WebP
echo "=== GLB + Draco + WebP Stats ==="
gltf-pipeline -i "output_samba_compressed.glb" --stats
```

---

## Summary

**You're correct:**
- ✅ Draco is automatic during conversion
- ✅ FBX has no detailed stats
- ✅ You can only compare: FBX (basic) → GLB+Draco → GLB+Draco+WebP

**What to compare:**
- File sizes (all stages)
- GLB stats (after conversion)
- Compression ratios

This gives you a complete picture of the optimization process!

