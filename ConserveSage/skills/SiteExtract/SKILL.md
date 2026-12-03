---

## name: SiteExtract
description: Extract subsequences by coordinates / sites. Uses the tool `H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe siteextract`.
license: Proprietary
metadata:
builtin_skill_version: "1.0"

# SiteExtract Skill

Extract subsequences by coordinates / sites.

## Usage

```
# Extract sequences by site coordinates
H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe siteextract --input <input> --start <start> --end <end> -o <output>
```

## Parameter Description

- `--input`: File path of the input FASTA file
- `--start`: Start position (1-based; the first base or amino acid is position 1)
- `--end`: End position (1-based; the first base or amino acid is position 1)
- `-o`: File path for the output FASTA file

## Naming Rule for Output Files

If the user does not specify an output filename, generate a file named `<input_filename>_site[start]_[end].fasta` in the same directory as the input file.

## Important Notes

### Sequence Count Limit

- This function processes only the **first sequence** in the input file.
- Alert the user if the input file contains multiple sequences.

### Coordinate System

- The coordinate system is 1-based (the first base or amino acid is position 1).
- If 0-based indexing is detected (e.g., Python slicing), confirm with the user and convert to 1-based.

### Coordinate Validation

- The start position must be strictly less than the end position.
- The end position cannot exceed the total length of the sequence.
- Throw an error and report the actual sequence length if out of bounds.

## Error Handling

- Return an error prompt if the provided coordinates are negative.
- Return an error prompt if the start position is greater than the end position.
- Return an error prompt and show the actual sequence length if coordinates exceed the sequence length.
- Fabricating truncated sequence data is strictly prohibited.

### Prohibited Actions

- ❌ Do not modify file contents
- ❌ Do not reveal the software directory in the AI chat interface; report only the results

## Example

```
# Extract positions 8 to 17 from .\229Espike_ref.faa.fasta and write output to si229.fa
H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe siteextract --input .\229Espike_ref.faa.fasta --start 8 --end 17 --output si229.fa
```