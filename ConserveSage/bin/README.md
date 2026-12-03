# 🧬 ConserveSage Auxiliary Executables
> The core computational engine powering accurate conserved sequence analysis.

---

## 📌 Overview

This directory contains the proprietary auxiliary executable programs that serve as the computational backbone of the **ConserveSage** AI Agent. 

Rather than relying on generic, manual bioinformatics pipelines, these integrated executables are specifically engineered to work seamlessly with the AI Agent's skill modules. Their primary purpose is to **accurately process, quantify, and validate conserved sequences** across highly variable pathogens, ensuring the designed primer-probe sets achieve maximum cross-subtype coverage and minimal mismatch rates.

## 🎯 Core Capabilities

- **Quantitative Conservation Assessment**: Automatically performs sliding-window calculations of major base frequency and Shannon entropy across massive multiple sequence alignments, generating precise, genome-wide conservation maps.
- **Base-Pair Resolution Validation**: Executes strain-level realignment to rigorously evaluate primer-probe matching quality, identifying potential SNPs, insertions, or deletions in real-world genomic datasets.
- **Intelligent Sequence Manipulation**: Handles high-throughput sequence filtering, coordinate-based extraction, and homology-based retrieval to prepare optimal representative datasets before analysis.
- **Pure Local & Offline Operation**: All computational tasks are executed locally on your machine. No genomic data is ever uploaded to external servers, ensuring absolute data privacy and security.

## ⚠️ Critical Pre-Deployment Step

> [!IMPORTANT]
> **Path Configuration Required**: The downloaded skill configuration files (`.md`) contain default executable paths from the developer's environment. 
> 
> **Before running the AI Agent**, you **must** perform a global search and replace in these `.md` files to update the executable paths to match your local installation directories. Failure to do so will result in "tool not found" errors. Please refer to the `PATH_CONFIG_GUIDE.md` for detailed instructions.

## ⚙️ System Dependencies

To function correctly, these executables rely on the following standard bioinformatics tools being installed and added to your system's `PATH`:
- **MAFFT** (for high-performance multiple sequence alignment)
- **BLAST+** (for homology search and primer alignment validation)

---

<p align="right">
<strong>Developer</strong>: Dongyan Xiong<br>
<strong>Location & Date</strong>: Hong Kong SAR, 15 Sep 2026<br>
<strong>Contact</strong>: <a href="mailto:yujp@wh.iov.cn">yujp@wh.iov.cn</a><br>
<br>
<em>⚖️ <strong>Patent & Licensing Notice:</strong> Some auxiliary executables are protected by patents affiliated with the Chinese Academy of Sciences (CAS) and the National Key Research and Development Program of China (Project No. 2025YFC2609600). For non-commercial academic requests, please contact the provided email to obtain a usage license.</em><br>
© 2026 ConserveSage Team. All rights reserved.
</p>
