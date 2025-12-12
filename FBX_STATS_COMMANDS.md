# FBX Stats Commands

## Note
FBX files cannot be analyzed directly. You need to convert to GLB first, then get stats.

## Commands

### Step 1: Convert FBX to GLB
```powershell
python server/convert.py fbx "assets/Samba Dancing.fbx" "output_samba.glb"
```

### Step 2: Get Stats from GLB
```powershell
gltf-pipeline -i "output_samba.glb" --stats
```

## Complete Command Sequence

```powershell
# Activate conda environment first
& C:\Users\Admin\Miniconda3\Scripts\activate.bat 3d-model-convert-to-gltf-pythonocc

# Convert FBX to GLB
python server/convert.py fbx "assets/Samba Dancing.fbx" "output_samba.glb"

# Get stats
gltf-pipeline -i "output_samba.glb" --stats
```

## What Stats You'll Get

- Total byte length of all buffers
- Number of images (textures)
- Draw calls
- Rendered primitives (triangles)
- Nodes
- Meshes
- Materials
- Animations
- External requests

