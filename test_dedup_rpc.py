"""
Test script for deduplication via RPC server
Tests both Step 1 (Raw File) and Step 2 (Optimized GLB) deduplication
"""
import sys
import os
import time

# Add path for RPC client
sys.path.append(os.path.join(os.path.dirname(__file__), 'server', 'examples', 'python'))

try:
    from rpc_client import convert_file_and_save
except ImportError:
    print("Error: Could not import rpc_client. Make sure the RPC server is set up.")
    print("You may need to generate gRPC code first:")
    print("  python -m grpc_tools.protoc -Iserver/rpc/protos --python_out=server/examples/python --grpc_python_out=server/examples/python server/rpc/protos/converter.proto")
    sys.exit(1)


def test_step1_deduplication():
    """Test Step 1: Raw File Hashing (Dedup Step 1)"""
    print("=" * 70)
    print("Testing Step 1: Raw File Hashing (Dedup Step 1)")
    print("=" * 70)
    
    test_file = "assets/Dragon 2.5_stl.stl"
    if not os.path.exists(test_file):
        print(f"Error: Test file not found: {test_file}")
        return
    
    # First upload - should process normally
    print("\n[Test 1] First Upload (Should Process)")
    print(f"  File: {test_file}")
    print("  Expected: Full processing, hash stored")
    
    start_time = time.time()
    result1 = convert_file_and_save(
        "127.0.0.1:8999",
        'stl',
        test_file,
        'test_dedup_1.glb.zip',
        is_bin=True,
        need_draco=True,
        no_zip=False
    )
    time1 = time.time() - start_time
    
    if result1:
        print(f"  [OK] Conversion successful")
        print(f"  Time: {time1*1000:.1f}ms")
    else:
        print(f"  [FAIL] Conversion failed")
        return
    
    # Second upload - should use deduplication
    print("\n[Test 2] Second Upload - Same File (Should Use Deduplication)")
    print(f"  File: {test_file} (same file)")
    print("  Expected: Instant response, existing GLB reused")
    
    start_time = time.time()
    result2 = convert_file_and_save(
        "127.0.0.1:8999",
        'stl',
        test_file,  # Same file
        'test_dedup_2.glb.zip',
        is_bin=True,
        need_draco=True,
        no_zip=False
    )
    time2 = time.time() - start_time
    
    if result2:
        print(f"  [OK] Conversion successful")
        print(f"  Time: {time2*1000:.1f}ms")
        
        if time2 < time1 * 0.5:  # Should be much faster
            speedup = time1 / time2
            time_saved = (time1 - time2) * 1000
            print(f"  [OK] Deduplication working! {speedup:.1f}x faster")
            print(f"  Time saved: {time_saved:.1f}ms ({((time1-time2)/time1*100):.1f}%)")
        else:
            print(f"  [WARNING] May not be using deduplication (time similar)")
    else:
        print(f"  [FAIL] Conversion failed")
    
    print("\n" + "=" * 70)


def test_step2_deduplication():
    """Test Step 2: Optimized GLB Hashing (Dedup Step 2)"""
    print("\n" + "=" * 70)
    print("Testing Step 2: Optimized GLB Hashing (Dedup Step 2)")
    print("=" * 70)
    print("\nNote: Step 2 deduplication requires:")
    print("  1. First upload of STL file (creates optimized GLB)")
    print("  2. Second upload of FBX file (same model, different format)")
    print("  3. If optimized GLBs are identical, Step 2 should reuse it")
    print("\nThis test requires both STL and FBX versions of the same model.")
    print("=" * 70)


def test_hash_storage():
    """Test hash storage directly"""
    print("\n" + "=" * 70)
    print("Testing Hash Storage")
    print("=" * 70)
    
    try:
        from server.service.hash_storage import HashStorage
        from server.service.hash_utils import get_file_hash
        
        storage = HashStorage()
        
        test_file = "assets/Dragon 2.5_stl.stl"
        if os.path.exists(test_file):
            print(f"\n[Test] Checking hash for: {test_file}")
            
            file_hash = get_file_hash(test_file)
            print(f"  Hash: {file_hash[:32]}...")
            
            existing = storage.check_raw_file_hash(file_hash)
            if existing:
                print(f"  [OK] Found existing record:")
                print(f"    GLB Path: {existing.get('glb_path', 'N/A')}")
                print(f"    Format: {existing.get('file_format', 'N/A')}")
                print(f"    Size: {existing.get('file_size', 'N/A')} bytes")
            else:
                print(f"  [INFO] No existing record found (first upload)")
        else:
            print(f"  [SKIP] Test file not found: {test_file}")
            
    except Exception as e:
        print(f"  [ERROR] {e}")


def main():
    """Run all deduplication tests"""
    print("\n" + "=" * 70)
    print("Deduplication System Test via RPC Server")
    print("=" * 70)
    print("\nPrerequisites:")
    print("  1. RPC server must be running (python server/rpc_server.py)")
    print("  2. Server should be accessible at 127.0.0.1:8999")
    print("  3. Test files should exist in assets/ directory")
    print("\n" + "=" * 70)
    
    # Check if server is running
    import socket
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('127.0.0.1', 8999))
        sock.close()
        if result != 0:
            print("\n[ERROR] RPC server is not running!")
            print("Please start the server first:")
            print("  python server/rpc_server.py")
            return
    except Exception as e:
        print(f"\n[ERROR] Could not check server status: {e}")
        return
    
    print("\n[OK] RPC server is running")
    
    # Run tests
    test_step1_deduplication()
    test_hash_storage()
    test_step2_deduplication()
    
    print("\n" + "=" * 70)
    print("Test Complete!")
    print("=" * 70)
    print("\nNext steps:")
    print("  1. Check server logs for 'Deduplication Step 1' or 'Deduplication Step 2' messages")
    print("  2. Check hash_storage/ directory for hash database files")
    print("  3. Review DEDUPLICATION_TABLE in SEPARATE_SHEETS_STRUCTURE.md for data recording")


if __name__ == "__main__":
    main()

