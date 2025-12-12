# Verification of FBX Draco Compression Values

## File Size Calculations

**Input File Size:**
- 10,570,960 bytes
- 10,570,960 / 1,048,576 = 10.08 MB ✓ **CORRECT**

**Output File Size:**
- 9,256,920 bytes
- 9,256,920 / 1,048,576 = 8.83 MB ✓ **CORRECT**

**Size Reduction:**
- (10,570,960 - 9,256,920) / 10,570,960 × 100
- = 1,314,040 / 10,570,960 × 100
- = 12.43% ≈ 12.4% ✓ **CORRECT**

**Size Reduction Ratio:**
- 10,570,960 / 9,256,920
- = 1.142 ≈ 1.14x smaller ✓ **CORRECT**

**Compression Time:**
- 353.241 ms ≈ 353.2 ms ✓ **CORRECT**

---

## ⚠️ INACCURACY FOUND

**Issue with "Vertex Data Size" columns:**

The values shown:
- Vertex Data Size (Before): 10,501,968 bytes
- Vertex Data Size (After): 9,208,664 bytes

**Problem:** These are the **total buffer sizes**, not just vertex data!

For FBX files with textures, the buffer contains:
1. **Geometry/Vertex data** (compressed by Draco) - ~1.3MB
2. **Texture/Image data** (NOT compressed by Draco) - ~9.2MB

**What actually happened:**
- Total buffer before: 10,501,968 bytes (geometry + textures)
- Total buffer after: 9,208,664 bytes (compressed geometry + uncompressed textures)
- Geometry data compressed: ~1,293,304 bytes saved
- Texture data: Remains uncompressed (~9.2MB)

**For STL (Row 1):** This is accurate because STL has no textures, so buffer = vertex data.

**For FBX (Row 2):** This is **misleading** because buffer includes textures.

---

## Recommendation

The "Vertex Data Size" columns should be labeled as "Buffer Size" for FBX files, or we need to separate:
- Geometry/Vertex data size (before/after)
- Texture data size (unchanged by Draco)

