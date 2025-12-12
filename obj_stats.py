"""
OBJ File Statistics Analyzer
Extracts geometry statistics from OBJ files for comparison with GLB output
"""

import os
import sys


def get_obj_stats(file_path):
    """Extract statistics from OBJ file."""
    stats = {
        'file_size': 0,
        'vertices': 0,
        'texture_coords': 0,
        'normals': 0,
        'faces': 0,
        'triangles': 0,
        'quads': 0,
        'ngons': 0,
        'materials': 0,
        'groups': 0,
        'objects': 0,
        'unique_vertices': set(),
        'has_mtl': False
    }
    
    try:
        file_size = os.path.getsize(file_path)
        stats['file_size'] = file_size
        
        # Check for MTL file
        mtl_path = file_path.replace('.obj', '.mtl')
        if os.path.exists(mtl_path):
            stats['has_mtl'] = True
            # Count materials in MTL file
            with open(mtl_path, 'r') as f:
                for line in f:
                    if line.startswith('newmtl'):
                        stats['materials'] += 1
        
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                
                parts = line.split()
                if not parts:
                    continue
                
                command = parts[0]
                
                if command == 'v':  # Vertex
                    stats['vertices'] += 1
                    if len(parts) >= 4:
                        try:
                            x, y, z = float(parts[1]), float(parts[2]), float(parts[3])
                            stats['unique_vertices'].add((round(x, 6), round(y, 6), round(z, 6)))
                        except ValueError:
                            pass
                
                elif command == 'vt':  # Texture coordinate
                    stats['texture_coords'] += 1
                
                elif command == 'vn':  # Normal
                    stats['normals'] += 1
                
                elif command == 'f':  # Face
                    stats['faces'] += 1
                    # Count vertices in face
                    face_vertices = len(parts) - 1
                    if face_vertices == 3:
                        stats['triangles'] += 1
                    elif face_vertices == 4:
                        stats['quads'] += 1
                    else:
                        stats['ngons'] += 1
                
                elif command == 'g':  # Group
                    stats['groups'] += 1
                
                elif command == 'o':  # Object
                    stats['objects'] += 1
        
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
        print(f"Error reading OBJ file: {e}")
        return None
    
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
        print("Usage: python obj_stats.py <obj_file_path>")
        print("Example: python obj_stats.py assets/E 45 Aircraft_obj.obj")
        sys.exit(1)
    
    file_path = sys.argv[1]
    
    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    
    print("=" * 60)
    print("OBJ File Statistics")
    print("=" * 60)
    print(f"File: {file_path}")
    print()
    
    stats = get_obj_stats(file_path)
    
    if stats is None:
        print("Error: Could not analyze OBJ file")
        sys.exit(1)
    
    print("Statistics:")
    print("-" * 60)
    print(f"File size: {format_size(stats['file_size'])} ({stats['file_size']:,} bytes)")
    print()
    print("Geometry:")
    print(f"  Vertices: {stats['vertices']:,}")
    print(f"  Unique vertices: {stats['unique_vertices_count']:,}")
    if stats['vertices'] > 0:
        print(f"  Vertex reuse: {stats['vertex_reuse']:.1f}%")
    print(f"  Texture coordinates: {stats['texture_coords']:,}")
    print(f"  Normals: {stats['normals']:,}")
    print()
    print("Faces:")
    print(f"  Total faces: {stats['faces']:,}")
    print(f"  Triangles: {stats['triangles']:,}")
    if stats['quads'] > 0:
        print(f"  Quads: {stats['quads']:,}")
    if stats['ngons'] > 0:
        print(f"  N-gons: {stats['ngons']:,}")
    print()
    print("Structure:")
    print(f"  Objects: {stats['objects']:,}")
    print(f"  Groups: {stats['groups']:,}")
    print(f"  Materials: {stats['materials']:,} {'(from .mtl file)' if stats['has_mtl'] else '(no .mtl file)'}")
    print()
    print("=" * 60)


if __name__ == '__main__':
    main()

