"""
Setup verification script for 3D Model Convert to GLTF project.
Run this script to verify that all dependencies are properly installed.
"""

import sys
import subprocess
import os
import shutil


def check_command(cmd, version_flag='--version'):
    """Check if a command exists and is accessible."""
    try:
        result = subprocess.run(
            [cmd, version_flag],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            return True, result.stdout.strip()
        else:
            return False, f"Command returned error: {result.stderr.strip()}"
    except FileNotFoundError:
        return False, "Command not found in PATH"
    except Exception as e:
        return False, f"Error: {str(e)}"


def check_python_package(package_name):
    """Check if a Python package is installed."""
    try:
        __import__(package_name)
        return True, "Installed"
    except ImportError:
        return False, "Not installed"


def check_file_exists(filepath):
    """Check if a file exists."""
    if os.path.exists(filepath):
        return True, "Found"
    return False, "Not found"


def main():
    print("=" * 60)
    print("3D Model Convert to GLTF - Setup Verification")
    print("=" * 60)
    print()

    all_checks_passed = True

    # Check Python version
    print("1. Checking Python...")
    python_version = sys.version
    print(f"   Python version: {python_version.split()[0]}")
    print()

    # Check conda environment
    print("2. Checking conda environment...")
    conda_env = os.environ.get('CONDA_DEFAULT_ENV', 'Not in conda environment')
    if '3d-model-convert-to-gltf-pythonocc' in conda_env or 'pythonocc' in conda_env.lower():
        print(f"   ✓ Conda environment: {conda_env}")
    else:
        print(f"   ✗ Conda environment: {conda_env}")
        print("   ⚠ Warning: You should be in the '3d-model-convert-to-gltf-pythonocc' environment")
        print("   Run: conda activate 3d-model-convert-to-gltf-pythonocc")
        all_checks_passed = False
    print()

    # Check Python packages
    print("3. Checking Python packages...")
    required_packages = ['OCC', 'grpcio', 'protobuf']
    for package in required_packages:
        installed, message = check_python_package(package)
        if installed:
            print(f"   ✓ {package}: {message}")
        else:
            print(f"   ✗ {package}: {message}")
            all_checks_passed = False
    print()

    # Check Node.js
    print("4. Checking Node.js...")
    node_ok, node_msg = check_command('node')
    if node_ok:
        print(f"   ✓ Node.js: {node_msg}")
        # Check if it's a reasonable version (8+)
        try:
            version_num = int(node_msg.split('.')[0].replace('v', ''))
            if version_num >= 8:
                print(f"   ✓ Node.js version {node_msg} should work fine")
            else:
                print(f"   ⚠ Warning: Node.js version {node_msg} may be too old")
                print("   Consider upgrading to Node.js 12+ (though newer versions work too)")
        except:
            print(f"   ✓ Node.js installed: {node_msg}")
    else:
        print(f"   ✗ Node.js: {node_msg}")
        all_checks_passed = False
    print()

    # Check npm packages
    print("5. Checking npm packages...")
    npm_packages = ['gltf-pipeline', 'obj2gltf']
    for package in npm_packages:
        ok, msg = check_command(package)
        if ok:
            print(f"   ✓ {package}: {msg}")
        else:
            print(f"   ✗ {package}: {msg}")
            print(f"   Run: npm install -g {package}")
            all_checks_passed = False
    print()

    # Check fbx2gltf
    print("6. Checking fbx2gltf...")
    fbx_ok, fbx_msg = check_command('fbx2gltf', '--help')
    if fbx_ok:
        print(f"   ✓ fbx2gltf: Available")
    else:
        print(f"   ✗ fbx2gltf: {fbx_msg}")
        print("   Make sure FBX2glTF is downloaded and placed in environment/ directory")
        print("   And that environment/ is in your PATH")
        all_checks_passed = False
    print()

    # Check environment directory
    print("7. Checking environment directory...")
    env_dir = os.path.join(os.path.dirname(__file__), 'environment')
    if os.path.exists(env_dir):
        print(f"   ✓ environment/ directory exists")
        # Check for fbx2gltf in environment directory
        fbx_paths = [
            os.path.join(env_dir, 'fbx2gltf.exe'),
            os.path.join(env_dir, 'fbx2gltf'),
            os.path.join(env_dir, 'FBX2glTF.exe'),
            os.path.join(env_dir, 'FBX2glTF'),
        ]
        found = False
        for path in fbx_paths:
            if os.path.exists(path):
                print(f"   ✓ Found: {os.path.basename(path)}")
                found = True
                break
        if not found:
            print("   ⚠ Warning: fbx2gltf executable not found in environment/ directory")
            print("   Download from: https://github.com/facebookincubator/FBX2glTF/releases")
            print("   Rename to fbx2gltf.exe and place in environment/ directory")
    else:
        print(f"   ✗ environment/ directory not found")
        all_checks_passed = False
    print()

    # Summary
    print("=" * 60)
    if all_checks_passed:
        print("✓ All checks passed! Your setup looks good.")
        print()
        print("You can now test the conversion with:")
        print("  python server/convert.py stl assets/test.stl output.glb")
    else:
        print("✗ Some checks failed. Please review the errors above.")
        print("  Refer to SETUP_GUIDE.md for detailed setup instructions.")
    print("=" * 60)


if __name__ == '__main__':
    main()

