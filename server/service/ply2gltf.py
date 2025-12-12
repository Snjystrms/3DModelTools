import os
import struct


def ply_to_gltf(path_to_ply, out_path, is_binary):
    """
    Convert PLY file to GLTF/GLB format.
    Supports both ASCII and binary PLY formats.
    """
    import json
    
    gltf_template = '''
{
  "scenes" : [
    {
      "nodes" : [ 0 ]
    }
  ],

  "nodes" : [
    {
      "mesh" : 0
    }
  ],

  "meshes" : [
    {
      "primitives" : [ {
        "attributes" : {
          "POSITION" : 1
        },
        "indices" : 0
      } ]
    }
  ],

  "buffers" : [
    {
      %s
      "byteLength" : %d
    }
  ],
  "bufferViews" : [
    {
      "buffer" : 0,
      "byteOffset" : 0,
      "byteLength" : %d,
      "target" : 34963
    },
    {
      "buffer" : 0,
      "byteOffset" : %d,
      "byteLength" : %d,
      "target" : 34962
    }
  ],
  "accessors" : [
    {
      "bufferView" : 0,
      "byteOffset" : 0,
      "componentType" : 5125,
      "count" : %d,
      "type" : "SCALAR",
      "max" : [ %d ],
      "min" : [ 0 ]
    },
    {
      "bufferView" : 1,
      "byteOffset" : 0,
      "componentType" : 5126,
      "count" : %d,
      "type" : "VEC3",
      "min" : [%f, %f, %f],
      "max" : [%f, %f, %f]
    }
  ],

  "asset" : {
    "version" : "2.0"
  }
}
'''
    
    # Parse PLY file
    vertices = []
    faces = []
    is_ascii = True
    num_vertices = 0
    num_faces = 0
    
    # Check if binary or ASCII
    with open(path_to_ply, 'rb') as f:
        header = f.read(1024).decode('ascii', errors='ignore')
        if 'format binary' in header.lower():
            is_ascii = False
    
    # Parse PLY file
    if is_ascii:
        vertices, faces = parse_ply_ascii(path_to_ply)
    else:
        vertices, faces = parse_ply_binary(path_to_ply)
    
    if not vertices or not faces:
        raise Exception("Failed to parse PLY file")
    
    num_vertices = len(vertices)
    num_faces = len(faces)
    
    # Calculate bounding box
    minx = min(v[0] for v in vertices)
    maxx = max(v[0] for v in vertices)
    miny = min(v[1] for v in vertices)
    maxy = max(v[1] for v in vertices)
    minz = min(v[2] for v in vertices)
    maxz = max(v[2] for v in vertices)
    
    # Create index buffer (indices for faces)
    indices = []
    vertex_map = {}
    unique_vertices = []
    unique_indices = []
    
    for face in faces:
        if len(face) >= 3:
            # PLY faces can have more than 3 vertices, triangulate if needed
            for i in range(1, len(face) - 1):
                v0_idx = get_or_create_vertex(vertices[face[0]], vertex_map, unique_vertices)
                v1_idx = get_or_create_vertex(vertices[face[i]], vertex_map, unique_vertices)
                v2_idx = get_or_create_vertex(vertices[face[i+1]], vertex_map, unique_vertices)
                unique_indices.extend([v0_idx, v1_idx, v2_idx])
    
    num_indices = len(unique_indices)
    num_unique_vertices = len(unique_vertices)
    
    # Calculate buffer sizes
    index_buffer_size = num_indices * 4  # 32-bit unsigned int
    vertex_buffer_size = num_unique_vertices * 12  # 3 floats × 4 bytes
    total_buffer_size = index_buffer_size + vertex_buffer_size
    
    if not is_binary:
        # GLTF format (separate files)
        out_bin = os.path.join(out_path, "out.bin")
        out_gltf = os.path.join(out_path, "out.gltf")
        
        # Write binary buffer
        with open(out_bin, 'wb') as f:
            # Write indices
            for idx in unique_indices:
                f.write(struct.pack('<I', idx))
            # Write vertices
            for v in unique_vertices:
                f.write(struct.pack('<fff', v[0], v[1], v[2]))
        
        # Generate GLTF JSON
        buffer_uri = '"uri" : "out.bin"'
        gltf_json = gltf_template % (
            buffer_uri,
            total_buffer_size,
            index_buffer_size,
            index_buffer_size,
            vertex_buffer_size,
            num_indices,
            num_indices - 1,
            num_unique_vertices,
            minx, miny, minz,
            maxx, maxy, maxz
        )
        
        with open(out_gltf, 'w') as f:
            f.write(gltf_json)
    else:
        # GLB format (single binary file)
        out_bin = out_path
        
        # Prepare binary data
        binary_data = bytearray()
        # Indices
        for idx in unique_indices:
            binary_data.extend(struct.pack('<I', idx))
        # Vertices
        for v in unique_vertices:
            binary_data.extend(struct.pack('<fff', v[0], v[1], v[2]))
        
        # Generate GLTF JSON
        gltf_json = gltf_template % (
            '',  # No URI for embedded buffer
            total_buffer_size,
            index_buffer_size,
            index_buffer_size,
            vertex_buffer_size,
            num_indices,
            num_indices - 1,
            num_unique_vertices,
            minx, miny, minz,
            maxx, maxy, maxz
        )
        
        # Create GLB file
        json_bytes = gltf_json.encode('utf-8')
        json_padding = (4 - (len(json_bytes) % 4)) % 4
        json_bytes += b' ' * json_padding
        
        binary_padding = (4 - (len(binary_data) % 4)) % 4
        binary_data.extend(b'\x00' * binary_padding)
        
        # GLB header
        glb_magic = b'glTF'
        glb_version = struct.pack('<I', 2)
        glb_length = 12 + 8 + len(json_bytes) + 8 + len(binary_data)
        
        with open(out_bin, 'wb') as f:
            # GLB header
            f.write(glb_magic)
            f.write(glb_version)
            f.write(struct.pack('<I', glb_length))
            
            # JSON chunk
            f.write(struct.pack('<I', len(json_bytes)))
            f.write(b'JSON')
            f.write(json_bytes)
            
            # Binary chunk
            f.write(struct.pack('<I', len(binary_data)))
            f.write(b'BIN\x00')
            f.write(binary_data)
    
    print("Done! Exported to %s" % out_path)


