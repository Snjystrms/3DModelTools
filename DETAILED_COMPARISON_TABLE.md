# Detailed Conversion Comparison Table

## Recommended Table Structure

### Main Table Columns

| # | Column Name | Description | Example Values |
|---|-------------|-------------|----------------|
| 1 | **Operation** | Type of operation performed | "Conversion", "Conversion + Draco", "Conversion + Draco + WebP" |
| 2 | **Input Format** | Source file format | "STL", "OBJ", "FBX", "STP", "IGES" |
| 3 | **Input File** | Source filename | "Dragon 2.5_stl.stl", "E 45 Aircraft_obj.obj" |
| 4 | **Input Size (MB)** | Original file size in MB | "1.81 MB", "7.22 MB" |
| 5 | **Input Size (Bytes)** | Original file size in bytes | "1,899,384 bytes" |
| 6 | **Conversion Time (ms)** | Time taken for conversion | "324.072ms", "2368.890ms" |
| 7 | **Output Format** | Target file format | "GLB", "GLTF" |
| 8 | **Output File** | Output filename | "output_dragon.glb" |
| 9 | **Output Size (MB)** | Final file size in MB | "0.026 MB", "0.083 MB" |
| 10 | **Output Size (Bytes)** | Final file size in bytes | "26,928 bytes", "85,496 bytes" |
| 11 | **Size Reduction (%)** | Percentage reduction | "98.6%", "88.7%" |
| 12 | **Size Reduction (Ratio)** | Compression ratio | "84.6x smaller", "70.6x smaller" |

### Geometry Metrics

| # | Column Name | Description | Example Values |
|---|-------------|-------------|----------------|
| 13 | **Triangles** | Number of triangles/faces | "37,986", "151,226" |
| 14 | **Vertices (Total)** | Total vertex count (faces × 3) | "113,958", "453,678" |
| 15 | **Unique Vertices** | Number of unique vertices | "19,381", "~150,000" |
| 16 | **Vertex Reuse (%)** | Percentage of vertex reuse | "83.0%", "66.7%" |
| 17 | **Draw Calls** | Number of draw calls | "1", "5" |
| 18 | **Meshes** | Number of mesh objects | "1", "3" |
| 19 | **Nodes** | Number of scene nodes | "1", "10" |
| 20 | **Materials** | Number of materials | "1", "5" |

### Compression Details

| # | Column Name | Description | Example Values |
|---|-------------|-------------|----------------|
| 21 | **Compression Method** | Compression algorithm used | "Draco", "Draco + WebP", "None" |
| 22 | **Position Precision** | Vertex position precision | "32-bit float → 11-bit", "32-bit float" |
| 23 | **Normal Precision** | Normal vector precision | "32-bit float → 8-bit", "32-bit float" |
| 24 | **UV Precision** | Texture coordinate precision | "32-bit float → 10-bit", "N/A" |
| 25 | **Position Storage** | Bytes per position coordinate | "4 bytes → ~1.375 bytes", "4 bytes" |
| 26 | **Normal Storage** | Bytes per normal coordinate | "4 bytes → ~1 byte", "4 bytes" |
| 27 | **Vertex Data Size (Before)** | Uncompressed vertex data | "1,367,496 bytes", "N/A" |
| 28 | **Vertex Data Size (After)** | Compressed vertex data | "~26,928 bytes", "N/A" |
| 29 | **Geometry Compression Ratio** | Geometry compression ratio | "84.6x smaller", "N/A" |

### Texture Details (If Applicable)

| # | Column Name | Description | Example Values |
|---|-------------|-------------|----------------|
| 30 | **Textures** | Number of texture images | "0", "5", "12" |
| 31 | **Texture Format** | Texture image format | "PNG", "JPG", "KTX2", "WebP" |
| 32 | **Texture Compression** | Texture compression method | "None", "KTX2", "WebP" |
| 33 | **Texture Size (Before)** | Original texture size | "5.2 MB", "N/A" |
| 34 | **Texture Size (After)** | Compressed texture size | "1.8 MB", "N/A" |
| 35 | **Texture Reduction (%)** | Texture compression ratio | "65.4%", "N/A" |
| 36 | **Max Texture Resolution** | Maximum texture dimensions | "2048×2048", "1024×1024", "N/A" |

### Performance Metrics

| # | Column Name | Description | Example Values |
|---|-------------|-------------|----------------|
| 37 | **Buffer Size** | Total buffer size in GLB | "26,928 bytes", "84,608 bytes" |
| 38 | **Processing Time (ms)** | Total processing time | "324.072ms", "2368.890ms" |
| 39 | **Animations** | Number of animations | "0", "3" |
| 40 | **External Requests** | External file dependencies | "0", "5" |

---

## Simplified Table (Recommended for Quick View)

### Essential Columns Only

