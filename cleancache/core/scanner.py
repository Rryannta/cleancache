import os

def calculate_size(path: str) -> int:
    """Hitung total ukuran file di dalam folder."""
    total_size = 0
    for root, dirs, files in os.walk(path):
        for f in files:
            fp = os.path.join(root, f)
            if os.path.exists(fp):
                total_size += os.path.getsize(fp)
    return total_size
