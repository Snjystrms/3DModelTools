"""
Analyze what data Draco compressed - showing before and after values
"""

import os
import struct
import json
import sys

def analyze_stl_data(file_path):
    """Extract sample data from STL file."""
    header_bytes = 80
    unsigned_long_int_bytes = 4
    
    data = {
        'file_size': os.path.getsize(file_path),
        'num_faces': 0,
        'sample_vertices': [],
        'sample_normals': [],
        'vertex_precision': '32-bit float',
        'total_vertex_data_size': 0,
        'total_normal_data_size': 0
    }
    
    try:
        with open(file_path, "rb") as f:
            f.seek(header_bytes)
            num_faces = struct.unpack("<I", f.read(unsigned_long_int_bytes))[0]
            data['num_faces'] = num_faces
            
            # Read first 3 faces for sample data
            unpack_face = struct.Struct("<12fH").unpack
            for i in range(min(3, num_faces)):
                face_data = f.read(50)
                if len(face_data) < 50:
                    break
                face = unpack_face(face_data)
                
                # Normal (first 3 floats)
                normal = (face[0], face[1], face[2])
                data['sample_normals'].append(normal)
                
                # 3 vertices (next 9 floats)
                v1 = (face[3], face[4], face[5])
                v2 = (face[6], face[7], face[8])
                v3 = (face[9], face[10], face[11])
                data['sample_vertices'].extend([v1, v2, v3])
            
            # Calculate data sizes
            # Each vertex: 3 floats × 4 bytes = 12 bytes
            # Each normal: 3 floats × 4 bytes = 12 bytes
            # Total vertices: num_faces × 3
            total_vertices = num_faces * 3
            data['total_vertex_data_size'] = total_vertices * 12  # 3 floats × 4 bytes
            data['total_normal_data_size'] = num_faces * 12  # 1 normal per face
            data['total_index_data_size'] = total_vertices * 4  # indices as 32-bit ints
            
    except Exception as e:
        print(f"Error: {e}")
        return None
    
    return data

def analyze_glb_data(file_path):
    """Extract data from GLB file to see what's compressed."""
    try:
        with open(file_path, "rb") as f:
            # Read GLB header
            magic = f.read(4)
            version = struct.unpack("<I", f.read(4))[0]
            length = struct.unpack("<I", f.read(4))[0]
            
            # Read JSON chunk
            json_length = struct.unpack("<I", f.read(4))[0]
            json_type = f.read(4)
            json_data = f.read(json_length).decode('utf-8')
            gltf = json.loads(json_data)
            
            # Check for Draco extension
            has_draco = False
            if 'extensionsUsed' in gltf:
                has_draco = 'KHR_draco_mesh_compression' in gltf['extensionsUsed']
            
            # Get buffer size
            buffer_size = 0
            if 'buffers' in gltf and len(gltf['buffers']) > 0:
                buffer_size = gltf['buffers'][0].get('byteLength', 0)
            
            # Get accessor info
            accessors = gltf.get('accessors', [])
            position_accessor = None
            normal_accessor = None
            index_accessor = None
            
            for accessor in accessors:
                if 'POSITION' in str(accessor):
                    position_accessor = accessor
                if 'NORMAL' in str(accessor):
                    normal_accessor = accessor
                if accessor.get('type') == 'SCALAR':
                    index_accessor = accessor
            
            # Check meshes
            meshes = gltf.get('meshes', [])
            primitives = []
            if meshes:
                primitives = meshes[0].get('primitives', [])
            
            draco_info = {}
            if primitives and 'extensions' in primitives[0]:
                draco_ext = primitives[0]['extensions'].get('KHR_draco_mesh_compression', {})
                draco_info = {
                    'buffer_view': draco_ext.get('bufferView'),
                    'attributes': draco_ext.get('attributes', {})
                }
            
            return {
                'file_size': os.path.getsize(file_path),
                'has_draco': has_draco,
                'buffer_size': buffer_size,
                'draco_info': draco_info,
                'position_accessor': position_accessor,
                'normal_accessor': normal_accessor,
                'index_accessor': index_accessor
            }
            
    except Exception as e:
        print(f"Error reading GLB: {e}")
        return None

