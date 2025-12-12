# Deduplication Pipeline Guide

## Your Upload Pipeline Analysis

### Pipeline Stages:
1. **Upload** ✅
2. **Pre-Validation** ✅
3. **Raw File Hashing (Dedup Step 1)** ⚠️ **Not Currently Implemented**
4. **Format Conversion → GLB** ✅
5. **Optimization & Compression** ✅
6. **GLB Structural Validation (Post-Validation)** ✅
7. **Metadata Extraction** ⚠️ **Partially Implemented**
8. **Optimized File Hashing (Dedup Step 2)** ⚠️ **Not Currently Implemented**
9. **Storage + CDN Publishing** ⚠️ **Not in Current Project**
10. **Serve Viewer-Ready GLB** ⚠️ **Not in Current Project**

---

## Current Project Status

### ✅ **What's Already Implemented:**
- Upload handling (`server/service/upload.py`)
- Pre-validation (stats scripts)
- Format conversion (STL/OBJ/FBX/PLY → GLB)
- Optimization & compression (Draco, WebP)
- Post-validation (gltf-transform validate, gltf-pipeline --stats)

### ❌ **What's Missing:**
- **File hashing/deduplication** (Steps 3 & 8)
- **Metadata extraction** (Step 7 - partial)
- **Storage/CDN integration** (Steps 9-10)

---

## Deduplication Implementation

### **Step 3: Raw File Hashing (Dedup Step 1)**

**Purpose:** Check if uploaded file was already processed

**Implementation:**

```python
import hashlib

def get_file_hash(file_path):
    """Generate SHA-256 hash of file."""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        # Read file in chunks to handle large files
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

# Usage in upload pipeline:
raw_file_hash = get_file_hash(uploaded_file_path)

# Check database/cache for existing hash
if hash_exists_in_database(raw_file_hash):
    # Skip conversion, return existing GLB
    return get_existing_glb(raw_file_hash)
else:
    # Continue with conversion
    proceed_with_conversion()
```

**Where to add:**
- In `server/service/upload.py` after file save
- Before calling conversion in `server/rpc_server.py`

---

### **Step 8: Optimized File Hashing (Dedup Step 2)**

**Purpose:** Check if optimized GLB already exists (even if source was different)

**Implementation:**

```python
def get_glb_hash(glb_path):
    """Generate SHA-256 hash of optimized GLB."""
    return get_file_hash(glb_path)  # Same function as above

# Usage after optimization:
optimized_glb_hash = get_glb_hash(optimized_glb_path)

# Check database/cache for existing optimized GLB
if optimized_hash_exists(optimized_glb_hash):
    # Reuse existing optimized GLB
    return get_existing_optimized_glb(optimized_glb_hash)
else:
    # Store new optimized GLB
    store_optimized_glb(optimized_glb_path, optimized_glb_hash)
```

**Where to add:**
- After optimization/compression in `server/service/Convert.py`
- Before storage step

---

## Integration with Current Project

### **Modified Pipeline Flow:**

```python
# server/rpc_server.py (modified)

def convertToGltf(self, request, context):
    up_service = upload.Upload()
    
    # Step 1: Upload
    up_service.save(request.file)
    
    # Step 2: Pre-Validation
    source_model_path = find_source_file(up_service)
    pre_validation_result = validate_source_file(source_model_path)
    
    # Step 3: Raw File Hashing (Dedup Step 1)
    raw_file_hash = get_file_hash(source_model_path)
    existing_glb = check_raw_file_hash(raw_file_hash)
    if existing_glb:
        return existing_glb  # Skip conversion
    
    # Step 4: Format Conversion → GLB
    result = model.handler(source_model_path, request.isBin, request.needDraco)
    
    # Step 5: Optimization & Compression
    optimized_glb = optimize_and_compress(result)
    
    # Step 6: GLB Structural Validation (Post-Validation)
    validation_result = validate_glb(optimized_glb)
    
    # Step 7: Metadata Extraction
    metadata = extract_metadata(optimized_glb)
    
    # Step 8: Optimized File Hashing (Dedup Step 2)
    optimized_hash = get_glb_hash(optimized_glb)
    final_glb = check_optimized_hash(optimized_hash, optimized_glb)
    
    # Step 9-10: Storage + CDN Publishing
    store_and_publish(final_glb, metadata)
    
    return final_glb
```

