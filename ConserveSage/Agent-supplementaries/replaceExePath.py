#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
ConserveSage Path Configuration Tool
====================================

This script automatically searches for all Markdown (.md) files in a specified 
directory (and its subdirectories) and interactively updates the hardcoded 
executable paths to match the user's local environment.

It ensures that the AI Agent can correctly locate and execute the required 
bioinformatics tools (e.g., seq_toolkit.exe, conserve-seq.exe, BLAST+).

Author: Dongyan Xiong
Developed in: Hong Kong
Version: 1.0
"""

import os
import sys
import argparse
from pathlib import Path

# ==============================================================================
# Configuration & Constants
# ==============================================================================

# Default hardcoded paths present in the original .md skill files.
# The script will ask the user for the new local paths for each of these.
DEFAULT_PATHS = {
    "SeqKit Toolkit (seq_toolkit.exe)": r"H:\AI-software\Specific-AI-Skill-pipeline\SeqKit\seq_toolkit.exe",
    "ConserveSeq Tool (conserve-seq.exe)": r"H:\AI-software\Specific-AI-Skill-pipeline\ConserveSeq\conserve-seq.exe",
    "BLAST+ Bin Directory": r"H:\academic_software\BLAST\blast-2.12.0+\bin"
}

BANNER = """
======================================================================
   ConserveSage Path Configuration Tool
   Author: Dongyan Xiong | Developed in Hong Kong
======================================================================
"""

# ==============================================================================
# Core Functions
# ==============================================================================

def get_user_replacements():
    """
    Interactively asks the user for the new local paths for each default executable.
    
    Returns:
        dict: A mapping of old_path -> new_path.
    """
    replacements = {}
    print("\n[Step 1] Please provide the local paths for the required executables.")
    print("If you do not use a specific tool, press Enter to skip it.\n")
    
    for tool_name, old_path in DEFAULT_PATHS.items():
        print(f"🔹 Target Tool: {tool_name}")
        print(f"   Default path in .md files: {old_path}")
        
        while True:
            new_path = input(f"   ➡  Enter new local path (or press Enter to skip): ").strip()
            
            if not new_path:
                print("   ⏭  Skipped. The original path will remain unchanged.\n")
                break
            
            # Clean up the input: remove surrounding quotes and extra spaces
            new_path = new_path.strip().strip('"').strip("'").strip()
            
            # Basic validation: check if the path looks somewhat valid
            if len(new_path) < 2:
                print("   ⚠  Invalid path. Please enter a valid directory or file path.\n")
                continue
                
            replacements[old_path] = new_path
            print(f"   ✅ Registered: {old_path} -> {new_path}\n")
            break
            
    return replacements


def find_md_files(root_dir):
    """
    Recursively searches for all .md files in the given directory.
    
    Args:
        root_dir (str or Path): The root directory to search.
        
    Returns:
        list: A list of Path objects for all found .md files.
    """
    root_path = Path(root_dir)
    if not root_path.exists() or not root_path.is_dir():
        print(f"❌ Error: The directory '{root_dir}' does not exist or is not a directory.")
        sys.exit(1)
        
    md_files = list(root_path.rglob("*.md"))
    return md_files


def process_files(md_files, replacements, dry_run=False):
    """
    Reads each .md file, performs the path replacements, and writes it back.
    
    Args:
        md_files (list): List of Path objects for .md files.
        replacements (dict): Mapping of old_path -> new_path.
        dry_run (bool): If True, only prints what would be changed without modifying files.
    """
    if not replacements:
        print("\n⚠  No replacement paths were provided. Exiting without making changes.")
        return

    print(f"\n[Step 2] Processing {len(md_files)} Markdown file(s)...")
    if dry_run:
        print("🔍 [DRY RUN MODE] No files will be actually modified.\n")
    else:
        print("🔄 Updating files...\n")

    total_files_modified = 0
    total_replacements_made = 0

    for md_file in md_files:
        try:
            # Read file content with utf-8 encoding to support all characters
            content = md_file.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            print(f"⚠  Warning: Could not read '{md_file}' with utf-8 encoding. Skipping.")
            continue
        except Exception as e:
            print(f"❌ Error reading '{md_file}': {e}")
            continue

        new_content = content
        file_replace_count = 0

        # Perform string replacements
        for old_path, new_path in replacements.items():
            if old_path in new_content:
                count = new_content.count(old_path)
                new_content = new_content.replace(old_path, new_path)
                file_replace_count += count

        # Write back if changes were made
        if file_replace_count > 0:
            if not dry_run:
                try:
                    md_file.write_text(new_content, encoding='utf-8')
                except Exception as e:
                    print(f"❌ Error writing to '{md_file}': {e}")
                    continue
                    
            print(f"  {'[DRY RUN] ' if dry_run else ''}✅ Updated: {md_file.name} ({file_replace_count} replacement(s))")
            total_files_modified += 1
            total_replacements_made += file_replace_count

    # Summary
    print("\n" + "="*70)
    print("📊 SUMMARY")
    print("="*70)
    print(f"Total .md files scanned : {len(md_files)}")
    print(f"Files modified          : {total_files_modified}")
    print(f"Total replacements made : {total_replacements_made}")
    if dry_run:
        print("\n💡 This was a DRY RUN. Run the script without '--dry-run' to apply changes.")
    else:
        print("\n🎉 Path configuration completed successfully!")
        print("💡 You can now start the ConserveSage AI Agent.")
    print("="*70 + "\n")


def main():
    """Main execution function."""
    print(BANNER)
    
    # Argument parsing
    parser = argparse.ArgumentParser(
        description="ConserveSage Path Configuration Tool: Updates executable paths in skill .md files.",
        epilog="Author: Dongyan Xiong | Developed in Hong Kong"
    )
    
    parser.add_argument(
        "-d", "--directory", 
        type=str, 
        default=".", 
        help="Root directory to search for .md files (default: current directory)."
    )
    
    parser.add_argument(
        "--dry-run", 
        action="store_true", 
        help="Preview the changes without actually modifying the files."
    )
    
    args = parser.parse_args()
    
    # Step 1: Get user input for paths
    replacements = get_user_replacements()
    
    if not replacements:
        print("\n⚠  No paths to replace. Exiting.")
        sys.exit(0)
        
    # Step 2: Find all .md files
    md_files = find_md_files(args.directory)
    
    if not md_files:
        print(f"\n⚠  No .md files found in '{args.directory}'. Exiting.")
        sys.exit(0)
        
    # Step 3: Process and replace
    process_files(md_files, replacements, dry_run=args.dry_run)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠  Operation cancelled by user. Exiting.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")
        sys.exit(1)
