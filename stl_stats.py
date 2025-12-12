"""
STL File Statistics Analyzer
Analyzes STL files and provides detailed statistics similar to gltf-pipeline --stats
"""

import os
import struct
import sys


def analyze_stl_binary(file_path):
    """Analyze binary STL file and return statistics."""
    header_bytes = 80
    unsigned_long_int_bytes = 4
    float_bytes = 4
    vec3_bytes = 4 * 3
    spacer_bytes = 2
    
    stats = {
        'file_size': 0,
        'is_binary': True,
        'num_faces': 0,
        'num_vertices': 0,
        'num_unique_vertices': 0,
        'file_size_bytes': 0,
        'estimated_vertex_count': 0
    }
    
    try:
        file_size = os.path.getsize(file_path)
        stats['file_size'] = file_size
        stats['file_size_bytes'] = file_size
        
        with open(file_path, "rb") as f:
            # Skip header
            f.seek(header_bytes)
            
            # Read number of faces
            num_faces_bytes = f.read(unsigned_long_int_bytes)
            num_faces = struct.unpack("<I", num_faces_bytes)[0]
            stats['num_faces'] = num_faces
            
            # Calculate expected file size
            expected_size = header_bytes + unsigned_long_int_bytes + num_faces * (
                vec3_bytes * 3 + spacer_bytes + vec3_bytes)
            
            # Each face has 3 vertices, but vertices are shared
            # Estimate: typically 50% of vertices are unique (depends on model)
            estimated_vertices = num_faces * 3
            stats['estimated_vertex_count'] = estimated_vertices
            
            # Read all vertices to count unique ones
            vertices = set()
            unpack_face = struct.Struct("<12fH").unpack
            
            for _ in range(num_faces):
                face_data = f.read(50)  # 12 floats (normal + 3 vertices) + 2 bytes spacer
                if len(face_data) < 50:
                    break
                face = unpack_face(face_data)
                # Extract 3 vertices (indices 3-11 in the unpacked tuple)
                v1 = (face[3], face[4], face[5])
                v2 = (face[6], face[7], face[8])
                v3 = (face[9], face[10], face[11])
                vertices.add(v1)
                vertices.add(v2)
                vertices.add(v3)
            
            stats['num_unique_vertices'] = len(vertices)
            stats['num_vertices'] = num_faces * 3
            
    except Exception as e:
        print(f"Error reading binary STL: {e}")
        return None
    
    return stats


def analyze_stl_ascii(file_path):
    """Analyze ASCII STL file and return statistics."""
    stats = {
        'file_size': 0,
        'is_binary': False,
        'num_faces': 0,
        'num_vertices': 0,
        'num_unique_vertices': 0,
        'file_size_bytes': 0,
        'estimated_vertex_count': 0
    }
    
    try:
        file_size = os.path.getsize(file_path)
        stats['file_size'] = file_size
        stats['file_size_bytes'] = file_size
        
        vertices = set()
        num_faces = 0
        
        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()
                if line.startswith('facet normal'):
                    num_faces += 1
                elif line.startswith('vertex'):
                    # Extract vertex coordinates
                    parts = line.split()
                    if len(parts) >= 4:
                        try:
                            x = float(parts[1])
                            y = float(parts[2])
                            z = float(parts[3])
                            vertices.add((x, y, z))
                        except ValueError:
                            pass
        
        stats['num_faces'] = num_faces
        stats['num_unique_vertices'] = len(vertices)
        stats['num_vertices'] = num_faces * 3
        
    except Exception as e:
        print(f"Error reading ASCII STL: {e}")
        return None
    
    return stats


def check_binary_stl(file_path):
    """Check if STL file is binary format."""
    header_bytes = 80
    unsigned_long_int_bytes = 4
    float_bytes = 4
    vec3_bytes = 4 * 3
    spacer_bytes = 2
    
    try:
        with open(file_path, "rb") as f:
            f.seek(header_bytes)
            num_faces_bytes = f.read(unsigned_long_int_bytes)
            number_faces = struct.unpack("<I", num_faces_bytes)[0]
            
            # Calculate expected size
            stl_assume_bytes = header_bytes + unsigned_long_int_bytes + number_faces * (
                vec3_bytes * 3 + spacer_bytes + vec3_bytes)
            
            return stl_assume_bytes == os.path.getsize(file_path)
    except:
        return False


def format_size(size_bytes):
    """Format file size in human-readable format."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


def main():
    if len(sys.argv) < 2:
        print("Usage: python stl_stats.py <stl_file_path>")
        print("Example: python stl_stats.py assets/Dragon 2.5_stl.stl")
        sys.exit(1)
    
    file_path = sys.argv[1]
    
    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    
    print("=" * 60)
    print("STL File Statistics")
    print("=" * 60)
    print(f"File: {file_path}")
    print()
    
    # Check if binary or ASCII
    is_binary = check_binary_stl(file_path)
    
    if is_binary:
        print("Format: Binary STL")
        stats = analyze_stl_binary(file_path)
    else:
        print("Format: ASCII STL")
        stats = analyze_stl_ascii(file_path)
    
    if stats is None:
        print("Error: Could not analyze STL file")
        sys.exit(1)
    
    print()
    print("Statistics:")
    print("-" * 60)
    print(f"File size: {format_size(stats['file_size_bytes'])} ({stats['file_size_bytes']:,} bytes)")
    print(f"Format: {'Binary' if stats['is_binary'] else 'ASCII'} STL")
    print()
    print("Geometry:")
    print(f"  Triangles (faces): {stats['num_faces']:,}")
    print(f"  Total vertices: {stats['num_vertices']:,} (faces × 3)")
    print(f"  Unique vertices: {stats['num_unique_vertices']:,}")
    if stats['num_vertices'] > 0:
        vertex_reuse_ratio = (1 - stats['num_unique_vertices'] / stats['num_vertices']) * 100
        print(f"  Vertex reuse: {vertex_reuse_ratio:.1f}%")
    print()
    print("Estimated data:")
    print(f"  Vertices (estimated): ~{stats['num_unique_vertices']:,}")
    print(f"  Triangles: {stats['num_faces']:,}")
    print()
    print("=" * 60)


if __name__ == '__main__':
    main()

