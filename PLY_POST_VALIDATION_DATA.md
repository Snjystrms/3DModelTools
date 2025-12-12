# PLY Post-Validation Data

## Post-Validation Results for dragon_ply-draco-webp-optimized.glb

### Validation Method:
- **Tool**: gltf-transform validate
- **Validation Type**: GLTF Schema Validation
- **File**: dragon_ply-draco-webp-optimized.glb

### Validation Results:

#### **Errors:**
- **Count**: 0
- **Status**: No errors found

#### **Warnings:**
- **Count**: 0
- **Status**: No warnings found

#### **Info Messages:**
- **Count**: 2 (informational, not errors)
- **Details**:
  1. **UNSUPPORTED_EXTENSION**: Cannot validate an extension as it is not supported by the validator: 'EXT_meshopt_compression'
     - **Severity**: Info (2)
     - **Pointer**: /extensionsUsed/0
     - **Note**: Extension is valid but not recognized by validator (non-critical)
  
  2. **UNUSED_OBJECT**: This object may be unused
     - **Severity**: Info (2)
     - **Pointer**: /buffers/0
     - **Note**: Unused buffer info (non-critical)

#### **Hints:**
- **Count**: 0
- **Status**: No hints found

### Validation Status:
- **Overall Status**: **Pass** ✅
- **Schema Compliance**: Valid GLTF 2.0
- **All Error Categories**: 0 errors
- **All Warning Categories**: 0 warnings

### Detailed Error Breakdown:
- **Buffer Errors**: 0
- **Accessor Errors**: 0
- **Image Errors**: 0
- **Material Errors**: 0
- **Schema Errors**: 0
- **Extension Errors**: 0 (info messages are informational, not errors)

### Table Row Data:

| Column | Value |
|--------|-------|
| Validation Type | GLTF Schema |
| File | dragon_ply-draco-webp-optimized.glb |
| Validation Method | gltf-transform validate |
| Status | Pass |
| Errors | 0 |
| Warnings | 0 |
| Buffer Errors | 0 |
| Accessor Errors | 0 |
| Image Errors | 0 |
| Material Errors | 0 |
| Schema Errors | 0 |
| Extension Errors | 0* |
| Performance Metrics | N/A |

**Note**: *Extension info messages (2) are informational, not errors:
- 1 unsupported extension (EXT_meshopt_compression) - valid but not recognized by validator
- 1 unused buffer info - non-critical

### Summary:
✅ **Validation Passed** - File is valid GLTF 2.0 format with no errors or warnings. Info messages are informational only and do not affect file validity or usability.

