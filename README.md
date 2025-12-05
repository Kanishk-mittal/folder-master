# Folder Master

A simple and powerful tool to organize your folders based on a JSON configuration file.

## Features

*   **Customizable Cleaning:** Define how to group files using a `.foldermaster.json` file.
*   **File Type Grouping:** Automatically group all files of the same format into a single folder.
*   **Declarative Configuration:** Use a simple JSON file to specify the desired folder structure.

## How it works

Folder Master looks for a `.foldermaster.json` file in the directory you want to clean. This file tells Folder Master how to organize your files.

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
  "folders"{
    "Images": [
      "*.jpg",
      "*.png"
    ],
    "Music": [
      "*.mp3",
      "/music/*"
    ],
  }
}
```

### Options:

*   `FormatGroups` (boolean): If set to `true`, all files with the same extension will be moved into a folder named after that extension (e.g., all `.txt` files will go into a `txt` folder).
*   `inherit` (boolean): If `true`, the cleaning process will also apply rules from `.foldermaster.json` files in parent directories.
*   **Custom Folder Groups** (string: array of strings): You can define custom folders by adding a key with the folder name (e.g., `"Images"`) and providing an array of file patterns or extensions to be moved into that folder (e.g., `["*.jpg", "*.png"]`).
*   `delete` (array of strings): An array of file or folder patterns to be deleted. This is useful for removing temporary files, build artifacts, or dependency folders like `node_modules` or virtual environments.


