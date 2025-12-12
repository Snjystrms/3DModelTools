# Code Snippets Reference

## Overview
This document provides code snippets for all tools and methods used in the 3D Model Conversion and Processing Pipeline. These snippets can be referenced in your sheets or documentation.

---

## 1. Conversion Methods

### 1.1 STL to GLB Conversion (stl2gltf)

**File:** `server/service/stl2gltf.py`

```python
def stl_to_gltf(path_to_stl, out_path, is_binary):
    """
    Convert STL file to GLTF/GLB format.
    
    Args:
        path_to_stl: Path to input STL file
        out_path: Path to output GLTF/GLB file
        is_binary: True for GLB (binary), False for GLTF (text)
    """
    # STL parsing and GLTF structure creation
    # Returns: Path to output file
```

**Usage in Convert.py:**
```python
# server/service/Convert.py
stl_to_gltf(convert_stl_path, convert_gltf_path, is_bin)
```

**Command Line:**
```python
# server/convert.py
python server/convert.py stl "input.stl" "output.glb"
```

---

### 1.2 FBX to GLB Conversion (fbx2gltf)

**File:** `server/service/GltfPipeline.py`

```python
def fbx2gltf(input_path, out_path, is_binary=True, need_draco=True):
    """Convert FBX file to GLB/GLTF format."""
    # Use full path to fbx2gltf.exe
    script_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    fbx2gltf_path = os.path.join(script_dir, 'environment', 'fbx2gltf.exe')
    
    # Fallback to just 'fbx2gltf' if full path doesn't exist
    if not os.path.exists(fbx2gltf_path):
        fbx2gltf_cmd = 'fbx2gltf'
    else:
        fbx2gltf_cmd = fbx2gltf_path
    
    command = fbx2gltf_cmd + ' ' + ('-d' if need_draco else '') + ' -i "' + input_path + '" -o "' + out_path + '"'
    if is_binary:
        command += ' -b'
    os.system(command)
    
    if os.path.exists(out_path):
        return out_path
    else:
        return False
```

**Command Line:**
```bash
fbx2gltf -i "input.fbx" -o "output.glb" -b
```

---

### 1.3 OBJ to GLB Conversion (obj2gltf)

**File:** `server/service/GltfPipeline.py`

```python
def obj2gltf(input_path, out_path, is_binary=True, need_draco=True):
    """Convert OBJ file to GLB/GLTF format."""
    command = 'obj2gltf -i "' + input_path + '" -o "' + out_path + '"'
    
    if is_binary:
        command += ' -b'
    else:
        command += ' -s'
    
    os.system(command)
    
    if os.path.exists(out_path):
        if need_draco:
            return gltf_pipeline(out_path, out_path, is_binary)
        else:
            return out_path
    else:
        return False
```

**Command Line:**
```bash
obj2gltf -i "input.obj" -o "output.glb" -b
```

---

### 1.4 PLY to GLB Conversion (ply2gltf)

**File:** `server/service/ply2gltf.py`

```python
def ply_to_gltf(path_to_ply, out_path, is_binary):
    """
    Convert PLY file to GLTF/GLB format.
    
    Args:
        path_to_ply: Path to input PLY file
        out_path: Path to output GLTF/GLB file
        is_binary: True for GLB (binary), False for GLTF (text)
    """
    # PLY parsing and GLTF structure creation
    # Returns: Path to output file
```

**Command Line:**
```python
python server/service/ply2gltf.py "input.ply" "output.glb"
```

---

## 2. Compression Methods

### 2.1 Draco Geometry Compression

**File:** `server/service/GltfPipeline.py`

```python
def gltf_pipeline(input_path, out_path, is_binary=True):
    """Apply Draco compression to GLTF/GLB file."""
    command = 'gltf-pipeline -i "' + input_path + '" -o "' + out_path + '" -d'
    
    if is_binary:
        command += ' -b'
    else:
        command += ' -s'
    
    print("gltf pipeline command:", command)
    os.system(command)
    
    # exists means success
    return os.path.exists(out_path)
```

