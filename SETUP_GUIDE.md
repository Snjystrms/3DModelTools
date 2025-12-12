# Local Development Setup Guide for Windows

This guide will help you set up the 3D Model Convert to GLTF project on Windows without Docker.

## Prerequisites

- Anaconda or Miniconda installed
- Git (for cloning/downloading FBX2glTF)
- Administrator access (for some installations)

## Step 1: Create Conda Environment

Open PowerShell or Command Prompt and run:

```powershell
conda create -n 3d-model-convert-to-gltf-pythonocc -c dlr-sc -c pythonocc pythonocc-core=7.4.0rc1
```

Activate the environment:

```powershell
conda activate 3d-model-convert-to-gltf-pythonocc
```

## Step 2: Install Python Dependencies

With the conda environment activated, navigate to the project directory and install requirements:

```powershell
cd C:\Users\Admin\Desktop\glbconverter\3d-model-convert-to-gltf
pip install -r server/requirements.txt
```

## Step 3: Install Node.js and npm Packages

**Note:** The original README mentioned Node.js 12.0.0 specifically, but modern versions of `gltf-pipeline` and `obj2gltf` work with newer Node.js versions (tested with v24.11.1). If you already have Node.js installed, you can skip to Step 3.3.

### 3.1 Check Your Node.js Version

```powershell
node --version
```

If you have Node.js 8 or higher, you can proceed to install the npm packages. If not, or if you need a specific version:

### 3.2 Install Node.js (Optional - if not installed)

**Option A: Install via nvm-windows (for version management)**

1. Download nvm-windows from: https://github.com/coreybutler/nvm-windows/releases
2. Download the latest `nvm-setup.exe` file
3. Run the installer and follow the installation wizard
4. **Restart your terminal/PowerShell** after installation
5. Install and use a Node.js version:
   ```powershell
   nvm install 12.0.0  # or any version 12+
   nvm use 12.0.0
   ```

**Option B: Install directly from nodejs.org**

Download and install from: https://nodejs.org/

### 3.3 Install Global npm Packages

```powershell
npm install -g gltf-pipeline obj2gltf
```

Verify the installation:

```powershell
gltf-pipeline --version
obj2gltf --version
```

## Step 4: Set Up FBX2glTF

### 4.1 Download FBX2glTF

1. Go to: https://github.com/facebookincubator/FBX2glTF/releases
2. Download the Windows executable (usually named something like `FBX2glTF-windows-x64.exe`)
3. Create the `environment` directory if it doesn't exist:

```powershell
mkdir environment
```

### 4.2 Rename and Place the Executable

1. Rename the downloaded file to `fbx2gltf.exe` (or just `fbx2gltf` if it doesn't have an extension)
2. Place it in the `environment` directory:

```powershell
# Move the downloaded file to environment/fbx2gltf.exe
# Example (adjust path to where you downloaded it):
move C:\Users\Admin\Downloads\FBX2glTF-windows-x64.exe environment\fbx2gltf.exe
```

### 4.3 Add to PATH (Required)

You need to add the `environment` directory to your system PATH so the `fbx2gltf` command can be found:

**Option A: Using PowerShell (Temporary - for current session only)**
```powershell
$env:Path += ";C:\Users\Admin\Desktop\glbconverter\3d-model-convert-to-gltf\environment"
```

**Option B: Using System Environment Variables (Permanent)**
1. Press `Win + X` and select "System"
2. Click "Advanced system settings"
3. Click "Environment Variables"
4. Under "System variables" (or "User variables"), find and select "Path", then click "Edit"
5. Click "New" and add: `C:\Users\Admin\Desktop\glbconverter\3d-model-convert-to-gltf\environment`
6. Click "OK" on all dialogs
7. **Restart your terminal** for changes to take effect

Verify it works:

```powershell
fbx2gltf --help
# Should show help information
```

## Step 5: Verify Setup

Run the verification script:

```powershell
python verify_setup.py
```

Or manually verify:

```powershell
# Check Python environment
conda activate 3d-model-convert-to-gltf-pythonocc
python --version

# Check Node.js
node --version
# Should be v12.0.0

# Check npm packages
gltf-pipeline --version
obj2gltf --version

# Check fbx2gltf
fbx2gltf --help
```

## Step 6: Test the Conversion

With the conda environment activated, try converting a test file:

```powershell
conda activate 3d-model-convert-to-gltf-pythonocc
cd C:\Users\Admin\Desktop\glbconverter\3d-model-convert-to-gltf
python server/convert.py stl assets/test.stl output.glb
```

If successful, you should see `output.glb` created in the project root.

## Troubleshooting

### Node.js version issues
- Node.js 12.0.0 was originally required, but newer versions (8+) work fine
- If you encounter issues with gltf-pipeline, try using Node.js 12.0.0 via nvm
- If you have multiple Node versions, use `nvm use <version>` to switch before running conversions

### fbx2gltf not found
- Ensure the executable is named `fbx2gltf.exe` (or `fbx2gltf`)
- Check that the `environment` directory is in your PATH
- Try using the full path: `C:\Users\Admin\Desktop\glbconverter\3d-model-convert-to-gltf\environment\fbx2gltf.exe`

### Python/conda issues
- Make sure the conda environment is activated before running Python scripts
- If pythonocc-core installation fails, try updating conda first: `conda update conda`

### Permission errors
- Run PowerShell as Administrator if you encounter permission issues
- For npm global installs, you might need Administrator privileges

## Next Steps

Once setup is complete, you can:
- Run conversions using: `python server/convert.py [type] [input] [output]`
- Explore the codebase in the `server/` directory
- Make modifications and test them locally
- Submit PRs after your changes

