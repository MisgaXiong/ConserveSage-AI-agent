#!/usr/bin/env python3
"""Parse and report results from PrimerAlign TSV files"""

import sys
from pathlib import Path
from typing import Dict, List

def parse_alignment_results(output_prefix: str) -> Dict:
    """Parse PrimerAlign output files"""
    results = {
        "alignment_stats": {},
        "mutation_info": {},
        "lowquality_genomes": []
    }

    output_dir = Path(output_prefix)

    # Check for lowquality-genomes-uncovered-Amplicon.txt
    lowquality_file = output_dir / "lowquality-genomes-uncovered-Amplicon.txt"
    if lowquality_file.exists():
        with open(lowquality_file, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line:
                    results["lowquality_genomes"].append(line)

    # Look for TSV files with alignment results
    tsv_files = list(output_dir.glob("*.tsv"))
    if not tsv_files:
        print("WARNING: No TSV files found in output directory", file=sys.stderr)
        return results

    # Parse each TSV file
    for tsv_file in tsv_files:
        print(f"\n=== Results from {tsv_file.name} ===")

        try:
            with open(tsv_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            if len(lines) < 2:
                print(f"WARNING: File {tsv_file.name} appears to be empty or has only header")
                continue

            # Parse header
            header = [h.strip() for h in lines[0].split('\t')]
            print(f"Header: {header}")

            # Parse data rows
            for line in lines[1:]:
                line = line.strip()
                if not line:
                    continue

                fields = line.split('\t')
                if len(fields) < len(header):
                    continue

                # Try to identify relevant information
                print(f"Data row: {line[:100]}...")  # Print first 100 chars

        except Exception as e:
            print(f"ERROR parsing {tsv_file.name}: {e}", file=sys.stderr)

    # Check for lowquality genomes
    if results["lowquality_genomes"]:
        print(f"\nWARNING: {len(results['lowquality_genomes'])} genomes with low quality or uncovered amplicon regions:")
        for genome in results["lowquality_genomes"]:
            print(f"  - {genome}")
    else:
        print("\nNo lowquality genomes detected")

    return results

def generate_summary_report(output_prefix: str) -> str:
    """Generate a summary report of the analysis"""
    output_dir = Path(output_prefix)

    summary = []
    summary.append("PrimerAlign Analysis Summary")
    summary.append("=" * 50)
    summary.append(f"Output directory: {output_prefix}")
    summary.append("")

    # Check for output files
    if output_dir.exists():
        files = list(output_dir.iterdir())
        summary.append(f"Output files generated: {len(files)}")
        for f in files:
            size = f.stat().st_size if f.is_file() else 0
            summary.append(f"  - {f.name} ({size} bytes)")
    else:
        summary.append("ERROR: Output directory not found")

    summary.append("")
    summary.append("For detailed results, please check the TSV files in the output directory.")

    return "\n".join(summary)

if __name__ == "__main__":
    output_prefix = sys.argv[1] if len(sys.argv) > 1 else None

    if not output_prefix:
        print("ERROR: Output prefix not provided", file=sys.stderr)
        sys.exit(1)

    results = parse_alignment_results(output_prefix)
    summary = generate_summary_report(output_prefix)

    print(summary)
    sys.exit(0)
