#!/usr/bin/env python3
"""Check BLAST+ executable path"""

import sys
from pathlib import Path

def check_blast_path(blastn_path: str) -> bool:
    """Check if BLAST+ blastn executable exists and is accessible"""
    blast_path = Path(blastn_path)

    if not blast_path.exists():
        print(f"ERROR: BLAST+ blastn executable not found at: {blastn_path}", file=sys.stderr)
        print(f"Please provide a valid path to blastn.exe", file=sys.stderr)
        return False

    if not blast_path.is_file():
        print(f"ERROR: BLAST+ blastn path exists but is not a file: {blastn_path}", file=sys.stderr)
        return False

    if not blast_path.suffix.lower() == '.exe':
        print(f"WARNING: blastn path does not end with .exe: {blastn_path}", file=sys.stderr)

    try:
        # Try to execute the file to check if it's executable
        import subprocess
        result = subprocess.run(
            [str(blast_path), '-version'],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode != 0:
            print(f"WARNING: blastn executable exists but may not be properly configured: {blastn_path}", file=sys.stderr)
            print(f"blastn version output: {result.stderr.strip()}", file=sys.stderr)
    except Exception as e:
        print(f"WARNING: Could not verify blastn executable: {e}", file=sys.stderr)

    print(f"BLAST+ blastn path verified: {blastn_path}")
    return True

if __name__ == "__main__":
    blastn_path = sys.argv[1] if len(sys.argv) > 1 else None

    if not blastn_path:
        print("ERROR: BLAST+ blastn path not provided", file=sys.stderr)
        sys.exit(1)

    valid = check_blast_path(blastn_path)
    sys.exit(0 if valid else 1)
