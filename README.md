```markdown
# 🧬 ConserveSage
> An AI-powered primer-probe design platform based on quantitative conservation assessment, engineered for broad-spectrum detection of highly variable pathogens.

---

## 📌 Software Overview
**ConserveSage** is a revolutionary AI Agent automation pipeline designed to solve the challenge of primer-probe design for highly variable pathogens such as **Ebola virus, Lassa virus, and dengue virus**. 

Traditional primer design methods often struggle with rapid pathogen evolution, leading to reduced detection sensitivity. ConserveSage addresses this through a **Genome-Wide Conserved Region Auto-Selection Algorithm** that intelligently identifies optimal conserved targets spanning multiple subtypes and lineages, ensuring high coverage and low mismatch rates across diverse strains. All processes are driven by natural language interaction, making complex bioinformatics workflows accessible and efficient.

## ✨ Key Features
- **Multi-pathogen adaptability**: Specifically optimized for highly variable RNA/DNA viruses requiring broad-spectrum detection across multiple subtypes.
- **Quantitative conservation assessment**: Employs a sliding window algorithm to calculate major base frequency and Shannon entropy at each nucleotide position for precise target selection.
- **Fully automated pipeline**: Complete automation from genome data download, QC filtering, multiple sequence alignment, to primer-probe design and validation.
- **Cross-subtype target selection**: Batch evaluates candidate regions across all strains for mismatch status and coverage, automatically selecting optimal conserved targets.
- **Base-pair resolution validation**: Performs strain-level realignment analysis to precisely evaluate primer-probe matching and identify potential SNP/insertion/deletion mutations.
- **Pure local operation**: Processes all genomic data and designs locally, ensuring data privacy and security with no upload risks.

## 🔄 Core Workflow
1. **📥 Genome Data Acquisition**: Automatically downloads complete genomic datasets for the target pathogen from public databases (e.g., NCBI, GISAID).
2. **🧹 Data QC & Filtering**: Performs quality filtering, removing low-quality, incomplete, or redundant sequences to select a representative genome set.
3. **🔗 Multiple Sequence Alignment**: Uses high-performance tools (e.g., MAFFT) to align all representative genomes, establishing positional correspondence.
4. **📈 Quantitative Conservation Analysis**: Calculates major base frequency and Shannon entropy via sliding windows, generating a genome-wide conservation map.
5. **🎯 Optimal Target Selection**: Evaluates candidate regions across all strains for mismatch and coverage, selecting targets that span subtypes/lineages.
6. **🧪 Primer-Probe Design**: Automatically designs PCR/qPCR primers and probes based on selected regions, optimizing Tm value and GC content.
7. **✅ Strain-Level Validation**: Performs base-pair resolution realignment against real strain genomes to evaluate match quality and generate validation reports.

## 📖 Usage Scenarios

ConserveSage uses natural language interaction. Below are typical usage scenarios:

### Scenario 1: Complete Primer Design Workflow
```text
User: Help me design a broad-spectrum qPCR primer-probe set for detecting all X virus serotypes.

Agent: I'll design a broad-spectrum qPCR detection scheme for X virus serotypes 1-4.
       First, I need to download all X virus genomic data...
       [Auto-executing: Data Download → QC Filtering → Conservation Analysis → Primer Design → Validation]
       
       Analysis complete! I've designed 3 candidate primer-probe schemes:
       Scheme 1 (Recommended):
       - Target Region: NS5 gene conserved region (position 8542-8721)
       - Conservation Score: 98.7%
       - Strain Coverage: 99.2% (1,247/1,257 strains)
       
       Forward Primer: 5'-GACTCCATTTGTTGCGTCCT-3'
       Reverse Primer: 5'-CTGTTGTCCTGAAAGGCTGT-3'
       Probe: 5'-FAM-CCAGTGGCTCTGAGTC-MGB-3'
       
       Detailed validation report generated: G:\data\Xvirus-detect-output
```

### Scenario 2: Custom Conservation Analysis
```text
User: Analyze conservation of JEV E gene using 8 threads.

Agent: Analyzing conservation of JEV E gene...
       Analysis Parameters:
       - Number of aligned sequences: 2,847
       - Computation threads: 8
       - Sliding window: 30 bp
       
       Conservation analysis complete! Results saved to:
       - Conservation map: JEV-E_conserveStat.pdf
       - Detailed data: JEV-E_conserveRes/
       
       Key Findings:
       - Most conserved region: position 400-600 (conservation >99%)
```

### Scenario 3: Primer Validation & Optimization
```text
User: Validate my influenza H1N1 primers across 5,000 strains.

Agent: Validating primers across 5,000 H1N1 strains...
       Validation Results:
       ✓ Forward Primer: 98.6% perfect match (4,930/5,000)
       ✓ Reverse Primer: 97.8% perfect match (4,890/5,000)
       ⚠ Probe: 94.2% perfect match (4,710/5,000)
       
       Found 290 strains with mutations in probe region, mainly at:
       - Position 3: A→G (127 strains)
       - Position 8: T→C (89 strains)
       
       Recommendation: Consider introducing degenerate bases at mutation sites to improve coverage.