**Command Line:**
```bash
gltf-pipeline -i "input.glb" -o "output.glb" -d -b
```

**Usage in STL Conversion:**
```python
# server/service/Convert.py
if need_draco:
    if not gltf_pipeline(convert_gltf_path, dist_convert_gltf_path, is_bin):
        raise ConvertException('gltf draco fail, file:' + convert_gltf_path)
```

---

### 2.2 Meshopt Geometry Compression

**Command Line (via gltf-transform):**
```bash
gltf-transform optimize "input.glb" "output.glb"
# Meshopt is included in optimize pipeline
```

**Python Integration (if needed):**
```python
import subprocess

def apply_meshopt(input_path, output_path):
    """Apply meshopt compression via gltf-transform."""
    command = ['gltf-transform', 'optimize', input_path, output_path]
    result = subprocess.run(command, capture_output=True, text=True)
    return result.returncode == 0
```

---

### 2.3 WebP Texture Compression

**Command Line:**
```bash
gltf-transform optimize "input.glb" "output.glb" --texture-compress webp
```

**Python Integration:**
```python
import subprocess

def compress_textures_webp(input_path, output_path, texture_size=1024):
    """Compress textures using WebP format."""
    command = [
        'gltf-transform', 'optimize',
        input_path, output_path,
        '--texture-compress', 'webp',
        '--texture-size', str(texture_size)
    ]
    result = subprocess.run(command, capture_output=True, text=True)
    return result.returncode == 0
```

---

### 2.4 KTX2 Texture Compression

**Command Line:**
```bash
gltf-transform optimize "input.glb" "output.glb" --texture-compress ktx2
```

**Python Integration:**
```python
import subprocess

def compress_textures_ktx2(input_path, output_path, texture_size=1024):
    """Compress textures using KTX2 format (requires KTX-Software)."""
    command = [
        'gltf-transform', 'optimize',
        input_path, output_path,
        '--texture-compress', 'ktx2',
        '--texture-size', str(texture_size)
    ]
    result = subprocess.run(command, capture_output=True, text=True)
    return result.returncode == 0
```

---

## 3. Optimization Methods

### 3.1 gltf-transform Optimize (Full Pipeline)

**Command Line:**
```bash
gltf-transform optimize "input.glb" "output.glb"
```

**With Options:**
```bash
# Without compression
gltf-transform optimize "input.glb" "output.glb" --compress false

# With texture compression
gltf-transform optimize "input.glb" "output.glb" --texture-compress webp

# With texture compression and resizing
gltf-transform optimize "input.glb" "output.glb" --texture-compress ktx2 --texture-size 1024
```

**Python Integration:**
```python
import subprocess

def optimize_glb(input_path, output_path, compress=True, texture_compress=None, texture_size=None):
    """Run gltf-transform optimize pipeline."""
    command = ['gltf-transform', 'optimize', input_path, output_path]
    
    if not compress:
        command.extend(['--compress', 'false'])
    
    if texture_compress:
        command.extend(['--texture-compress', texture_compress])
        if texture_size:
            command.extend(['--texture-size', str(texture_size)])
    
    result = subprocess.run(command, capture_output=True, text=True)
    return result.returncode == 0
```

---

## 4. Pre-Validation Methods

### 4.1 STL Statistics (stl_stats.py)

**File:** `stl_stats.py`

