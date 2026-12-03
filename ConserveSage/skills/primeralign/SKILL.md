---
name: primeralign
description: Perform PCR/qPCR primer-probe alignment analysis using PrimerAlign.exe
---

## When to Use

Call this skill when the user requests:
- PCR or qPCR primer/probe matching analysis
- Evaluating primer conservation in genomes
- Analyzing primer region mutations (SNP/Ins/Del)
- Generating primer alignment visualizations
- Keywords: "primer alignment", "probe match", "primer mutation", "PCR primer/probe analysis"

## Input Requirements

1. **Genome file (FASTA format)**: Must contain multiple genomes as --genomes input
2. **Primer/probe file (FASTA format)**: Must be used as --primers input
3. **Primer ID naming**: Strictly required convention:
   - PCR: IDs must be exactly "forward" and "reverse"
   - qPCR: IDs must include "forward", "reverse", and "probe"

If IDs are non-standard (e.g., F/R, Primer1/Primer2), the skill will reject execution and prompt for renaming.

## Parameters

| Parameter | Required | Default | Description |
|---|---|---|---|
| `--genomes` | Yes | User-provided | Multi-genome FASTA file |
| `--primers` | Yes | User-provided | Primer/probe FASTA file with standard IDs |
| `--blastn_path` | Yes | Auto-detected | BLAST+ blastn executable absolute path |
| `--makeblastdb_path` | No | Auto-detected | BLAST+ makeblastdb executable path |
| `--amplicon` | No | Auto-inferred | Amplicon sequence file (optional) |
| `--match` | No | 1.0 | Smith-Waterman match score |
| `--mismatch` | No | -0.45 | Smith-Waterman mismatch penalty |
| `--gap` | No | -2.0 | Smith-Waterman gap penalty |
| `--primeralignoutprefix` | No | Auto-generated | Output file prefix |
| `--threads` | No | 8 | BLAST thread count |

## Execution Logic

1. **Validate primer IDs**: Check --primers file for strictly "forward/reverse" or "forward/reverse/probe" IDs
   - If non-standard IDs detected: Reject execution and prompt user to rename
   
2. **Check BLAST path**: Verify --blastn_path exists and is accessible
   - If missing or incorrect: Explain BLAST+ environment is required

3. **Execute PrimerAlign**: Run with validated inputs and parameters:
   ```
   PrimerAlign.exe --genomes <file> --primers <file> --blastn_path <path> [options]
   ```

4. **Parse and report results**: Analyze generated TSV files for:
   - Alignment statistics
   - Mutation information (SNP/Ins/Del)
   - Conservation analysis
   - Low quality genome warnings (lowquality-genomes-uncovered-Amplicon.txt)

## Output Format

- **English only**: All reports and documentation in English
- **Results only**: Report analysis results, NOT the execution directory or software path
- **Warnings**: If lowquality-genomes-uncovered-Amplicon.txt has many sequences, warn that genomes may have missing/low-quality amplicon regions
- **No fabrication**: All statistics must come strictly from program-generated TSV files

## Example Usage

When user says "analyze PCR primers" or "primer alignment":
1. Check provided files have valid ID naming
2. Execute PrimerAlign.exe with appropriate parameters
3. Report matching scores, conservation, and mutation data from results
4. Warn about any low quality genomes detected