def get_or_create_vertex(vertex, vertex_map, unique_vertices):
    """Get index of vertex, creating if needed."""
    # Round to avoid floating point precision issues
    key = (round(vertex[0], 6), round(vertex[1], 6), round(vertex[2], 6))
    if key not in vertex_map:
        vertex_map[key] = len(unique_vertices)
        unique_vertices.append(vertex)
    return vertex_map[key]


def parse_ply_ascii(file_path):
    """Parse ASCII PLY file."""
    vertices = []
    faces = []
    
    with open(file_path, 'r') as f:
        lines = f.readlines()
    
    i = 0
    num_vertices = 0
    num_faces = 0
    in_header = True
    
    # Parse header
    while i < len(lines) and in_header:
        line = lines[i].strip()
        if line.startswith('element vertex'):
            num_vertices = int(line.split()[2])
        elif line.startswith('element face'):
            num_faces = int(line.split()[2])
        elif line == 'end_header':
            in_header = False
            i += 1
            break
        i += 1
    
    # Parse vertices
    for j in range(num_vertices):
        if i + j < len(lines):
            parts = lines[i + j].strip().split()
            if len(parts) >= 3:
                try:
                    x, y, z = float(parts[0]), float(parts[1]), float(parts[2])
                    vertices.append((x, y, z))
                except ValueError:
                    pass
    
    i += num_vertices
    
    # Parse faces
    for j in range(num_faces):
        if i + j < len(lines):
            parts = lines[i + j].strip().split()
            if len(parts) > 0:
                try:
                    num_face_vertices = int(parts[0])
                    face_vertices = [int(parts[k]) for k in range(1, num_face_vertices + 1)]
                    faces.append(face_vertices)
                except (ValueError, IndexError):
                    pass
    
    return vertices, faces


def parse_ply_binary(file_path):
    """Parse binary PLY file."""
    vertices = []
    faces = []
    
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
        in_vertex_section = False
        
        for line in header.split('\n'):
            if 'element vertex' in line:
                num_vertices = int(line.split()[2])
                in_vertex_section = True
            elif 'element face' in line:
                num_faces = int(line.split()[2])
                in_vertex_section = False
            elif 'property' in line and in_vertex_section:
                parts = line.split()
                if len(parts) >= 3:
                    vertex_properties.append((parts[1], parts[2]))
        
        # Calculate vertex size
        vertex_size = 0
        for prop_type, prop_name in vertex_properties:
            if prop_type in ['float', 'float32']:
                vertex_size += 4
            elif prop_type in ['double', 'float64']:
                vertex_size += 8
            elif prop_type in ['uchar', 'uint8']:
                vertex_size += 1
            elif prop_type in ['short', 'int16']:
                vertex_size += 2
            elif prop_type in ['int', 'int32']:
                vertex_size += 4
        
        # Default to 12 bytes (x, y, z as floats) if no properties found
        if vertex_size == 0:
            vertex_size = 12
        
        # Check if little-endian or big-endian
        is_little_endian = b'format binary_little_endian' in header.lower() or b'format binary' in header.lower()
        
        # Read vertices (read first 12 bytes for x, y, z, skip rest)
        for _ in range(num_vertices):
            if is_little_endian:
                x, y, z = struct.unpack('<fff', f.read(12))
            else:
                x, y, z = struct.unpack('>fff', f.read(12))
            vertices.append((x, y, z))
            # Skip remaining properties
            if vertex_size > 12:
                f.read(vertex_size - 12)
        
        # Read faces
        for _ in range(num_faces):
            if is_little_endian:
                num_face_vertices = struct.unpack('<B', f.read(1))[0]
            else:
                num_face_vertices = struct.unpack('>B', f.read(1))[0]
            
            if num_face_vertices > 0:
                if is_little_endian:
                    face_vertices = struct.unpack('<%dI' % num_face_vertices, f.read(4 * num_face_vertices))
                else:
                    face_vertices = struct.unpack('>%dI' % num_face_vertices, f.read(4 * num_face_vertices))
                faces.append(list(face_vertices))
    
    return vertices, faces

