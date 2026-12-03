---

## name: SizeSelect
description: Filter sequences by length, filter sequences of a specific size, or invoke when prompted with size select / length filter. Uses the tool `H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe sizeselect`.
license: Proprietary
metadata:
builtin_skill_version: "1.0"

# SizeSelect Skill

Invoked when filtering sequences by length, filtering sequences of a specific size, or when prompted with size select / length filter.

## Usage

```
# Filter sequences by length
H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe sizeselect --input <input> --range <range> --mode <mode> --output <output>
```

## Parameter Description

- `-i/--input`: File path of the input FASTA file
- `-r/--range`: Length range, must follow strict mathematical interval notation such as `(100,500)`, `[100,500]`, `(100,500]`, or `[100,500)`
- `-m/--mode`: Determines whether to retain sequences inside or outside the range; default is `inside`; alternative option is `outside`
- `-o/--output`: File path for the output FASTA file

## Length Range Format Requirements

- Must use strict mathematical interval notation
- No spaces between the left and right values
- Interval symbols: parentheses `()` denote open intervals; square brackets `[]` denote closed intervals
- Four valid formats:
  - `(100,500)`: open interval, boundaries excluded
  - `[100,500]`: closed interval, boundaries included
  - `(100,500]`: left-open, right-closed
  - `[100,500)`: left-closed, right-open

## Rules for Automatic Conversion of Natural Language Descriptions

- "greater than 500" → `(500,99999999]`
- "between 100 and 500" → `[100,500]`
- "less than 100" → `(0,99]`
- "greater than or equal to 500" → `[500,99999999]`
- "less than or equal to 500" → `(0,500]`
- "between 100 and 500 inclusive" → `[100,500]`
- "between 100 and 500 exclusive" → `(100,500)`

If inclusion of boundaries is unclear, confirm with the user.

## Mode Parameter Description

- `--mode inside`: Keep sequences whose lengths fall within the specified interval (default)
- `--mode outside`: Remove sequences whose lengths fall within the specified interval and keep those outside the interval

## Naming Rule for Output Files

If the user does not specify an output filename, generate a file named `<input_filename>_sizefiltered.fasta` in the same directory as the input file.

## Examples

### Example 1: Keep sequences with lengths between 100 and 500 (excluding boundaries)

```
H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe sizeselect --input .\CHIKV-seqs.fasta -r "(100,500)" --mode inside --output szCHI.fa
```

### Example 2: Remove sequences shorter than 200 (keep sequences of length 200 and above)

```
H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe sizeselect -i reads.fa -r "(0,200)" -m outside -o filtered_reads.fa
```

## Error Handling

- If the provided interval is malformed (e.g., left value greater than right value, mismatched brackets), explain the valid format requirements to the user
- Fabricating filtering results is strictly prohibited

### Prohibited Actions

- ❌ Do not modify file contents
- ❌ Do not reveal the software directory in the AI chat interface; report only the results