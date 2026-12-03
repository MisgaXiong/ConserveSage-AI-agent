---

## name: SeqIdExtract
description: Extract specified sequences from a FASTA file based on an ID list. Uses the tool `H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe idextract`.
license: Proprietary
metadata:
builtin_skill_version: "1.0"

# SeqIdExtract Skill

Extract specified sequences from a FASTA file using an ID list.

## Usage

```
# Extract sequences with specified IDs from a FASTA file
H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe idextract --id_list <id_list> --input <input> -o <output>
```

## Parameter Description

- `--id_list`: File containing the list of sequence IDs to extract (one ID per line, no leading `>` required)
- `--input`: File path of the input FASTA file
- `-o`: File path for the output FASTA file

## Naming Rule for Output Files

If the user does not specify an output filename, a file named `<input_filename>_idextracted.fasta` will be generated in the same directory as the input file.

## Example

```
# Example 1: Read IDs from .\id.txt, extract sequences from .\229Espike.faa.fasta, and write output to ex229.fa
H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe idextract --id_list .\id.txt --input .\229Espike.faa.fasta -o ex229.fa
```

## Function Description

This function extracts full sequences by exact ID matching only; no modification to sequence content is performed.

## Error Handling

- If the input ID list is empty or severely malformed, explain the cause to the user.
- If no sequences are matched after extraction, inform the user truthfully that "No matching sequences were found". Fabricating data or altering the original file arbitrarily is strictly prohibited.

### Prohibited Actions

- ❌ Do not modify file contents
- ❌ Do not reveal the software path or executed command code in the AI chat interface; report only the results
