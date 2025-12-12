"""
Test deduplication for FBX file and collect metrics for table
"""
import os
import sys
import time
from server.service.hash_utils import get_file_hash
from server.service.hash_storage import HashStorage

# Add path for RPC client if needed
sys.path.append(os.path.join(os.path.dirname(__file__), 'server', 'examples', 'python'))

def test_fbx_deduplication():
    """Test FBX file deduplication and collect all metrics"""
    
    print("=" * 70)
    print("FBX Deduplication Test")
    print("=" * 70)
    
    fbx_file = r"assets\fbx\Dragon 2.5_fbx.fbx"
    
    if not os.path.exists(fbx_file):
        print(f"Error: File not found: {fbx_file}")
        return
    
    # Get file info
    file_size = os.path.getsize(fbx_file)
    file_size_mb = file_size / 1024 / 1024
    
    print(f"\nFile: {fbx_file}")
    print(f"Size: {file_size:,} bytes ({file_size_mb:.2f} MB)")
    
    # Generate hash
    print("\n[Step 1] Generating hash...")
    start_hash = time.time()
    file_hash = get_file_hash(fbx_file)
    hash_time = (time.time() - start_hash) * 1000
    print(f"Hash: {file_hash}")
    print(f"Hash generation time: {hash_time:.2f}ms")
    
    # Check hash storage
    print("\n[Step 2] Checking hash storage...")
    storage = HashStorage()
    start_lookup = time.time()
    existing_record = storage.check_raw_file_hash(file_hash)
    lookup_time = (time.time() - start_lookup) * 1000
    
    if existing_record:
        print(f"[FOUND] Existing record exists!")
        print(f"  GLB Path: {existing_record.get('glb_path', 'N/A')}")
        print(f"  Format: {existing_record.get('file_format', 'N/A')}")
        print(f"  Size: {existing_record.get('file_size', 'N/A')} bytes")
        print(f"  Created: {existing_record.get('created_at', 'N/A')}")
        dedup_triggered = "Yes"
        existing_glb_path = existing_record.get('glb_path', 'N/A')
    else:
        print(f"[NOT FOUND] No existing record - will process")
        dedup_triggered = "No"
        existing_glb_path = "N/A"
    
    print(f"Hash lookup time: {lookup_time:.2f}ms")
    
    # Test conversion (simulate - we'll use convert.py)
    print("\n[Step 3] Testing conversion...")
    print("Note: For full test with RPC server, use:")
    print("  python server/rpc_server.py")
    print("  python test_dedup_rpc.py")
    
    # Collect metrics
    print("\n" + "=" * 70)
    print("Collected Metrics for Deduplication Table")
    print("=" * 70)
    
    metrics = {
        "deduplication_step": "Step 1 (Raw File)",
        "input_file": "Dragon 2.5_fbx.fbx",
        "input_format": "FBX",
        "input_file_hash": file_hash,
        "input_file_size": f"{file_size_mb:.2f} MB ({file_size:,} bytes)",
        "deduplication_triggered": dedup_triggered,
        "existing_glb_path": existing_glb_path,
        "existing_glb_hash": "N/A" if existing_glb_path == "N/A" else "TBD",
        "hash_lookup_time": f"{lookup_time:.2f}ms",
        "status": "Hit (Reused)" if existing_record else "Miss (Processed)"
    }
    
    print("\nMetrics:")
    for key, value in metrics.items():
        print(f"  {key}: {value}")
    
    return metrics

if __name__ == "__main__":
    test_fbx_deduplication()

