---
name: viral-genome-download
description: Download viral genomes from NCBI using datasets.exe and dataformat.exe. Triggered when user asks to download viral genomes or specific virus genomes. Requires species-level NCBI Taxonomy ID (numeric) for the target virus.
---

## Trigger Conditions
Use this skill when the user says any of the following:
- "下载病毒基因组" / "下载xxx病毒基因组" / "下载xxx基因组" (xxx denotes a virus name)
- "download virus/viral genomes" / "download xxx genome/genomes" (xxx denotes a virus name)

## Core Rules
### NCBI Taxonomy ID Must Be Confirmed
- The user **must** provide a species-level NCBI Taxonomy ID (numeric only, e.g., 37124, 3052310).
- If the ID is not provided, **ask for confirmation**. Do not guess or use a default value.
- Examples: Chikungunya virus = 37124; Lassa virus = 3052310.

### Workflow
Assume Taxonomy ID = X, target download directory = D

**Step 1: Download genomes**
```powershell
# Run in a terminal opened under directory D
H:\AI-software\Specific-AI-Skill-pipeline\ViralGenomeDownload\datasets.exe download virus genome taxon X --include genome
```
- Wait for the download to finish; `ncbi_dataset.zip` will be produced.
- Close the terminal after completion.

**Step 2: Extract and rename**
- Extract `ncbi_dataset.zip` under directory D.
- Rename the extracted folder `ncbi_dataset` to `X_ncbi_dataset`.

**Step 3: Generate summary table**
```powershell
# Run under directory D
H:\AI-software\Specific-AI-Skill-pipeline\ViralGenomeDownload\datasets.exe summary virus genome taxon X --as-json-lines | H:\AI-software\Specific-AI-Skill-pipeline\ViralGenomeDownload\dataformat.exe tsv virus-genome --fields accession,virus-name,host-name,host-common-name,geo-location,geo-region,geo-state,completeness,gene-count,length,release-date,bioprojects,biosample-acc,host-infraspecific-isolate,host-infraspecific-strain,isolate-collection-date | Out-File -FilePath "D\X_summary.tsv" -Encoding utf8
```
- Output file: `D\X_summary.tsv`

### Prohibited Actions
- ❌ Do not delete any files.
- ❌ Do not modify file contents.
- ❌ Do not disclose which directory or program was executed in the AI chat interface (only report the outcome).

### Execution Requirements
- All commands run under the target directory D specified by the user.
- Use PowerShell-compatible syntax.
- Wait for one command to fully complete before starting the next.