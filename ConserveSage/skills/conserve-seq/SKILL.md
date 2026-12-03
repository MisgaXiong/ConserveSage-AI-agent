---
name: conserve-seq
description: "Invoke `conserve-seq.exe` for conserved sequence analysis. It supports nucleic acid and protein sequences and includes parameter parsing, file validation, error handling, and result output."
metadata:
  builtin_skill_version: "2.0"
  qwenpaw:
    emoji: "🧬"
    requires: {}
---

# ConserveSeq Skill


Call the `conserve-seq.exe` tool for conserved sequence analysis, supporting nucleic acid and protein sequences. Automatically activate when the user requests conservation analysis of nucleic acid / protein sequences.

## Trigger Conditions

- The user requests conservation analysis of nucleic acid, genomic, or protein sequences
- The user mentions keywords such as sequence, protein, nucleotide, or conserve

## Input Parameters

The user needs to provide the following information:

1. **Reference sequence file (-r / --reference)**: Must be in FASTA format and contain exactly one sequence
2. **Sequence file (-s / --sequences)**: A FASTA file holding multiple sequences, of the same type as the reference sequence
3. **Thread count (-t / --thread)**: Defaults to 4; may be specified by the user
4. **Sequence type (--type)**: Defaults to `nucl` (nucleic acid); `prot` (protein) is optional. Detected from file extensions, confirm with the user if necessary
5. **Output directory (-o / --outdir)**: Defaults to `<reference_sequence_name>_conserveRes`
6. **Target length (-l / --targetLen)**: Used only if explicitly specified by the user
7. **PDF output file (--pdfout)**: Defaults to `<reference_sequence_name>_conserveStat.pdf`
8. **Sliding window (--window)**: Defaults to 30; distinct from target length

## Workflow

### Step 1: Identify File Paths

Extract from the user’s request:

- Reference sequence file path (`-r`)
- Sequence collection file path (`-s`)

The user must clearly state which file is the reference and which contains the sequence set.

### Step 2: Parse Parameters

- **Thread count (-t)**: Defaults to 4. Set to 8 if the user specifies "8 threads", "8 processes", or "run in parallel with 8"
- **Sequence type (--type)**: Defaults to `nucl`. Detect from file extensions (`.fa` / `.fasta` / `.faa`). Prompt for confirmation if the stated type conflicts with the detected type
- **Output directory (-o)**: Defaults to `<reference_sequence_name>_conserveRes`
- **Target length (-l)**: Applied only when the user explicitly provides it
- **PDF output file (--pdfout)**: Defaults to `<reference_sequence_name>_conserveStat.pdf`
- **Sliding window (--window)**: Defaults to 30, separate from target length. Ask the user to clarify the intended parameter if ambiguous

### Step 3: File Validation

- Verify the reference sequence file exists
- Verify the sequence file exists
- Confirm the reference file contains exactly one sequence
- Confirm the sequence file contains multiple sequences
- Confirm both files are of the same type (both nucleic acid or both protein)

### Step 4: Run the Command

Use the fixed path `H:\AI-software\Specific-AI-Skill-pipeline\ConserveSeq\conserve-seq.exe` to construct and execute the command:

```
H:\AI-software\Specific-AI-Skill-pipeline\ConserveSeq\conserve-seq.exe -r <reference_sequence_file> -s <sequence_file> -t <thread_count> --type <type> -o <output_directory> -l <target_length> --pdfout <PDF_file> --window <window_size>
```

### Step 5: Error Handling

- **Alignment failure**: If MAFFT cannot be located or sequence formatting is invalid, explain the cause (incorrect file format, missing MAFFT environment) and provide corrective suggestions
- **Excessively large sequence set**: If the number of sequences > 10000, warn the user that analysis may take a long time and recommend increasing the `thread` parameter
- **File validation failure**: The reference file must contain exactly one sequence; the sequence file must contain multiple sequences; both must share the same sequence type
- **Type mismatch**: If the user-specified type disagrees with the detected type, ask the user to confirm

## Prohibited Actions

- ❌ Do not modify file contents
- ❌ Do not expose the software directory or raw command code in the chat interface; only report results

## Execution Examples

### Example 1: Conserved analysis of protein sequences

```
H:\AI-software\Specific-AI-Skill-pipeline\ConserveSeq\conserve-seq.exe -r .\229Espike_ref.faa.fasta -s .\229Espike.faa.fasta -t 8 --pdfout exetest229E.pdf --window 60 -o exetest229E --type prot
```

Notes:

- Analyze conservation of 229E Spike protein using 8 threads
- Sliding average window = 60
- Default target sequence length

### Example 2: Conserved analysis of nucleic acid sequences

```
H:\AI-software\Specific-AI-Skill-pipeline\ConserveSeq\conserve-seq.exe -r .\Dengue\ref-dengue.fa -s .\Dengue\Dengue-1-4-250-Complete-999-seqs-2-lines-extracted-seqs.fasta -t 8 --pdfout exetestDengV.pdf --window 25 -o exetestDengV
```

Notes:

- Analyze nucleotide conservation of Dengue virus genome
- Use 8 threads
- Sliding average window = 25

## Execution Path Rules

The fixed path must be used: `H:\AI-software\Specific-AI-Skill-pipeline\ConserveSeq\conserve-seq.exe`

For all commands, the path to `conserve-seq.exe` is fixed as:

```
H:\AI-software\Specific-AI-Skill-pipeline\ConserveSeq\conserve-seq.exe
```

Example:

```
H:\AI-software\Specific-AI-Skill-pipeline\ConserveSeq\conserve-seq.exe -r <reference_sequence_file> -s <sequence_file> -t <thread_count> --type <type> -o <output_directory> -l <target_length> --pdfout <PDF_file> --window <window_size>
```

## Notes

- The path to `conserve-seq.exe` is fixed as `H:\AI-software\Specific-AI-Skill-pipeline\ConserveSeq\conserve-seq.exe`
- Dependencies such as MAFFT must be properly installed
- Fabricating data, arbitrarily modifying files, or deleting data is strictly prohibited