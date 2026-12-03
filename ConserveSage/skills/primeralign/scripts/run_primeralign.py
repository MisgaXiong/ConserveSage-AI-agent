#!/usr/bin/env python3
"""Execute PrimerAlign.exe with validated parameters"""

import sys
import subprocess
from pathlib import Path

def execute_primeralign(primeralign_exe: str, genomes_path: str, primers_path: str,
                       blastn_path: str, makeblastdb_path: str = None,
                       amplicon_path: str = None, match_score: str = "1.0",
                       mismatch_score: str = "-0.45", gap_score: str = "-2.0",
                       output_prefix: str = None, threads: str = "8") -> bool:
    """Execute PrimerAlign.exe with all parameters"""

    primeralign_path = Path(primeralign_exe)
    genomes_path = Path(genomes_path)
    primers_path = Path(primers_path)

    if not primeralign_path.exists():
        print(f"ERROR: PrimerAlign.exe not found at: {primeralign_exe}", file=sys.stderr)
        return False

    if not genomes_path.exists():
        print(f"ERROR: Genomes file not found at: {genomes_path}", file=sys.stderr)
        return False

    if not primers_path.exists():
        print(f"ERROR: Primers file not found at: {primers_path}", file=sys.stderr)
        return False

    # Build command
    cmd = [
        str(primeralign_path),
        "--genomes", str(genomes_path),
        "--primers", str(primers_path),
        "--blastn_path", blastn_path,
        "--match", match_score,
        "--mismatch", mismatch_score,
        "--gap", gap_score,
        "--threads", threads
    ]

    # Optional parameters
    if makeblastdb_path:
        cmd.extend(["--makeblastdb_path", makeblastdb_path])

    if amplicon_path:
        cmd.extend(["--amplicon", amplicon_path])

    if output_prefix:
        cmd.extend(["--primeralignoutprefix", output_prefix])
    else:
        # Default output prefix
        genomes_dir = genomes_path.parent
        cmd.extend(["--primeralignoutprefix", str(genomes_dir / "primer_align_result" / "alignRes")])

    try:
        # Execute PrimerAlign
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=300
        )

        if result.stdout:
            print(result.stdout)

        if result.stderr:
            print(result.stderr)

        if result.returncode != 0:
            print(f"ERROR: PrimerAlign.exe failed with return code {result.returncode}", file=sys.stderr)
            return False

        print("SUCCESS: PrimerAlign.exe executed successfully")
        return True

    except subprocess.TimeoutExpired:
        print("ERROR: PrimerAlign.exe execution timed out", file=sys.stderr)
        return False
    except Exception as e:
        print(f"ERROR: Failed to execute PrimerAlign.exe: {e}", file=sys.stderr)
        return False

if __name__ == "__main__":
    primeralign_exe = sys.argv[1]
    genomes_path = sys.argv[2]
    primers_path = sys.argv[3]
    blastn_path = sys.argv[4]
    makeblastdb_path = sys.argv[5] if len(sys.argv) > 5 else None
    amplicon_path = sys.argv[6] if len(sys.argv) > 6 else None
    match_score = sys.argv[7] if len(sys.argv) > 7 else "1.0"
    mismatch_score = sys.argv[8] if len(sys.argv) > 8 else "-0.45"
    gap_score = sys.argv[9] if len(sys.argv) > 9 else "-2.0"
    output_prefix = sys.argv[10] if len(sys.argv) > 10 else None
    threads = sys.argv[11] if len(sys.argv) > 11 else "8"

    success = execute_primeralign(
        primeralign_exe, genomes_path, primers_path,
        blastn_path, makeblastdb_path, amplicon_path,
        match_score, mismatch_score, gap_score,
        output_prefix, threads
    )

    sys.exit(0 if success else 1)
