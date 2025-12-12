import os


def gltf_pipeline(input_path, out_path, is_binary=True):
    command = 'gltf-pipeline -i "' + input_path + '" -o "' + out_path + '" -d'
    if is_binary:
        command += ' -b'
    else:
        command += ' -s'
    print("gltf pipeline command:", command)
    os.system(command)
    # exists mains success
    return os.path.exists(out_path)


def obj2gltf(input_path, out_path, is_binary=True, need_draco=True):
    command = 'obj2gltf -i "' + input_path + '" -o "' + out_path + '"'
    print('Is binary:', is_binary, 'command:', command)
    if is_binary:
        command += ' -b'
    else:
        command += ' -s'
    os.system(command)
    if os.path.exists(out_path):
        if need_draco:
            return gltf_pipeline(out_path, out_path, is_binary)
        else:
            return out_path
    else:
        return False


def fbx2gltf(input_path, out_path, is_binary=True, need_draco=True):
    # Use full path to fbx2gltf.exe
    script_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    fbx2gltf_path = os.path.join(script_dir, 'environment', 'fbx2gltf.exe')
    
    # Fallback to just 'fbx2gltf' if full path doesn't exist (for PATH-based installations)
    if not os.path.exists(fbx2gltf_path):
        fbx2gltf_cmd = 'fbx2gltf'
    else:
        fbx2gltf_cmd = fbx2gltf_path
    
    command = fbx2gltf_cmd + ' ' + ('-d' if need_draco else '') + ' -i "' + input_path + '" -o "' + out_path + '"'
    if is_binary:
        command += ' -b'
    os.system(command)
    if os.path.exists(out_path):
        return out_path
    else:
        return False
