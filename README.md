<p align="center">
  <a href="#"><img src="https://img.shields.io/badge/AI-Powered-blue?style=flat-square" alt="AI-Powered"></a>
  <a href="#"><img src="https://img.shields.io/badge/Cross-Subtype-Coverage-purple?style=flat-square" alt="Cross-Subtype Coverage"></a>
  <a href="#"><img src="https://img.shields.io/badge/Strain-Level-Resolution-green?style=flat-square" alt="Strain-Level Resolution"></a>
  <a href="#"><img src="https://img.shields.io/badge/Platform-Windows-0078D6?style=flat-square" alt="Windows"></a>
  <a href="#"><img src="https://img.shields.io/badge/License-ToBeDetermined-lightgrey?style=flat-square" alt="License"></a>
</p>

<h1 align="center">🧬 ConserveSage</h1>
<p align="center">
  <b>AI-Powered Primer-Probe Design Platform Based on Quantitative Conservation Assessment</b>
  <br>
  <i>Engineered for Broad-Spectrum Detection of Highly Variable Pathogens</i>
</p>

# 🧬 ConserveSage
**AI-Powered Primer-Probe Design Platform Based on Quantitative Conservation Assessment**
> Engineered for Broad-Spectrum Detection of Highly Variable Pathogens

🚀 AI-Powered | 🎯 Cross-Subtype Coverage | 📊 Strain-Level Resolution

## 📖 Overview
**ConserveSage** is a revolutionary AI Agent automation pipeline designed to solve the challenge of primer-probe design for highly variable pathogens such as Ebola virus, Lassa virus, and dengue virus.

> 💡 **Core Innovation**
> Traditional primer design methods often struggle with rapid pathogen evolution, leading to reduced detection sensitivity. ConserveSage addresses this through a **Genome-Wide Conserved Region Auto-Selection Algorithm** that intelligently identifies optimal conserved targets spanning multiple subtypes and lineages, ensuring high coverage and low mismatch rates across diverse strains.

### 🎯 Core Capabilities
- **Automated Data Acquisition**: Automatically downloads complete genomic datasets for target pathogens
- **Intelligent QC & Sampling**: Sequence quality filtering and representative genome selection
- **Quantitative Conservation Assessment**: Sliding window calculation of major base frequency and Shannon entropy at each nucleotide position
- **Cross-Subtype Target Selection**: Batch evaluation of candidate regions across all strains for mismatch and coverage analysis
- **Primer-Probe Design**: Automatic PCR/qPCR primer and probe design based on conserved regions
- **Strain-Level Validation**: Base-pair resolution realignment analysis to evaluate primer performance across real strains

## ✨ Key Features
| Icon | Feature | Description |
|------|---------|-------------|
| 🔬 | Quantitative Conservation Assessment | Employs a sliding window algorithm to calculate major base frequency and Shannon entropy at each nucleotide position, providing precise quantitative characterization of conservation levels for scientific target selection. |
| 🌐 | Cross-Subtype Broad Coverage | Automatically identifies targets that are highly conserved across multiple subtypes and lineages, ensuring designed primers and probes can detect the widest possible range of pathogen variants. |
| 🤖 | Fully Automated Pipeline | Complete automation from genome data download to primer design and validation. Users only need to specify the target pathogen to receive a comprehensive detection solution. |
| 📊 | Visual Analysis Reports | Generates detailed conservation analysis PDF reports, primer alignment statistics, and mutation summaries to help users deeply understand design results. |
| ⚡ | High-Performance Parallel Computing | Supports multi-threaded parallel processing, enabling rapid conservation analysis and primer validation even for large-scale datasets with tens of thousands of genomes. |
| 🎯 | Base-Pair Resolution Validation | Through strain-level realignment analysis, precisely evaluates primer-probe matching in each real strain and identifies potential SNP/insertion/deletion mutations. |

## 🔄 Workflow
1. **📥 Genome Data Download**
   Automatically downloads all genomic sequences of the target pathogen from public databases (e.g., NCBI, GISAID) to build a complete genomic dataset.

2. **🧹 Data QC & Filtering**
   Performs quality filtering on downloaded sequences, removing low-quality, incomplete, or redundant sequences. Uses length filtering, similarity extraction, and other strategies to select a representative genome set.

3. **🔗 Multiple Sequence Alignment**
   Uses high-performance alignment tools such as MAFFT to perform multiple sequence alignment on all representative genomes, establishing positional correspondence.

4. **📈 Quantitative Conservation Analysis**
   Employs a sliding window algorithm to calculate major base frequency and Shannon entropy at each nucleotide position, generating a genome-wide conservation map. Identifies highly conserved candidate target regions.

5. **🎯 Optimal Target Selection**
   Batch evaluates candidate regions across all strains for mismatch status and coverage, automatically selecting the optimal conserved targets that span subtypes and lineages.

6. **🧪 Primer-Probe Design**
   Based on the selected conserved target regions, automatically designs PCR or qPCR primers and probes, optimizing key parameters such as Tm value and GC content.

7. **✅ Strain-Level Validation**
   Performs base-pair resolution realignment analysis of all designed primers and probes against real strain genomes, evaluating match quality and identifying mutation sites to generate detailed validation reports.

## 📝 Usage
ConserveSage uses natural language interaction, allowing users to complete the entire analysis workflow through conversation. Below are typical usage scenarios:

### Scenario 1: Complete Primer Design Workflow
```
# User initiates request
User: Help me design a broad-spectrum qPCR primer-probe set for detecting all X virus serotypes

# Agent executes automatically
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
```
# User specifies a particular gene for analysis
User: Analyze conservation of JEV E gene using 8 threads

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
```
# User validates designed primers
User: Validate my influenza H1N1 primers across 5,000 strains

Agent: Validating primers across 5,000 H1N1 strains...

Validation Results:
✓ Forward Primer: 98.6% perfect match (4,930/5,000)
✓ Reverse Primer: 97.8% perfect match (4,890/5,000)
⚠ Probe: 94.2% perfect match (4,710/5,000)

Found 290 strains with mutations in probe region, mainly at:
- Position 3: A→G (127 strains)
- Position 8: T→C (89 strains)

Recommendation: Consider introducing degenerate bases at mutation sites to improve coverage
```

## 💬 Key Conversation Examples
**User:** I want to design PCR primers that can detect all dengue serotypes. Show all your related key functions within your workspace.

**Agent:** Great! I can design broad-spectrum PCR primers for all dengue serotypes (1-4 serotypes).

The entire workflow will include:
1️⃣ Download genomic data for all dengue serotypes
2️⃣ QC filtering and representative sequence selection
3️⃣ Multiple sequence alignment and conservation analysis
4️⃣ Cross-subtype conserved target screening
5️⃣ PCR primer design
6️⃣ Primer match validation across all strains

Tell me which step you want to do?

---

**User:** Okay, I have the prepared genomes of dengue virus: G:\data\virus\dengue\genomes, use your conserve-seq related skill to identify the most conserved regions and design the corresponding primer-probe.

**Agent:** Analysis complete! Across the dengue genome, the **region from 80 to 210** shows the highest conservation:

🏆 Most Conserved Region: 5' region, position 80-210
📊 Conservation Score: 95.8%
🌍 Cross-Subtype Coverage: All 1-4 serotypes
🎯 Strain Coverage: 97.3% (6,070/6,242)

Based on this region, I've designed 2 candidate primer schemes. See the report for detailed parameters and validation results.

---

**User:** Filter out Lassa virus L-segments shorter than 6,000 bp

**Agent:** Filtering sequences...

✅ Filtering complete!
- Original sequences: 1,234
- After filtering: 891
- Removed sequences: 343 (length < 3,000 bp)

Filtered file saved as: Lassa-L_filtered.fasta

---

**User:** Extract positions 100-500 of dengue virus E gene

**Agent:** Extracting specified region of E gene...

✅ Extraction complete!
- Reference sequence: Dengue_2_New_Guinea
- Extracted region: position 100-500 (401 bp)
- Output file: dengue_E_100_500.fasta

## 🛠️ Skill Modules
ConserveSage consists of the following core skill modules, each specifically optimized to efficiently and accurately complete specific tasks:

| Module Name | Function | Core Capabilities |
| ----------- | -------- | ----------------- |
| **SizeSelect** | Sequence Length Filtering | Supports mathematical interval notation for filtering sequences within specific length ranges |
| **SiteExtract** | Site Extraction | Extracts subsequences by coordinates, supports 1-based coordinate system |
| **SimExtract** | Similarity Extraction | BLAST-based homologous sequence extraction, supports motif/reference matching |
| **SeqIdExtract** | ID Extraction | Precisely extracts specified sequences based on ID lists |
| **conserve-seq** | Conservation Analysis | Sliding window calculation of major base frequency and Shannon entropy, generates conservation maps |
| **DesignPrimer** | Primer Design | Automatic PCR/qPCR primer and probe design with parameter optimization |
| **primeralign** | Primer Alignment Validation | Base-pair resolution realignment, evaluates primer matching across real strains |

## 🚀 Installation & Deployment
### System Requirements
- Operating System: Windows 10/11 (64-bit)
- Memory: ≥ 4 GB RAM (32 GB recommended)
- Storage: ≥ 100 GB available space
- Dependencies: BLAST+ 2.12.0+, MAFFT 7+

### Installation Steps
```bash
# 1. Clone the repository
git clone https://github.com/your-username/ConserveSage.git
cd ConserveSage

# 2. Configure environment variables
# Ensure BLAST+ and MAFFT are installed and added to PATH

# 3. Start the Agent

# 4. Begin conversation
# Agent will automatically load all skill modules and be ready
```

> ⚠️ **Important Notes**
> - First run requires downloading reference databases, which may take considerable time
> - For large-scale genome analysis (>10,000 sequences), multi-threaded mode is recommended
> - Ensure sufficient disk space for storing intermediate results and final reports
> - Run in a stable network environment to avoid data download interruptions

### Quick Start
```
# Example 1: Design primers for this sequence ACAGCTAGGCTAGGGATAGTCAGTTTAGACAATTAG...
User: Design a qPCR primer-probe set for detecting this input sequence

# Example 2: Analyze conservation of a specific gene
User: Analyze conservation of Zika virus NS5 gene using 8 threads

# Example 3: Validate existing primers
User: Validate my designed primers across 1,000 strains
```

## Footer
**ConserveSage** - Intelligent Conserved Target Design Platform

**Developer**: Dongyan Xiong
**Location & Date**: Hong Kong SAR, 15 Sep 2026

📧 Contact Us: [yujp@wh.iov.cn](mailto:yujp@wh.iov.cn)

📄 Some components of this AI Agent are protected by patents under the National Key Research and Development Program of China (2025YFC2609600). For non-commercial academic requests, please contact us to obtain access to the relevant components.

© 2026 ConserveSage Team. All rights reserved.
