# Deduplication Quick Start Guide

## ✅ What's Implemented

- **Step 1: Raw File Hashing** - Checks if uploaded file was already processed
- **Step 2: Optimized GLB Hashing** - Checks if optimized GLB already exists
- **Hash Storage System** - File-based JSON storage for hash lookups
- **Automatic Integration** - Works automatically in RPC server pipeline

---

## 🚀 Quick Test (No Server Required)

### **Test Hash Generation:**
```powershell
python test_deduplication.py
```

**What it does:**
- Generates SHA-256 hashes for test files
- Tests hash storage functionality
- Creates hash database files in `hash_storage/`

**Expected Output:**
```
File: assets/Dragon 2.5_stl.stl
  Size: 1,899,384 bytes (1.81 MB)
  SHA-256: 20733ff536695ec1...
  [OK] Stored new hash
```

---

## 🔧 Full Test (RPC Server Required)

### **Step 1: Start RPC Server**
```powershell
# Activate conda environment
& C:\Users\Admin\Miniconda3\Scripts\activate.bat 3d-model-convert-to-gltf-pythonocc

# Start server
python server/rpc_server.py
```

**Server Output:**
```
server at  0.0.0.0:8999
```

### **Step 2: Run Deduplication Test**
```powershell
# In another terminal
python test_dedup_rpc.py
```

**What it does:**
- Tests Step 1 deduplication (same file twice)
- Checks hash storage
- Measures time savings

**Expected Output:**
```
[Test 1] First Upload (Should Process)
  Time: 250.0ms
  [OK] Conversion successful

[Test 2] Second Upload - Same File (Should Use Deduplication)
  Time: 5.0ms
  [OK] Deduplication working! 50.0x faster
  Time saved: 245.0ms (98.0%)
```

---

## 📊 Recording Data in Deduplication Table

### **Table Location:**
`SEPARATE_SHEETS_STRUCTURE.md` → **Sheet 5: DEDUPLICATION TABLE**

### **Columns to Fill:**

| Column | How to Get Value |
|--------|------------------|
| **Deduplication Step** | "Step 1 (Raw File)" or "Step 2 (Optimized GLB)" |
| **Input File** | Source filename |
| **Input Format** | "STL", "OBJ", "FBX", "PLY" |
| **Input File Hash** | From `python test_deduplication.py` or server logs |
| **Input File Size** | `os.path.getsize(file_path)` or file properties |
| **Deduplication Triggered** | "Yes" if server log shows "Deduplication Step X: Found existing..." |
| **Existing GLB Path** | From server log or hash storage |
| **Processing Time** | Measure with `time.time()` or server logs |
| **Time Saved** | First upload time - Second upload time |
| **Time Saved (%)** | `(time_saved / first_time) * 100` |
| **Storage Saved** | Size of duplicate GLB avoided (Step 2 only) |
| **Status** | "Hit (Reused)" or "Miss (Processed)" |

### **Example Data Collection:**

```python
# Get hash
from server.service.hash_utils import get_file_hash
hash_value = get_file_hash("assets/Dragon 2.5_stl.stl")
print(f"Hash: {hash_value}")

# Check if deduplication was used
from server.service.hash_storage import HashStorage
storage = HashStorage()
existing = storage.check_raw_file_hash(hash_value)
if existing:
    print(f"Deduplication: Yes")
    print(f"Existing GLB: {existing['glb_path']}")
else:
    print(f"Deduplication: No")
```

---

## 📝 Example Table Entry

### **First Upload (No Deduplication):**

| Column | Value |
|--------|-------|
| Deduplication Step | Step 1 (Raw File) |
| Input File | Dragon 2.5_stl.stl |
| Input Format | STL |
| Input File Hash | 20733ff536695ec13304c66f642dc1bbd3c2abf8e70ac3c57ae955ba96b3bd91 |
| Input File Size | 1.81 MB (1,899,384 bytes) |
| Deduplication Triggered | No |
| Processing Time | 250ms |
| Time Saved | 0ms |
| Time Saved (%) | 0% |
| Status | Miss (Processed) |

### **Second Upload (With Deduplication):**

| Column | Value |
|--------|-------|
| Deduplication Step | Step 1 (Raw File) |
| Input File | Dragon 2.5_stl.stl |
| Input Format | STL |
| Input File Hash | 20733ff536695ec13304c66f642dc1bbd3c2abf8e70ac3c57ae955ba96b3bd91 |
| Input File Size | 1.81 MB (1,899,384 bytes) |
| Deduplication Triggered | Yes |
| Existing GLB Path | dragonstl.glb |
| Processing Time | 5ms |
| Time Saved | 245ms |
| Time Saved (%) | 98% |
| Status | Hit (Reused) |

---

## 🔍 Verifying Deduplication

### **Check Server Logs:**
Look for these messages:
```
Deduplication Step 1: Found existing GLB for hash 20733ff536695ec1...
```
or
```
Deduplication Step 2: Found existing optimized GLB for hash 13a4a58651d0e33c...
```

### **Check Hash Storage:**
```powershell
# View raw file hashes
type hash_storage\raw_file_hashes.json

# View optimized GLB hashes
type hash_storage\optimized_glb_hashes.json
```

### **Check Processing Time:**
- **First upload**: ~200-300ms (full processing)
- **Deduplicated upload**: ~5-10ms (instant response)

---

## 🎯 Testing Scenarios

### **Scenario 1: Same File Twice**
1. Upload `dragon.stl` → Processes (250ms)
2. Upload `dragon.stl` again → Deduplication (5ms)
3. **Result**: 98% time saved

### **Scenario 2: Different Formats, Same Model**
1. Upload `dragon.stl` → Processes → Optimizes
2. Upload `dragon.fbx` → Processes → May use Step 2 deduplication
3. **Result**: Storage saved (no duplicate optimized GLB)

---

## 📚 Documentation Files

- **`DEDUPLICATION_TESTING_GUIDE.md`** - Detailed testing instructions
- **`DEDUPLICATION_IMPLEMENTATION.md`** - Implementation details
- **`DEDUPLICATION_SUMMARY.md`** - Complete summary
- **`SEPARATE_SHEETS_STRUCTURE.md`** - Deduplication table structure (Sheet 5)

---

## ⚠️ Troubleshooting

### **Deduplication Not Working?**

1. **Check RPC server is running:**
   ```powershell
   netstat -an | findstr 8999
   ```

2. **Check hash storage exists:**
   ```powershell
   dir hash_storage
   ```

3. **Check server logs for deduplication messages**

4. **Verify hash generation:**
   ```python
   from server.service.hash_utils import get_file_hash
   print(get_file_hash("assets/Dragon 2.5_stl.stl"))
   ```

---

## ✅ Summary

**To test deduplication:**
1. Run `python test_deduplication.py` (no server needed)
2. Start RPC server: `python server/rpc_server.py`
3. Run `python test_dedup_rpc.py` (full test)

**To record data:**
1. Use Sheet 5 in `SEPARATE_SHEETS_STRUCTURE.md`
2. Fill columns based on test results
3. Record hash values, times, and deduplication status

**Everything is ready to use!** 🎉

