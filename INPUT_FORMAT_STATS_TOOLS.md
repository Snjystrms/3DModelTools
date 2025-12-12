# Tools to Extract Stats from Input Formats

## Overview

You need to extract geometry metrics (triangles, vertices, etc.) from **input formats** (FBX, STL, OBJ, PLY) to compare with output GLB stats.

---

## Available Tools & Methods

### 1. **STL Files** ✅ (Already Have)

**Tool:** `stl_stats.py` (you already created this)

**Command:**
```powershell
python stl_stats.py "assets/Dragon 2.5_stl.stl"
```

**Extracts:**
- ✅ Triangles
- ✅ Vertices (total)
- ✅ Unique vertices
- ✅ Vertex reuse %
- ✅ File size

---

### 2. **OBJ Files** ⚠️ (Need to Create)

**Option A: Parse OBJ file directly (Python script)**

OBJ files are text-based, easy to parse:
- Count `f` lines = triangles/faces
- Count `v` lines = vertices
- Count `vt` lines = texture coordinates
- Count `vn` lines = normals

**Option B: Use Blender (if installed)**
```python
# Blender Python script
import bpy
bpy.ops.import_scene.obj(filepath="file.obj")
# Get stats from bpy.data
```

**Option C: Use assimp (if available)**
```bash
assimp info file.obj
```

---

### 3. **FBX Files** ❌ (Most Difficult)

**Problem:** FBX is proprietary binary format, hard to parse directly.

**Solutions:**

**Option A: Convert to GLB first (temporary), then get stats**
```powershell
# Convert FBX to GLB (temporary)
python server/convert.py fbx "file.fbx" "temp_stats.glb"
# Get stats
gltf-pipeline -i "temp_stats.glb" --stats
# Delete temp file
del temp_stats.glb
```

**Option B: Use FBX SDK (complex, requires installation)**
- Official Autodesk FBX SDK
- Complex to set up
- Not recommended for quick stats

**Option C: Use Blender (if installed)**
```python
# Blender Python script
import bpy
bpy.ops.import_scene.fbx(filepath="file.fbx")
# Get stats
```

**Option D: Use online tools**
- Upload to https://gltf.report/ (after converting)
- Or use Blender online

---

### 4. **PLY Files** ⚠️ (Not in your project, but requested)

**PLY files are text-based, easy to parse:**
- Header contains vertex count: `element vertex 12345`
- Header contains face count: `element face 6789`
- Parse header, then count

**Tool:** Can create Python script similar to `stl_stats.py`

---

### 5. **STP/STEP Files** ❌ (CAD Format)

**Problem:** CAD format, requires CAD library to parse.

**Solution:** Use pythonocc-core (already installed)
- Read STEP file
- Tessellate to get mesh
- Count triangles/vertices

---

### 6. **IGES Files** ❌ (CAD Format)

**Same as STEP:** Use pythonocc-core

---

## Recommended Solution: Create Unified Stats Tool

Create a Python script that can extract stats from multiple formats:

### `model_stats.py` - Universal Stats Extractor

