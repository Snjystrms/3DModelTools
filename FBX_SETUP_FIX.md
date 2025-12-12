# FBX Conversion Setup Fix

## Problem
```
'fbx2gltf' is not recognized as an internal or external command
```

## Solution

The `fbx2gltf.exe` file exists in the `environment` folder, but it's not in your system PATH.

### Quick Fix (Temporary - Current Session Only)

Add to PATH for current PowerShell session:
```powershell
$env:Path += ";C:\Users\Admin\Desktop\glbconverter\3d-model-convert-to-gltf\environment"
```

### Permanent Fix (Recommended)

Add the environment directory to your system PATH:

1. Press `Win + X` → Select "System"
2. Click "Advanced system settings"
3. Click "Environment Variables"
4. Under "System variables" (or "User variables"), find and select "Path"
5. Click "Edit"
6. Click "New"
7. Add: `C:\Users\Admin\Desktop\glbconverter\3d-model-convert-to-gltf\environment`
8. Click "OK" on all dialogs
9. **Restart your terminal** for changes to take effect

### Verify Installation

After adding to PATH, verify it works:
```powershell
fbx2gltf --help
```

---

## Alternative: Use Full Path

If you don't want to modify PATH, you can use the full path:

```powershell
python server/convert.py fbx "assets/Samba Dancing.fbx" "output_samba.glb"
```

But you'll need to modify the code to use the full path, or add it to PATH (recommended).

---

## After Setup

Once `fbx2gltf` is in PATH, the conversion command will work:

```powershell
python server/convert.py fbx "assets/Samba Dancing.fbx" "output_samba.glb"
```

