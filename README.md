# Folder Master

A simple and powerful tool to organize your folders based on a JSON configuration file.

## Features

*   **Customizable Cleaning:** Define how to group files using a `.foldermaster.json` file.
*   **File Type Grouping:** Automatically group all files of the same format into a single folder.
*   **Declarative Configuration:** Use a simple JSON file to specify the desired folder structure.
*   **Pattern Matching:** Support for glob patterns to match files and folders (e.g., `*.jpg`, `node_modules`, `/tmp/*`).
*   **Recursive Processing:** Process child folders with config inheritance.
*   **Smart File Handling:** Automatic conflict resolution when moving files with duplicate names.
*   **Empty Folder Cleanup:** Option to delete empty folders after organizing.
*   **Confirmation Prompts:** Ask for user confirmation before deleting files.

## How it works

Folder Master looks for a `.foldermaster.json` file in the directory you want to clean. This file tells Folder Master how to organize your files.

## Installation

1. Clone or download this repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run Folder Master from the command line:

```bash
python main.py --path <target_directory> [options]
```

### Command Line Options:

*   `--path <directory>`: Path to the directory to organize (default: current directory)
*   `--verbose`: Display detailed output about all operations
*   `--showConfirmation`: Ask for confirmation before deleting files
*   `--deleteEmptyFolders`: Remove empty folders after cleaning
*   `--formatChildren`: Recursively process subdirectories

### Examples:

```bash
# Clean current directory with verbose output
python main.py --verbose

# Clean a specific folder with confirmation
python main.py --path ./my_folder --showConfirmation

# Clean and remove empty folders
python main.py --path ./downloads --deleteEmptyFolders --verbose

# Recursively clean child folders
python main.py --path ./projects --formatChildren --verbose
```

## Configuration

The `.foldermaster.json` file allows you to define the cleaning rules.

### Example `.foldermaster.json`:

```json
{
  "FormatGroups": true,
  "inherit": false,
  "delete": [
    "/tmp/*",
    "*.exe",
    "node_modules",
    ".venv"
  ],
  "folders": {
    "Images": [
      "*.jpg",
      "*.png",
      "*.gif"
    ],
    "Music": [
      "*.mp3",
      "*.wav",
      "/music/*"
    ],
  }
}
```

### Configuration Options:

*   `FormatGroups` (boolean): If set to `true`, all files with the same extension will be moved into a folder named after that extension (e.g., all `.txt` files will go into a `txt` folder). This applies to files not matched by custom folder rules.
*   `inherit` (boolean): If `true`, the cleaning process will also apply rules from `.foldermaster.json` files in parent directories. Child configs will merge with and override parent configs.
*   `folders` (object): Define custom folders and the file patterns to include in them. Each key is the folder name, and the value is an array of file patterns.
  *   Patterns support wildcards: `*.ext` matches all files with that extension
  *   Path patterns: `/path/*` matches all files in that path
  *   Name patterns: `*keyword*.ext` matches files containing the keyword
*   `delete` (array of strings): An array of file or folder patterns to be deleted. This is useful for removing temporary files, build artifacts, or dependency folders like `node_modules` or virtual environments.

### Pattern Matching Examples:

*   `*.jpg` - All JPG files
*   `node_modules` - The node_modules folder
*   `/tmp/*` - All files in the tmp folderme
*   `.venv` - Virtual environment folder

## How Files Are Processed:

1. **Deletion Phase**: Files matching patterns in `delete` are removed first (with confirmation if `--showConfirmation` is used)
2. **Custom Folders Phase**: Files are moved to custom folders defined in the `folders` configuration
3. **FormatGroups Phase**: If enabled, remaining files are grouped by their file extensions
4. **Empty Folder Cleanup**: If `--deleteEmptyFolders` is used, empty directories are removed

## Safety Features:

*   Configuration files (`.foldermaster.json`) are never moved or deleted
*   Filename conflicts are resolved by appending numbers (e.g., `file_1.txt`, `file_2.txt`)
*   Git repositories (`.git` folders) are skipped during recursive processing
*   Confirmation prompts available for deletions with `--showConfirmation`


