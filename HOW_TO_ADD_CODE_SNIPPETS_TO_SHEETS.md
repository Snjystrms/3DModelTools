# How to Add Code Snippets to Your Sheets

## Quick Guide

This document shows you how to integrate code snippets into your existing `SEPARATE_SHEETS_STRUCTURE.md` sheets.

---

## Option 1: Add Code Snippet Column to Tables

### Example: Conversion Table

Add a new column "Code Snippet" or "Implementation":

```markdown
| # | Conversion Method | Code Snippet | Input Format | Input File | ... |
|---|-------------------|--------------|--------------|------------|-----|
| 1 | stl2gltf | `stl_to_gltf(path, out, is_binary)` | STL | Dragon 2.5_stl.stl | ... |
| 2 | fbx2gltf | `fbx2gltf(input, out, is_binary, need_draco)` | FBX | Dragon 2.5_fbx.fbx | ... |
| 3 | obj2gltf | `obj2gltf(input, out, is_binary, need_draco)` | OBJ | Wolf_obj.obj | ... |
| 4 | ply2gltf | `ply_to_gltf(path, out, is_binary)` | PLY | Dragon 2.5_ply.ply | ... |
```

**Full Code Reference:**
- See `CODE_SNIPPETS_REFERENCE.md` Section 1.1-1.4

---

## Option 2: Add Code Section After Each Table

### Example: After Conversion Table

```markdown
## Sheet 1: CONVERSION TABLE
[... existing table ...]

### Code Implementation:

**stl2gltf:**
```python
# File: server/service/stl2gltf.py
def stl_to_gltf(path_to_stl, out_path, is_binary):
    # STL parsing and GLTF structure creation
    # Returns: Path to output file
```

**fbx2gltf:**
```python
# File: server/service/GltfPipeline.py
def fbx2gltf(input_path, out_path, is_binary=True, need_draco=True):
    command = fbx2gltf_cmd + ' -i "' + input_path + '" -o "' + out_path + '"'
    os.system(command)
```

**Full implementations:** See `CODE_SNIPPETS_REFERENCE.md`
```

---

## Option 3: Create Separate Code Reference Column

Add a new column that links to the code reference document:

```markdown
| # | Conversion Method | Code Reference | ... |
|---|-------------------|----------------|-----|
| 1 | stl2gltf | [Code Snippet](#stl2gltf) | ... |
| 2 | fbx2gltf | [Code Snippet](#fbx2gltf) | ... |
```

Then add code sections at the end of the document:

```markdown
## Code Reference

### stl2gltf
```python
def stl_to_gltf(path_to_stl, out_path, is_binary):
    # Implementation
```

### fbx2gltf
```python
def fbx2gltf(input_path, out_path, is_binary=True, need_draco=True):
    # Implementation
```
```

---

## Option 4: Add to Notes Section

Add code snippets to the existing notes section:

```markdown
**Notes:**
- *Row 1: `gltf-transform optimize` performs multiple optimizations...
- **Code Implementation:**
  ```python
  # File: server/service/GltfPipeline.py
  def gltf_pipeline(input_path, out_path, is_binary=True):
      command = 'gltf-pipeline -i "' + input_path + '" -o "' + out_path + '" -d'
      os.system(command)
  ```
```

---

## Recommended Structure for Your Sheets

### For Each Tool/Method, Include:

1. **Tool Name** (in table)
2. **Code Snippet** (function signature or key line)
3. **File Location** (where code lives)
4. **Full Reference** (link to `CODE_SNIPPETS_REFERENCE.md`)

### Example Table Structure:

```markdown
| # | Tool/Method | Code Snippet | File Location | Full Reference |
|---|-------------|--------------|---------------|----------------|
| 1 | stl2gltf | `stl_to_gltf(path, out, is_binary)` | `server/service/stl2gltf.py` | [Section 1.1](#) |
| 2 | Draco | `gltf_pipeline(input, out, is_binary)` | `server/service/GltfPipeline.py` | [Section 2.1](#) |
| 3 | SHA-256 | `get_file_hash(file_path)` | `server/service/hash_utils.py` | [Section 6.1](#) |
```

---

## Specific Examples for Your Sheets

### Sheet 1: CONVERSION TABLE

Add after column 1 (Conversion Method):

