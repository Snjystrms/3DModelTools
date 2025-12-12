# Deduplication Testing Guide

## Quick Start

### **1. Test Hash Generation (No Server Required)**
```powershell
python test_deduplication.py
```

### **2. Test Full Deduplication (RPC Server Required)**
```powershell
# Terminal 1: Start RPC server
python server/rpc_server.py

# Terminal 2: Run deduplication test
python test_dedup_rpc.py
```

---

## How to Test Deduplication

### **Method 1: Using Command-Line (`convert.py`)**

The deduplication system is integrated into the conversion pipeline. However, `convert.py` doesn't use the RPC server, so deduplication works when using the RPC server.

### **Method 2: Using RPC Server (Recommended)**

The deduplication system is fully integrated into the RPC server pipeline.

#### **Step 1: Start the RPC Server**

```powershell
# Activate conda environment first
& C:\Users\Admin\Miniconda3\Scripts\activate.bat 3d-model-convert-to-gltf-pythonocc

# Start server
python server/rpc_server.py
```

The server will start on `0.0.0.0:8999` and print:
```
server at  0.0.0.0:8999
```

#### **Step 2: Test Deduplication Step 1 (Raw File Hashing)**

**First Upload (No Deduplication):**
```powershell
# In another terminal, use the Python RPC client
python server/examples/python/rpc_client.py
```

Or create a simple test script:

```python
# test_dedup_step1.py
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'server', 'examples', 'python'))

from rpc_client import convert_file_and_save

# First upload - should process normally
print("=== First Upload (Should Process) ===")
result1 = convert_file_and_save(
    "127.0.0.1:8999",
    'stl',
    'assets/Dragon 2.5_stl.stl',
    'test_output_1.glb.zip',
    is_bin=True,
    need_draco=True,
    no_zip=False
)
print(f"Result: {result1}")

# Second upload - should use deduplication (instant response)
print("\n=== Second Upload (Should Use Deduplication) ===")
result2 = convert_file_and_save(
    "127.0.0.1:8999",
    'stl',
    'assets/Dragon 2.5_stl.stl',  # Same file
    'test_output_2.glb.zip',
    is_bin=True,
    need_draco=True,
    no_zip=False
)
print(f"Result: {result2}")
```

**Expected Output:**
```
=== First Upload ===
receive request stl True, need_draco: True, no_zip: False, size: 1.81 Mb
[Conversion happens...]
convert success

=== Second Upload ===
receive request stl True, need_draco: True, no_zip: False, size: 1.81 Mb
Deduplication Step 1: Found existing GLB for hash 20733ff536695ec1...
[No conversion - instant response]
convert success
```

#### **Step 3: Test Deduplication Step 2 (Optimized GLB Hashing)**

**Test with Different Source Formats:**

```python
# test_dedup_step2.py
from rpc_client import convert_file_and_save

# Upload STL file
print("=== Upload STL ===")
convert_file_and_save(
    "127.0.0.1:8999",
    'stl',
    'assets/Dragon 2.5_stl.stl',
    'test_stl.glb.zip',
    is_bin=True,
    need_draco=True,
    no_zip=False
)

# Upload FBX file (same model, different format)
print("\n=== Upload FBX (Same Model) ===")
convert_file_and_save(
    "127.0.0.1:8999",
    'fbx',
    'assets/fbx/Dragon 2.5_fbx.fbx',
    'test_fbx.glb.zip',
    is_bin=True,
    need_draco=True,
    no_zip=False
)
```

**Expected Output:**
- STL upload: Processes normally
- FBX upload: May find existing optimized GLB if it produces the same result

---

### **Method 3: Direct Hash Testing**

Use the test script to verify hash generation and storage:

```powershell
python test_deduplication.py
```

**Output:**
```
============================================================
Deduplication System Test
============================================================
============================================================
Testing File Hashing (Dedup Step 1 & Step 2)
============================================================

File: assets/Dragon 2.5_stl.stl
  Size: 1,899,384 bytes (1.81 MB)
  SHA-256: 20733ff536695ec13304c66f642dc1bbd3c2abf8e70ac3c57ae955ba96b3bd91
  Hash (first 16 chars): 20733ff536695ec1...

[Hash storage tests...]
```

---

### **Method 4: Manual Hash Check**

Check hash storage directly:

```python
from server.service.hash_storage import HashStorage
from server.service.hash_utils import get_file_hash

storage = HashStorage()

# Check raw file hash
file_hash = get_file_hash("assets/Dragon 2.5_stl.stl")
existing = storage.check_raw_file_hash(file_hash)

if existing:
    print(f"Found existing GLB: {existing['glb_path']}")
    print(f"Original format: {existing['file_format']}")
    print(f"Original size: {existing['file_size']} bytes")
else:
    print("No existing record found")
```

---

## Verifying Deduplication Works

### **Check Server Logs:**

When deduplication is triggered, you'll see:
```
Deduplication Step 1: Found existing GLB for hash 20733ff536695ec1...
```

or

```
Deduplication Step 2: Found existing optimized GLB for hash 13a4a58651d0e33c...
```

### **Check Hash Storage Files:**

```powershell
# View raw file hashes
type hash_storage\raw_file_hashes.json

# View optimized GLB hashes
type hash_storage\optimized_glb_hashes.json
```

### **Check Processing Time:**

- **First upload**: Takes full conversion time (~200-300ms)
- **Deduplicated upload**: Instant response (<10ms)

---

## Testing Scenarios

### **Scenario 1: Same File Twice**
1. Upload `dragon.stl` → Processes
2. Upload `dragon.stl` again → Uses Step 1 deduplication

### **Scenario 2: Different Formats, Same Model**
1. Upload `dragon.stl` → Processes → Optimizes
2. Upload `dragon.fbx` → Processes → May use Step 2 deduplication if optimized GLB is identical

### **Scenario 3: Different Files**
1. Upload `dragon.stl` → Processes
2. Upload `aircraft.obj` → Processes (different hash, no deduplication)

---

## Troubleshooting

### **Deduplication Not Working?**

1. **Check if RPC server is running:**
   ```powershell
   # Server should be running on port 8999
   netstat -an | findstr 8999
   ```

2. **Check hash storage directory:**
   ```powershell
   dir hash_storage
   # Should contain:
   # - raw_file_hashes.json
   # - optimized_glb_hashes.json
   ```

3. **Check server logs:**
   - Look for "Deduplication Step 1" or "Deduplication Step 2" messages
   - If not appearing, hash check might be failing silently

4. **Verify hash generation:**
   ```python
   from server.service.hash_utils import get_file_hash
   hash_value = get_file_hash("assets/Dragon 2.5_stl.stl")
   print(hash_value)
   ```

---

## Performance Testing

### **Measure Deduplication Speed:**

```python
import time
from rpc_client import convert_file_and_save

# First upload (full processing)
start = time.time()
convert_file_and_save("127.0.0.1:8999", 'stl', 'assets/Dragon 2.5_stl.stl', 'test1.glb.zip', True, True, False)
time1 = time.time() - start
print(f"First upload: {time1:.3f}s")

# Second upload (deduplication)
start = time.time()
convert_file_and_save("127.0.0.1:8999", 'stl', 'assets/Dragon 2.5_stl.stl', 'test2.glb.zip', True, True, False)
time2 = time.time() - start
print(f"Second upload (dedup): {time2:.3f}s")
print(f"Speedup: {time1/time2:.1f}x faster")
```

**Expected Results:**
- First upload: ~0.2-0.5s
- Deduplicated upload: ~0.01-0.05s
- Speedup: 5-20x faster

