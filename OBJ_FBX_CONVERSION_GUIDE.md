# OBJ & FBX Conversion Guide (With Textures)

## ✅ Yes, Both Support Textures!

- **OBJ files**: Support textures (via .mtl files)
- **FBX files**: Support textures (embedded or external)
- **Your files**: Both have textures available

---

## Commands for Your Files

### 1. E 45 Aircraft (OBJ) - WITH TEXTURES

**Step 1: Conversion (includes Draco compression)**
```powershell
python server/convert.py obj "assets/E 45 Aircraft_obj.obj" "output_aircraft.glb"
```

**Step 2: Texture Compression (WebP - Recommended, no installation needed)**
```powershell
gltf-transform optimize "output_aircraft.glb" "output_aircraft_compressed.glb" --texture-compress webp --texture-size 1024
```

**Alternative: KTX2 (requires KTX-Software installation)**
```powershell
gltf-transform optimize "output_aircraft.glb" "output_aircraft_compressed.glb" --texture-compress ktx2 --texture-size 1024
```
*Note: KTX2 requires installing KTX-Software from https://github.com/KhronosGroup/KTX-Software*

**Step 3: Stats**
```powershell
gltf-pipeline -i "output_aircraft_compressed.glb" --stats
```

---

### 2. Samba Dancing (FBX) - WITH TEXTURES

**Step 1: Conversion (includes Draco compression)**
```powershell
python server/convert.py fbx "assets/Samba Dancing.fbx" "output_samba.glb"
```

**Step 2: Texture Compression (KTX2)**
```powershell
gltf-transform optimize "output_samba.glb" "output_samba_compressed.glb" --texture-compress ktx2 --texture-size 1024
```

**Step 3: Stats**
```powershell
gltf-pipeline -i "output_samba_compressed.glb" --stats
```

---

## What Happens

### Conversion (Step 1):
- ✅ Converts OBJ/FBX → GLB
- ✅ Preserves textures
- ✅ Applies Draco compression (geometry)
- ✅ Textures: NOT compressed yet

### Texture Compression (Step 2):
- ✅ Compresses texture images (WebP or KTX2)
- ✅ Resizes textures to max 1024×1024
- ✅ Reduces texture file size by 60-80%
- ✅ Final optimized GLB

---

## Complete Workflow

### For OBJ:
```powershell
# Convert + Draco
python server/convert.py obj "assets/E 45 Aircraft_obj.obj" "output_aircraft.glb"

# Compress textures (WebP - no installation needed)
gltf-transform optimize "output_aircraft.glb" "output_aircraft_compressed.glb" --texture-compress webp --texture-size 1024

# Check stats
gltf-pipeline -i "output_aircraft_compressed.glb" --stats
```

### For FBX:
```powershell
# Convert + Draco
python server/convert.py fbx "assets/Samba Dancing.fbx" "output_samba.glb"

# Compress textures (WebP - no installation needed)
gltf-transform optimize "output_samba.glb" "output_samba_compressed.glb" --texture-compress webp --texture-size 1024

# Check stats
gltf-pipeline -i "output_samba_compressed.glb" --stats
```

---

## Expected Results

### Before:
- OBJ/FBX file + texture images
- Large file size
- Uncompressed textures

### After Step 1 (Conversion):
- GLB file with textures
- Geometry compressed (Draco)
- Textures: Still uncompressed

### After Step 2 (Texture Compression):
- GLB file with compressed textures
- Geometry: Compressed (Draco)
- Textures: Compressed (WebP or KTX2)
- **Total size: 70-90% smaller**

---

## Quick Reference

| File | Format | Has Textures | Commands Work? |
|------|--------|--------------|----------------|
| E 45 Aircraft_obj.obj | OBJ | ✅ Yes | ✅ Yes |
| Samba Dancing.fbx | FBX | ✅ Yes | ✅ Yes |
| Dragon 2.5_stl.stl | STL | ❌ No | ✅ Yes (no texture compression needed) |

---

## Notes

1. **OBJ files** need textures in the same folder (or path specified in .mtl file)
2. **FBX files** may have embedded textures or external files
3. **Texture compression** only works if textures are present
4. **Draco compression** happens automatically during conversion
5. **Texture compression** requires Step 2 (separate command)
6. **WebP** works without installation (recommended)
7. **KTX2** requires KTX-Software installation (better compression)

