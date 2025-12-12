"""
Test script for deduplication functionality
Tests both raw file hashing and optimized GLB hashing
"""
import os
import sys
from server.service.hash_utils import get_file_hash
from server.service.hash_storage import HashStorage

def test_file_hashing():
    """Test file hashing functionality."""
    print("=" * 60)
    print("Testing File Hashing (Dedup Step 1 & Step 2)")
    print("=" * 60)
    
    # Test files
    test_files = [
        "assets/Dragon 2.5_stl.stl",
        "dragonstl.glb",
        "dragonstl-draco.glb"
    ]
    
    for file_path in test_files:
        if os.path.exists(file_path):
            try:
                file_hash = get_file_hash(file_path)
                file_size = os.path.getsize(file_path)
                print(f"\nFile: {file_path}")
                print(f"  Size: {file_size:,} bytes ({file_size / 1024 / 1024:.2f} MB)")
                print(f"  SHA-256: {file_hash}")
                print(f"  Hash (first 16 chars): {file_hash[:16]}...")
            except Exception as e:
                print(f"\nError hashing {file_path}: {e}")
        else:
            print(f"\nFile not found: {file_path}")


def test_hash_storage():
    """Test hash storage functionality."""
    print("\n" + "=" * 60)
    print("Testing Hash Storage")
    print("=" * 60)
    
    storage = HashStorage()
    
    # Test raw file hash
    test_file = "assets/Dragon 2.5_stl.stl"
    if os.path.exists(test_file):
        raw_hash = get_file_hash(test_file)
        print(f"\nRaw File Hash: {raw_hash[:16]}...")
        
        # Check if exists
        existing = storage.check_raw_file_hash(raw_hash)
        if existing:
            print(f"  [OK] Found existing record: {existing}")
        else:
            print(f"  [NEW] No existing record found")
            # Store it
            storage.store_raw_file_hash(
                raw_hash,
                "dragonstl.glb",
                file_format="stl",
                file_size=os.path.getsize(test_file)
            )
            print(f"  [OK] Stored new hash")
    
    # Test optimized GLB hash
    test_glb = "dragonstl-draco.glb"
    if os.path.exists(test_glb):
        glb_hash = get_file_hash(test_glb)
        print(f"\nOptimized GLB Hash: {glb_hash[:16]}...")
        
        # Check if exists
        existing = storage.check_optimized_glb_hash(glb_hash)
        if existing:
            print(f"  [OK] Found existing record: {existing}")
        else:
            print(f"  [NEW] No existing record found")
            # Store it
            storage.store_optimized_glb_hash(
                glb_hash,
                test_glb,
                file_size=os.path.getsize(test_glb)
            )
            print(f"  [OK] Stored new hash")


def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("Deduplication System Test")
    print("=" * 60)
    
    # Test 1: File hashing
    test_file_hashing()
    
    # Test 2: Hash storage
    test_hash_storage()
    
    print("\n" + "=" * 60)
    print("Test Complete!")
    print("=" * 60)
    print("\nHash storage files created in: hash_storage/")
    print("  - raw_file_hashes.json")
    print("  - optimized_glb_hashes.json")


if __name__ == "__main__":
    main()