```python
"""
Extract geometry statistics from various 3D model formats
Supports: STL, OBJ, PLY, and can convert FBX/STEP/IGES to get stats
"""

import os
import sys
import struct

def get_stl_stats(file_path):
    """Extract stats from STL file (binary or ASCII)"""
    # Use existing stl_stats.py logic
    pass

def get_obj_stats(file_path):
    """Extract stats from OBJ file"""
    vertices = 0
    faces = 0
    texture_coords = 0
    normals = 0
    
    with open(file_path, 'r') as f:
        for line in f:
            line = line.strip()
            if line.startswith('v '):  # Vertex
                vertices += 1
            elif line.startswith('f '):  # Face
                faces += 1
            elif line.startswith('vt '):  # Texture coordinate
                texture_coords += 1
            elif line.startswith('vn '):  # Normal
                normals += 1
    
    return {
        'vertices': vertices,
        'faces': faces,
        'triangles': faces,  # OBJ faces are usually triangles
        'texture_coords': texture_coords,
        'normals': normals
    }

def get_ply_stats(file_path):
    """Extract stats from PLY file"""
    vertices = 0
    faces = 0
    
    with open(file_path, 'r') as f:
        for line in f:
            if line.startswith('element vertex'):
                vertices = int(line.split()[2])
            elif line.startswith('element face'):
                faces = int(line.split()[2])
            elif line.startswith('end_header'):
                break
    
    return {
        'vertices': vertices,
        'faces': faces,
        'triangles': faces
    }

def get_fbx_stats_via_conversion(file_path):
    """Get FBX stats by converting to GLB temporarily"""
    import subprocess
    import tempfile
    
    # Create temp GLB file
    temp_glb = file_path + '.temp_stats.glb'
    
    try:
        # Convert FBX to GLB
        subprocess.run([
            'python', 'server/convert.py', 'fbx', file_path, temp_glb
        ], check=True)
        
        # Get stats from GLB
        result = subprocess.run([
            'gltf-pipeline', '-i', temp_glb, '--stats'
        ], capture_output=True, text=True)
        
        # Parse stats
        stats = {}
        for line in result.stdout.split('\n'):
            if 'Rendered primitives' in line:
                stats['triangles'] = int(line.split()[-1])
            elif 'Draw calls' in line:
                stats['draw_calls'] = int(line.split()[-1])
            # ... parse other stats
        
        return stats
    finally:
        # Clean up temp file
        if os.path.exists(temp_glb):
            os.remove(temp_glb)

def main():
    if len(sys.argv) < 2:
        print("Usage: python model_stats.py <model_file>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == '.stl':
        stats = get_stl_stats(file_path)
    elif ext == '.obj':
        stats = get_obj_stats(file_path)
    elif ext == '.ply':
        stats = get_ply_stats(file_path)
    elif ext == '.fbx':
        stats = get_fbx_stats_via_conversion(file_path)
    else:
        print(f"Format {ext} not supported")
        sys.exit(1)
    
    print(f"Statistics for {file_path}:")
    for key, value in stats.items():
        print(f"  {key}: {value}")

if __name__ == '__main__':
    main()
```

---

## Quick Solutions by Format

### STL ✅
```powershell
python stl_stats.py "file.stl"
```

### OBJ ⚠️ (Create script)
```powershell
python obj_stats.py "file.obj"
```

### FBX ❌ (Use conversion method)
```powershell
# Convert temporarily
python server/convert.py fbx "file.fbx" "temp.glb"
gltf-pipeline -i "temp.glb" --stats
del temp.glb
```

### PLY ⚠️ (Create script)
```powershell
python ply_stats.py "file.ply"
```

### STP/STEP ❌ (Use pythonocc-core)
```python
# Requires Python script using pythonocc-core
from OCC.Extend.DataExchange import read_step_file
shapes = read_step_file("file.stp")
# Tessellate and count
```

### IGES ❌ (Use pythonocc-core)
```python
# Similar to STEP
from OCC.Extend.DataExchange import read_iges_file
```

---

## Recommended Approach

### For Your Comparison Table:

1. **STL**: Use `stl_stats.py` ✅ (already have)

2. **OBJ**: Create `obj_stats.py` (easy - text format)

3. **FBX**: Use temporary conversion method:
   ```powershell
   python server/convert.py fbx "file.fbx" "temp_stats.glb"
   gltf-pipeline -i "temp_stats.glb" --stats
   del temp_stats.glb
   ```

4. **STP/IGES**: Use pythonocc-core script (more complex)

5. **PLY**: Create `ply_stats.py` (if needed)

---

## Alternative: Use Blender (If Available)

Blender can read most formats and export stats:

```python
# Blender Python script
import bpy
import sys

file_path = sys.argv[1]
bpy.ops.import_scene.obj(filepath=file_path)  # or .fbx, .ply, etc.

mesh = bpy.context.object.data
print(f"Vertices: {len(mesh.vertices)}")
print(f"Faces: {len(mesh.polygons)}")
print(f"Triangles: {len(mesh.polygons)}")  # If all faces are triangles
```

---

## Summary

| Format | Difficulty | Solution | Status |
|--------|------------|----------|--------|
| **STL** | Easy | `stl_stats.py` | ✅ Done |
| **OBJ** | Easy | Create `obj_stats.py` | ⚠️ Need to create |
| **FBX** | Hard | Temporary conversion | ⚠️ Workaround |
| **PLY** | Easy | Create `ply_stats.py` | ⚠️ Need to create |
| **STP/STEP** | Hard | pythonocc-core script | ⚠️ Complex |
| **IGES** | Hard | pythonocc-core script | ⚠️ Complex |

**Best approach:** Create `obj_stats.py` and `ply_stats.py` for text formats, use temporary conversion for FBX.