```

## 🛠️ Skill Modules

ConserveSage consists of the following core skill modules, each specifically optimized to efficiently complete specific tasks:

| Module Name | Function | Core Capabilities |
|-------------|----------|-------------------|
| **SizeSelect** | Sequence Length Filtering | Supports mathematical interval notation for filtering sequences within specific length ranges |
| **SiteExtract** | Site Extraction | Extracts subsequences by coordinates, supports 1-based coordinate system |
| **SimExtract** | Similarity Extraction | BLAST-based homologous sequence extraction, supports motif/reference matching |
| **SeqIdExtract** | ID Extraction | Precisely extracts specified sequences based on ID lists |
| **conserve-seq** | Conservation Analysis | Sliding window calculation of major base frequency and Shannon entropy, generates conservation maps |
| **DesignPrimer** | Primer Design | Automatic PCR/qPCR primer and probe design with parameter optimization |
| **primeralign** | Primer Alignment Validation | Base-pair resolution realignment, evaluates primer matching across real strains |

## ⌨️ Common Command Summary

| Command / Keyword | Function | Remarks |
|-------------------|----------|---------|
| "design qPCR primers for [pathogen]" | Triggers full automated design pipeline | Requires specifying pathogen name or providing a local sequence file |
| "analyze conservation of [gene] using [N] threads" | Triggers `conserve-seq` module | Supports custom thread count and sliding window parameters |
| "filter sequences [condition]" | Triggers `SizeSelect` module | Supports natural language like "greater than 500" or "between 100 and 500" |
| "extract positions [start]-[end]" | Triggers `SiteExtract` module | Uses 1-based coordinate system |
| "validate primers across [N] strains" | Triggers `primeralign` module | Requires a multi-genome FASTA file and a primer FASTA file |

## ⚙️ System Requirements & Installation

### System Requirements
- **Operating System**: Windows 10/11 (64-bit)
- **Memory**: ≥ 4 GB RAM (32 GB recommended for large-scale analysis)
- **Storage**: ≥ 100 GB available space
- **Dependencies**: BLAST+ 2.12.0+, MAFFT 7+

### Installation Steps
```bash
# 1. Clone the repository
git clone https://github.com/your-username/ConserveSage.git
cd ConserveSage

# 2. Configure environment variables
# Ensure BLAST+ and MAFFT are installed and added to system PATH

# 3. Start the Agent
# (Run the designated startup script or executable)

# 4. Begin conversation
# Agent will automatically load all skill modules and be ready
```

> [!IMPORTANT]
> - First run requires downloading reference databases, which may take considerable time.
> - For large-scale genome analysis (>10,000 sequences), multi-threaded mode is highly recommended.
> - Ensure sufficient disk space for storing intermediate results and final PDF reports.
> - Run in a stable network environment to avoid data download interruptions.

## ❓ FAQ

**Q1: The agent says "BLAST cannot be found". What should I do?**  
A: Ensure that BLAST+ is installed on your system and its `bin` directory is added to the system `PATH` environment variable. Alternatively, you can explicitly provide the `--blast_dir` path during the conversation.

**Q2: Automatic recognition has large errors or detects too much background during conservation analysis.**  
A: 1. Ensure the input sequences are properly aligned. 2. Adjust the sliding window size (e.g., increase to 50-60 for broader trends). 3. Use the `SimExtract` or `SizeSelect` skills to pre-filter low-quality or highly divergent sequences before running `conserve-seq`.

**Q3: All previous markers disappear after image cropping or rotation in auxiliary tools. Is this normal?**  
A: Yes. After cropping or rotating, the image coordinate system changes. All coordinate-based markers (ROIs, targets, lines, texts) are automatically cleared to prevent misalignment.

**Q4: The exported validation report is not clear enough.**  
A: When exporting images or reports, specify a higher DPI value (e.g., 600) and select TIFF or high-quality PDF format for the highest clarity suitable for publication.

## 📝 Version Changelog

### V1.0 — Initial Release / 2026.09
- **Core functionality**: Launched the complete AI Agent automation pipeline for primer-probe design.
- **Algorithm integration**: Integrated Genome-Wide Conserved Region Auto-Selection Algorithm with sliding window Shannon entropy calculation.
- **Skill modules**: Deployed 7 core skills (`SizeSelect`, `SiteExtract`, `SimExtract`, `SeqIdExtract`, `conserve-seq`, `DesignPrimer`, `primeralign`).
- **Multi-pathogen support**: Optimized workflows for Ebola virus, Lassa virus, and dengue virus.

---

<p align="right">
<strong>Developer</strong>: Dongyan Xiong<br>
<strong>Location & Date</strong>: Hong Kong SAR, 15 Sep 2026<br>
<strong>Contact</strong>: <a href="mailto:yujp@wh.iov.cn">yujp@wh.iov.cn</a><br>
<br>
<em>⚖️ Some components of this AI Agent are protected by patents under the National Key Research and Development Program of China (2025YFC2609600). For non-commercial academic requests, please contact us to obtain access to the relevant components.</em><br>
© 2026 ConserveSage Team. All rights reserved.
</p>
```