| Operation | Input Format | Input File | Input Size | Conversion Time | Output Format | Output File | Output Size | Size Reduction | Triangles | Vertices | Textures | Compression Method | Position Precision | Normal Precision |
|-----------|--------------|------------|------------|-----------------|---------------|-------------|-------------|----------------|------------|----------|----------|-------------------|-------------------|------------------|
| Conversion + Draco | STL | Dragon 2.5_stl.stl | 1.81 MB | 324ms | GLB | output_dragon.glb | 0.027 MB | 98.6% | 37,986 | 113,958 | 0 | Draco | 32-bit → 11-bit | 32-bit → 8-bit |

---

## Column Name Improvements

### Your Original Names → Improved Names

| Your Name | Improved Name | Reason |
|-----------|--------------|--------|
| "conversion operation" | **Operation** | Shorter, clearer |
| "from format (file included)" | **Input Format** + **Input File** | Separate columns for clarity |
| "before size" | **Input Size (MB)** + **Input Size (Bytes)** | More precise, include both units |
| "time took for conversion" | **Conversion Time (ms)** | More professional, include unit |
| "to format (file included)" | **Output Format** + **Output File** | Separate columns for clarity |
| "after size" | **Output Size (MB)** + **Output Size (Bytes)** | More precise, include both units |
| "Size reduction (%)" | **Size Reduction (%)** + **Size Reduction (Ratio)** | Add ratio for better understanding |

---

## Complete Example Row

| Operation | Input Format | Input File | Input Size (MB) | Input Size (Bytes) | Conversion Time (ms) | Output Format | Output File | Output Size (MB) | Output Size (Bytes) | Size Reduction (%) | Size Reduction (Ratio) | Triangles | Vertices | Unique Vertices | Vertex Reuse (%) | Draw Calls | Meshes | Nodes | Materials | Compression Method | Position Precision | Normal Precision | UV Precision | Position Storage | Normal Storage | Textures | Texture Format | Texture Compression | Buffer Size | Processing Time (ms) | Animations |
|-----------|--------------|------------|-----------------|-------------------|---------------------|---------------|-------------|------------------|---------------------|-------------------|----------------------|-----------|----------|-----------------|------------------|------------|--------|-------|-----------|-------------------|-------------------|------------------|--------------|------------------|----------------|----------|----------------|---------------------|-------------|---------------------|------------|
| Conversion + Draco | STL | Dragon 2.5_stl.stl | 1.81 | 1,899,384 | 324.072 | GLB | output_dragon.glb | 0.027 | 26,928 | 98.6% | 84.6x smaller | 37,986 | 113,958 | 19,381 | 83.0% | 1 | 1 | 1 | 1 | Draco | 32-bit → 11-bit | 32-bit → 8-bit | N/A | 4 bytes → ~1.375 bytes | 4 bytes → ~1 byte | 0 | N/A | None | 26,928 | 324.072 | 0 |

---

## Recommended Table Structure (Balanced)

### Core Metrics (Always Include)

1. **Operation** - What was done
2. **Input Format** - Source format
3. **Input File** - Source filename
4. **Input Size (MB)** - Original size
5. **Conversion Time (ms)** - Processing time
6. **Output Format** - Target format
7. **Output File** - Output filename
8. **Output Size (MB)** - Final size
9. **Size Reduction (%)** - Compression percentage
10. **Triangles** - Triangle count
11. **Vertices** - Vertex count
12. **Textures** - Texture count (if applicable)
13. **Compression Method** - Compression used
14. **Position Precision** - Precision change
15. **Normal Precision** - Precision change

### Optional Detailed Metrics (For Deep Analysis)

16. **Input Size (Bytes)** - Exact byte count
17. **Output Size (Bytes)** - Exact byte count
18. **Size Reduction (Ratio)** - Compression ratio
19. **Unique Vertices** - Unique vertex count
20. **Vertex Reuse (%)** - Reuse percentage
21. **Draw Calls** - Performance metric
22. **Meshes** - Mesh count
23. **Nodes** - Node count
24. **Materials** - Material count
25. **UV Precision** - Texture coordinate precision
26. **Position Storage** - Storage per coordinate
27. **Normal Storage** - Storage per coordinate
28. **Texture Format** - Texture image format
29. **Texture Compression** - Texture compression method
30. **Buffer Size** - GLB buffer size

---

## Excel/Spreadsheet Tips

1. **Freeze first row** - Keep headers visible
2. **Use conditional formatting** - Highlight size reductions
3. **Create summary sheet** - Average compression ratios
4. **Add charts** - Visualize compression ratios
5. **Sort by format** - Group by input format
6. **Filter by operation** - Compare different operations

---

## Quick Reference: What Changes vs What Stays Same

### Changes During Conversion:
- ✅ File format (STL → GLB)
- ✅ File size (compression)
- ✅ Data precision (32-bit → 11-bit/8-bit)
- ✅ Storage format (uncompressed → compressed)
- ✅ Buffer organization

### Stays Same:
- ✅ Triangle count
- ✅ Vertex count (total)
- ✅ Model shape/geometry
- ✅ Material properties (values)
- ✅ Texture images (before texture compression)

### Changes During Texture Compression:
- ✅ Texture file size
- ✅ Texture format (PNG/JPG → WebP/KTX2)
- ✅ Texture resolution (if resized)