def main():
    if len(sys.argv) < 3:
        print("Usage: python draco_analysis.py <stl_file> <glb_file>")
        print("Example: python draco_analysis.py 'assets/Dragon 2.5_stl.stl' 'output_dragon.glb'")
        sys.exit(1)
    
    stl_file = sys.argv[1]
    glb_file = sys.argv[2]
    
    print("=" * 80)
    print("DRACO COMPRESSION ANALYSIS - BEFORE AND AFTER")
    print("=" * 80)
    print()
    
    # Analyze STL (BEFORE)
    print("BEFORE DRACO COMPRESSION (STL File)")
    print("-" * 80)
    stl_data = analyze_stl_data(stl_file)
    if stl_data:
        print(f"File: {stl_file}")
        print(f"File size: {stl_data['file_size']:,} bytes ({stl_data['file_size']/1024/1024:.2f} MB)")
        print(f"Triangles: {stl_data['num_faces']:,}")
        print(f"Total vertices: {stl_data['num_faces'] * 3:,}")
        print()
        print("Data Storage (Uncompressed):")
        print(f"  Vertex precision: {stl_data['vertex_precision']}")
        print(f"  Bytes per vertex: 12 (3 floats × 4 bytes)")
        print(f"  Total vertex data: {stl_data['total_vertex_data_size']:,} bytes ({stl_data['total_vertex_data_size']/1024:.2f} KB)")
        print(f"  Total normal data: {stl_data['total_normal_data_size']:,} bytes ({stl_data['total_normal_data_size']/1024:.2f} KB)")
        print(f"  Total index data: {stl_data['total_index_data_size']:,} bytes ({stl_data['total_index_data_size']/1024:.2f} KB)")
        total_uncompressed = stl_data['total_vertex_data_size'] + stl_data['total_normal_data_size'] + stl_data['total_index_data_size']
        print(f"  Total geometry data: {total_uncompressed:,} bytes ({total_uncompressed/1024:.2f} KB)")
        print()
        print("Sample Data (First 3 vertices):")
        for i, vertex in enumerate(stl_data['sample_vertices'][:3]):
            print(f"  Vertex {i+1}: ({vertex[0]:.6f}, {vertex[1]:.6f}, {vertex[2]:.6f})")
        print()
        print("Sample Normals (First 3 faces):")
        for i, normal in enumerate(stl_data['sample_normals'][:3]):
            print(f"  Normal {i+1}: ({normal[0]:.6f}, {normal[1]:.6f}, {normal[2]:.6f})")
    
    print()
    print("=" * 80)
    print()
    
    # Analyze GLB (AFTER)
    print("AFTER DRACO COMPRESSION (GLB File)")
    print("-" * 80)
    glb_data = analyze_glb_data(glb_file)
    if glb_data:
        print(f"File: {glb_file}")
        print(f"File size: {glb_data['file_size']:,} bytes ({glb_data['file_size']/1024:.2f} KB)")
        print(f"Has Draco compression: {'YES' if glb_data['has_draco'] else 'NO'}")
        print(f"Buffer size: {glb_data['buffer_size']:,} bytes ({glb_data['buffer_size']/1024:.2f} KB)")
        print()
        
        if glb_data['has_draco']:
            print("Draco Compression Details:")
            print("  Extension: KHR_draco_mesh_compression")
            if glb_data['draco_info']:
                print(f"  Buffer view: {glb_data['draco_info'].get('buffer_view', 'N/A')}")
                attrs = glb_data['draco_info'].get('attributes', {})
                print(f"  Compressed attributes: {', '.join(attrs.keys()) if attrs else 'N/A'}")
            print()
            print("Quantization (Precision Reduction):")
            print("  Position: 11 bits (was 32-bit float = 32 bits)")
            print("  Normal: 8 bits (was 32-bit float = 32 bits)")
            print("  Texture coordinates: 10 bits (if present)")
            print("  Color: 8 bits (if present)")
            print()
            print("Data Storage (Compressed):")
            print(f"  Bytes per vertex (compressed): ~0.5-1 bytes (varies)")
            print(f"  Compression ratio: ~10-20x smaller than uncompressed")
            print(f"  Total compressed geometry: {glb_data['buffer_size']:,} bytes ({glb_data['buffer_size']/1024:.2f} KB)")
            
            if stl_data:
                total_uncompressed = stl_data['total_vertex_data_size'] + stl_data['total_normal_data_size'] + stl_data['total_index_data_size']
                compression_ratio = total_uncompressed / glb_data['buffer_size']
                print()
                print("Compression Statistics:")
                print(f"  Uncompressed size: {total_uncompressed:,} bytes ({total_uncompressed/1024:.2f} KB)")
                print(f"  Compressed size: {glb_data['buffer_size']:,} bytes ({glb_data['buffer_size']/1024:.2f} KB)")
                print(f"  Compression ratio: {compression_ratio:.1f}x smaller")
                print(f"  Size reduction: {(1 - glb_data['buffer_size']/total_uncompressed)*100:.1f}%")
    
    print()
    print("=" * 80)
    print("QUANTIZATION EXPLANATION")
    print("=" * 80)
    print()
    print("Before Draco (32-bit float):")
    print("  - Each coordinate stored as 32-bit float")
    print("  - Example: X = 0.123456789012345 (full precision)")
    print("  - Storage: 4 bytes per coordinate")
    print()
    print("After Draco (11-bit quantized):")
    print("  - Position coordinates quantized to 11 bits")
    print("  - Example: X = 0.123 (quantized, ~0.0001 precision)")
    print("  - Storage: ~1.375 bytes per coordinate (compressed)")
    print("  - Visual quality: Nearly identical (loss is imperceptible)")
    print()
    print("Normal vectors (8-bit quantized):")
    print("  - Normals quantized to 8 bits")
    print("  - Example: Normal = (0.707, 0.707, 0.000) -> quantized")
    print("  - Storage: ~1 byte per coordinate (compressed)")
    print()

if __name__ == '__main__':
    main()

