#!/usr/bin/env python3
"""Validate primer IDs in FASTA file - must be forward/reverse or forward/reverse/probe"""

import sys
import re
from pathlib import Path
from typing import Set, Tuple

def read_fasta_ids(file_path: Path) -> Tuple[Set[str], Set[str]]:
    """Read FASTA file and extract sequence IDs"""
    valid_ids = set()
    invalid_ids = set()

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            current_id = None
            for line in f:
                line = line.strip()
                if line.startswith('>'):
                    if current_id:
                        if current_id.lower() in ['forward', 'reverse', 'probe']:
                            valid_ids.add(current_id.lower())
                        else:
                            invalid_ids.add(current_id.lower())
                    current_id = line[1:].split()[0] if line[1:].split() else None
            if current_id:
                if current_id.lower() in ['forward', 'reverse', 'probe']:
                    valid_ids.add(current_id.lower())
                else:
                    invalid_ids.add(current_id.lower())
    except Exception as e:
        print(f"ERROR: Failed to read FASTA file: {e}", file=sys.stderr)
        sys.exit(1)

    return valid_ids, invalid_ids

def check_primer_ids(primers_path: Path) -> bool:
    """Check if primer IDs follow standard naming convention"""
    valid_ids, invalid_ids = read_fasta_ids(primers_path)

    print(f"Valid IDs found: {sorted(valid_ids)}")
    print(f"Invalid IDs found: {sorted(invalid_ids)}")

    if not valid_ids:
        print("ERROR: No valid primer IDs found (must be 'forward' and/or 'reverse' and/or 'probe')", file=sys.stderr)
        return False

    if invalid_ids:
        print("WARNING: Non-standard primer IDs found:", file=sys.stderr)
        for id in invalid_ids:
            print(f"  - {id}", file=sys.stderr)
        print("Please rename these to standard format before execution.", file=sys.stderr)
        return False

    return True

if __name__ == "__main__":
    genomes_path = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    primers_path = Path(sys.argv[2]) if len(sys.argv) > 2 else None

    if not primers_path or not primers_path.exists():
        print("ERROR: Primers file path not provided or does not exist", file=sys.stderr)
        sys.exit(1)

    valid = check_primer_ids(primers_path)
    sys.exit(0 if valid else 1)
