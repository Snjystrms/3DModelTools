# KTX-Software Installation Guide

## Problem
KTX2 compression requires KTX-Software to be installed. Error:
```
✖ Command "ktx" not found. Please install KTX-Software 4.3.0+
```

## Solution Options

### Option 1: Install KTX-Software (For KTX2 Compression)

**Download:**
- Go to: https://github.com/KhronosGroup/KTX-Software/releases
- Download: `KTX-Software-4.3.0-Windows-x64.zip` (or latest version)

**Install:**
1. Extract the ZIP file
2. Add the `bin` folder to your system PATH:
   - Example: `C:\KTX-Software-4.3.0\bin`
   - Or copy `ktx.exe` to a folder already in PATH

**Verify:**
```powershell
ktx --version
```

**Then use:**
```powershell
gltf-transform optimize "output_aircraft.glb" "output_aircraft_compressed.glb" --texture-compress ktx2 --texture-size 1024
```

---

### Option 2: Use WebP Instead (Easier - No Installation Needed)

**WebP compression works without KTX-Software!**

**Command:**
```powershell
gltf-transform optimize "output_aircraft.glb" "output_aircraft_compressed.glb" --texture-compress webp --texture-size 1024
```

**Benefits:**
- ✅ No additional software needed
- ✅ Good compression (60-70% reduction)
- ✅ Works immediately
- ✅ Good browser support

**Comparison:**
- KTX2: Better compression, requires installation
- WebP: Good compression, no installation needed

---

## Recommended: Use WebP (Easier)

Since WebP works without installation, use this command:

```powershell
gltf-transform optimize "output_aircraft.glb" "output_aircraft_compressed.glb" --texture-compress webp --texture-size 1024
```

This will compress textures without needing KTX-Software!

