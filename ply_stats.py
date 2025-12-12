"""
PLY File Statistics Analyzer
Extracts geometry statistics from PLY files for comparison with GLB output
"""

import os
import sys
import struct


def get_ply_stats(file_path):
    """Extract statistics from PLY file (ASCII or binary)."""
    stats = {
        'file_size': os.path.getsize(file_path),
        'vertices': 0,
        'faces': 0,
        'triangles': 0,
        'unique_vertices': set(),
        'is_ascii': True,
        'has_colors': False,
        'has_normals': False,
        'has_texture_coords': False
    }
    
    try:
        # Check if ASCII or binary
        with open(file_path, 'rb') as f:
            header = f.read(1024).decode('ascii', errors='ignore')
            if 'format binary' in header.lower():
                stats['is_ascii'] = False
        
        if stats['is_ascii']:
            stats = parse_ply_ascii_stats(file_path, stats)
        else:
            stats = parse_ply_binary_stats(file_path, stats)
        
        stats['unique_vertices_count'] = len(stats['unique_vertices'])
        stats['total_vertices'] = stats['vertices']
        
        # Calculate vertex reuse
        if stats['vertices'] > 0:
            stats['vertex_reuse'] = (1 - stats['unique_vertices_count'] / stats['vertices']) * 100
        else:
            stats['vertex_reuse'] = 0
        
        # If no explicit triangles, assume all faces are triangles
        if stats['triangles'] == 0 and stats['faces'] > 0:
            stats['triangles'] = stats['faces']
        
    except Exception as e:
        print(f"Error reading PLY file: {e}")
        return None
    
    return stats


def parse_ply_ascii_stats(file_path, stats):
    """Parse ASCII PLY file for statistics."""
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()
    
    i = 0
    num_vertices = 0
    num_faces = 0
    in_header = True
    vertex_properties = []
    face_properties = []
    
    # Parse header
    while i < len(lines) and in_header:
        line = lines[i].strip()
        if line.startswith('element vertex'):
            num_vertices = int(line.split()[2])
        elif line.startswith('element face'):
            num_faces = int(line.split()[2])
        elif line.startswith('property'):
            parts = line.split()
            if len(parts) >= 3:
                prop_type = parts[1]
                prop_name = parts[2]
                if 'vertex' in lines[i-1] if i > 0 else False:
                    vertex_properties.append((prop_type, prop_name))
                elif 'face' in lines[i-1] if i > 0 else False:
                    face_properties.append((prop_type, prop_name))
        elif line == 'end_header':
            in_header = False
            i += 1
            break
        i += 1
    
    stats['vertices'] = num_vertices
    stats['faces'] = num_faces
    
    # Check for colors, normals, texture coords in properties
    prop_names = [p[1].lower() for p in vertex_properties]
    stats['has_colors'] = any('red' in n or 'green' in n or 'blue' in n or 'r' == n or 'g' == n or 'b' == n for n in prop_names)
    stats['has_normals'] = any('nx' in n or 'ny' in n or 'nz' in n or 'normal' in n for n in prop_names)
    stats['has_texture_coords'] = any('s' == n or 't' == n or 'u' == n or 'v' == n or 'texture' in n for n in prop_names)
    
    # Parse vertices
    for j in range(num_vertices):
        if i + j < len(lines):
            parts = lines[i + j].strip().split()
            if len(parts) >= 3:
                try:
                    x, y, z = float(parts[0]), float(parts[1]), float(parts[2])
                    stats['unique_vertices'].add((round(x, 6), round(y, 6), round(z, 6)))
                except ValueError:
                    pass
    
    i += num_vertices
    
    # Parse faces and count triangles
    for j in range(num_faces):
        if i + j < len(lines):
            parts = lines[i + j].strip().split()
            if len(parts) > 0:
                try:
                    num_face_vertices = int(parts[0])
                    if num_face_vertices == 3:
                        stats['triangles'] += 1
                    elif num_face_vertices > 3:
                        # N-gon, triangulate (n-2 triangles)
                        stats['triangles'] += (num_face_vertices - 2)
                except (ValueError, IndexError):
                    pass
    
    return stats