---

## Database Schema for Deduplication

### **Table 1: Raw File Hashes**

```sql
CREATE TABLE raw_file_hashes (
    hash VARCHAR(64) PRIMARY KEY,  -- SHA-256 hash
    original_format VARCHAR(10),   -- STL, OBJ, FBX, etc.
    file_size BIGINT,
    created_at TIMESTAMP,
    processed_glb_path VARCHAR(255)
);
```

### **Table 2: Optimized GLB Hashes**

```sql
CREATE TABLE optimized_glb_hashes (
    hash VARCHAR(64) PRIMARY KEY,  -- SHA-256 hash
    file_size BIGINT,
    triangles INT,
    vertices INT,
    textures INT,
    created_at TIMESTAMP,
    storage_path VARCHAR(255),
    cdn_url VARCHAR(255)
);
```

---

## Benefits of Your Two-Step Deduplication

### **Step 3 (Raw File Hashing):**
- ✅ **Saves processing time**: Skip conversion if file already processed
- ✅ **Saves compute costs**: No need to run conversion again
- ✅ **Fast lookup**: Hash check is O(1) with database index

### **Step 8 (Optimized File Hashing):**
- ✅ **Saves storage**: Don't store duplicate optimized GLBs
- ✅ **CDN efficiency**: Same GLB can serve multiple source files
- ✅ **Faster delivery**: Reuse existing CDN-cached GLB

---

## Example Scenarios

### **Scenario 1: Same File Uploaded Twice**
1. User uploads `dragon.stl` → Hash: `abc123...`
2. Check Step 3: Hash exists → Return existing GLB ✅
3. **Result**: No conversion needed, instant response

### **Scenario 2: Different Formats, Same Model**
1. User uploads `dragon.stl` → Hash: `abc123...` → Convert → Optimize → Hash: `xyz789...`
2. User uploads `dragon.fbx` → Hash: `def456...` → Convert → Optimize → Hash: `xyz789...`
3. Check Step 8: Optimized hash exists → Reuse existing GLB ✅
4. **Result**: Same optimized GLB, different source files

---

## Implementation Commands

### **Generate File Hash (Python):**

```python
import hashlib

def get_file_hash(file_path):
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

# Example:
hash_value = get_file_hash("assets/Dragon 2.5_stl.stl")
print(f"SHA-256: {hash_value}")
```

### **Command-Line Hash Generation:**

```powershell
# PowerShell (Get-FileHash)
(Get-FileHash "assets/Dragon 2.5_stl.stl" -Algorithm SHA256).Hash

# Or using certutil
certutil -hashfile "assets/Dragon 2.5_stl.stl" SHA256
```

---

## Recommendations

### **1. Add Hash Generation to Upload Service:**

```python
# server/service/upload.py
import hashlib

class Upload:
    def get_file_hash(self, file_path):
        """Generate SHA-256 hash of uploaded file."""
        sha256_hash = hashlib.sha256()
        with open(file_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
```

### **2. Add Hash Check Before Conversion:**

```python
# server/rpc_server.py
def convertToGltf(self, request, context):
    # ... existing upload code ...
    
    # Step 3: Raw File Hashing
    raw_hash = up_service.get_file_hash(source_model_path)
    existing_result = check_hash_database(raw_hash)
    if existing_result:
        return existing_result  # Skip conversion
    
    # Continue with conversion...
```

### **3. Add Hash Check After Optimization:**

```python
# After optimization
optimized_hash = get_file_hash(optimized_glb_path)
final_glb = check_or_store_optimized(optimized_hash, optimized_glb_path)
```

---

## Summary

**Your pipeline is excellent!** ✅

**Current Status:**
- ✅ Pipeline structure: Well-designed
- ❌ Deduplication: Not implemented (needs to be added)
- ✅ Other stages: Mostly implemented

**What You Need:**
1. **File hashing function** (SHA-256) - Easy to add
2. **Database/cache** for hash lookup - Need to implement
3. **Hash checking logic** - Add to pipeline

**Implementation Complexity:** Low - Python's `hashlib` makes it straightforward!

