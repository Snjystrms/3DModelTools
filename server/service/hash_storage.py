"""
Hash Storage for Deduplication
Simple file-based storage for hash lookups (can be upgraded to database later)
"""
import json
import os
import time


class HashStorage:
    """Simple file-based hash storage for deduplication."""
    
    def __init__(self, storage_dir="hash_storage"):
        """
        Initialize hash storage.
        
        Args:
            storage_dir (str): Directory to store hash database files
        """
        self.storage_dir = storage_dir
        self.raw_hashes_file = os.path.join(storage_dir, "raw_file_hashes.json")
        self.optimized_hashes_file = os.path.join(storage_dir, "optimized_glb_hashes.json")
        
        # Create storage directory if it doesn't exist
        os.makedirs(storage_dir, exist_ok=True)
        
        # Initialize hash databases
        self.raw_hashes = self._load_hashes(self.raw_hashes_file)
        self.optimized_hashes = self._load_hashes(self.optimized_hashes_file)
    
    def _load_hashes(self, file_path):
        """Load hash database from file."""
        if os.path.exists(file_path):
            try:
                with open(file_path, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return {}
        return {}
    
    def _save_hashes(self, file_path, hashes_dict):
        """Save hash database to file."""
        try:
            with open(file_path, 'w') as f:
                json.dump(hashes_dict, f, indent=2)
        except IOError as e:
            print(f"Warning: Could not save hash database: {e}")
    
    def check_raw_file_hash(self, file_hash, file_format=None, file_size=None):
        """
        Check if raw file hash exists (Dedup Step 1).
        
        Args:
            file_hash (str): SHA-256 hash of raw file
            file_format (str, optional): File format (STL, OBJ, FBX, etc.)
            file_size (int, optional): File size in bytes
            
        Returns:
            dict or None: Hash record if exists, None otherwise
        """
        if file_hash in self.raw_hashes:
            return self.raw_hashes[file_hash]
        return None
    
    def store_raw_file_hash(self, file_hash, glb_path, file_format=None, file_size=None):
        """
        Store raw file hash (Dedup Step 1).
        
        Args:
            file_hash (str): SHA-256 hash of raw file
            glb_path (str): Path to processed GLB file
            file_format (str, optional): Original file format
            file_size (int, optional): Original file size
        """
        self.raw_hashes[file_hash] = {
            "glb_path": glb_path,
            "file_format": file_format,
            "file_size": file_size,
            "created_at": time.time()
        }
        self._save_hashes(self.raw_hashes_file, self.raw_hashes)
    
    def check_optimized_glb_hash(self, glb_hash):
        """
        Check if optimized GLB hash exists (Dedup Step 2).
        
        Args:
            glb_hash (str): SHA-256 hash of optimized GLB
            
        Returns:
            dict or None: Hash record if exists, None otherwise
        """
        if glb_hash in self.optimized_hashes:
            return self.optimized_hashes[glb_hash]
        return None
    
    def store_optimized_glb_hash(self, glb_hash, glb_path, file_size=None, triangles=None, 
                                  vertices=None, textures=None):
        """
        Store optimized GLB hash (Dedup Step 2).
        
        Args:
            glb_hash (str): SHA-256 hash of optimized GLB
            glb_path (str): Path to optimized GLB file
            file_size (int, optional): GLB file size in bytes
            triangles (int, optional): Triangle count
            vertices (int, optional): Vertex count
            textures (int, optional): Texture count
        """
        self.optimized_hashes[glb_hash] = {
            "glb_path": glb_path,
            "file_size": file_size,
            "triangles": triangles,
            "vertices": vertices,
            "textures": textures,
            "created_at": time.time()
        }
        self._save_hashes(self.optimized_hashes_file, self.optimized_hashes)
    
    def get_existing_glb_path(self, file_hash, is_optimized=False):
        """
        Get existing GLB path from hash.
        
        Args:
            file_hash (str): SHA-256 hash
            is_optimized (bool): True for optimized GLB, False for raw file hash
            
        Returns:
            str or None: Path to existing GLB if found, None otherwise
        """
        if is_optimized:
            record = self.check_optimized_glb_hash(file_hash)
        else:
            record = self.check_raw_file_hash(file_hash)
        
        if record and os.path.exists(record.get("glb_path")):
            return record["glb_path"]
        return None