```python
def analyze_stl_binary(file_path):
    """Analyze binary STL file and return statistics."""
    header_bytes = 80
    unsigned_long_int_bytes = 4
    float_bytes = 4
    vec3_bytes = 4 * 3
    spacer_bytes = 2
    
    stats = {
        'file_size': 0,
        'is_binary': True,
        'num_faces': 0,
        'num_vertices': 0,
        'num_unique_vertices': 0,
        'file_size_bytes': 0,
        'estimated_vertex_count': 0
    }
    
    try:
        file_size = os.path.getsize(file_path)
        stats['file_size'] = file_size
        stats['file_size_bytes'] = file_size
        
        with open(file_path, "rb") as f:
            # Skip header
            f.seek(header_bytes)
            
            # Read number of faces
            num_faces_bytes = f.read(unsigned_long_int_bytes)
            num_faces = struct.unpack("<I", num_faces_bytes)[0]
            stats['num_faces'] = num_faces
            
            # Calculate expected file size
            expected_size = header_bytes + unsigned_long_int_bytes + num_faces * (
                vec3_bytes * 3 + spacer_bytes + vec3_bytes)
            
            # Each face has 3 vertices
            estimated_vertices = num_faces * 3
            stats['estimated_vertex_count'] = estimated_vertices
            
            # Read all vertices to count unique ones
            vertices = set()
            unpack_face = struct.Struct("<12fH").unpack
            
            for _ in range(num_faces):
                face_data = f.read(50)  # 12 floats + 2 bytes spacer
                if len(face_data) < 50:
                    break
                face = unpack_face(face_data)
                # Extract 3 vertices
                v1 = (face[3], face[4], face[5])
                v2 = (face[6], face[7], face[8])
                v3 = (face[9], face[10], face[11])
                vertices.add(v1)
                vertices.add(v2)
                vertices.add(v3)
            
            stats['num_unique_vertices'] = len(vertices)
            stats['num_vertices'] = num_faces * 3
            
    except Exception as e:
        print(f"Error reading binary STL: {e}")
        return None
    
    return stats
```

**Command Line:**
```bash
python stl_stats.py "input.stl"
```

---

### 4.2 FBX Statistics (fbx_stats.py)

**File:** `fbx_stats.py`

```python
# Similar structure to stl_stats.py
# Analyzes FBX file format and extracts statistics
```

**Command Line:**
```bash
python fbx_stats.py "input.fbx"
```

---

### 4.3 PLY Statistics (ply_stats.py)

**File:** `ply_stats.py`

```python
# Similar structure to stl_stats.py
# Analyzes PLY file format (ASCII or binary) and extracts statistics
```

**Command Line:**
```bash
python ply_stats.py "input.ply"
```

---

### 4.4 OBJ Statistics (obj_stats.py)

**File:** `obj_stats.py`

```python
# Similar structure to stl_stats.py
# Analyzes OBJ file format and extracts statistics including MTL references
```

**Command Line:**
```bash
python obj_stats.py "input.obj"
```

---

## 5. Post-Validation Methods

### 5.1 gltf-transform Validate (Schema Validation)

**Command Line:**
```bash
gltf-transform validate "input.glb"
```

**Python Integration:**
```python
import subprocess

def validate_glb_schema(glb_path):
    """Validate GLB file schema using gltf-transform."""
    command = ['gltf-transform', 'validate', glb_path]
    result = subprocess.run(command, capture_output=True, text=True)
    
    # Parse output for errors/warnings
    return {
        'returncode': result.returncode,
        'stdout': result.stdout,
        'stderr': result.stderr,
        'valid': result.returncode == 0
    }
```

---

### 5.2 gltf-pipeline --stats (Performance Statistics)

**Command Line:**
```bash
gltf-pipeline -i "input.glb" --stats
```

**Python Integration:**
```python
import subprocess
import re

def get_glb_stats(glb_path):
    """Get performance statistics from GLB file."""
    command = ['gltf-pipeline', '-i', glb_path, '--stats']
    result = subprocess.run(command, capture_output=True, text=True)
    
    # Parse output
    stats = {}
    if result.returncode == 0:
        output = result.stdout
        # Extract statistics from output
        # Example: "Rendered primitives (e.g., triangles): 37986"
        triangle_match = re.search(r'triangles\): (\d+)', output)
        if triangle_match:
            stats['triangles'] = int(triangle_match.group(1))
        
        # Extract other stats similarly
        buffer_match = re.search(r'Total byte length of all buffers: (\d+)', output)
        if buffer_match:
            stats['buffer_size'] = int(buffer_match.group(1))
    
    return stats
```

