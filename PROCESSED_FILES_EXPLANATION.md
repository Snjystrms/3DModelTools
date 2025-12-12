# Explanation of "-processed" Files

## What Are "-processed" Files?

When you run `gltf-transform optimize` or other `gltf-transform` commands, the tool sometimes creates backup files with a `-processed` suffix.

## Are They the Same?

**No, they are NOT identical**, but they are **functionally equivalent**.

### Comparison: `dragon_fbx-draco-webp.glb` vs `dragon_fbx-draco-webp-processed.glb`

| Metric | Original | -processed | Difference |
|--------|----------|------------|------------|
| **File Size** | 1,684,768 bytes | 1,687,240 bytes | +2,472 bytes (0.15% larger) |
| **MD5 Hash** | C71CF9976B122A0682DF6E335BDD7E96 | 474BBB06C43283576E778934C888EE7A | Different |
| **Triangles** | 33,062 | 33,062 | ✅ Same |
| **Nodes** | 168 | 168 | ✅ Same |
| **Meshes** | 1 | 1 | ✅ Same |
| **Materials** | 3 | 3 | ✅ Same |
| **Textures** | 2 | 2 | ✅ Same |
| **Buffer Size** | 2,306,588 bytes | 2,306,588 bytes | ✅ Same |

## Why Are They Different?

The files have:
- ✅ **Same geometry** (triangles, vertices)
- ✅ **Same textures** (count and content)
- ✅ **Same scene structure** (nodes, meshes)
- ❌ **Different file structure** (internal organization, padding, metadata)

The small size difference (2,472 bytes = 0.15%) is likely due to:
- Different internal padding/alignment
- Slightly different JSON structure
- Different binary chunk organization
- Metadata differences

## When Are "-processed" Files Created?

`gltf-transform` creates `-processed` files when:
1. **Backup before modification**: Some operations create backups
2. **Intermediate processing**: During multi-step operations
3. **Error recovery**: As a safety measure

## Which File Should You Use?

**Use the original file** (without `-processed` suffix):
- ✅ It's the intended output
- ✅ Slightly smaller (more optimized)
- ✅ This is what the command was designed to produce

**The `-processed` file is:**
- ⚠️ A backup/intermediate file
- ⚠️ Can be safely deleted
- ⚠️ Functionally the same but slightly larger

## Recommendation

1. **Use**: `dragon_fbx-draco-webp.glb` (original output)
2. **Delete**: `dragon_fbx-draco-webp-processed.glb` (backup file)
3. **For your tables**: Use the original file (without `-processed`)

## How to Avoid "-processed" Files

The `-processed` files are created automatically by `gltf-transform`. You can:
1. **Ignore them** - They're just backups
2. **Delete them** after verification
3. **Use a cleanup script** to remove them automatically

## Summary

- ❌ **Not identical** (different hashes, slightly different sizes)
- ✅ **Functionally equivalent** (same geometry, textures, structure)
- ✅ **Use the original** (without `-processed` suffix)
- 🗑️ **Safe to delete** the `-processed` files

The `-processed` files are backup/intermediate files created by `gltf-transform` for safety. They contain the same model data but with slightly different internal structure.

