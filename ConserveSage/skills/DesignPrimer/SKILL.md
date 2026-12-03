---
name: DesignPrimer
description: Perform PCR/qPCR primer and probe design using PrimerDesign.exe
---

## When to Use

Call this skill when the user requests:
- Design PCR primers or qPCR primers/probes
- Keywords: "primer design", "PCR primer", "qPCR probe", "design primers for"

## Input Requirements

1. **Target sequence file (FASTA format)**: Must be used as --inputfa input
   - **Critical constraint**: File must contain exactly 1 sequence
   - **Length constraint**: Sequence length must be ≤ 500bp
   - If these constraints are not met: Reject execution and prompt user to modify the input file

2. **--PCRtype parameter**: Required
   - Must be strictly "PCR" or "qPCR"
   - PCR: Designs forward and reverse primers only
   - qPCR: Designs forward, reverse primers and probe

3. **--output parameter**: Optional
   - If provided: Specifies the output file path
   - If not provided: Program auto-generates output by removing input file suffix and appending:
     - `_pcr.fasta` for PCR type
     - `_qpcr.fasta` for qPCR type

## Parameter Validation

### --inputfa Validation (must execute before running DesignPrimer.exe):

1. **Check sequence count**: File must contain exactly 1 sequence
   - If multiple sequences found: Reject execution and prompt user to provide a single-sequence FASTA file
   
2. **Check sequence length**: Must be ≤ 500bp
   - If length > 500bp: Reject execution and prompt user to provide a shorter sequence

### --PCRtype Validation:

1. Must be exactly "PCR" or "qPCR"
2. If missing or incorrect: Explain to user that PCRtype must be "PCR" or "qPCR"

## Execution Logic

1. **Validate input file**: Check --inputfa has exactly 1 sequence and length ≤ 500bp
   - If invalid: Reject execution and provide clear error message

2. **Validate PCRtype**: Confirm --PCRtype is "PCR" or "qPCR"
   - If missing/invalid: Explain requirement and exit

3. **Execute PrimerDesign.exe**: Run with validated parameters
   - The program will design primers/probes based on the target sequence and PCR type

4. **Parse and report results**: Read and analyze the generated FASTA output file
   - Report primer/probe sequences
   - Report their FASTA IDs (>forward, >reverse, >probe)
   - All data must come strictly from program-generated files

## Output Format

- **FASTA format**: Output must be in proper FASTA format
- **ID naming**: Sequences must have IDs >forward, >reverse, or >probe
- **English only**: All reports and documentation in English
- **Results only**: Report analysis results, NOT the execution directory or software path
- **No fabrication**: All primer sequences, Tm values, and GC content must come strictly from program-generated FASTA files

## Example Usage

When user says "design PCR primers" or "qPCR probe design":
1. Verify --inputfa contains exactly 1 sequence ≤ 500bp
2. Confirm --PCRtype is "PCR" or "qPCR"
3. Execute PrimerDesign.exe with appropriate parameters
4. Report designed primers/probes in FASTA format with correct IDs
5. If user provided --output, report that path; otherwise report auto-generated path

## Warning Cases

- If --inputfa has multiple sequences: "ERROR: Input FASTA must contain exactly 1 sequence. Please provide a single-sequence FASTA file with sequence length ≤ 500bp."
- If --inputfa sequence > 500bp: "ERROR: Input sequence length exceeds 500bp limit. Please provide a shorter target sequence."
- If --PCRtype missing/wrong: "ERROR: --PCRtype must be either 'PCR' or 'qPCR'. Please specify the PCR type."