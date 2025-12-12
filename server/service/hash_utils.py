"""
File Hashing Utilities for Deduplication
Provides SHA-256 hash generation for files
"""
import hashlib
import os


def get_file_hash(file_path):
    """
    Generate SHA-256 hash of a file.
    
    Args:
        file_path (str): Path to the file
        
    Returns:
        str: SHA-256 hash in hexadecimal format
        
    Raises:
        FileNotFoundError: If file doesn't exist
        IOError: If file can't be read
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    if not os.path.isfile(file_path):
        raise ValueError(f"Path is not a file: {file_path}")
    
    sha256_hash = hashlib.sha256()
    
    try:
        with open(file_path, "rb") as f:
            # Read file in chunks to handle large files efficiently
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
    except IOError as e:
        raise IOError(f"Error reading file {file_path}: {e}")
    
    return sha256_hash.hexdigest()


def get_file_hash_from_bytes(file_bytes):
    """
    Generate SHA-256 hash from file bytes (for in-memory files).
    
    Args:
        file_bytes (bytes): File content as bytes
        
    Returns:
        str: SHA-256 hash in hexadecimal format
    """
    sha256_hash = hashlib.sha256()
    sha256_hash.update(file_bytes)
    return sha256_hash.hexdigest()

