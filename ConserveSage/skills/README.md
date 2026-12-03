# 🛠️ Path Configuration Guide: Updating Executable Paths

> **⚠️ CRITICAL PRE-DEPLOYMENT STEP**
> Before deploying ConserveSage in your local environment, it is **mandatory** to update the hardcoded executable paths inside all skill configuration files (`.md` files). The downloaded repository contains default paths from the developer's machine. If these are not updated to match your local directory structure, the AI Agent will fail to locate and execute the required tools.

---

## 📌 Why This Step is Necessary

The core skills of ConserveSage (e.g., `SizeSelect`, `conserve-seq`, `SimExtract`) rely on external executable programs to perform bioinformatics tasks. To ensure the AI Agent knows exactly where to find these programs on **your** computer, you must replace the developer's default paths with your local installation paths in the skill definition files.

## 📂 Step-by-Step Instructions

### Step 1: Locate the Skill Configuration Files
Navigate to the directory where the skill modules are stored in your downloaded repository. You will find several Markdown (`.md`) files that define the skills, such as:
- `SizeSelect.md` / `SiteExtract.md` / `SimExtract.md` / `SeqIdExtract.md`
- `conserve-seq.md`
- `DesignPrimer.md` / `primeralign.md`

### Step 2: Identify the Default Paths to Replace
Open these `.md` files using a text editor (e.g., VS Code, Notepad++, Sublime Text). You need to search for and replace the following default developer paths:

| Default Path in `.md` Files | Corresponding Tool |
| :--- | :--- |
| `H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe` | SeqKit Toolkit (SizeSelect, SiteExtract, SimExtract, SeqIdExtract) |
| `H:\AI-software\Specific-AI-Skill-pipeline\ConserveSeq\conserve-seq.exe` | ConserveSeq Tool (conserve-seq) |
| `H:\academic_software\BLAST\blast-2.12.0+\bin` | BLAST+ Bin Directory (SimExtract, primeralign) |

*(Note: If `PrimerDesign.exe` or `PrimerAlign.exe` have hardcoded absolute paths in your specific files, please locate and replace them as well.)*

### Step 3: Perform Global Replacement
Use the **Global Search and Replace** function (usually `Ctrl + H` or `Ctrl + Shift + H` in VS Code) in your text editor to batch update the paths.

**Example Replacement:**
- **Find**: `H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe`
- **Replace with**: `D:\YourLocalPath\BioTools\SeqKit\seq_toolkit.exe` *(Use your actual local path)*

- **Find**: `H:\AI-software\Specific-AI-Skill-pipeline\ConserveSeq\conserve-seq.exe`
- **Replace with**: `D:\YourLocalPath\BioTools\ConserveSeq\conserve-seq.exe`

- **Find**: `H:\academic_software\BLAST\blast-2.12.0+\bin`
- **Replace with**: `D:\YourLocalPath\BioTools\BLAST\bin`

### Step 4: Verify Path Formatting
Ensure that the new paths you entered follow standard Windows path formatting. 
- If your local path contains spaces (e.g., `C:\Program Files\BLAST\bin`), ensure the path is enclosed in double quotes `""` in the command examples within the `.md` files, just as it was formatted originally.
- Ensure there are no trailing spaces at the end of the paths.

---

## ✅ Verification Checklist

Before starting the AI Agent, please verify the following:

- [ ] All occurrences of `H:\AI-software\...` have been replaced in **every** `.md` file.
- [ ] The BLAST `bin` directory path has been updated in `SimExtract.md` and `primeralign.md`.
- [ ] The actual executable files (`.exe`) exist in the new local paths you specified.
- [ ] You have not accidentally modified the parameter names, skill logic, or markdown formatting (only the file paths should be changed).

---

<p align="right">
<em>If you encounter any "File not found" or "Tool execution failed" errors after deployment, please double-check that the paths in the skill `.md` files exactly match the actual installation directories on your system.</em>
</p>