---

## 6. Deduplication Methods

### 6.1 SHA-256 File Hashing

**File:** `server/service/hash_utils.py`

```python
import hashlib
import os

def get_file_hash(file_path):
    """
    Generate SHA-256 hash of a file.
    
    Args:
        file_path (str): Path to the file
        
    Returns:
        str: SHA-256 hash in hexadecimal format
        
    Raises:
        FileNotFoundError: If file doesn't exist
        IOError: If file can't be read
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    if not os.path.isfile(file_path):
        raise ValueError(f"Path is not a file: {file_path}")
    
    sha256_hash = hashlib.sha256()
    
    try:
        with open(file_path, "rb") as f:
            # Read file in chunks to handle large files efficiently
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
    except IOError as e:
        raise IOError(f"Error reading file {file_path}: {e}")
    
    return sha256_hash.hexdigest()
```

**Usage:**
```python
from server.service.hash_utils import get_file_hash

file_hash = get_file_hash("path/to/file.stl")
print(f"SHA-256: {file_hash}")
```

---

### 6.2 Hash Storage (Deduplication Database)

**File:** `server/service/hash_storage.py`

```python
import json
import os
import time

class HashStorage:
    """Simple file-based hash storage for deduplication."""
    
    def __init__(self, storage_dir="hash_storage"):
        """Initialize hash storage."""
        self.storage_dir = storage_dir
        self.raw_hashes_file = os.path.join(storage_dir, "raw_file_hashes.json")
        self.optimized_hashes_file = os.path.join(storage_dir, "optimized_glb_hashes.json")
        
        # Create storage directory if it doesn't exist
        os.makedirs(storage_dir, exist_ok=True)
        
        # Initialize hash databases
        self.raw_hashes = self._load_hashes(self.raw_hashes_file)
        self.optimized_hashes = self._load_hashes(self.optimized_hashes_file)
    
    def check_raw_file_hash(self, file_hash, file_format=None, file_size=None):
        """Check if raw file hash exists (Dedup Step 1)."""
        if file_hash in self.raw_hashes:
            return self.raw_hashes[file_hash]
        return None
    
    def store_raw_file_hash(self, file_hash, glb_path, file_format=None, file_size=None):
        """Store raw file hash (Dedup Step 1)."""
        self.raw_hashes[file_hash] = {
            "glb_path": glb_path,
            "file_format": file_format,
            "file_size": file_size,
            "created_at": time.time()
        }
        self._save_hashes(self.raw_hashes_file, self.raw_hashes)
    
    def check_optimized_glb_hash(self, glb_hash):
        """Check if optimized GLB hash exists (Dedup Step 2)."""
        if glb_hash in self.optimized_hashes:
            return self.optimized_hashes[glb_hash]
        return None
    
    def store_optimized_glb_hash(self, glb_hash, glb_path, file_size=None, 
                                  triangles=None, vertices=None, textures=None):
        """Store optimized GLB hash (Dedup Step 2)."""
        self.optimized_hashes[glb_hash] = {
            "glb_path": glb_path,
            "file_size": file_size,
            "triangles": triangles,
            "vertices": vertices,
            "textures": textures,
            "created_at": time.time()
        }
        self._save_hashes(self.optimized_hashes_file, self.optimized_hashes)
```

