---

## name: SimExtract
description: Extract sequences based on similarity, homologous sequence extraction, BLAST-based extraction, extraction by motif or reference sequence. Uses the tool `H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe simextract`.
license: Proprietary
metadata:
builtin_skill_version: "1.0"

# SimExtract Skill

Invoke this skill for similarity-based sequence extraction, homologous sequence extraction, BLAST extraction, extraction by motif or reference sequence, or when the user mentions simextract / motif extract.

## Usage

```
H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe simextract --input <input> --motif <motif> --input_type <type> --motif_type <type> --blast_dir <blast_dir> [--extract_aligned] [-e <evalue>] [-o <output>]
```

## Required Parameters

- `-i/--input`: File path of the input FASTA file for extraction
- `-m/--motif`: File path of the motif / reference sequence FASTA file
- `--input_type`: Type of input sequence; valid options: `nucleicacid` or `protein`
- `--motif_type`: Type of motif sequence; valid options: `nucleicacid` or `protein`
- `--blast_dir`: **Critical**. Must be provided; specifies the bin directory path containing BLAST+ executables (example default path: `H:\academic_software\BLAST\blast-2.12.0+\bin`). If BLAST cannot be found under the default path `H:\academic_software\BLAST\blast-2.12.0+\bin` and the user has not provided any BLAST path, actively ask the user. Never use a fake path or proceed arbitrarily.

## Optional Parameters

- `--extract_aligned`: Explicit flag. Add this parameter only when the user specifies "extract only aligned regions / fragments". Omit this flag if the user requests "extract full sequences containing this motif" or does not request extraction of aligned regions / fragments.
- `-e/--evalue`: BLAST E-value threshold; default `1e-8`. Use the user-specified E-value if provided.
- `-o/--output`: File path for output FASTA file. Default output filename: `<input_filename>_simextracted.fasta`.

## Sequence Type Combinations and Corresponding BLAST Tools

| motif_type | input_type | BLAST tool | Notes |
| --- | --- | --- | --- |
| nucleicacid | nucleicacid | blastn | Nucleic acid query against nucleic acid |
| protein | nucleicacid | blastx | Protein query against nucleic acid (confirm blastx vs tblastn when user says "search nucleic acid with protein") |
| protein | protein | blastp | Protein query against protein |
| nucleicacid | protein | tblastn | Nucleic acid query against protein (confirm when user says "search protein with nucleic acid") |

**Special Note**: When the user states "search nucleic acid with protein", confirm whether it is `blastx` (input=nucl, motif=prot) or `tblastn` (input=prot, motif=nucl) before filling in parameters.

## Execution Examples

### Example 1: Use protein as reference to extract full-length nucleic acid sequences matching the protein

```
H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe simextract --input .\genomic.fna --motif .\trCHI.fa --input_type nucleicacid --motif_type protein --blast_dir "H:\academic_software\BLAST\blast-2.12.0+\bin" -o simCHI.fa
```

### Example 2: Use nucleic acid as reference to extract local aligned segments matching the reference

```
H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe simextract --input .\genomic.fna --motif .\siCHI.fa --input_type nucleicacid --motif_type nucleicacid --blast_dir "H:\academic_software\BLAST\blast-2.12.0+\bin" -o simCHI.fa --extract_aligned
```

## Error Handling

- If the `--blast_dir` parameter is missing and BLAST cannot be located at the default path `H:\academic_software\BLAST\blast-2.12.0+\bin`, ask the user. Fake paths are strictly forbidden.
- If the sequence type combination is not listed in the table above, inform the user that the combination is unsupported.
- Fabricating filtering results is strictly prohibited.

### Prohibited Actions

- ❌ Do not modify file contents
- ❌ Do not reveal the software directory or executed command code in the AI chat interface; report only the results