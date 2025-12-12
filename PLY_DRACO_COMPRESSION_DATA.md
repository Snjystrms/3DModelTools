# PLY Draco Compression Data

## Compression Results for dragon_ply.glb → dragon_ply-draco.glb

### Input File (Before Compression):
- **File**: dragon_ply.glb
- **Size**: 0.658 MB (689,492 bytes)
- **Buffer Size**: 688,408 bytes
- **Triangles**: 37,986
- **Vertices**: 113,958
- **Textures**: 0
- **Format**: GLB (uncompressed, no Draco)

### Output File (After Compression):
- **File**: dragon_ply-draco.glb
- **Size**: 0.027 MB (27,816 bytes)
- **Buffer Size**: 26,928 bytes
- **Triangles**: 37,986 (unchanged)
- **Vertices**: 113,958 (unchanged)
- **Textures**: 0
- **Format**: GLB (Draco compressed)

### Compression Metrics:
- **Size Reduction**: 96.0%
- **Compression Ratio**: 24.8x smaller
- **Compression Time**: 284.1 ms
- **Vertex Data Before**: 688,408 bytes
- **Vertex Data After**: 26,928 bytes

### Precision Changes:
- **Position Precision**: 32-bit float → 11-bit quantized
- **Normal Precision**: 32-bit float → 8-bit quantized
- **Position Storage**: 4 bytes → ~1.375 bytes per coordinate
- **Normal Storage**: 4 bytes → ~1 byte per coordinate

### Table Row Data:

| Column | Value |
|--------|-------|
| Compression Method | Draco |
| Input File | dragon_ply.glb |
| Input Size (MB) | 0.658 MB |
| Input Size (Bytes) | 689,492 bytes |
| Position Precision (Before) | 32-bit float |
| Position Precision (After) | 11-bit quantized |
| Normal Precision (Before) | 32-bit float |
| Normal Precision (After) | 8-bit quantized |
| Position Storage (Before) | 4 bytes |
| Position Storage (After) | ~1.375 bytes |
| Normal Storage (Before) | 4 bytes |
| Normal Storage (After) | ~1 byte |
| Vertex Data Size (Before) | 688,408 bytes |
| Vertex Data Size (After) | 26,928 bytes |
| Output File | dragon_ply-draco.glb |
| Output Size (MB) | 0.027 MB |
| Output Size (Bytes) | 27,816 bytes |
| Size Reduction (%) | 96.0% |
| Size Reduction (Ratio) | 24.8x smaller |
| Compression Time (ms) | 284.1 ms |
| Buffer Size | 26,928 bytes |
| Triangles | 37,986 |
| Vertices | 113,958 |

### Comparison with Other Formats:
- **STL (Row 1)**: Same compression ratio (96.0%, 24.8x), faster compression (124.4ms)
- **FBX (Row 2)**: Lower compression (12.4%) due to textures
- **PLY (Row 3)**: Same compression ratio as STL, slightly longer compression time due to format conversion overhead