```markdown
| # | Conversion Method | Code Implementation | Input Format | ... |
|---|-------------------|---------------------|--------------|-----|
| 1 | stl2gltf | `stl_to_gltf(path, out, is_binary)`<br>File: `server/service/stl2gltf.py` | STL | ... |
| 2 | fbx2gltf | `fbx2gltf(input, out, is_binary, need_draco)`<br>File: `server/service/GltfPipeline.py` | FBX | ... |
```

---

### Sheet 2: COMPRESSION TABLE

Add code column:

```markdown
| # | Compression Method | Code Implementation | Input File | ... |
|---|-------------------|---------------------|------------|-----|
| 1 | Draco | `gltf_pipeline(input, out, is_binary)`<br>Command: `gltf-pipeline -i input.glb -o output.glb -d` | ... | ... |
| 2 | WebP | Command: `gltf-transform optimize input.glb output.glb --texture-compress webp` | ... | ... |
| 3 | KTX2 | Command: `gltf-transform optimize input.glb output.glb --texture-compress ktx2` | ... | ... |
```

---

### Sheet 3: OPTIMIZATION TABLE

```markdown
| # | Optimization Method | Code Implementation | Input File | ... |
|---|---------------------|---------------------|------------|-----|
| 1 | gltf-transform optimize | Command: `gltf-transform optimize input.glb output.glb`<br>Python: `subprocess.run(['gltf-transform', 'optimize', input, output])` | ... | ... |
```

---

### Sheet 4A: PRE-VALIDATION TABLE

```markdown
| # | Validation Method | Code Implementation | File | ... |
|---|-------------------|---------------------|------|-----|
| 1 | stl_stats.py | `analyze_stl_binary(file_path)`<br>File: `stl_stats.py`<br>Command: `python stl_stats.py input.stl` | ... | ... |
| 2 | fbx_stats.py | `analyze_fbx(file_path)`<br>File: `fbx_stats.py`<br>Command: `python fbx_stats.py input.fbx` | ... | ... |
```

---

### Sheet 4B: POST-VALIDATION TABLE

```markdown
| # | Validation Method | Code Implementation | File | ... |
|---|-------------------|---------------------|------|-----|
| 1 | gltf-transform validate | Command: `gltf-transform validate input.glb`<br>Python: `subprocess.run(['gltf-transform', 'validate', glb_path])` | ... | ... |
| 2 | gltf-pipeline --stats | Command: `gltf-pipeline -i input.glb --stats`<br>Python: `subprocess.run(['gltf-pipeline', '-i', glb_path, '--stats'])` | ... | ... |
```

---

### Sheet 5: DEDUPLICATION TABLE

```markdown
| # | Deduplication Method | Code Implementation | Stage | ... |
|---|----------------------|---------------------|-------|-----|
| 1 | SHA-256 Hash | `get_file_hash(file_path)`<br>File: `server/service/hash_utils.py` | Step 3 (Raw) | ... |
| 2 | Hash Storage | `HashStorage.check_raw_file_hash(hash)`<br>File: `server/service/hash_storage.py` | Step 3 (Raw) | ... |
| 3 | SHA-256 Hash | `get_file_hash(file_path)`<br>File: `server/service/hash_utils.py` | Step 8 (Optimized) | ... |
| 4 | Hash Storage | `HashStorage.check_optimized_glb_hash(hash)`<br>File: `server/service/hash_storage.py` | Step 8 (Optimized) | ... |
```

---

## Quick Reference Format

For a cleaner look, use a compact format:

```markdown
**Code:** `function_name(params)` | **File:** `path/to/file.py` | **Ref:** [Section X](#)
```

Example:
```markdown
**Code:** `stl_to_gltf(path, out, is_binary)` | **File:** `server/service/stl2gltf.py` | **Ref:** [1.1](#)
```

---

## Summary

Choose the approach that best fits your needs:

1. **Option 1:** Add column to existing tables (most integrated)
2. **Option 2:** Add code section after each table (organized)
3. **Option 3:** Separate code reference section (cleanest)
4. **Option 4:** Add to notes (simplest)

**Recommendation:** Use **Option 2** (code section after each table) for best balance of organization and readability.

All code snippets are available in `CODE_SNIPPETS_REFERENCE.md` for easy reference.