**Usage in RPC Server:**
```python
# server/rpc_server.py
from service.hash_storage import HashStorage
from service.hash_utils import get_file_hash

class ConverterService:
    def __init__(self):
        self.hash_storage = HashStorage()
    
    def convertToGltf(self, request, context):
        # Step 3: Raw File Hashing (Dedup Step 1)
        raw_file_hash = get_file_hash(source_model_path)
        existing_record = self.hash_storage.check_raw_file_hash(
            raw_file_hash, 
            file_format=request.type,
            file_size=file_size
        )
        
        if existing_record:
            # Return existing GLB without processing
            return existing_record.get("glb_path")
        
        # ... process file ...
        
        # Step 8: Optimized File Hashing (Dedup Step 2)
        optimized_hash = get_file_hash(result)
        existing_optimized = self.hash_storage.check_optimized_glb_hash(optimized_hash)
        
        if existing_optimized:
            # Use existing optimized GLB
            return existing_optimized.get("glb_path")
        
        # Store new hash
        self.hash_storage.store_optimized_glb_hash(
            optimized_hash, result, file_size, triangles, vertices, textures
        )
```

---

## 7. Integration Example (Complete Pipeline)

**File:** `server/rpc_server.py` (simplified)

```python
class ConverterService:
    def __init__(self):
        self.hash_storage = HashStorage()
    
    def convertToGltf(self, request, context):
        # 1. Upload and save file
        up_service = upload.Upload()
        up_service.save(request.file).unzip_save_file_with_clear_source()
        
        # 2. Find source model
        source_model_path = up_service.get_save_path()
        
        # 3. Pre-validation (optional)
        # python stl_stats.py source_model_path
        
        # 4. Raw File Hashing (Dedup Step 1)
        raw_file_hash = get_file_hash(source_model_path)
        existing = self.hash_storage.check_raw_file_hash(raw_file_hash)
        if existing:
            return existing["glb_path"]
        
        # 5. Format Conversion
        model = Convert.ModelFactory.make_model(request.type)
        result = model.handler(source_model_path, request.isBin, request.needDraco)
        
        # 6. Store raw file hash
        self.hash_storage.store_raw_file_hash(
            raw_file_hash, result, request.type, os.path.getsize(source_model_path)
        )
        
        # 7. Optimization (optional, via gltf-transform)
        # gltf-transform optimize result optimized_result.glb
        
        # 8. Optimized File Hashing (Dedup Step 2)
        optimized_hash = get_file_hash(result)
        existing_opt = self.hash_storage.check_optimized_glb_hash(optimized_hash)
        if existing_opt:
            return existing_opt["glb_path"]
        
        # 9. Post-validation (optional)
        # gltf-transform validate result
        # gltf-pipeline -i result --stats
        
        # 10. Store optimized hash
        self.hash_storage.store_optimized_glb_hash(optimized_hash, result)
        
        return result
```

---

## 8. How to Use in Your Sheets

### Option 1: Add Code Snippet Column
Add a new column "Code Snippet" or "Implementation" to your tables:

| Tool | Method | Code Snippet | File Location |
|------|--------|--------------|---------------|
| stl2gltf | STL Conversion | `stl_to_gltf(path, out, is_binary)` | `server/service/stl2gltf.py` |
| Draco | Geometry Compression | `gltf_pipeline(input, out, is_binary)` | `server/service/GltfPipeline.py` |

### Option 2: Reference Document
Link to this document in your sheets:
- **Code Reference:** See `CODE_SNIPPETS_REFERENCE.md` section [X]

### Option 3: Inline Code Blocks
Add code blocks directly in your sheet notes:
```markdown
**Implementation:**
```python
def gltf_pipeline(input_path, out_path, is_binary=True):
    command = 'gltf-pipeline -i "' + input_path + '" -o "' + out_path + '" -d'
    # ...
```
```

---

## Summary

This document provides:
- ✅ Code snippets for all conversion methods
- ✅ Code snippets for all compression methods
- ✅ Code snippets for optimization methods
- ✅ Code snippets for validation methods
- ✅ Code snippets for deduplication methods
- ✅ Integration examples
- ✅ File locations for each implementation

Use these snippets to:
1. Document your implementation in sheets
2. Reference actual code when needed
3. Understand how tools are integrated
4. Maintain consistency across documentation

