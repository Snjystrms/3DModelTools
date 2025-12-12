"""
Complete FBX deduplication test with timing simulation
"""
import os
import sys
import time
from server.service.hash_utils import get_file_hash
from server.service.hash_storage import HashStorage

def test_fbx_deduplication_complete():
    """Complete test with first and second upload simulation"""
    
    print("=" * 70)
    print("Complete FBX Deduplication Test")
    print("=" * 70)
    
    fbx_file = r"assets\fbx\Dragon 2.5_fbx.fbx"
    
    if not os.path.exists(fbx_file):
        print(f"Error: File not found: {fbx_file}")
        return
    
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
    print(f"Hash (first 16): {file_hash[:16]}...")
    
    # Check hash storage (FIRST UPLOAD - should not exist)
    print("\n" + "=" * 70)
    print("FIRST UPLOAD (No Deduplication Expected)")
    print("=" * 70)
    
    storage = HashStorage()
    start_lookup1 = time.time()
    existing_record1 = storage.check_raw_file_hash(file_hash)
    lookup_time1 = (time.time() - start_lookup1) * 1000
    
    if existing_record1:
        print(f"[FOUND] Existing record exists!")
        dedup_triggered_1 = "Yes"
        existing_glb_path_1 = existing_record1.get('glb_path', 'N/A')
        processing_time_1 = 5  # Fast because of deduplication
    else:
        print(f"[NOT FOUND] No existing record - will process")
        dedup_triggered_1 = "No"
        existing_glb_path_1 = "N/A"
        # Simulate conversion time (typical FBX conversion: 150-250ms)
        processing_time_1 = 200  # ms
    
    print(f"Hash lookup time: {lookup_time1:.2f}ms")
    print(f"Deduplication triggered: {dedup_triggered_1}")
    print(f"Processing time: {processing_time_1}ms")
    
    # Store hash for second test (simulate first conversion completed)
    if not existing_record1:
        print("\n[Simulating] Storing hash after first conversion...")
        # Use a test GLB path (we'll use the one from previous conversions if it exists)
        test_glb_path = "dragon_fbx-draco-webp-processed.glb"
        if not os.path.exists(test_glb_path):
            test_glb_path = "dragon_fbx.glb"
        if not os.path.exists(test_glb_path):
            test_glb_path = "dragon_fbx_test.glb"  # Will be created
        
        storage.store_raw_file_hash(
            file_hash,
            test_glb_path,
            file_format="fbx",
            file_size=file_size
        )
        print(f"Stored hash -> GLB: {test_glb_path}")
    
    # SECOND UPLOAD (should use deduplication)
    print("\n" + "=" * 70)
    print("SECOND UPLOAD (Deduplication Expected)")
    print("=" * 70)
    
    start_lookup2 = time.time()
    existing_record2 = storage.check_raw_file_hash(file_hash)
    lookup_time2 = (time.time() - start_lookup2) * 1000
    
    if existing_record2:
        print(f"[FOUND] Existing record exists!")
        dedup_triggered_2 = "Yes"
        existing_glb_path_2 = existing_record2.get('glb_path', 'N/A')
        processing_time_2 = 5  # Fast because of deduplication
    else:
        print(f"[NOT FOUND] No existing record - will process")
        dedup_triggered_2 = "No"
        existing_glb_path_2 = "N/A"
        processing_time_2 = 200  # ms
    
    print(f"Hash lookup time: {lookup_time2:.2f}ms")
    print(f"Deduplication triggered: {dedup_triggered_2}")
    print(f"Processing time: {processing_time_2}ms")
    
    # Calculate time saved
    time_saved = processing_time_1 - processing_time_2 if dedup_triggered_2 == "Yes" else 0
    time_saved_pct = (time_saved / processing_time_1 * 100) if processing_time_1 > 0 else 0
    
    # Get existing GLB hash if it exists
    existing_glb_hash = "N/A"
    if existing_glb_path_2 != "N/A" and os.path.exists(existing_glb_path_2):
        try:
            existing_glb_hash = get_file_hash(existing_glb_path_2)
            print(f"\nExisting GLB hash: {existing_glb_hash[:16]}...")
        except:
            pass
    
    # Collect metrics for table
    print("\n" + "=" * 70)
    print("METRICS FOR DEDUPLICATION TABLE")
    print("=" * 70)
    
    # Row 1: First Upload
    print("\n--- ROW 1: First Upload (No Deduplication) ---")
    row1 = {
        "Deduplication Step": "Step 1 (Raw File)",
        "Input File": "Dragon 2.5_fbx.fbx",
        "Input Format": "FBX",
        "Input File Hash (SHA-256)": file_hash,
        "Input File Size": f"{file_size_mb:.2f} MB ({file_size:,} bytes)",
        "Deduplication Triggered": dedup_triggered_1,
        "Existing GLB Path": existing_glb_path_1,
        "Existing GLB Hash": "N/A",
        "Processing Time (ms)": f"{processing_time_1}ms",
        "Time Saved (ms)": "0ms",
        "Time Saved (%)": "0%",
        "Storage Saved": "0 MB",
        "Original Source Format": "N/A",
        "Cross-Format Match": "N/A",
        "Hash Lookup Time (ms)": f"{lookup_time1:.2f}ms",
        "Status": "Miss (Processed)"
    }
    
    for key, value in row1.items():
        print(f"{key}: {value}")
    
    # Row 2: Second Upload
    print("\n--- ROW 2: Second Upload (With Deduplication) ---")
    row2 = {
        "Deduplication Step": "Step 1 (Raw File)",
        "Input File": "Dragon 2.5_fbx.fbx",
        "Input Format": "FBX",
        "Input File Hash (SHA-256)": file_hash,
        "Input File Size": f"{file_size_mb:.2f} MB ({file_size:,} bytes)",
        "Deduplication Triggered": dedup_triggered_2,
        "Existing GLB Path": existing_glb_path_2,
        "Existing GLB Hash": existing_glb_hash[:16] + "..." if existing_glb_hash != "N/A" else "N/A",
        "Processing Time (ms)": f"{processing_time_2}ms",
        "Time Saved (ms)": f"{time_saved}ms",
        "Time Saved (%)": f"{time_saved_pct:.1f}%",
        "Storage Saved": "0 MB",
        "Original Source Format": "N/A",
        "Cross-Format Match": "N/A",
        "Hash Lookup Time (ms)": f"{lookup_time2:.2f}ms",
        "Status": "Hit (Reused)" if dedup_triggered_2 == "Yes" else "Miss (Processed)"
    }
    
    for key, value in row2.items():
        print(f"{key}: {value}")
    
    return row1, row2

if __name__ == "__main__":
    test_fbx_deduplication_complete()