def parse_ply_binary_stats(file_path, stats):
    """Parse binary PLY file for statistics."""
    with open(file_path, 'rb') as f:
        # Parse header
        header_lines = []
        while True:
            line = f.readline()
            header_lines.append(line)
            if b'end_header' in line:
                break
        
        header = b''.join(header_lines).decode('ascii', errors='ignore')
        
        # Extract counts and properties
        num_vertices = 0
        num_faces = 0
        vertex_properties = []
        
        for line in header.split('\n'):
            if 'element vertex' in line:
                num_vertices = int(line.split()[2])
            elif 'element face' in line:
                num_faces = int(line.split()[2])
            elif 'property' in line and 'vertex' in header.split('element vertex')[0].split('element face')[0] if 'element face' in header else True:
                parts = line.split()
                if len(parts) >= 3:
                    vertex_properties.append((parts[1], parts[2]))
        
        stats['vertices'] = num_vertices
        stats['faces'] = num_faces
        
        # Check for colors, normals, texture coords
        prop_names = [p[1].lower() for p in vertex_properties]
        stats['has_colors'] = any('red' in n or 'green' in n or 'blue' in n or 'r' == n or 'g' == n or 'b' == n for n in prop_names)
        stats['has_normals'] = any('nx' in n or 'ny' in n or 'nz' in n or 'normal' in n for n in prop_names)
        stats['has_texture_coords'] = any('s' == n or 't' == n or 'u' == n or 'v' == n or 'texture' in n for n in prop_names)
        
        # Check endianness
        is_little_endian = b'format binary_little_endian' in header.lower() or b'format binary' in header.lower()
        
        # Calculate vertex size (at least x, y, z = 12 bytes)
        vertex_size = 12  # Minimum: x, y, z (3 floats)
        if stats['has_normals']:
            vertex_size += 12  # nx, ny, nz
        if stats['has_colors']:
            vertex_size += 12  # r, g, b (or more)
        if stats['has_texture_coords']:
            vertex_size += 8  # u, v
        
        # Read vertices (simplified - just read x, y, z)
        for _ in range(num_vertices):
            if is_little_endian:
                x, y, z = struct.unpack('<fff', f.read(12))
            else:
                x, y, z = struct.unpack('>fff', f.read(12))
            stats['unique_vertices'].add((round(x, 6), round(y, 6), round(z, 6)))
            # Skip remaining properties
            if vertex_size > 12:
                f.read(vertex_size - 12)
        
        # Read faces and count triangles
        for _ in range(num_faces):
            if is_little_endian:
                num_face_vertices = struct.unpack('<B', f.read(1))[0]
            else:
                num_face_vertices = struct.unpack('>B', f.read(1))[0]
            
            if num_face_vertices == 3:
                stats['triangles'] += 1
            elif num_face_vertices > 3:
                stats['triangles'] += (num_face_vertices - 2)
            
            # Skip face vertex indices
            if is_little_endian:
                f.read(4 * num_face_vertices)
            else:
                f.read(4 * num_face_vertices)
    
    return stats


def format_size(size_bytes):
    """Format file size in human-readable format."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


def main():
    if len(sys.argv) < 2:
        print("Usage: python ply_stats.py <ply_file_path>")
        print("Example: python ply_stats.py assets/model.ply")
        sys.exit(1)
    
    file_path = sys.argv[1]
    
    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    
    print("=" * 60)
    print("PLY File Statistics")
    print("=" * 60)
    print(f"File: {file_path}")
    print()
    
    stats = get_ply_stats(file_path)
    
    if stats is None:
        print("Error: Could not analyze PLY file")
        sys.exit(1)
    
    print("Statistics:")
    print("-" * 60)
    print(f"File size: {format_size(stats['file_size'])} ({stats['file_size']:,} bytes)")
    print(f"Format: {'ASCII' if stats['is_ascii'] else 'Binary'} PLY")
    print()
    print("Geometry:")
    print(f"  Vertices: {stats['vertices']:,}")
    print(f"  Unique vertices: {stats['unique_vertices_count']:,}")
    if stats['vertices'] > 0:
        print(f"  Vertex reuse: {stats['vertex_reuse']:.1f}%")
    print(f"  Faces: {stats['faces']:,}")
    print(f"  Triangles: {stats['triangles']:,}")
    print()
    print("Properties:")
    print(f"  Has colors: {'Yes' if stats['has_colors'] else 'No'}")
    print(f"  Has normals: {'Yes' if stats['has_normals'] else 'No'}")
    print(f"  Has texture coordinates: {'Yes' if stats['has_texture_coords'] else 'No'}")
    print()
    print("=" * 60)


if __name__ == '__main__':
    main()

