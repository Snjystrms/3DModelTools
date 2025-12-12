"""
FBX File Statistics Extractor
Gets stats from FBX by temporarily converting to GLB
"""

import os
import sys
import subprocess
import tempfile


def get_fbx_stats_via_conversion(file_path):
    """Get FBX stats by converting to GLB temporarily."""
    temp_glb = file_path + '.temp_stats.glb'
    
    try:
        # Convert FBX to GLB (temporary)
        print(f"Converting FBX to GLB temporarily...")
        result = subprocess.run([
            'python', 'server/convert.py', 'fbx', file_path, temp_glb
        ], capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__)))
        
        if result.returncode != 0:
            print(f"Error converting FBX: {result.stderr}")
            return None
        
        if not os.path.exists(temp_glb):
            print("Error: Conversion failed, temp GLB not created")
            return None
        
        # Get stats from GLB
        print("Extracting statistics from GLB...")
        stats_result = subprocess.run([
            'gltf-pipeline', '-i', temp_glb, '--stats'
        ], capture_output=True, text=True)
        
        # Parse stats
        stats = {
            'file_size': os.path.getsize(file_path),
            'temp_glb_size': os.path.getsize(temp_glb) if os.path.exists(temp_glb) else 0
        }
        
        for line in stats_result.stdout.split('\n'):
            if 'Total byte length' in line:
                try:
                    stats['buffer_size'] = int(line.split()[-2])
                except:
                    pass
            elif 'Rendered primitives' in line:
                try:
                    stats['triangles'] = int(line.split()[-1])
                except:
                    pass
            elif 'Draw calls' in line:
                try:
                    stats['draw_calls'] = int(line.split()[-1])
                except:
                    pass
            elif 'Nodes' in line and ':' in line:
                try:
                    stats['nodes'] = int(line.split()[-1])
                except:
                    pass
            elif 'Meshes' in line and ':' in line:
                try:
                    stats['meshes'] = int(line.split()[-1])
                except:
                    pass
            elif 'Materials' in line and ':' in line:
                try:
                    stats['materials'] = int(line.split()[-1])
                except:
                    pass
            elif 'Images' in line and ':' in line:
                try:
                    stats['textures'] = int(line.split()[-1])
                except:
                    pass
            elif 'Animations' in line and ':' in line:
                try:
                    stats['animations'] = int(line.split()[-1])
                except:
                    pass
        
        return stats
        
    except Exception as e:
        print(f"Error: {e}")
        return None
    finally:
        # Clean up temp file
        if os.path.exists(temp_glb):
            os.remove(temp_glb)
            print("Cleaned up temporary GLB file")


def format_size(size_bytes):
    """Format file size in human-readable format."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


def main():
    if len(sys.argv) < 2:
        print("Usage: python fbx_stats.py <fbx_file_path>")
        print("Example: python fbx_stats.py assets/Samba Dancing.fbx")
        print()
        print("Note: This temporarily converts FBX to GLB to extract stats.")
        sys.exit(1)
    
    file_path = sys.argv[1]
    
    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    
    print("=" * 60)
    print("FBX File Statistics")
    print("=" * 60)
    print(f"File: {file_path}")
    print()
    
    stats = get_fbx_stats_via_conversion(file_path)
    
    if stats is None:
        print("Error: Could not analyze FBX file")
        sys.exit(1)
    
    print()
    print("Statistics:")
    print("-" * 60)
    print(f"FBX file size: {format_size(stats['file_size'])} ({stats['file_size']:,} bytes)")
    print()
    print("Geometry (from converted GLB):")
    if 'triangles' in stats:
        print(f"  Triangles: {stats['triangles']:,}")
        print(f"  Estimated vertices: {stats['triangles'] * 3:,}")
    if 'draw_calls' in stats:
        print(f"  Draw calls: {stats['draw_calls']}")
    if 'meshes' in stats:
        print(f"  Meshes: {stats['meshes']}")
    if 'nodes' in stats:
        print(f"  Nodes: {stats['nodes']}")
    if 'materials' in stats:
        print(f"  Materials: {stats['materials']}")
    if 'textures' in stats:
        print(f"  Textures: {stats['textures']}")
    if 'animations' in stats:
        print(f"  Animations: {stats['animations']}")
    if 'buffer_size' in stats:
        print(f"  Buffer size (GLB): {format_size(stats['buffer_size'])} ({stats['buffer_size']:,} bytes)")
    print()
    print("=" * 60)
    print()
    print("Note: FBX is a proprietary format. Stats are extracted by")
    print("temporarily converting to GLB. Triangle/vertex counts should")
    print("match the converted GLB file.")


if __name__ == '__main__':
    main()

