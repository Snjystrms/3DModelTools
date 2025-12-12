# Validation Parameters Analysis - Pre vs Post

## Current Parameters Assessment

### Current Parameters (Both Sheets):
1. Validation Type
2. File
3. Validation Method
4. Status
5. Errors
6. Warnings
7. Non-manifold Edges
8. Degenerate Triangles
9. Missing Normals
10. UV Issues
11. Schema Errors
12. Extension Errors

---

## Pre-Validation (Source Files: STL, OBJ, FBX, PLY)

### ✅ **Useful Parameters:**
- **Validation Type**: ✅ Useful (Geometry Pre, Format Check)
- **File**: ✅ Useful
- **Validation Method**: ✅ Useful (stl_stats.py, obj_stats.py, etc.)
- **Status**: ✅ Useful (Pass/Fail)
- **Errors**: ✅ Useful (file reading errors, format errors)
- **Warnings**: ✅ Useful (format warnings, missing textures)

### ❌ **Not Applicable/Can't Check:**
- **Non-manifold Edges**: ❌ Can't check with basic stats tools (need Blender/MeshLab)
- **Degenerate Triangles**: ❌ Can't check with basic stats tools
- **Missing Normals**: ❌ N/A for STL (normals computed, not stored)
- **UV Issues**: ⚠️ Partially (can check if textures referenced, but can't validate UVs)
- **Schema Errors**: ❌ N/A (not GLTF format yet)
- **Extension Errors**: ❌ N/A (not GLTF format yet)

### ➕ **Should Add for Pre-Validation:**
- **File Format Validity**: ✅ Can check (is file valid STL/OBJ/FBX/PLY?)
- **File Size**: ✅ Can check (from stats)
- **Triangle Count**: ✅ Can check (from stats)
- **Vertex Count**: ✅ Can check (from stats)
- **Texture References**: ✅ Can check (for OBJ/FBX - are textures referenced?)
- **Material References**: ✅ Can check (for OBJ/FBX - are materials referenced?)

---

## Post-Validation (GLB/GLTF Files)

### ✅ **Useful Parameters:**
- **Validation Type**: ✅ Useful (GLTF Schema, Performance Stats, Extension)
- **File**: ✅ Useful
- **Validation Method**: ✅ Useful (gltf-validator, gltf-transform validate, etc.)
- **Status**: ✅ Useful (Pass/Fail)
- **Errors**: ✅ Useful (schema errors, buffer errors)
- **Warnings**: ✅ Useful (schema warnings)
- **Schema Errors**: ✅ Can check (gltf-validator)
- **Extension Errors**: ✅ Can check (gltf-validator)

### ⚠️ **Partially Useful:**
- **Degenerate Triangles**: ⚠️ Can check with gltf-validator (but not all tools report this)
- **Missing Normals**: ⚠️ Can check with gltf-validator (but not all tools report this)
- **UV Issues**: ⚠️ Can check with gltf-validator (but not all tools report this)
- **Non-manifold Edges**: ❌ Can't check with basic tools (need Blender/MeshLab)

### ➕ **Should Add for Post-Validation:**
- **Buffer Errors**: ✅ Can check (buffer size mismatches, invalid data)
- **Accessor Errors**: ✅ Can check (invalid accessor bounds, types)
- **Image Errors**: ✅ Can check (invalid image format, size)
- **Material Errors**: ✅ Can check (invalid material properties)
- **Performance Metrics**: ✅ Can check (draw calls, file size, triangle count)

---

## Recommended Parameter Sets

### **Option 1: Keep Same Parameters (Current)**
**Pros:**
- ✅ Consistent structure across both sheets
- ✅ Easy to compare pre vs post
- ✅ Some parameters marked as N/A for pre-validation

**Cons:**
- ❌ Many parameters are N/A for pre-validation
- ❌ Missing some useful pre-validation parameters
- ❌ Not optimized for each validation type

### **Option 2: Separate Parameter Sets (Recommended)**

#### **Pre-Validation Parameters:**
1. Validation Type
2. File
3. Validation Method
4. Status
5. Errors
6. Warnings
7. **File Format Validity** (NEW)
8. **File Size** (NEW)
9. **Triangle Count** (NEW)
10. **Vertex Count** (NEW)
11. **Texture References** (NEW - for OBJ/FBX)
12. **Material References** (NEW - for OBJ/FBX)

#### **Post-Validation Parameters:**
1. Validation Type
2. File
3. Validation Method
4. Status
5. Errors
6. Warnings
7. **Buffer Errors** (NEW)
8. **Accessor Errors** (NEW)
9. **Image Errors** (NEW)
10. **Material Errors** (NEW)
11. Schema Errors
12. Extension Errors
13. **Performance Metrics** (NEW - draw calls, file size)

### **Option 3: Hybrid (Best of Both)**

#### **Common Parameters (Both Sheets):**
1. Validation Type
2. File
3. Validation Method
4. Status
5. Errors
6. Warnings

#### **Pre-Validation Specific:**
7. File Format Validity
8. File Size
9. Triangle Count
10. Vertex Count
11. Texture References (OBJ/FBX)
12. Material References (OBJ/FBX)

#### **Post-Validation Specific:**
7. Buffer Errors
8. Accessor Errors
9. Image Errors
10. Material Errors
11. Schema Errors
12. Extension Errors
13. Degenerate Triangles
14. Missing Normals
15. UV Issues

---

## Recommendation

**Use Option 3 (Hybrid)** - Keep common parameters, add specific ones for each:

### **Pre-Validation Sheet:**
- Common parameters (1-6)
- Pre-specific: File Format, File Size, Triangle Count, Vertex Count, Texture/Material References

### **Post-Validation Sheet:**
- Common parameters (1-6)
- Post-specific: Buffer/Accessor/Image/Material Errors, Schema/Extension Errors, Geometry Issues

This gives you:
- ✅ Consistency (same base parameters)
- ✅ Relevance (parameters that make sense for each stage)
- ✅ Completeness (all important checks covered)

